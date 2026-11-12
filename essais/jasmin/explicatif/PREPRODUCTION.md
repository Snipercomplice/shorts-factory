# Jasmin explicatif « Why does jasmine wait for night? » : dossier de préproduction (12/11)

Un seul livrable à valider : **GO** ou **À CORRIGER** (telle séquence, tel choix). Aucun rendu final n'a été lancé.
Méthode : skill `film-canvas`, première application complète sur un film neuf. Demande de h (12/11, 13:31) : « un reel
explicatif sur le jasmin, sans forcément les mêmes plans, tu peux utiliser des schémas explicatifs ».
Fichiers : `preprod/` (images clés, raccords, carte, identité), `animatic.html` (source), animatic
`videos/jasmin/explicatif/Jasmin_explicatif_animatic.mp4` (fichiers du projet). Le Reel narratif n'est pas touché.

## 0. Trois décisions que je propose (h valide ou corrige en une fois)

| Question | Ma proposition | Pourquoi |
|---|---|---|
| Concilier « faire découvrir, jamais expliquer » avec un explicatif | La question est posée par l'image (une abeille refusée, une fleur qui s'ouvre à 19 h pour personne), puis chaque réponse est **une action du monde** que le schéma rend visible : les couleurs du jardin s'éteignent une à une et le jasmin reste blanc ; le parfum devient un ruban qui part avec le vent ; le papillon remonte ce ruban. Aucun schéma n'est un tableau ou une légende : ils sont posés sur la scène et bougent avec elle. | Le spectateur voit la cause avant de lire le mot. Le texte confirme, il n'apprend rien que l'image n'ait déjà montré. |
| Voix ou texte | **Texte seul, 6 cartons, 27 mots**, lisible sans son ; ambiance sonore ensuite (même famille que le Reel narratif, aucune note enfantine). Pas de voix. | La règle « lisible sans son » est tenue par le texte ; une voix ajoute coût (Gemini TTS, réglages, `script-short`) et tire vers 30 s. À rouvrir si les stats montrent un décrochage pendant les cartons. |
| Jusqu'où affirmer « pour qui » | Le film montre un papillon de nuit qui suit le parfum et boit ; **aucun mot ne dit « pollinisateur »**. La description dit « signals made for night insects ». | Fait vérifié : les fleurs nocturnes sont souvent pâles et parfument surtout la nuit, et les sphinx suivent les panaches d'odeur. **Non vérifié pour *Jasminum sambac* lui-même** : je n'ai trouvé aucune étude de ses visiteurs nocturnes, et le jasmin cultivé ne fait presque jamais de graines. Voir § 2. |

## 1. Concept créatif

Trois structures comparées (sujet neuf, règle A9), sans rendu :

