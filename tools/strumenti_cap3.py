"""S.P.Q.Reset, strumenti per gli sprite e le modifiche degli sfondi (Capitolo 3, 9 dic)."""
# ===== spr =====
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from scipy import ndimage

G = 2.3          # px di schermo per pixel d'arte a scala 1
OUT = (38, 22, 38)


def key(im):
    """Toglie il verde #00FF00 e lo spill sui bordi. Ritorna RGBA."""
    a = np.array(im.convert('RGBA')).astype(np.int32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    hard = (g > r + 40) & (g > b + 40) & (g > 120)
    soft = (g > r + 12) & (g > b + 12) & ~hard
    a[hard, 3] = 0
    m = np.maximum(r, b)
    a[soft, 1] = np.minimum(g, m + 6)[soft]   # despill
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def figures(im, min_frac=0.006, near=40, big_frac=0.15):
    """Figure separate, ordinate da sinistra a destra (o per righe). Scarta i pezzetti
    piccoli; i pezzi medi vanno alla figura grande piu vicina."""
    rgba = key(im)
    a = np.array(rgba)
    op = a[..., 3] > 40
    lab, n = ndimage.label(op)
    sizes = ndimage.sum(op, lab, range(1, n + 1))
    big = sizes.max()
    objs = ndimage.find_objects(lab)
    figs = [i for i in range(n) if sizes[i] >= big * big_frac]
    owner = {i: i for i in figs}
    for i in range(n):
        if i in owner or sizes[i] < big * min_frac:
            continue
        s = objs[i]
        best, bd = None, 1e9
        for j in figs:
            t = objs[j]
            dx = max(0, t[1].start - s[1].stop, s[1].start - t[1].stop)
            dy = max(0, t[0].start - s[0].stop, s[0].start - t[0].stop)
            d = max(dx, dy)
            if d < bd:
                best, bd = j, d
        if bd <= near:
            owner[i] = best
    res = []
    for j in figs:
        ids = [i + 1 for i, o in owner.items() if o == j]
        m = np.isin(lab, ids)
        ys, xs = np.where(m)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        c = a[y0:y1, x0:x1].copy()
        c[~m[y0:y1, x0:x1], 3] = 0
        res.append(((x0, y0, x1, y1), Image.fromarray(c)))
    res.sort(key=lambda r: (r[0][1] + r[0][3]) / 2)
    rows, cur = [], [res[0]]
    for r in res[1:]:
        c0 = (cur[-1][0][1] + cur[-1][0][3]) / 2
        c1 = (r[0][1] + r[0][3]) / 2
        if c1 - c0 > 0.5 * (r[0][3] - r[0][1]):
            rows.append(cur); cur = [r]
        else:
            cur.append(r)
    rows.append(cur)
    out = []
    for row in rows:
        out += sorted(row, key=lambda r: r[0][0])
    return out


def pix(img, g=G, colors=64, sat=1.08):
    """Riporta un'immagine RGBA (già alla grandezza finale) alla griglia d'arte."""
    W, H = img.size
    w, h = max(1, round(W / g)), max(1, round(H / g))
    a = np.array(img).astype(np.float32)
    rgb = a[..., :3] * (a[..., 3:4] / 255)   # premoltiplica per evitare aloni
    small_rgb = np.array(Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).resize((w, h), Image.LANCZOS)).astype(np.float32)
    small_a = np.array(Image.fromarray(a[..., 3].astype(np.uint8)).resize((w, h), Image.LANCZOS)).astype(np.float32)
    al = small_a > 110
    with np.errstate(divide='ignore', invalid='ignore'):
        col = np.where(small_a[..., None] > 1, small_rgb / (small_a[..., None] / 255), 0)
    col = col.clip(0, 255).astype(np.uint8)
    s = Image.fromarray(col)
    s = ImageEnhance.Color(s).enhance(sat)
    q = s.quantize(colors, method=Image.MEDIANCUT, dither=Image.NONE).convert('RGB')
    q = np.array(q).astype(np.float32)
    inner = al & ~ndimage.binary_erosion(al)   # bordo interno scuro
    q[inner] = q[inner] * 0.25 + np.array(OUT) * 0.75
    out = np.zeros((h, w, 4), np.uint8)
    out[..., :3] = q.clip(0, 255)
    out[..., 3] = al * 255
    return Image.fromarray(out).resize((W, H), Image.NEAREST)


def feet_x(img, frac=0.06):
    a = np.array(img)[..., 3] > 0
    ys = np.where(a.any(1))[0]
    y1 = ys.max()
    band = a[max(0, y1 - int((ys.max() - ys.min()) * frac)):y1 + 1]
    xs = np.where(band.any(0))[0]
    return (xs.min() + xs.max()) / 2


def sheet(frames, scale, out, anchors=None, pad=6, flip=False):
    """frames: lista di RGBA. scale: fattore unico. anchors: x dell'ancora per fotogramma
    (px del crop originale) o None = piedi. Salva un foglio orizzontale con base in basso;
    ritorna META {n,cw,ch,ax}."""
    fr = []
    for i, f in enumerate(frames):
        if flip:
            f = f.transpose(Image.FLIP_LEFT_RIGHT)
        w, h = round(f.width * scale), round(f.height * scale)
        g = f.resize((w, h), Image.LANCZOS)
        g = pix(g)
        ax = (anchors[i] * scale if anchors and anchors[i] is not None else feet_x(g))
        if flip and anchors and anchors[i] is not None:
            ax = w - anchors[i] * scale
        fr.append((g, ax))
    left = max(ax for g, ax in fr) + pad
    right = max(g.width - ax for g, ax in fr) + pad
    cw, ch = int(np.ceil(left + right)), max(g.height for g, _ in fr) + 2
    S = Image.new('RGBA', (cw * len(fr), ch))
    for i, (g, ax) in enumerate(fr):
        S.alpha_composite(g, (int(round(i * cw + left - ax)), ch - g.height))
    S.save(out, lossless=True) if out.endswith('.webp') else S.save(out)
    return {"n": len(fr), "cw": cw, "ch": ch, "ax": round(left, 2)}


# ===== patch =====
def patch(base, edit, box, ring=13, feather=3):
    """Incolla su base (RGB) il rettangolo box di edit (stessa grandezza), con correzione
    media del colore misurata su un anello attorno e bordo sfumato."""
    b = np.array(base).astype(np.float32); e = np.array(edit.resize(base.size, Image.LANCZOS)).astype(np.float32)
    x0, y0, x1, y1 = box
    m = np.zeros(b.shape[:2], bool); m[y0:y1, x0:x1] = True
    R = np.zeros_like(m); R[max(0,y0-ring):y1+ring, max(0,x0-ring):x1+ring] = True; R &= ~m
    off = (b[R] - e[R]).mean(0)
    e = e + off
    mask = Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(feather))
    a = np.array(mask).astype(np.float32)[..., None] / 255
    return Image.fromarray((b*(1-a) + e*a).clip(0,255).astype(np.uint8)), off
