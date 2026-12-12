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
