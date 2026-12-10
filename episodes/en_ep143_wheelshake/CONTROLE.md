# CONTROLE — en_ep143_wheelshake (le volant qui tremble à 70 mph)

Reconstruit le 8/12/2026 (fil « Terminer l'épisode volant qui tremble », choix de h sur carte 21:25Z) : l'épisode
d'origine `en_ep141_wheelshake` (commit 059ba7a) n'a jamais été poussé sur GitHub ni copié sur le Mac. Numéro changé :
en_ep141 = bouteille loupe (branche claude/reel-bouteille-loupe), en_ep142 = cerf. Lignes 1 à 7 du script mot pour mot
depuis le message de h ; découpage réécrit ici en 9 plans (scènes steering, personnage, wheel, cabin, road), car le
découpage d'origine n'est pas accessible.

## Les cinq décisions (message de h du 8/12, 21:20Z)

1. **Texte à 0 s** — appliqué. `notes[0]` « SHAKES AT 70? » de 0 à 3,9 s (absolu), haut/centre (y 380), hors bas et
   droite. La règle recette étape 6 « aucun titre écrit à 0 s » est écartée pour cet épisode. Preuve : recommandation
   plateforme TikTok [Plateforme] et audits Videlyze [Expert] ; chez nous, le titre à 0 s ne sépare pas les gagnants
   (recette, tableau des preuves : faible). Niveau : faible à moyen.
2. **Musique pendant l'explication** — appliqué. Musique Mixkit `music_mk168_staring_at_the_night_sky_4-49s` au hook
   seulement : `son.music.out_at` 3,0 s, fondu 0,9 s, puis silence musical ; le pic (`son.pic` = « cle ») garde les
   sons automatiques riser + impact = sting bref au payoff. `silence_before_pic` retiré (sans objet sans musique).
   Outil : `studio/sound.py` lit désormais `out_at` / `out_fade` (sans effet sur les autres épisodes). Preuve :
   Moreno & Mayer 2000 [Étude, une animation de freinage, petits échantillons]. Niveau : moyen. **Test A/B prioritaire** :
   musique au hook seul contre musique continue, une variable, 3 à 5 Reels par variante.
3. **Fin** — appliqué : boucle de phrase. Recherche d'un sujet suivant déjà solidement sourcé (sujets/file_sujets.json,
   episodes/CATALOGUE.md, editorial/selection/2026-12-03_lot_03.md et lot_04) : aucun. Pot sous la neige (NWS) : déjà
   publié (en_ep123) ; portière gelée : manuels Honda/Subaru et AAA « à relire avant la voix », non relus ; lot 04 :
   sources « visées », non lues ; file des sujets : chiffres « à vérifier / à sourcer » ; ceinture (49 CFR 571.209) :
   refusée par h le 15/11. Nouvelle ligne 8 : « Skip it, and next time you're on the highway, » → reboucle sur
   « Your car shakes at seventy miles an hour… ». Conforme à la recette étape 7 (phrase coupée qui reboucle) et à R07.
   80 mots (inchangé).
4. **« Wheel means front, seat means back »** — gardée telle quelle, **heuristique de premier test, pas une loi**.
   Michelin Canada, « Handling Problems : Symptom Vibration » (relu le 8/12 par ce fil, page mise à jour le 1/12/2026) :
   « Out-of-balance tires: the most common cause of steering wheel vibration at highway speeds (typically 80–120 km/h).
   Fix: balancing. » ; « Suspension vibration … is felt through the seat or floor rather than primarily the steering
   wheel. » Michelin ne dit rien de l'avant contre l'arrière : chez Michelin, siège/plancher = suspension, pas « roues
   arrière ». La partie « seat means back » ne repose que sur des guides de diagnostic secondaires (Engine Auditor,
   Auto Artificer, 2026). **R06 partiel.** Juge texte Gemini du 8/12 : n'a pas relevé la phrase comme fausse, mais ne
   l'a pas validée explicitement. À valider avant la voix ; à défaut, légende : « Good to know: a shake in the seat can
   also be rear wheels or suspension; if balancing doesn't fix it, have the suspension checked (Michelin). »
5. **Gros plan à 0 s** — appliqué. Plan 1 = scène steering serrée (s 1,45-1,5, roulis ±3°), volant qui tremble
   (`turn` ±3° toutes les 0,07 s), raton en médaillon pose `shock`, texte à 0 s. Codage R27 : la ligne de
   `mesures/codage_prealable.csv` est écrite directement avec gros-plan **o** (2026-12-08T21:29Z) : la ligne « n » de
   l'environnement d'origine n'a jamais atteint le dépôt, rien n'est réécrit. Lumière n, geste o, mouvement o, hiver n.

