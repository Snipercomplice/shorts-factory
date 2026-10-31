# Historique
- 31/10 · Ép. 18 pneus usés sous la pluie (AAA : +87 ft à 4/32 in, encore légal ; test de la pièce de 25 cents), créneau 17 h Paris ; ép. 16 avancée à 14 h 05 Paris à la demande de h.
- 31/10 · Bibliothèque flat2d complétée (demande de h : « 3 par jour, à toi de tout gérer ») : `pedal` refondue (bas d'habitacle, jambe, chaussure talon au sol, accélérateur, `sink_at` = pédale au plancher), `street` de plein jour (`daylight`, `snow: false`), scènes neuves `station` (station-service en coupe : pompe, pistolet, compteur $, cuve enterrée), `rain` (pneu sur route mouillée, aquaplaning), `rear` (vue arrière de nuit, feux arrière éteints / DRL) ; `SCENES.md`, `schema.json`, sons automatiques. Consigne de la routine : quand le juge ne bloque que sur une scène absente et que qa_video a 0 alerte, publier et signaler la scène manquante au lieu d'attendre h.
- 31/10 · Ép. 16 et 17 validées par h (12:53Z) : créneaux B 17 h et C 22 h Paris, publication par la tournée du Mac.
- 31/10 · Ép. 16 plein le matin (Consumer Reports : cuve enterrée à température constante) et ép. 17 freins en descente (FMVSS 116 : DOT 3 humide 284 °F) rendues, qa_video 0 alerte, exports sur tmp/export-<id> ; statut `video_prete` : juge Gemini bloquant (6/10) sur des scènes absentes de la bibliothèque, décision demandée à h.
- 31/10 · Exceptions en description (h : « écrire quand il y a une exception, diesel pour chauffer à froid ») : champ `exceptions` sourcé dans `publication.json`, ligne « Good to know: » exigée par `lint_episode.py --publication` et vérifiée par le juge ; ép. 9 à 15 complétés (dont start-stop : démarreur et batterie renforcés, vraie limite = batterie plus chère) ; `tools/maj_descriptions.py` (tournée) remet à jour Facebook et YouTube des épisodes déjà publiés.
- 31/10 · Cadence 3 Shorts/jour partout (h) : créneaux 7 h, 12 h et 17 h New York (13 h, 18 h, 23 h Paris), même journée américaine car YouTube n'a poussé que les 3 premiers du 30/10 ; `config/publication.json`, consigne de la routine 7 h 40 réactivée.
- 30/10 · Bilan de la rafale (4 Reels, 1 toutes les 2 h) dans `mesures/rafale_2026-10-30.md` : pas de cannibalisation visible sur Instagram, YouTube ép. 14 à 1 vue à vérifier, juge Gemini indisponible 3 fois sur 4.
- 30/10 · Ép. 15 batterie au froid (AAA : un tiers de puissance en moins au gel), rafale 22 h Paris ; deux courbes qui se croisent (puissance disponible / demandée), aucune scène neuve.
- 30/10 · `tools/stats_reels.py` (h : « on oublie Metricool et on crée le nôtre ») : la tournée relève toutes les heures vues, portée, durée moyenne regardée, partages, enregistrements de chaque Reel (1 h à 8 jours) dans `mesures/stats_reels.csv` ; l'erreur d'accès éventuelle est écrite dans le fichier.
- 30/10 · Ép. 14 point mort en descente (coupure d'injection en prise), rafale 20 h Paris. Scène `road` : `slope` (descente, la ville reste droite) et `no_lead` (pas de voiture grise).
- 30/10 · Ép. 13 témoin de pneu par temps froid (FMVSS 138 : le témoin peut attendre 25 % sous la pression conseillée), rafale 18 h Paris ; aucune scène neuve (street givré, graph une courbe nuit → trajet, top 2 voies) ; `mesures/rafale_2026-10-30.md` (bilan de la rafale).
- 30/10 · Rafale du 30/10 (1 Reel toutes les 2 h, demande de h) : `tools/reprogrammer.py`, lancé par la tournée, suit un `publish_at` modifié après programmation (YouTube déplacé par Upload-Post, Reel Facebook programmé supprimé puis refait) ; ép. 12 avancée au 30/10 16 h Paris.
- 30/10 · Ép. 12 start-stop au feu rouge (Argonne : 10 s de ralenti > un redémarrage), programmé 31/10 19 h Paris. Recette duvetnomade dans `flat2d` : chrono « ? s » dès 0 s, `notes` (faux barré, vrai entouré), `paper: true` (fond papier qui alterne avec la nuit), `fin.type: "carte"` (carte REMEMBER au lieu du carton noir), `street` feu tricolore + `off_at`/`on_at`. Règle garder/jeter dans `critique_planche.py` et le brief §6 : on garde la meilleure version notée.
- 30/10 · Ép. 11 airbag (pieds sur le tableau de bord) produit par la chaîne fixe ; `tools/critique_planche.py` (juge Gemini vision de la planche et de la vidéo, demandé par h : « le workflow doit pouvoir voir si la planche est ok ») ; `tools/whisper_cloud/` (calage dans le cloud par openai-whisper quand la tournée Mac ne cale pas).
- 30/10 · Tri des PR : 14 brouillons fermés (#1, pile #3 → #17) après vérification fichier par fichier que `main` contient tout en version égale ou plus récente ; seul le prototype ép. 3 (#1) n'y est pas, dépassé. Restent ouvertes #30 (attend h) et #41 (ép. 11). Règle ajoutée à CLAUDE.md : chaque fil fusionne ou ferme sa PR avant de se clore.
- 30/10 · Scène `cabin` (juge vidéo ép. 11, 2 P0) : extérieur de jour qui défile derrière le pare-brise et la vitre de la portière (collines, bas-côté, route, arbres, poteaux), arrêté net au `crash_at` ; siège avancé et passager décollé du dossier : rien du corps dans le dossier ni l'appui-tête pendant `fold`. Aucun paramètre changé.
- 30/10 · Scène `cabin`, pose `fold` relisible (juge vidéo ép. 11) : bassin sur l'assise, dos replaqué au dossier, genoux nets contre le visage, jambes en crème sombre liserées devant le torse, zone orange au point de contact.
- 30/10 · Scène flat2d `cabin` (ép. 11, airbag) : habitacle de profil côté passager, pieds au plancher ou sur le tableau de bord (`feet`), choc (`crash_at`), étincelle puis sac qui sort du dessus du tableau de bord au ralenti (`fire_at`, `fill_dur`), genoux renvoyés au visage (`fold_at`, zone orange) ou tête reçue par le sac (`catch_at`), étiquettes FEET UP / FEET DOWN et SLOW MOTION ; sons automatiques choc + « pouf » ; `SCENES.md` §1/§4, `schema.json`.
- 30/10 · Chaîne fixe, étape 5 : calage faster-whisper par la tournée launchd du Mac (`tools/calage.sh`, branches `tmp/align-<id>`, 0 session Claude) ; brief v2 (`studio/holo3d/BRIEF.md` : premier cadre sans le son, rythme « le meilleur des deux », son règle 8 avec coupe J et `silence_before_pic`, variété §4.5 + champ `nouveaute` du découpage, déroulé à 2 portes, aucun crédit, ≤ 60 k tokens) ; pack son : +8 musiques Mixkit sans crédit (10 au total, licences dans MANIFEST.md) ; `sound.py` : silence soudain avant le chiffre ; tests de régression +2.

Une ligne par avancée validée, la plus récente en haut. Le détail jour par jour est dans le journal du projet.

## 2026-10-30
- Chaîne fixe, étapes 1 à 4 : bibliothèque de scènes 2D documentée par verbe (`studio/flat2d/SCENES.md`, `schema.json`), `decoupage.json` écrit par l'IA → `tools/make_episode.py` (l'ép. 10 se régénère à l'identique), `tools/lint_episode.py` (mots, silences, trous > 4 s, indicateur, une chose orange, musique Mixkit, texte ; 10 découpages cassés refusés), `tools/planche.sh` (8 images + texte en une image, 25 s), `tools/qa_video.py` (format, durée, LUFS, noir, figé, zone sûre par pixels), `tools/test_chaine_fixe.py` ; sous-titres 600 px / 16 caractères par défaut et étiquettes des scènes (graphe, pédale, carton) sorties des bandes couvertes par les boutons (défauts trouvés par qa_video sur l'ép. 10) ; `mesures/chaine.csv`.
- Plan « chaîne fixe » (`docs/chaine_fixe_plan_2026-10-30.md`) : IA seulement sur texte + découpage, bibliothèque de scènes 2D paramétrées + 1 scène neuve par épisode, contrôles par scripts (lint avant rendu, qa après), calage dans la tournée Mac, 2 portes pour h (planche, vidéo), cible ≤ 60 k tokens par épisode ; recherche `recherche/chaine_automatique_modeles_2026-10-30.md` (projet).

## 2026-10-29
- Style de la série = motion design 2D (`flat2d`, validé par h 21:19Z) : voiture crème dessinée, rue au petit matin, coupe moteur, graphes, schéma de flux, chrono persistant ; rendu complet dans le cloud en ~4 min ; charte `studio/flat2d/CHARTE.md`, ép. 9 refait en 2D (`episodes/en_ep09_warmup_2d/`) ; brief §4 mis à jour, holo3d en archive.
- Radar des tendances (`tools/radar.py`) : Shorts qui explosent sur 12 chaînes suivies, questions qui montent (saisie YouTube), actu auto, saison ; rapport `recherche/radar/<date>.md` chaque lundi par la tournée du Mac, lu avant de noter un sujet (brief §0).
- Panneau « vue d'ensemble » (`mods/vue-ensemble`, installable depuis ce dépôt) : attente de h (`episodes/A_FAIRE_H.md`, nouveau), épisodes en cours, publications à venir en heure de Paris, stats ; ép. 8 vitesses et ép. 9 chaleur passés `abandonne` ; `planning.py` ignore les étapes hors liste.
- Ép. 9 « Should you still warm up your car in the morning? » validé (programmé 30/10 12:00Z) : décor de rue réel (HDRI Poly Haven CC0, `backdrop` holo3d), fumée du pot, pack son v2 (Mixkit : voiture, transitions, pops) et sons de montage automatiques (`"ui": true`), sous-titres seuls, fin « send it to someone », `MUSIC_DB` dans mix.py.
- Brief §0 « grille de partage » : chaque sujet noté surprise / enjeu pour « you » / destinataire / une image (0-3, produire à ≥ 9/12) ; catalogue classé, prochains épisodes recommandés (ép. 9 chaleur + chauffer à l'arrêt, ép. 10 ABS, ép. 11 airbag).
- Ép. 8 différentiel publié à 17:00 Paris sur YouTube, Facebook et Instagram, entièrement par la tournée Mac (premier épisode sans commande collée par h).
- Tournée de publication du Mac (`tools/publier_au_creneau.sh`, launchd 15 min, clone dédié sur main) : se met à jour depuis main, récupère les exports de `tmp/export-<id>` (les branches tmp/*-<id> sont supprimées une fois l’épisode publié partout), publie YouTube + Facebook + Instagram au créneau et renvoie les identifiants sur main. Claude ne lance plus de publication (le mode auto du Mac le refuse).
- Ép. 8 « Why don't your wheels spin at the same speed in a turn? » (`episodes/en_ep08_differential/`) validé par h, programmé au 29/10 16:00Z (YouTube, Instagram, Facebook ; TikTok abandonné par h). `holo3d` : virage vu de dessus avec traces des roues et braquage Ackermann (`src/turn.js`, demi-tour déroulé à l'échelle), différentiel en coupe avec variante essieu rigide (`src/diff.js`) ; runtime : barres comparées persistantes `duo`.
- Scénario visuel : brief §4.4 (7 techniques qui relient les plans : donc/mais, fil rouge, transformations, contre-exemple, zoom vécu → mécanisme, planter/payer, tension), fiche de plan à 5 colonnes de plus, contrôle L.
- Scénario : temps « fausse intuition » (2-5 s) et interaction subtile ajoutés au brief (§0, §2, grille K) et à script-short ; aucun skill externe retenu (recherche du 29/10).
- Brief unique de production `studio/holo3d/BRIEF.md` (= `/mnt/project-files/plans/brief_episode_complet.md`) + annexe des arbitrages ; STYLE.md et PROCEDURE.md archivés.
- Ép. 7 « Why is there an explosive inside your seat belt? » (`episodes/en_ep07_pretensioner/`) publié sur YouTube, Instagram et Facebook : premier épisode fait avec le brief unique et la chaîne pré-production → production → post-production (catalogue, texte, découpage, storyboard, 3 rendus contrôlés à 10 i/s). L'ancien ép. 7 « choc à 30 mph » (`en_ep07_crash/`) est refusé et gardé comme archive.
- `episodes/CATALOGUE.md` : registre de ce que chaque épisode a déjà dit, à lire avant tout sujet (ép. 8 « une seule vitesse » rayé, doublon de l'ép. 5).
- `holo3d` : enrouleur de ceinture en coupe (`src/reel.js` : charge, gaz, bobine, barre de torsion), mannequins articulés (`src/dummy.js`, mode passager seul), coupe `cut_z`, pièces masquables `cage`/`door_r`, mur plein ; runtime : jauge à zones `meter`, jauge d'étages `gauge`, `versus` en panneau, couleurs des sous-titres. Contient aussi la direction v3 « clarté » de l'ép. 6 (PR #21, non publiée).

## 2026-10-28
- Scène 3D « hologramme » de référence (`studio/holo3d/`, fond `background: holo3d` dans `episode.json`) : vraie voiture glTF (Khronos CarConcept, CC-BY), sol miroir, rayons X en coque Fresnel, air, clim, soufflerie, ville, mur ; éléments `hud` et `callout` ; images clés sans rendu complet (`shoot.mjs`). Ép. 6 remonté en deux versions (`episodes/en_ep06_holo/`, `tiktok/`), brouillon ép. 7 selon la procédure. Règles de style et procédure « nouvel épisode en 5 étapes » (`studio/holo3d/STYLE.md`, `PROCEDURE.md`).
- `tools/export.sh` : version TikTok en 2 passes, ≤ 9,8 Mo (import web TikTok depuis le Mac bloqué au-delà de 10 Mo) ; Instagram/Snapchat gardent 30 i/s à 8 Mbit/s.
- Pack son libre de droits branché (`studio/sound.py` : musique calée sur un mot, banque de bruitages par type, souffle sur chaque coupe 3D, `credits.txt`) ; `SOUND_PACK` dans `produce.sh`.
- Ép. 6 publié : YouTube (https://www.youtube.com/watch?v=5i2_H-60F78, par Upload-Post), Instagram et Facebook (par API). TikTok à la main.
- Publication YouTube automatique en public par Upload-Post (`tools/youtube_uploadpost.py`, formule gratuite 10 envois/mois) : notre propre API YouTube reste bloquée en privé tant que l'audit Google n'est pas passé.
- Ép. 6 (clim ou vitres) fini et validé : 9 images FLUX, voix Kore calée mot à mot, montage YouTube 29,9 s + TikTok 39,7 s (`episodes/en_ep06_ac_windows/`, `tiktok/`). Textes lisibles sur photo claire (contour + ombre dans `studio/runtime/base.css`).
- Dépôt regroupé : toutes les branches de travail fusionnées dans une seule branche, puis dans `main`. Nouveau README (chaîne complète, installation, licences), CLAUDE.md (règles de tenue du dépôt).
- Voix de la série : Gemini TTS, voix Kore (`tools/voix_gemini.py`), choisie à l'aveugle. Chatterbox devient le repli.
- Images : direction photoréaliste FLUX.1 schnell validée ; élément `photo` dans le studio (zoom lent, à-coup, chaleur).
- Écriture pour l'oreille : 11 règles (script-short §4 bis) et contrôles « oral » dans `check_script.py`.
- Fin de chaque short = question-titre de l'épisode suivant. Deux montages : YouTube ≤ 30 s, TikTok 35-45 s.
- Ép. 6 (clim ou vitres) v3 validé, ép. 7 à 10 réécrits (v3).

## 2026-10-24
- Ép. 7 (choc à 30 mph) et ép. 8 (vitesses) en brouillon.

## 2026-10-23
- Ép. 4 (freinage) et ép. 5 (couple) publiés. Publication Instagram et Facebook par API, kit prêt à publier pour YouTube et TikTok.
- Profil de chaîne centralisé (`production/chaine.md`), skills `commentaires-short` et `analyse-shorts`.

## 2026-10-22
- Ép. 3 (vitesse) publié sur YouTube, puis Instagram, TikTok, Facebook. Identité visuelle Under the Hood (`marque/`).
- Production quotidienne planifiée, double validation texte + vidéo.

## 2026-10-20
- Bibliothèque de scènes HyperFrames (`studio/`) : un épisode = un `episode.json`, plus de code par épisode.

## 2026-10-19
- Import initial : ép. 1 et 2 (FR/EN), moteurs pycairo par épisode.
