# Les oreilles de Claude : ce que le contrôle son détecte, et ce qu'il ne détecte pas (16/11/2026)

Demande de h (16/11 20:10 Bruxelles) : « tu codes et mets le son à l'aveugle… il faut corriger ce problème avec un skill ».
Point de départ : l'impact de la neige à 12 s jugé « plat ». Livrable : `tools/ecoute_mix.py` (réécrit) + section
« Contrôle son et temps forts » obligatoire dans le skill `film-canvas`.

## 1. Le problème, décomposé

Claude ne reçoit aucun son. Il pose chaque bruitage par un instant et un gain en dB dans `son.py`, puis ne vérifie que la
sonie globale (−14 LUFS) et la crête. Trois choses échappent à ce réglage :
1. **Ce que le fichier joue réellement à l'instant posé** : un enregistrement Mixkit a sa propre attaque, souvent 50 à
   150 ms après le début du fichier, et une enveloppe molle ou sèche.
2. **Ce que le haut-parleur restitue** : un smartphone ne joue presque rien sous ≈ 200-300 Hz. Un « whump » grave est
   puissant au casque et disparaît au téléphone.
3. **Le rapport entre les couches** : voix contre fond, silence réel avant un choc, une fois tout mixé et exporté.

## 2. Ce que fait l'outil (sans réseau ; numpy + ffmpeg)

| Mesure | Méthode | Vérifiée comment |
|---|---|---|
| Sonie, crête vraie, LRA, écrêtage | ffmpeg `ebur128=peak=true` | outil standard |
| Bande téléphone | passe-haut 4e ordre 350 Hz + passe-bas 14 kHz (ordre de grandeur d'un haut-parleur de smartphone ; confiance moyenne sur la fréquence exacte, forte sur « presque rien sous 200 Hz ») | — |
| Attaques, synchro son/image | flux spectral 300 Hz-12 kHz, trames de 10 ms ; écart à l'événement de la timeline ; seuils ITU-R BT.1359 (45 ms d'avance, 125 ms de retard), une image pour un choc | 5 chocs synthétiques posés dans le mix réel de la neige : 0 ms d'erreur quand l'attaque est isolée ; deux attaques à < 30 ms se confondent |
| Chocs | dans la bande téléphone : pic, contraste sur les 0,4 s d'avant, part d'énergie > 300 Hz, temps d'attaque, collage au plafond du limiteur ; + `tools/mesure_impact.py` (fil émotions, point 10 de film-canvas) affiché | calibré sur pince (aimée) contre whump (plat), voir § 3 |
| Voix contre fond | la voix seule (`voix_montee.wav`) est recalée dans l'export (corrélation), gain local par fenêtres de 1 s, puis soustraite ; reste = musique + ambiances + bruitages | contre les pistes séparées que `son.py` de la neige fabrique : écart médian 0,4 dB, max 2,7 dB sur une seconde ; « fond sous la voix » −17,5 dB estimé contre −18,1 vrai |
| Silences | niveau de la plage contre niveau médian du film | — |
| Carte | spectrogramme en fréquences log avec la ligne 300 Hz, niveau plein et téléphone, voix et fond, attaques, événements, zoom de 3 s par choc ; Claude la lit avec Read | lue sur les deux films : le whump se voit (énergie seulement sous la ligne) |
| Gemini (option) | questions fermées par temps fort en JSON, 2 passes pour la stabilité ; A/B contre un choc aimé | § 4 |

## 3. Résultats sur les deux films

Chocs, mesurés dans la bande téléphone :

| Choc | Attaque | Énergie > 300 Hz | Contraste sur les 0,4 s d'avant | Sur la voix | Avis de h |
|---|---|---|---|---|---|
| Pince, 4e pince 8,15 s | 40 ms | 74 % | +13,8 dB | +5,7 dB | aimé (150 k vues) |
| Pince, étincelle dans le gaz 16,35 s | 10 ms | 91 % | +10,3 dB | +1,0 dB | aimé |
| Pince, pose sur le métal 24,68 s | 20 ms | 86 % | +15,9 dB | +3,6 dB | aimé |
| Neige, whump 12,32 s (export 19:09) | 110 ms, **aucune attaque détectable** | **43 %** | +24,4 dB | +0,6 dB | **« nul, plat »** |
| Neige, plaque sur le pare-brise 23,74 s | 30 ms | 88 % | +10,6 dB | +4,6 dB | — |
| Neige, chute du toit 25,73 s | 80 ms, aucune attaque détectable | 67 % | +20,7 dB | +4,1 dB | — |

