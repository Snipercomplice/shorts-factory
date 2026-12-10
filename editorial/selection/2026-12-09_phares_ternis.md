# Pitch : les phares ternis (`en_ep144_cloudylights`), 9/12/2026

Deuxième pilote de la V2, premier en Canvas. Sujet `cloudylights` accepté par h le 9/12 à 09:23 (« Oui aux six »). Juge
sujet (`tools/juges.py`, gemini-3.6-flash, 9/12 01:52) : passe, 10 sur 12. Écrit à 10:11, **attend « ok ép. » de h**.

## La phrase
Le raton trouve ses phares faibles, il monte des ampoules neuves, et rien ne change : c'est le plastique du phare, jauni par
le soleil, qui garde la lumière. Avant d'acheter quoi que ce soit, on regarde l'optique de jour : si l'ampoule ne se voit
plus nettement à travers, c'est elle qu'il faut changer.

En « d'abord, mais, alors » : d'abord il change les ampoules ; mais ses phares éclairent toujours aussi peu ; alors il
regarde le plastique. Il voulait voir la route la nuit, il a cru que ses ampoules étaient usées, il a découvert que
l'optique jaunie retient presque toute la lumière, il va regarder le plastique avant d'acheter.

## Étape 1, les trois réponses
- **Qui vit ça cette semaine** : tout conducteur d'une voiture de cinq ans ou plus, maintenant qu'il fait nuit à 17 h.
- **Ce qu'il perd** : le corps. Il roule de nuit avec une fraction de la lumière de ses phares (chiffre mesuré : section
  « Réponse du pari », en bas). Et le prix d'ampoules qui ne changent rien : dit en mots, je n'ai pas de prix sourcé.
- **À qui il l'envoie** : le parent qui « n'aime plus conduire la nuit ». Il écrirait : « Regarde tes phares avant d'acheter
  des ampoules. »
- **Sujet : moyen.** Le « je sais » attendu : « les phares jaunis éclairent moins ». Ce qui le fait basculer : la mesure,
  avec des ampoules neuves. Il se rattrape par le moment (l'achat qui ne sert à rien) et par l'image (la lanterne).

## Étape 2, l'ouverture
- **Image à 0 s** (dessinée : `essais/cloudylights/ouverture.jpg`, sortie de `essais/cloudylights/film.html`) : la nuit, sous
  la bruine, dans l'allée, la caméra au ras du sol devant la berline. Un phare en gros plan, les deux tiers de la largeur :
  le plastique jauni s'allume comme une lanterne, la lueur meurt au sol juste devant le pare-chocs. Par terre, dans cette lueur, la
  boîte ouverte des ampoules neuves et l'ancienne ampoule. La scène n'est éclairée que par le phare.
- **Texte du hook, dès 0 s, en haut** : « NEW BULBS. STILL DIM. »
- **Première phrase** : « I just put in brand-new bulbs, and my headlights are still this dim. »
- **Deuxième phrase, la croyance en « je » (brouillon)** : « I always thought headlights fade because the bulbs wear out, so I
  bought the brightest pair on the shelf. »
- **Contre-pied avant 5 s** : des ampoules neuves, et rien n'a changé. La question s'ouvre : pourquoi ? La réponse (le
  plastique) reste cachée : à l'image, le voile se voit, mais rien ne dit encore que c'est lui.

## Le pari (étape 3), posé à h sans la réponse
Un laboratoire a monté des ampoules neuves derrière les optiques jaunies de deux berlines de onze ans. **Quelle part de la
lumière d'un phare neuf en sort ?** C'est la question de prédiction du film, entre 19 et 21 s.
Réserve : le chiffre figure dans la fiche du lot que h a acceptée ce matin. S'il s'en souvient, son pari ne vaut pas.

## La suite, en une ligne par étape
- **Preuve (étape 4)** : relance 1, l'essai d'AAA (ampoules neuves, vieilles optiques) ; on entre dans le plastique, le
  soleil a cuit le vernis, la lumière s'y disperse au lieu de sortir. Deux changements d'état : l'ampoule neuve ne change
  rien, puis le plastique se révèle.
- **Geste et payoff (étape 5)** : la réponse au pari, puis le geste, de jour : regarder l'ampoule à travers l'optique. La
  démonstration : la même voiture, un phare à l'optique neuve à côté de l'autre.
- **Fin (étape 6)** : boucle de phrase. La dernière phrase s'arrête (brouillon : « …which is how ») et la première la
  complète. Pas de « Next: » : aucun épisode suivant n'a son « ok ép. ».
- **Univers, neuf** : dehors, au ras du sol, sous la bruine, face au phare. Les ép. 111 et 116 sont vus du volant ; l'ép. 19
  (chaîne fixe) montrait la rue et la portée des feux.

## Ce que le film ne dira pas, et pourquoi
- « Polis tes phares » : AAA a mesuré environ 70 % après polissage, avec plus d'éblouissement que la norme américaine ne
  l'admet. En Allemagne, le ministère des transports le dit interdit (ADAC). Le film dit de regarder, puis de remplacer
  l'optique ; le polissage et ses limites vont en description.
- « Les ampoules ne s'usent jamais » : elles faiblissent aussi (Consumer Reports). Le film parle d'une optique ternie.
- Un seul chiffre à la voix. Deux voitures seulement (2007), phares halogènes à réflecteur : la réserve va en description.

## Procédés retenus au pitch (`essais/cloudylights/PROCEDES.md`)
`connu-puis-chiffre`, `gros-plan-objet-0s`, `nuit-eclairee-par-objet`, `transformation-en-direct`, `coupe-objet`.

## Traits codés avant la sortie (R27)
Gros plan à 0 s : oui. Scène éclairée par l'objet : oui. Geste ordinaire : oui. Mouvement de 0 à 3 s : oui (le phare
s'allume, la bruine tombe dans la lueur). Hiver : non. Pause de prédiction : oui. Type de hook : connaissance. Fin : boucle.

## Non vérifié
- Lecture à l'aveugle de l'image d'ouverture (`tools/lisibilite_aveugle.py`) : refusée le 9/12 à 10:10 (429, quota), passée
  le 10/12 à 09:12 Bruxelles sur `essais/cloudylights/ouverture.jpg` (SHA-256 314c7cef…, résultat dans
  `essais/cloudylights/aveugle_ouverture.json`). C'est une aide, pas le verdict de R25, qui viendra d'un fil séparé à la
  planche. Résultat : qui, quoi, où et texte compris. Le lecteur écrit : « A car headlight shines faintly through a foggy,
  yellowed lens while a new replacement bulb sits on the ground next to its box » et lit « NEW BULBS. STILL DIM. ».
  Deux choses à en tirer :
  - il donne la cause dès cette image (« Installing new bulbs won't restore visibility if the car's headlight lens itself
    is oxidized and cloudy ») : à 0 s la cause n'est pas cachée, ce qui reste ouvert est le chiffre (quelle part de la
    lumière sort) et le geste. Le film doit donc tenir sur le pari, pas sur le « pourquoi » ;
  - il prend l'ampoule posée par terre pour une neuve, alors que c'est l'ancienne. À corriger à la planche (ampoule
    noircie, ou boîte vide).
