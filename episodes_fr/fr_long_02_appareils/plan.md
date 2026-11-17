# Épisode 2 : chaque appareil de ta maison et ce qu'il te coûte · plan, titres, miniatures

Écrit le 15/11/2026, après l'analyse de la vidéo de référence « Les Cheat Codes de la vraie vie » (1,09 M de vues,
`docs/chaine_fr/reference_cheat_codes_2026-11-15.md`) et le feu vert de h sur ses 4 propositions (« ok go tous ») :
sujet n° 3 de `sujets/longues_fr.md` traité **en liste**, un module par appareil. Texte : `texte.txt` (source),
`script.json` (généré), sources : `sources.md` (34 lignes lues mot pour mot). **Voix et images attendent** la validation
du personnage à visage et du débit 3,0 mots/s (fil « Analyser la vidéo à 1M de vues »).

## 1. L'angle

**Dans une maison, ce qui coûte, c'est ce qui chauffe et ce qui ne s'arrête jamais.** Deux règles simples expliquent
tout le classement, et elles désignent un numéro un que presque personne ne soupçonne : le ballon d'eau chaude électrique.

- **Croyances corrigées** : « la veille me ruine » (une veille seule : quelques euros), « le four est l'ogre de la
  cuisine » (le moins cher des gros appareils), « dans un lave-linge, c'est le moteur qui coûte » (c'est la chaleur),
  « un petit boîtier ne consomme rien » (la box : environ 18 €/an).
- **Pour qui** : tout le monde. C'est la leçon principale de la référence : un sujet universel, pas un sujet de niche.
- **Ce qui nous est propre** (2.9) : chaque coût **recalculé au tarif du 1/8/2026** (les euros du guide ADEME sont
  20 % trop hauts) ; le calcul « box + télé + four + plaques + lave-vaisselle + sèche-linge + frigo ≈ 240 € < ballon
  ≈ 250 € » ; la géométrie de l'écran (diagonale × 2 = surface × 4) ; le geste gratuit du mitigeur côté froid.

## 2. Structure (gabarit de la référence, adapté)

Chaque module : **croyance → vérité chiffrée → mécanisme → geste du jour → pont qui annonce le suivant**. Le spectateur
sait toujours où il en est (« du moins cher au plus cher », « on a passé la moitié du classement »).

- **Grande boucle** : « le numéro un, presque personne ne le soupçonne, parce qu'on ne le voit jamais travailler »
  (ouverte à ~0:50), rappelée à mi-parcours (c4), fermée au début de c8 (≈ 12:20), puis le geste gratuit en dernière
  minute. Indice planté sans commentaire : la porte de placard fermée dans le plan de la boucle.
- **Moments où le spectateur agit** : compter les appareils branchés (c1, 0:25), regarder la glace du congélateur (c6),
  pousser la manette du robinet à droite (c8, dernière minute).
