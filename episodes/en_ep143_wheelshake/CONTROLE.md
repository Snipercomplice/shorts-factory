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

## Conflits avec les règles, signalés à h
- **R10** (pas de mascotte) contre le raton du découpage demandé par h : gardé (demande explicite), à trancher.
- **Indicateur persistant** exigé par `lint_episode.py` : aucun mis (le chrono `watch` lu comme vitesse contredirait R09,
  et un troisième texte contredirait R05). ALERTE lint attendue après calage, à trancher.
- **R08** (narratrice en « je ») : le script est au « you » avec un « I did too » ; texte validé par h tel quel.

## Étapes restantes
Bloqué au juge (P0 sujet et texte). Ensuite : voix Kore (`voix_gemini.py`, 3 prises R23), `juges.py voix`, calage par la
tournée Mac (`calage.sh demander/recuperer`), `make_episode.py`, `lint_episode.py`, `planche.sh` → « ok planche » de h,
`produce.sh`, `qa_video.py`, verrou (`verrou_regles.py`, R29 barre câbles-pince) → « ok vidéo » de h → export.

Procédés : non lancé (`tools/procedes.py brief`), à faire avant la voix.
