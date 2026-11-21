# Contrôle · la clé partie avec elle (en_ep93_keygone) · 21/11/2026

Export contrôlé : `/mnt/project-files/videos/cle_partie/ClePartie_Instagram.mp4` (1080×1920, 30 i/s, 28,5 s). Reel demandé par h
(20/11 23:51Z : « crée un reel directement avec ce qu'on a appris, fais tout toi-même ») ; pitch
`editorial/selection/2026-11-21_cle_partie.md`, non soumis avant le dessin sur cette consigne. **État : non programmé, attend le
pronostic, l'heure et le feu vert de h.**
Chaîne : `episodes/en_ep93_keygone/script.json` → voix (1 requête Gemini TTS, Kore, lue mot pour mot en 26,9 s) →
`voix/montage.py` (13 phrases, tempo 1,0) → `reperes.js` → `film.html` (rendu_html.mjs, timeline.json) → `son.py` → `tools/export.sh`.
Couverture : `episodes/en_ep93_keygone/images/couverture.jpg` (« SHE LEFT WITH / MY CAR KEY », image à 3,35 s sans sous-titre).

## Prise 2 de la voix (21/11 11:40 Bruxelles), sur la remarque de h « la réaction est un peu robotique »
- Cause : la direction de la prise 1 demandait un ton pince-sans-rire et plat au moment où elle découvre que la clé est partie, et le texte n'y mettait aucune réaction.
- Changé : direction de jeu phrase par phrase (incrédule, insouciante, grimace sur « switched it off », panique) ; quatre mots ajoutés quand la voiture refuse : « No. No, no, no. » (76 mots) ; à l'image elle martèle trois fois le bouton, trois petits clics.
- Export : 29,0 s (prise 1 : 28,5 s), tempo 1,05, pic à 20,0 s. Son : −14,2 LUFS, crête −3,9 dBTP, 0 bloquant, 0 point à revoir.
- Mesure : l'étendue de hauteur de la voix passe de 13,2 à 15,5 demi-tons (5e-95e centile). **Cela ne dit pas si elle sonne juste : à l'oreille de h.**
- Les secondes des tableaux ci-dessous datent de la prise 1 ; à partir de 4 s tout glisse de 0 à +0,6 s. Prise 1 gardée : `videos/cle_partie/ClePartie_v1_Instagram.mp4`.

## Ce que le film applique (rapport du 21/11, § 5)
| Manque relevé | Dans l'export |
|---|---|
| La personne : une situation à deux dès 0 s | 0,10 s : la portière passager claque ; la sœur, de dos, valise et sac, marche vers l'aérogare ; la clé orange luit dans le sac |
| L'urgence : le spectateur en avance | Il voit la clé partir dès 0,3 s ; le point orange recule dans le rétroviseur (8-13 s) ; l'avion passe dans le pare-brise à 15 s, deux secondes avant « switched it off » |
| La phrase à retaper | « My key was at thirty thousand feet. » (19,9-22,0 s), sur le seul plan lumineux du film |
| Conclusion non dite | Aucun carton ; le geste est dit une fois ; « vérifie qui a la clé » n'est jamais prononcé |
| Rien n'est demandé | Aucune consigne d'envoi, ni voix, ni texte, ni légende |

## Voix
- 72 mots, voix 27,7 s, film 28,5 s. Lue mot pour mot (faster-whisper small.en, vérifié par `montage.py` ; il écrit « 30,000 »).
- À 2 s on a entendu « I dropped my sister at the airport. » (premier mot à 0,30 s, après la portière seule).
- Fins de phrase mesurées : descendantes comme demandé, sauf « My key was at thirty thousand feet. » qui finit légèrement
  montante (+2,0) alors que la direction demandait un ton plat : **à l'oreille de h**.

## Contrôle d'assemblage (h 20/11 13:31Z)
1. **À 0,3 s, à la place du spectateur** : vu du siège du conducteur, la portière vient de claquer, la sœur s'éloigne avec la clé.
   Problème en cours, décision ouverte (rouler ou non). **Limite : aucune main dans un geste** ; l'ouverture montre une personne
   de dos et un objet qui luit, pas un objet en gros plan sous une main (5 de nos 9 gagnants ont la main dans le geste).
2. **Une scène, pas des couches** : un lieu (l'habitacle ; la caméra tourne la tête entre la portière et le combiné, sans coupe)
   et le ciel au pic ; 2 coupes en tout (19,7 s et 22,8 s). Aucun plan hors de la situation avant 19,7 s.
   **Dépassement** : l'afficheur (message ou vitesse), le libellé du bouton START et le sous-titre sont à l'écran ensemble de
   5 à 9 s et de 23 à 27 s, soit 3 éléments de texte au lieu de 2 ; à 12-13 s, étiquette du manuel + bouton + sous-titre.
   Gardé : le bouton et l'afficheur sont dessinés comme les vrais (h 20/11) ; à refaire si h le juge chargé.
3. **Balayage H+1 ≤ 24 %** et **audition ≥ 1 000 comptes à H+3** : à lire après une sortie.

## Six questions (film-canvas, point 10)
1. **Sans le son, à 2 s** : une femme s'éloigne d'une voiture vers une aérogare, une clé de voiture luit dans son sac.
2. **Destinataire, sans consigne** : la personne qu'on dépose ou qui nous dépose. Non vérifiable avant sortie.
3. **Questions en chaîne** :
   | s | phrase | pensée visée | à l'image |
   |---|---|---|---|
   | 0,3-1,9 | I dropped my sister at the airport. | et alors ? | la portière claque, elle s'éloigne, la clé luit |
   | 2,4-4,2 | My car key was in her bag. | la voiture va faire quoi ? | la caméra va chercher le sac |
   | 4,7-6,5 | The car beeped. Five seconds. | elle va réagir ? | message ambre, la barre des cinq secondes se vide |
   | 7,2-9,5 | Then nothing. So I kept driving. | elle roule sans clé ?! | le message s'efface, la vitesse monte, le point orange recule dans le rétroviseur |
   | 10,2-14,2 | Because a push-button car only needs the key to start. Not to drive. | donc quand ça coince ? | le bouton appelle une clé absente ; étiquette du manuel ; la route continue |
   | 14,9-18,2 | An hour later, I stopped for gas. And switched it off. | non, coupe pas ! | l'avion passe, la station, le doigt appuie, tout s'éteint |
   | 18,2-19,7 | (silence) | elle redémarre ? | deuxième appui : « Key not detected », trois bips |
   | 19,9-22,0 | My key was at thirty thousand feet. | (le rire, la chute) | le ciel, l'avion, le sac, la clé |
   | 23,1-27,7 | If that beep ever follows a closing door: don't turn it off. Drive to your spare. | (fermée : le geste) | le doigt s'arrête avant le bouton ; la route, la maison, le double |
   Plus long passage sans pensée nouvelle : 4,0 s (la phrase du mécanisme).
4. **Couleur** : orange sur la clé seulement (sac, rétroviseur, avion, crochet), sur l'anneau du bouton au mot « start » et sur les
   mots clés des sous-titres. Le message de l'afficheur est ambre, comme un vrai voyant.
5. **Changement d'état** (fenêtres de 5 s) : 0-5 la portière **claque**, elle **s'éloigne**, le message **s'allume** ; 5-10 la barre
   **se vide**, le message **s'éteint**, la vitesse **monte**, l'aérogare **recule** ; 10-15 le bouton **appelle**, la clé fantôme
   **s'en va**, l'avion **passe** ; 15-20 la voiture **s'arrête**, le doigt **coupe**, tout **s'éteint**, l'écran **refuse** ;
   20-25 l'avion **entre**, le sac **apparaît**, la portière **reclaque** ; 25-28,5 le doigt **s'arrête**, la voiture **repart**,
   la maison **approche**. Écart assumé : le pic tombe à 69 % de la durée (T4 demande 82-88 %), parce que le geste vient après.
6. **Durée** : 28,5 s pour une cible de 24-27 s (écart : 1,5 s de silence voulu avant le pic).

## Image et raccords
- Planches relues : `spectateur/planche_0-3s.jpg` (5 i/s) et `spectateur/planche_film.jpg` (1 i/s). Luminance à 0 s : 68,9
  (film 45,6 ; boîte noire 35) ; objet détaché du fond : 27 % de l'image à 0 s, 38 % à 2 s.
- Pic (`contraste_pic.py` à 19,71 s) : luminance ×3,39 sur la médiane, saturation ×3,08, **mouvement ×12,6 (repère ≥ ×15 : à revoir)**.
  Gardé : le plan change en entier par une coupe franche du noir au ciel éclairé par la lune, et l'avion traverse l'image en 0,45 s.
- Défaut connu : entre 0,0 et 0,1 s la portière ouverte est un simple décalage du panneau (3 images).
- Le doigt qui s'arrête (25,9 s) est en bas à droite de l'image, petit ; lisible sur la planche, à vérifier en mouvement par h.

## Son (`ecoute_mix.py` sur l'export) : 0 bloquant, 5 points à revoir
- Sonie −14,0 LUFS, crête vraie −3,9 dBTP, aucun écrêtage. Les 8 sons calés tombent sur leur image (écart 0 ms).
- Silence voulu 18,20-18,75 s : 21,8 dB sous le niveau médian (le moteur coupé s'entend).
- À revoir, gardés : portière (attaque 90 ms) et refus (80 ms) mesurés « mous » : la portière est un claquement feutré de voiture,
  le refus est fait de trois bips ; « fond proche de la voix » à 4 s, 18 s et 20 s : ce sont les bips, le refus et le passage au
  ciel, placés dans des trous de voix.
- Tous les sons viennent de la banque du projet (Mixkit, `episodes/en_ep93_keygone/sons.json`) ; musique « Vastness » à −19,6 dB
  sous la voix, absente du creux.

## Non vérifié
- La fluidité en lecture continue, le naturel de la voix, la justesse des sons : **à l'œil et à l'oreille de h**.
- Le module d'émotion de `spectateur.py` n'a pas tourné (torch absent du conteneur) : éveil non mesuré.
- Lecture à l'aveugle par un juge : non faite.
- Le carillon de 5 s et l'alerte qui s'éteint en roulant sont ceux du manuel Kia cité ; d'autres marques diffèrent (dit en légende).
