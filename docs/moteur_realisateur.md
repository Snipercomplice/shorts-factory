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
| 2 | Reel du fil « Produire le prochain Reel avec les moteurs » | son montage | version moteur tirée de son script, sa voix, son dessin | à faire quand ce film est exporté |
| 3 | un Reel jamais publié (lecteur de carte ou voiture dans l'eau, gelés) | film existant | version moteur | à faire |

## Ce que le moteur ne sait pas faire

Il ne dessine pas : un objet mal dessiné reste mal dessiné. Il ne choisit ni le sujet ni le script. Il ne juge pas la
beauté d'un son. Il ne sait pas mettre en scène des corps ou des véhicules en mouvement (limite du dessin Canvas,
inchangée). Ses réglages (zooms, respirations, niveaux) sont calés sur un seul film (le tapis) et la pince : ils se
recalent à chaque avis de h.
