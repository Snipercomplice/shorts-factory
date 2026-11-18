# Spectateur : voir et entendre un Reel sans Gemini (18/11/2026)

Demande de h (18/11 01:20) : « il est primordial que tu puisses lire la vidéo et l'entendre comme un spectateur, sinon tu
avances à l'aveugle. et on doit pas dépendre tout le temps de gemini ». Outil : `tools/spectateur.py` (usage en tête du
fichier). Local, gratuit, ≈ 1 min par film de 30 s sur 4 cœurs ; 2 Go de poids au premier lancement.

## Ce que Claude reçoit

1. `compte_rendu.md` : les 2 premières secondes (mots entendus, syllabes, étendue de hauteur, éveil, sons, coupes,
   mouvement, objet détaché du fond, texte à l'écran) ; chaque phrase (débit, étendue, fin montante / descendante / plate,
   éveil / dominance / valence) ; montage et bande-son (coupes par 10 s, plan médian, part de musique, sons hors parole) ;
   un tableau seconde par seconde ; avec `--script`, chaque ligne contre le `ton` demandé par le moteur à scripts.
2. `planche_0-3s.jpg` : 15 images à 5 i/s, le mot entendu sous chaque image. `planche_film.jpg` : une image par seconde,
   mots et sons de la seconde, ✂ sur les coupes. Claude les lit avec Read : c'est la partie « voir ».
3. `prises` : classe des prises de voix d'un même texte (texte juste, fins demandées tenues, cibles 0-2 s, distance à une
   prise aimée de h).

## Vérifications faites

- Pince (en_ep44, 155 k) : transcription exacte au mot ; planche 0-3 s montre l'étincelle à 0 s et la question écrite ;
  le son de l'étincelle est reconnu comme un déclic (AST « Single-lens reflex camera », 0,17) ; texte du manuel lu par
  l'OCR à 17 s.
- Fins de phrase : la première version donnait des montées de 10-25 demi-tons sur des affirmations. Cause vue dans la
  courbe : trames voisées isolées après le dernier mot (« s » final, souffle, voix craquée). Correction : plages voisées
  continues ≥ 80 ms, pente de Theil-Sen, erreurs d'octave ramenées vers la médiane du locuteur. Après correction sur
  la piste voix seule de la pince : « …right? » montante (+5,7), « …those posts, » montante (+3,6), affirmations
  descendantes ou plates. Reste à caler sur l'oreille de h (aucun avis de h sur une fin de phrase n'est encore mesuré).
- Export contre piste voix seule : étendues à ±1,5 demi-ton près sur la pince ; une fin de phrase sur six change de
  classe (−2,8 contre +5,3) : utiliser `--voix` quand la piste existe.

## Ce qui sépare nos Reels (corpus, 18/11 01:50)

28 Reels avec export et balayage 3 s au relevé le plus proche de H+24 (`mesures/spectateur_corpus.json`), 26 voiture
hors moustique et jasmin. Spearman, p par permutation ; 18 mesures, donc ≈ 1 « p < 0,05 » attendu par hasard.

| mesure (ouverture) | ρ avec le balayage 3 s, 26 Reels voiture | p |
|---|---|---|
| étendue de hauteur 0-2 s, piste voix | −0,29 | 0,14 |
| étendue de hauteur 0-2 s, export | −0,14 | 0,48 |
| syllabes 0-2 s (export / voix) | −0,16 / −0,14 | 0,43 / 0,49 |
| contraste objet/fond à 0 s | −0,31 | 0,12 |
| étendue de hauteur sur tout le film, voix | −0,31 | 0,13 |
| éveil 0-2 s, coupes 0-3 s, mouvement 0-3 s, luminance, aire de l'objet | \|ρ\| ≤ 0,21 | ≥ 0,29 |

- Premier mot après 0 s : ρ = +0,43 (p = 0,008) sur les 28, mais porté par deux films seulement (moustique muet 6,2 s,
  frein de parking 0,74 s) ; tous les autres parlent à 0 s. Rien à en tirer de plus que la règle déjà suivie.
- Étendue ≥ 10 demi-tons dans les 2 premières secondes (voix) : balayage médian 29,0 % (8 Reels) contre 32,4 % (18).
  Même sens que la mesure du fil « moteur à scripts » (ρ = −0,37, p ≈ 0,03 sur 36 Reels, autocorrélation maison), plus
  faible ici : la tendance tient, la preuve non.
