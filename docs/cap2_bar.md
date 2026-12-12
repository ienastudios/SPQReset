# S.P.Q.Reset — Capitolo 2: Bar Sottosopra (design)

Aggiornato: 8 dic 2026. Stato del codice → `riferimento.md`.

## Trama della scena
Il protagonista (senza nome) torna al suo bar per trovare chi l'ha visto la sera prima. Ne esce con una foto e una scoperta: quella notte al Sottosopra c'è stato **due volte** (la seconda lei cercava una puntina). Lei ha nascosto la foto dietro il menù del corridoio e ci ha rimesso sopra la puntina rossa. **La foto (decisa da Fabio l'8 dic)**: di notte davanti al Colosseo, tre persone affiancate, stesse proporzioni e stessa altezza della testa: a sinistra un gladiatore di strada, al centro il protagonista con l'imbragatura, a destra **lei** (capelli lunghi scuri e mossi, vestito rosso), con **la faccia coperta dalla bruciatura del flash** (indizio sull'aliena) → porta al Colosseo.

## Catena obbligata degli enigmi
Vecchio e valzer → jukebox bloccato → colpo del barman → **gettone sotto il secondo bicchiere** → cabinato e guasto → **cassetta, interruttore e cuffie** → domanda al ragazzo → testimonianza → menù con la puntina rossa (solo dopo la testimonianza) → foto → Colosseo. Niente si salta. Il duello sul cabinato riparato è facoltativo. **La lampada** (vecchio passo "foto con la luce dritta") non serve più: da decidere con Fabio se toglierla o darle un altro ruolo.

## Percorso
Banchina di Ponte Sisto → scale del porticciolo → **davanti al bar** → porta → **bancone**; dal bancone: **corridoio dei bagni** (porta sotto l'insegna WC, dietro il vecchio; la prima volta «Permesso.» / «Passa, passa. Tanto io da qui nun me movo da trent'anni.») e **saletta** (arco a destra). Davanti al bar: vicolo a sinistra (dopo la foto porta al Colosseo) e lungotevere a destra.

## Coerenza tra le stanze (regola di Fabio)
Ogni passaggio deve essere uguale visto dai due lati (forma, materiale, luce, misura rispetto al protagonista). Per correggere uno sfondo esistente usare **Nano Banana 2.1** con lo sfondo come riferimento (e la stanza vicina come secondo), poi incollare solo la zona cambiata.
Sfondi (job Higgsfield): bar_fuori `0296d909-f6f6-4560-b8d0-09c64b73f278`; bar_banco `20ded64c-93a4-4ac1-8173-bc19204ef4e9` (sgabelli dell'angolo tolti con Nano Banana `b734416e…`); bar_saletta `3b02452e-a7a7-4e3a-911c-0dc3c0ffabc5` (senza sedia: la sedia è uno sprite; placca dell'interruttore spostata a mano (x 392-425, y 388-445)); bar_corridoio `9d50bc42-4139-4a53-b681-9f1f3b4b64ae` (menù con puntina rossa `2fdb5565…`; dopo: menù storto `e5194528…` = `bar_corridoio2`); jb_pov `04922fe3-7dfb-43e9-b09f-3c3022c58740`; cab_pov `360369fd-90a4-4cd2-9d8d-b69bfedd1c75`; menu_pov base `8868d076-220d-44d8-8ef4-d1047c024c6c`; **foto a tutto schermo** `foto_big` = Nano Banana `9023934a-1570-44fa-b823-9b149eef6871` (riportata a griglia 4 px). La stessa foto è incollata in piccolo sulla parete (`menu_pov3`, riquadro x 640-744, y 167-272) e nell'icona dell'inventario (cella 8).

## Personaggi
- **Barman robot** (`fb1ad077…`): dietro al banco, segue il cliente.
- **Vecchio** (foglio `cab34495-ac4d-41bd-920d-227bb43d4801`): ottant'anni, coppola, giacca di velluto marrone, gilet, baffoni bianchi; viene al bar **da trent'anni**; la moglie era **Iolanda** (IOL sul cabinato). Siede allo sgabello d'angolo vicino all'ingresso. Due bicchieri sul piano d'angolo del banco, in scala reale.
- **Ragazzo con le cuffie** (foglio `ee5957bc-1e9e-4d74-a8fb-995a16289172`): felpa verde militare scolorita, spilla rossa sbiadita, cuffie, rasato ai lati. Sprite: `rag_sit` (4), `rag_std` (2), `rag_walk` (6), `rag_work` (4); oggetti `cassetta_c`, `cassetta_a`, `cuffie_s`. Base Nano Banana 2.1 `4d6074ed-40a9-4358-ad86-33e07e492def`.
- **Lei**: capelli lunghi scuri e mossi, vestito rosso; nella foto la faccia è bruciata dal flash.

## Enigmi
1. **Barman**: non risponde alle domande; si ordina toccando il sottobicchiere ("Il solito?"). Dall'ultimo sgabello il braccio arriva lungo e dà una botta al jukebox (indizio).
2. **Vecchio e jukebox** (in soggettiva): il vecchio chiede «er disco nostro». Indizi: «Lei girava sempre er disco, quelli belli stavano sul lato B»; guardando il secondo bicchiere batte tre colpi (valzer); «al terzo passo toccava girà, sennò annavamo a sbatte contro er frigo». Risposta **B3 «Il tavolo vicino al frigo»**, trappola A2.
   Dischi: A1 Prima corsa (marcia), A2 Fino a domani (valzer), A3 Piove a Testaccio (lento); B1 Una rosa al binario (tango), B2 A serranda giù (lento), B3 Il tavolo vicino al frigo (valzer).
   Battute sui dischi sbagliati: A1 «Questa è pe' dormì, no pe' ballà. Mica stamo ar 2 giugno.» · A2 «Er passo è quello. Er lato no. Lei girava sempre er disco.» · A3 «Co' 'sta lagna s'addormenta pure er bicchiere.» · B1 «Questa era de mia moglie.» Pausa. «Io t'ho chiesto quell'altra.» · B2 «Questa la mettono quanno ce cacciano. Nun porta bene.»
   Il lato B si pianta: «Quello se blocca. Lei c'aveva er trucco», poi «Se metteva sempre all'ultimo sgabello». Soluzione: ordinare dall'ultimo sgabello → sequenza "Il colpo". Dopo il valzer: «Così faceva lei. Se sedeva lì apposta.»
   **Ricompensa**: sposta il secondo bicchiere e sotto c'è un **vecchio gettone del bar**: «Era suo. Ogni sera ce giocava, a quer coso de pirati. Io nun ce so' mai stato bono. Tiettelo.» Poi: «Chiedi a quella zecca laggiù.»
3. **Cabinato** (in soggettiva, tributo a Monkey Island con grafica originale): funziona solo a gettoni. Col gettone: il comando «Parla con» resta incastrato, il pirata volta le spalle.
   **Dopo la riparazione**: **duello a insulti** (`duelStart`, `duelPick`, `drawDuel`, `DUEL`, `DUEL_R`, zone `duel_0..2`), si perde sempre → GAME OVER → **classifica** (flag `classifica`, nota `simboli`, tabella `SCORES`), intestazioni POS./DATA/NOME/PUNTI, evidenziate due righe:
   - 1° IERI — nome in **simboli alieni** — **999.999.999** (fascia verde)
   - 2° 23/11/1997 IOL 12.450 · 3° 08/03/1996 GIG 11.900 · 4° 30/06/1995 PAP 10.350 · 5° 17/09/1994 ROB 9.800 · 6° 02/12/1993 FRA 8.720 · 7° 21/04/1992 ZAC 7.150 · 8° 11/01/1991 MAX 5.600
   - «· · ·» poi **12.234° OGGI AAA 000** (fascia rossa).
   Insulti originali: «Combatti come un piccione sul Lungotevere!» · «Co' 'sta spada nun tagli manco la pizza bianca!» · «Sei più lento dell'autobus a piazza Venezia!» (risposte e repliche in `DUEL_R`).
4. **Ragazzo**: con le cuffie ignora tutto. Si apre la **cassetta degli attrezzi** → «Aho! Giù le mani da lì!», lascia le cuffie sulla sedia e va a sistemarla, **girato verso la sala**: «E nun te move, che te vedo.» ~5 secondi.
   - Cuffie toccate con la luce accesa: «Ahò! Quelle so' mie.» «C'ho l'occhi pure de dietro.» → «Se non ci vedesse...» (nota `occhio`).
   - **Interruttore** spento mentre lui sistema → **buio**; al buio si prendono le cuffie. Dopo ~4 s va a tentoni, inciampa (**SDENG!**), riaccende.
   - Poi cerca le cuffie e ascolta → ripara il cabinato e racconta: «Pure ieri volevi parlà con una che nun te sentiva… Siete passati due volte. La seconda lei cercava una puntina: le ho dato quella rossa che teneva su er menù.»
5. **Parete delle foto**: dopo la testimonianza, mano sul menù → **soggettiva** a fotogrammi: la mano toglie la puntina, il menù scivola, dietro c'è la **foto** → oggetto `foto`, a tutto schermo (`fotoView`): «Ieri sera sono stato al Colosseo.»
- Altro indizio possibile sull'aliena: in uno specchio dietro il bancone lei non si riflette. Oblò dietro il bancone: tenerlo o specchio (da decidere).

## Asset da fare
- Voci delle battute nuove (interruttore, corridoio, menù, duello, foto).
