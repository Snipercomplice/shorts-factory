# Voix

Voix off : Gemini TTS Kore, profil « conteur ». [← index](INDEX.md)

| Document | Contenu |
|---|---|
| [Kore en français, format long](/mnt/project-files/recherche/video_longue_fr_2026-11-01.md) | 1/11 : morceaux d'un paragraphe (2,7-2,8 mots/s, Whisper 97 %) mieux qu'une prise de 99 s (3,0, 95 %) ; prises dans /mnt/project-files/voix/kore_fr_longue_2026-11-01/ ; règles dans [le guide](../docs/video_longue_fr.md) §4 |
| `tools/voix_gemini.py` | génération Kore (cloud, clé par le proxy) ; repli `tools/voix_chatterbox.py` |
| `tools/align_voice.py`, `tools/calage.sh` | calage mot à mot (Mac par la tournée, repli cloud `tools/whisper_cloud`) |
| [Élocution et pauses](/mnt/project-files/recherche/voix_elocution_pauses.md) | débit, pauses, rétention (23/10, époque Chatterbox) |
| [Alternatives à ElevenLabs](/mnt/project-files/voix/alternatives_elevenlabs.md) | modèles libres utilisables commercialement (19/10) |
| [Réglage Kore du test à l'aveugle](/mnt/project-files/voix/test_aveugle_5_ep06_2026-10-28/prompt_kore.txt) | prompt exact de la voix A (28/10) |
| [Écrire pour l'oreille](/mnt/project-files/recherche/ecriture_orale_2026-10-28.md) | le texte qui sonne bien à l'oral (voir [Écriture](ecriture_accroches.md)) |

Leçons voix (débit 2,9 mots/s, `atempo`, phrase à régénérer avec la précédente) : [lecons_archive.md](/mnt/project-files/lecons_archive.md) (grep « voix », « Kore »).
