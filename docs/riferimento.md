# S.P.Q.Reset — riferimento tecnico (aprire solo quando serve)

Nota (12 dic): scritto quando il gioco viveva nell'artifact di claude.ai. I percorsi `/home/claude/...` e `/usr/bin/google-chrome` erano del sandbox Linux: sul Mac adattarli.

## Struttura dei file
- `index.html` (tutto il motore), `img/*.webp`, `snd/partita.mp3`, `snd/robot.mp3` (stornello originale), `snd/bar.mp3`, `snd/voci/<ID>.mp3` (Cap. 1), `snd/voci/c2p|c2v|c2b|c2g.mp3` (pacchetti Cap. 2), `snd/c3/*.mp3`.
- Usare pacchetti invece di centinaia di file singoli (l'artifact aveva un limite di 512 file; itch.io per i giochi HTML ne accetta circa 1000).
- **Test**: servire la cartella con `python3 -m http.server` (serve un'origine http per localStorage). Lo script del gioco è chiuso in un blocco `{…}`, quindi le variabili non sono globali: nella COPIA di test si aggiunge `window.__ev=c=>eval(c);` DENTRO il blocco, prima di `window.__spq=` (mai nel file pubblicato). Le funzioni async vanno chiamate con `__ev('fn();0')`. Per simulare un clic su un hotspot: `act(ROOMS.<stanza>.hot.find(h=>h.id==='<id>'),'mano'|'guarda'|'parla')`; per un clic vero: coordinate canvas × (larghezza di `#cv` / 1376). Per vedere i pixel veri: `document.querySelector('canvas').toDataURL()` (1376×768). Caricare un checkpoint: `const c=CP.find(c=>c[0].includes('<testo>'));devLoad(c[1](),c[2]())`.
- **Test economici**: per la logica bastano immagini segnaposto (PIL, 1376×768 tinta unita, per tutti i `FILES` + `wood` + `verbs`), in una cartella di test SEPARATA (mai committarle). Le immagini vere servono per i controlli visivi. Nel test: `localStorage` con `cc_audio=off` e `spqreset.devopts={"fast":true,"quick":true}`.
- Prima di pubblicare: `node --check` sullo script e un test Playwright mirato. Controllare SEMPRE scala, appoggi, prospettiva e **densità dei pixel** dei personaggi e degli oggetti negli screenshot, accanto al protagonista.
- Immagini: WebP lossy quality 88 dopo quantizzazione a 200 colori (sfondi 80-160 KB). Sprite con trasparenza: WebP quality 90, alpha_quality 100 (gli sprite riportati alla griglia: WebP lossless).

## Mappa del codice (cercarla con grep)
`ROOMS` contiene le stanze e gli hotspot (`r` = rettangolo, `w` = punto in cui cammina il protagonista, `look/take/use/apri/talk/mano`, `exit/to`, `go` (uscite speciali), `def`, `show`, `dyn`, `top`). Ordine di priorità del clic (`dynFirst`): statici < `dyn` (personaggi) < `top:true`; fra uguali vince l'ultimo della lista. `bg` e `r` possono essere getter (sfondo o zona che cambiano con lo stato). Proprietà di stanza: `floor`, `walk` (rettangoli calpestabili), `sc` (scala min/max), `map`, `pov`.
- **Regola (8 dic)**: i rettangoli `walk` devono coprire solo il pavimento visibile; controllarli sovrapposti allo sfondo, soprattutto vicino a porte e battiscopa in diagonale (si fanno a scala con più rettangoli). `walkTo` va in linea retta, `clampF` porta il clic al punto calpestabile più vicino.
- `ITEMS`: inventario (campo facoltativo `fail`);
- `S`: stato del giro (`room,x,y,inv,f,min,mapNode,jbSel`); `S.f`: flag;
- `fresh()`: stato iniziale, ora 12:28;
- enigmi Cap. 1: `talkCaptain`, `finale`, `talkRobot`, `cableRadio`, `drain`, `arrive`, `charge`, `intro`;
- mappa: `MAPN`/`MAPE`, `#mapov`; il nodo Bar porta a `goBar()`;
- radio: `RADIO`, `MATCH`, `ADS`, `DIST`;
- `META`: fotogrammi degli sprite (`{n,cw,ch,ax}`, ancora in basso), `FILES`: immagini da caricare; `drawFrame(sh,i,x,y,s,flip)`;
- voci: `VOX` (testo → ID), `VOICE_FILES` (file singoli Cap. 1), `VIDX` (pacchetti Cap. 2), `SPOKEN` (battute del protagonista dette ad alta voce), `SAYS` (battute dette ad alta voce senza voce registrata; le altre senza voce sono pensieri).
- Chiave e rima: `talkBarca`, `rhyme`, `RIME`, `singLast`, `throwRing`, `RING`, `drawRing`. Flag: `lucchetto`, `patto`, `rima`, `chiave`, `sbloccata`. `@salv` = pseudo-oggetto di "usa salvagente con".
- Scene a quadri: `CUT` (funzione che disegna al posto della stanza), `cutFade(fn)` (dissolvenza; `null` torna alla stanza), `kb()` = lento zoom; `CUT=…` diretto per un taglio secco. `comic(txt,x,y,s)` = scritta da fumetto (SDENG!). Il filtro "nsfw" blocca spesso imbragatura/harness: meglio "parachute rig".
- `singSeg(a,b)`, `LYR[3]`: canto del robot.
- Personaggi: `P` protagonista, `C` capitano, `R` barcarolo robot, `HB` robot timoniere, `BM` barman robot, `V` vecchio, `RG` ragazzo.

## Dettagli in soggettiva (POV) — regola di Fabio
- Ogni rebus su un oggetto si gioca in una **stanza con `pov:true`**: sfondo = primo piano dell'oggetto, niente protagonista disegnato, niente camminata (il clic a vuoto non fa nulla), hotspot sui comandi. Uscita: hotspot `back:true` in alto a sinistra con `drawBack('Torna …')`. Il testo sugli oggetti (titoli ecc.) lo scrive il codice: nei prompt chiedere cartellini vuoti, "no text".
- Entrata/uscita con `goRoom` (dissolvenza, suono `blip`); il protagonista viene messo a [688,800] così le sue battute compaiono in basso al centro.
- **Jukebox**: stanza `jb_pov` (sfondo `jb_pov`, job `04922fe3-7dfb-43e9-b09f-3c3022c58740`): cartellini a sinistra = lato A, a destra = lato B (`JBC`: x 322/772, y 448/543/640, 226×62), bottoni rossi a x+280, y+32. `drawJbPov()` scrive titoli e generi (a capo se lunghi), illumina il disco in corso (`JB.until`), scurisce la cupola se piantato, scuote la vista (`JB.shake`). `jbPress(k)`, `enterPov()`, `leavePov()`.
- **Cabinato**: stanza `cab_pov` (job `360369fd-90a4-4cd2-9d8d-b69bfedd1c75`), `drawCabPov`, `cabGettone`, `cabPlay`, `cabEnter`, `cabLeave`.
- **Parete delle foto (8 dic)**: stanza `menu_pov`, `bg` getter: `MP.f` (fotogramma forzato durante l'animazione) altrimenti `menu_pov4` (foto presa) / `menu_pov3` (menù giù) / `menu_pov1`. Fotogrammi Nano Banana: base `8868d076-220d-44d8-8ef4-d1047c024c6c` (menù con puntina rossa; il pezzetto di foto che spuntava sotto è stato tolto con `32326777…`), mano che toglie la puntina `fb59f067…` (mano riportata a griglia 4 px), menù scivolato e foto `0b80440b…`, foto tolta `d7b69691…`; i fotogrammi 2-4 sono la base + SOLO la zona cambiata. `menuEnter()` (dal menù del corridoio, solo con `S.f.testimone`), `menuPin()` (fotogramma 2 per 0,9 s, poi dissolvenza al 3, flag `menuGiu`), `menuFoto()` (flag `fotoPresa`, oggetto `foto`, nota `foto`), `menuLeave()`, `drawMenuPov()` (dissolvenza `MP.from`/`MP.t0`/`MP.dur` + `drawBack`). Hotspot: `mp_menu` r [528,78,340,450], `mp_pin` [680,62,44,44], `mp_foto`/`mp_vuoto` [624,150,136,158], `mp_menu2` [770,110,350,520].

## Capitolo 2 nel codice
- Blocchi `/* ---------- Capitolo 2: Bar Sottosopra ---------- */` e `/* il vecchio, il cabinato, il ragazzo */`; stanze `bar_fuori`, `bar_banco`, `jb_pov`, `cab_pov`, `bar_saletta`, `bar_corridoio`, `menu_pov` in fondo a `ROOMS`.
- `goBar()` va a `bar_fuori`; `enterBar()` entra al bancone. `INSIDE(id)` = stanze interne + POV (audio di sala, la musica continua).
- **Sfondo del bancone** (7 dic): job Seedream 5.5 `20ded64c-93a4-4ac1-8173-bc19204ef4e9`. Bordo posteriore del banco a y=449. **8 dic**: tolti i due sgabelli dell'angolo (sotto il vecchio c'è solo lo sgabello del suo sprite): Nano Banana `b734416e-aa40-4688-80a5-40824cd004e8`, incollato solo il rettangolo x 336-454, y 446-652.
- **Piano d'angolo del banco** (dove poggiano i bicchieri): bordo posteriore y≈405 (x 445-545), bordo destro in diagonale da (545,405) a (515,440), bordo anteriore smussato da (410,440) a (480,470). Sotto y≈450 a destra di x 520 c'è il piano lungo con i sottobicchieri.
- **Corridoio dei bagni dal bancone**: `wc` [318,165,124,380] + `wc2` (insegna, sopra la testa del vecchio) e `wc3` (striscia di porta a destra della testa) con `top:true`; `passaWC()`: la prima volta «Permesso.» / «Passa, passa…» (flag `permesso`).
- **Corridoio**: `bg` = `bar_corridoio` (menù con la puntina rossa, Nano Banana `2fdb5565…` incollato su x 282-452, y 8-300) oppure `bar_corridoio2` dopo `menuGiu` (menù storto appeso allo scotch, `e5194528…`, x 282-456, y 8-318). Zona `menu` con `get r()`; prima della testimonianza la mano dice solo una battuta. Sfondo originale del corridoio: job `9d50bc42-4139-4a53-b681-9f1f3b4b64ae`.
- **Barman** `BM={x:700,by:549,s:.6,pose,lock,reach}`: sprite `bman` (pose 0 lucida, 1 porge, 2 braccio allungato e sudore), `bman_reach` (pinza: punta a x−216, y≈417 con BM.x). `drawBanco()` lo disegna e poi ridipinge il banco dallo sfondo (rettangolo 400,449,545,240), poi i 3 sottobicchieri (`COASTERS` x 548/718/890, y 468). Segue il protagonista tra x 640 e 800 se `!BM.lock`; `bmTo(x)`.
- Camminata al bancone: `walk [[84,708,330,762],[132,676,330,762],[180,644,330,762],[84,738,1170,762]]` (tre rettangoli a scala lungo il battiscopa della porta d'ingresso); punti di arrivo a y 745.
- `talkBarman`, `touchCoaster(k)` (k=2 = ultimo sgabello: botta al jukebox; con `jbJam` e senza `jbOk` parte `jbBump`).
- Jukebox: `REC` (A1-B3); musica sintetizzata `recPlay(k)`/`recStop()`.
- **Sequenza "Il colpo"** `jbBump()`: `cut_bm1` → `cut_bm2` → `cut_bm3` (`comic('SDENG!')`) → `cut_bm4a`→`cut_bm4b`.
- **Vecchio** `V={x:372,y:632,s:.57}`: `drawV`, `drawGlasses` (bicchieri a scala `GLS=1.3`, sul piano d'angolo vicino alla sua mano: `GL_P=[440,457]` del vecchio; moglie `GL_W0=[480,459]` → `GL_W1=[500,438]` quando lo sposta, `GL_W(k)` con k=V.g2/34; gettone sotto a `GL_W0`, scala .05; zone `bicchiere1/2` seguono le posizioni; il barman in `vGuardia` va a `GL_W0[0]+216` così la pinza arriva sul bicchiere della moglie), `talkVecchio`, `bicchiereVecchio`, `vecchioSulDisco(k)`, `vecchioReward()` (gettone).
- **Ragazzo** `RG`, `RG_SIT={x:975,y:600,s:.5}`, `RG_STD=.63`, `RG_BOX=[644,606]`, `RG_CAB=[985,705]`; `S.rg` = music/search/listen/done. `drawRG` (sedia vuota `sedia_r`, cuffie sul sedile; modo `up` = rag_std 0 che indica, girato con `RG.flip`; `stand` = rag_std 1, mano aperta/a tentoni), `apriCassetta` (il protagonista si sposta a [470,705]), `rgTrip`, `prendiCuffie`, `talkRagazzo`, `rgFix`, `giveCuffie`.
- **Enigma dell'interruttore (8 dic)**: `rgWalk(x,y,{sp,blind,force,until})` cammina a passi: si ferma da solo quando `BUIO.on||RG.grope` (tranne `blind`) e si interrompe con `RG.stop` (tranne `force`). `rgTrip` = va alla cassetta e sistema per 5,2 s (`DUR`, 2,6 con fast), poi `rgChiudi(g)`. `rgBecca()` = cuffie toccate con la luce accesa: flag `rgOcchio` (nota `occhio`). Hotspot `interruttore` r [384,380,50,70], w [468,600] → `interruttore()`: durante la sistemazione spegne (`BUIO.on`, flag `buio`) e parte `rgBuio(g)` (fermo 4,2 s, poi a tentoni verso [540,618], `BUIO.sdeng` + `SFX.clang`, poi all'interruttore o al protagonista se è lì vicino, e riaccende). `drawBuio()` (dopo i personaggi): tela scura al 90% con buchi radiali su arco (225,360), cabinato (1165,390) e persiana (722,290), più bagliore azzurro del cabinato. `clic()` = suono dell'interruttore. `rgReset` azzera buio e flag. `RG.darkSeen` = dopo un buio finisce subito di sistemare.
- **Cassetta**: `drawCassetta` centro x 596, base y 478, scala .34; hotspot r [553,412,86,68]. Immagini frontali (Nano Banana 2.1 `cad76f9d…`, aperta Seedream `2af6a8f5…`), saetta ridisegnata a pixel.
- `knock()`: bagno sempre occupato.

## Salvataggio, taccuino, pannello sviluppatore
- Blocco `/* salvataggio, taccuino, pannello sviluppatore */` prima di `/* avvio */`.
- **Salvataggio**: `spqreset.save` = `{v:SAVE_V, ts, S, notes}`. `saveNow()` ogni 800 ms e a `pagehide`, solo a gioco fermo. `readSave()` + `sane()`. Se cambia la struttura: alzare `SAVE_V`.
- **applyState(s, notes)**: incrementa `GEN` (ferma ogni scena in corso) e rimette a posto P, C, R, HB, BM, RADIO, DIST, camera, audio, musica, mappa e note. **Attenzione**: dopo un cambio di `GEN` le `wait()` in corso non si risolvono più, quindi i `finally` delle scene interrotte NON girano: ogni stato che una scena lascia a metà va azzerato qui (es. `BM.reach`, `V.guard`, `V.gnext`).
- **Taccuino**: `NOTES = [id, condizione, testo]`, `NOTE` = id trovati. `checkNotes(silent)`; `#notesov`, `#notebtn`.
- **Pannello sviluppatore** `#devov`. `CP` (`mk(room,[x,y],min,flags,inv,extra)`); `FLAGS`; `DEV.fast`, `DEV.quick`.

## Pannello delle azioni (medaglioni)
- Occhio (`guarda`), mano (`mano`), bocca (`parla`); sprite `img/verbs.webp`. Senza verbo il clic usa `def`.
- **Mano** → `hand(h)`: `h.mano`, poi `h.apri`, poi `h.take`, poi `h.use(null)`; altrimenti NOTAKE.

## Grafica (Higgsfield)
- **SEMPRE Nano Banana 2.1** `nano_banana_2_1`, per personaggi, oggetti E modifiche degli sfondi. Rispettare sempre geometria, prospettiva e colori della scena; non deve vedersi la differenza tra sfondo e aggiunte. **Mai disegnare oggetti col codice sopra gli sfondi.**
- **Metodo per modificare uno sfondo**: Nano Banana con lo sfondo (job id) come `image_references` e prompt «Edit this exact image. Keep every pixel identical: same geometry, perspective, framing, colors, lighting, pixel size. Only change: …» (count 2, si sceglie). Poi si incolla nello sfondo vero SOLO il rettangolo della modifica: offset medio di colore calcolato su un anello di 13 px attorno, bordo sfumato (Gaussian 2-3 px), quantizzazione a 200 colori (`tools/strumenti_cap3.py`, `patch`). Controllare lo zoom. Per spostare un dettaglio piccolo già presente nello sfondo basta copiare i pixel con PIL.
- **Animazione fotografica in soggettiva**: fotogramma base + varianti Nano Banana; delle varianti si incolla sulla base solo la zona cambiata (maschera dalla differenza, componente più grande, buchi chiusi), così il resto non trema.
- Reference di stile: media `1f2a067e-aea7-4644-bb94-10d5a91fb6bb` (ruolo `image_references`).
- Prima l'upload dal sandbox a Higgsfield era bloccato (si usavano solo job id). Le immagini su cloudfront si scaricano con curl.
- Sfondi 16:9, 1376×768, stile *Authentic 1993 VGA point-and-click adventure game background, pixel art 320x200 upscaled with crisp hard pixels, 256-color palette, subtle dithering, vivid saturated colors, whimsical crooked cartoon shapes*.
- Sprite su fondo verde #00FF00, scontorno con `key()` (`tools/strumenti_cap3.py`).
- **Densità dei pixel (regola di Fabio, 7 dic)**: personaggi e oggetti non devono MAI avere più dettaglio del resto del gioco. Il protagonista ha circa **2,3 px di schermo per pixel d'arte**, contorno scuro viola-nero. L'IA genera sempre più fine: dopo la generazione si riporta ogni foglio alla griglia (`pix()`: riduzione Lanczos, colori un po' più saturi, 64 colori, bordo interno scuro (38,22,38) al 75%, poi ingrandimento nearest; `META` non cambia). Niente media per blocchi né "moda" (rovina i volti). Anche gli oggetti piccoli vanno in scala reale e alla stessa griglia; togliere gli aloni chiari semitrasparenti attorno. Oggetti con un dettaglio che fa da indizio (la saetta) si ridisegnano a pixel dopo la riduzione.
- **Scala degli oggetti**: un oggetto che compare sia in mano a un personaggio sia appoggiato deve avere la stessa grandezza nei due casi.
- **Controllare sempre i fogli dopo la generazione**: possono restare pezzi di oggetti vecchi dentro il fotogramma.
- **Pose dello stesso personaggio fermo**: una sola base, l'IA cambia solo la parte che si muove, poi la si incolla sulla base.
- **Prospettiva degli oggetti appoggiati**: inquadratura come il mobile su cui stanno.
- Personaggi: **protagonista** (trent'anni, camicia bianca, chinos scuri, imbragatura arancione), **capitano**, **barcarolo robot**, **barman robot** (macchina del caffè anni '50 cromata, papillon rosso, cupola con occhio verde).
- Icone dell'inventario: `img/items.webp`, celle 256×256 (`META.items.n` = numero di celle; ora 19).
- Scale: bar_fuori `sc[.55,.72]`, bar_banco `[1.0,1.07]`, saletta `[.80,1.30]`, corridoio `[.6,1.12]`.

## Voci (Higgsfield, Seed Audio `seed_audio_1_5`, voice_type preset) — vedi anche `voci.md`
- **Protagonista**: `b847bc29-f184-583a-8ad9-d1f1e16d1a60`. voice_style: "Uomo romano di trent'anni, espressivo come un attore di doppiaggio, leggero accento romano. Tono: <indicazione>" (pensieri: "pensiero tra sé e sé, a mezza voce, ironico e un po' stanco…"; dette: "parla a voce normale a una persona davanti a lui, naturale.").
- **Capitano**: `d603a8cd-3fe1-55e0-9245-617a2589131e`. voice_style: "Vecchio capitano di battello romano di settant'anni, coatto, voce roca da fumatore, fortissimo accento romanesco, sbraitone ma simpatico. Tono: …".
- **Robot**: voce Gideon `1ad38ba4-9cc4-4f2f-9fde-b0fefdf67ae5`, Seed. voice_style: "Robot di latta romano: voce metallica, piatta e scandita a sillabe, con accento romano, simpatico. Tono: …".
- **Voce clonata del barcarolo**: element `6a6b0f4e-5bfa-4c0c-aa05-807b1a361798`, ElevenLabs v4. File B01-B04 e B15-B25.
- **Vecchio (Cap. 2)**: vedi `voci.md` (clone + ElevenLabs v4).
- **Barman (Cap. 2)**: Alistair `d9d5c263-f84e-4752-97b5-3750fcc6fd2f`, "Robot barman a forma di macchina del caffè anni Cinquanta: voce metallica e cortese, da maggiordomo d'altri tempi, scandita, leggero accento romano." (effetto robot nel gioco grazie alla B di BM).
- **Ragazzo (Cap. 2)**: Miles `e18664a7-ee4f-5273-acf8-533eb24cd366`, "Ragazzo romano di vent'anni, coatto e scocciato, fortissimo accento romanesco, voce giovane e svelta." (+ "Tono: esclamato, sorpreso o arrabbiato." per le urla).
- Il duello del cabinato NON è doppiato, per scelta di Fabio.
- **Volumi**: voci a −16 LUFS; `snd/robot.mp3` a −20 LUFS; voce R con gain 0.55.
- **Mamma**: ElevenLabs v4, voce Nora `d081b915-6623-4a44-bacf-80d0f1c90a03`, poi ffmpeg `asetrate*0.944, atempo 1.04, vibrato f=5.5 d=0.06`.
- Post-produzione: ffmpeg `silenceremove` (inizio e fine), `loudnorm I=-16`, mono 44,1 kHz a 64k. Limite Higgsfield: 8 generazioni contemporanee.
- Le virgolette « » nel testo mandato a Seed fanno saltare pezzi di frase: toglierle dal prompt (la chiave di `VOX` resta il testo esatto). Controllo: caratteri al secondo (sospetti sopra 18) e trascrizione con faster-whisper.
- Prefissi: P, C, R, B, M, RC, SP, V (vecchio), BM (barman), G (ragazzo: non R, che darebbe l'effetto robot). **Ultimi usati (8 dic): P304, C20, R25, B25, M01, RC06, SP04, V38, BM16, G34.** Ogni nuova battuta va in `VOX`.
- **Pacchetti voce (dal Cap. 2)**: un file per personaggio (`snd/voci/c2p.mp3`, `c2v`, `c2b`, `c2g` = mp3 interi messi uno dopo l'altro). `VIDX` = ID → [pacchetto, byte di inizio, lunghezza]; `vbLoad`/`vbAll` li scaricano entrando in approdo, ponte, bar_*, POV del bar, mappa, e in `applyState` (`CAP2(id)`); `voice()` crea un Blob dal pezzo e lo suona. Per i capitoli nuovi: un pacchetto per personaggio e capitolo, mai file singoli.

## Scelte di design
- Web invece di AGS o Godot: il codice lo scrive Claude, storia e grafica le cura Fabio.
- Stile Simon del 1993. Il risveglio è alle 12:30, con la partita alla radio.
- Interfaccia in legno anni '90, 3 medaglioni, 6 nicchie, font Jersey 15. Niente "tieni premuto"; battute comiche per le scelte sbagliate; enigmi sugli oggetti in soggettiva, mai in finestre modali.
- Diritti: niente nomi reali di squadre o marche, niente canzoni protette; eccezione voluta da Fabio: il nome "Monkey Island" sul cabinato (grafica originale).
- Salvataggio automatico + taccuino; più avanti un codice di salvataggio stile anni '90.
- **Loop (proposta)**: taccuino che resta tra i giri; oggetti che tornano al loro posto; orologio che avanza; bacheca della notte.

## Mappa (12 dic 2026)
- Un solo disegno `img/mappa.webp` (1376×768, con Navona dipinta). Hotspot nella stanza `mappa`; `MAPL` = nome + segnalino dei luoghi raggiungibili (tutti scritti); `MAPFOG` = nuvole pixelate (disegnate col codice) sulle zone ancora da scoprire, ognuna con la sua condizione `on`. Per sbloccare un luogo: hotspot + riga in `MAPL` + togliere/condizionare la nuvola. Per allargare la mappa serve disegnare altre zone con Nano Banana (si allarga a destra/in alto).
- Mappa a tutto schermo: aprendola sparisce la barra laterale (`body.mapfull`) e compare «Chiudi mappa» (`#mapclose`), che riporta nella stanza di partenza (`MAPBACK`).
