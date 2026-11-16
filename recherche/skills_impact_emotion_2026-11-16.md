# Skills « émotion du spectateur » et calibrage de l'impact (16/11/2026)

Demande de h (19:00, fil neige sur le toit) : « l'impact est nul à 12 secondes, c'est plat » ; existe-t-il un skill ou un calibrage ?
Puis : « on les a déjà mais peut-être pas assez poussés ou pas bien calibrés ».

## Réponse courte

- Il n'existe pas de « calibrage de Claude » pour l'émotion : aucun réglage ne donne à Claude un ressenti du rythme. Claude ne voit
  pas la vidéo en continu et n'entend rien. Le seul levier, ce sont des **valeurs chiffrées** et des **mesures** dans le skill.
- Sur les quatre skills lus, un seul apporte des valeurs : **game-feel** (Apache 2.0). Les autres répètent les 12 principes en
  phrases générales, ou visent des interfaces (boutons de 60 à 400 ms).
- h a raison : film-canvas contient déjà les principes (anticipation, conséquence, ressort, son qui amplifie). Mais il ne les
  chiffre pas, et il lui manque trois briques d'impact : l'arrêt sur image, la secousse de caméra et l'éclat. Il ne dit rien non
  plus de ce que le haut-parleur d'un téléphone rend d'un choc.
- Mesure de l'avalanche à 12,4 s (`tools/mesure_impact.py`, consultatif) : 18 % de l'énergie du choc au-dessus de 300 Hz (pince
  80-96 %), donc presque tout est dans un grave que le téléphone ne joue pas ; le mot suivant tombe 0,24 s après le choc (repère
  ≥ 0,8) ; le mouvement à l'image vaut 5 × la médiane en v1 et 15 × en v2 de 19:09, contre 80 × pour la chute sur l'autoroute.
  « Impact ≥ voix + 3 dB » (mesuré : −1,3 dB) ne sépare pas : la pince le rate aussi (voir « Calibrage croisé »).

## Ce qui a été lu (texte complet, licence dans le fichier LICENSE du dépôt)

| Skill | Dépôt, licence | Contenu réel | Verdict |
|---|---|---|---|
| `emotional-narrative` (+ `anticipation-payoff`, `timing-calibration`, `video-motion-graphics`, `game-designer`) | dylantarre/animation-principles, **MIT**, 144 SKILL.md en markdown, aucun code ni réseau | 3,3 Ko de phrases (« Motion without emotion is just movement »), sans un chiffre ; tables de durées pour interfaces web (100-600 ms) | Rien que film-canvas n'ait déjà. Deux lignes utiles : contre-mouvement de **2-4 images** avant l'action ; ce qui suit continue **4-8 images** après l'arrêt du mouvement principal. Ne pas installer. |
| `video-storyboarding` | yonatangross/orchestkit, **MIT** | Planifier des **démos de logiciel** (AIDA, appel à l'action, B-roll). Le skill n'est plus dans l'arborescence actuelle du dépôt : lu par la fiche skills.sh seulement | Hors sujet. |
| `game-feel` (+ `audio-design`) | gamedev-skills/awesome-gamedev-agent-skills, **Apache 2.0** (NOTICE : œuvres originales), vérifié le 11/11/2026 | 9,6 Ko + 5,5 Ko : trois niveaux d'impact chiffrés, secousse « trauma », arrêt sur image, écrasement et dépassement, éclat, débris, pièges (secousse aléatoire qui grésille, effet qui ne revient pas au repos, trop d'effets partout). Code Godot et Unity | **Le seul utile.** On transpose les valeurs en Canvas (`tools/impact_canvas.js`) sans recopier de texte. |
| `motion-design` | lottiefiles/motion-design-skill, **MIT** | Micro-interactions d'interface ; une table émotion → mouvement (« surprise/impact : soudain, radial vers l'extérieur, ease-out-expo, 150-300 ms ») | Marginal. |

Aucun de ces skills n'a été installé. Ce sont des fichiers texte, lus dans un dossier temporaire.

## Film-canvas contre game-feel, point par point