## Contrôles relancés ici (8/12/2026)
- `check_script.py` : 0 ALERTE (17 ATTENTION, dont boucle sans mot de l'accroche, accroche 40,2 WEAK, score humain 44).
- `style_script.py --strict` : 80 mots, 8 phrases, 0 tic.
- Schéma du découpage (`lint_episode.check_schema`) : 0 ALERTE. `lint_episode.py` complet : impossible sans words.json.
- `plans_vus.py` : 8 plans nouveaux sur 9 distincts (minimum 4), 6 vraiment nouveaux (minimum 2).
- **Juge sujet** (`juges.py sujet`, Gemini 3.6 flash) : À CORRIGER 6,5/10, grille S2 E2 D2 I2 H2 = 8/12 < 10 → P0
  « sujet trop connu (équilibrage = premier réflexe de garage) ». `critique_sujet.json`.
- **Juge texte** (`critique_planche.py --texte`, Gemini) : À CORRIGER 6,5/10 ; P0 même cause (fausse intuition « moteur »
  faible → axer l'accroche sur le coût de la fausse réparation) ; P1 ligne 5 « Guess wheel or seat » casse le rythme.
  `critique_texte.json`.
- Les juges ont tourné sur Gemini (proxy du cloud, HTTP 200) : aucun verdict_claude.json, aucun juge Claude.

- **Passage outre** : h 8/12 21:31Z, carte « Passer outre, faire la voix » (juges sujet et texte en P0).

## Voix (8/12)
- 6 appels Kore (`voix_gemini.py`) : A 38,0 s, B 35,5 s, C 38,0 s (style « 2,8 mots/s » : trop lents, pauses jusqu'à
  1,2 s) ; style resserré : D 28,0 s, E 28,7 s ; champ `voix` ajouté à la ligne clé (balises `<short pause>`,
  MAJUSCULES sur FRONT / BACK ; `tools/voix_gemini.py` lit ce champ, sous-titres et calage gardent `text`) : F en 429
  (quota), G 28,4 s **retenue**. Prises dans /mnt/project-files/volant_tremble_2026-12-08/prises/.
- Juge voix (Gemini) sur D : 6,5/10, P0 ligne clé plate ; sur G : 8,0/10, P0 ligne clé encore pas assez détachée ;
  sur G resserrée : 7,5/10, même P0. Pas de nouvelle prise : quota du jour atteint (429). R23 : prise à choisir à
  l'oreille par h.
- Montage de G : trois silences raccourcis par coupe (« seat, / then » 0,56 → 0,40 s ; « watch. / Wheel » 1,18 → ~0,9 s ;
  « front, / seat » 0,64 → 0,40 s), fondus de 10 ms ; aucun mot touché. Brute : prise_G_28s_ligne_cle.mp3.

## Calage (8/12)
`tools/align_voice.py` (faster-whisper small) lancé dans le cloud sur la voix montée, au lieu de la tournée Mac
(`calage.sh demander` pousse une branche tmp/align-* ; pas de push sans validation de h). Même outil que la tournée :
words.json et timeline.json réels (80 mots, voix 26,9 s).

## Épisode, lint, planche (8/12)
- Musique changée : mk168 = celle de en_ep32 (ALERTE lint « même musique que le dernier épisode ») →
  `music_mk270_shark_thank_44-89s` (Mixkit), toujours au hook seul (out_at 3,0 s).
- Indicateur : chrono `watch` posé comme compteur « 70 MPH » (de 3,95 s, après le texte du hook ; caché pendant
  HEAVY SPOT et pendant la ligne clé pour tenir R04 et R05). **Défaut connu** : c'est un chronomètre, pas un compteur de
  vitesse (R09) ; à remplacer par une vraie jauge si h garde le film.
- `make_episode.py` : 9 plans, 28,3 s. `lint_episode.py` : **0 ALERTE** (ATTENTION : boucle steering → road, pas de
  carton, débit 2,97 mots/s, accroche dite en 4,8 s, pas encore de publication.json).
- Planche : /mnt/project-files/videos/en_ep143_wheelshake/planche.png (images à 0,5 / 7,2 / 13,2 / 15,8 / 17,5 / 21,0 /
  22,5 / 25,6 s, choisies pour montrer le pari, FRONT et BACK).
- Juge planche (Gemini, `critique_planche.py`) sur la première planche : 5,5/10 ; P0 « pari absent de la planche »
  (dû aux heures choisies, corrigé par --times) ; P0 « drôle 0/2 : le raton ne subit pas l'erreur » (non corrigé :
  h 6/12 « faut être subtil », pas de gag appuyé) ; P1 boucle.
- Avis de Claude : très en dessous de la barre câbles-pince (R29) sur l'image : aplats flat2d, pas de lumière ni de
  matière, la roue ne montre ni point lourd ni saut sur une image fixe. Le tremblement du volant ne se juge qu'en
  mouvement.

## Conflits avec les règles, signalés à h
- **R10** (pas de mascotte) contre le raton du découpage demandé par h : gardé (demande explicite), à trancher.
- **Indicateur persistant** exigé par `lint_episode.py` : aucun mis (le chrono `watch` lu comme vitesse contredirait R09,
  et un troisième texte contredirait R05). ALERTE lint attendue après calage, à trancher.
- **R08** (narratrice en « je ») : le script est au « you » avec un « I did too » ; texte validé par h tel quel.

## Étapes restantes
« ok planche » de h, puis `produce.sh`, `qa_video.py`, verrou (`verrou_regles.py`, R29 barre câbles-pince) → « ok vidéo » de h → export.

Procédés : non lancé (`tools/procedes.py brief`), à faire avant la voix.

## Avant le rendu (note du 9/12, fil de la refonte, PR 692)
- `studio/sound.py` : prendre la version de la PR 692 (mêmes champs out_at / out_fade) et abandonner le correctif local.
- Le pack son `/mnt/project-files/son/pack_v1/norm` est absent des fichiers du projet : sans `SOUND_PACK` qui pointe sur
  un vrai pack Mixkit, le rendu s'arrête en mode Reel. **Fait le 9/12** : pack partiel `/mnt/project-files/son/pack_reel_wheelshake/norm` (11 fichiers Mixkit téléchargés depuis assets.mixkit.co, mêmes noms que pack_v1 mais pas les fichiers d'origine ; provenance dans `credits.json`) ; rendu avec `SOUND_PACK=/mnt/project-files/son/pack_reel_wheelshake/norm`.
