# Contrôle : les phares ternis (`en_ep144_cloudylights`)

Fil fabricant : Refondre shorts-factory pour convertir

Procédés : gros-plan-objet-0s, objet-et-probleme-en-2s (ouverture) ; gain-ressenti-mesure, transformation-en-direct (preuve) ; boucle-de-phrase (fin). Piège évité : piege-schema-fond-sombre (la vue de l'intérieur du phare, abandonnée le 10/12).

État au 10/12/2026, 12:50 Bruxelles : script jugé (fil séparé, 12:01, ok, 8 sur 10) ; deuxième planche jugée « au niveau » et « compris »
(fil séparé, 12:36, `verdict_images.json`) ; « ok planche » de h à 12:40 ; trois prises Kore enregistrées et comparées, envoyées à h qui choisit
à l'oreille. Le tableau des règles R01 à R31 se remplit sur le film : seules les lignes ci-dessous ont un état.

| Règle | Ce qu'elle demande | État |
|---|---|---|
| R15 | trois feux verts de h | « ok ép. » : 10/12 11:38 ; « ok planche » : 10/12 12:40 (statut.json) ; « ok vidéo » : pas donné |
| R16 | première phrase du pitch reprise mot pour mot | fait : script.json, phrase 1, identique à editorial/selection/2026-12-09_phares_ternis.md |
| R23 | au moins trois prises, comparées et envoyées à h | en cours : `voix/prise_A.mp3` (25,08 s), `prise_B.mp3` (25,32 s), `prise_C.mp3` (24,25 s), Kore, fichiers écrits le 10/12 entre 12:41 et 12:42 Bruxelles ; comparaison `voix/comparaison_prises.txt` (`tools/spectateur.py prises`) : A première, B deuxième, C troisième (1 mot manquant) ; transcription mot à mot (`voix/mots_A.json`, `mots_B.json`, `mots_C.json`, faster-whisper small.en) : A et B disent les 79 mots du script, C fait entendre « still the stem » pour « still this dim » et pose 0,50 s avant le « because » final ; débit brut 3,15 (A), 3,12 (B), 3,26 (C) mots/s, au-dessus des 3,1 du juge voix (`tools/juges.py`) ; envoyées à h le 10/12, choix à l'oreille attendu ; je retiens A en attendant |
| R08 | voix jugée par un fil séparé | refusé une fois : prise A brute jugée « en dessous » le 10/12 à 12:49 Bruxelles (`verdict_voix_prise_A.json`, notes `verdict_voix_prise_A_notes.md`, écoute Gemini 8 sur 10 dans `voix/critique_voix_gemini_prise_A.json`) : 3,15 mots/s pour un seuil de 3,1, et B (3,12) et C (3,26) bloquent aussi. Remède demandé par le juge : `ffmpeg -i voix/prise_A.mp3 -af atempo=0.95 -c:a libmp3lame -b:a 192k voix/prise_A_095.mp3` (26,42 s, 2,99 mots/s, hauteur inchangée ; `tools/spectateur.py prises` : étendue 0-2 s 10,0 demi-tons comme A, éveil 0,61 contre 0,63 ; la transcription écrit « AAA » pour « Triple-A », compté 1 mot manquant par l'outil). Second verdict, 10/12 12:54 Bruxelles, sur `voix/prise_A_095.mp3` (commit f63c9e8) : **« au niveau »** (`verdict_voix.json`, `verdict_voix_notes.md` ; écoute Gemini 9 sur 10, sans P0 ni P1 : `voix/critique_voix_gemini_prise_A_095.json`). Artefacts du ralenti : question posée à part par le juge, réponse non concluante (le témoin sur la prise d'origine donne les mêmes défauts) ; endroits à écouter par h : 12 s, 23 à 24 s de la prise |
