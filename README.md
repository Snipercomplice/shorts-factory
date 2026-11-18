# shorts-factory

Usine à Shorts verticaux (1080x1920) : on lui donne un sujet, elle sort une vidéo prête à publier sur YouTube Shorts, TikTok, Instagram Reels, Facebook et Snapchat. Chaîne pilote : **Under the Hood** (@Underthehoodcars), une explication par vidéo sur le fonctionnement d'une voiture, en anglais.

Le dépôt contient toute la chaîne : règles d'écriture, textes, voix, images, montage, son, exports et publication. La branche `main` est la version de référence. Elle est mise à jour à chaque avancée validée (voir [CHANGELOG.md](CHANGELOG.md)).

## Comment ça marche

```
sujet ─► texte ─► voix ─► calage mot à mot ─► images ─► montage + son ─► exports ─► publication ─► analyse
         │        │       │                   │         │                │           │              │
   script-short  Gemini  align_voice.py     FLUX     studio/           export.sh   *_publish.py  analyse-shorts
   check_script  TTS     (faster-whisper)   schnell  (HyperFrames)                youtube_upload commentaires-short
```

| Étape | Outil | Où ça tourne | Validation humaine |
|---|---|---|---|
| 0. Concevoir (16/11) | skill `cerveau-editorial` + **recette `editorial/recette.md`** (une page, 17/11 ; règlement du 16/11 archivé) : pitch de 8 lignes (`editorial/selection/<date>.md`) ; après publication, fiche d'expérience complétée à H+3, H+24, H+72 | cloud | h accepte ou tue le pitch avant tout dessin ; h évalue le film fini et donne le feu vert de publication |
| 1. Choisir un sujet | `python3 tools/sujets.py --prochain` (file `sujets/file_sujets.json`, 6 portes mesurables du brief §0 v2.8 : S+E+D+I ≥ 10, le raton laveur peut faire l'erreur, croyance prouvée, perte visible à 0 s, scènes présentes, espacement), puis juge `tools/juges.py sujet` ; `episodes/CATALOGUE.md` (ce qui est déjà dit, table classée générée), `sujets/liste_30_sujets.md`, `production/sujets.json`, `tools/outliers.py` ; tendances de la semaine : dernier `recherche/radar/<date>.md` (`tools/radar.py`, chaque lundi par la tournée du Mac ; chaînes suivies dans `config/radar_chaines.txt`) | cloud (radar : Mac) | choix de h |
| 2. Écrire le texte (YouTube ≤ 30 s + TikTok 35-45 s) | **avant d'écrire** : `tools/essai_accroche.py attribuer episodes/<id> --type <type> --creneau <A/B/C>` tire la variante d'accroche A ou S (essai n° 2, `recherche/veille/ESSAIS.md`, protocole préenregistré : strate sujet × créneau, bilan à 3 niveaux, `arreter` = retour arrière) ; skill `script-short`, `tools/check_script.py` (dont la règle A de l'accroche, `tools/accroche.py`, ALERTE seulement en variante A ; `--historique` = accroches publiées et leurs stats IG), juge de clarté et d'accroche `tools/critique_planche.py --texte` (C0) | cloud | **« ok ép. N »** |
| 3. Voix | `tools/voix_gemini.py` (voix Kore ; dialogue à deux voix par `"speakers"` dans script.json, ex. papa = Algenib, même API et mêmes conditions, 17/11 ; profil par `voice_style` (« confidence » : narratrice claire, médiane F0 ≥ 170 Hz à vérifier, 17/11) ; garde le seul son du WAV renvoyé par Gemini et refuse une voix avec clic ou bruit final) ; `tools/reparer_voix.py` (vérifie/répare une voix ou une vidéo déjà mixée qui a ce défaut, ép. 6 à 24) ; repli `tools/voix_chatterbox.py` | cloud / Mac | écoute |
| 4. Calage mot à mot | `tools/calage.sh demander` (cloud → branche `tmp/align-<id>`) ; la tournée launchd du Mac lance `tools/align_voice.py` (faster-whisper) et repousse `words.json` ; `tools/calage.sh recuperer` ; **repli cloud** si la tournée ne répond pas : `PYTHONPATH=tools/whisper_cloud WHISPER_MODEL=small.en python3 tools/align_voice.py …` (openai-whisper, MIT, modèles hors Hugging Face, 37 s) | Mac, par la tournée, **0 session Claude** ; repli cloud | — |
| 5. Découpage et planche | **chaîne fixe** (`docs/chaine_fixe_plan_2026-10-30.md`) : l'IA écrit `episodes/<id>/decoupage.json` (une ligne par plan, scènes de `studio/flat2d/SCENES.md`) ; `tools/make_episode.py` → `episode.json`, `tools/lint_episode.py` (0 ALERTE : mots, silences, trous > 4 s, indicateur, orange, musique Mixkit, texte), `tools/planche.sh` → `/mnt/project-files/videos/<id>/planche.png` (8 images + texte + minutage, 25 s ; `--times` pour viser l'action de chaque plan), puis **juge automatique** `tools/critique_planche.py` (Gemini vision avec bascule sur 8 modèles Google, secours externe optionnel, puis juge Claude en code 3 ; grille §7 du brief + contrôle « monde réel », verdict P0/P1/manques, 2 tours au plus ; même outil `--video` après qa_video). Après la planche ok : **juge sans script** `tools/critique_planche.py episodes/<id> --sans-script` (deux appels : Gemini lit les 8 images SANS le texte et dit ce qu'elles affirment, puis compare au script ; P0 = une image contredit le message ou le message lu sans le son est l'opposé ; une image ambiguë = P1, jamais P0 ; `critique_aveugle.json`, étape `aveugle` du bord, facultative pour `--complet` ; retour arrière : `JUGE_AVEUGLE=0`). Scène absente de la bibliothèque : la routine publie quand même (qa_video 0 alerte) et l'écrit dans `episodes/scenes_a_faire.md`, la routine du lendemain dessine la 1re de la file. Style = motion design 2D `flat2d` (charte `studio/flat2d/CHARTE.md`, rendu dans le cloud ~4 min). Archive : `holo3d` (3D, Mac), FLUX | cloud | **« ok planche »** (jamais de rendu avant) |
| 6. Montage, son, contrôle | films Canvas : `tools/son_canvas.py` (briques communes des `son.py` d'essai : lecture, filtres, pose d'un enregistrement, pings et whooshs de synthèse, lecture des événements que la scène exporte par `rendu_html.mjs --timeline`, ducking sous la voix) ; `studio/produce.sh` (rendu + pack son Mixkit + mixage), puis `tools/qa_video.py` (format, durée, −14 LUFS, clic ou bruit de fin de voix, écran noir, image figée, zone sûre par pixels ; planche 10 i/s seulement si un test échoue) | cloud | **« ok vidéo ép. N »** |
| 7. Exports | `tools/export.sh` (60 i/s YouTube, 30 i/s autres, TikTok ≤ 9,8 Mo) | cloud ou Mac | — |
| 8. Publication | Instagram et Facebook par API (`instagram_publish.py`, `facebook_publish.py`) ; YouTube par Upload-Post (`youtube_uploadpost.py`, en attendant l'audit de notre API) ; TikTok : kit prêt à publier ; la question du public part seule en 1er commentaire (YouTube : `youtube_first_comment` d'Upload-Post ; Instagram : API), sans épinglage (aucune API ne le permet) ; les trois partent seuls, **sans le Mac**, par GitHub Actions (`.github/workflows/publier.yml` → `publier_cloud.sh`, toutes les 30 min, jetons en secrets GitHub : [docs/publication_cloud.md](docs/publication_cloud.md)) et, en secours, par la tournée launchd `publier_au_creneau.sh` (synchro main, toutes les 15 min) ; le premier qui passe publie, l'autre voit le verrou `verrou/<id>/<plateforme>` (`verrou.py`) ; `statut.json` fusionnés clé par clé (`fusion_statut.py`) ; changer `publish_at` sur main suffit à déplacer un créneau déjà programmé (`reprogrammer.py` : PATCH Upload-Post, Reel Facebook refait) ; chaque description porte une ligne « Good to know: » avec les exceptions du sujet (`publication.json` → `exceptions`, contrôlé par `lint_episode.py --publication` et le juge) ; corriger `publication.json` sur main suffit à mettre à jour un Reel Facebook ou un Short YouTube déjà envoyé (`maj_descriptions.py` ; YouTube seulement avec le jeton OAuth, légende Instagram non modifiable par l'API) ; retirer un Reel déjà publié : `retirer.py` (workflow `retirer.yml` lancé à la main, statut « retire » : Facebook supprimé, Instagram tenté) | GitHub Actions, Mac en secours | **« ok vidéo ép. N »** écrit dans `statut.json` |
| Contrôle son, « oreilles de Claude » (16/11) | `python3 tools/ecoute_mix.py export.mp4 --timeline t.json --impacts whump,hit --voix voix.wav@0.3 --carte c.png` : sonie et crête, bande « téléphone » (passe-haut 350 Hz), attaques et synchro son/image, chocs (mou, sourd, contraste ; appelle `tools/mesure_impact.py`), voix contre fond par soustraction de la voix recalée, silences, carte spectrogramme lue par Claude ; `--gemini [--reference film:t]` = écoute Gemini en questions fermées et A/B. Obligatoire avant de montrer un film à h (skill `film-canvas`). Consultatif sauf crête/écrêtage | cloud (Gemini en option) | l'oreille de h tranche |
| Moteur à sujets (17/11) | `python3 tools/moteur_sujets.py recolter` (cloud : Shorts qui battent leur chaîne, `config/moteur_chaines.txt`, + saisie semi-automatique) ; `partages urls.txt` (**Mac** : vues et partages TikTok de chaque vidéo, l'IP du cloud est bloquée) ; `classer lot.json` (note sur 14 partage d'abord, portes source / vrai / pas déjà fait) ; `aveugle` (5 moteur + 5 Claude mélangés pour h). Conception, calage et test : `sujets/moteur/CONCEPTION.md`. Données publiques gratuites, sans compte ; on lit des chiffres, on ne copie rien | cloud + Mac | h garde ou tue chaque sujet |
| Voir et entendre en spectateur (18/11) | `python3 tools/spectateur.py export.mp4 --voix voix.mp3 --script script.json` → `compte_rendu.md` seconde par seconde (mots entendus au mot près, hauteur de voix, fins de phrase, éveil/valence, sons, coupes, mouvement, texte à l'écran, lisibilité de l'objet à 0-2 s) + deux planches sous-titrées lues par Claude ; `prises p1.wav p2.wav --script … --reference …` classe des prises de voix ; `corpus` recalcule ce qui sépare nos Reels (balayage 3 s). Local, gratuit, sans Gemini. Contrôle film-canvas phase 4 point 11 | cloud ou Mac (≈ 1 min par film ; 2 Go de poids au premier lancement) | mesures, pas perception : l'oreille et l'œil de h tranchent |
| Moteur à scripts (18/11) | `python3 tools/moteur_scripts.py ouvertures pitch.json` puis `ecrire pitch.json` : Gemini texte propose, le code garde ce qui passe les portes (objet + problème entendus avant 2 s au débit de Kore, réponse cachée, aucun chiffre absent du pitch, ni débat, ni quiz, ni faute prêtée, ni ordre, ni consigne d'envoi, ni formule nominale ; script 55-72 mots, « I », « But », contractions), renvoie les échecs au générateur (3 tours) et écrit `ton` par phrase + `direction` (consignes d'intonation et d'émotion lues par `tools/voix_gemini.py`) ; `noter` contrôle un script écrit à la main ; `aveugle` = feuille A/B pour h. Calage sur 36 Reels et mode d'emploi : `scripts/moteur/` | cloud | h choisit le script et la prise à l'oreille |
| Croisements des relevés (18/11) | `python3 tools/croisements_stats.py [audition|abonnes|froid]` : 1re mesure Instagram à ≤ 2 h (vues, portée, partages, balayage 3 s), abonnés gagnés pour 1 000 vues par tranche de 4 h, Reels « froid » contre autres pendant le gel du 14-16/11. Lit seulement `mesures/` et `episodes/*/statut.json`. Doc : `recherche/2026-11-18_donnees_inexploitees.md` | cloud ou Mac (instantané) | classement « froid » fait à la main, après coup |
| Météo du public (18/11) | `python3 tools/meteo_public.py [--condition froid|neige|pluie|chaleur]` : prévision officielle à 7 jours des villes de `config/villes_public.txt` (pondérées par la part du public) → jours où la condition d'un sujet touche ≥ 40 % du public. Ne choisit jamais un sujet : dit quand sortir un sujet accepté dont le pitch porte une condition (h 18/11) | cloud ou Mac (≈ 5 s) | États-Unis seulement ; villes provisoires jusqu'à la sonde Meta |
| Sonde Meta (18/11) | onglet Actions → « Sonde Meta » → Run workflow (`.github/workflows/sonde.yml`, `tools/sonde_meta.py`) : pays, ville, âge du public Instagram ; métriques Reels pas encore relevées (vues Facebook croisées, visites du profil, abonnements) ; lecture Facebook sans `read_insights`. Lecture seule, résultat dans `mesures/sonde_meta.json` | GitHub Actions (mêmes secrets que la publication) | une fois, puis au besoin |
| Contraste du pic (17/11) | `python3 tools/contraste_pic.py export.mp4 heater --timeline t.json` : au temps fort, luminance, saturation, mouvement et son contre la médiane du film et les 5 s d'avant ; repères calés sur la pince (luminance ≥ ×1,4, mouvement ≥ ×15), son affiché sans seuil. Avant de montrer un film à h | cloud | provisoire, recalé à chaque avis de h |
| Banque de sons (17/11) | `python3 tools/banque_sons.py` : tous les WAV Mixkit déjà pris (`/mnt/project-files/son/*/`) mesurés une fois (durée, pic, attaques, part > 2 kHz, usage dans un film) → `production/banque_sons_mixkit.json` ; `cherche <mot>` pour en trouver un ; caler un son sur son attaque mesurée | cloud | licence Mixkit Sound Effects Free License, sans crédit |
| Impact en Canvas (16/11) | `tools/impact_canvas.js` : gel, secousse de caméra « trauma », enfoncement, éclat, débris, en fonctions pures du temps (paliers petit/moyen/gros) ; `python3 tools/mesure_impact.py export.mp4 <t> --mot <t_mot>` mesure le choc (sur la voix, creux avant, part jouée au téléphone, retombée sans mot, mouvement). Premier usage : avalanche du Reel neige sur le toit | cloud | valeurs tirées du skill game-feel (Apache 2.0) |
| Mini-guide « comment GUIDE » (16/11) | `guides/winter_manual/` (« The Winter Driving Manual », 22 pages, 7 chapitres, 19 sources officielles, `SOURCES.md`), rendu et contrôle des débordements `node tools/guide_pdf.mjs manual.html sortie.pdf [--png dossier]` ; envoi en message privé `python3 tools/guide_dm.py verifier|liste|tourner|essai` (private reply sous les commentaires GUIDE < 7 j, contrôle `is_user_follow_business`, puis lien du guide), interrupteur `config/guide.json`, mode d'emploi [docs/mini_guide.md](docs/mini_guide.md) | cloud (vérification : Actions « Mini-guide ») ; envoi : GitHub Actions « Stats des Reels » (sans le Mac, état en cache GitHub), tournée Mac (`publier_au_creneau.sh`) en secours ; page publique `underthehood-site/manual/` | en service depuis le go de h (16/11) ; `actif: false` coupe tout |
| Supervision de chaque étape (1/11) | un juge par étape, tous dans le dossier de bord `episodes/<id>/bord.jsonl` (`tools/bord.py` : chaque juge lit les verdicts d'avant, renvoie le défaut à l'étape qui l'a causé, écrit ce qu'il n'a pas examiné et l'écart à la référence externe) : `tools/juges.py sujet\|voix\|publication\|contradicteur`, `tools/critique_planche.py --texte` / planche / `--sans-script` / `--video` ; `tools/analyste.py` (stats ↔ notes des juges, relevés admis seulement dans H+24 ± 8 h / H+72 ± 12 h avec les exclus comptés, tests `tools/test_analyste.py`, bloc de la vue d'ensemble, tableau par étiquette accroche/mascotte/type/fin/créneau, abonnés gagnés par jour) ; `tools/veille.py` (chaque semaine, une étape comparée aux chaînes virales en permanence du radar → `recherche/veille/REFERENCES.md`, correctifs immédiats, `ESSAIS.md`) | cloud (Gemini) | — |
| 9. Analyse | relevé automatique `tools/stats_reels.py` (depuis le 16/11 GitHub Actions `.github/workflows/stats.yml`, Instagram seul : chaque heure, à chaque push sur main et après chaque tournée ; la tournée Mac en secours ; 1 h à 8 jours après la sortie, âge compté depuis l'heure IG réelle : API Instagram insights, API Graph video_insights, yt-dlp pour YouTube → `mesures/stats_reels.csv` ; tableau H+3 / H+24 / H+72 par Reel → `mesures/bilans_reels.md` ; balayage à 3 s (`reels_skip_rate` → `mesures/accroche_ig.csv`, affiché dans les bilans) ; pas de courbe de rétention dans l'API : capture de l'appli numérisée par `tools/courbe_retention.py` (% restant par seconde et perte par phrase de la voix, Pillow) ; au même passage, abonnés du compte Instagram et de la Page → `mesures/abonnes.csv`, jamais attribués à un Reel) ; `tools/etiquettes.py` (0 token : créneau, type, accroche A/S, mascotte, fin, essai par épisode publié → `mesures/etiquettes.csv`) ; `tools/essai_accroche.py bilan` (essai accroche A contre S) ; skills `analyse-shorts`, `commentaires-short`, `production/suivi_shorts.csv` ; **tableau des Reels** `tools/vue_reels.py` (meilleurs Reels, derniers sortis, gel, rythme, règles de `editorial/en_vigueur.json` → page claude.ai épinglée, republiée toutes les 2 h de 8 h à 22 h par une tâche planifiée qui relance aussi `stats.yml`) | Mac / cloud | — |
| Vidéo longue 16:9, chaîne FR (1/11) | même chaîne en options `--long` / `--16x9` / `format: "16x9"` : `texte_long.py` (texte lisible `texte.txt` → `script.json`, `--lire` pour la relecture), `check_script.py --long`, `lint_sources.py`, `juge_texte_long.py` (juges Gemini clarté par chapitre + contradicteur, 2 tours, 2.11), `voix_gemini.py --long` (Algieba par paragraphe, `episodes_fr/prononciation_commune.json`), `voix_retouche_long.py` (refait seulement les phrases changées d'une voix déjà validée et les recolle, prises gardées sur disque, 15/11), `qa_voice.py --long` / `--mots-a-risque`, `chapitres_long.py` (projet flat2d par chapitre, rendu en tâche de fond, assemblage, export YouTube), `lint_episode.py --long` (score « risque diaporama »), `sons_mixkit.py` (chercher et prendre bruitages et musiques Mixkit, provenance dans `sons.json`), `piste_sons.py` (ambiances et bruitages calés sur les plans → `bruits.wav`), `mix.py --long` (−14 LUFS, musique par chapitre au fader lent, `--bruits`), scènes papier `studio/runtime/elements/flat2d_fr.js` (SCENES.md §4 quater ; personnage Paul : clé `paul`, scène `reaction`, 17/11), voix à `debit_cible` 3,0 mots/s (17/11), rendu 4K `RESOLUTION=4k` ramené en 1440p à l'export (≈ 25 h de calcul dans le cloud pour 14 min : y préférer `RESOLUTION=1440p` natif, ≈ 1 h mesuré le 15/11), `srt_long.py`, `qa_video.py --16x9`, `planche.sh --video`, `kit_publication.py`, `voix_factice.py` (banc d'essai sans appel payant) ; Shorts protégés par `test_long.py --rendu` ; mode d'emploi [docs/chaine_fr/moteur_long.md](docs/chaine_fr/moteur_long.md) | cloud | h envoie lui-même le kit |

## Arborescence

```
editorial/        cerveau éditorial : audiences, bibliothèque créative (mecanismes.md), historique des expériences (une fiche par Reel), fiches de sélection
bibliotheque/     toute la documentation (dépôt + dossier projet) triée par catégorie : INDEX.md ; contrôle tools/bibliotheque.py
.github/workflows publication sans le Mac (publier.yml, GitHub Actions)
.claude/skills/   méthodes réutilisables (cerveau-editorial = concevoir et apprendre ; film-canvas = réaliser une animation ; écriture, métadonnées, analyse, commentaires ; production-quotidienne obsolète)
config/           créneaux et cadence de publication (publication.json)
docs/             modes d'emploi : routine quotidienne, API Instagram/Facebook/TikTok, programmation Chrome, guide de la vidéo longue en français (`docs/video_longue_fr.md`, avant le 1er essai), revue critique Claude × GPT (`docs/revue_gpt/` : audit, réponses, règles ; discussion en issue)
episodes/<id>/    un dossier par épisode : script.json, episode.json, words.json, timeline.json, statut.json, voix.mp3
episodes_fr/<id>/ chaîne FR (vidéos longues 16:9) : script.json long, sources.md, decoupage/<cN>.json, publication.json ; _gabarit/, _demo_moteur/ (banc d'essai)
mods/             panneau « vue d'ensemble » pour Claude (mods/vue-ensemble), listé par .claude-plugin/marketplace.json
marque/           identité visuelle (photo de profil, bannière, réglages YouTube Studio)
production/       profil de la chaîne (chaine.md), suivi des chiffres, analyses, commentaires
site/             pages publiques exigées par les API (confidentialité, conditions)
studio/           moteur de montage : bibliothèque de scènes HyperFrames, son, rendu (voir studio/README.md)
sujets/           réserve de sujets
third_party/      code tiers repris, avec sa licence
tools/            scripts : contrôle des textes, voix, calage, chaîne fixe (make_episode, lint_episode, planche, qa_video, test_chaine_fixe), mixage, export, planning, publication
mesures/          métriques d'usine (tokens, temps, reprises par épisode)
```

**Médias existants avant génération** : `bibliotheque/medias.csv` indexe les photos et vidéos de banques déjà contrôlées (source exacte, résolution, licence, identification, statut) ; `python3 tools/medias_commons.py` inventorie une catégorie Wikimedia Commons. Chercher là avant de générer une image. `python3 tools/montage.py decoupage.json sortie.mp4` monte ces médias réels (cadres, coupes et fondus, accéléré réel, étalonnage, textes) sans inventer un pixel, et refuse toute source absente de l'index ou non « retenu » : méthode et format dans [docs/montage_medias_reels.md](docs/montage_medias_reels.md), exemples dans `essais/jasmin/v4/`.

## Documentation

[bibliotheque/INDEX.md](bibliotheque/INDEX.md) : chaque document du projet (brief, recherches, plans, modes d'emploi, son, marque) rangé par catégorie (sujets, écriture et accroches, viralité, montage, son, voix, automatisation, publication, analyse, outils évalués, marque, archives), sans déplacer les fichiers. `python3 tools/bibliotheque.py` liste les documents non classés et les liens morts (code 1) ; `--publier` recopie la bibliothèque dans `/mnt/project-files/bibliotheque/` pour la lire dans l'app.

## Produire un épisode

```bash
python3 tools/essai_accroche.py attribuer episodes/<id> --type <type> --creneau <A|B|C>  # variante d'accroche A ou S, AVANT d'écrire
python3 tools/check_script.py episodes/<id>             # 0 ALERTE avant la voix (dont « clarté », brief §2 ter)
python3 tools/sujets.py --prochain                      # prochain sujet qui passe les portes (file sujets/file_sujets.json)
python3 tools/juges.py sujet episodes/<id> "$(python3 tools/sujets.py --proposition <id_sujet>)"  # juge indépendant, AVANT le texte
python3 tools/critique_planche.py episodes/<id> --texte  # juge de clarté, texte seul, ok avant la voix
python3 tools/critique_planche.py episodes/<id> --sans-script  # après la planche ok : les images seules disent-elles le message ?
python3 tools/voix_gemini.py episodes/<id>              # voix.mp3 (YouTube)
python3 tools/juges.py voix episodes/<id>               # Gemini écoute : mots, ligne à retenir appuyée, débit
python3 tools/voix_gemini.py episodes/<id> --tiktok     # voix_tiktok.mp3
git add episodes/<id>/voix.mp3 episodes/<id>/script.json && git commit -m "<id> : voix"
bash tools/calage.sh demander episodes/<id>             # → tmp/align-<id> ; la tournée Mac cale (≤ 30 min)
bash tools/calage.sh recuperer episodes/<id>            # words.json + timeline.json (code 2 = pas encore)
python3 tools/plans_vus.py episodes/<id> --idees        # plans pas vus dans les 5 derniers épisodes (≥ 4 exigés)
#   puis l'IA écrit episodes/<id>/decoupage.json (studio/flat2d/SCENES.md, leviers de variété §4 bis)
python3 tools/make_episode.py episodes/<id>             # decoupage.json → episode.json
python3 tools/lint_episode.py episodes/<id>             # 0 ALERTE avant la planche
bash tools/planche.sh episodes/<id>                     # planche.png pour « ok planche »
bash studio/produce.sh episodes/<id>                    # → exports/<id>/ (~4 min dans le cloud)
python3 tools/qa_video.py episodes/<id>                 # 0 ALERTE avant « ok vidéo »
python3 tools/sfx_maison.py                            # bruitages maison_* absents du pack (dans le pack son, hors git)
node tools/rendu_html.mjs scene.html sortie.mp4 --fps 30 --timeline tl.json   # scène HTML autonome (draw(t)) → MP4, hors moteur (essais/moustique)
<script src="../../tools/univers_canvas.js">           # univers commun des Reels film-canvas : raton, papa, berline, route, station, pompe (pièces à composer en plans neufs)
python3 tools/controle_film.py film.mp4 --coupes 3.9,6.9 --planche raccords.png   # contrôle mesuré d'un film exporté : saut à chaque coupe, sauts hors coupe, images figées, secondes immobiles, zone la plus lumineuse (--lum)
python3 tools/montage.py decoupage.json sortie.mp4      # montage de médias réels indexés (photos, vidéos de banques) → MP4 muet ; --planche, --image, --manifeste
python3 tools/test_chaine_fixe.py [--qa]                # tests de régression des contrôles
```

Détail du format `episode.json` : [studio/README.md](studio/README.md) ; format du découpage et bibliothèque de scènes : [studio/flat2d/SCENES.md](studio/flat2d/SCENES.md) (20 scènes au 5/11, dont hydrolock et parkpawl : road, street jour/nuit, cutaway, graph, flow, pedal, wheel, top, steering, cabin, heater (voiture en coupe, chaleur moteur → chauffage → conducteur), station, rain, rear, brakefluid, phone, endcard, et `personnage` = héros muet raton laveur mécano qui fait l'erreur et la subit (`actions` comiques : glisse, fumée, éclaboussure, projection, sueur, fierté ratée), aussi `perso` dans la scène (`in_scene`) ou en médaillon sur tout plan (essai radical n° 1) ; sur toutes : miroir `flip`, roulis `r`, `tint`, `weather` ; sur street/road/station : `decor` = 12 arrière-plans selon le mood (SCENES.md §4 ter) ; au moins 4 plans nouveaux par épisode, contrôlés par `tools/plans_vus.py` dans le lint). Chantier : [docs/chaine_fixe_plan_2026-10-30.md](docs/chaine_fixe_plan_2026-10-30.md) (étapes 1-5 livrées le 30/10 : outils + calage par la tournée Mac + brief v2 `studio/holo3d/BRIEF.md` ; reste : étape 6, ép. 11 par Opus 5.5). Métriques d'usine : `mesures/chaine.csv`. Routine quotidienne : [docs/routine_quotidienne.md](docs/routine_quotidienne.md).

## Produire une vidéo longue (chaîne FR)

Ordre des commandes, du texte au kit de mise en ligne : [docs/chaine_fr/moteur_long.md](docs/chaine_fr/moteur_long.md). Avant toute PR qui touche `studio/` : `python3 tools/test_long.py --rendu` (les Shorts doivent sortir identiques).

## Installation

- **Cloud (Claude Code)** : Node 22+, Python 3.11+, ffmpeg, police Inter Display. `cd studio && npm ci`.
- **Mac (Apple Silicon, 16 Go)** : `pip install -r tools/requirements_mac.txt` ; mflux pour FLUX ; tâches longues sous `caffeinate -i`, une seule tâche lourde à la fois (FLUX prend 15 Go).
- **Secrets** : jamais dans le dépôt. Jetons dans `~/.config/shorts-factory/` sur le Mac, recopiés dans les secrets GitHub Actions pour la publication sans le Mac ([docs/publication_cloud.md](docs/publication_cloud.md)) ; clé Gemini injectée par le proxy du cloud (sinon `GEMINI_API_KEY`).

## Vue d'ensemble (panneau à côté du chat)

`mods/vue-ensemble` : un panneau Claude qui relit `origin/main` toutes les 5 min et affiche ce qui attend h (`episodes/A_FAIRE_H.md`), les épisodes en cours et leur étape (`statut.json`), les prochaines publications en heure de Paris, les stats de `production/suivi_shorts.csv` et la fin du journal. Commande `/vue` pour le rouvrir.
Installation (app Claude du Mac, onglet Code) : + à côté du champ de saisie → Plugins → Add marketplace `Snipercomplice/shorts-factory` → Add plugin `vue-ensemble`. En terminal : `claude plugin install vue-ensemble --marketplace Snipercomplice/shorts-factory`. Réglage `depot` : clone lu (par défaut le dossier de la session, sinon `~/shorts-voix-test/tournee`) ; le panneau ne fait jamais de `git fetch`, la tournée s'en charge.

## Licences des briques

| Brique | Licence | Usage commercial |
|---|---|---|
| HyperFrames (montage) | Apache 2.0 | oui |
| FLUX.1 schnell (images) | Apache 2.0 | oui |
| Fond 2D `flat2d` (voiture, décor, graphes, personnage raton laveur : dessins originaux du dépôt) | propriété du projet | oui |
| three.js r171 + esbuild + puppeteer-core (scène 3D `holo3d`) | MIT / MIT / Apache 2.0 | oui |
| OpenCV (`tools/montage.py` : cadrage et étalonnage des médias réels ; `essais/jasmin/eclosion.py` : morphing par flot optique) | Apache 2.0 | oui |
| Médias de banques (`bibliotheque/medias.csv`, inventaire `tools/medias_commons.py`, montage `tools/montage.py`) | Pexels / Pixabay / Unsplash (hors Unsplash+) / Mixkit (licence « Free ») : libre sans crédit ; Wikimedia : par fichier (CC0 et domaine public sans crédit, CC BY avec crédit, CC BY-SA écarté) ; YouTube, Vimeo, Reddit : autorisation écrite de l'auteur | oui, licence relevée par média avant usage |
| Modèle CarConcept (Khronos glTF Sample Assets, Eric Chadwick / DGG) | CC-BY 4.0 | oui, crédit en description ; plaque et emblème (logos Khronos) retirés |
| ~~Pack son v1 : musiques Kevin MacLeod (incompetech)~~ | CC BY 4.0 | plus utilisées depuis le 30/10 (h : aucun crédit) ; `lint_episode.py` les refuse |
| Pack son v1 : bruitages et 10 musiques Mixkit (2 le 28/10, 8 le 30/10 ; liste et `peak_in_file` dans `studio/flat2d/SCENES.md` §3, preuves dans `MANIFEST.md`) | Mixkit Sound Effects / Stock Music Free License | oui (vidéos en ligne, réseaux sociaux), sans crédit ; interdit : CD/DVD, TV/radio, jeux ; pas de revente du pack, hors git |
| Pack son v2 (29/10) : voiture, rue, transitions, pops, clics Mixkit (`/mnt/project-files/son/pack_v2`) | Mixkit Sound Effects Free License | oui, sans crédit ; pas de revente du pack, hors git |
| Chaîne FR (4/11) : ambiances, bruitages (WAV d'origine) et musiques Mixkit par épisode (`/mnt/project-files/son/<id>/`, provenance `episodes_fr/<id>/sons.json`) | Mixkit Sound Effects / Stock Music Free License | oui (vidéo en ligne monétisée), sans crédit ; pas de revente du fichier seul, hors git |
| Scènes papier FR `flat2d_fr.js` (maison, pictogrammes, personnage Paul, molécules, carte…) : dessins originaux du dépôt | propriété du projet | oui |
| Décors HDRI Poly Haven (rue, `backdrop` de holo3d, téléchargés par `get_models.sh`) | CC0 (polyhaven.com/license) | oui, sans crédit ; hors git |
| Pack son v1 : alternatives OpenGameArt | CC0 | oui, sans crédit |
| Prévisions météo api.weather.gov (`meteo_public.py`) | domaine public (NOAA / National Weather Service, œuvre du gouvernement fédéral américain) | oui, sans clé ni crédit ; Open-Meteo écarté (API gratuite non commerciale) |
| faster-whisper (calage, `spectateur.py`) | MIT (code et poids small.en) | oui |
| `spectateur.py` : Praat via praat-parselmouth | GPL-3 (bibliothèque appelée, non redistribuée ni modifiée) | oui |
| `spectateur.py` : émotion de la voix, poids 3loi/SER-Odyssey-Baseline-WavLM-Multi-Attributes (+ microsoft/wavlm-large) | MIT ; données d'entraînement MSP-Podcast sous licence académique : sert de mesure interne, rien de publié n'en sort ; code du modèle recopié dans l'outil (pas de `trust_remote_code`) | oui (poids MIT) |
| `spectateur.py` : sons, MIT/ast-finetuned-audioset-10-10-0.4593 | BSD-3-Clause | oui |
| `spectateur.py` : texte à l'écran, RapidOCR (modèles PaddleOCR) ; OpenCV ; PyTorch ; transformers | Apache-2.0 / Apache-2.0 / BSD-3 / Apache-2.0 | oui |
| pyloudnorm (loudness ITU BS.1770 : voix, mixage, contrôles) | MIT | oui |
| openai-whisper (calage de repli dans le cloud, `tools/whisper_cloud/`) | MIT (code et poids) | oui |
| Gemini vision et audio (juges `tools/critique_planche.py`, `tools/juges.py`, `tools/veille.py` : Gemini regarde des Shorts publics par leur URL, rien n'est copié) | API Google, conditions Gemini API | oui (sortie = verdict texte, rien de publié) |
| Juge de secours OpenAI-compatible (ex. xAI Grok), inactif par défaut | conditions de l'API choisie, clé dans le proxy | oui (verdict texte) ; à vérifier avant activation |
| Chatterbox (voix de repli) | MIT | oui |
| Gemini TTS (voix) | conditions de l'API Google | à vérifier avant revente |
| Gemini texte (générateur du moteur à scripts, 18/11 : 3.5 Flash-Lite) | conditions de l'API Google (Gemini API Additional Terms), même accès que la voix | oui pour le texte produit, mêmes réserves que la voix avant revente |
| yt-dlp (radar, outliers) | Unlicense | oui ; on ne lit que des titres et des vues, aucune vidéo copiée |
| Police Inter (PDF du manuel d'hiver, police système du cloud) | SIL Open Font License 1.1 | oui ; intégration dans un document permise, pas de vente de la police seule |
| API Instagram, messagerie (private replies, profil, conversations ; `tools/guide_dm.py`) | Meta Platform Terms et Developer Policies ; accès standard (compte possédé), sans examen de l'app | oui ; messages marqués « Automated message » |
| Flux publics Google (saisie semi-automatique YouTube, Google Actualités RSS, Google Trends RSS) pour le radar | conditions Google, sans clé | lecture interne seulement ; rien n'est republié |
| GitHub Actions (publication sans le Mac) | service GitHub, 2 000 min/mois gratuites en dépôt privé | oui |
| cloudflared (tunnel pour Instagram, Mac et GitHub Actions) | Apache 2.0 | oui |
| Upload-Post (envoi YouTube) | service payant à l'usage, formule gratuite 10 envois/mois | oui |
| Musique et bruitages | synthétisés par `studio/sound.py` | oui |
| Bruitages « maison_ » (clunk, cliquet, rembobinage, clic) | synthétisés par `tools/sfx_maison.py` (numpy, propriété du projet) | oui, sans crédit |

Exclus : Remotion (licence entreprise), XTTS, F5-TTS, Fish Audio, MiniMax H3 (non commerciaux ou interdits en UE/US).

## Règles qui ne bougent pas

- Un short = une idée, un chiffre, aucun calcul. Écrit pour l'oreille (skill `script-short`, §4 bis).
- Accroche < 3 s avec une image forte. Fin = question-titre de l'épisode suivant.
- Jamais d'écran vide, zone sûre respectée (`SAFE_ZONE=1` en brouillon).
- Mention « contenu synthétique » = Oui. Rien n'est publié sans « ok vidéo ép. N ».