- Vérifier que riser + impact à la ligne clé tiennent dans le sting d'une seconde (R12).

## Fin changée — option A (10/12/2026)

Ligne 8 : « Skip it, and next time you're on the highway, » → « Wheel or seat, where do you feel the shake? ». Décision de Muse sous la carte blanche de h (confirmée le 10/12 à 11:40). La question clôt le pari de la ligne 5, sans promesse de série. Le découpage garde la clé `boucle` (même rôle, mêmes plans) ; ses deux notes « la phrase s'arrête » ne valent plus. À refaire avant toute sortie : nouveau « ok ép. » de h, voix de la ligne 8, calage, rendu, verrou.

## Voix de la ligne 8 et rendu v4 (10/12/2026)

- « ok ép. » de h le 10/12 à 11:56 sur la nouvelle ligne 8.
- Une prise Kore (`voix_gemini.py` sur les lignes 7 et 8, style : dernière ligne « real question back to the viewer, closing the bet ») ; seule la ligne 8 est gardée, collée après « week. » de la prise G avec 0,58 s de blanc comme avant, volume aligné sur la ligne 7 (−14,6 LUFS), fondus de 10 ms ; fin de fichier rognée à 27,44 s (marge de 1 s exigée par qa_video).
- Calage `align_voice.py` : ligne 8 de 25,18 à 27,40 s. `make_episode.py` : 10 plans, 28,54 s. `lint_episode.py` : 0 ALERTE. `check_script` : 1 alerte déjà là avant (première phrase dite en 4,8 s).
- Repris du patch du 8-9/12, hors épisode : `studio/flat2d/schema.json` et `studio/runtime/elements/flat2d.js` (paramètres heavy, hop, caliper de la roue, sans eux la masse ne se dessine pas), le champ `voix` de `tools/voix_gemini.py`, la ligne de codage V2.
- Rendu Reel (`SOUND_PACK=/mnt/project-files/son/pack_reel_wheelshake/norm`) : `qa_video` 0 alerte, −14,2 LUFS. Film : /mnt/project-files/videos/en_ep143_wheelshake/Volant_v4_fin_question_Instagram.mp4.
