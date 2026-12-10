# Planche des images clés : les phares ternis (`en_ep144_cloudylights`), 10/12/2026

« ok ép. » de h : 10/12 à 11:38 Bruxelles. **Deuxième planche** : la première a été jugée par un fil séparé le 10/12 vers 12:17,
R24 « en dessous », R25 « compris » (`verdict_images_planche1.json`, `verdict_images_planche1_notes.md`). Celle-ci a été jugée
par le même fil séparé, verdict reçu le 10/12 à 12:36 Bruxelles : **R24 « au niveau », R25 « compris »** (`verdict_images.json`,
`verdict_images_notes.md`, liés à `images_cles.jpg` du commit 9310011, SHA-256 44f6bdcd…). Elle attend « ok planche » de h.
Rien d'autre n'est animé : entre les trois images, le film n'existe pas encore. Aucun rendu final avant « ok planche ».

Fichiers : `images_cles.jpg` (les trois images au-dessus de deux gagnants, la pince et la clé morte), `cles/1_ouverture.jpg`,
`cles/2_erreur.jpg`, `cles/3_reponse.jpg`, toutes sorties de `film.html` :
`node tools/rendu_html.mjs essais/cloudylights/film.html /tmp/x.mp4 --frames 0.8,8.8,21.8 --out <dossier>`, puis
`python3 tools/planche_cles.py essais/cloudylights cles/1_ouverture.jpg cles/2_erreur.jpg cles/3_reponse.jpg --gagnant "la pince=<pince.mp4>@0.5,14,24" --gagnant "la clé morte=<cle_morte.mp4>@0.5,6,18"`
(films des gagnants : `/mnt/project-files/relectures/en_ep143_wheelshake/gagnants/`).