- Niveau du dessin : mon avis seulement. Le verdict d'un fil séparé vient à la planche (R24).

## Sources (lues le 9/12/2026)
- AAA, « Headlamp Lens Deterioration », décembre 2018, rapport complet :
  https://www.aaa.com/AAA/common/AAR/files/Headlamp-Lens-Deterioration.pdf
  - Méthode : « New bulbs were used for both high beam and low beam operation in each individual headlamp. » Optiques
    d'occasion de Chevrolet Malibu 2007 et de Nissan Altima 2007, laboratoire accrédité ISO 17025, essai selon FMVSS-108.
  - « The light output from the used headlamps in the deteriorated state was extremely diffuse and showed almost no cutoff. »
  - « Deteriorated headlamps – when the lens is opaque to the extent that the bulb is not clearly visible – are a safety
    hazard. » Jaunissement : « at five years age (± two) ».
  - Après polissage : « None of the restored headlamps was fully compliant with FMVSS-108 evaluation criteria ».
- AAA Newsroom, 11/12/2018 : https://newsroom.aaa.com/2018/12/dangers-driving-cloudy-headlights (« if the bulb is difficult
  to see, it is time to have the lenses replaced or restored » ; « AAA recommends replacement »).
- Consumer Reports, « Old Headlights Can Be Dangerously Dim » :
  https://www.consumerreports.org/car-repair-maintenance/old-headlights-can-be-dangerously-dim (« All bulbs dim over time » ;
  un an après le polissage, « many of the tested lenses had begun to haze over again »).
- ADAC, « Matte Scheinwerfer polieren: Erlaubt oder verboten? » :
  https://www.adac.de/rund-ums-fahrzeug/ausstattung-technik-zubehoer/licht-und-beleuchtung/scheinwerfer-polieren/
  (ministère fédéral des transports : « Die Instandsetzung von Scheinwerfer-Abdeckscheiben durch Schleifen, Polieren und
  Versiegeln oder ähnliche Verfahren ist unzulässig. »).

## Réponse du pari (à lire après avoir parié)
Feux de croisement, ampoules neuves, par rapport à l'optique d'origine neuve : Altima 26,21 %, Malibu 18,65 %, moyenne
22,43 % (rapport AAA, figure 5 et section 3.3). Le communiqué arrondit à 20 %. À la voix : « about a fifth ». Après
polissage : 70,40 % en moyenne (maison 69,2 %, professionnel 73,4 %). Optique d'origine neuve : 100 %, c'est la référence.