- **Fin** : phrase clé « ce qui coûte le plus cher, c'est ce qui chauffe, et ce qui ne s'arrête jamais », puis **deux
  questions précises** (« quel appareil t'a surpris, et quel geste tu fais ce soir ? »), puis « abonne-toi » (style h).
- **Rappel « abonne-toi » toutes les ~5 min** : au rendu (déjà dans le moteur depuis l'ép. 1).

| # | Minutage estimé (3,0 mots/s) | Module | Chiffres dits (≤ 2) | Geste |
|---|---|---|---|---|
| c1 | 0:00-1:25 | Combien d'appareils chez toi ? | une trentaine cru, près de cent en réalité | compter les appareils de la pièce |
| c2 | 1:25-4:00 | La veille et la box | veilles > 80 €/an (foyers très équipés), box ≈ 18 €/an | multiprise à interrupteur ; box éteinte la nuit |
| c3 | 4:00-5:35 | Le four et les plaques | four ≈ 27 €/an, couvercle = un quart d'énergie en moins | couvercle ; pyrolyse juste après une cuisson |
| c4 | 5:35-7:00 | La télé | ≈ 30 €/an ; surface × 4 | éteindre vraiment |
| c5 | 7:00-8:45 | Lave-linge, lave-vaisselle, sèche-linge | 30 °C = 2 fois moins qu'à 60 °C | machines pleines, éco, essorer, air libre, heures creuses |
| c6 | 8:45-10:30 | Frigo et congélateur | combiné ≈ 65 €/an ; givre > 3 mm | dégivrer ; décoller du mur ; plats refroidis |
| c7 | 10:30-12:15 | Le chauffage (hors classement) | maison électrique ≈ 860 €/an ; 1 °C = 7 % | baisser d'un degré ; volets ; radiateurs dégagés |
| c8 | 12:15-14:40 | N° 1 : le ballon d'eau chaude | ≈ 250 €/an ; les 7 autres ≈ 240 € | mousseurs, douchette, housse ; mitigeur côté froid |

Durée : 2 389 mots, **14:39 à 3,0 mots/s** ; si h garde 2,7-2,8 mots/s, ≈ 15:30. Les deux tiennent dans 15-20 min.

## 3. Ce que les juges ont changé (4 tours, `juge_texte.json`)

- « l'ADEME » était dit ≈ 35 fois (« récitation de brochure », 3/3 juges à chaque tour) : **cause** = le contrôle 2.14
  force une autorité dans chaque phrase de conseil. Correction : la source est annoncée une fois en c1 (« tous les
  chiffres et les conseils de cette vidéo viennent de l'ADEME »), les faits ne sont plus attribués un par un, les
  conseils disent « l'agence », « le guide » ou « elle conseille » (ajoutés aux `autorites` du script). 15 mentions.
- **Erreur réelle trouvée** (4/4 au 3e tour) : « le mitigeur au milieu réveille le ballon » est faux pour un ballon
  à accumulation. Remplacé par le vrai mécanisme : l'eau chaude tirée refroidit dans les tuyaux, le ballon la remplace
  par de l'eau froide qu'il devra réchauffer.
- Retirés : le réglage du ballon à 55 °C (conseil qui touche aux bactéries : il demande une autorité sanitaire, pas
  seulement l'ADEME) ; « un conseil que peu de gens connaissent » pour l'essorage (exagéré) ; la digression LED au
  milieu de la télé (déplacée dans les veilles) ; la piscine et l'aquarium au milieu du chauffage (déplacés au frigo).
- **P0 répété mais vérifié faux** : « 240 € pour sept appareils, c'est sous-évalué » (3/3). Les juges raisonnent sur
  leurs propres ordres de grandeur ; les mesures ADEME donnent 1 205 kWh × 0,2001 € = 241 €. Le spectateur aura peut-être
  le même réflexe : à l'écran, montrer l'addition appareil par appareil, et la source en description.
- Gardé malgré les juges : « Bonjour à tous » après la promesse (décision de h du 2/11 ; `retention.md` §3 note
  l'hypothèse de le déplacer si la courbe de l'ép. 1 montre une marche à 0:20-0:30).
- Verdict final : contradicteur **9/10** sur 3 tours (« rigueur exceptionnelle, sourçage irréprochable ») ; clarté
  6-7/10 par chapitre (c1 5/10 : l'accueil et l'annonce du programme). Écart à la référence noté par les juges : un
  « guide pratique » plus qu'une démonstration scientifique.

## 4. Titres (30 en 10 min, puis 5)

Les 30 : Chaque appareil de ta maison et ce qu'il te coûte vraiment · Ce que chaque appareil te coûte vraiment par an ·
L'appareil le plus cher de ta maison (tu ne le vois jamais) · Ta box, ton frigo, ta télé : ce qu'ils te coûtent vraiment ·
Le vrai prix de chaque appareil de ta maison · Du moins cher au plus cher : tous tes appareils · Ton ballon d'eau
chaude te coûte plus que tout le reste · Ce qui consomme vraiment chez toi · Pourquoi ton frigo coûte plus que ton four ·
Le classement des appareils qui vident ton compte · Tes appareils te coûtent de l'argent même éteints · Ce que te coûte
ta box allumée jour et nuit · L'appareil caché qui pèse le plus sur ta facture · Facture d'électricité : le classement
de tes appareils · Combien te coûte chaque appareil de ta maison ? · Le geste gratuit que personne ne fait au robinet ·
Ta maison paie même quand tu dors · Électricité : ce qui coûte vraiment, appareil par appareil · Chaque appareil de ta
maison, expliqué en 15 minutes · Ce que l'ADEME a mesuré dans nos maisons · Les deux règles qui expliquent ta facture ·
Ton four est innocent · Pourquoi une grande télé coûte autant que quatre petites · Le vrai prix de tes appareils en
2026 · Tu paies pour des appareils qui ne font rien · Ce qui coûte le plus cher chez toi, classé · Du chargeur au
ballon : le vrai prix de tes appareils · Ton frigo coûte plus que ton four (et il y a pire) · La veille te coûte
moins que tu crois · Le numéro un de ta facture ne s'allume jamais devant toi.

**Les 5 retenus** (30-60 caractères, enjeu avant 40) :
1. **Chaque appareil de ta maison et ce qu'il te coûte vraiment** (58) : le moule « Chaque X… » des plus gros succès
   de la chaîne de référence (« Chaque drogue… » 1,6 M, « Chaque couleur d'œil » 939 k) ; promesse tenue module par module.
2. L'appareil le plus cher de ta maison (tu ne le vois jamais) (57) : la grande boucle, payée à 12:20.
3. Combien te coûte chaque appareil de ta maison ? (46)
4. Ton frigo coûte plus que ton four (et il y a pire) (49)
5. Ta maison paie même quand tu dors (33)

Recommandation : **n° 1**, n° 2 en second titre si YouTube Studio propose le test de titres sur la chaîne (confiance
faible que l'outil soit disponible sur une chaîne neuve : à vérifier dans Studio).

## 5. Miniatures (règle validée par h le 15/11 : un seul élément qui tranche sur un fond uniforme, 3-5 mots)

- **A · le drap rouge** (recommandée) : fond gris uniforme, une rangée d'appareils gris (télé, frigo, four, box,
  lave-linge), au centre une seule forme haute sous un drap rouge vif ; le personnage la regarde, sourcils levés.
  Texte « LE PLUS CHER EST CACHÉ » (4 mots), jaune et blanc. Ne montre pas le ballon : la boucle reste ouverte.
- **B · la multiprise** : fond noir uniforme, une seule multiprise dont les voyants rouges brillent fort ; texte
  « MÊME ÉTEINT, TU PAIES » (4 mots). Promet le chapitre 2 seulement : plus faible.
- **C · la facture** : fond jaune uniforme, le personnage tient une facture qui descend jusqu'au sol, une seule ligne
  surlignée en rouge et floutée ; texte « TOUT CE QUE TU PAIES » (5 mots).

## 6. Scènes à dessiner (porte 5) · après validation du personnage

Salon la nuit (voyants), meuble télé, coin box, cuisine (four, plaques, frigo en coupe avec la chaleur qui sort par la
grille), buanderie (lave-linge en coupe, résistance), maison en coupe l'hiver (flèches de chaleur), placard avec le
ballon en coupe, robinet mitigeur, podium avec drap rouge (fil conducteur du classement), balance à pièces (chaque coût),
cartons « règle numéro un / deux ». Le personnage à visage joue le spectateur : il compte, il s'étonne, il essaie.

## 7. Limites (à mettre dans « bon à savoir » de la description)

- Les euros valent **en France**, au tarif réglementé option Base du 1/8/2026 (20,01 c€/kWh) ; ailleurs (Belgique,
  heures creuses, offres de marché), multiplier les kWh par son propre prix.
- Ce sont des **moyennes mesurées** par l'ADEME (PANEL ELECDOM) ; un appareil ancien, grand ou mal placé coûte plus.
- Le chauffage et le ballon ne comptent que s'ils sont électriques.

## 8. Non examiné

- Une seconde étude indépendante de l'ADEME pour les kWh par appareil (les chiffres « exacts » ont deux sites
  officiels, mais une seule étude d'origine).
- Les vidéos concurrentes françaises sur ce sujet précis (recherche YouTube non faite dans ce fil).