- Conclusion (confiance moyenne) : sur 26 Reels, aucune mesure de forme de l'ouverture ne sépare nettement. Les écarts
  de vues viennent d'abord du sujet (pince, garage, clé morte ont des ouvertures ordinaires sur ces mesures), ce qui
  rejoint la priorité de h (18/11 01:45 : « les plus importants, le sujet et son script »). Ce qui ferait changer
  d'avis : un corpus plus grand (le corpus commun de Shorts voiture comparés dans leur chaîne) où une mesure garde le
  même sens dans la plupart des chaînes.

## Musique, montage, bruitages : 100 Shorts d'autres chaînes (18/11 02:45)

Demande de h (01:44) : chercher les patterns aussi dans « les musiques, le montage, les bruitages » ; priorité de h
(01:45) : sujet et script d'abord. Échantillon du corpus commun (`corpus_shorts/corpus_2026-11-18.csv`, fil « moteur à
scripts ») : 10 chaînes voiture, 5 Shorts « haut » (≥ 2× la médiane locale de la chaîne) et 5 « bas » (≤ 0,5×) chacune,
tirés au sort (graine 18). Téléchargés en 480p par le Mac, proxys 270×480 ramenés dans le cloud, mesurés par
`python3 tools/spectateur.py externe` (`mesures/spectateur_externe.json`). Comparaison DANS chaque chaîne (même public,
même style), p par permutation des étiquettes à l'intérieur des chaînes ; 18 mesures, donc ≈ 1 « p < 0,05 » par hasard.

| mesure | chaînes où « haut » > « bas » / < | écart de rangs | p |
|---|---|---|---|
| plan médian (s) | 8 / 2 (plans plus longs chez ceux qui explosent dans 8 chaînes ; toutes chaînes confondues, l'inverse : 9,0 contre 10,4 s) | +0,10 | 0,09 |
| part des secondes avec musique | 5 / 4 | +0,12 | 0,035 |
| syllabes 0-2 s | 4 / 2 | +0,09 | 0,12 |
| mouvement 0-3 s | 4 / 6 | −0,08 | 0,19 |
| coupes par 10 s, sons hors parole, plage de niveau, débit, durée, étendue 0-2 s, luminance, aire de l'objet | partagé | \|écart\| ≤ 0,06 | ≥ 0,27 |

- Aucune mesure ne garde le même sens dans une nette majorité de chaînes avec un p convaincant. La musique (p = 0,035)
  ne va dans le bon sens que dans 5 chaînes sur 9 et ces chaînes en mettent très peu (médiane 3-4 % des secondes) :
  c'est le faux positif attendu, pas un pattern. Le plan médian se contredit (8 chaînes sur 10, mais médianes
  globales dans l'autre sens).
- Conclusion (confiance moyenne) : à forme égale de chaîne, ce n'est ni le rythme de coupe, ni la musique, ni les
  bruitages qui séparent ceux qui explosent ; même conclusion que sur nos 26 Reels. Le sujet et le script restent la
  variable qui compte, comme le dit h.
- Limites : 5 contre 5 par chaîne ne voit qu'un effet fort (≈ 0,25 d'écart de rangs) ; ces chaînes sont surtout des
  tutoriels filmés ou face caméra, loin de nos films d'animation ; le détecteur de coupes, vérifié à l'œil sur un Short
  de FortNine (6 coupes trouvées sur 7 en 20 s), rate les coupes entre deux plans aux mêmes couleurs ; AST repère mal
  une musique très basse sous la voix. Ce qui ferait changer d'avis : un trait qui tient dans ≥ 8 chaînes sur 10 sur
  un échantillon double.

## Limites

Ce sont des mesures. L'outil ne sait pas si une voix sonne naturelle, si une émotion est juste, si c'est drôle, clair ou
beau. Le modèle d'émotion (podcasts américains) varie peu sur la voix Kore (éveil 0,43-0,76 sur 26 Reels) : à lire en
relatif, entre prises d'un même texte. Une coupe détectée sur un zoom rapide peut être fausse. L'OCR lit le texte, pas
sa lisibilité au téléphone. L'oreille et l'œil de h restent juges.

## Licences

faster-whisper et poids small.en : MIT. Praat (praat-parselmouth) : GPL-3, appelé comme bibliothèque. Émotion :
3loi/SER-Odyssey-Baseline-WavLM-Multi-Attributes, poids MIT (données MSP-Podcast sous licence académique : mesure
interne seulement), code du modèle recopié et relu, pas de `trust_remote_code`. Sons : AST AudioSet, BSD-3. OCR :
RapidOCR, Apache-2.0. Aucun service payant, aucune clé.
