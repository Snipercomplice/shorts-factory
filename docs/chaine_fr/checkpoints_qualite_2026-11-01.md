# Carte des checkpoints qualité : vidéo longue FR (15-20 min), du sujet à l'analyse

Demande de h (1/11/2026 21:34Z) : « avant de commencer, fais une immense recherche pour baliser tous les checkpoints du
workflow pour sortir vraiment un produit de qualité supérieure dans tous les aspects ». Ce document liste, étape par
étape, **chaque contrôle** que doit passer une vidéo longue avant d'aller plus loin : ce qu'on vérifie, le seuil, qui
vérifie (code, juge IA, h), l'outil (existant ou à écrire) et la source du seuil. Il complète `docs/video_longue_fr.md`
(règles de production) et `DEMARRAGE.md` (mentalité) ; en cas de conflit sur une règle de production, le guide gagne ;
en cas de conflit sur un seuil de contrôle, ce document gagne et le guide est mis à jour.

Légende des preuves : **S** source externe (lien en fin de document), **M** mesuré par nous (projet anglais),
**R** règle de h, **?** hypothèse à confirmer sur la première vidéo. Qui contrôle : **code** (script, 0 session),
**juge** (Gemini ou Claude, instable : ne retenir qu'un signal répété), **h** (seul juge de ce qui se voit et s'entend).

## 0. Principes des checkpoints (ce que la recherche change par rapport au guide actuel)

1. **Un contrôle = un outil, un seuil chiffré, un verdict bloquant.** Une règle écrite sans outil n'est pas appliquée
   (leçon du 31/10). Chaque ligne ci-dessous dit l'outil ; « à écrire » = chantier §13.
2. **Le vrai risque de la chaîne est économique, pas technique** : une chaîne à voix IA sans visage est jugée au niveau de
   la **chaîne entière** par la règle YouTube « contenu inauthentique » (15/7/2025). Ce qui la protège : recherche
   originale par vidéo, scènes dessinées pour le sujet, structure qui varie, cadence humaine (S1, S2, S3). Les
   checkpoints 1.5, 2.9 et 10.3 existent pour ça et manquaient au guide.
