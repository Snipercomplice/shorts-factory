# Bibliothèque de scènes flat2d : ce que chaque scène MONTRE, et comment écrire `decoupage.json`

Chaîne fixe (plan `docs/chaine_fixe_plan_2026-10-30.md`) : l'IA n'écrit que `script.json` et **`decoupage.json`** ;
`tools/make_episode.py` en fait `episode.json`, `tools/lint_episode.py` le contrôle avant tout rendu.
Code des scènes : `studio/runtime/elements/flat2d.js`. Schéma lisible par machine (paramètres, types, seuils) :
`studio/flat2d/schema.json`. Charte visuelle : `CHARTE.md`. Exemples complets : `episodes/en_ep10_abs/decoupage.json`
(ABS, jour, indicateur pédale) et `episodes/en_ep09_warmup_2d/decoupage.json` (chauffer, nuit, indicateur chrono).

## 1. Règle d'or : une scène par VERBE de la voix

Le découpage se fait phrase par phrase : quel est le verbe que le spectateur doit voir pendant cette phrase ?
On choisit la scène qui montre ce verbe (test « texte caché » : l'image sans sous-titre montre-t-elle le verbe ?).

| Verbe de la voix | Scène | Ce qu'on voit |
|---|---|---|
| rouler, suivre, piler, s'arrêter derrière, glisser | `road` | profil, voiture crème derrière une voiture grise, ville au loin ; traces noires si roues bloquées |
| démarrer, attendre, chauffer, partir de chez soi | `street` | rue de nuit, d'aube ou de plein jour (`daylight`, `snow: false`), maisons ; fumée du pot blanche → orange |
| regarder sous le capot, chauffer le moteur, l'huile circule | `cutaway` | capot ouvert en coupe, bloc cyan (froid) → crème → orange (chaud) |
| comparer, croire puis découvrir, le chiffre tombe | `graph` | courbe pointillée (ce qu'on croit) contre courbe pleine (le vrai), bande cible |
| payer pour rien, où va l'énergie | `flow` | bidon $ orange → moteur → 0 % roues / 100 % chaleur |
| appuyer, lâcher, pomper, sentir vibrer, la pédale qui s'enfonce jusqu'au plancher | `pedal` | bas d'habitacle (tableau de bord, tablier, tapis, accélérateur), jambe en jean, chaussure talon au sol sur la pédale de frein ; pied fantôme qui pompe ; vibration 15 Hz ; `sink_at` = au plancher |
| tourner, se bloquer, serrer | `wheel` | roue + disque + étrier orange ; compteur « 15× PER SECOND » |
| freiner devant un obstacle, s'écraser, contourner, comparer deux conduites | `top` | vue de dessus, 1 à 3 voies (lock / pump / abs), traces, impact |
| braquer ; airbag conducteur qui renvoie les bras au visage (mains 10-2) ou passe entre eux (9-3) | `steering` | volant tenu à deux mains, vu du conducteur |
| s'asseoir pieds sur le tableau de bord, le choc, le sac qui sort, le sac qui renvoie les genoux au visage / reçoit la tête | `cabin` | habitacle de profil côté passager (siège, passager crème, tableau de bord, pare-brise) ; le sac sort du DESSUS du tableau de bord |
| voir la chaleur passer du moteur au conducteur (durites, radiateur de chauffage, bouches), tourner le chauffage, couper l'A/C, s'arrêter, couper le moteur | `heater` | voiture de profil ouverte en coupe dans le désert (3/11, ép. 28) : habitacle avec siège libre, tableau de bord et commande, compartiment moteur, thermomètre ; paramètres et repères dans schema.json |
| faire le plein, payer au compteur, le carburant qui vient de la cuve enterrée, la chaleur de l'après-midi | `station` | station-service en coupe : auvent, pompe à gauche, voiture crème, cuve orange sous le sol, pistolet et compteur $ |
| rouler sous la pluie, évacuer l'eau, glisser sur l'eau (aquaplaning), reprendre le contact | `rain` | gros plan de profil du pneu avant sur route mouillée, pluie penchée, jets dans les rainures, coin d'eau qui soulève le pneu |
| le liquide transmet la pression, les freins chauffent, le liquide bout, la pédale s'enfonce sans freiner | `brakefluid` | schéma : pédale → maître-cylindre → conduite → étrier orange sur le disque ; disque qui rougit, bulles de vapeur qui remontent la conduite, pédale contre le tablier |
| vidanger : verser l'huile neuve, l'huile qui part au bac par le bouchon de vidange, l'argent qui part avec | `oilchange` | garage, avant de voiture capot levé, moteur en coupe, carter d'huile, bac au sol ; le raton sur un marchepied verse le bidon (pose `pour`), billets $ qui tombent dans le bac |
| suivre une voiture de nuit, ne pas la voir (feux arrière éteints, feux de jour à l'avant), la découvrir trop tard, freiner | `rear` | vue arrière de nuit, route en perspective, silhouette noire, feux arrière on/off, lueur des DRL devant, feux stop |
| serrer un tour de trop, le filet du carter s'arrache, le bouchon tombe et l'huile part ; percer plus gros, tarauder, visser un insert à ressort, casser la languette, revisser le MÊME bouchon, resserrer : ça tient | `thread` | coupe verticale du carter d'huile (3/11, ép. 29) : bloc, carter crème avec l'huile, trou fileté en dents de scie, bouchon acier, clé, foret sombre, taraud doré, ressort orange (losanges dans les filets), bac au sol ; paramètres et repères dans schema.json |
| caler dans l'eau, vouloir redémarrer, l'eau qui atteint la prise d'air, le démarreur qui l'aspire, l'eau qui ne se comprime pas, la bielle qui plie ; renoncer, feux de détresse, appeler | `hydrolock` | trois vues d'un même monde (4/11, ép. 31) : habitacle conducteur avec bouton START et crue derrière les vitres ; voiture arrêtée dans la rue inondée, capot en coupe (moteur, boîte à air, prise d'air basse) ; cylindre en coupe (conduit, soupapes, piston, bielle, vilebrequin, AIR / WATER) |
| caler sur une pente, passer P puis lever le pied, la voiture recule et se pose sur le verrou (CLUNK), P dur à quitter, rembobiner, refaire : frein tenu, frein de stationnement, puis P | `parkpawl` | quatre vues d'un même monde (5/11, ép. 32) : rue en pente avec radio du verrou ; roue dentée de sortie + cliquet (verrou de stationnement) ; console (pare-brise, levier P R N D, frein à main, patte de UH) ; comparaison PARK FIRST / BRAKE FIRST |
| envoyer à quelqu'un | `phone` | téléphone, bulle qui part, avion en papier orange |
| faire l'erreur et la subir : glisser et tomber, se faire noircir de fumée, éclabousser, projeter contre le siège, suer de panique, frimer puis se dégonfler ; regarder le spectateur, montrer, douter, envoyer | `personnage` | le héros muet plein cadre : raton laveur mécano « UH » (1/11), poses nommées + `actions` comiques, bulle « ? » / « ! » ; sur tout autre plan : `perso` DANS la scène (`in_scene`, à l'échelle du décor) ou en médaillon (voir §4) |
| (fin) | `endcard` | carton noir « FOLLOW FOR MORE! » ou carte « REMEMBER » (`fin.type: "carte"`, ép. 12), ajouté par `fin`, jamais écrit à la main |

Une scène qui manque = **une scène neuve par épisode, pas plus**, codée par Fable dans `flat2d.js`, ajoutée ici et
dans `schema.json` (nom, verbe, paramètres, repères). C'est la règle anti-uniformité (recherche du 30/10).

## 2. Écrire les heures

Toute clé `at`, `out`, `from` ou `*_at` (et les listes `lift_at`, `gaps_at`, `hide`) accepte :

| Écriture | Sens |
|---|---|
| `2.5` | 2,5 s absolues depuis le début de la voix (0 = depuis le début du plan, pour `axes_at`, `press`) |
| `"hook"` | début de la phrase `hook` |
| `"hook$"` | fin de la phrase |
| `"hook:slam"` | début du mot qui commence par `slam` dans `hook` (casse et ponctuation ignorées) |
| `"hook:slam$"` | fin de ce mot |
| `"intuition:a#1"` | 2e mot qui commence par `a` |
| `"chiffre:fifteen-0.15"`, `"question$+0.3"` | décalage en secondes |

`make_episode.py` traduit ces chaînes en renvois `{word, line, nth, end, offset}` ; `build.mjs` les résout sur
`words.json`. **Un mot introuvable arrête tout** (lint d'abord, puis build).

## 3. Forme de `decoupage.json`

```json
{
  "id": "en_ep10_abs",
  "day": true,
  "fil_rouge": "traces de pneus",
  "nouveaute": "volant et mains vues du conducteur (scène steering, première fois)",
  "indicateur": { "type": "brake", "at": "hook:slam", "out": "question-0.2", "keys": [{ "at": 0, "x": 150, "y": 470, "s": 0.8 }],
                  "press": [{ "at": 0, "v": 0 }, { "at": "hook:slam", "v": 1, "dur": 0.15 }], "label": [{ "at": 0, "text": "ON" }] },
  "plans": [
    { "at": 0, "scene": "road", "phrase": "hook", "fil": true, "speed": 220, "gap": 980, "lead_stop_at": "hook:stops", "brake_at": "hook:slam",
      "cam": [{ "at": 0, "x": 780, "y": 1330, "s": 0.72 }, { "at": 0.05, "x": 800, "s": 0.8, "dur": 1.9 }] },
    { "at": "hook:slam-0.15", "scene": "pedal", "phrase": "hook", "press": [{ "at": 0, "v": 0 }, { "at": "hook:slam", "v": 1, "dur": 0.15 }],
      "cam": [{ "at": 0, "x": 540, "y": 900, "s": 1.0 }, { "at": "hook:slam", "s": 1.1, "dur": 1.2 }] }
  ],
  "fin": { "text": "FOLLOW FOR MORE!", "after": 0.3, "dur": 1.6 },
  "son": { "music": { "file": "music_2_masking_the_masters_0-45s", "peak_in_file": 27.4 }, "pic": "chiffre:fifteen",
           "ambiance": { "file": "amb_city_light_traffic", "gain": 0.12 } }
}
```

- **`plans`** : dans l'ordre, le premier à `at: 0`. Chaque plan = `at`, `scene`, `phrase` (clé de la ligne illustrée),
  `fil` (le fil rouge y est visible), `cam`, puis les paramètres de la scène (tableau §4). `phrase`, `fil`, `note`
  ne vont pas dans `episode.json`.
- **`cam`** : images clés `[{at, x, y, s, dur}]` ; le point `(x, y)` est au centre de l'image, `s` le zoom, `dur` la durée
  du glissement vers la clé (0,6 s par défaut). **Mouvement continu** (h, 30/10) : chaque plan de plus de 2 s a au
  moins deux clés (travelling, zoom vers la pièce), sauf si la scène bouge d'elle-même (`road`, `street` qui roule,
  `wheel`, `top`). Coupe franche seulement sur un pic ; au plus 2-3 coupes « dures » par short, le reste passe par
  un mouvement (zoom qui finit sur la pièce, puis le plan suivant commence cadré pareil).
- **`day`** : `true` (défaut) = palette jour sur tous les plans ; `street`, `cutaway`, `flow` restent nuit.
- **`indicateur`** : `brake` (jauge de pédale) ou `watch` (chrono) ; visible avant 5 s et pendant au moins la moitié de
  la vidéo (`hide` pour les plans où il gênerait : graphe plein cadre, comparaison à deux voies).
- **`fin`** : carton ajouté `after` s après la fin de la dernière phrase, durée `dur` (1,0-2,0 s). `null` = pas de carton.
- **`son`** : `music` (fichier du pack, **licence Mixkit seulement**, différent du dernier épisode), `pic` = l'heure du
  chiffre (le pic de la musique y tombe, montée 1 s avant, impact dessus), `ambiance` (fond continu, `false` pour rien),
  `auto_scenes` (défaut `true` : un son par geste de scène, liste dans `schema.json` → `sound.auto_scenes`), `cues`
  explicites `[{sfx, file, at, gain, dur}]`, `silence_before_pic` (`true` : la musique se tait 0,4 s juste avant le
  pic, « interrupteur » de la recherche §3 règle 8 ; à réserver au chiffre le plus fort). La partie fixe (sobre, banque
  de souffles, fondus) vient de `make_episode.py`.

  Musiques autorisées (pack `/mnt/project-files/son/pack_v1`, licence Mixkit, aucun crédit) ; `peak_in_file` = seconde
  du fichier où la montée atteint son plateau, à recopier tel quel. Choisir selon la place du chiffre : pic tôt (16-18 s)
  pour une révélation avant 8 s avec `peak_at` = chiffre, pic tard (26-30 s) pour un chiffre vers 20-27 s. Jamais la
  même que les 3 derniers épisodes (lint).

| Fichier (`son.music.file`) | `peak_in_file` | Caractère |
|---|---|---|
| `music_mk168_staring_at_the_night_sky_4-49s` | 5 | film score doux et large, pic à 32 s (sujet calme) |
| `music_mk671_piano_horror_4-49s` | 16 | piano tendu + drone, pic tôt (18 s) : révélation avant 8-10 s |
| `music_mk188_echoes_0-45s` | 18 | nappe sombre qui s'installe puis monte (montée la plus nette du pack) |
| `music_mk270_shark_thank_44-89s` | 18 | orchestral hybride court, pic tôt (18 s) |
| `music_mk625_fragments_of_bangkok_112-157s` | 22 | film score sombre, montée 21 dB jusqu'au pic à 30 s |
| `music_mk678_epical_drums_03_85-130s` | 26 | tambours orchestraux, monte vers 30 s |
| `music_mk597_vertigo_30-75s` | 27 | film score, tension lente, pic à 28 s |
| `music_2_masking_the_masters_0-45s` | 27 | 45 premières secondes, fondu 43-45 s |
| `music_alt_vampires_in_the_city_0-45s` | 28 | 45 premières secondes, fondu 43-45 s |
| `music_mk871_fright_night_19-64s` | 30 | film score sombre, montée régulière jusqu'à 32 s |

## 4. Les scènes et leurs paramètres (valeurs par défaut dans `schema.json`)

Toutes les heures ci-dessous sont des `time` (§2). `keys` = `[{at, v, dur}]` interpolés.

### `road` : profil, route, voiture crème qui suit une voiture grise
`speed` (px/s, 220 calme, 900 vite), `car_scale` (0,62), `car_x` (60), `gap` (distance à la voiture grise, 900),
`lead_stop_at` (la grise pile), `brake_at` (la crème freine, feux stop), `dec` (700), `lock_at` (roues bloquées : roues
figées + trace noire = fil rouge), `t0` / `t0_at` (origine du mouvement), `slope` (degrés : descente vers la droite, ép. 14),
`no_lead` (pas de voiture grise). Repères : sol y 1430 ; cadrer `x 780 y 1330 s 0,72 → 0,8`.
Bouge seul (défilement).

### `street` : rue, 12 décors selon le mood (neige seulement sur `decor: "snow"` depuis le 1/11 soir)
`lights_at` (phares + vibration), `smoke_at` (fumée), `hot_at` (fumée orange = chaleur perdue), `frost` (givre),
`drive_at` (départ), `follow` (caméra qui suit), `speed`, `accel`, `car_x` (140), `car_scale` (1), `dawn` keys 0-1,
`seed` (variante), `decor` (§4 ter ; défaut night_suburb, `daylight` fond vers suburb_day). Repères : pot à gauche de la voiture ; cadrer `x 330-540 y 1240 s 1,2-1,9`.

### `cutaway` : sous le capot
`cut_at` (le capot s'ouvre), `temp` keys (0 froid cyan, 1 neutre, 2 chaud orange), `oil_at` (huile). Repères : moteur vers
`x 790-880 y 1100-1180` ; cadrer `s 1,35-2,3`. Fond nuit, statique : donner 2 clés caméra.

### `graph` : courbes
`axes_at` (0 = déjà tracés), `x_label`, `y_label`, `band` `{at, label, right}`, `curves` `[{pts [[0-1, 0-1]…], color
cream|orange|fog, dash (ce qu'on croit), width, draw_at, dur, ease lin|in, label, label_end, label_at, lx, ly, fade_at, strike_at}]`,
`marks` `[{x, label, at}]`. **Une seule courbe orange par plan.** **Courbe pointillée = croyance ou repère, jamais muette** (2/11, ép. 22) : son étiquette (« YOU'D THINK », « STICKER ») est lisible dès le premier px tracé (`label_at` absent ou ≤ `draw_at` + 0,4 s, sinon ALERTE du lint) ; quand c'est la croyance que la voix dément, `strike_at` sur le mot qui la dément (étiquette barrée, croix sur la tête, la courbe pâlit) ; sinon une image prise seule montre le mythe comme un fait. Repères : origine (150, 1180), 800 × 570 ; cadrer
`x 540 y 860 s 1,0`. Statique une fois tracé : courbe qui se trace pendant la phrase.

### `flow` : bidon → moteur → roues 0 % / chaleur 100 %
`gas_at`, `wheels_at`, `heat_at` (obligatoires). Fond nuit, cadrer `x 540 y 900 s 1,0`.

### `phone` : envoyer
`send_at` (obligatoire). Cadrer `x 540 y 860 s 1,0`. Toujours le plan de la phrase « send it to someone… ».

### `pedal` : pied sur la pédale de frein (refonte 31/10 : bas d'habitacle complet)
Le juge voyait « une pédale qui flotte dans le bleu, sans plancher ni pied » (ép. 17, mode jour). Désormais la scène
dessine le dessous du tableau de bord (y 220-370), le tablier incliné à droite, le plancher (y 1090) avec un tapis nervuré,
le seuil de porte éclairé à gauche, un accélérateur à droite, une jambe en jean qui vient de la gauche et une chaussure dont
le talon reste au sol pendant que la pointe suit le patin. `press` keys (0 haute, 1 enfoncée), `max_angle` (16°),
`ghost_at` / `ghost_out` (pied fantôme qui pompe = ce qu'on croit), `buzz_at` (vibration ABS), `lift_at` `[t…]` (le pied se
lève : patin orange + `lift_label`, défaut « NO BRAKING »), `lift_dur` (0,45), **`sink_at`** (la pédale cède mollement
jusqu'au tablier en `sink_dur` 0,7 s, angle `sink_angle` 34°, patin orange + `sink_label` « TO THE FLOOR » : freins qui
lâchent, ép. 17). Repères : axe (640, 340), patin (610, 966), étiquettes y 1150 ; cadrer `x 470-560 y 900-980 s 1,0-1,35`.

### `station` : station-service en coupe (31/10)
En haut l'auvent et le ciel, au milieu la pompe (x 90-270) et la voiture crème (`car_x` 330, trappe tournée vers la pompe),
en bas le sol ouvert : la cuve enterrée (centre (540, 1430), 680 × 220) remplie de carburant orange, le tuyau qui remonte
vers la pompe. `nozzle_at` (le pistolet entre dans la trappe, 0,9 s), `flow_at` (tirets orange dans le tuyau et le flexible,
compteur `$` qui défile à `price_rate` $/s, niveau qui baisse), `level` keys 0-1 (0,7), `hour` keys (0 matin frais, soleil bas
→ 1 après-midi, soleil haut), `heat_at` (l'air tremble au-dessus du bitume), `tank_label` + `tank_label_at` (crème, au-dessus
de la cuve, « 55°F ALL DAY »), `label` + `label_at` (y 380), `cut: false` (sol plein). Jour par défaut, `day: false` = nuit.
Cadrer `x 540 y 960-1000 s 1,0` (tout), `x 540 y 1380 s 1,3` (la cuve), `x 260 y 1000 s 1,5` (pistolet et compteur). Statique :
2 clés caméra.

### `rain` : pneu sur route mouillée, aquaplaning (31/10)
Gros plan de profil de la roue avant (centre (540, 820), r 300) qui roule vers la droite sur une pellicule d'eau (`depth` 14 px) ;
pluie penchée par `speed` (700 px/s), jets cyan de chaque côté du contact (l'eau évacuée par les rainures, plus forts si `tread`
1 = neuf, faibles si 0 = lisse), coin d'eau devant le pneu qui grossit avec la vitesse. `plane_at` : le coin passe sous le pneu,
qui se soulève (film cyan entre gomme et route), tourne dans le vide, cercle orange au contact + `label` (« NO GRIP ») ;
`grip_at` : il retombe. `rain` 0-1. Cadrer `x 540 y 900 s 1,0` (roue), `x 600 y 1080 s 1,6-1,8` (le contact). Bouge seul.

### `brakefluid` : circuit de freinage, liquide qui bout (1/11)
Schéma de profil : pédale (axe (170, 420)) au-dessus du plancher (y 1000), tablier incliné = butée de la pédale, maître-cylindre
et bocal (x 330-580, y 520-612), conduite crème jusqu'à l'étrier orange posé sur le disque (centre (660, 1230), r 210).
`press` keys 0-1 : tirets bleus dans la conduite, plaquettes qui serrent ; `heat` keys 0-1 : disque gris → orange, halo, ondes ;
`boil_at` : bulles de vapeur qui remontent la conduite (1,2 s) ; `sink_at` : la pédale part contre le tablier, les bulles
s'écrasent, plus de pression (`sink_label` « TO THE FLOOR », y 380, remplace `label` « FLUID BOILS ») ; `temp_label` + `temp_at`
(« 400°F », à gauche du disque). `paper: true` conseillé (schéma) ; nuit et jour vérifiés. Cadrer `x 540 y 900 s 1,0` (tout),
`x 700 y 800 s 1,5` (les bulles). Ne bouge pas seul : deux clés de caméra.

### `oilchange` : vidange (2/11, ép. 24)
Garage (mur à panneau perforé, sol y 1300), avant de voiture crème capot levé, baie ouverte : couvre-culasse, bloc, carter en coupe
(huile visible, niveau `level` keys 0-1, 0,6), bouchon de remplissage orange (570, 790), bouchon de vidange (660, 1132), bac au sol
x 560-760, roue décorative (880, 1200). `pour_at` : bouchon de remplissage ôté, le niveau du carter monte ; le filet vient du bidon
du personnage : `perso` `in_scene` x 200, **y 1150** (sur le marchepied orange, `stool` par défaut), s 0,5, pose **`pour`**,
`pour_len` 150 (unités locales) → le filet tombe dans le goulot. `drain_at` : le bouchon de vidange tombe, filet d'huile dans le
bac, billets orange `$` qui tombent avec (`money`, défaut true), `bucket_label` (« STILL CLEAN », (560, 1360), 0,6 s après) ;
`dirty` keys 0 dorée → 1 noire ; `label` + `label_at` (orange, y 380). Gag : `splash` `liquid: "gold"` (huile neuve) dir right.
Plan de vidange : `stool: false`, personnage au sol x 360 s 0,42, `slip` dir left. Cadrer `x 420 y 840 s 1,35` (versement),
`x 560 y 1170 s 1,45` (vidange, garde « STILL CLEAN » hors bande droite), `x 540 y 1000 s 1,0` (tout). Jour (`day`) et nuit.

### `thread` : filet arraché et insert à ressort (3/11, ép. 29)
Coupe verticale du bas du moteur : bloc ardoise, carter en alu crème ouvert en coupe (huile dedans), trou du bouchon de vidange
centré x 540 entre y 600 et 1050, sol du garage y 1750 ; l'huile de la panne tombe PAR TERRE (flaque qui reste) ; `bucket_at`
fait entrer un bac vide (400-680) qui reste sec sous le test (h 3/11 : le bac plein puis vide contredisait « onto the floor »). Tout se lit à la coupe : filets en dents de scie,
ressort orange dont les spires coupées sont des losanges dans les filets neufs. `start` = état au début du plan (intact,
stripped, drilled, tapped, inserted, repaired) ; heures : `tighten_at` (clé, 3 à-coups) → `strip_at` (crac, filet déchiré,
le bouchon tourne dans le vide) → `drop_at` (il tombe, l'huile coule 3 s dans le bac) ; `drill_at` (foret, trou rond plus
gros) ; `tap_at` (taraud doré + tourne-à-gauche, filets neufs plus larges) ; `coil_at` (le ressort se montre À PART sous le
carter) → `screw_at` (il se visse par le bas) → `tang_at` (languette cassée) ; `plug_at` (le même bouchon revient, joint
orange sous la tête) ; `refill_at` (l'huile remonte) ; `retest_at` (même clé, mêmes à-coups : éclats sur les contacts, rien
ne bouge). Cadrages : clé x 560 y 980 s 1,0 (la clé dépasse à droite au-delà de s 1,0) ; huile qui coule x 540 y 1180 s 0,82 ;
outils x 540 y 1000 s 0,95 ; ressort à part x 540 y 1150 s 0,8 ; joint x 520 y 1060 s 1,45. Personnage en médaillon (pas de
sol à sa taille près du trou). Épreuve brute d'origine : `/mnt/project-files/videos/epreuves/filet/filet_v2.html`.

### `friction` : soudage par friction rotatif (4/11, ép. 30)
Barre du haut (acier bleu) dans un mandrin qui tourne, barre du bas (acier crème) serrée dans un étau ; joint à (540, 960), mur
d'atelier à panneau perforé. **Heures absolues** : chaque plan du procédé reçoit ses propres clés, et la continuité entre plans
passe par `flash_from` (taille du bourrelet au début du plan : 0,08 joint fin, 1 fin de friction, 1,72 après la forge),
`clean` (oxydes déjà chassés), `cold` (refroidi), `still` (rotation arrêtée). Gestes : `grow_at` → `grow_end_at` (le bourrelet
passe de `flash_from` à `flash_to`, le mandrin descend, anneaux de la barre qui suivent, filets de matière, **jets incandescents
si la croissance est rapide**) ; `dirt_at` → `dirt_end_at` (la couche sombre s'efface, les points noirs glissent dans le bourrelet
puis sont éjectés ; jamais par défaut) ; `stop_at` (bandes figées) ; `forge_at` (éclair plein cadre, secousse, gouttes,
bourrelet ×1,5) ; `cool_at` (1,7 s, jaune → gris) ; `cut_at` (coupe, lignes du métal courbées dans le bourrelet) ; `lathe_at`
(outil orange qui arrache le bourrelet) ; `valve_at` (l'outil descend le profil : soupape usinée, tige bleue, tête crème) ;
`engine_at` + `engine_fade` (culasse en coupe, 5 cylindres décalés, combustion, soupape qui s'ouvre, gaz orange ; reculer à
s 0,5 montre le moteur). Cadrages : ouverture x 540 y 960 s 2,6 ; mandrin x 540 y 360 s 1,25 r −4 ; lèvre x 780 s 2,7 ; oxydes
s 3,2 ; large y 760 s 0,9. Épreuve d'origine : `/mnt/project-files/videos/epreuves/friction/friction_v2_1.html`. Limite connue
(h 4/11) : la matière reste « molle et régulière », la pression peu réaliste en 2D.

### `hydrolock` : calé dans l'eau, le 2e démarrage (4/11, ép. 31)
**Heures absolues**, identiques sur tous les plans de la projection (l'état se recalcule depuis t). `view` :
- `cabin` : habitacle conducteur de profil, regarde à droite ; crue derrière la vitre et le pare-brise (`flood`, y 850), pluie
  dessinée seulement dehors (pas de `weather` sur ce plan : elle tomberait dans l'habitacle) ; bouton ENGINE START (712, 940) dont
  l'anneau pulse (`glow: false` pour l'éteindre), triangle de détresse dessous, `hazard_at` = clignote orange + reflets sur l'eau.
  UH : `perso` `in_scene`, `seat`, x 330 y 1140 s 0,62 dir right ; pose `reach` = la patte arrive juste sous le bouton.
  Cadrages : patte et bouton x 660-690 y 930-945 s 1,7-2,4 ; UH entier x 520-535 y 870 s 1,3 (pas plus à gauche : le bouton entre
  dans la bande droite).
- `car` : rue inondée de nuit, voiture crème à `car_x` 140 (sol y 1300), phares atténués ; `water` keys en y (1252 sous la prise
  d'air, 1232 au-dessus) ; `stall_at` les bulles du pot s'arrêtent ; `cut_at` / `cut` capot en coupe : bloc (746-838, 1148-1242),
  boîte à air, prise d'air basse derrière le pare-chocs (≈ 920, 1240) ; `intake_at` l'eau y entre et suit le conduit (1,4 s) ;
  `damage_at` le bloc vire à l'orange. Cadrages : large x 540 y 1060 s 0,95 ; avant x 840 y 1170 s 2,2-2,4. `weather: "rain"` permis.
- `engine` : un cylindre en coupe (épreuve /mnt/project-files/videos/epreuves/hydrolock/hydrolock_v1_1.html) ; `mirror: true` =
  conduit qui vient de la droite (raccord avec l'avant de la voiture), textes à l'endroit. `duct_at` (le front d'eau avance 0,9 s),
  `crank_at` → `close_at` (admission, l'eau tombe par la soupape et fait une flaque sur le piston), `squeeze_at` → `touch_at`
  (compression : l'AIR rétrécit, l'épaisseur d'eau reste, l'eau touche la culasse), le vilebrequin force (flèches, tremblement),
  `bend_at` (la bielle plie en 0,18 s, éclats, secousse, bielle orange ensuite). `full` = eau déjà dedans (plans suivants),
  `labels: false` retire AIR / WATER. Cadrages (en coordonnées non miroir : x' = 1080 − x) : conduit x 760 y 470 s 2,2 ;
  flaque x 540 y 600-760 s 1,5-2,0 ; bielle x 560 y 880 s 1,8 ; tout x 540 y 860 s 1,05.
Projection contre réalité : teinte `cold` + note « IF HE RESTARTS… » sur les plans de ce qui pourrait arriver, aucune teinte sur
le retour à la décision.

### `parkpawl` : P avant le frein de stationnement, le CLUNK (5/11, ép. 32)
**Heures absolues** partagées par toutes les vues : `release_at` (pied levé, prise 1), `clunk_at` (défaut release + 0,35 : le
cliquet reçoit la voiture), `rewind_at`/`rewind_dur` (◀◀), `take2`, `hold_at` (frein de stationnement tiré), `release2_at`
(pied levé, prise 2 : rien ne bouge, anneau de frein arrière cyan). `view` :
- `hill` : rue en pente de jour, voiture à `car_cx` (620) ; `roll` (52 px de recul + traînées), radio `xray` sur la boîte
  (mini-verrou qui vire à l'orange sous la charge), flèche de poids, étoile CLUNK!, traînées + ◀◀ du rembobinage (`rw_x`/`rw_y`).
- `pawl` : roue dentée (12 dents) et cliquet en grand, `gear_y` 1120, `hit_at` = secousse et point de contact orange ;
  médaillon de contexte `inset_x`/`inset_y`.
- `console` : pare-brise montrant la pente, témoin (P), levier dont les lettres P R N D sont à droite de la grille, `stuck_at`
  (levier qui tremble sans sortir de P), frein à main (texte (P) à y −420), patte de UH qui suit les clés `hand` ;
  médaillon verrou `inset_pawl_x`/`inset_pawl_y`.
- `compare` : deux voitures sur la pente, PARK FIRST (orange, en haut) / BRAKE FIRST (cyan, `y2` −80 pour rester au-dessus
  des sous-titres) ; `label1_y`/`label2_y`.
Bruitages faits maison (`tools/sfx_maison.py`) : `maison_clunk`, `maison_ratchet`, `maison_rewind`, `maison_click`.
Zone sûre : notes à y ≥ 325 ; caméras de la console testées par `qa_video.check_safezone` avant chaque rendu.

### `personnage` : le héros muet, raton laveur mécano « UH » (1/11 ; actions comiques 1/11 soir)
h (1/11) : « on ajoutera un perso 2D pour créer un lien » ; puis (16:13Z, carte « Héros muet, gestes drôles ») : « soit il fait
plus de gestes drôles, soit il parle, pas un entre-deux » → **muet, voix Kore hors champ, gestes**. Écart au viral du 1/11 :
0 humour en 22 épisodes, partages 0,7 ‰ ; chez Zack D. Films un personnage FAIT l'erreur et la SUBIT à l'écran ; le
raton laveur de l'ép. 22 regardait (facepalm), il ne faisait rien. Dessin original (aucune licence) : fourrure crème 2,
ventre crème, masque et pattes ardoise, salopette brume avec le monogramme **UH**, queue rayée ; **rien d'orange** (l'orange
reste à ce qui coûte). Il cligne, respire, la queue bouge : jamais figé. La bouche exprime sans articuler.

**Poses** `[{at, pose, dir, dur}]` (transition 0,35 s, bras avec dépassement) : `idle` (regard caméra, sourire), `point`
(bras tendu vers `dir`, bouche « o »), `shock` (petit saut, bras en l'air, yeux grands), `think` (main au menton), `no`
(secoue la tête), `yes` (hoche, rictus), `wrench` (clé à molette, clin d'œil), `facepalm`, `send` (téléphone tendu), `cheer`
(bras en l'air) ; comiques : `hips` (fier, mains sur les hanches, menton levé, yeux fermés), `slump` (dégonflé, bras pendants,
oreilles basses), `panic` (mains aux joues, pupilles minuscules, bouche en vague, tremble), `dazed` (sonné, étoiles), `grit`
(dents serrées), `pour` (2/11 : bidon d'huile tenu haut, penché, filet doré de `pour_len` unités, 430). `bubble` `[{at, out, text}]` : « ? », « ! » ou 1-2 mots ≤ 10 caractères.

**Actions** `[{at, action, dur, dir, dist, liquid, fail_at}]` : le corps et des effets dessinés dans le temps, par-dessus
les poses ; après `dur`, retour à la pose en 0,45 s. C'est là que le héros **subit** :

| action | ce qu'on voit | réglages | `dur` |
|---|---|---|---|
| `pride` | mains sur les hanches, menton levé, éclats autour de la tête ; à `fail_at` (défaut `at` + 1 s) : sursaut, puis il se dégonfle (bras pendants, oreilles basses, moue) | `fail_at` = le mot qui le contredit | 3 |
| `slip` | moulinets des bras (0,3 s), chute sur les fesses jambes en l'air (0,25 s), poussière aux pieds, étoiles qui tournent ; reste assis jusqu'à `dur` puis se relève | `dir` = côté où partent les jambes | 2,2 |
| `splash` | gerbe de gouttes venue du côté `dir`, éclat sur le ventre, fourrure mouillée, oreilles basses, frisson 1,6 s, gouttes qui coulent | `liquid` water (cyan) / fuel (orange = ce qui coûte) / oil (nuit) / mud / coffee | 4 |
| `smoke` | bouffée noire au visage (0,7 s), suie sur le museau et la bavette, poils roussis dressés, fourrure grise, deux toux (bouffées) | — | 4 |
| `thrown` | projeté de `dist` px (120, échelle locale) vers `dir` en 0,22 s, bras et tête à la traîne, arrêt sec, secousse, étoiles | `dir`, `dist` ; dans un siège : `dir` right = vers le tableau de bord | 1,6 |
| `sweat` | mains aux joues, gouttes de sueur qui giclent des deux côtés, tremblement, pupilles minuscules, bouche en vague | — | 4 |

**Doudoune et ceinture (1/11, ép. 23)** : `coat` = `true` ou `{at, flat_at, off_at}` : doudoune matelassée cyan + manches ;
`flat_at` = elle s'écrase en 0,12 s (le choc) ; `off_at` = il l'enlève. `belt` = `true` ou `{at, over_coat, snug_at}` : baudrier
+ sangle ventrale ; bouclée sur la doudoune (`over_coat`, défaut si `coat`), elle garde la largeur de la doudoune gonflée :
quand la doudoune s'écrase ou qu'il l'enlève, la sangle pend et vire à l'orange (le jeu se voit, texte caché) ; `snug_at` =
elle se replaque contre lui. Depuis le 1/11 soir (ép. 23 v2) : `flat_at` chasse aussi une bouffée d'air (nuages crème + traits de vitesse de part et d'autre du buste, 0,7 s) ; `belt.click_at` = la boucle arrive et claque (rebond + éclats, 0,4 s : gros plan d'ouverture) ; les bras sont dessinés DEVANT la sangle (le juge lisait la sangle sur le bras comme un défaut de calque). v3 : `belt.pinch_at` = test du pincement (la patte gauche pince la sangle sous l'épaule : sangle lâche → pli orange entre les doigts ; plaquée → rien à pincer) ; boîtier de boucle fixe dessiné à la hanche. Scène `split` (écran partagé) : `left` / `right` = deux personnages assis (mêmes clés que `personnage` + `label`, `ink`), `crash_at` commun ; garder une seule variable qui change. `notes[].plate: true` = bandeau nuit derrière le texte (lisible sur la fourrure). Sur `perso` (dans `cabin` : `seat`, `in_scene`) comme sur la scène `personnage`.

États assis : `sit: true` (par terre, jambes devant vers `dir`), `seat: true` (sur un siège, jambes qui pendent) ; les
actions les respectent (il peut être projeté assis, suer assis). Vérifié le 1/11 soir sur une planche de 22 images
(station × 3, street, cabin, rain, cutaway, plein cadre) : les six actions se lisent texte caché.

**Recette comique d'un épisode** (brief §4.6) : (1) il fait l'erreur du sujet avec assurance (`pride`, ou `wrench` / `yes`)
DANS la scène ; (2) sur le mot du chiffre ou de la conséquence, il la subit (`slip` / `splash` / `smoke` / `thrown`) ; (3)
`dazed` ou `sweat` le temps que la voix explique ; (4) fin `send` ou `cheer`. Une chute au moins par épisode ; la conséquence
vraie (fumée, compteur $, distance) reste à l'image, le gag ne la remplace pas ; jamais de mot dans sa bouche.

**Trois usages.** (a) Scène `personnage` plein cadre : `x` (540), `y` (1420 = pieds), `s` (1) ; fond nuit, jour ou `paper`
(rond nuit derrière lui). Repères : tête centre (540, 660) r 150, mains levées y ≈ 450, bulle y 270-430 ; cadrer `x 540 y 960
s 1,0` (en pied), `x 540 y 740 s 1,5` (buste), `x 560 y 660 s 2,2` (visage) ; avec une bulle : s ≤ 1,2, indicateur à gauche
(230, 360). Assis (`sit`) : le corps descend de 300 px × s, cadrer y 1050.
(b) **`perso.in_scene: true` (1/11 soir) : DANS la scène**, coordonnées de scène, pieds en (`x`, `y`) sur le sol du décor,
`s` à l'échelle du décor ; la caméra le cadre et le zoome, `flip` le retourne avec le décor (et inverse `dir` à l'écran).
Repères par scène (vérifiés sur la planche du 1/11 soir) :

| scène | où il tient debout | `s` | notes |
|---|---|---|---|
| `station` | devant la voiture `x 600 y 1200` ; ou devant la pompe `x 300` (il cache alors le compteur $ : seulement si le compteur n'est pas le sujet) | 0,36-0,38 | `splash` fuel `dir right` quand il est à gauche de la trappe ; `slip` sur la flaque |
| `street` | derrière le pot d'échappement `x car_x - 70, y 1430` (la voiture à `car_x`, pot en `car_x + 36`) | 0,42 | `smoke` au `smoke_at` : la fumée lui arrive au visage |
| `cabin` | sur le siège `x 380 y 1090`, `seat: true`, `dir right`, avec `passenger: false` sur le plan | 0,6 | `thrown dir right dist 90` au `crash_at` ; pieds qui pendent (il est petit dans le siège, c'est voulu) |
| `heater` | sur le siège `x 425 y 1300`, `seat: true`, `dir right` ; debout devant la voiture `y 1600` s 0,4 | 0,3 | `sweaty: 1` = trempé sans changer de pose ; `slip` dur 5 pour s'effondrer et rester par terre |
| `rain` | éviter `in_scene` : le juge Gemini (1/11) lit « roue disproportionnée qui flotte » (P1 scène), pas un gag ; `splash dir right` en médaillon, ou `badge: false` en coordonnées écran `x 170 y 1700 s 0,34` sous le pneu | 0,34 | la gerbe cyan se lit quand même en médaillon |
| `cutaway` | derrière la voiture `x 120 y 1236` | 0,45 | `sweat` quand le moteur chauffe ; devant le capot = x > 940, interdit (bande droite) |
| `road` | seulement voiture ARRÊTÉE (après `brake_at`) : `x car_x - 60, y 1430` | 0,3 | sinon le décor défile sous ses pieds ; en roulant, médaillon |
| `pedal`, `wheel`, `brakefluid`, `graph`, `flow`, `top`, `rear`, `steering` | pas de sol à sa taille : médaillon (`badge` par défaut) ou `badge: false` en coordonnées écran | 0,34 | la réaction suffit (shock, dazed, sweat en médaillon) |

(c) Médaillon (défaut) : rond nuit r 170, liseré crème, en bas à gauche (200, 1150) à `s` 0,34, hors bande droite et
au-dessus des sous-titres ; la bulle dépasse du rond ; `badge: false` : posé en coordonnées écran. Entrée et sortie en
« pop » (0,4 s). Règle de l'essai : UNE variable change = le personnage ; le reste du découpage reste celui de la chaîne.
**Dosage** (juge Gemini 1/11 : « les Shorts mécaniques viraux montrent tout de suite la pièce ou l'action, pas une mascotte
sur fond neutre ») : le mécanisme reste à l'image ; `personnage` plein cadre au plus 2 plans par épisode (la ligne à
retenir en bulle, et la fin), le reste `in_scene` ou en médaillon ; à 0 s l'image choc du sujet est là, le personnage y vit.
Une bulle ne couvre jamais le visage : s ≤ 1,2. `plans_vus.py` compte chaque pose (`pose:shock`, `perso:no+think`) et
chaque action (`action:slip`) comme un geste nouveau. Juge planche : grille §7 O « drôle ? » (`drole` 0/1/2).

### `rear` : vue arrière de nuit, feux arrière (31/10)
On suit une voiture de nuit, route en perspective (point de fuite (540, 760)), voiture centrée en (540, 1120). `tail` keys
0 (feux éteints : la voiture se confond avec la nuit) → 1 (deux feux rouges, halo, reflet au sol), défaut 1 ; `drl: true`
(défaut) : les feux de jour AVANT éclairent la route au-delà du toit (lueur crème), c'est le piège : l'avant éclaire,
l'arrière est noir ; `reveal_at` : nos phares atteignent la voiture, la silhouette sort du noir en 0,8 s ; `brake_at` +
`brake_dur` : feux stop ; `label` + `label_at` (orange, « NO TAIL LIGHTS », y 380) ; `speed` (tirets, 0,5 cycle/s).
Nuit uniquement ; cadrer `x 540 y 960 s 1,0-1,2`. Bouge seul.

### `wheel` : roue, disque, étrier
`spin` (1), `locked`, `lock_at` (la roue s'arrête, la route continue), `squeeze_at` (l'étrier serre), `pulse_at` (15
serrages/s + ondes), `count_at` (compteur 0 → 15× PER SECOND). Repères : centre (540, 860) r 330, compteur y 420 ;
cadrer `x 470-540 y 760-880 s 0,9-1,6`. Bouge seul.

### `top` : vue de dessus, obstacle devant
`lanes` `[{x, w (460), mode lock|abs|pump, label, size, ghost, label_at}]` (1 voie = une conduite, 2 voies = la
comparaison PUMP / PRESS & HOLD), `speed` (800), `dec` (900), `dec_lock` (520), `y_obs` (520), `y_start` (1500),
`brake_at`, `steer_at` (esquive si abs ; roues braquées en vain si lock), `steer_dir`, `gaps_at` `[[t0, t1]…]` (pied
levé en mode pump : traces orange), `label_at`, `label_y` (1360), `t0` / `t0_at`. `stop_before` (2/11) : la voiture s'arrête d'elle-même à N px du pare-chocs de l'obstacle (`true` = 70), la décélération est calculée depuis `brake_at` (plus de réglage de `y_start` / `dec` à la main) ; au niveau du plan il vise les voies `abs`, `lanes[].stop_before` vise une voie précise ; elle ne traverse jamais l'obstacle. L'obstacle est à `(x + w/4, y_obs)` ;
cadrer `x 540-560 y 900-1300 s 1,0-1,35`. Bouge seul.

### `steering` : volant
`turn` keys (degrés), `label`, `label_at`. Cadrer `x 540 y 900 s 1,0-1,1`. Statique : 2 clés caméra.
Airbag conducteur (5/11, sujet `hands1002`) : `grip` `"9-3"` (défaut, mains à 9 h et 3 h) ou `"10-2"` (mains en haut, avant-bras en V devant le moyeu) ; `fire_at` (étincelle au moyeu, le sac crème sort du centre, le bord du volant reste visible), `fill_dur` (0,5 s), `hit_at` (à donner, ~0,25 s après `fire_at`) : en 10-2 le sac chasse mains et avant-bras vers le haut et vers la caméra, bande orange en haut + secousse ; en 9-3 les mains s'écartent à peine, le sac passe entre les bras. `face_label` (ex. « YOUR FACE ») sur la bande ; `face_at` l'affiche sans choc. Le volant ne tourne plus après `fire_at`. Écran partagé 10-2 / 9-3 : `split`.

### `cabin` : habitacle de profil, côté passager (ép. 11, airbag)
`feet` keys (0 pieds au plancher, 1 pieds sur le tableau de bord), `crash_at` (secousse + corps projeté vers l'avant),
`fire_at` (étincelle orange puis le sac sort du DESSUS du tableau de bord, sous les pieds), `fill_dur` (gonflage, 0,6 s =
ralenti), `fold_at` (pieds en haut : le sac renvoie genoux et tibias vers le visage, zone genou/visage orange, rien de
gore), `catch_at` (pieds au sol : le sac reçoit torse et tête proprement), `label` + `label_at` (« FEET UP » / « FEET
DOWN », crème), `slowmo_label_at` (« SLOW MOTION »). Une seule chose orange : l'étincelle (0,16 s) puis la zone de
contact. Repères : hanche (400, 1100), trappe (965, 1030), sac gonflé (780, 820) ; cadrer `x 560-620 y 950-1000
s 1,0-1,15` (zoom lent vers le sac). Deux plans types : pieds en haut (`feet` 1, crash → fire → fold) et pieds au sol
(`feet` 0, crash → fire → catch). Sons automatiques : choc sur `crash_at`, « pouf » sur `fire_at`. `passenger: false` (1/11 soir) : pas de passager dessiné, le siège est libre pour le raton laveur (`perso` in_scene, §4). Depuis le 1/11 (ép. 23) la caméra `cam` agit aussi sur `cabin` (la secousse du choc l'écrasait : ép. 11 et 22 n'avaient pas de zoom réel).

### Recette « duvetnomade » (ép. 12, fiche `recherche/2026-10-30_reference_motion2d_duvetnomade.md`)
- **Trou dessiné à 0 s** : chrono `watch` avec un premier run `{at: 0, from: 0, to: 0, dur: 0.05, label: "? s"}`, rempli
  par un run `ok` sur le chiffre (`label: "10 s"`).
- **Faux barré, vrai entouré** : `notes` au premier niveau du découpage, `[{at, out, text, x, y, size, ink cream|night|orange,
  strike_at, strike_ink, circle_at, w, h}]`, en coordonnées ÉCRAN (au-dessus de la caméra : donner au plan une caméra fixe
  `{x: 540, y: 960, s: 1}` si la note vise un point du décor, ex. le croisement de deux courbes).
- **Deux fonds qui alternent** : `paper: true` sur un plan (`graph`, `phone`…) = papier crème à grain, encre nuit ;
  vécu sur fond nuit, mécanisme/règle sur papier.
- **Carte « À retenir »** : `"fin": {"type": "carte", "kicker": "REMEMBER", "text": "LIGNE 1\nLIGNE 2 (orange)", "dur": 2.0}`
  au lieu du carton noir.
- `street` sait aussi : `light` (feu rouge, `light_x`, `green_at`), `off_at` (le moteur se coupe : vibration et fumée
  s'arrêtent), `on_at` (il repart) ; et depuis le 31/10 le **plein jour** : `daylight` keys 0 → 1 (ciel bleu, soleil, façades
  claires, fenêtres éteintes, combinable avec `dawn` pour une journée qui avance) et `snow: false` (trottoir gris, toits
  et sapins nus, pelouse, pas de flocons).

### §4 ter · Décors selon le mood (1/11 soir, h : « il faut aussi changer d'arrière-plan, on n'est pas encore dans la neige et c'est toujours la même ; prévois au moins 10 plans différents en fonction du mood »)
Paramètre commun `decor` sur `street`, `road`, `station` : ciel, astre, lointain, rangée du milieu, sol, réverbères, fenêtres,
particules. Défaut : jour → `suburb_day`, nuit → `night_suburb` ; **plus de neige par défaut** (`snow` seulement en décembre).
Le lint met une ATTENTION si aucun décor de l'épisode n'est absent des 3 épisodes précédents ; `plans_vus.py` compte le
décor comme ambiance (un décor neuf = un plan nouveau). Vérifiés le 1/11 soir sur une planche de 12 images (street, road,
station en rotation). Choisir d'après `script.json` → `emotion` / `moteur` et l'heure de la scène :

| décor | mood | quand le prendre |
|---|---|---|
| `night_suburb` | calme, nuit ordinaire | départ de chez soi, le matin avant l'aube (ép. 9-16 sans neige) |
| `suburb_day` | neutre, plein jour | conseil du quotidien, trajet école/courses |
| `autumn` | feuilles qui tombent, un peu mélancolique | sujets « ça use / ça coûte avec le temps » (batterie, pneus, vidange) ; novembre |
| `dawn` | petit matin, réverbères encore allumés, soleil bas | départ au travail, moteur froid, givre |
| `sunset` | fin de journée, ville au loin | retour, fatigue, embouteillage |
| `night_city` | ville la nuit, fenêtres allumées | tension, danger la nuit (feux, visibilité) |
| `rainy` | gris, route mouillée, pluie | danger (aquaplaning, freinage, visibilité) |
| `fog` | brume, on ne voit rien | visibilité, feux, distances |
| `forest` | route de campagne, sapins | vacances, long trajet, coffre de toit |
| `desert` | chaleur, mesas, cactus | chaleur moteur, clim, pneus en été, autoroute |
| `snow` | hiver, neige (décembre) | sujets d'hiver seulement, pas avant décembre |
| `highway_night` | autoroute la nuit, rien autour, réverbères | fatigue, feux de route, régulateur |

Règle : un décor par épisode (le même sur tous les plans street/road/station), choisi par le mood ; deux épisodes de
suite ne prennent pas le même ; `tint` et `weather` restent combinables (brume + `fog` = double, à éviter).

### §4 bis · Varier les plans sans dessiner (h 31/10 : « au moins 4 nouveaux plans par reel »)
Porte : `tools/lint_episode.py` met une ALERTE si moins de **4 plans** de l'épisode ne sont pas déjà vus dans les
**5 épisodes précédents** (`tools/plans_vus.py`, mesure et règle en tête du fichier). Un plan est décrit par scène,
action (gestes `*_at`, modes), ambiance, cadrage et angle ; il est **nouveau** s'il apporte une scène ou une action
pas vue, ou **deux** changements de regard parmi ambiance / cadrage / angle (un miroir seul ne suffit pas).
Avant d'écrire le découpage : `python3 tools/plans_vus.py episodes/<id> --idees` (scènes absentes de la fenêtre,
scènes les plus vues). Leviers, valables sur toutes les scènes (paramètres communs, `schema.json` → `plan_common`) :

| Levier | Écriture | Effet | Axe |
|---|---|---|---|
| miroir | `"flip": true` | scène retournée (la voiture roule vers la gauche, les voies de `top` s'échangent) ; textes remis à l'endroit ; la caméra s'écrit dans les coordonnées de la scène NON retournée. Interdit sur `graph`, `flow`, `phone` | angle |
| plan penché | `"r": -4` dans une clé `cam` (|r| ≤ 6, interpolé comme x/y/s) | roulis, tension ; à garder pour l'accroche ou le choc | angle |
| cadrage | `s` < 0,95 (large), 0,95-1,3 (moyen), ≥ 1,3 (serré) ; départ et arrivée comptent | gros plan sur la pièce, ou plan d'ensemble | cadrage |
| heure / teinte | `"tint": "dusk" \| "cold" \| "warm" \| "dim"` | crépuscule violet-rose, froid bleu, lumière dorée, plus sombre (en écran, ≤ 0,35) | ambiance |
| temps | `"weather": "rain" \| "snow" \| "fog"` (+ `seed`) | pluie penchée, flocons, brume basse, par-dessus la scène | ambiance |
| fond | `paper`, `day`, `daylight`/`dawn` (street), `hour` (station) | papier, jour, plein jour, aube | ambiance |
| action | un geste pas encore montré (`lock_at`, `sink_at`, `plane_at`, `reveal_at`, `steer_at`…) | nouveau verbe sur un décor connu | action |

Garder le sens : la pluie va avec un sujet de pluie ou de nuit, `dusk` avec le soir ; le miroir ne doit pas
contredire la voix (« à droite »). Vérifié le 31/10 sur des copies des ép. 16, 17 et 18 (planche) : pluie, neige,
brume, teintes, miroir de `road` et de `top` (étiquettes NEW/WORN lisibles).

### §4 quater · Scènes de la chaîne FR 16:9 (`studio/runtime/elements/flat2d_fr.js`, 4/11, ép. 1 monoxyde)
Direction « papier découpé » : fond papier, aplats, ombre portée décalée (`cut()`), ~60 pictogrammes dessinés dans le dépôt
(`ICON`). Coordonnées et caméra en **1920 × 1080 natifs** (centre 960, 540) ; `flat2d.js` les pose dans la bande paysage.
Palette : `theme.fr_palette` = `papier` (défaut), `nuit`, `plan`. Paramètres complets dans `schema.json` (`format: "16x9"`).
- `maison` : la maison du fil rouge en coupe (famille, chaudière, grille d'aération, nappe de gaz `gas [{at,v}]`, `refoule_at`,
  `storm_at`, `power_cut_at`, `lights_off_at`, `window_open_at`, `out_at`, `tape_at`/`untape_at`, `sick_at`).
- `pictos` : 1 à 6 pictogrammes qui entrent avec la voix (`items [{icon, at, label, bar_at, check_at, pulse_at, spin}]`, `title`).
- `citation` : carte « Selon … » (`source`, `quote` ≤ 90 car., `sub`, `icon`).
- `chiffre` : un nombre rendu concret (`value`, `label`, `pie`, `people [k, n]`, `bar`, `fill_at`, `light_at`).
- `flamme` : bougie, verre qui étouffe, CO2 puis CO (`glass_at`, `starve`, `air`, `mode_co_at`, `out_at`).
- `molecules` : `mode` co2 | co | nom | balance. `sang` : globules navettes, `co_at`, `pale_at`.
- `gaz` : odorisant, fuite, flamme (`drop_at`, `leak_at`, `burn_at`). `inversion` : couvercle d'air chaud `lid_at`.
- `carte` : France (+ Belgique), points, région. `urgence` : numéros sur un téléphone (`numbers [{n, label, at}]`, `flag`).
- **Paul** (personnage de la chaîne FR, h 17/11 « 2A ») : clé commune `paul` sur n'importe quel plan FR
  `{x, s, at, out, flip, expr [{at, v}], pose [{at, v}], bulle [{at, out, text}], hide}` ; expressions `neutre`, `surpris`,
  `inquiet`, `content`, `malin` ; poses `neutre`, `montre` (bras tendu vers la droite, `flip` pour la gauche), `tete` (main
  à la tête) ; clignement et respiration automatiques ; buste posé sur le bas du cadre par défaut. Scène `reaction` : Paul
  seul, grand, avec un mot-clé (`mot`, ≤ 3 mots). Une expression par phrase au plus, calée sur le mot qui la motive. Ne pas
  confondre avec la clé `perso` (raton laveur des Shorts). Dessin d'origine : `essais/identite_fr/perso.html`.
- Rappel « abonne-toi » : clé `abonne` en tête du découpage, `{every: 300, dur: 4, offset: <début du chapitre>, video_total}` ;
  pastille en bas à droite toutes les 5 min de la vidéo entière (h, 2/11).

### §4 quinquies · Scènes de l'ép. 2 FR « appareils de la maison » (`studio/runtime/elements/flat2d_fr_appareils.js`, 17/11)
Même style papier, mêmes coordonnées 1920 × 1080, clé `paul` acceptée partout. Le fichier ajoute aussi ~45 pictogrammes au
catalogue `ICON` (utilisables dans `pictos`) : tele, box, multiprise, chargeur, lampe, reveil, brosse, ampoule, four, plaques,
casserole, couvercle, frigo, congelateur, lave_linge, lave_vaisselle, seche_linge, ballon, mitigeur, douche, mousseur, euro,
pieces, billet, facture, console, manette, decodeur, imprimante, enceinte, barre_son, expresso, prise_prog, ruban_led,
thermostat, volet, piscine, aquarium, etendoir, wattmetre, ordinateur, telephone_fixe, magasin, housse, savon, valise,
batiment, balance, radiateur_elec, lune_soleil, verre, drap, commentaire.
- `appart` : le logement du fil rouge en coupe (salon, cuisine, buanderie, placard fermé du ballon) ; voyants de veille la
  nuit, `focus` (halo), `tags` (ticket de prix), `heat`, `count`, `placard_open_at`, `off_at` (multiprise), `many_at`.
  Plan large : caméra (960, 655, 1.3).
- `classement` : la liste du plus cher (haut, n° 1 sous un drap rouge, `drape.reveal_at`) au moins cher, barres en €/an.
- `balance` : deux plateaux, empilements `left`/`right`, `tilt`, étiquettes ; sert aussi à « X sur une balance ; pièces ».
- `regle` : carton « RÈGLE N° 1/2 » (`flip_at` retourné, `blur`/`unblur_at` annoncé puis dit).
- `veille` (télé en coupe, parties éveillées), `frigo` (chaleur qui sort par la grille, mur, givre, moteur), `machine`
  (lave-linge : résistance selon la température, barres tambour/chaleur, essorage), `ballon` (eau chaude, fuites, housse,
  tirage), `casserole` (couvercle, vapeur, jauge), `hiver` (fuite de chaleur selon l'écart, thermostat, volets), `ecran`
  (diagonale × 2 = surface × 4), `mitigeur` (manette, tuyau jusqu'au ballon), `courbe` (pic du four contre ligne de la box).
Paramètres complets : `schema.json` (`reperes` donne les coordonnées utiles de chaque scène).

### §4 sexies · Papier enrichi : `situation` (`studio/runtime/elements/flat2d_fr_situation.js`, 19/11)

Choix de h du 19/11 (docs/chaine_fr/percer_longue_fr_2026-11-19.md §5.2) : des pièces pleines au lieu du papier nu, et
Paul **en pied** qui fait l'action de la phrase. Compte comme « visage » pour B5 dès qu'il porte `paul`.

| scène | ce qu'elle montre | paramètres |
|---|---|---|
| `situation` | une pièce (`decor` : salon, meuble_tv, cuisine, bureau, entree) au moment de la journée (`light` : jour, soir, nuit) ; appareils posés avec voyants qui restent visibles dans le noir ; étiquettes de prix ; pastilles numérotées | `decor`, `light`, `dark_at`, `light_at`, `tv_on` / `tv_on_at` / `tv_off_at`, `ruban_at` (meuble_tv), `props [{icon, anchor, dx, dy, s, at, out, led, led_dx, led_dy, led_off_at, glow, glow_at, pulse_at}]`, `tags [{text, x, y, at, out, color}]`, `count`, `title`, `paul` |

`paul` en pied : `{x (nombre ou [{at, v, dur}] : il marche), s (1,15), flip, expr [{at, v}], bulle, assis, arm (repos,
tend, haut, appuie, montre, tient, pense ou [épaule, coude], en paliers [{at, v}]), tient {icon, at, out, s}}`. Sol à
y 860 ; points d'ancrage par pièce dans `schema.json` (`reperes`). Varier les pièces : B5 refuse un couple
scène + décor sur plus de 10 % du temps de la vidéo.

### Indicateurs (au-dessus de tous les plans)
- `watch` : `at`, `out`, `hide [[at, out]…]`, `keys [{at, x, y, s}]`, `runs [{at, from, to, dur, label, q, ok, color, ease}]`.
- `brake` : `at`, `out`, `hide`, `keys`, `press` keys, `lift_at [t…]`, `lift_dur`, `buzz_at`, `label [{at, text}]`.

## 5. Ce que le lint refuse (seuils dans `schema.json` → `lint`)

Mot ou phrase introuvable ; scène ou paramètre inconnu (faute de frappe) ; plans dans le désordre ou premier plan ≠ 0 ;
voix > 30 s ; silence > 0,5 s dans une phrase ou > 1,0 s entre deux phrases ; plus de 4 s sans changement visuel calé sur
un mot ; indicateur absent, apparu après 5 s ou visible moins de la moitié du temps ; deux courbes orange dans un graphe ; courbe pointillée muette (sans étiquette, ou tracée > 0,4 s avant elle) ;
musique hors licence Mixkit ou identique au dernier épisode ; carton final hors 1-2 s ; dernière phrase sans « send … to
someone » ; texte hors 65-95 mots, > 3,0 mots/s, plus d'une bascule « but » ; `check_script.py` en alerte sur le texte ; **moins de 4 plans nouveaux** par rapport aux 5 épisodes précédents (§4 bis),
`flip` sur graph/flow/phone, roulis |r| > 6°.
Avertissements (ne bloquent pas) : fil rouge sur moins de 4 plans, plan statique > 2 s avec une seule clé caméra,
première et dernière scène de famille différente (boucle), même plan 3 fois ou plus dans l'épisode, débit > 2,7 mots/s, musique déjà prise dans les 3 derniers.

## 6. Procédure (routine, Opus 5.5)

1. `script.json` validé par `check_script.py` → voix Gemini (commit de `voix.mp3`) → `bash tools/calage.sh demander
   episodes/<id>` → la tournée Mac cale en ≤ 30 min → `bash tools/calage.sh recuperer episodes/<id>` (`words.json`).
2. `python3 tools/plans_vus.py episodes/<id> --idees`, puis écrire `decoupage.json` : une ligne par verbe, 8 à 16 plans, au moins 4 plans
   nouveaux (§4 bis), indicateur, fil rouge, pic, musique Mixkit (liste §3),
   `nouveaute` (la chose que cet épisode a et qu'aucun autre n'a : brief §4.5), rythme « le meilleur des deux » (brief
   §4.3 règle 9 : mouvement continu par défaut, coupe franche quand le plan la demande).
3. `python3 tools/make_episode.py episodes/<id>` → `episode.json` ; `python3 tools/lint_episode.py episodes/<id>` → 0 ALERTE.
4. `bash tools/planche.sh episodes/<id>` → `/mnt/project-files/videos/<id>/planche.png` → **« ok planche »** de h.
5. `bash studio/produce.sh episodes/<id>` → `python3 tools/qa_video.py episodes/<id>` → 0 ALERTE → **« ok vidéo »**.