| | Concept | Mécanisme du hook | Verdict |
|---|---|---|---|
| A | **« Pour qui ? »** : la fleur refuse l'abeille l'après-midi, s'ouvre à 19 h, et on suit ses deux signaux (blanc, parfum) jusqu'au visiteur qu'elle attendait. | Contradiction puis mystère | **Recommandé** : une question par temps fort, un personnage déjà connu, un payoff centré sur la fleur. |
| B | « Dans la tête d'un papillon de nuit » : le jardin vu par lui, tout gris sauf une fleur blanche et des rubans d'odeur. | Transformation de perception | Belle idée, mais la vision réelle d'un papillon de nuit n'est pas sourcée assez finement pour la dessiner sans inventer. Gardée comme image du plan 3 (couleurs qui s'éteignent). |
| C | « Dans le bouton » : coupe du bouton, cellules des pétales qui se gorgent d'eau, horloge interne. | Mécanisme caché | Rejeté : le mécanisme mesuré l'est sur la rose, pas sur le jasmin ; froid, aucune émotion. |

- **Pour qui** : quelqu'un qui a déjà senti un jasmin le soir sans savoir pourquoi c'est le soir. Il **se reconnaît** dans « ça sent plus fort la nuit ».
- **Émotion** : curiosité (0-7 s) → « ah, c'est malin » (7-13 s) → tension douce (13-17 s, va-t-il trouver ?) → émerveillement tranquille (17-22 s).
- **Ce qui arrête le défilement** : à 0 s, un bouton fermé en gros plan et une abeille qui le pousse sans succès, avec « Closed all afternoon. » et une horloge à 2 PM.
- **Suite des questions** : pourquoi elle refuse ? → elle s'ouvre à 19 h… **pour qui ?** → comment la trouver dans le noir ? (le blanc reste visible) → et le parfum, il va où ? (le ruban part avec le vent) → quelqu'un va-t-il le suivre ? (le papillon se réveille, remonte le ruban) → il arrive, boit ; le buisson entier s'ouvre.
- **Payoff** : la réponse à « pour qui ? » est montrée, pas dite (le papillon boit), puis une phrase vraie qui donne de la valeur à la fleur : « Each flower opens for one night only. » Trois tests : répond au hook (oui), plus fort que l'ouverture (nuit, buisson qui s'ouvre, oui), centré sur le jasmin (fleur au centre, 40 % de la largeur, oui).
- **Raison de partager** : un « je ne savais pas » sur une fleur que tout le monde a sentie ; on l'envoie à qui a un jasmin. Ligne de partage possible en description (« Send this to someone with a jasmine on their balcony »), pas dans l'image.
- **Lien avec le Reel narratif** : même univers, même papillon, mêmes couleurs. Le narratif raconte l'attente ; l'explicatif dit pourquoi. Ils peuvent se publier à quelques jours d'écart et se renvoyer l'un à l'autre.

## 2. Faits affirmés et sources

