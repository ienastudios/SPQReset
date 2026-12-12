"""Registra i checkpoint della foto e del Capitolo 3 (aggiornato 9 dic sera: nuovo enigma della chiromante).
Serve una cartella site/ con index.html di test (window.__ev dentro il blocco dello script) e le immagini;
scrive out/cprec3.json. Chrome: Playwright usa il suo Chromium; per usarne un altro: CHROME=/percorso/chrome"""
import asyncio, subprocess, sys, time, json, os
from playwright.async_api import async_playwright
PORT=8768
LOG=[]
async def main():
    os.makedirs('out',exist_ok=True)
    srv=subprocess.Popen([sys.executable,'-m','http.server',str(PORT)],cwd='site',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
            pg=await b.new_page(viewport={'width':1400,'height':900})
            errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.on('console',lambda m:errs.append(m.text) if 'UNH' in m.text else None)
            await pg.goto(f'http://localhost:{PORT}/index.html')
            await pg.evaluate("localStorage.clear();localStorage.setItem('cc_audio','off');localStorage.setItem('spqreset.devopts',JSON.stringify({fast:true,quick:true}))")
            await pg.reload()
            await pg.wait_for_function("document.getElementById('loadov').hidden",timeout=30000)
            async def ev(c): return await pg.evaluate(f"window.__ev({json.dumps(c)})")
            async def idle(t=60):
                for _ in range(int(t*10)):
                    r=await ev("(!busy&&talkEl.hidden&&dlgEl.hidden&&!CUT)?1:(!dlgEl.hidden?2:0)")
                    if r: return r
                    await asyncio.sleep(.1)
                raise Exception('timeout idle: '+await ev("JSON.stringify({busy,room:S.room,talk:talkEl.textContent,dlg:dlgEl.hidden})"))
            async def lines_until_idle():
                seen=[]
                for _ in range(900):
                    t=await ev("talkEl.hidden?'':talkEl.textContent")
                    if t and (not seen or seen[-1]!=t): seen.append(t)
                    r=await ev("(!busy&&talkEl.hidden&&dlgEl.hidden&&!CUT)?1:(!dlgEl.hidden?2:0)")
                    if r: return r,seen
                    await asyncio.sleep(.05)
                raise Exception('timeout')
            async def do(hid,verb='vai',item=None,room=None):
                if item: c=f"setVerb('usa');sel='{item}';act(ROOMS[S.room].hot.find(h=>h.id==='{hid}'))"
                else: c=f"setVerb('{verb}');act(ROOMS[S.room].hot.find(h=>h.id==='{hid}'))"
                await ev(c+";0")
                r,seen=await lines_until_idle()
                if verb=='vai' and not item: await asyncio.sleep(.8)
                LOG.append((hid,verb,item,seen[:6]))
                return r,seen
            async def opt(text):
                ok=await ev(f"(()=>{{const b=[...dlgEl.querySelectorAll('button')].find(b=>b.textContent.includes({json.dumps(text)}));if(!b)return 0;b.click();return 1}})()")
                if not ok:
                    opts=await ev("[...dlgEl.querySelectorAll('button')].map(b=>b.textContent).join(' | ')")
                    raise Exception('opzione non trovata: '+text+' -- '+opts)
                r,seen=await lines_until_idle();LOG.append(('opt',text,None,seen[:6]));return r,seen
            async def close():
                if await ev("dlgEl.hidden?0:1"):
                    await ev("[...dlgEl.querySelectorAll('button')].pop().click();0");await lines_until_idle()
            async def talk(hid,*opts):
                r,_=await do(hid,'parla')
                for o in opts: r,_=await opt(o)
                await close()
            async def st(): return json.loads(await ev("JSON.stringify({room:S.room,inv:S.inv,f:S.f})"))
            REC={}
            async def snap(k):
                await idle();REC[k]=json.loads(await ev("JSON.stringify({S:snap(),notes:NOTE})"));print('snap',k,REC[k]['S']['room'])
            await ev("const c=CPREC.testimone;devLoad(JSON.parse(JSON.stringify(c.S)),c.notes.slice());0")
            await asyncio.sleep(.5)
            await do('arco_s');await do('wc');await do('menu','mano');assert (await st())['room']=='menu_pov'
            await do('mp_pin','mano');await do('mp_foto','mano');await do('mp_back')
            await ev("checkNotes(true);0");await snap('foto')
            await ev("$('mapbtn').click();0");await asyncio.sleep(1.2)
            await do('m_colosseo')
            await snap('c3_arrivo')
            s=await st();assert s['f'].get('missione'),s
            await talk('remo','Chi ti ha censito?','Puoi scendere','E se salissi')
            await do('tombino','mano')
            # sportello
            await do('strada');assert (await st())['room']=='fuori_ufficio';await do('porta_u');assert (await st())['room']=='sportello'
            r,seen=await do('funzionario','parla');print('fun prima',seen)
            await do('funzionario',item='foto')
            await do('distributore','mano');s=await st();assert 'numero' in s['inv'],s
            r,_=await do('funzionario','parla')
            await opt('contestare');s=await st();assert 'buono' in s['inv'] and 'numero' not in s['inv'],s
            await opt('installazione temporanea');await opt('domenica');await close()
            await do('funzionario',item='buono')
            await snap('c3_buono')
            await do('porta_s');assert (await st())['room']=='fuori_ufficio';await do('strada_u');assert (await st())['room']=='colosseo'
            # negozio
            await do('arco');assert (await st())['room']=='fuori_negozio';await do('porta_n');assert (await st())['room']=='negozio'
            await do('cartoline','mano');s=await st();assert 'cart_vin' in s['inv'],s
            await talk('venditore','statuetta','identica','Come faccio','Dove potrei')
            await do('venditore',item='buono');s=await st();assert 'buono' in s['inv'],'buono consumato troppo presto'
            # vicolo
            await snap('c3_cartoline')
            await do('retro');assert (await st())['room']=='vicolo'
            await talk('gladiatore')
            await do('scatolone','mano')
            await do('armadietti','mano');await do('armadietti','mano');assert 'olio' not in (await st())['inv']  # olio non serve ancora
            await do('gladiatore',item='cart_imp');await do('gladiatore',item='cart_con')
            await do('gladiatore',item='cart_vin');s=await st();assert s['f'].get('glaGiu'),s
            await do('scatolone','mano');assert (await st())['room']=='eti_pov'
            await do('ep_eti','mano');s=await st();assert 'etichetta' in s['inv'] and s['room']=='vicolo',s
            await snap('c3_etichetta')
            await do('porta_v');assert (await st())['room']=='negozio'
            await do('venditore',item='etichetta');await do('venditore',item='buono');s=await st()
            assert 'certificato' in s['inv'] and 'buono' not in s['inv'],s
            await snap('c3_certificato')
            await do('uscita_n');await do('arco_n');await do('strada');await do('porta_u')
            await do('funzionario',item='certificato');s=await st();assert 'permesso' in s['inv'],s
            await talk('funzionario','sostituto','fotografino')
            await do('porta_s');await do('strada_u')
            await snap('c3_permesso')
            # permesso prima della foto
            await do('remo',item='permesso');s=await st();assert not s['f'].get('remoSu'),s
            # gattara e chiromante: specchietto negato, scommessa, giudice
            await talk('gattara','gatto rosso','farlo uscire')
            await talk('maga','ieri sera','Mettiamola','camperò')
            await talk('maga','presta lo specchietto','Scommettiamo')
            await talk('gattara','giudice')
            await talk('maga','la scommessa');assert 'specchio' not in (await st())['inv']   # perde: la sfera riflette
            await do('sfera','guarda');assert (await st())['f'].get('riflesso')
            # olio del Vinto
            await do('arco');await do('cancello_n');assert (await st())['room']=='vicolo'
            await do('armadietti','mano');await do('armadietti','mano');s=await st();assert 'olio' in s['inv'],s
            await do('cancello_v');await do('arco_n');assert (await st())['room']=='colosseo'
            await snap('c3_olio')
            await do('sfera',item='olio');assert not (await st())['f'].get('sferaUnta')   # lei guarda: fallisce
            await talk('maga','vuole una carezza')
            await do('sfera',item='olio');s=await st();assert s['f'].get('sferaUnta') and 'olio' not in s['inv'],s
            await asyncio.sleep(.6);await lines_until_idle()
            await talk('maga','la scommessa');s=await st();assert 'specchio' in s['inv'],s
            await snap('c3_specchio')
            # specchio: salti da un rialzo all'altro, piccione sul cartellone
            async def luce(hid,xy=None):
                c=(f"CLICK_XY=[{xy[0]},{xy[1]}];" if xy else "")+f"setVerb('usa');sel='specchio';act(ROOMS[S.room].hot.find(h=>h.id==='{hid}'))"
                await ev(c+";0");r,seen=await lines_until_idle();LOG.append((hid,'luce',xy,seen[:6]));return seen
            async def gst(): return (await st())['f'].get('gatto','scatola')
            await luce('luce_tombino');assert await gst()=='scatola'
            await luce('luce_muro',(1350,450));assert await gst()=='scatola'   # troppo lontano
            await luce('luce_selciato',(1700,700));assert await gst()=='scatola'
            await luce('luce_muro',(1540,450));assert await gst()=='muro1',await gst()
            await luce('luce_muro',(1350,450));assert await gst()=='muro2',await gst()
            assert (await st())['f'].get('piccione')=='su'
            await luce('luce_cartellone');assert await gst()=='muro2'      # il gatto guarda il piccione
            await luce('piccione');assert (await st())['f'].get('piccione')=='via'
            await luce('luce_cartellone');assert await gst()=='cartellone',await gst()
            await snap('c3_muretto')
            await luce('luce_tombino');assert not (await st())['f'].get('e11')
            await ev("setVerb('vai');0")
            # foto con la spada tagliata, poi permesso
            await do('lui','guarda');assert (await st())['room']=='tel_pov'
            await do('tp_foto','guarda');await do('tp_back')
            await do('remo',item='permesso');s=await st();assert s['f'].get('remoSu'),s
            await snap('c3_remosu')
            await luce('luce_tombino');s=await st();assert s['f'].get('e11'),s
            await snap('c3_e11')
            r,_=await do('remo','parla');await opt('racconti di ieri sera')
            assert (await st())['room']=='galleria'
            for i in range(3): await do('g_next','mano')
            s=await st();assert s['f'].get('e12'),s
            await do('g_back');await snap('c3_e12')
            json.dump(REC,open('out/cprec3.json','w'),ensure_ascii=False,separators=(',',':'))
            print('REC',list(REC))
            print('ERR',errs)
    finally:
        srv.terminate()
        json.dump(LOG,open('out/log.json','w'),ensure_ascii=False,indent=0)
asyncio.run(main())
