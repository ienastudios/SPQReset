# Registra i checkpoint giocando davvero, dal risveglio alla testimonianza del ragazzo (Cap. 1-2).
# Uso: servire una COPIA di test del gioco (con window.__ev nel blocco dello script) su http://localhost:8765,
# poi: python3 tools/record_checkpoint.py  -> out/cprec_all.json
# Chrome: Playwright usa il suo Chromium; per usarne un altro: CHROME=/percorso/chrome
import asyncio,json,sys,os
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    pg=await b.new_page(viewport={'width':1376,'height':1000})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/index.html')
    await pg.evaluate("localStorage.clear();localStorage.setItem('cc_audio','off');localStorage.setItem('spqreset.devopts',JSON.stringify({fast:true,quick:true}))")
    await pg.reload();await pg.wait_for_timeout(1500)
    E=lambda c: pg.evaluate(f"window.__ev({json.dumps(c)})")
    async def until(c,ms=30000,what=''):
      t=0
      while t<ms:
        if await E(c):return True
        await pg.wait_for_timeout(80);t+=80
      print('TIMEOUT',what or c);await pg.screenshot(path='out/rec_fail.png');print(await E("JSON.stringify({room:S.room,busy,inv:S.inv,f:Object.keys(S.f),phase:RADIO.phase})"));sys.exit(1)
    IDLE="!busy&&!CUT&&dlgEl.hidden&&!P.path&&!skip&&!RG.busy&&talkEl.hidden"
    async def idle(w=''):await pg.wait_for_timeout(150);await until(IDLE,40000,'idle '+w)
    H=lambda room,id:f"ROOMS.{room}.hot.find(h=>h.id==='{id}')"
    async def act(room,id,verb):
      await idle(id);await E(f"act({H(room,id)},'{verb}');0");await pg.wait_for_timeout(120)
    async def use(item,room,id):
      await idle(id);await E(f"setVerb('usa');sel='{item}';act({H(room,id)});0");await pg.wait_for_timeout(120)
    async def ask(*qs):
      for q in qs:
        await until("!dlgEl.hidden",40000,'menu per '+q)
        ok=await E(f"(()=>{{const b=[...dlgEl.querySelectorAll('button')].find(b=>b.textContent.startsWith({json.dumps(q)}));if(b){{b.click();return true}}return false}})()")
        if not ok:print('DOMANDA NON TROVATA',q,await E("[...dlgEl.querySelectorAll('button')].map(b=>b.textContent).join(' | ')"));sys.exit(1)
        await pg.wait_for_timeout(120)
    REC={};ORDER=[]
    async def snapcp(k,name):
      await idle(k);await E('checkNotes(true);0');REC[k]={'name':name,'S':await E("snap()"),'notes':await E("NOTE.slice()")};ORDER.append(k)
      print('OK',len(ORDER),k,'|',REC[k]['S']['room'],'| inv',REC[k]['S']['inv'])
    async def ads():
      await until("RADIO.phase!=='partita'",180000,'pubblicità')
    # ---- Prologo e Capitolo 1 ----
    await E("newGame();0");await until("S.f.sveglio",60000,'risveglio')
    await snapcp('sveglio','Sveglio in cabina')
    await act('cabina','specchio','guarda')
    await use('tel','cabina','presa');await until("S.f.carico")
    await snapcp('carico','Telefono carico')
    await act('cabina','porta','vai');await until("S.room==='ponte'")
    await snapcp('ponte','Primo giro sul ponte (canta)')
    await act('ponte','robot','parla');await ask('Scusi! Lei mi ha visto','Niente, continua')
    await act('ponte','portat','vai');await until("S.room==='timon'")
    await until("RADIO.phase==='partita'",180000,'partita')
    await act('timon','capitano','parla');await until("S.f.dito")
    await snapcp('capitano','Dal capitano (aspetta la pubblicità)')
    await ads();await act('timon','capitano','parla');await ask('Come sono arrivato')
    await until("has('big')",40000,'biglietto')
    await snapcp('biglietto','Biglietto in tasca')
    await ads();await act('timon','capitano','parla');await ask('Mi può lasciare a Trastevere','Niente, grazie')
    await act('timon','timoniere','parla');await ask('Puoi lasciarmi a riva','E se consumassi','Niente, continua')
    await snapcp('obiettivo','Obiettivo: scendere a riva')
    await act('timon','portap','vai');await until("S.room==='ponte'")
    await act('ponte','cassetta','guarda');await act('ponte','cassetta','mano');await until("S.f.lucchetto")
    await snapcp('lucchetto','Cassetta chiusa trovata')
    await act('ponte','robot','parla');await ask('Hai tu la chiave','Niente, continua')
    await snapcp('patto','Patto col barcarolo')
    await act('ponte','robot','parla');await ask('Ti aiuto con la rima',"Pe' parlatte",'Niente, continua')
    await until("S.f.rima")
    await snapcp('rima','Rima risolta')
    await idle();await E(f"setVerb('mano');act({H('ponte','salvagente')});0");await pg.wait_for_timeout(200);await E(f"act({H('ponte','corda')});0");await until("S.f.salvPreso")
    await snapcp('salv','Salvagente con corda')
    await use('salvc','ponte','robot');await until("S.f.ringDeck",40000,'lancio')
    await snapcp('deck','Chiave sul ponte')
    await act('ponte','chiavedeck','mano');await until("has('chiave')")
    await snapcp('chiave','Chiave in tasca')
    await act('ponte','cassetta','mano');await until("S.f.cassetta")
    await act('ponte','cassetta','mano');await until("has('cav')")
    await snapcp('cavo','Cavo in tasca')
    await act('ponte','portat','vai');await until("S.room==='timon'")
    await use('cav','timon','radio');await until("S.f.radioCavo")
    await snapcp('radio','Cavo attaccato alla radio')
    await idle();await E(f"setVerb('mano');act({H('timon','cavoterra')});0");await pg.wait_for_timeout(200);await E(f"act({H('timon','timoniere')});0")
    await until("S.room==='approdo'&&S.f.mappa",60000,'approdo')
    await snapcp('approdo','Approdo a Ponte Sisto')
    await idle();await pg.evaluate("document.getElementById('mapbtn').click()");await until("S.room==='mappa'")
    await snapcp('mappa','Mappa di Roma')
    # ---- Capitolo 2 ----
    await idle();await E("act(ROOMS.mappa.hot.find(h=>h.node==='bar'),'vai');0");await until("S.room==='bar_fuori'")
    await snapcp('fuori','Cap. 2: davanti al Bar Sottosopra')
    await act('bar_fuori','porta_bar','vai');await until("S.room==='bar_banco'")
    await snapcp('banco','Cap. 2: al bancone, prima di parlare col vecchio')
    await act('bar_banco','vecchio','parla')
    await ask('Viene spesso','In due?',"Com'era sua moglie",'Ieri sera','Come si chiama','Che ballo era','Arrivederci')
    await snapcp('disco','Cap. 2: il vecchio vuole il disco (dialogo fatto)')
    await act('bar_banco','jukebox','mano');await until("S.room==='jb_pov'")
    await act('jb_pov','jb_B3','mano');await until("S.f.jbJam")
    await act('jb_pov','jb_back','vai');await until("S.room==='bar_banco'")
    await act('bar_banco','vecchio','parla');await ask('Il jukebox si è piantato','Che trucco aveva','Arrivederci')
    await snapcp('jam',"Cap. 2: jukebox bloccato, il trucco dell'ultimo sgabello")
    await act('bar_banco','sotto2','mano');await until("has('gettone')",40000,'gettone')
    await act('bar_banco','arco','vai');await until("S.room==='bar_saletta'")
    await snapcp('saletta','Cap. 2: col gettone in saletta')
    await act('bar_saletta','cabinato','mano');await until("S.room==='cab_pov'")
    await act('cab_pov','cab_gettoniera','mano');await until("S.f.guasto")
    await act('cab_pov','cab_cartello','guarda');await until("S.f.cartello")
    await act('cab_pov','cab_back','vai');await until("S.room==='bar_saletta'")
    await act('bar_saletta','cassetta','guarda');await until("S.f.saetta")
    await act('bar_saletta','ragazzo','parla')
    await snapcp('guasto','Cap. 2: guasto visto, ragazzo con le cuffie')
    await act('bar_saletta','cassetta','mano');await until("RG.mode==='tidy'&&!busy")
    await E(f"act({H('bar_saletta','cuffie_sedia')},'mano');0");await until("S.f.rgOcchio");await until("!RG.busy&&RG.mode==='sit'",30000,'torna seduto')
    await act('bar_saletta','cassetta','mano');await until("RG.mode==='tidy'&&!busy")
    await E(f"act({H('bar_saletta','interruttore')},'mano');0");await until("BUIO.on&&!busy")
    await E(f"act({H('bar_saletta','cuffie_sedia')},'mano');0");await until("has('cuffie')")
    await until("S.rg==='search'&&!RG.busy",40000,'cerca le cuffie')
    await snapcp('cuffie','Cap. 2: cuffie prese, il ragazzo le cerca')
    await act('bar_saletta','ragazzo','parla');await ask('Cerchi qualcosa','Il cabinato si è bloccato')
    await until("S.f.testimone&&!RG.busy",60000,'testimonianza')
    await snapcp('testimone','Cap. 2: testimonianza del ragazzo')
    os.makedirs('out',exist_ok=True)
    json.dump({'order':ORDER,'rec':REC},open('out/cprec_all.json','w'),ensure_ascii=False)
    print('errs',errs);await b.close()
asyncio.run(main())
