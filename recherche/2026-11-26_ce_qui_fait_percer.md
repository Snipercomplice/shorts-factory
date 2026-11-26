# Ce qui fait percer nos Reels : 25 vidéos revues image par image (26/11/2026)

Demande de h (26/11 08:34 Bruxelles, après les Reels essuie-glaces et clé/vitres jugés « brouillon, je comprends rien ») : « reprends nos réels gagnants TOUS avec les autres, analyse les ».

Méthode : les fichiers vidéo publiés (chemin dans `episodes/<id>/statut.json`), 16 images par film (0 ; 0,5 ; 1 ; 2 ; 3 ; 4,5 ; 6 ; 8 ; 10 ; 12,5 ; 15 ; 18 ; 21 ; 24 ; 27 s ; fin), plus le texte de la voix (`script.json`). 10 gagnants (> 15 k vues), 8 ratés, 7 vus mais peu partagés, et le Reel clé/vitres tué. Chiffres : dernier relevé Instagram de `mesures/stats_reels.csv` (26/11 matin).
Planches : `/mnt/project-files/analyses/2026-11-26_planche_premiere_image.jpg` (première image des 25) et `/mnt/project-files/analyses/2026-11-26_planches_16_images/`.
Limite : codage par Claude, qui connaissait les chiffres (pas à l'aveugle). Les ratés récents (20 ou 30, voyant bleu, un seul rétro) n'ont que 12 à 20 h.

## Le constat en cinq lignes

1. **À 0 s, le gagnant te montre toi, à ta place, au moment où ça va mal.** Pare-brise embué vu du siège, clé qui ne tourne pas, « KEY NOT DETECTED », gant qui gratte le rétro avec une carte, pédale au plancher à 50 mph, passager sans ceinture dans le rétro intérieur, pince noire au-dessus de la borne −, voiture qui fume dans le garage ouvert. 9 gagnants sur 10 (exception : compteur, 18 k, peu partagé). Les ratés récents ouvrent sur une scène **calme où rien ne cloche** (route sombre, rétro normal, rue vue d'en haut, trois volants empilés) et posent une question : le spectateur n'a rien à reconnaître.
2. **Une image = un objet, en grand.** Aucun gagnant ne coupe l'écran en deux. Les 4 ratés récents comparent côte à côte des petites choses : deux voies et deux petites voitures (20 ou 30), deux rétros (un seul rétro), trois volants empilés (main à midi), une grille de 100 voitures (voyant bleu). Clé/vitres : la voiture minuscule au loin. C'est le « je comprends rien ».
3. **Le « devine » ne marche que si la réponse est dans l'image du problème.** Passager arrière et rétro dégivrage : le 3-2-1 tombe sur une scène où le danger ou le geste faux se voit déjà. Utilisé comme ouverture sur une scène calme : 4 ratés d'affilée (5,3 k ; 2,3 k ; 2,0 k ; 3,2 k).
4. **Les partages (≥ 5 ‰) viennent du geste faux de la semaine qu'un proche fait, corrigé avec ce qu'on a déjà, et qu'on voit réussir dans le même cadre.** Gratter le rétro (17 ‰), clé morte (21 ‰), chauffer au garage (11 ‰), ceinture arrière (12 ‰), buée (5,6 ‰), pince (5,1 ‰). Les urgences rares (pédale dure, second frein, boîte noire, bloqué sur P) font parfois des vues, presque jamais des envois (0,2 à 3,6 ‰).
5. **Le mécanisme caché ne tue pas en lui-même ; partir de lui, ou quitter la situation, tue.** Volant v2 passe 12 s dans la coupe de la goupille, buée sur la bobine de clim, clé morte sur la puce : ils reviennent ensuite à la main et à la commande. Preuve la plus propre : **volant v1 et v2, même sujet, même première image** ; v1 sort à 2 s vers des ratons devant un garage en plein jour et donne des conseils (2,4 k) ; v2 reste sur la clé et le volant avec une jauge « pressure on the pin » (80 k).

Prémisse corrigée : le fil essuie-glaces a conclu « mécanisme caché = échec ». Les gagnants en montrent souvent un. Ce qui manquait à l'essuie-glaces et à clé/vitres, c'est le point 1 (aucun problème lisible à ta place à 0 s) et le point 2 (le moment fort minuscule au loin).

## Ce qu'on change dans la fabrication

1. **Test de l'image 0 au pitch** : montrer cette seule image à un juge à l'aveugle avec une seule question : « Où es-tu, et qu'est-ce qui ne va pas ? ». Il doit répondre en substance « au volant (ou la main sur X), et X ne marche pas / je fais X ». Sinon : on change de sujet, on ne retouche pas l'image.
2. **Interdit à l'écran** : écran partagé, panneaux empilés, grille, comparaison côte à côte, objet clé plus petit qu'un tiers de l'image. Une comparaison se fait dans le temps, dans le même cadre (avant, puis après).
3. **Pas de « devine » en ouverture.** Un 3-2-1 seulement sur une image où le problème se voit déjà.
4. **Tri du sujet** : « qui je vois faire ce geste cette semaine ? ». S'il n'y a pas de proche nommable, ne pas attendre de partages (urgence rare = au mieux des vues).
5. **Dernière image = même cadre que l'ouverture, problème réglé** (le rétro qui se dégage, le pare-brise qui s'éclaircit, la voiture qui démarre).
6. **Avant d'envoyer à h : regarder le film entier une fois, muet, au format téléphone.** Si je ne peux pas raconter l'histoire sans le son, il ne part pas. Les tests image par image et la relecture séparée sont passés sur clé/vitres (3/3, 0 grave) et h n'a rien compris : ils ne remplacent pas ce visionnage.

Confiance : moyenne (≈ 60 %). 10 gagnants ; 6 d'entre eux sortent de la même période (14-16/11), ce qui confond l'époque ; mais passager (22/11) et rétro dégivrage (23/11) montrent que le compte distribue encore quand les points 1 à 4 sont tenus. Ce qui me ferait changer d'avis : un Reel qui tient les six points et fait < 3 k à H+24, ou un raté récent qui les tenait.

## Ce que ça fait du codage aveugle du 23/11 (PR #591)

- « Gros plan d'objet à 0 s » tient mais ne suffit pas : jauge d'huile (gros plan, 3,2 k) et un seul rétro (gros plan, 2,0 k) l'ont. Ce qui compte est l'objet **dans un état anormal ou mal utilisé**, vu de ta place.
- « Lumière d'objet dans une scène sombre » : présent dans les gagnants comme dans les ratés récents (tous nos films sont nocturnes depuis le 17/11) ; ne sépare plus rien.
- « Main à 0,3 s » réfuté : confirmé (voyant bleu, main à midi ont des mains).

## Les 25 films, première image et ce qui s'y passe

| Film | Vues · partages | 0 s : que voit-on ? | Problème à ta place à 0 s | Un objet en grand | Geste de la semaine |
|---|---|---|---|---|---|
| pince (ép. 44) | 158 k · 5,1 ‰ | pince noire au-dessus de la borne −, étincelle | oui | oui | oui |
| garage (46) | 103 k · 11 ‰ | voiture qui fume dans le garage ouvert | oui (vu de dehors) | oui | oui |
| volant v2 (78) | 80 k · 2,2 ‰ | clé sur LOCK qui ne tourne pas, volant | oui | oui | moyen |
| clé morte (41) | 64 k · 21 ‰ | tableau de bord, START, « KEY NOT DETECTED » | oui | oui | oui |
| buée (87) | 63 k · 5,6 ‰ | pare-brise embué vu du siège | oui | oui | oui |
| rétro dégivrage (101) | 51 k · 17 ‰ | gant qui gratte le rétro avec une carte | oui (geste faux) | oui | oui |
| second frein (67) | 37 k · 3,6 ‰ | compteur 50 mph, pédale au plancher | oui | oui | non (urgence) |
| compteur (92) | 18 k · 2,6 ‰ | odomètre d'une occasion | non | oui | non |
| flocon (89) | 17 k · 2,5 ‰ | flocon allumé au tableau de bord, route de nuit | oui | oui | moyen |
| passager arrière (96) | 15 k · 12 ‰ | rétro intérieur, passager sans ceinture, 3-2-1 | oui | oui | oui |
| 20 ou 30 (103) | 5,3 k · 0,3 ‰ | rue vue d'en haut, enfant au ballon ; puis deux voies côte à côte | non (vue du ciel) | non | non |
| voyant bleu (104) | 2,3 k · 0 ‰ | route sombre calme, deux petits pictos ; puis grille de 100 voitures | non | non | non |
| un seul rétro (105) | 2,0 k · 1,3 ‰ | rétro normal avec sa phrase ; puis deux rétros empilés | non | non | non |
| main à midi (102) | 3,2 k · 1,7 ‰ | trois volants empilés, mains contour bleu | non | non | moyen |
| bloqué sur P (81) | 4,7 k · 0,2 ‰ | titre « STUCK IN PARK? », rue de maisons de jour | non | non | non |
| jauge d'huile (86) | 3,2 k · 0 ‰ | jauge en gros plan | faible | oui | non |
| clé partie (93) | 4,6 k · 1,7 ‰ | sœur de dos à l'aéroport | non | non | non |
| volant v1 (43) | 2,4 k · 2,4 ‰ | volant et clé, puis ratons devant un garage dès 2 s | oui puis quitté | non | moyen |
| clé/vitres (tué) | — | pluie sur le volant, vitre baissée illisible ; voiture minuscule au loin | non lisible | non | non |
| pédale dure (53) | 16 k · 0,7 ‰ | pédale enfoncée | oui | oui | non (urgence) |
| essuie gelés (54) | 12 k · 0,3 ‰ | pare-brise givré | oui | oui | oui, mais « ne fais pas » sans c'est fou |
| air recyclé (76) | 5,9 k · 5,2 ‰ | route, yeux qui se ferment | moyen | non | oui |
| 2e radiateur (71) | 3,8 k · 1,2 ‰ | aiguille de température au rouge | oui | oui | non (urgence) |
| régler rétros (75) | 2,2 k · 0 ‰ | rétro vide | faible | oui | oui |
| boîte noire (91) | 5,2 k · 2,3 ‰ | choc arrière vu du siège | oui | oui | non (rare) |

Lecture du tableau : « problème à ta place à 0 s » ouvre les vues (presque tous les films > 10 k l'ont, sauf compteur) ; il ne suffit pas (2e radiateur, boîte noire, jauge). Les partages demandent en plus le geste de la semaine **et** une correction qu'on voit réussir (essuie gelés a le geste mais seulement un « ne fais pas »).
