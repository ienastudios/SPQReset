# S.P.Q.Reset — Cap. 3, ritocchi del 9-11 dic (prevalgono su `cap3_colosseo.md`)

Versione «v. 11/12/2026 15:55». Checkpoint del Cap. 3 registrati di nuovo con `tools/cap3_record.py`.

## Ufficio comunale (burocrazia «a fasi», idea di Fabio)
- «Vorrei contestare il censimento di un gladiatore.» → «Quale soggetto?» → «Remo. Il gladiatore che sta davanti al Colosseo.» → censimento regolare, si può chiedere la riclassificazione come installazione temporanea (`contesta`) + premio (buono).
- «Come faccio a dimostrare che è un'installazione temporanea?» → serve un certificato che non è un reperto antico (`certNeeded`). NON nomina l'armatura.
- Il sostituto si scopre SOLO consegnando il certificato (permesso + `regole`): «E non potevate dirmelo la prima volta?» → «informazioni erogate per fasi successive»; poi le domande sul sostituto.
- Domenica: risposta satirica (l'IA non timbra il cartellino; personale umano «ottimizzato», pensione anticipata).
- Note: `contesta`, `cert`, `regole` (ora solo il sostituto). Negozio: domanda sul certificare l'armatura solo con `certNeeded && armVista`.
- Display dei numeri: 7 segmenti col codice su tela piccola (griglia 2,3), inclinati `sh=.3`, nel quadrilatero `DISP_Q` (`dispDraw`).
- Banco davanti al funzionario: `BANCO_S` sul bordo vero del banco. Zona `sedie_s` ristretta.

## Chiromante
- Distrazione del gatto solo con `provaDita && riflesso && olio`. Domande ripetibili con `keep:true`.
- Al ritorno dopo la sfera unta dice solo «Macché carezza: m'ha pure soffiato.». Allo specchietto solo la battuta dei sette anni di disgrazia.

## Turisti e indizio della spada (Fabio)
- Turisti a SINISTRA di Remo: `LEI` (433,694), `LUI` (540,700), non specchiati. Remo guarda i turisti e si gira verso il protagonista quando ci parla (`!remoVersoP()`); il protagonista parla con Remo da destra (`w:[1000,690]`).
- Indizio: tornando dalla foto (`tp_back`) parte `spadaGag`: i turisti non capiscono l'italiano, quindi deve spostarsi Remo sul piedistallo.
- Flash periodico della foto e piccola animazione dei turisti (`turFlash`, ciclo `TUR`).

## Remo sul piedistallo (10-11 dic)
- Salita con lo sprite `remo_cl` (3 pose): keyframe `K=[[805,650,0,0],[842,585,1,.45],[878,495,2,.85]]` in `remoSale`; Remo in cima a (888,470).
- Foto del turista dopo la salita: `pov_tel2` (da job `0f2602bc-d0f1-40f9-a135-6cb9e93d72cc`, contenuto abbassato di 66 px così la spada sta tutta sotto la barra grigia). Approvata da Fabio.

## Inventario
- `invClean()` (chiamata da `renderInv`): toglie gli oggetti degli enigmi risolti anche dai salvataggi vecchi: `big`, `cuffie`, `etichetta`/`buono`, cartoline, `specchio`, `olio`, `permesso`, `numero`. Restano telefono e foto (Fabio deve dire se togliere la foto).
- Icona delle cuffie rifatta (job `a2276e42-a03d-4f16-be2c-fe0ec259e472`), cella 6 di `items.webp`.

## Colosseo
- Uscita a sinistra `verso_bar` → `bar_fuori` (170,622). Davanti al bar tutto il vicolo è cliccabile.

## Specchietto e gatto (minigioco)
- Niente zone al sole/ombra. Regola spiegata da gattara e nota `lucetta`: il gatto salta sulla lucetta se è «in alto e vicina», un salto alla volta.
- Indizi `GHINT` dopo un tentativo sbagliato: dice dove guarda il gatto (muretto → cartellone → cima del cartellone → tombino).
- Percorso `GORD=['scatola','muro1','muro2','cartellone','tombino']`, `GPOS` scatola [1915,646], muro1 [1540,452], muro2 [1352,452], cartellone [1266,236], tombino [790,660].
- Salto `gatSalta` (foglio `gatto_j`); piccione sul cartellone, lucetta negli occhi → vola via.
- Tombino solo con Remo sul piedistallo → `nuovoMonumento`. Checkpoint «Cap. 3: gatto sul cartellone».

## In sospeso
- Dopo la salita, chiedere a Remo della sera prima: «finché non trovi un sostituto non posso andarmene, mi fanno la multa uguale». Proposta per giustificare il gatto (in attesa di Fabio): Remo «uno che fotografano più de me», gag dei turisti «Neko! Neko!», conferma della gattara.
