# Pitch : le bouton qui dégivre aussi tes rétroviseurs (23/11)

Demande de h, 23/11 10:47 Bruxelles : « Essaye un reel dans ce fil ». Ce pitch passe par h avant toute voix et tout film : h dit « oui rétro » ou « tue le rétro ».

## Pourquoi ce sujet
- **Geste visible** (filtre du 22/11) : tout tient dans des mains et des objets. Une moufle gratte le rétro gelé avec une carte bancaire, un doigt appuie sur un bouton, le givre fond sur le miroir.
- **Ce que le codage à l'aveugle du 23/11 dit de garder** : un objet en gros plan dès 0 s (le seul trait probable), une scène sombre éclairée par un objet (le clignotant orange, le voyant du bouton), un objet qui change sous nos yeux (le givre qui fond).
- **Le ressort du passager arrière** (h 23/11 10:49 : « la personne devait s'investir, ya le truc de ah c'est fou ») : le spectateur cherche le bouton sur le tableau de bord pendant un 3-2-1. Il croit que c'est le bouton du pare-brise ou celui du rétro, alors que c'est celui de la lunette arrière.
- **Saison** : c'est le geste de la semaine (givre du matin) et le réflexe est le mauvais geste (gratter à la carte). C'est le ressort de la période pince.

## Étape 1, le sujet
**« Le bouton de la lunette arrière dégivre aussi tes rétroviseurs. »**
- Sources (manuels constructeurs, lus le 23/11) :
  - Honda (« Rear Defogger/Heated Door Mirror Button… defog the rear window and mirrors », arrêt automatique après 10-30 min, sauf sous 0 °C) ;
  - Kia (« When operating the rear windshield defogging function, the outside mirror defogging function also operates », environ 20 min) ;
  - Mazda CX-30 (« The mirror defoggers operate in conjunction with the rear window defogger ») ;
  - Lexus RX300 (environ 15 min, « keep your hands off » le miroir chaud).
- Limite à dire : seulement sur les voitures à rétroviseurs chauffants (« if equipped »), ce qui est courant mais pas universel. Le film le dit en une phrase ; le sujet n'affirme rien d'autre.
- Enjeu : 7 h du matin, en retard, un côté aveugle en partant. Petit enjeu (argent, corps) : c'est la faiblesse du sujet.
- Test « je montrerais mon téléphone pour ça ? » : oui à 50 % (Claude). Ce qui ferait baisser : beaucoup le savent déjà (commentaires « tout le monde sait ça »).

## Étape 2, le moment
Nuit de gel devant chez elle. Elle gratte le rétroviseur avec sa carte bancaire, la moufle raide, le souffle visible. Dans la bande qu'elle vient de gratter, on voit son propre visage plissé par le froid. Le clignotant orange du rétro pulse (la voiture vient d'être déverrouillée).
Image d'ouverture : `/mnt/project-files/pitchs/retro_degivrage/ouverture.png`. Les trois images clés : `/mnt/project-files/pitchs/retro_degivrage/trois_images_cles.jpg` (source `essais/retro_degivrage/cles.html`).

## Première phrase
« Minus ten. Late for work. And I'm scraping my mirror with a credit card. »
Puis : « My car had a button for this the whole time. Find it. » 3-2-1 sur le tableau de bord, et le doigt va à la lunette arrière.

## Test à l'aveugle des trois images (`tools/lisibilite_aveugle.py`, 2 passes, juges Gemini légers)
- Image 1 (elle gratte le rétro à la carte) : comprise 3 fois sur 3 (« someone is using a card to scrape ice off a car side mirror, outside, at night »).
- Image 2 (le doigt sur le bouton de clim) : comprise 3 fois sur 3. Le juge ne reconnaît pas l'icône de la lunette arrière : c'est voulu pour le 3-2-1, la voix la nomme.
- Image 3 (le givre fond depuis le centre, elle est surprise) : 1 fois sur 2 pour la version finale (lue « femme surprise dans un rétro givré », la chaleur pas toujours vue) ; les deux versions précédentes ont échoué. Cause : la fonte est un processus, qu'une image fixe montre mal ; dans le film, elle sera animée (le givre recule, l'eau coule, la résistance orange rougeoit). C'est le point à surveiller à l'animatic. Verdicts : `essais/retro_degivrage/aveugle.json`.

## Suite prévue si h dit oui (sans retour vers h avant le film)
3. Croyance : « I thought that button was just for the back window. »
4. Preuve : la coupe du rétro, avec la résistance chauffante collée derrière le verre qui rougeoie (gros plan, lumière orange).
5. Résultat : le givre recule depuis le centre et elle se voit apparaître dans le miroir. La carte reste dans la poche. Coupe.
6. Peau : ce trottoir de nuit, le clignotant et le voyant comme seules lumières chaudes, l'orange seulement sur le bouton et la résistance. Raccords notés « continu » ou « coupe » (critère du 23/11) : continu du rétro vers la coupe ; coupe franche vers le tableau de bord, puis retour.
Série : WHAT YOUR CAR HIDES #2, voix Kore, verrou R01-R25, comparaison à 2-3 gagnants avant montage.

## Pronostic calibré
Vues IG à H+24 : médiane attendue ≈ 4 500. P(> 10 k) = 25 %. Le 3-2-1 a porté le passager arrière (10,2 k, 5,8 ‰ à H+16) ; le sujet est plus connu et l'enjeu plus petit.