3. **Une voix IA posée sur une animation 2D n'exige aucune étiquette « IA » sur YouTube** (contenu non réaliste ; la
   règle vise ce qui imite une personne ou un événement réel), ni, selon la lecture la plus probable de l'article 50 du
   règlement européen sur l'IA en vigueur depuis le 2/8/2026, de mention obligatoire (pas de deepfake, pas de personne
   réelle imitée). On **dit quand même « voix de synthèse » dans la description** : coût nul, confiance en plus
   (S4, S5, S6 ; confiance 75 % sur l'article 50, à relire si on génère un jour des images réalistes).
4. **La seule musique « douce à −32 dB » est très en dessous des usages** (documentaire : −20 à −25 dB sous la voix ;
   accessibilité WCAG : ≥ 20 dB). C'est un choix de h, pas une erreur ; le checkpoint vérifie que le rapport mesuré est
   bien celui décidé, et que la musique reste audible aux changements de chapitre (S7, S8).
5. **Les chiffres de santé publique divergent déjà entre nos sources** : `sujets/longues_fr.md` dit « ≈ 4 000
   intoxications par an » (Santé publique France, page « enjeux ») ; info.gouv.fr (3/11/2021) dit « 1 300 épisodes,
   près de 3 000 personnes, une centaine de décès » ; la page « données » de SpF renvoie à GÉODES. Le checkpoint 1.3
   (deux sources primaires concordantes, ou le chiffre est reformulé en ordre de grandeur) est obligatoire avant la voix (S9, S10).

## 1. Sujet (avant d'écrire une ligne)

| # | Contrôle | Seuil | Qui | Outil | Preuve |
|---|---|---|---|---|---|
| 1.1 | Les 5 portes de `sujets/longues_fr.md` (impact chiffré, croyance corrigée, conseil du jour même, 6-8 chapitres de mécanisme, montrable en 2D) | 5/5, chacune avec sa preuve écrite | code + juge sujet | `tools/sujets.py --long` (à écrire : lit `sujets/longues_fr.md`), `tools/juges.py sujet` | R, M (brief §0 v2.8) |
| 1.2 | Liste des sources primaires **avant** le plan : organisme officiel, fabricant, norme, étude ; pas de presse, pas de blog | ≥ 1 source primaire par chapitre prévu, lien + date de consultation | code (présence) + h (choix) | `episodes_fr/<id>/sources.md` (gabarit `episodes_fr/_gabarit/sources.md`, contrôlé par `lint_sources.py`, écrit le 1/11) | S11 (Kurzgesagt : « sourcesheet » par vidéo), S12 (chaînes FR : 20-40 h de travail par 20 min, recherche d'abord) |
| 1.3 | Chaque chiffre-clé a **deux sources primaires concordantes**, ou il est dit en ordre de grandeur (« environ une centaine de morts par an ») | 0 chiffre à une seule source | code (compte) + juge « contradicteur » | `tools/lint_sources.py` (écrit le 1/11 : chaque nombre dit est dans `sources.md`, exact = 2 sites, sinon ordre de grandeur dit) | §0.5, S9, S10 |
| 1.4 | Pas de conseil de santé ou de sécurité contraire aux autorités (ARS, SpF, fabricant) ; la vidéo cite l'autorité quand elle conseille | 0 écart ; conseil = citation d'une autorité | juge + h | grille du juge texte, question explicite « ce conseil est-il celui de l'autorité ? » | S13 (règle YouTube : désinformation médicale, contexte éducatif admis s'il est explicite) |
| 1.5 | Le sujet n'est pas déjà traité par une chaîne FR de référence avec le même angle ; notre angle est nommé en une phrase (« ce que ça te coûte », « la croyance corrigée ») | angle écrit ; 3 titres concurrents listés | code (yt-dlp sur 5 chaînes FR) + h | `tools/radar.py` réglé sur les chaînes FR (à faire) | S1, S2 (originalité = critère de monétisation) |
| 1.6 | Saison et actualité : le sujet a une raison de sortir ce mois-ci (CO = novembre) | une phrase | h | `sujets/longues_fr.md` colonne statut | ? |

**Sortie de l'étape** : `sujets/longues_fr.md` à jour, `sources.md` créé, angle écrit. h dit « ok sujet ».

## 2. Plan et texte (avant la voix)

| # | Contrôle | Seuil | Qui | Outil | Preuve |
|---|---|---|---|---|---|
| 2.1 | Ouverture à froid : conséquence montrée et dite dans les **15 premières secondes**, promesse en une phrase avant 30 s ; aucun « bonjour », « aujourd'hui », « dans cette vidéo » | mots interdits = 0 ; conséquence avant la seconde 15 (chronométré à 2,6 mots/s) | code | `check_script.py --long` (écrit le 1/11, `tools/check_long.py`) | S14 (intro = % restant à 30 s ; > 50 % = bon), S15 (mémo MrBeast), M |
| 2.2 | Une grande boucle ouverte, déclarée avant 90 s, rappelée vers la moitié, fermée au dernier chapitre | champs `boucle.ouverte`, `boucle.rappel`, `boucle.fermee` renseignés avec le n° de phrase | code | `script.json` (gabarit long) + `check_script.py --long` | S15, guide §2 |
| 2.3 | Chapitres : 6-8, chacun 1 min 30-3 min (≈ 230-470 mots), une question en ouverture, une mini-révélation, un pont « mais / alors » (jamais « et puis », « ensuite », « passons à ») | 100 % des chapitres ; mots de pont interdits = 0 | code | idem | S16 (but / therefore), guide §2 |
| 2.4 | ≤ 2 nombres par chapitre, chaque nombre traduit pour le spectateur (en euros par an, en minutes, en « une pièce sur deux ») | 0 chapitre à 3 nombres ; chaque nombre suivi d'une traduction dans la même phrase ou la suivante | code (compte) + juge clarté | idem + `critique_planche.py --texte` | M (« embrouillé » au-delà de 2) |
| 2.5 | Relances à ~3 min et ~6 min : un moment fort, simple, visuel, écrit dans le plan comme tel ; puis un « rehook » (question directe, mise en jeu, retour à la boucle) **toutes les 2-3 min** | champs `relances[]` avec minutage ; écart max entre deux relances ≤ 3 min | code | idem | S15, S17 |
| 2.6 | Oralité : phrases de 5-25 mots, mot important en fin de groupe, une adresse unique (« tu » ou « vous »), nombres en lettres, ≤ 1 question rhétorique par 45 s, une phrase de rappel toutes les ~3 min | phrases > 30 mots = 0 ; mélange tu/vous = 0 ; chiffres en chiffres = 0 | code | idem (règles du guide §3 codées) | M, S18 (prosodie FR) |
| 2.7 | Fin : la boucle se ferme, une phrase « à retenir », arrêt net. Mots interdits : « pour conclure », « on arrive à la fin », « n'oublie pas de t'abonner » | 0 mot interdit ; dernière phrase ≤ 15 mots | code | idem | S15, S17 |
| 2.8 | Charge cognitive (Mayer) : une idée par passage, pas de texte à l'écran qui répète la voix mot pour mot (redondance), signal visuel sur l'élément dont on parle | le découpage (§5) hérite ; ici : chaque chapitre porte son `image_mecanisme` (ce qu'on verra) | juge + h | `script.json` champ par chapitre | S19 |
| 2.9 | Empreinte humaine et originalité (règle « inauthentique ») : le texte contient ≥ 1 élément qu'aucun générateur ne sortirait tel quel : exemple daté et sourcé propre à la France ou la Belgique, calcul fait pour le spectateur, position tranchée sur la croyance | ≥ 3 par vidéo, listés dans `script.json.originalite` | h | gabarit | S1, S2, S3 |
| 2.10 | Lecture complète **à voix haute** par la session (chronomètre) : durée cible 15 min ± 1 à 2,6 mots/s (2 200-2 500 mots) | mots ÷ 2,6 = 840-960 s | code | `estimate_words.py` | M (2,57 mots/s Algieba) |
| 2.11 | Juge de clarté par chapitre, puis juge contradicteur (sans brief, contre une chaîne FR de référence) ; verdict répété sur ≥ 2 tours | tous ok, écart à la référence nommé | juge | `critique_planche.py --texte`, `juges.py contradicteur` | R (DEMARRAGE §2) |
| 2.12 | Relecture de h : texte entier, avec `sources.md` à côté | « ok texte » | h | — | R |

**Sortie** : `script.json` (gabarit long) + `sources.md` verrouillés. Aucune voix avant « ok texte ».

## 3. Voix (Gemini TTS Algieba, par morceaux)

| # | Contrôle | Seuil | Qui | Outil | Preuve |
|---|---|---|---|---|---|
| 3.1 | Un morceau par paragraphe (30-60 s), phrase précédente en contexte, modèle `gemini-3.8-flash-tts` seul, gabarit `AUDIO PROFILE / SCENE / DIRECTOR'S NOTES / TRANSCRIPT` | 0 morceau > 70 s | code | `voix_gemini.py --long` (écrit le 1/11, `tools/voix_long.py` ; pas encore essayé avec une vraie clé) | M (prise longue : −0,3 mots/s, Whisper 95 %), S20 |
| 3.2 | Débit par morceau | 2,5-3,0 mots/s ; 2,2-2,5 sur la phrase « à retenir » ; sinon régénérer (3 essais max, puis `atempo` ≤ ±6 %) | code | idem (mesure mots ÷ durée) | M |
| 3.3 | Couture de timbre : F0 médiane du morceau vs médiane de l'épisode ; volume normalisé par morceau | écart ≤ 1 demi-ton ; volume ±1 dB | code | idem (librosa/pyin) | M (1,3 demi-ton mesuré = limite audible) |
| 3.4 | Transcription de contrôle (Whisper `small` FR) sur la voix assemblée : mots retrouvés, et **liste des écarts** (nombres mal lus, sigles, liaisons, mots avalés) | ≥ 97 % ; **0 écart sur un nombre ou un nom propre** (chaque écart relu par la session, régénéré si réel) | code + session | `qa_voice.py --long` (à étendre : diff mot à mot, nombres normalisés) | M, S21 (WER TTS FR de référence 2-2,7 % : au-delà de 3 %, c'est nous) |
| 3.5 | Prononciation ciblée : liste de mots à risque par épisode (sigles « CO », unités, marques, nombres composés « quatre-vingt-dix ») écoutés un par un | 0 faute ; les mots à risque s'écrivent en lettres ou en phonétique dans le texte envoyé | code (extrait les occurrences) + h (écoute 30 s de mots à risque) | `qa_voice.py --long` / `--mots-a-risque` (écrit le 1/11, `tools/qa_voice_long.py`) + `episodes_fr/prononciation_commune.json` | ? (Gemini TTS lit « CO » tantôt « cé-o », tantôt « co » : à mesurer) |
| 3.6 | Silences : 0,3-0,5 s entre phrases, ~1 s entre idées, 1,5-2 s aux chapitres ; aucun silence > 2,2 s hors chapitre ; aucune coupure de mot | 0 alerte | code | `shorten_pauses.py` + `qa_voice.py` | M, guide §4 |
| 3.7 | Monotonie sur 15 min : variation de hauteur par chapitre ; profil « récit / explication / révélation » appliqué selon le type de passage | plage F0 (p10-p90) ≥ 3 demi-tons par chapitre ; 3 profils présents | code | `voix_gemini.py --long` (profil par paragraphe) | M (3,2-4,4 demi-tons mesurés), ? |
| 3.8 | Duel à l'aveugle avec h sur 1 chapitre, une variable à la fois (débit, pauses, chaleur, musique) avant de générer les 7 chapitres | h répond « gauche / droite » | h | dossier `voix/duels/` | R (DEMARRAGE §5.3) |
| 3.9 | h écoute la voix entière assemblée (15 min) avant toute image | « ok voix » | h | — | R |

## 4. Calage et sous-titres

| # | Contrôle | Seuil | Qui | Outil | Preuve |
|---|---|---|---|---|---|
| 4.1 | Calage mot à mot (Whisper FR) : couverture et dérive | ≥ 97 % de mots calés ; dérive < 150 ms sur 10 points sondés | code | `align_voice.py` (modèle `small` multilingue) | M |
| 4.2 | SRT tiré de `words.json`, normes FR : ≤ 40 caractères par ligne, 2 lignes, 15 caractères/s visés, **17 au plus** (1/11 : 15 est intenable en verbatim à 2,6 mots/s, ≈ 16 car./s ; 17 = plafond Netflix FR adultes ; à confirmer par h), 1-5 s par sous-titre, ≥ 4 images entre deux, coupure aux unités de sens (pas d'article seul en fin de ligne) | 0 violation | code | `tools/srt_long.py` (écrit le 1/11, `--lint` inclus) | S22 (normes ATAA 2022) |
| 4.3 | Le SRT dit exactement le texte validé (pas la transcription Whisper) : nombres en chiffres dans le SRT (lisibilité), en lettres dans la voix | diff texte validé ↔ SRT = 0 hors ponctuation | code | idem | S22, guide §3 |
| 4.4 | Sous-titres **non incrustés** ; fichier envoyé à YouTube avec la vidéo | fichier présent dans `publication/` | code | lint publication | guide §1 |

## 5. Découpage et images (flat2d 16:9)

| # | Contrôle | Seuil | Qui | Outil | Preuve |
|---|---|---|---|---|---|
| 5.1 | Une idée par plan, montrée **littéralement** : le plan montre le verbe de la phrase (« le gaz monte » → on voit le gaz monter) ; test « texte caché » sur la planche | 100 % des plans ; juge planche ≥ 8/10 sans P0 | juge + h | `critique_planche.py` par chapitre, `--times` | R (DEMARRAGE §2), S19 (signalisation, contiguïté temporelle) |
| 5.2 | Rythme visuel : changement d'image toutes les 4-8 s en ouverture et aux relances, 8-20 s en explication, jamais > 25 s sans mouvement ni changement ; ≥ 1 plan neuf (jamais vu dans la chaîne) par minute | histogramme des durées de plan dans ces bornes ; `plans_vus.py --long` | code | `lint_episode.py --long`, `plans_vus.py` | S17 (public 25+ : 20-40 s ; limite statique ~40 s), M (« plans souvent les mêmes ») |
| 5.3 | Monde réel : chaque objet posé touche son sol, échelle cohérente, lieu et moment lisibles (intérieur/extérieur, jour/nuit, saison) ; décor différent à chaque chapitre | 0 P0 « monde réel » ; 6-8 décors distincts | juge + code (décor par chapitre) | grille « monde réel » de `critique_planche.py`, compteur de décors | M (voiture qui flotte, pédale sans plancher, même arrière-plan) |
| 5.4 | Zone sûre 16:9 : rien d'important dans les 5 % du bord (titres), 3,5 % pour l'action ; aucun texte sous la zone des sous-titres (bas 15 %) quand YouTube les affiche | 0 pixel de texte hors zone | code | `qa_video.py --16x9` (écrit le 1/11, `tools/qa_video_long.py`) | S23 (EBU R95) |
| 5.5 | Texte à l'écran : lisible sur téléphone (hauteur de capitale ≥ 28 px en 1080p pour un titre, ≥ 22 px pour une étiquette), contraste ≥ 4,5:1 sur son fond, ≤ 6 mots par carton, jamais le texte de la voix mot pour mot (sauf la phrase « à retenir ») | 0 violation | code (taille, contraste calculé sur la zone) + juge | `lint_episode.py --long` + `qa_video.py` | S24 (WCAG 1.4.3), S19 (redondance) |
| 5.6 | Nombres montrés = nombres dits = nombres de `sources.md` | diff = 0 | code | `lint_sources.py` (lit `decoupage.json`) | §0.5 |
| 5.7 | Scènes neuves : chaque scène dessinée pour l'épisode est vérifiée au cadrage réel, dans les deux palettes, avant d'être utilisée ; une scène absente **bloque** (pas d'exception « scène absente » pour le long) | planche de la scène seule validée | juge + h | `planche.sh` sur la scène | R (guide §0) |
| 5.8 | Planche par chapitre (une image par plan, aux instants d'action), 7 planches regardées par h avant tout rendu | « ok planches » | h | `planche.sh --times` | R (jamais de rendu avant) |
| 5.9 | Image de marque constante : palette, police, personnage ou objet récurrent, carton de chapitre identique d'un chapitre à l'autre (c'est aussi un signal « chaîne, pas contenu de masse ») | charte `studio/flat2d/CHARTE.md` section 16:9 respectée (à écrire) | code (palette) + h | lint | S25 (cohérence de style), S1 |

## 6. Rendu, son, mixage

| # | Contrôle | Seuil | Qui | Outil | Preuve |
|---|---|---|---|---|---|
| 6.1 | Rendu chapitre par chapitre en tâche de fond, assemblage sans réencodage ; image 1920 × 1080, 30 i/s constant (ou 60 si mouvement), H.264 High, GOP fermé = ½ cadence, 4:2:0, BT.709, `moov` en tête ; débit vidéo ≥ 8 Mb/s à 30 i/s (12 à 60) ; audio AAC-LC 48 kHz stéréo 384 kb/s | `ffprobe` conforme sur chaque point | code | `qa_video.py --16x9` (ffprobe) | S26 (réglages recommandés YouTube) |
| 6.2 | Niveau : voix normalisée à −16 LUFS seule, mixage final **−14 LUFS intégré ± 0,5**, crête vraie ≤ −1 dBTP ; YouTube baisse ce qui dépasse et **ne remonte pas** ce qui est trop bas | mesure ffmpeg `ebur128` dans les bornes | code | `mix.py` + `qa_video.py` | S27, S28 |
| 6.3 | Rapport musique / voix : celui décidé par h (−32 dB sous la voix), mesuré sur 3 fenêtres de 10 s par chapitre ; musique qui monte dans les blancs de chapitre (−18 à −22 dB pendant 1,5-2 s) puis redescend | écart ≤ 2 dB à la consigne ; 7 montées présentes | code | `mix.py --long` (écrit le 1/11, `tools/mix_long.py` : automation par chapitre, rapport `mix_rapport.json`) | R (h : « un peu moins intense »), S7 (usage documentaire −20/−25), S8 (WCAG ≥ 20 dB) |
| 6.4 | Une musique par chapitre, Mixkit ou CC0, licence libre d'usage commercial **relue sur la page de la licence** et notée (titre, URL, date) dans `publication.json.musiques[]` ; aucun crédit en description | 7 entrées avec URL ; lint | code | `lint_episode.py --publication` | S29 (Mixkit : Free License = commercial, YouTube, sans attribution ; Restricted License = jamais en contenu monétisé : vérifier le libellé de **chaque** piste) |
| 6.5 | Sons d'ambiance et effets : un son par action visible (clic, souffle, alarme), jamais de son sans image qui l'explique ; aucun effet « fausse alerte » qui ressemble à une notification de téléphone | liste des sons = liste des actions | juge vidéo | `studio/sound.py` | M, ? |
| 6.6 | Silence et image figée : aucun écran noir > 0,5 s hors cartons voulus, aucune image figée > 8 s, aucun trou audio > 2,2 s hors chapitre | 0 alerte | code | `qa_video.py` | M |
| 6.7 | Transition de chapitre : carton de chapitre (titre = question du chapitre), 1,5-2 s, même gabarit partout, horodatage noté pour la description | 7 cartons, timings exportés | code | `make_episode.py --chapitres` | S30 (chapitres YouTube : 00:00, ≥ 3, ≥ 10 s) |

## 7. Contrôle vidéo complet (avant que h regarde)

| # | Contrôle | Seuil | Qui | Outil | Preuve |
|---|---|---|---|---|---|
| 7.1 | Juge vidéo par chapitre (Gemini vision sur la vidéo rendue), puis juge « contradicteur » sur la vidéo entière ; P0 vérifié sur l'image par la session | tous ok, signaux répétés sur ≥ 2 tours | juge + session | `critique_planche.py --video` par chapitre | R |
| 7.2 | **Visionnage complet par la session** (planche 1 image / 5 s de toute la vidéo + écoute Whisper), avec la liste des reproches de h (DEMARRAGE §0) comme grille : plat ? démo ? mêmes plans ? flotte ? sans enjeu ? faux ? complaisant ? | 7 réponses écrites, 0 « oui » | session | `planche.sh --video --pas 5` (écrit le 1/11) | R (« se relire comme h ») |
| 7.3 | Minutage réel vs plan : ouverture < 30 s, relances à 3 ± 0,5 et 6 ± 0,5 min, boucle fermée dans le dernier chapitre, durée totale 14-16 min | 0 écart | code | `lint_episode.py --long` | guide §2 |
| 7.4 | Dossier de bord complet : chaque étape a son verdict, son « non examiné », son écart à la référence | `bord.jsonl` complet | code | `bord.py` | R (brief §6 bis) |
| 7.5 | h regarde **toute la vidéo** (15 min) et répond « ok vidéo » ou liste ses remarques ; **chaque remarque devient un contrôle de cette carte le jour même** (nouvelle ligne, outil, seuil) | « ok vidéo » | h, puis session | ce document + `CHANGELOG.md` | R (DEMARRAGE §0.3) |

## 8. Titre, miniature, description, chapitres

| # | Contrôle | Seuil | Qui | Outil | Preuve |
|---|---|---|---|---|---|
| 8.1 | Titre : 30-60 caractères, l'enjeu dans les 40 premiers (coupe mobile à 60-70), promesse tenue par la vidéo, pas de majuscules criardes, nombre seulement s'il fait une promesse concrète ; 3 titres proposés à h | longueur, position du mot-clé | code + h | `lint_episode.py --publication` | S31 (18 080 chaînes : 30-50 caractères = meilleure médiane ; question = positif en éducation) |
| 8.2 | Miniature : 1280 × 720 (3840 × 2160 si on teste), < 2 Mo, ≤ 3-4 mots, lisible réduite à 120 px de large, contraste fort, un seul objet-héros, pas de texte qui répète le titre, style constant de vidéo en vidéo ; 3 versions pour le test A/B | test de lisibilité à 120 px (code : OCR ou taille de police ≥ 10 % de la hauteur) | code + h | `miniature.py` (à écrire : rendu flat2d + lint) | S32, S33 |
| 8.3 | Test A/B natif YouTube (jusqu'à 3 miniatures, verdict sur la **part de durée regardée**, 2 semaines max) activé par h au moment de la mise en ligne | test lancé | h | YouTube Studio | S33 |
| 8.4 | Description : 2 premières lignes = l'enjeu et la promesse (ce qui se voit avant « plus ») ; chapitres horodatés (`00:00` en premier, ≥ 3, ≥ 10 s chacun, ordre croissant) ; **sources listées** (une par chiffre) ; mention « Voix de synthèse (Gemini), images dessinées par nous » ; limite connue du sujet (« Good to know ») ; question oui/non ; aucun crédit musique | lint complet | code | `lint_episode.py --publication --long` | S30, S4, S34 (les jeunes jugent la crédibilité aux sources visibles), S35 |
| 8.5 | Champ « Utilisation de l'IA » dans Studio : répondre honnêtement ; pour animation 2D + voix de synthèse non clonée, la réponse attendue est « non » aux cas réalistes ; si YouTube pose une étiquette automatique, ne pas la retirer | réponse cohérente avec §0.3 | h | YouTube Studio | S4, S5 |
| 8.6 | Écran de fin (5-20 dernières secondes) : **une seule** vidéo recommandée + abonnement, sur une image utile tenue ; aucune phrase « abonne-toi » dans la voix | gabarit flat2d `fin_16x9` | code + h | `make_episode.py` | S17 |

## 9. Mise en ligne (par h, jamais par Claude)

| # | Contrôle | Seuil | Qui | Outil | Preuve |
|---|---|---|---|---|---|
| 9.1 | Kit complet livré à h : `video.mp4`, `sous_titres.srt`, `miniatures/` (3), `description.txt` (titre, description, chapitres, tags), `sources.md`, `musiques.md` | 6 fichiers, lint ok | code | `tools/kit_publication.py` (écrit le 1/11) | R |
| 9.2 | Mise en ligne **non répertoriée** d'abord : h vérifie dans Studio les « Vérifications » (droits d'auteur), les chapitres détectés, le SRT, la miniature sur mobile ; puis passage en public ou programmation | 4 cases cochées par h | h | YouTube Studio | S30, ? |
| 9.3 | Premier commentaire = la question oui/non, épinglé par h | fait | h | — | M |
| 9.4 | Cadence humaine : 1 vidéo longue par semaine au plus au début, jamais 2 le même jour ; pas de Shorts découpés automatiquement la même semaine sans relecture | calendrier dans `sujets/longues_fr.md` | h | — | S3 (sur-cadence = signal « contenu de masse ») |

## 10. Après la sortie (J+2, J+7, J+28)

| # | Contrôle | Seuil | Qui | Outil | Preuve |
|---|---|---|---|---|---|
| 10.1 | Lecture de la courbe de rétention (données à J+2, ≥ 100 vues) : **intro** (% restant à 30 s), moments forts, baisses, pics ; une ligne par chapitre : % à l'entrée, % à la sortie, chute au pont | cibles 1re vidéo : intro ≥ 50 % ; durée moyenne regardée ≥ 4 min 30 ; % regardé ≥ 30-35 % (fourchette « bonne » pour 15-30 min) ; aucune chute > 8 points à un changement de chapitre | code (export CSV Studio déposé par h) | `tools/retention_long.py` (à écrire : courbe → table par chapitre, diagnostic « pont raté », « relance absente ») | S14, S36, S17 |
| 10.2 | Titre/miniature : taux de clic et impressions à J+7 ; verdict du test A/B ; si « inconclusif », on garde la version 1 et on note | CTR noté, pas de cible la 1re fois (chaîne neuve) | h (copie d'écran) + code | `mesures/longues.csv` | S33 |
| 10.3 | Santé de la chaîne : état de monétisation, étiquette IA posée ou non, avertissements, commentaires qui signalent une erreur factuelle (réponse + correction en épinglé le jour même) | 0 avertissement ; 0 erreur sans réponse | h + session | `A_FAIRE_H.md` | S1, S34 (erreurs relevées en commentaires = critère de crédibilité) |
| 10.4 | Une variable changée à la fois pour la vidéo suivante, décidée depuis la courbe, écrite dans `journal.md` avec la date et la mesure attendue | 1 variable, 1 mesure | session + h | `journal.md`, `lecons.md` | R (DEMARRAGE §2) |

## 11. Contrôles transverses (à chaque étape)

- **Garder ou jeter** : toute version nouvelle est comparée à la meilleure précédente sur la même mesure ; on ne garde que si c'est mieux (R).
- **Coût** : jetons par étape dans `mesures/chaine.csv` ; un chapitre qui dépasse 60 k jetons déclenche une pause et un bilan avant de continuer (M : 25-40 k par chapitre attendus).
- **Licences** : toute brique nouvelle (police, son, bibliothèque) vérifiée sur le texte de sa licence et notée dans le tableau du README avant usage (R).
- **Secrets** : aucune clé dans le dépôt ni dans un fil (R).
- **Journal** : chaque décision datée dans `/mnt/project-files/journal.md` ; chaque reproche de h dans `lecons.md` **et** dans cette carte (R).

## 12. Ce que la recherche n'a pas tranché (à mesurer sur la 1re vidéo)

| Question | Comment on tranchera |
|---|---|
| « tu » ou « vous » pour une chaîne FR grand public sur les objets du quotidien | sous-titres de 5 chaînes FR de référence lus sur le Mac (yt-dlp), puis duel à l'aveugle avec h sur un paragraphe |
| Rythme de plan optimal en explication posée (8-20 s supposé) | courbe de rétention par chapitre croisée avec la durée moyenne des plans du chapitre |
| −32 dB de musique : trop discret pour tenir 15 min sans fatigue ? | duel à l'aveugle −26 / −32 dB sur un chapitre entier (pas 30 s) |
| Lecture des sigles et nombres par Algieba | mesure 3.5 sur 50 mots à risque avant le 1er épisode |
| Effet de la mention « voix de synthèse » en description sur la confiance et la rétention | pas mesurable sur une vidéo ; on la garde par principe |

## 13. Ordre de construction des outils (chantier moteur, un fil)

1. Gabarit `script.json` long + `check_script.py --long` (contrôles 2.1-2.7, 2.10) et `sources.md` + `lint_sources.py` (1.3, 5.6).
2. `voix_gemini.py --long` + `qa_voice.py --long` et `--mots-a-risque` (3.1-3.7).
3. flat2d 16:9, `qa_video.py --16x9`, `lint_episode.py --long`, `plans_vus.py --long` (5.2-5.5, 6.1-6.2, 6.6).
4. `mix.py --long` avec automation par chapitre (6.3), cartons et horodatages (6.7).
5. `srt_long.py` (4.2-4.3), `planche.sh --video --pas 5` (7.2), `kit_publication.py` (9.1), `miniature.py` (8.2).
6. `retention_long.py` et `mesures/longues.csv` (10.1-10.2).

État au 1/11 (fil « moteur 16:9 ») : étapes 1 à 5 écrites sauf `plans_vus.py --long` (remplacé par le contrôle « plan neuf par minute » de `lint_episode.py --long`) et `miniature.py` ; restent aussi `sujets.py --long` (1.1), la charte 16:9 (5.9) et l'étape 6. Mode d'emploi : `docs/chaine_fr/moteur_long.md`.

Un outil = usage en tête de fichier + ligne dans le tableau du README (CLAUDE.md). Chaque contrôle de cette carte
qui n'a pas encore son outil est marqué « à écrire » ci-dessus ; la carte est à jour quand plus aucune ligne ne l'est.

## Sources

- S1 [YouTube, règles du Programme Partenaire : contenu inauthentique](https://support.google.com/youtube/answer/1311392?hl=en) (« contenu généré par IA à partir de gabarits génériques donnant l'impression d'une production de masse » exclu ; « utiliser l'IA pour visualiser un personnage et un récit uniques que vous avez inventés » admis).
- S2 [Social Media Today, 15/7/2025 : YouTube précise la règle « inauthentique »](https://www.socialmediatoday.com/news/youtube-clarifies-monetization-update-inauthentic-repeated-content/752892/) (« les chaînes qui utilisent l'IA restent éligibles »).
- S3 [ScaleLab, 2026 : ce que YouTube regarde sur les chaînes IA sans visage](https://scalelab.com/en/why-youtube-is-cracking-down-on-ai-generated-content-in-2026) (jugement au niveau de la chaîne, cadence, clones de gabarit ; blog tiers, chiffres non vérifiés).
- S4 [YouTube, aide : déclarer un contenu modifié ou synthétique](https://support.google.com/youtube/answer/14328491?hl=en-GB) (animation non réaliste et clonage de sa propre voix : pas de déclaration ; étiquette possible en description étendue).
- S5 [Minimatters, mai 2026 : mise à jour de l'étiquette IA YouTube](https://minimatters.com/youtube-ai-content-labeling-update-in-may-2026/) (étiquette automatique si IA photoréaliste détectée ; animation hors champ).
- S6 [Cloud Security Alliance, 29/7/2026 : article 50 du règlement IA](https://labs.cloudsecurityalliance.org/research/csa-research-note-eu-ai-act-article-50-transparency-20260729/) (en vigueur le 2/8/2026 ; obligation du déployeur sur les deepfakes ; exemption création/fiction).
- S7 [AIR Media-Tech : montage de rétention au-delà de 8 min](https://air.io/en/youtube-hacks/advanced-retention-editing-cutting-patterns-that-keep-viewers-past-minute-8) (musique calme −20/−25 dB, rehook toutes les 2 min, public 25+ : image toutes les 20-40 s, limite statique ~40 s, intro > 50 %).
- S8 [WCAG 2.2, critère 1.4.7 : fond sonore ≥ 20 dB sous la parole](https://www.disabilityworld.org/toolkit/standards/wcag/1-4-7-low-or-no-background-audio/).
- S9 [info.gouv.fr, 3/11/2021 : monoxyde de carbone, les gestes qui sauvent](https://www.info.gouv.fr/actualite/intoxication-au-monoxyde-de-carbone-les-gestes-qui-sauvent) (≈ 100 décès, 1 300 épisodes, ~3 000 personnes par an).
- S10 [Santé publique France : monoxyde de carbone, données](https://www.santepubliquefrance.fr/monoxyde-de-carbone/donnees) (page de 2020 ; > 75 % des intoxications en période de chauffe ; chiffres courants sur GÉODES).
- S11 [Kurzgesagt : notre processus vidéo](https://kurzgesagt.org/youtube/) (sources primaires, experts, fiche de sources par vidéo, une douzaine de versions du texte).
- S12 [Lecture Jeunesse, 2025 : les YouTubeurs de science, vidéastes et jeunes](https://www.lecturejeunesse.org/wp-content/uploads/2025/06/Synthese-charteecorrigee_Les-YouTubers-de-science-quali-videastes-et-jeunes-1.pdf) (20-40 h pour 20 min ; relecture par des pairs pas systématique).
- S13 [YouTube, règle sur la désinformation médicale](https://support.google.com/youtube/answer/13813322?hl=en) (contexte éducatif admis s'il est explicite ; s'applique aussi aux contenus IA).
- S14 [YouTube, aide : moments clés de la rétention](https://support.google.com/youtube/answer/9314415?hl=en) (intro = % restant après 30 s ; données à J+1-2, ≥ 100 vues ; pics, baisses, moments forts).
- S15 [Mémo de production MrBeast (A. Jarvis)](https://www.alexanderjarvis.com/memo-how-to-succeed-in-mrbeast-production/) (cité dans `recherche_video_longue_2026-11-01.md`).
- S16 Trey Parker et Matt Stone, cours NYU 2011, règle « but / therefore » (idem).
- S17 = S7.
- S18 [OQLF : la prosodie](https://vitrinelinguistique.oqlf.gouv.qc.ca/24512/la-prononciation/notions-de-base-en-phonetique/la-prosodie-et-les-prosodemes).
- S19 R. Mayer, *Multimedia Learning* (3e éd.) : cohérence, signalisation, redondance, contiguïté, segmentation, modalité, personnalisation ; application résumée par [Lecturio](https://www.lecturio.com/inst/pulse/how-lecturio-videos-bring-mayers-multimedia-principles-to-life/).
- S20 [Google Cloud : Gemini TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts) (limites, balises de pause).
- S21 [Gradium, 2026 : WER des TTS mesuré par ASR](https://gradium.ai/content/tts-wer-benchmark-2026) (français : 2,06-2,66 % pour les meilleurs ; normaliseur FR `kyutai/tts_longeval`).
- S22 [ATAA : normes du sous-titrage FR 2022.4](https://www.ataa.fr/documents/NORMES_FR_2022.4.pdf) (36-42 caractères selon le support, 14-15 c/s, 16 images-5 s, 4 images entre deux).
- S23 [EBU R95 : zones sûres 16:9](https://tech.ebu.ch/publications/r095) (action 3,5 %, titres 5 %).
- S24 [WCAG 2.1, 1.4.3 : contraste minimum 4,5:1](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum).
- S25 [ThumbnailTest : miniatures expliquées](https://thumbnailtest.com/guides/youtube-thumbnail-explained/) (1280 × 720, < 2 Mo, style constant, pas de surcharge).
- S26 [YouTube, aide : réglages d'encodage recommandés](https://support.google.com/youtube/answer/1722171?hl=en-GB).
- S27 [Youlean : normalisation YouTube](https://youlean.co/?p=30813) (−14 LUFS, ne remonte pas, crête ≤ −1 dB).
- S28 [Frame.io : loudness pour YouTube](https://workflow.frame.io/guide/loudness-for-youtube).
- S29 [Mixkit : informations officielles sur les licences](https://mixkit.co/llm-info/) (Free License : commercial, YouTube, sans attribution ; Restricted License : jamais en contenu monétisé).
- S30 [YouTube, aide : chapitres](https://support.google.com/youtube/answer/9884579?hl=en) (00:00, ≥ 3, ≥ 10 s, ordre croissant).
- S31 [AIR Media-Tech, 2026 : étude des titres sur 18 080 chaînes](https://air.io/en/audience-growth/how-to-write-a-youtube-title-that-gets-clicked-research-across-11-niches).
- S32 = S25.
- S33 [vidIQ : test A/B titres et miniatures](https://vidiq.com/blog/post/youtube-launches-new-thumbnail-testing-tool) (3 options, verdict sur la part de durée regardée, ≤ 2 semaines).
- S34 = S12 (critères de crédibilité des 15-18 ans : sources visibles, erreurs relevées en commentaires, indépendance).
- S35 [vidIQ : descriptions](https://vidiq.com/vi/blog/post/youtube-video-descriptions/).
- S36 [vidIQ : durée moyenne regardée](https://vidiq.com/blog/post/average-view-duration/) (15-30 min : 30-45 % regardé = bon ; ~60 % à 30 s = bon).

## 14. Ajouts du benchmark (1/11, 22:00Z ; détail et sources : `benchmark_depots_chaines_2026-11-01.md`)

| # | Contrôle | Seuil | Qui | Outil | Preuve |
|---|---|---|---|---|---|
| 1.7 | Outlier de référence nommé (vidéo à 3-10 × la médiane de sa chaîne FR) et **un seul** élément changé ; chaîne source monétisée depuis ≥ 1 an | 1 outlier, 1 élément, écrits dans `sujets/longues_fr.md` | code (`outliers.py --long`) + h | B6 | Forbes 9/2026, OutlierKit |
| 1.8 | Titre et miniature décidés **avant** le texte : 30 titres en 10 min → 4-5 retenus ; 3 concepts de miniature différents ; « sans titre clair, pas de vidéo » | fichiers `titres.md`, `miniatures/` avant `script.json` | h | gabarit | Galloway, Colin et Samir |
| 2.13 | Texte en deux colonnes voix / image dès l'écriture ; ouverture et relances : ≤ 5 mots sans image nouvelle ; ailleurs ≤ 12 | lint « mots par plan » | code | `check_script.py --long` | Phil Edwards |
| 2.14 | **Bloquant.** Le narrateur ne se présente jamais comme une personne ni un expert ; tout conseil santé, argent ou droit est attribué à une autorité **dans la même phrase** ; mots interdits « je suis », « en tant que », « mon expérience », « je te conseille » | 0 occurrence ; 100 % des conseils attribués | code + juge | `check_script.py --long` (liste `persona_interdite`) | règle YouTube du 13/7/2026 (persona IA « expert ») |
| 7.6 | Note prédite /10 avant mise en ligne (clic, % à 30 s, durée regardée), comparée à J+7 | 3 nombres dans `bord.jsonl` | session + h | `bord.py` | Colin et Samir |
| 8.7 | Titre ou miniature en « trois paliers » ou « contre » quand le sujet s'y prête ; marque discrète (police, couleur), pas de logo | choix noté | h | — | Colin et Samir, Galloway |
| 9.5 | Lancement avec 3 vidéos prêtes ; ensuite 1 par semaine ; jamais 2 le même jour | calendrier | h | `sujets/longues_fr.md` | Colin et Samir, OutlierKit, règle « inauthentique » |
| 10.5 | Un format se juge après 20-30 vidéos ; une variable changée par vidéo ; ne jamais supprimer une vidéo signalée pendant un recours | journal | session + h | `journal.md` | OutlierKit, ScaleLab |
