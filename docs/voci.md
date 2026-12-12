# S.P.Q.Reset — voci (aggiornamento 8 dic sera, prevale su riferimento.md)

## Vecchio (V01-V43)
- **Voce clonata** "Vecchio SPQReset": element `db933311-eb69-4f7b-84a1-21de84c856c8` (voice_type `element`), clonata da 2,5 minuti delle battute Seed con Arthur (media `59e45bea-702a-45f2-9aa7-07e1216fc081`). Così resta la STESSA voce di prima.
- **Motore**: ElevenLabs v4 (`elevenlabs_v4`, `dialogue:[{text, voice_type:'element', voice_id}]`, `stability 0.35`, `similarity_boost 0.9`), su richiesta di Fabio per avere più enfasi.
- Enfasi: tag inglesi tra parentesi quadre all'inizio del testo ([annoyed], [laughs], [excited], [tender], [indignant]…) e punti esclamativi. Controllato con trascrizione che i tag non vengano letti.
- Velocità: in post-produzione `atempo=1.12` (oltre a silenceremove + loudnorm −16). In totale il vecchio parla circa il 30% più veloce della prima versione Seed.
- **Errore da non ripetere**: usare un preset (Arthur) su ElevenLabs cambia voce (Arthur su ElevenLabs è un'altra voce, molto più acuta). Per cambiare motore a un personaggio: prima si clona la sua voce dalle battute già fatte, poi si usa il clone.
- V39-V43 = risposte del vecchio al barman (`VGUARD`), prima rimaste senza voce perché in un array.

## Bagno (W01-W03)
- «Occupato!» ecc. da dietro la porta: preset Grady `e2a2d2e6-9ed2-59cd-82af-feaa27f8a678` (Seed). Nel gioco prefisso W = filtro passa-basso 750 Hz (voce ovattata).

## Dove stanno
- V e W sono nel pacchetto `snd/voci/c2v.mp3` (indice in `VIDX`). Per rifarne una: sostituire il pezzo e ricostruire il pacchetto e `VIDX`.

## Da proporre
- Stesso trattamento (clone + ElevenLabs v4) per il ragazzo (Miles) se Fabio lo vuole.

## Cap. 3 — voci scelte da Fabio (12 dic 2026), Seed Audio `seed_audio_1_5`, preset
- Remo: Knox `195e386a-cb61-5c1b-a53b-0e2f0669c408` (coatto romano).
- Chiromante: Vesper `c3204739-4084-41a3-9dc5-c805b307ec18` (donna affascinante).
- Gattara: Raina `1c3a4775-9afb-52c1-a2bf-b6543231a9a1` (vecchia ottantenne romana).
- Personale ufficio: Kevin `f1373f24-3b96-433f-9a68-e595810ef608` (robot vecchio, effetto robotico).
- Robot souvenir: Jasper `a7b8abe9-47f1-553e-a9df-87945a7e5bc8` (robot simpatico, effetto robotico).
- Robot gladiatore: Caspian `ef70cc83-3015-4bad-9359-0ea968c43ec0` (robot epico, effetto robotico).
- Protagonista Cap. 3: stessa voce (Dylan) e stessi voice_style del Cap. 1. Battute da generare: `test/voci_cap3/lines.json` (289, ID P305+, cartella ignorata da git). Pacchetto previsto: `snd/voci/c3p.mp3` + `VIDX`.
- Generazione: ID Higgsfield molto lenti (un passaggio ogni 5-15 min); a 12 dic erano pronte P305–P344.

### Cap. 3 — stato (12 dic 2026)
Fatte e inserite tutte: 289 battute del protagonista (P305–P593) + 171 dei personaggi. Pacchetti in `snd/voci/`: `c3p` protagonista, `c3r` Remo (id E), `c3g` Gattara (T), `c3m` Chiromante (H), `c3f` Personale ufficio (F), `c3v` Robot souvenir (N), `c3l` Robot gladiatore (L). F/N/L hanno l'effetto robot (`'RBFNL'`). Si caricano entrando nelle stanze Cap. 3 (`CAP3`). Il blocco `VOCI_C3` in index.html (VOX, VIDX, SPOKEN) è generato da `test/voci_cap3/build_pack.py` (cartella ignorata da git; richiede ffmpeg di CapCut + lameenc).