| Principe | film-canvas aujourd'hui | Ce que disent les skills | À pousser ou chiffrer |
|---|---|---|---|
| Proportion | rien | une échelle petit / moyen / gros, les effets d'un même niveau partent ensemble | **Un seul gros impact par film.** Les autres en petit, ou sans effet. Si tout secoue, plus rien ne frappe |
| Anticipation | « anticipation → action → conséquence → repos » (phase 3.4) | ease-in seulement ; contre-mouvement de 2-4 images ; payoff faible = anticipation plus longue ou plus ample | Glissement lent de 0,3-0,5 s, puis chute rapide. Une chute plus longue à l'écran donne plus de poids |
| Silence avant | « coupe une image avant l'attaque » ; film neige : 0,5 s | « stillness before action » (qualitatif) | les 0,4 s d'avant ≥ 15 dB sous l'impact : silence ou craquement discret (déjà tenu) |
| Arrêt sur image | **absent** | 0,04-0,06 s (moyen), **0,10-0,15 s (gros)** sur la pose de contact | 3 à 5 images figées pour l'objet qui frappe ; la caméra et le son continuent |
| Secousse | **absente du skill** (le film neige en a une sur l'autoroute, aucune à 12 s) | trauma 0,7-1,0, décroissance linéaire 1-1,5 /s, amplitude = trauma², sinus à fréquences sans rapport, jamais aléatoire par image ; sur la caméra | trauma 0,8, décroissance 1,2 /s, 28 × 20 px, rotation 0,03 rad (≈ 0,65 s) ; translater tout le canevas |
| Écrasement, ressort | « squash/stretch dosé », « ressorts amortis après un choc », `jolt()` | 1,3 × 0,7 puis ease-out-back 0,18 s ; retour **exact** au repos | Le receveur s'enfonce de 3-6 % et remonte avec un dépassement d'environ 10 % en 0,24 s |
| Éclat | absent | 1-3 images teintées en blanc ; au plus 3 éclats par seconde | 2 images pour un gros impact |
| Débris | absent du skill (le film neige : 26) | 20-40 pour un gros impact, depuis le point de contact | 30, projetés vers le haut en éventail, avec gravité |
| Son de l'impact | « le son amplifie », −14 LUFS, crête vraie ≤ −1 dB | il passe par une couche sonore à part ; on baisse la musique sous la voix **et sous les gros impacts** | **≥ 60 % de l'énergie du choc au-dessus de 300 Hz** : un téléphone ne rend presque rien sous 200 Hz, un whump tout en grave y sonne plat. Ajouter une couche d'attaque ou d'éclat (1-5 kHz). « Impact ≥ voix + 3 dB » reste un simple repère |
| Retombée | « réaction qui n'a pas le temps d'être lue ? » (contrôle 3) | « after a shock the body keeps processing » ; 4-8 images de suite après l'arrêt | **≥ 0,8 s sans mot** après un gros impact, avec la réaction visible de quelqu'un qui subit |
| Émotion visée | cerveau-editorial, tests du payoff | « What does the audience need to feel right now? » | Déjà couvert |

## Calibrage croisé (16/11 20:20, fil « Donner à Claude des oreilles pour le son »)

Les trois chocs de la pince (150 k vues, aimée de h : 8,15 / 16,35 / 24,68 s) ratent « impact ≥ voix + 3 dB » et le creux avant, et
deux sur trois ratent « grave ≥ 2 × la voix ». Ces trois critères ne séparent donc pas un choc aimé d'un choc plat, et le critère du
grave poussait même dans le mauvais sens. Ce qui sépare les deux, c'est la part de l'énergie au-dessus de 300 Hz : pince 80-96 %,
chute sur l'autoroute 74 %, whump neige 18 %. L'autre fil mesure aussi l'attaque (pince 10-40 ms, whump 110 ms) ; ma mesure de
l'attaque est bruitée par la voix, donc je l'affiche pour information seulement. Le critère du grave est remplacé par « téléphone
≥ 60 % au-dessus de 300 Hz », et l'outil devient consultatif. Réserve : n = 3 chocs aimés contre 1 plat, à revoir au prochain cas.

## Pourquoi ça peut ne pas suffire (confiance ≈ 60 %)

Les écarts mesurés sont réels. Les corriger rend le choc lisible. Mais « plat » peut aussi venir de la **mise en scène** : la voix
dit « your windshield » alors qu'on voit l'impact de l'extérieur, en plan fixe, sur la voiture d'un autre. Vu de la place du
conducteur, avec le bloc qui s'écrase vers l'objectif et l'écran qui passe au blanc, c'est le spectateur qui reçoit le choc. Ce qui
me ferait changer d'avis : si h juge encore le moment plat une fois les cinq mesures au vert, la cause est la mise en scène, pas le
dosage.

## Ce qui entre dans le dépôt

- `tools/impact_canvas.js` : arrêt sur image, secousse, enfoncement, éclat et débris, en fonctions pures du temps.
- `tools/mesure_impact.py` : part au-dessus de 300 Hz (téléphone), retombée, mouvement à l'image, plus impact contre voix et creux avant pour information ; consultatif, `--json`, code de sortie 0 si tout est OK, 1 sinon.
- film-canvas : la section « Impact » de `techniques_canvas.md` et le point 10 du contrôle qualité.
