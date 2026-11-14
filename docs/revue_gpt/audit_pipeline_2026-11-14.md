# Audit du pipeline de production Under the Hood — état au 14/11/2026

Document écrit pour être audité par une IA externe (ChatGPT, registre R&D : issue #121 du dépôt
`Snipercomplice/shorts-factory`). Il décrit **ce qui tourne réellement aujourd'hui** pour produire et publier un Reel,
étape par étape, avec l'outil, le fichier, le modèle, le service ou le geste humain de chaque étape. Il ne propose aucun
changement : ses constats (section 7) sont des observations à vérifier, pas des décisions.

Rédigé le 14/11/2026 vers 16 h Paris par Claude (fil « Auditer tout le pipeline de production »), sur `main` au commit
`4da1a1e` (fusion de la PR #197). Audits précédents, dont l'état a changé depuis : `docs/revue_gpt/audit_complet_2026-11-02.md`
(pipeline flat2d à juges bloquants) et `/mnt/project-files/audit/audit_contexte_2026-11-12.md` (coût du contexte).

## 0. Comment lire ce document

Chaque affirmation porte une marque de niveau de preuve :

| Marque | Sens |
|---|---|
| **[V]** | Vérifié par Claude le 14/11 en lisant le fichier ou le code cité (chemin donné) |
| **[J]** | Déclaré dans `journal.md`, la mémoire du projet ou un `CONTROLE.md` : écrit par un fil Claude, non revérifié ici |
| **[I]** | Inféré par Claude à partir du code ou des habitudes observées ; à confirmer |

Chemins : relatifs à la racine du dépôt, sauf `/mnt/project-files/…` (dossier partagé du projet Claude, hors git, que
l'auditeur externe ne voit pas forcément ; son contenu utile est résumé ici). Heures : Paris, sauf mention UTC.

Vocabulaire : **h** = le propriétaire de la chaîne (seul humain) ; **fil** = une session Claude dédiée à une tâche ;
**coordinateur** = la session Claude qui parle à h et ouvre les fils ; **tournée** = le programme qui publie
(GitHub Actions et/ou Mac) ; **Reel auto** = Reel dont Claude choisit seul sujet et réalisation, h ne donnant que le GO.

## 1. Résumé en dix lignes

1. Chaîne : **Under the Hood** (@underthehoodcars sur Instagram, Page Facebook, @Underthehoodcars sur YouTube), en anglais, astuces automobiles. [V README]
2. Format actif : **Reel vertical 1080×1920 de 23-29 s, film d'animation 2D dessiné en code (Canvas/JavaScript)**, voix off anglaise Gemini TTS « Kore », sous-titres incrustés, musique d'ambiance et bruitages réels Mixkit. [V essais/essence/, episodes/en_ep38_fuelclick/]
3. Méthode : skill `film-canvas` (`.claude/skills/film-canvas/SKILL.md`) en 4 phases, une seule validation de h. [V]
4. Depuis le 14/11 00:15, Claude choisit seul sujet et idée ; h ne voit que le film fini et répond GO ou corrections. [J mémoire]
5. Un film = un dossier `essais/<nom>/` (dossier de préproduction, `film.html`, `son.py`, `voix/`, `CONTROLE.md`). [V]
6. Publication : `statut.json` sur `main` passé à `video_validee` avec `publish_at` → GitHub Actions publie Facebook, le Mac publie Instagram ; YouTube bloqué (quota Upload-Post épuisé jusqu'au 28/11). [V code, J pour la répartition IG/FB]
7. Mesure : relevé horaire par le Mac (`tools/stats_reels.py`), analyse sans IA (`tools/analyste.py`), bilan à H+24 et H+72 contre une hypothèse écrite avant publication. Seul Instagram donne des chiffres exploitables. [V]
8. Rythme : 3 Reels par jour au plus, créneaux 7 h / 12 h / 17 h New York (13 h / 18 h / 23 h Paris). [V config/publication.json]
9. Six Reels film-canvas publiés ou programmés du 13 au 14/11 (clim, pneus, rétroviseur, essence, buée), un septième (flèche de la jauge) attend le GO de h (PR #196). [J]
10. Aucun Reel de ce format n'a encore de bilan H+72 (premier attendu le 16/11 ~22 h). Toute conclusion sur l'efficacité du format est prématurée.

## 2. Acteurs, machines et services

| Acteur | Rôle | Pouvoirs | Statut |
|---|---|---|---|
| **h** (humain) | Propriétaire, décideur unique | GO artistique, feu vert de publication, gestes sur comptes (jetons, paiements, mots de passe) | [V lecons_actives A1, A4] |
| **Coordinateur Claude** | Parle à h dans le chat du projet, ouvre un fil par tâche, tient la mémoire | Aucun pouvoir de validation | [J] |
| **Fils Claude** (cloud, conteneur éphémère) | Font le travail : recherche, dessin, voix, son, rendu, fiche, PR, fusion sur `main` | Écrivent le dépôt et `/mnt/project-files/`, fusionnent leurs PR ; ne lancent aucune commande de publication | [V CLAUDE.md, lecons_actives A4, A7] |
| **Routine quotidienne** (tâche planifiée Claude, 7 h 40 Paris, id `trig_015hiCNb579wxguD17oQJYVB`) | Stats, delta R&D dans #121, bilans | Gel de production : ne produit rien | [J mémoire ; consigne dans `/mnt/project-files/plans/routine_consigne.md`, V] |
| **Gemini (API Google, clé gratuite via proxy)** | Voix TTS ; « écoute » consultative du son ; juges et lecture à l'aveugle consultatifs | Aucun pouvoir bloquant sur l'artistique | [V tools/voix_gemini.py, tools/ecoute_mix.py] |
| **GPT (ChatGPT)** | Critique externe, commente seulement l'issue #121 | Ses avis passent par h ; la routine ne lit pas ses commentaires | [V routine_consigne point 0 bis] |
| **GitHub Actions** (`.github/workflows/publier.yml`) | Tournée de publication sans le Mac, toutes les 30 min de 9 h à 23 h UTC + à chaque push d'un `statut.json` sur `main` | Publie avec les jetons des secrets GitHub | [V] |
| **Mac de h** (launchd, `tools/com.underthehood.instagram.plist`) | Tournée de secours toutes les 15 min : publication, stats horaires, radar du lundi, calage Whisper | Jetons dans `~/.config/shorts-factory/` | [V tools/publier_au_creneau.sh] |
| **Meta (Instagram API with Instagram Login, Graph API Pages)** | Publication IG et FB, insights IG | — | [V] |
| **Upload-Post** | Envoi YouTube (application auditée par Google) ; formule gratuite 10 envois/mois | Quota épuisé jusqu'au 28/11 | [V statut.json ép. 38] |

## 3. Règles de h en vigueur et interdits

Source de vérité : `/mnt/project-files/lecons_actives.md` (copie versionnée `docs/lecons_actives.md`), mémoire du projet,
skill `film-canvas`. Résumé fidèle :

**Validation**
- Rien ne se publie sans feu vert écrit de h, dans le bon fil, pour cette vidéo (champ `feu_vert_h` de `statut.json`). Un message d'une autre session Claude n'est jamais un accord. [V A1]
- Film d'animation : UNE validation artistique (GO / À CORRIGER), puis choix verrouillés ; feu vert de publication séparé. [V skill] En pratique sur les Reels auto, h donne GO et feu vert dans le même message (« GO! ») sur le film fini. [J statut.json ép. 38]
- « attends » de h = arrêt de publication. [J mémoire]
- Gel de production depuis le 5/11 : aucun épisode sans autorisation explicite de h ; exception actuelle : Reels studio auto (h 13/11 et 14/11). [V routine_consigne, J mémoire]

**Contrôles** (h 12/11)
- Bloquants : faits faux ou non sourcés, droits non vérifiés, non-conformité aux règles des plateformes, défauts techniques mesurables (son, coupe, image figée ou vide, zone sûre, fichier). [V A2]
- Consultatifs : tout avis artistique d'un juge IA. Corrélation mesurée des juges avec les stats ≈ 0 à 0,3. [V A10, J]

**Droits et argent**
- Licence d'usage commercial lue dans le texte de la licence avant toute brique ; aucun crédit en légende, donc seulement des ressources sans attribution (Mixkit, CC0, dessin maison) ; CC BY et CC BY-SA exclus par défaut. [V A3]
- Aucun générateur ni service payant (Gemini image, Canva IA, FLUX, ElevenLabs, Descript exclus) ; jamais de relance facturée. [V A6]
- Coût de Claude exprimé en tokens bruts, pas en dollars (abonnement forfaitaire plafonné par fenêtres de 5 h). [J mémoire]

**Secrets et gestes interdits à Claude** : saisir un mot de passe, créer un compte, coller une clé, lancer une commande de publication, ouvrir une ligne de crédit. Jamais de secret dans le dépôt. [V A4, CLAUDE.md]

**Contenu**
- Sujets : « trucs et astuces malins documentés, de papa, vraiment utiles » ; le spectateur doit se reconnaître ; mécanisme caché montrable ; fin = geste utile ou « je ne savais pas » ; sources primaires. [J mémoire, h 13/11 22:13]
- Exactitude : tout fait dit ou montré revérifié à la source primaire avant la voix ; une source de presse ne fait pas d'un cas rare la règle (ép. 33 refusé). [V A5]
- Narration : faire découvrir par l'histoire, jamais expliquer ; hook = attente, jamais la réponse ; un lieu, une caméra, une histoire sauf cas motivé ; pas de bruitages cartoon ; carton final centré verticalement. [V skill, J mémoire]
- Fin de voix : une phrase de partage adaptée (« Now send this to someone whose windshield is always foggy. »), sous-titrée. [J mémoire, h 14/11 12:13]
- Musique : ambiance continue douce, « pas un truc d'ascenseur » ; Mixkit « Vastness » retenu. [J]
- Univers commun : mêmes personnages (raton, papa, berline), plans neufs à chaque film. [V skill §« Un univers… »]

**Dépôt** : `main` = état réel ; une ligne de `CHANGELOG.md` par fusion ; un document = une ligne dans `bibliotheque/` ; un outil = un script dans `tools/` avec son usage en tête ; Claude fusionne ses PR lui-même. [V CLAUDE.md]

## 4. Le pipeline d'un Reel auto, vue d'ensemble

| # | Étape | Entrée | Sortie | Outil / modèle / service | Qui | Auto ? |
|---|---|---|---|---|---|---|
| E0 | Lancement | Message de h (« next reel ») | Un fil Claude neuf | Coordinateur Claude | h → Claude | **Manuel** (gel) |
| E1 | Sujet et sources | Direction éditoriale, réserve `recherche/reserve_astuces.md` | Sujet + tableau faits/sources | Claude (recherche web, manuels constructeurs, EPA, NHTSA…) | Claude | Auto |
| E2 | Préproduction | Sujet | `essais/<nom>/PREPRODUCTION.md` | Claude + skill `film-canvas` | Claude | Auto |
| E3 | Voix (d'abord) | `essais/<nom>/voix/script.json` | `voix.mp3` (+ prise séparée `voix/envoi/`) | `tools/voix_gemini.py`, modèle `gemini-3.8-flash-tts`, voix Kore, via proxy | Claude | Auto ; écoute non automatisée |
| E4 | Dessin et animation | Voix + dossier | `essais/<nom>/film.html` (`window.draw(t)`, `SHOTS`, `SUBS`) | Canvas 2D/JS, `tools/univers_canvas.js` | Claude | Auto |
| E5 | Rendu image | `film.html` | MP4 muet 30 i/s | `tools/rendu_html.mjs` (Playwright/Chromium + ffmpeg) | Claude | Auto, 0 token |
| E6 | Sous-titres | Repères de la voix | Incrustés dans l'image | Tableau `SUBS` de `film.html`, fonction `caption()` | Claude | Auto, calage à la main |
| E7 | Son | Voix + sons Mixkit | `mix.wav` | `essais/<nom>/son.py` (numpy + ffmpeg), mesure `ebur128`, `tools/ecoute_mix.py` (Gemini, consultatif) | Claude | Auto ; écoute réelle = h |
| E8 | Assemblage et exports | MP4 muet + mix | `Nom_Instagram.mp4`, `_YouTube_60fps`, `_TikTok`, `_Snapchat` | `tools/export.sh` (ffmpeg, loudnorm −14 LUFS, TP −1,5) | Claude | Auto |
| E9 | Contrôle qualité 8 points | Fichier exporté | `essais/<nom>/CONTROLE.md`, `raccords.jpg` | planches ffmpeg 10 i/s, `freezedetect`, `tools/controle_film.py`, lecture à l'aveugle Gemini (facultative) | Claude | Partiel |
| E10 | Livraison et GO | Film + fiche | « GO » ou corrections | Message dans le fil | **h** | **Manuel (voulu)** |
| E11 | Fiche et fusion | GO de h | `episodes/<id>/statut.json` + `publication.json`, branche `tmp/export-<id>`, PR fusionnée | git, GitHub MCP | Claude | Manuel côté Claude (pas de script `apres_go.py`) |
| E12 | Publication | `statut.json` sur `main` | Reel FB programmé, Reel IG publié à l'heure | `publier.yml` → `publier_cloud.sh` ; Mac → `publier_au_creneau.sh` ; `facebook_publish.py`, `instagram_publish.py`, `verrou.py`, `fusion_statut.py`, `reprogrammer.py` | Tournées | Auto ; IG dépend du Mac allumé |
| E13 | Stats | Ids des Reels | `mesures/stats_reels.csv`, `mesures/abonnes.csv` | `tools/stats_reels.py` (Mac, horaire, 1 h → 8 j) | Mac | Auto si Mac allumé |
| E14 | Analyse et bilans | CSV | Bloc mesuré de la vue d'ensemble, `mesures/analyste.md`, bilans H+24/H+72 | `tools/etiquettes.py`, `tools/analyste.py` (0 token), routine 7 h 40 | Routine Claude | Auto |
| E15 | R&D et mémoire | Journal, stats | Delta dans #121 ; `journal.md`, leçons, mémoire, `CHANGELOG.md`, `bibliotheque/`, `episodes/A_FAIRE_H.md` | Routine (delta ≤ 10 k tokens), chaque fil | Claude ; GPT commente | Auto |

## 5. Fiches détaillées par étape

### E0. Lancement
- **Fait** : depuis le gel du 5/11, aucune production sans demande écrite de h. Les Reels auto sont lancés par un message de h (« passons au prochain reel », « next reel et cette fois tout de toi-même ») relayé par le coordinateur, qui ouvre un fil neuf par Reel. [V routine_consigne, J mémoire]
- **Pourquoi un fil par Reel** : le coût d'un fil = contexte × nombre d'appels ; un fil neuf repart d'un contexte court (validé par h le 14/11). [J]
- La routine 7 h 40 ne lance aucune production, même si une file de sujets existe. [V routine_consigne]
- Contrainte : un seul fil de production à la fois ; `list_threads` avant de produire. [V lecons_actives B]

### E1. Choix du sujet et sources primaires
- **Entrée** : direction éditoriale (section 3) ; candidats en réserve (`recherche/reserve_astuces.md` dans le dossier projet ; mémoire : voyant pneus froid, clé mains-libres relayée). [J]
- **Critères appliqués par Claude** : vécu par le spectateur, mécanisme caché dessinable, fin = geste utile ou « je ne savais pas » à envoyer, dessinable en Canvas, au moins une source primaire. [J mémoire]
- **Sources utilisées sur les Reels du 13-14/11** [V fiches et dossiers] : manuels constructeurs (Kia, Honda, Mazda, Hyundai, Nissan, Jeep, Chevrolet), règlements (FMVSS 111), NHTSA, EPA, bulletins de service (GM TechLink), brevets (US 4 679 906), étude scientifique (Simmons 1997).
- **Sortie** : tableau « montré ou dit / source » + liste « ne pas dire » dans `PREPRODUCTION.md` (ex. `essais/essence/PREPRODUCTION.md` §2 : ne pas dire que le voyant s'allume à coup sûr, aucun coût de réparation sans source). [V]
- **Outil** : recherche web de Claude ; aucun script. L'ancienne file chiffrée (`tools/sujets.py`, grille S+E+D+I, juge `juges.py sujet`) n'est **pas** utilisée pour les Reels auto. [V statut.json ép. 38 « dérogations : pas de juges flat2d »]
- **Contrôle** : aucun contrôle indépendant des sources avant la voix ; c'est le même Claude qui choisit, cite et vérifie. h a refusé l'ép. 33 et l'ép. 34 sur le fond. [J]

### E2. Écriture et préproduction
- **Méthode** : skill `film-canvas` phase 1 : un dossier `essais/<nom>/PREPRODUCTION.md` avec concept (public, émotion qui évolue, hook, question, payoff, raison de partager), faits et sources, carte du lieu et des caméras, identité graphique, storyboard par plan (temps, image, voix), hypothèse chiffrée H+72. [V skill, V essais/essence/PREPRODUCTION.md]
- **Contrôle de faisabilité** obligatoire : chaque plan classé « je sais le dessiner en Canvas » ou non ; corps en perspective et mains évités par le cadrage (voiture de face, tête derrière le pare-brise, gros plans d'objets). [V skill §1.4]
- **Écart entre la règle et la pratique** : le skill prévoit animatic + 2-3 images finales présentés à h avant production (phase 2). Pour les Reels auto depuis le 14/11, h ne voit que le film fini ; le dossier est écrit mais pas validé séparément. [J mémoire « h ne voit que le film dessiné (GO) »]
- **Script de voix** : `voix/script.json` (lignes, sources, ligne clé). Règles du format voix héritées : ≤ 7 phrases, ≤ 2 nombres, accroche « you + perte + cause cachée » (skill `script-short`). `tools/check_script.py` existe mais son usage sur les Reels auto n'est pas attesté. [V script.json ; I pour check_script]

### E3. Voix
- **Outil** : `tools/voix_gemini.py`, constante `VOICE, MODEL = "Kore", "gemini-3.8-flash-tts"`, profil de narrateur américain chaleureux écrit dans le code ; clé injectée par le proxy du cloud (en-tête `x-goog-api-key`), jamais dans le code. [V]
- **Ordre** : voix d'abord, film calé dessus (levier de coût validé : contexte 344 k → 245 k). [J]
- **Phrase de partage** : prise Kore séparée (`voix/envoi/`). [V essais/essence/voix/envoi/]
- **Coût** : API Gemini gratuite (quota capricieux, 429/502) ; pas de graine, chaque appel varie. [V docstring]
- **Contrôle** : `tools/qa_voice.py` existe (clics, bruit final) ; attestation de son usage sur les Reels auto : non trouvée. Claude n'entend pas : l'écoute est à h. [V existence ; I usage]
- **Licence** : Gemini TTS « à vérifier avant revente » (README). [V]

### E4. Dessin et animation (Canvas/JS)
- **Fichier** : `essais/<nom>/film.html` (≈ 46 Ko pour l'essence), canevas 1080×1920, `window.draw(t)` fonction pure du temps, `window.DUR`, `window.SHOTS` (une fonction par plan). [V]
- **Bibliothèque commune** : `tools/univers_canvas.js` (PR #197, 14/11) : raton, papa, berline crème de face et de flanc, route, station, pompe, pistolet, bras, pattes, aides de dessin, sous-titres. Contrôle visuel : `essais/commun/essai_univers.html`. [V]
- **Règle « univers, pas copier-coller »** : bases incluses, au moins un lieu ou un angle jamais vu par film, actions propres au sujet. [V skill]
- **Constat** : les films antérieurs à la PR #197 (rétroviseur, essence, buée…) recopient leurs personnages dans chaque `film.html` ; la bibliothèque n'a pas encore servi à un film publié. [V commentaire de film.html essence « repris de essais/retro » ; I pour l'absence d'usage]
- **Style** : aplats + schémas marine/orange, couleurs de marque `#0E1621`, `#FF6B1A`, `#F4F1EA` ; pour la nuit, `essais/style_nuit/nuit.js`. [V skill, J]
- **Modèle Claude** : Opus pour la routine, Fable pour les scènes neuves (préférence mémoire) ; non vérifiable depuis le dépôt. [J]

### E5. Rendu image
- `node tools/rendu_html.mjs film.html sortie.mp4 --fps 30` (Chromium de Playwright préinstallé, capture image par image, ffmpeg x264 crf 16) ; `--frames t1,t2 --out dossier` pour des images clés ; `--from/--to` pour un plan ; `?muet` pour une version sans sous-titres. [V]
- **Coût** : 0 token ; ≈ 1 min pour 14 s en aplats, ≈ 12 min pour 19 s avec le ciel de nuit. [V skill]
- Tourne dans le conteneur cloud du fil. [V]

### E6. Sous-titres
- Incrustés dans l'image par `film.html` : tableau `SUBS = [[début, fin, [lignes]] …]`, fonction `caption()` à y ≈ 1500 px (≈ 78 % de la hauteur), bandeau sombre. [V essais/essence/film.html l. 19, 211, 444]
- **Calage** : les temps de `SUBS` sont écrits par Claude d'après la voix (le commentaire de `son.py` dit « Repères = SS et SUBS de film.html »). Aucun outil ne vérifie l'écart sous-titre ↔ voix sur ce format ; le calage Whisper (`tools/align_voice.py`, `tools/calage.sh`) sert l'ancien moteur flat2d. [V code ; I pour la méthode exacte de repérage]

### E7. Son
- **Script par film** : `essais/<nom>/son.py` (numpy + ffmpeg) : lit la voix et les enregistrements, filtre, place chaque son sur les repères du film, « ducking » sous la voix, écrit un WAV 48 kHz. [V essais/essence/son.py]
- **Sources** : enregistrements réels Mixkit seulement (licence lue le 12/11, sans attribution) ; musique « Vastness » (Mixkit n° 292). Fichiers **hors dépôt** dans `/mnt/project-files/son/<film>/` avec un `MANIFEST.md`. [V docstring son.py]
- **Mesure** : `ebur128` ≈ −14 LUFS, crête vraie ≤ −1 dB après AAC ; chaque piste mesurée en dB par rapport à la voix (ex. essence : déclics ≈ −9 dB, musique ≈ −23 dB dans la coupe). [V CONTROLE.md essence]
- **Écoute** : `tools/ecoute_mix.py` envoie l'audio (MP3 mono 96 kb/s) à Gemini avec des repères et rend une description horodatée ; consultatif, instable d'une passe à l'autre. La décision est l'oreille de h. [V]
- **Historique des retours de h** sur le son : musique trop « ascenseur » (essence v1 → v2), musique de fin à retirer (buée v1 → v2), clim pas assez audible (clim v1 → v2). Trois des cinq Reels ont eu au moins un aller-retour sur le son. [J]

### E8. Assemblage et exports
- `bash tools/export.sh muet.mp4 mix.wav Nom dossier` : loudnorm I=−14 / TP=−1,5 / LRA=11, puis YouTube 60 i/s 12 Mbit/s, Instagram = Snapchat 30 i/s 8 Mbit/s, TikTok 2 passes ≤ 9,8 Mo. [V]
- Fichiers vidéo hors dépôt : `/mnt/project-files/videos/<film>/` ; exports poussés sur une branche `tmp/export-<id>` que les tournées récupèrent. [V statut.json « exports », publier_cloud.sh]
- Tout fichier écrit dans `/mnt/project-files/` reçoit une signature C2PA Anthropic ; effet sur l'étiquette « AI info » d'Instagram non vérifié. Les publieurs envoient de toute façon `is_ai_generated`. [V lecons_actives C, V instagram_publish.py]

### E9. Contrôle qualité (8 points du skill)
Fiche `essais/<nom>/CONTROLE.md`, chaque point « fait (comment) » ou « non vérifié (pourquoi) », sans note. [V skill, V CONTROLE.md essence]

| Point | Moyen réellement employé | Limite |
|---|---|---|
| 1 Premières secondes | images à 0,5 / 1,2 s | jugement de Claude |
| 2 Sans son | planches lues par Claude ; lecture à l'aveugle Gemini `essais/moustique/lecture_aveugle.py` possible (≈ 3 k tokens) | non faite sur l'essence [V CONTROLE.md] |
| 3 Rythme | correspondance événement d'image ↔ mot de la voix | — |
| 4 Raccords | image avant / après chaque coupe sur le fichier exporté (`raccords.jpg`, `tools/controle_film.py --coupes … --planche`) | — |
| 5 Identité | jugement de Claude | — |
| 6 Récompense finale | jugement de Claude | — |
| 7 Son | mesures LUFS/crête + écoute Gemini | Claude n'entend pas |
| 8 Lecture continue | planches 10 i/s autour des gestes, `freezedetect`, sauts mesurés par `controle_film.py` | Claude ne peut pas visionner un MP4 en continu ; fluidité « à vérifier par h » |

- Les outils de l'ancien moteur (`tools/qa_video.py`, `lint_episode.py`, `critique_planche.py`, `juges.py`, `bord.py`) ne sont pas appliqués aux Reels auto (« dérogations : pas de juges flat2d »). [V statut.json ép. 38]
- Conséquence : sur ce format, **aucun contrôle bloquant n'est exécuté par un script** ; les bloquants de la règle A2 (zone sûre, image figée, son) sont vérifiés à la main par le même Claude qui a fait le film. [V/I]

### E10. Livraison et GO de h
- Le fil envoie **une** version : chemin du MP4, durée, choix faits, fiche de contrôle, limites. Il ajoute une puce dans `episodes/A_FAIRE_H.md` sur `main` (lu par le panneau `mods/vue-ensemble`). [V skill, V A_FAIRE_H.md]
- h regarde et écoute sur son téléphone, répond « GO », « TOP lesgo » ou une correction. Le GO sert aussi de feu vert de publication (texte recopié dans `feu_vert_h`). [J, V statut.json ép. 38]
- Retours de h observés sur les Reels du 13-14/11 : 0 à 2 allers-retours par film, surtout son et phrase finale. [J]

### E11. Fiche épisode, exports, fusion
- **`episodes/<id>/statut.json`** [V ép. 38] : `etape` (`attente_go_h` → `video_validee` → `programme`/publié), `feu_vert_h` (citation datée de h), `publish_at` (UTC), `objectifs` (hypothèse chiffrée H+72 et seuil d'échec, écrits avant publication), `derogations`, `video`, `exports` (branche), `plateformes` et ids renseignés par les tournées.
- **`episodes/<id>/publication.json`** [V ép. 38] : titre et description YouTube, légende Instagram (avec « Source: … » et une question oui/non), `commentaire`, `sources`, `exceptions` (nuances honnêtes, ex. « le voyant n'est pas systématique »), `credits` (note interne : aucun crédit public).
- **Gestes après GO** (faits à la main par Claude, aucun script) : exports sur `tmp/export-<id>`, `etape` → `video_validee`, `feu_vert_h`, créneau, `CHANGELOG.md`, bibliothèque, fusion de la PR, retrait de la puce de `A_FAIRE_H.md`, journal. Un `tools/apres_go.py` est identifié comme à faire. [J]
- **Délai** : un GO doit arriver ≈ 15 min avant le créneau pour laisser ces gestes se faire. [J]

### E12. Publication (tournées)
- **Déclencheur** : un `statut.json` sur `main` à l'étape `video_validee` ou `programme`, avec `publish_at` passé de moins de 6 h (sinon rien n'est rattrapé). [V a_traiter() dans les deux scripts]
- **Deux publieurs** : GitHub Actions (`publier.yml`, cron `10,40 9-23 * * *` UTC + push de `statut.json`) et le Mac (launchd, 15 min). Le premier qui passe prend un **verrou** `refs/heads/verrou/<id>/<plateforme>` (création de branche atomique chez GitHub, `tools/verrou.py`) ; l'autre s'abstient. Les `statut.json` modifiés des deux côtés sont fusionnés clé par clé (`tools/fusion_statut.py`, pilote git `merge.statut`). [V]
- **Facebook** : `tools/facebook_publish.py`, Reels Publishing API, programmation native (`scheduled_publish_time`), envoi direct du fichier, jeton de Page sans expiration. Part de GitHub Actions. [V code, J]
- **Instagram** : `tools/instagram_publish.py`, Instagram API with Instagram Login ; l'API ne programme pas, le script publie quand le créneau est passé ; l'API va chercher la vidéo à une URL publique, servie quelques minutes par un tunnel `cloudflared`. Question du public en commentaire, non épinglable. Jeton de 60 jours renouvelé par le script. [V] Le secret `INSTAGRAM_TOKEN_JSON` n'est pas posé côté GitHub : **Instagram ne part que si le Mac est allumé**. [J mémoire ; le workflow le prévoit, V]
- **YouTube** : `tools/youtube_uploadpost.py` (Upload-Post) ; bloqué jusqu'au 28/11 (quota gratuit épuisé). `tools/youtube_upload.py` (API directe) ne publie qu'en privé tant que l'audit Google n'est pas obtenu. [V]
- **Autres** : `tools/reprogrammer.py` suit un changement de `publish_at` (supprime et refait le Reel FB) ; `tools/retirer.py` + `retirer.yml` retirent un Reel (FB supprimable, IG pas toujours) ; `tools/maj_descriptions.py` met à jour les descriptions FB/YT. TikTok désactivé (sandbox), Snapchat absent. [V]
- **Nuit** : le cron GitHub dort de 23 h à 9 h UTC ; seul un push de `statut.json` le relance. [V publier.yml, lecons_actives C]
- **Garde-fou du code** : les publieurs exigent `etape` ≥ `video_validee` et `publish_at`. **Le champ `feu_vert_h` n'est pas exigé par le code** ; il ne sert qu'à passer outre les juges quand un `bord.jsonl` existe (absent pour les Reels auto). La règle « seul `feu_vert_h` publie » est donc tenue par la discipline des fils, pas par un contrôle. [V grep `feu_vert_h` dans tools/*_publish.py : aucune occurrence ; V a_traiter()]

### E13. Stats
- `tools/stats_reels.py`, lancé par la tournée du **Mac** seulement, au plus une fois par heure, de 1 h à 8 jours après la sortie : vues, portée, durée moyenne regardée, partages, enregistrements, j'aime, commentaires → `mesures/stats_reels.csv` (11 186 lignes au 14/11) ; abonnés → `mesures/abonnes.csv`. [V]
- Instagram : complet. Facebook : erreur 403 `read_insights` sur chaque ligne (permission à ajouter par h). YouTube : pas de durée regardée (yt-dlp). [V CSV, V docstring analyste]
- Biais connu non corrigé (« correction C », différée par h le 4/11) : l'âge du relevé est compté depuis `publish_at`, pas depuis l'heure réelle de mise en ligne. Négligeable à H+24, pas à H+1. [V docstring]
- Metricool abandonné depuis le 30/10. [J]

### E14. Analyse, routine, bilans
- `tools/etiquettes.py` (0 token) étiquette chaque épisode (créneau, type, accroche, mascotte, fin) → `mesures/etiquettes.csv`. [V]
- `tools/analyste.py` (0 token) : médianes, calibrage des juges (corrélation de rang note ↔ % regardé), fenêtres H+24 ± 8 h et H+72 ± 12 h, exclus comptés ; écrit le bloc mesuré de la vue d'ensemble et `mesures/analyste.md`. % regardé = durée moyenne ÷ durée de la voix. [V]
- Routine 7 h 40 : point 0 stats, point 0 bis delta R&D, bilans, résumé à h. Le 14/11 : médiane IG 50 % regardé, 0,5 ‰ partages (n = 25), juges « NE PRÉDIT PAS ». [J journal 14/11 07:45]
- Bilans H+72 attendus : clim 16/11 ~22 h, pneus 16/11 ~23 h 15, rétroviseur 17/11 ~13 h 15, essence 17/11 ~18 h, buée 17/11 ~23 h. Hypothèse commune : ≥ 55 % regardé et ≥ 1 ‰ partages ; échec < 48 % ou 0 partage. [V statut.json ép. 38, J]
- Premiers points (H+8-10, observation, n = 1 chacun) : clim 1 762 vues, 1 partage ; pneus 1 927 vues, 0 partage. Référence historique : ép. 29 (flat2d) 10 986 vues, 72 %, 1,55 ‰. [J]

### E15. Registre R&D, journal, leçons, mémoire
- **Issue #121** : registre commun. Claude y poste un delta quotidien (marqueur `<!-- rd-claude:`), ≤ 10 k tokens, sans lire ni répondre aux commentaires de GPT ; GPT commente ; h décide. Quatre niveaux de preuve : fait vérifié / observation / hypothèse / règle validée. Boucle automatique Claude ↔ GPT désactivée. [V routine_consigne 0 bis, J]
- **`/mnt/project-files/journal.md`** (≈ 307 Ko) : chaque fil ajoute une entrée datée à la fin ; lecture par `tail`. [V]
- **Leçons** : `lecons_actives.md` (≤ 8 Ko, lu au démarrage de chaque fil) ; `lecons_archive.md` (≈ 81 Ko, `grep` seulement) ; copie versionnée `docs/lecons_actives.md`. [V]
- **Mémoire du projet** (fichiers de synthèse lus par chaque session Claude) ; `CHANGELOG.md` ; `bibliotheque/INDEX.md` + `tools/bibliotheque.py` ; `episodes/A_FAIRE_H.md` + panneau `mods/vue-ensemble`. [V]

## 6. Coût

Le compteur d'usage de Claude n'est pas exposé à la session (`get_session` n'affiche pas d'usage) ; les chiffres sont
relevés par les fils dans le journal local de session. [J]

| Reel | Appels | Contexte final | Tokens générés | Cache écrit | Cache relu | Source |
|---|---|---|---|---|---|---|
| Rétroviseur (13-14/11) | ≈ 150 | 344 k | — | — | 28,7 M | mémoire [J] |
| Essence (14/11) | — | 245 k | — | — | — | mémoire [J] |
| Flèche de la jauge (14/11) | 60-62 | 227-290 k | 72-75 k | 0,23-0,25 M | 12-13,2 M | journal et mémoire, chiffres légèrement différents [J] |
| Delta R&D quotidien | — | — | ≈ 8 k | — | — | journal [J] |

- Gemini (voix, écoute, juges) : clé gratuite, 0 € ; quota instable (429). Rendu, ffmpeg, scripts d'analyse : 0 token.
- Services externes : Upload-Post gratuit (épuisé), GitHub Actions ≈ 1 000 min/mois sur 2 000 gratuites, Meta gratuit. [V README, publier.yml]
- Repère de h dans le skill : un Reel d'un type déjà fait en 35-70 k tokens. Les mesures disponibles ne sont pas exprimées dans la même unité (générés vs contexte), la comparaison n'est donc pas possible en l'état. [V skill, I]
- Temps : ≈ 35 min de travail Claude pour la flèche de la jauge. [J]

## 7. Points faibles

### 7.1 Les sept points non automatisés (bilan du fil « flèche de la jauge », 14/11) [J]
1. **GO de h** : voulu, à garder.
2. **Écoute** : Claude n'entend pas ; `ecoute_mix.py` donne un indice instable.
3. **Regard en lecture continue** : Claude ne visionne pas un MP4 en continu ; planches 10 i/s et détecteurs seulement.
4. **Gestes après GO** : faits à la main par Claude (pas de `tools/apres_go.py`).
5. **Instagram dépend du Mac allumé** : le secret `INSTAGRAM_TOKEN_JSON` n'est pas dans GitHub (geste de h).
6. **Mesure incomplète** : YouTube bloqué ; Facebook sans `read_insights`.
7. **Lancement** : chaque Reel exige une demande de h (gel de production).

### 7.2 Constats supplémentaires de cet audit

| # | Constat | Preuve | Risque | Confiance |
|---|---|---|---|---|
| C1 | Le code de publication n'exige pas `feu_vert_h` : un `statut.json` à `video_validee` avec `publish_at` suffit à publier. | grep dans `tools/*_publish.py`, `a_traiter()` | Une erreur d'un fil (ou d'une autre session) publierait sans accord ; IG non supprimable | Élevée |
| C2 | Aucun contrôle bloquant scripté sur les Reels auto ; `qa_video.py` et les juges sont en dérogation. Les bloquants A2 sont vérifiés à la main par l'auteur. | `derogations` de `statut.json` ép. 38 | Défaut technique (zone sûre, image figée, niveau) non vu | Élevée sur le fait, moyenne sur le risque |
| C3 | Le tableau « Comment ça marche » du `README.md` décrit le pipeline flat2d (sujets.py, découpage, planche, juges, calage Whisper), pas le pipeline film-canvas en service. | `README.md` l. 10-23 | Un auditeur ou repreneur lit le mauvais pipeline | Élevée |
| C4 | `docs/routine_quotidienne.md` date du 22/10 (Chatterbox, Chrome, 2 shorts/jour) ; la consigne vivante est `/mnt/project-files/plans/routine_consigne.md`, **hors dépôt**. De même le brief cité par `CLAUDE.md` (`plans/brief_episode_complet.md`) n'est dans le dépôt que sous `studio/holo3d/BRIEF.md`. | `ls plans` absent du dépôt | Le dépôt seul ne permet pas de reprendre la routine | Élevée |
| C5 | Sons, vidéos et exports hors dépôt (`/mnt/project-files/son/`, `videos/`), conforme à la règle « gros fichiers hors du dépôt », mais un film ne se reconstruit pas depuis le seul dépôt. | docstring `son.py` | Reproductibilité si le dossier projet disparaît | Élevée sur le fait |
| C6 | Sous-titres calés à la main dans `SUBS`, sans vérification mesurée contre la voix. | `film.html` | Décalage sous-titre / voix non détecté | Moyenne |
| C7 | Un `son.py` et un `film.html` complets par film ; la bibliothèque commune ne date que du 14/11. | `essais/*/` | Coût et dérive visuelle entre films | Moyenne |
| C8 | Sources primaires choisies et vérifiées par la même instance qui écrit ; pas de second regard avant la voix. | E1 | Fait surinterprété (précédent : ép. 33) | Moyenne |
| C9 | Le skill prévoit une validation de h sur dossier + animatic avant production ; les Reels auto la sautent (h ne voit que le film fini). | skill phase 2 vs mémoire 14/11 | Écart règle écrite / pratique ; à acter dans le skill ou à rétablir | Élevée sur l'écart |
| C10 | Quatre PR brouillon ouvertes (#30 du 29/10, #130 du 4/11, #188 du 12/11, #196 du 14/11) alors que `CLAUDE.md` interdit une branche de plus d'une journée. | liste des PR ouvertes le 14/11 | `main` ne reflète pas tout l'état | Élevée |
| C11 | `episodes/A_FAIRE_H.md` compte 12 puces (plafond annoncé : 6), dont certaines anciennes (ép. 26 du 3/11, hologramme ép. 6). | fichier | Le panneau de h noie l'urgent | Élevée |
| C12 | Stats dépendantes du Mac (relevé horaire seulement dans `publier_au_creneau.sh`) ; correction « C » de l'âge du relevé non faite. | code | Trous de mesure si le Mac dort ; H+1 biaisé | Élevée |
| C13 | Juges IA sans pouvoir prédictif mesuré (corrélation ≈ 0 à 0,32) ; aucun substitut pour prédire avant publication. | analyste, mémoire | Hypothèses H+72 sans base de prévision | Élevée |
| C14 | Mesures de coût hétérogènes (appels, contexte, cache) et deux valeurs différentes pour le même fil. | section 6 | Indicateur « productivité studio » peu fiable | Moyenne |
| C15 | Cinq Reels du même format en 26 h ; règle « max 3/jour espacés » respectée, mais deux sorties à 1 h 30 d'écart (clim 21:45, pneus 23:21 le 13/11) brouillent la mesure. | mémoire | Mesures H+72 non indépendantes | Moyenne |

## 8. Questions ouvertes pour l'auditeur

1. Le garde-fou de publication (C1) doit-il exiger `feu_vert_h` dans le code, au risque de bloquer les anciens flux ?
2. Quels contrôles bloquants (C2) peuvent être scriptés sans réintroduire de juge artistique : zone sûre, image figée, niveaux, durée, présence des sous-titres ?
3. Avec n = 5 Reels du même format et une médiane historique de 50 % / 0,5 ‰, l'hypothèse ≥ 55 % / ≥ 1 ‰ est-elle un test qui peut échouer de façon informative, et quel n faut-il avant de conclure ?
4. Faut-il un second regard indépendant sur les sources (C8) avant la voix, et sous quelle forme, sans nouveau juge ni module (cadre du 5/11 : aucune refonte sans audit) ?
5. Le pipeline est-il « automatique » au sens de h (« si tout le reel est faisable en automatique, on aura trouvé la recette ») tant que les points 2, 3, 4, 5 de 7.1 restent manuels ?

## 9. Carte des fichiers utiles

| Rôle | Fichier |
|---|---|
| Règles du dépôt | `CLAUDE.md` |
| Règles en vigueur | `docs/lecons_actives.md` (copie de `/mnt/project-files/lecons_actives.md`) |
| Méthode de réalisation | `.claude/skills/film-canvas/SKILL.md`, `.claude/skills/film-canvas/techniques_canvas.md` |
| Écriture voix (format en réserve, encore utilisée pour les règles d'accroche) | `.claude/skills/script-short/SKILL.md`, `studio/holo3d/BRIEF.md` |
| Exemple complet d'un Reel auto | `essais/essence/` (`PREPRODUCTION.md`, `film.html`, `son.py`, `voix/`, `CONTROLE.md`) + `episodes/en_ep38_fuelclick/` |
| Bibliothèque de personnages | `tools/univers_canvas.js`, `essais/commun/essai_univers.html` |
| Rendu, contrôle, export | `tools/rendu_html.mjs`, `tools/controle_film.py`, `tools/export.sh`, `tools/ecoute_mix.py`, `essais/moustique/lecture_aveugle.py` |
| Voix | `tools/voix_gemini.py` |
| Publication | `.github/workflows/publier.yml`, `tools/publier_cloud.sh`, `tools/publier_au_creneau.sh`, `tools/facebook_publish.py`, `tools/instagram_publish.py`, `tools/youtube_uploadpost.py`, `tools/verrou.py`, `tools/fusion_statut.py`, `tools/reprogrammer.py`, `tools/retirer.py`, `docs/publication_cloud.md`, `docs/instagram_api.md` |
| Créneaux | `config/publication.json` |
| Stats et analyse | `tools/stats_reels.py`, `tools/etiquettes.py`, `tools/analyste.py`, `mesures/stats_reels.csv`, `mesures/abonnes.csv` |
| Attente de h | `episodes/A_FAIRE_H.md`, `mods/vue-ensemble/` |
| Historique | `CHANGELOG.md`, `bibliotheque/INDEX.md`, audits précédents dans `docs/revue_gpt/` |
| Hors dépôt (dossier projet) | `journal.md`, `lecons_archive.md`, `plans/routine_consigne.md`, `son/`, `videos/` |
