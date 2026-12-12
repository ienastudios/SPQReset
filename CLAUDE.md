# S.P.Q.Reset — istruzioni per Claude (leggere sempre per primo)

Gioco punta e clicca di Fabio. Questo file sostituisce il doc di progetto della chat (`claude/SPQReset_progetto.md`, fermo all'11 dic 2026). Dettagli tecnici in `docs/` (aprirli SOLO quando servono).

## Dove vive il gioco
- **Questa cartella è il gioco**: `index.html` (tutto il motore), `img/`, `snd/`, `fonts/`. Si apre servendo la cartella: `python3 -m http.server 8000` → http://localhost:8000 (serve un'origine http per localStorage).
- **Git**: questo repository è SOLO del gioco. Lavorare solo dentro questa cartella. Mai toccare altri repository di Fabio (es. `~/Developer/Luchador`), mai `git config --global`, mai cambiare il remote senza chiederlo.
- **Pubblicazione** (sostituisce la regola «pubblica l'artifact dopo ogni modifica»): dopo ogni modifica approvata → aggiornare `#ver`, commit con messaggio in italiano, `git push`. Se il repo ha GitHub Pages attivo, il push pubblica il gioco al link di Pages. Non chiedere conferma per commit e push dei lavori che Fabio ha chiesto.
- **Versione visibile**: in basso a destra «v. GG/MM/AAAA HH:MM» (`<div id="ver">`), ora di Roma reale (`TZ=Europe/Rome date '+%d/%m/%Y %H:%M'`), mai stimata.
- **Vecchio artifact** su claude.ai (slug `bbfb1e20-4e8f-42f9-80ce-6c2bdfeb5513`, «v. 11/12/2026 15:55»): da qui in poi NON è più la fonte. La fonte è questo repo.
- **Da fare subito**: manca `snd/voci/c2p.mp3` (pacchetto voci del protagonista, Cap. 2, ~6 MB: era troppo grande per l'esportazione). Senza, le battute del protagonista del Cap. 2 restano mute. Ricostruirlo (vedi `docs/riferimento.md` → Pacchetti voce, `VIDX`) o farlo scaricare a Fabio dall'artifact.

## Come parlare a Fabio
- **Risposte brevi e concise, sempre.** Il testo lungo non lo legge. Poche righe, niente dettagli tecnici se non li chiede.
- Non dargli sempre ragione: se una richiesta non ha senso o si può fare meglio, dirlo.
- Per cambi di posizione/prospettiva/grafica: prima un'**anteprima** (immagine composta), poi applicare dopo il suo via. Se chiede esplicitamente una modifica («elimina…», «fai…»), farla subito e bene.
- **Ogni immagine nuova va confermata da Fabio prima di usarla.** Mandare 2 versioni affiancate col protagonista messo per la scala, consigliarne una.
- **Enigmi: non spoilerare la soluzione nelle battute** (al massimo «c'è qualcosa che non mi convince»).
- Quando Fabio chiede di parlarne prima, discutere e aspettare il suo via.

## Higgsfield (immagini, video, audio)
- Si usa come prima: il connettore Higgsfield dell'account claude.ai compare da solo in Claude Code. Se manca: `claude mcp add --transport http higgsfield https://mcp.higgsfield.ai/mcp` e login.
- **Immagini SEMPRE con Nano Banana 2.1** (`nano_banana_2_1`), anche per modificare sfondi. Niente Seedream.
- Ora i file sono sul Mac: si può provare a caricare immagini locali come riferimento (prima l'upload dal sandbox era bloccato e si usavano solo job id). Gli id dei job si trovano con `show_generations` (type image, size 100).
- Prompt per Fabio (se li chiede): immagini → Nano Banana Pro su higgsfield.ai; video → Kling su higgsfield.ai. Niente impostazioni fuori dal prompt, niente prompt negativi.

## Regole di Fabio sulla grafica
- **Rispettare sempre geometria, prospettiva e colori della scena. Le aggiunte non devono notarsi.** Mai disegnare oggetti col codice sopra gli sfondi: si modifica lo sfondo con Nano Banana (riferimento = sfondo) e si incolla nello sfondo vero SOLO la zona cambiata, con correzione media del colore sull'anello attorno e bordo sfumato. Poi si controlla lo zoom. (Scritte e giochi DENTRO uno schermo, come il cabinato o il pannello LED, e le luci si fanno col codice.)
- **Oggetti in scala reale** (un bicchiere ≈ mezza testa) e alla stessa densità di pixel (~2,3 px per pixel d'arte); poggiati sul piano del mobile, mai a cavallo di un bordo. Niente aloni chiari attorno agli sprite. Mai più dettaglio del resto del gioco.
- **Scala dei personaggi controllata sui mobili dello sfondo.** Se uno sfondo largo è disegnato con scale diverse, la scala cresce con x (`xk`).
- Anche dentro le immagini (foto, quadri) le persone hanno proporzioni coerenti; niente esce dalla cornice.
- Nessun doppione tra sfondo e sprite.
- Nelle schermate (es. la classifica) si evidenzia solo ciò che conta, con intestazioni di colonna.
- **Animazioni d'ambiente**: stesso stile, proporzioni giuste. Luci, acqua, fumo, polvere: col codice usando i pixel dello sfondo, alla griglia dei pixel d'arte. Oggetti che si muovono: sprite Nano Banana riportati alla griglia.
- **Soggettive**: dagli occhi del protagonista, sfondo coerente con dove guarda. I personaggi restano nei loro posti logici.
- Sprite: mai piedi o parti tagliate; cambiando posa un personaggio non si sposta (piedi fermi). Chi lavora su un oggetto è girato verso l'oggetto.
- **Mobili in primo piano davanti ai personaggi**: si ritagliano dallo sfondo e si disegnano dopo i personaggi.
- **Non spostare elementi degli sfondi senza chiedere.** Le scene devono combaciare; prospettiva corretta (più vicini = più grandi).

## Regole di Fabio sui testi e sul gioco
- Mai «réclame»: sempre **«pubblicità»**.
- **Il protagonista non ha nome**: non usarlo mai, nemmeno come iniziali. Parla italiano standard; gli altri romani possono parlare romanesco.
- Il robot canta appena esci la prima volta sul ponte.
- **Niente finestre modali per usare oggetti o risolvere enigmi**: ogni rebus su un oggetto si gioca in un **dettaglio in soggettiva (POV)** con i comandi cliccabili sull'immagine; le azioni nel POV come «animazione fotografica» (fotogrammi fissi con dissolvenza).
- **Dialoghi** col menu di domande del Cap. 1, stile Monkey Island. Prima di aprire il menu il protagonista saluta sempre (`INTRO`/`introLine`, Cap. 3 `INTRO3`/`introLine3`). Domande già fatte al 30% solo se la risposta oggi sarebbe la stessa (`uk`). Un'opzione che cambia stanza ha `end:true`. Un personaggio non nomina mai cose che il giocatore non conosce ancora.
- **Logica sempre valida**: se mentre il personaggio cammina l'utente clicca altrove, cambia azione (a meno che l'azione non sia già completata).
- **Posizione del protagonista**: guardando, prendendo o parlando sta SEMPRE DI LATO all'oggetto/personaggio, mai davanti; mai sopra le cose (`walk`, `block`, `routeAround`, `walkSeq`).
- **Oggetti già usati per enigmi risolti non restano nell'inventario** (`invClean`).
- UX: dai dialoghi si esce cliccando sulla scena; un clic sulla persona con cui si parla non fa nulla (`ACT_H`). Niente «tieni premuto». Battute comiche per le scelte sbagliate.
- **Luoghi con porta**: prima si arriva DAVANTI (facciata), poi si entra; uscendo si torna davanti alla porta.
- Enigmi di un capitolo = **catena obbligata**. Enigmi di distrazione: il primo tentativo fallisce in modo comico. Azioni a tempo ok.
- **Voci**: quelle dei nuovi personaggi le sceglie Fabio; il protagonista parla identico al Cap. 1 (stessa voce e tonalità), con la differenza tra dialogo e pensiero. Prima si rifiniscono i testi, l'audio si genera alla fine. Si suonano con la Web Audio (`vBuf`, cache `VAB`).
- **Font: Jersey 15** (OFL, in `fonts/`). `font-synthesis:none`, niente legature.
- Il cabinato «Monkey Island» è un tributo voluto da Fabio (nome sì; grafica, pirata e insulti originali). Niente altri nomi reali di squadre, marche, canzoni protette.
- **Telefono**: Fabio gioca spesso dall'iPhone in orizzontale. Tutto ciò che si clicca sta nello schermo e ≥ 24 px dal bordo basso; menu delle domande su due colonne oltre 5 domande. Ogni nuova UI va provata anche a 859×330 e 844×390 con tocchi veri.
- **Pannello sviluppatore**: 5 tocchi rapidi sulla versione in basso a destra o nell'angolo in alto a sinistra (entro 4 s); sul computer Maiusc+D.
- **Checkpoint = stato vero del gioco**, registrati da una partita automatica (`tools/record_checkpoint.py`, `tools/cap3_record.py`), mai scritti a mano. Dopo ogni modifica a storia, dialoghi, enigmi o posizioni: rilanciarli. Se lo script si blocca, la storia ha un buco.

## Test (prima di ogni commit che tocca il gioco)
- `node --check` sullo script e un test Playwright mirato con **clic veri** e **screenshot delle stanze con i personaggi** (appoggi, scala, prospettiva, verso, piedi), con le immagini vere.
- Lo script del gioco è un blocco `{…}`: in una COPIA di test (cartella `test/`, ignorata da git) si aggiunge `window.__ev=c=>eval(c);` DENTRO il blocco, prima di `window.__spq=`. Mai nel file pubblicato.
- Nel test: `localStorage` `cc_audio=off` e `spqreset.devopts={"fast":true,"quick":true}`. Dopo un cambio di stanza aspettare ~1 s. Gli errori async: ascoltare `unhandledrejection`.
- Gli script in `tools/` sono stati scritti per il sandbox Linux (`/usr/bin/google-chrome`, `/home/claude/...`): sul Mac adattare i percorsi (Playwright con il suo Chromium).
- Ogni battuta del protagonista detta ad alta voce senza voce registrata va in `SAYS` (Cap. 3: `sp(t)`). Ogni nuovo indizio ha la sua nota in `NOTES`. Nel messaggio a Fabio dire quale checkpoint usare.

## Fine sessione
- Aggiornare in poche righe la sezione «Stato» qui sotto e, se serve, i doc in `docs/`. Commit.
- **Riassunto della storia**: quando si chiude un capitolo va aggiornato il doc «S.P.Q.Reset — La storia fin qui» (Claude Docs, id `cafbf1dc-4dcb-42d9-80fb-564729abc30b`). Se da qui non è raggiungibile, scrivere il nuovo capitolo in `docs/storia_da_aggiornare.md` e dirlo a Fabio. Tono: racconto breve, niente dettagli tecnici, nessun nome per il protagonista.

## Il gioco
Punta e clicca alla Monkey Island (3 medaglioni occhio/mano/bocca, inventario, «usa X con Y», dialoghi), pixel art stile Simon the Sorcerer 1993, web, giocabile da link e su telefono in orizzontale. Roma ucronica governata dall'AI, satirica.

**Storia.** Un romano sui trent'anni (senza nome) si risveglia su un battello sul Tevere, con un'imbragatura da paracadutista e nessun ricordo. Deve ricostruire la notte, in un loop di 24 ore in cui conserva solo ciò che sa. Nel finale la donna della notte è un'aliena (il protagonista non lo sa né lo sospetta). Il loop fa da prova che il mondo è una simulazione. Altri personaggi previsti: spaccone di rione, macellaio, centurione.
**Indizi sull'aliena già nel gioco**: il capitano l'ha trovato sul ponte «già lì»; il rossetto sul colletto brilla; sul cabinato il record di ieri è firmato con simboli alieni, 999.999.999 punti; nella foto del Colosseo il flash le ha bruciato la faccia. Nel Cap. 3 nessun indizio nuovo: nelle foto di Remo lei è sempre di spalle.
**Lei**: capelli lunghi scuri e mossi, vestito rosso corto.
**Da aggiungere**: non si riflette (specchio), il gatto va da lei, drink di colore inesistente, paga col dito.

## Stato (12 dic 2026)
1. **Prologo e Capitolo 1** completi.
2. **Capitolo 2 — Bar Sottosopra** completo (`docs/cap2_bar.md`).
3. **Animazioni d'ambiente** di cabina, ponte, timoneria e delle stanze del Cap. 2 (`docs/animazioni.md`).
4. **Capitolo 3 «La caduta dell'Impero» (Colosseo)** CHIUSO il 12 dic 2026 (minigioco specchietto/gatto rifinito, foto di Remo sul suo telefono con protagonista sfatto, battute a fine foto, cartello «Piazza Navona» davanti al Comune) (`docs/cap3_colosseo.md` + `docs/cap3_ritocchi.md`, suoni in `docs/cap3_suoni.md`). Finisce con Arturo e Piazza Navona sulla mappa («Continua...»).
- **Checkpoint**: 0 risveglio; 1-16 prologo e Cap. 1; 17-24 Cap. 2; 25 foto presa; 26+ Cap. 3. Stanno in `Object.assign(CPREC,…)` subito dopo `const CPREC`.

## Da decidere con Fabio
- Oblò dietro il bancone: tenerlo o specchio.
- Piazza Navona sulla mappa: disegnarla con Nano Banana (ora si può provare a caricare `img/mappa.webp` come riferimento).
- Animazioni d'ambiente del Cap. 3 e della banchina di Ponte Sisto. Idea: un glitch raro per scena come indizio della simulazione.
- Foto: toglierla dall'inventario o no.
- Remo e la sera prima: proposta per giustificare il gatto (in `docs/cap3_ritocchi.md`, «In sospeso»).
- Pubblicazione su itch.io come vetrina (dopo GitHub Pages).

## Da fare
- [ ] Ricostruire `snd/voci/c2p.mp3` (vedi sopra)
- [ ] Ripassare le posizioni «di lato» e gli ingombri (`block`) nelle stanze dei capitoli 1 e 2
- [ ] Voci del Cap. 2 (comprese «Permesso.», menù, duello, foto) e del Cap. 3 (le voci dei nuovi personaggi le sceglie Fabio)
- [ ] Capitolo 4: Piazza Navona, Arturo (foglio approvato `77b0c973-ef53-487b-8786-1da5fb22cbb1`)
- [ ] Fabio sceglie tra Canzone A e Canzone B (musica Cap. 3); passaggio voci a ElevenLabs v4
- [ ] Fabio carica il testo originale della storia e l'elenco dei personaggi
- [ ] Loop: reset del giro, bacheca della notte, orologio; codice di salvataggio stile anni '90
- [ ] Zone calpestabili e scala delle stanze del Cap. 2 (bancone, corridoio, fuori)
- [ ] Camminata del ragazzo: i piedi dei fotogrammi di `rag_walk` non sono allineati
- [ ] Testo della schermata iniziale: dice ancora «Nano Banana 2 Lite»
- [ ] Ripassare sul telefono (859×330) taccuino, aiuto, mappa, schermata iniziale
- [ ] Caricamento: ora tutte le immagini si caricano all'avvio; valutare caricamento per capitolo
- [ ] Provare sul telefono i 5 secondi della carezza al gatto