Niveaux (registre #121) : fait vérifié / observation / hypothèse.

| Ce que le film dit ou montre | Niveau | Source |
|---|---|---|
| *J. sambac* s'ouvre le soir, « usually around 6 to 8 p.m. », reste ouvert 12 à 20 h, se ferme le matin → « Opens at 7 PM », « Each flower opens for one night only » | Fait vérifié | Yu et al. 2017, *Molecules* 22(4):546 (« Flowers open at night, usually around 6 to 8 p.m. », « bloom for only a day, lasting for 12 to 20 h ») ; Sanchez Jr. et al. 2010, cité par Wikipédia « Jasminum sambac » |
| Le parfum monte **après** l'ouverture des pétales → « Then it releases its scent » | Fait vérifié (linalol, principal terpène) | Bera, Mukherjee & Mitra 2017, *Plant Science* 256:25-38 (« Linalool emission peaked after petal opening ») |
| Les fleurs nocturnes émettent surtout la nuit, sont plus parfumées que les diurnes et souvent pâles, ce qui augmente leur contraste dans le noir → « In the dark, white stays visible » | Fait vérifié (en général, pas propre au jasmin) | Borges 2018, *Yale J. Biol. Med.* 91(1):33-42, revue sur la communication nocturne plantes-pollinisateurs |
| Un sphinx suit le panache d'odeur d'une fleur ; vol en zigzag qui remonte le vent | Fait vérifié pour *Manduca sexta* (fleur de *Datura* ; zigzag mesuré sur d'autres odeurs) | Riffell et al. 2014, *Science* 344:1515 ; Willis & Arbas 1991, *J. Comp. Physiol. A* 169:427 |
| Les couleurs s'éteignent avant le blanc au crépuscule (le rouge le premier) | Observation courante de la vision humaine en faible lumière ; montrée, pas écrite | Stylisation : à ne pas transformer en texte |
| Un papillon de nuit boit le nectar **de ce jasmin** | **Hypothèse plausible, non sourcée** | Aucun relevé de visiteurs nocturnes de *J. sambac* trouvé ; le jasmin cultivé ne porte généralement pas de graines (Wikipédia, d'après Flora of China). Le film ne dit pas « pollinisateur ». |
| Abeille refusée l'après-midi | Licence de conte (bouton fermé l'après-midi = fait ; l'abeille illustre « les visiteurs de jour ») | — |

Écarté : « le parfum porte plus loin dans l'air frais de la nuit » (souvent lu, pas de source primaire trouvée).

## 3. Carte spatiale

![carte](preprod/carte_jardin.png)

Un seul jardin, une seule direction de caméra (vers le fond), un seul sens du vent (gauche → droite, visible aux tiges qui
penchent et au ruban). Notre jasmin au tiers gauche ; fleurs de couleur au milieu ; papillon endormi loin à droite, hors
du plan large. Le soleil se couche et la lune se lève au même endroit du fond, comme dans le Reel narratif.

## 4. Identité graphique

![identité](preprod/identite.jpg)

- **Fond** : le monde du Reel narratif, repris tel quel en production : `hero()` (jasmin d'après *J. sambac*, bouton torsadé rosé, 7 lobes inégaux), `moth()` (le même papillon), `garden()`, ciel `nuit.js`. Un seul univers pour les deux films.
- **Schémas** : un seul trait, ivoire `#F4F1EA`, épaisseur constante, posé sur la scène et animé avec elle : horloge (P1-P2), jauge de lumière soleil → lune (P3), trace en pointillés du vol (P5). Pas d'encadré, pas d'icône de manuel, pas de flèche de PowerPoint.
- **Parfum** : la seule couleur ajoutée, or pâle `#F8E6AA`, points qui dérivent avec le vent et s'élargissent en s'éloignant.
- **Texte** : Inter ExtraBold, bandeau haut (y ≈ 300-420 sur 1920), contour nuit, 6 mots au plus par carton, jamais dans le cinquième bas.
- **Hiérarchie** : blanc pur réservé au jasmin ; la lune crème et plus petite que la fleur en gros plan.
- L'image ci-dessus est une **maquette** posée sur une image du Reel narratif (10,6 s), pas un rendu du nouveau film.

## 5. Storyboard (6 temps, 2 coupes franches, 22 s)

Planche des images clés : `preprod/images_cles.jpg`. Raccords : `preprod/raccords.png`.

| | P1 Refusée | P2 19 h | P3 Pour qui ? Le blanc | P4 Le parfum | P5 Il suit | P6 Il arrive |
|---|---|---|---|---|---|---|
| Temps | 0 – 2,8 s | 2,8 – 7,0 s | 7,0 – 9,8 s | 9,8 – 13,2 s | 13,2 – 17,4 s | 17,4 – 22,0 s |
| Fonction | Contradiction : une fleur qui refuse | Ouvrir le mystère : pour qui ? | 1re réponse : être vue | 2e réponse : être sentie | Tension : va-t-il trouver ? | Payoff |
| Cadrage | Gros plan, bouton aux 2/5 gauche | Même gros plan, puis recul continu jusqu'au plan large (5,6-7,0 s) | Plan large fixe | Même plan large, la caméra glisse à droite avec le ruban | Plan rapproché sur le papillon, la caméra le suit vers la gauche | Gros plan de P1 (bouclage), fleur au centre |
| Action | L'abeille pousse deux fois la pointe du bouton, il plie et revient, elle repart à gauche | Les aiguilles tournent 2 PM → 7 PM, le soleil descend derrière les arbres ; à 7 PM les pétales s'ouvrent l'un après l'autre | La lumière tombe (jauge) : rouge, orange, rose, jaune s'éteignent l'un après l'autre ; le jasmin reste blanc | Le ruban de parfum naît de la fleur et part avec le vent, il s'élargit, sort à droite | Le ruban entre à gauche, atteint ses antennes plumeuses : elles frémissent ; il s'envole et remonte le ruban en zigzag (trace en pointillés) | Il entre par la droite, se pose, déroule sa trompe, boit ; les autres boutons du buisson s'ouvrent en cascade |
| Lumière | Après-midi doré | Doré → orangé → violet | Violet → nuit | Nuit, lune | Nuit, lune | Nuit, le jasmin est le point le plus clair |
| Texte | « Closed all afternoon. » | « Opens at 7 PM. » puis « So who is it for? » | « In the dark, white stays visible. » | « Then it releases its scent. » | aucun | « Each flower opens for one night only. » |
| Raccord | Continu (même plan) | Continu (recul dans le plan) | Continu | **Coupe** : le ruban sort à droite → il entre à gauche (repère commun, sens du vent conservé) | **Coupe** : le papillon va vers la gauche → il entre par la droite sur la fleur (axe respecté, ellipse du trajet) | Fin |
| Compris | Elle n'ouvre pas pour l'abeille | Elle attend le soir, pour quelqu'un | Le blanc la rend visible la nuit | Elle envoie un parfum avec le vent | Le parfum guide un papillon de nuit | C'est lui qu'elle attendait ; une nuit seulement |

Écarts assumés aux règles du skill : la caméra se déplace hors du lieu de départ en P5 (trajet du papillon, motivé par
le ruban qui traverse la coupe) ; 6 cartons de texte (un explicatif muet en a besoin, l'image porte toujours le sens
avant le mot).

## 6. Prévisualisation et mesures

- **Animatic** : 540×960, 12 i/s, 22,0 s, en aplats (fleurs simplifiées, bouton qui ressemble à une tulipe) : il juge l'histoire, la géographie, les deux coupes et le timing, pas le dessin. Sans son.
- **Mesures** (`tools/controle_film.py`) : coupe 13,2 s = saut ×8,4 le mouvement médian (franc mais relié par le ruban) ; coupe 17,4 s = ×23,4 (changement d'échelle voulu, le papillon arrive dans l'axe) ; seul autre saut : 21,9 s (fondu au noir de 0,15 s pour la boucle) ; **aucune image figée, aucune seconde presque immobile**.

### Défauts trouvés et corrigés avant livraison (indicateur de productivité)

1. L'abeille visait un autre bouton que le bouton vedette. 2. Le soleil et la lune sautaient d'un plan à l'autre (repère commun perdu). 3. L'horloge disait 6 PM sous « Opens at 7 PM ». 4. Le premier carton était encore en fondu à 0,5 s. 5. 0,7 s figées au début de P5 (le ruban n'était pas encore dans le cadre). 6. Le ruban disparaissait à la coupe 13,2 s. 7. Le ruban passait au-dessus du papillon sans toucher ses antennes. 8. Secondes 10-12 presque immobiles (plan large statique) : la caméra accompagne désormais le ruban. 9. Le papillon volait à reculons (tête à droite en allant à gauche). 10. Le bouton fermé était trop mince pour un téléphone.

### Défauts connus de l'animatic, réglés en production (pas de changement d'histoire)

- Dessin : le bouton et les boutons du buisson ressemblent à des tulipes → `hero()` du Reel narratif.
- P6 : le papillon est petit à côté de la fleur et ses ailes passent sur les pétales ; les points du parfum forment des colonnes en gros plan → papillon à l'échelle du P4 narratif, parfum en flou d'arrière-plan.
- P5 : la feuille sous le papillon est une ombre informe → feuille dessinée.

## 7. Critères d'acceptation et budget

- **Fin** : à 0,5 s on voit le bouton et l'abeille ; chaque carton apparaît **après** l'image qui le prouve ; les deux coupes gardent le ruban ou le papillon comme repère ; aucune seconde sans action ; dernier cadre centré sur le jasmin, plus lumineux que la lune ; fiche de contrôle 8 points (fait / non vérifié) ; textes conformes au § 2.
- **Rendus finaux prévus** : 1 (≈ 12-15 min de rendu avec `nuit.js`), puis le son.
- **Coût** : préproduction de ce dossier ≈ 150-200 k tokens de contexte cumulé (estimation, pas de compteur dans ce fil ; un type neuf coûte plus que le repère de 35-70 k). Production estimée 60-90 k (réemploi de `hero()`, `moth()`, `garden()`). Allers-retours avec h : 0 à ce stade.
- **Hypothèse H+72 si publié** : % regardé ≥ médiane IG (50 %) grâce à la question à 6 s ; partages ≥ 0,5 ‰. Si le balayage à 3 s est sous 50 %, l'ouverture en plein jour est en cause (le narratif ouvre aussi sur un refus).

Publication = feu vert séparé de h, après le film fini.
