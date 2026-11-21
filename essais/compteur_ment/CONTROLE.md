# Contrôle · le compteur qui ment (en_ep92_odometer) · 20/11/2026

Export contrôlé : `/mnt/project-files/videos/compteur_ment/CompteurMent_Instagram.mp4` (1080×1920, 30 i/s, 30,5 s ; **v2 du 20/11 20:55 Bruxelles**). Sujet choisi
par h le 20/11 19:13Z (carte du fil « Trouver un sujet qui se partage ») ; pitch `editorial/selection/2026-11-20_compteur_qui_ment.md`.
**État au 21/11 11:40 Bruxelles : EN LIGNE sur Instagram depuis 11:33 (version avec barre de temps), Facebook à 11:42 ; sortie avancée
sur le message de h de 11:29 (« ok! publie la maintenant stp ») ; créneau d'origine 14:05 (carte) ; pronostic de h non écrit.**
**v2 (remarque de h, 20:50 Bruxelles : « le compteur n'est pas assez lisible quand le kilométrage augmente »)** : en v1 le 148214
apparaissait d'un coup dans un éclair avec une secousse, puis redescendait aussitôt (≈ 0,4 s de lecture). En v2 les chiffres
**montent** de 60 214 à 148 214 en 0,44 s (décélération), **restent 1,0 s** en orange sans bouger, puis redescendent en 0,58 s ;
1,45 s sans voix après « It can. » ; chiffres groupés par milliers (148 214), « 1 » étroit ; éclair réduit, aucune secousse.
Chaîne : `episodes/en_ep92_odometer/script.json` → voix (1 requête Gemini TTS, Kore, lecture propre en 35,7 s) →
`voix/montage.py` (19 segments, tempo 1,07 ; les deux phrases à chiffres à 1,04 de plus ; v2 : silence allongé après « It can. », autres respirations resserrées) → `reperes.js` → `film.html`
(rendu_html.mjs, timeline.json) → `son.py` → `tools/export.sh`.
Couverture : `episodes/en_ep92_odometer/images/couverture.jpg` (« THIS ODOMETER / LIES », image muette à 7,25 s : 148214 en orange).
À ne pas confondre avec `essais/compteur/` (Reel muet du 13/11 sur le même sujet, avec le raton, rejeté par h le 13/11).

## Version programmée : v2 + barre de temps (idée de h, 21/11 00:39 et 00:50 Bruxelles)
- h : « une barre du temps du reel qui bouge rapidement au début, puis vers les 3/4 ralentit », puis sur le premier essai (barre
  fine crème) : « elle est pas encore bien il faut la barre avec les % la couleur ».
- `film.html --set BARRE=1` : barre de chargement épaisse (24 px) jaune `#FFC83D` sous le sous-titre (y = 1514), pourcentage en
  56 px à droite. Remplissage 1 − (1 − t/durée)² : 30 % à 5 s, 45 % à 7,9 s, 75 % à la moitié du film, 94 % aux trois quarts.
  Image, voix, son et durée identiques à la v2 ; sans l'option, le rendu reste la v2.
- Choix de réalisation : jaune et pas orange (l'orange reste la couleur du vrai kilométrage) ; le nombre s'efface pendant
  l'étiquette « 30–50 % » (13,3-16,7 s) pour ne pas afficher deux pourcentages ; « 100 % » seulement à la dernière image (arrondi
  au plancher : affiché deux secondes trop tôt, il disait « c'est fini » avant « Go look. ») ; un essai en haut de l'image
  barrait l'afficheur du plan de la preuve.
- Export : `/mnt/project-files/videos/compteur_ment/CompteurMentBarre_Instagram.mp4` (30,5 s). Couverture : celle de la v2, sans barre.
- Contrôle sur l'export : planche relue (barre et nombre lisibles sur les dix plans), `ecoute_mix.py` 0 bloquant, 0 point à revoir.
- **Ce que l'essai peut dire** : une seule sortie, sans jumeau sans barre ; le temps moyen des Reels du 20/11 va de 15,8 à 19,8 s
  selon le sujet, donc un écart inférieur à ≈ 2 s ne se distingue pas du bruit. Mesures : temps moyen regardé, balayage.
- **Réserve dite à h** : Harrison et al. (UIST 2007, 22 participants, barres de chargement de logiciel) : les barres qui ralentissent
  ou s'arrêtent vers la fin sont perçues comme plus lentes que la linéaire, celles qui accélèrent vers la fin comme plus rapides.
  La forme de h mise sur l'effet du début (« déjà à moitié ») ; non mesuré sur une vidéo.
- Troisième élément de texte à l'écran pendant l'étiquette des 450 000 (sous-titre, étiquette, pourcentage) : **écart** à
  « 2 éléments de texte au plus », assumé pour l'essai.

## Voix
- 80 mots, voix 30,0 s, film 30,5 s (recette : 27-29 s ; écart dit dans le pitch). Kore a lu le script mot pour mot
  (faster-whisper small.en, vérifié par `montage.py` ; il écrit les nombres en chiffres et « Petals » pour « Pedals » ; sur
  l'export il entend « you check the odometer » pour « checked the » et « across the border » pour « a border » : à l'oreille de h).
- Retournement « It can. » dit à 7,0 s, suivi de 1,45 s sans voix (la montée puis le 148 214 tenu) ; relances : « In the U.S. »
  (9,1 s), « In Europe » (12,7 s), « And digital is even harder to catch » (17,2 s), « So read the car instead » (20,3 s),
  « Dash says sixty. Sticker says one forty-eight. » (25,1 s).
- Porte des 2 s du moteur à scripts : **non lancée** (voir « Non vérifié »).

## Contrôle d'assemblage (h 20/11 13:31Z ; 5e Reel de la série de 8 s'il sort)
1. **À 0,3 s, à la place du spectateur** : vu du siège, le doigt vient d'appuyer sur la tige du combiné, l'afficheur est passé
   de « TRIP A 212.4 » à « ODO 60214 mi ». La main fait le geste. **Limite** : aucun problème visible avant 7 s ; l'ouverture
   est une bonne nouvelle (c'est la fonction choisie : situation voulue, puis coup malin puni).
2. **Une scène, pas des couches** : un seul lieu (la voiture d'occasion, sur le parc, la nuit), mais **six cadrages** :
   habitacle, mur d'afficheurs (3,5 s, abstrait), parc vu de dehors, rouleaux contre afficheur, montant de porte / carnet /
   pédale, preuve en deux moitiés. **Écart** à « 2 décors ». Texte : sous-titre + une étiquette au plus (« 450,000 CARS A
   YEAR · U.S. », puis « 30–50 % · SOLD ACROSS A BORDER · EU ») ; l'étiquette de vidange et le carnet sont des objets du décor.
3. **Balayage H+1 ≤ 24 %** et **audition ≥ 1 000 comptes à H+3** : à lire après une sortie.

## Six questions (film-canvas, point 10)
1. **Sans le son, à 2 s** : un doigt sur un combiné, « 60214 mi », un parc d'occasions sous des guirlandes. On comprend
   « une occasion, son kilométrage » ; on ne comprend pas encore le problème.
2. **Destinataire, sans consigne** : aucun envoi dit ; le film vise l'ami qui cherche une voiture. Non vérifiable avant sortie.
3. **Questions en chaîne** :
   | s | phrase | question ouverte | à l'image |
   |---|---|---|---|
   | 0-3,2 | You found the perfect used car. Sixty thousand miles. | où est le piège ? | le doigt, TRIP → ODO ; le parc ; retour sur l'afficheur |
   | 3,7-6,5 | And you checked the odometer. Digital. Can't be rolled back. | vraiment ? | deux coups d'ongle sur la vitre ; très gros plan sur les chiffres |
   | 7,0-9,0 | It can. (puis silence) | combien ? | les chiffres montent à 148 214 (7,4 s), tenus en orange jusqu'à 8,35 s, puis redescendent à 60 214 (8,9 s) |
   | 9,1-12,3 | In the U.S., that's over four hundred fifty thousand cars a year. | et chez moi ? | la caméra recule : un mur d'afficheurs qui redescendent |
   | 12,7-16,7 | In Europe, studies say thirty to fifty percent of used cars sold across a border. | pourquoi personne ne le voit ? | dix occasions, la barrière ; trois puis cinq en orange |
   | 17,2-19,7 | And digital is even harder to catch. Nothing moves. | alors comment savoir ? | rouleaux de travers (cerclés d'orange) contre afficheur impeccable |
   | 20,3-24,5 | So read the car instead. Oil change sticker. Service records. Pedals. | que disent-ils ? | la portière s'ouvre ; l'étiquette sous la lampe ; le carnet ; la pédale usée |
   | 25,1-27,7 | Dash says sixty. Sticker says one forty-eight. | et la mienne ? | 60214 en haut, « 148,000 » souligné en orange en bas |
   | 28,6-29,9 | Bought yours used? Go look. | (ouverte) | retour à l'afficheur, anneau en pointillés |
   Plus long passage sans question nouvelle : 4,0 s (la phrase sur l'Europe).
4. **Couleur** : orange sur le vrai kilométrage (148214, 148,000), les voitures trafiquées, le rouleau de travers, l'usure de la pédale.
5. **Changement d'état** (fenêtres de 5 s) : 0-5 l'afficheur **bascule**, le parc **se découvre**, le doigt **tape** ; 5-10
   les chiffres **montent**, **tiennent**, **redescendent**, le mur **apparaît** ; 10-15 les afficheurs **basculent en vague**, la barrière
   **se baisse**, trois voitures **s'allument** ; 15-20 deux de plus, les rouleaux **tremblent**, la portière **s'ouvre** ;
   20-25 la lampe **trouve** l'étiquette, le carnet, la pédale ; 25-30 le kilométrage **est souligné**, retour à l'afficheur.
6. **Ce qui arrête le pouce entre 0 et 1,5 s** : un doigt, un clic, de gros chiffres blancs. **Faiblesses mesurées**
   (`spectateur.py`) : image sombre à 0 s (luminance 31,7 ; film 33,0 ; buée 61) ; objet à 7 % de l'image à 0 s, 19 % à 1 s.

## Image et raccords
- Planches relues en mouvement (10 i/s sur 0-1 s et 6,8-8,8 s ; 5 i/s sur 16-24 s) et `spectateur/planche_film.jpg` : 9 coupes,
  plan médian 2,7 s, le plus long 6,9 s (l'ouverture).
- Pic (`contraste_pic.py` à `B`, « It can. », v2) : luminance ×2,15, saturation ×1,27, mouvement ×18,3 sur la médiane : 0 point
  (v1 : ×5,10 / ×2,54 / ×60,9 ; l'éclair et la secousse ont été retirés pour que le nombre se lise).
- Lecture du passage sur l'export v2 (6,25 i/s, 6,8-9,2 s) : 60 214 → 112 203 → 140 749 → 148 194 → 148 214 (trois images
  de planche, « It can. » encore à l'écran) → 143 385 → 73 065 → mur d'afficheurs.
- **Libertés de dessin (v2)** : un afficheur à sept segments réel a des chiffres de largeur égale et aucun espace de milliers ;
  le « 1 » étroit et l'espace servent la lecture. Un vrai afficheur ne « monte » pas : c'est une image du mensonge, pas un relevé.
- **Mouvement faible** (par seconde) : 3-5 s (≈ 1,8 : l'afficheur avant le très gros plan), 13-16 s (≈ 2,2 : le parc, où
  seules les voitures changent de couleur), 17-19 s (≈ 2,4 : rouleaux contre afficheur).
- **Dessins maison, sans image de constructeur** : l'afficheur (sept segments, « ODO », « mi », horloge, jauge), l'étiquette de
  vidange, le carnet, la pédale, le compteur à rouleaux. Formes réalistes, aucune marque. La règle du voyant réel (h 16:43Z)
  demande de dessiner comme le vrai : fait de mémoire, sans relevé.
- La méthode de la fraude n'est **pas montrée** (aucun outil, aucune prise) : l'image montre seulement les chiffres qui redescendent.
- Le panneau bleu au cercle d'étoiles et la barrière illustrent « sold across a border » ; les dix voitures ne sont pas une statistique
  américaine (pour les États-Unis, le film ne montre aucune proportion).
- L'étiquette dit « NEXT SERVICE DUE 06/25 · 148,000 » et le carnet 121,430 / 134,870 / 147,902 : cohérents avec 148214.

## Son (`ecoute_mix.py` sur l'export)
- v2 : 0 bloquant, 0 point à revoir ; −13,9 LUFS, crête vraie −3,8 dBTP ; LRA 1,7 LU (peu de dynamique : pince 4,1).
- Musique sous la voix ≈ −19 dB, baissée de 9 dB de plus pendant la montée et la tenue. Sons nets : la tige (0,10 s), la montée
  (tics serrés, puis un coup et un bip grave à 148 214), le rembobinage à la redescente, la preuve.
- Tous les sons sont des enregistrements Mixkit déjà en banque (liste : `episodes/en_ep92_odometer/sons.json`) ; aucune synthèse.

## Faits (relus à la source le 20/11)
- NHTSA : plus de 450 000 véhicules vendus chaque année avec un compteur faux ; numérique « even harder to detect » ; gestes.
- Parlement européen (résolution du 31/05/2018) : 5 à 12 % des ventes nationales, 30 à 50 % des ventes transfrontalières ;
  le film dit seulement la seconde fourchette, la légende donne les deux.
- **Simplification dite** : « Can't be rolled back. » est la croyance du spectateur, démentie à la phrase suivante.

## Non vérifié
- Porte des 2 s et note du moteur à scripts (`tools/moteur_scripts.py noter`) : non lancées.
- `spectateur.py` **non relancé sur la v2** : le rapport `spectateur/` décrit la v1 (ouverture 0-6,9 s inchangée, donc luminance
  et taille de l'objet à 0-1 s valables ; coupes décalées de ≈ 0,6 s après 7 s).
- Émotion et événements sonores de `spectateur.py` : module `torch` absent de cette machine ; lancé avec `--sans-emotion --sans-evenements`.
- L'oreille : Claude n'entend pas ; prononciation de « Pedals » et de « checked the » à vérifier par h.
- Lecture à l'aveugle par un autre lecteur : non faite.