## Ce que le premier verdict a fait changer
| Défaut relevé par le fil séparé | Ce qui est changé |
|---|---|
| 1. Images 1 et 2 : même cadre, même lumière, aucun changement d'état | L'image 2 est un autre cadre du même lieu : la voiture de face, de près, ses deux optiques jaunes ; le raton tient la boîte des ampoules neuves. Le raton n'entre plus dans le plan A |
| 2. Image 3 : les deux phares n'ont pas le même dessin | Un seul dessin d'intérieur (`interieur()` : deux bols chromés, l'ampoule dans le grand) derrière les deux optiques ; derrière le plastique jauni il est flou, derrière le neuf il est net |
| 3. Image 3 : le raton cache le sol, la nappe est un rectangle | Le raton est dans le coin bas droit, côté sombre ; la nappe est un éventail dégradé où le bitume se lit ; les deux sols se voient côte à côte |
| 4. Image 2 : bras qui sort du torse, corps coupé par le capot | Le raton est devant la voiture, de face, les deux bras tiennent la boîte |
| 5. Image 1 : trop de lumière au sol | La flaque est courte et meurt avant la boîte |
| 6. Même expression en 2 et 3 | Image 2 : tête penchée, bouche qui descend (`mouth: 'frown'`, ajouté à `tools/univers_canvas.js`), regard sur la boîte. Image 3 : regard vers le spectateur, un sourcil levé |

## Phrase vers image
Les secondes sont provisoires : elles se recalent sur la voix (aucune prise enregistrée).

| Phrase | Vers | Plan | Ce qu'on voit | Ce qui change d'état |
|---|---|---|---|---|
| 1. I just put in brand-new bulbs, and my headlights are still this dim. | 0 à 4,5 s | A, gros plan | **Image clé 1.** Le phare, la nuit, au ras du sol : le plastique jaune s'allume comme une lanterne, l'ampoule est une tache floue derrière, la lueur meurt devant le bouclier. Par terre, la boîte des ampoules neuves et l'ancienne, noircie. Texte « NEW BULBS. STILL DIM. » jusqu'à 4 s | le phare s'allume, et rien n'arrive au sol |
| 2. I always figured dim headlights meant worn-out bulbs, so I bought the good ones. | 4,7 à 9,4 s | de face, de près | **Image clé 2 (l'erreur).** La voiture de face, deux optiques jaunes, deux flaques qui meurent à un mètre. Le raton se redresse devant, la boîte dans les pattes ; vers 8,2 s son visage tombe | le cadre ; le raton entre avec la boîte ; son visage |
| 3. Then I found a Triple-A lab test: new bulbs behind old plastic headlights, yellowed by the sun. | 9,4 à 17,5 s (relance 1) | de face, la caméra recule | Le raton pose la boîte, s'écarte ; l'optique de gauche est remplacée par la même, neuve (l'essai d'AAA compare l'optique d'occasion à l'optique d'origine neuve, ampoules neuves partout) | la caméra recule ; une optique devient claire |
| 4. So how much light do you think still reached the road? | 17,5 à 20,5 s (relance 2), pause jusqu'à 20,9 s | de face, large | Tout est éteint. Le raton, dans le coin, regarde le spectateur, penche la tête | le regard ; le noir avant la réponse |
| 5. Only about a fifth. | 20,9 à 22,5 s (payoff) | de face, large | **Image clé 3 (la réponse).** Le contact : à gauche la nappe blanche jusqu'à la caméra, à droite la lueur jaune et une flaque courte. Le raton regarde le spectateur | les deux phares s'allument, pas pareil |
| 6. The plastic ate the rest, so if the bulb looks blurry through it, replace the headlight, not the bulb, because | 22,5 à 28 s (ouverture de la boucle) | de face puis A | On revient sur l'optique jaunie, de près : l'ampoule est une tache floue derrière le voile. Fin sur le cadre de l'image 1 : la boucle repart | la caméra revient à l'image d'ouverture |

Les juges texte ont demandé deux fois que le chiffre tombe sur une comparaison directe (même ampoule, optique jaunie contre
optique neuve) : c'est l'image 3.

## Ce que le fil qui fabrique en dit (avant le verdict séparé)
- Niveau : décor, lumière et matière tiennent à côté de la pince et de la clé morte ; la scène n'est éclairée que par les phares.
  Chaque image clé change d'état : la lanterne (1), l'achat devant deux phares jaunes (2), la nappe blanche contre la flaque (3).
- Faible : les images 2 et 3 partagent le cadre de face (voulu, pour comparer ; la caméra est plus près dans la 2) ; le bas du
  raton est une colonne sombre dans les deux ; le tiers haut des images 2 et 3 est sombre et presque vide.
- Image 2 : elle montre l'achat, pas l'échec. L'échec est dit par l'image 1 et par la voix.
- Honnêteté de l'image 3 : l'écart de lumière est dessiné, pas mesuré. AAA mesure 22,43 % en feux de croisement, sur deux
  berlines de 2007. La portée du faisceau n'est pas à l'échelle.
- Essayés et abandonnés le 10/12 : une vue de l'intérieur du phare (illisible, et elle disait que la lumière ne sort pas, ce
  que le juge texte venait de faire corriger) ; le raton penché par-dessus l'aile dans le plan A (première planche).

## Lecture à l'aveugle (aide, pas le verdict R25)
`tools/lisibilite_aveugle.py`, Gemini (`gemini-3-flash-preview`), 10/12 vers 12:32 Bruxelles.
- `aveugle_cles.json` : image 1 lue sans erreur (« replacing bulbs isn't enough to fix dim headlights if the lens itself is
  cloudy », texte du hook lu) ; image 3 lue sans erreur (« the difference in visibility between a new and an old car
  headlight ») ; image 2, dans sa version d'avant le rapprochement de la caméra, refusée.
- `aveugle_cles_image2.json` : image 2 actuelle, **refusée une seconde fois**. Le lecteur dit qui et où, et « the raccoon has
  purchased new lightbulbs for the car » ; il ne dit ni la déception ni que les phares restent faibles. Deux essais, même
  cause : arrêt des retouches, la question est posée au fil séparé.

## Verdict de la deuxième planche (fil séparé, reçu le 10/12 à 12:36 Bruxelles)
R24 « au niveau », R25 « compris ». Sur l'image 2, le juge tranche : la phrase dite à 8,8 s est l'achat, l'image le montre,
la déception est un plus. Quatre restes, aucun bloquant, à corriger dans le film (les images jugées ne se retouchent pas : une
image retouchée change d'empreinte et le verdict tombe) :
1. image 2 : les bras du raton paraissent translucides (contour clair, on voit le fond à travers) ;
2. image 2 : le raton regarde la caméra, pas la boîte, et sa tête ne penche pas assez ;
3. image 3 : la traînée blanche horizontale du phare neuf va jusqu'au bord gauche et se lit comme un défaut de rendu ;
4. image 3 : le sourcil levé ne se voit pas, le visage est neutre.
Limites dites par le juge : il connaît le script, sa lecture n'est pas aveugle au sens strict. Ses quatre fichiers de verdict
portaient des heures estimées ; il les a remplacées le 10/12 à 12:39 Bruxelles par l'heure d'écriture de chaque fichier
(images : 11:17:44Z et 11:36:08Z ; texte : 10:55:24Z et 11:01:20Z), sans rien changer d'autre.

**Après le verdict** : `film.html` a reçu les quatre retouches ci-dessus (liseré des manches, regard sur la boîte et tête
penchée, traînée raccourcie, tête penchée du côté du sourcil levé). Les images jugées (`cles/`, `images_cles.jpg`) ne sont pas
refaites : elles restent celles du commit 9310011. La planche du film fini sera recomposée et rejugée avant l'export.

## Non vérifié
- Le lecteur à l'aveugle lit « un phare neuf et un vieux » dans l'image 3 : « même ampoule derrière les deux » n'est pas lu.
- Les sous-titres sont à deux hauteurs (1200 dans le plan A, où le sol porte la boîte ; 1500 dans le plan de face).
- Mouvement, raccords, son, minutage : rien n'existe encore.