Ce qui sépare le choc plat des chocs aimés : **l'attaque** et **la part jouée par un téléphone**. Ce qui ne les sépare
pas : le contraste (le whump a le meilleur), la force par rapport à la voix, et les critères transposés du jeu vidéo
(« impact ≥ voix + 3 dB », « creux ≥ 15 dB », « grave ≥ 2 × la voix ») : la pince les ratait aussi. Le fil émotions a
retiré le critère « grave » de `mesure_impact.py` après ce calibrage (il poussait dans le mauvais sens pour le téléphone).

Autres points trouvés sur la neige (export de 19:09) : brosses 2 à 4 et ✓ en avance de 47 à 117 ms (posées à −0,05 s
dans `son.py`, plus l'attaque propre de l'enregistrement) ; 2e freinage en retard de 130 ms ; le « silence » avant le
whump n'est que 12,6 dB sous le niveau médian du film. Fond : −17,5 dB sous la voix, −12,4 dans les respirations,
conforme à la consigne de h. Bilan : 11 points À REVOIR, 0 bloquant. Pince : 2 points (l'étincelle 40 ms après l'image ;
le démarreur à 26 s couvre en partie la dernière phrase).

Hypothèse vérifiée en chemin et écartée : la chaîne d'export (`alimiter` + `loudnorm` en une passe, puis le second
`loudnorm` de `export.sh`) n'écrase pas les chocs : contraste du whump 26,0 dB avant, 26,1 dB après.

## 4. Gemini : utile en A/B, pas en absolu

Neige, 2 passes de questions fermées (≈ 10,5 k tokens avec l'A/B) :
- Sur les questions qui comptent (« le whump est-il plus fort que la voix ? percutant ? »), les deux passes se
  contredisent (plus faible / plus fort ; moyen / oui) sur un mix identique. Stable : « silence avant ressenti : non »,
  conforme à la mesure.
- En absolu, Gemini n'a pas trouvé le défaut : son « moment le plus plat » est 35 s, pas le whump.
- En **A/B contre l'étincelle de la pince**, il classe le whump « moins » percutant, « attaque étouffée, manque de
  claquant », ce que dit la mesure. Les brosses et le freinage « bien moins », mais ce ne sont pas des chocs.
- Pince : non écoutée. Le quota gratuit était épuisé au 2e lot : **20 requêtes par jour et par modèle** pour
  `gemini-3.5-flash` (servi comme gemini-3.6-flash), partagées avec la lecture aveugle et les juges du projet ; retour
  vers 9 h le lendemain. La calibration de Gemini sur un film aimé reste à faire : `--gemini --passes 2` sur la pince.

Règle qui en sort : Gemini en A/B contre un choc aimé seulement, en indice ; jamais une réponse isolée.

## 5. Ce que l'outil ne détecte pas

- Si un son est **beau**, juste pour l'histoire, **reconnaissable** comme ce qu'il représente, ou enfantin.
- Si la musique va avec l'émotion ; si le rythme du montage son est bon.
- Un choc juste mais **mal choisi** (le bon instant, la bonne attaque, mais un bruit de sable pour de la neige).
- Les seuils À REVOIR viennent de 1 choc plat contre 3 aimés : ils sont **provisoires**, calés sur les cas mêmes qu'ils
  jugent (risque de sur-ajustement). Chaque nouvel avis de h sur un son (« plat », « parfait ») sert de test : relancer
  l'outil sur ce film, noter dans `lecons_archive.md` s'il était d'accord. Un seuil qui se trompe deux fois se corrige.
- La séparation voix/fond suppose la voix seule disponible (`voix_montee.wav`) et non retouchée dans le mix (ni EQ ni
  compression propre) ; sinon, seule la mesure globale vaut.

## 6. Ce qui change dans la façon de travailler

`film-canvas`, Phase 4, point 7 et nouvelle section « Contrôle son et temps forts » : l'outil passe sur l'export avant
tout envoi à h ; la carte est lue ; chaque point À REVOIR est corrigé ou expliqué dans `CONTROLE.md` ; condition de fin
ajoutée. Cartes : `/mnt/project-files/recherche/oreilles_2026-11-16/`.
