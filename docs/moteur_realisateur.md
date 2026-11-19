# Moteur réalisateur : mode d'emploi et test à l'aveugle (18/11/2026)

Demande de h (18/11 15:29) : « le montage à lui seul ne fait pas péter un Reel, mais un bon scénario avec un bon montage
pète plus qu'un bon scénario avec un mauvais montage ; pareil pour les bruitages ». D'où un moteur qui décide plans,
caméra, montage et bruitages par des règles écrites, à partir du script dit, quel que soit le sujet.

La recherche (« Voir et entendre », 100 Shorts de 10 chaînes, nos 28 Reels) n'a trouvé aucune forme qui sépare les Reels
qui percent ; elle comparait des films aux sujets différents. Elle n'a pas mesuré le cas de h : **même scénario, deux
montages**. C'est ce que mesure le test ci-dessous.

## Qui fait quoi

| Étage | Qui | Fichier |
|---|---|---|
| Sujet, script, intonation | moteurs à sujets et à scripts, h choisit | `tools/moteur_sujets.py`, `tools/moteur_scripts.py` |
| **Montage de la voix** (respirations par rôle de phrase) | moteur réalisateur | `moteur_realisateur.py voix` |
| **Découpage** (plans, coupes, crans calés sur les mots appuyés, creux, pic, résultat, textes) | moteur réalisateur | `moteur_realisateur.py decouper` → `decoupage.json` |
| **Mise en images** (caméra, volet de la coupe, nuit éclairée par l'objet, jauge, éclat et secousse du pic, inserts, sous-titres, carton) | moteur réalisateur | `tools/realisateur_canvas.js` |
| Dessin de l'objet dans ses états (dehors, coupe, conséquence, détail du résultat) | Claude, une fois par sujet | `essais/<film>/moteur/objet.js` |
| Fiche du film (jauge, question, autorité, carton, sons choisis) | Claude, une fois par sujet | `essais/<film>/moteur/fiche.json` |
| **Bande-son** (ambiance dès 0 s, 2-3 sons nets calés sur leur attaque, bruitages discrets baissés sous la voix, musique −20 dB qui se retire dans le creux) | moteur réalisateur | `moteur_realisateur.py son` |
| Contrôles | moteur réalisateur + outils existants | `controle` : règles du découpage, `contraste_pic.py`, `spectateur.py` ; `ecoute_mix.py` à lancer à part |
| Beau, émouvant, juste à l'oreille | **h** | — |

Une commande fait tout : `python3 tools/moteur_realisateur.py tout essais/<film>/moteur/fiche.json` (voix, découpage,
film, rendu ≈ 2 min, son, export, contrôles). Exemple complet : `essais/tapis/moteur/`.

## Règles du moteur et leur source

Elles sont écrites en tête de `tools/moteur_realisateur.py` (R-coupe, R-nuit, R-cran, R-jauge, R-creux, R-fin,
R-coupes, R-son, R-textes) avec la donnée qui les fonde : patterns des 7 Reels percés (coupe de l'objet 7/7 ; nuit
éclairée par l'objet + coupe + aucune mascotte : 5/7 contre 0/20), recette T2-T5, contraste du pic calé sur la pince,
mémoire son de h (ambiance + 2-3 sons nets, pas de « tink »). Le découpage les vérifie lui-même (`decouper` sort 1 si une
règle casse) ; une fenêtre de 5 s sans changement d'état reçoit un cran discret sur son mot le plus long.

Ce que le moteur apporte qu'un montage à la main oublie : chaque mot appuyé (champ `ton.appui` du moteur à scripts)
fait bouger l'objet, la jauge et la caméra 0,04 s avant d'être dit ; le pic tombe sur le mot appuyé de la phrase de
montée ; le creux dure 3 à 5 s ; tout son est calé sur son attaque mesurée ; les sous-titres reprennent le texte du
script (Whisper entend « break » pour « brake »).

## Le chef (ajouté après la paire 1 perdue, h 18/11 17:07)

h : « il faut pas quelque chose qui recopie un script, il faut un véritable chef qui sait lui-même quoi ajouter et où ».
Le moteur v1 répartissait dans le temps des éléments déjà fournis ; il avait perdu des détails du montage à la main
(étiquette WINTER MAT à 0-3 s, cote GAP dans la coupe) et assombrissait le dessin.

Le chef (`chef()` dans `tools/moteur_realisateur.py`, spaCy `en_core_web_sm`, licence MIT) lit chaque phrase et décide, mot
par mot :

| Ce que le script dit | Ce que le chef pose, calé sur le mot |
|---|---|
| une chose nommée pour la 1re fois dans un plan où elle est dessinée (`ancres`) | une étiquette sur elle (texte de `textes`, qui peut changer par phase : la même voiture est CAR BESIDE YOU, puis YOUR OWN CAR, puis WHOLE CAR) |
| un verbe que l'objet sait jouer (`actions`) | un événement `act_<verbe>` : l'objet bouge sur le mot, avec son bruit (`son.actions`) |
| « one » | la dernière chose nommée |
| une conséquence dangereuse | exige l'insert du pic (`insert_pic` + `OBJET.inserts.pic`) |
| — | exige la source à l'écran (`autorite`) |
| tout autre mot concret | **refus du film** tant que la fiche ne dit pas où il est (`ancres`) ou pourquoi on ne le montre pas (`vocabulaire` : « ignorer: raison ») |

Le carnet des décisions est imprimé par `decouper` et écrit dans `decoupage.json` (`carnet`, `exige`). Les étiquettes
changent de côté si leur texte sortirait de l'écran. L'image n'est plus assombrie : seule la lumière du creux baisse.

Ce que Claude écrit pour un sujet : `objet.js` (dessins, `ancres`, réactions aux `act_*`) et la fiche (`ancres`, `textes`,
`actions`, `vocabulaire`, sons). Le chef dit ce qui manque ; le film ne sort pas tant que tout mot concret n'a pas sa décision.

## Test à l'aveugle (critère écrit avant de voir les résultats)

- **Question** : à scénario, voix et dessin d'objet égaux, le montage du moteur est-il préféré au montage de Claude ?
- **Paires** : trois sujets ; pour chacun, le film monté à la main par Claude et le film monté par le moteur, avec la
  même prise de voix et les mêmes dessins d'objet. Ordre A/B tiré au hasard (`moteur_realisateur.py aveugle`), clé hors
  de la vue de h.
- **Verdict** : le moteur gagne s'il est préféré sur **au moins 2 paires sur 3**. h juge à l'oreille et à l'œil, sur le
  téléphone, sans savoir lequel est lequel.
- **Si le moteur perd** (0 ou 1 paire sur 3) : il reste un outil de production plus rapide, pas un meilleur réalisateur ;
  on relit ce que h a préféré dans les films de Claude et on en fait une règle ou on l'abandonne.

| Paire | Sujet | Montage Claude | Montage moteur | Limite |
|---|---|---|---|---|
| 1 | tapis d'hiver (Reel 7) | `videos/tapis/v1/Tapis_Instagram.mp4` (publié) | `videos/tapis/moteur/Tapis_moteur_Instagram.mp4` | h a déjà vu la version publiée : la paire 1 est la moins aveugle. **Verdict h (18/11 17:05) : B = montage Claude (publié). Paire perdue par le moteur.** |
| 2 | rétroviseur (Reel 8) | `videos/retros/v1/Retros_Instagram.mp4` (fil « Produire le prochain Reel avec les moteurs ») | `essais/retros/moteur/` (avec le chef : 25 décisions, 0 exigé) | même prise de voix, respirations remontées par le moteur ; montrée à h seulement après son avis sur la version du fil : comme la paire 1, h aura vu le montage Claude avant. Paire : `videos/aveugle_realisateur/paire2/A.mp4`, `B.mp4` ; clé `docs/aveugle_realisateur/paire2_cle.json`. **Verdict h (18/11 18:29 Bruxelles) : B = moteur, de peu (« très dur à dire ; la deuxième klaxonne au bon moment, en effet de crash »). Moteur 1/2 : la paire 3 décide.** |
| 3 | voiture dans l'eau (Reel 5, gelé, jamais publié) | `videos/eau/v3/Eau_Instagram.mp4` (24,3 s, finit sur la remontée à la surface) | `essais/eau/moteur/` (20,7 s : le moteur ne sait pas ajouter un plan après le résultat ; 14 décisions du chef, 0 exigé) | h a vu la v3 la veille. Paire : `videos/aveugle_realisateur/paire3/A.mp4`, `B.mp4` ; clé `docs/aveugle_realisateur/paire3_cle.json` **Verdict h (18/11 20:14 Bruxelles) : A = moteur.** |

## Résultat du test (18/11)

**Moteur 2 paires sur 3 : il passe le critère.** Paire 1 perdue (avant le chef), paires 2 et 3 gagnées (avec le chef ; la 2 de
peu). Limites : h avait vu chaque sujet avant, et en paire 3 les durées différaient (24,3 s contre 20,7 s). Conséquence : les
Reels suivants sont montés par le moteur ; le montage à la main de Claude reste un témoin.

## Ce que le moteur ne sait pas faire

Il ne dessine pas : un objet mal dessiné reste mal dessiné. Il ne choisit ni le sujet ni le script. Il ne juge pas la
beauté d'un son. Il ne sait pas mettre en scène des corps ou des véhicules en mouvement (limite du dessin Canvas,
inchangée). Ses réglages (zooms, respirations, niveaux) sont calés sur un seul film (le tapis) et la pince : ils se
recalent à chaque avis de h.
