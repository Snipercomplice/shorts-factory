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
