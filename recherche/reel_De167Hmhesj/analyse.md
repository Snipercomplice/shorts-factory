# Reel De167Hmhesj : la boule de démolition qui ne frappe jamais (fluidité et clarté)

Demande de h (22/11 23:26 Bruxelles) : « regarde ce qu'il explique !! Son animation est si smooth » ; « on s'en fout de ce qu'il vend, juste la qualité ».
Reel d'un studio de vidéos publicitaires (Aperture Motion), 29,8 s, 720×1280, 30 i/s. Au relevé (embed, 22/11) : 225 843 vues, 13 186 j'aime, 278 commentaires.
Méthode : vidéo par l'embed public (`tools/decortiquer_compte_ig.py`), planches à 2 i/s et 10 i/s autour des transitions, mesures image par image (différence entre images, position de la boule, taille du mur). Gemini en quota (429 sur 3 modèles) : son décrit d'après le niveau sonore seulement, pas écouté. Fichiers lourds : `/mnt/project-files/recherche/reel_De167Hmhesj/`.

## 1. Ce qu'il explique, et comment ça se comprend sans effort
Le film affirme une chose (« nos vidéos retiennent l'attention ») et la **prouve sur le spectateur lui-même** : une boule de démolition approche d'un mur au ralenti, un compteur « FRAMES TO IMPACT » descend de 182 à 006. À 7,5 s le texte arrive : « You just watched a wrecking ball for 7 seconds. A wrecking ball that was never there. And you're still watching, waiting for it to hit. » Puis la scène rétrécit dans un écran de téléphone : « Now imagine that was your business. » Le fil défile (trois autres vidéos du studio), revient à la boule, l'impact arrive enfin (23 s), les briques s'effondrent, un trait devient la spirale du logo, qui était peinte sur le mur depuis la première image.

Pourquoi on comprend tout :
- **Un objet, une question, un lieu, du début à la fin.** La question (« va-t-elle frapper ? ») est posée par l'image seule à 0 s, sans texte. On ne quitte jamais cet objet : même la démonstration (le fil de vidéos) se passe *dans* un téléphone qui contient la boule.
- **Le texte nomme ce que le spectateur vit pendant qu'il le vit** (« you're still watching »). Aucune information à retenir, une seule à reconnaître.
- **Le compteur justifie le ralenti** : « 100,000 FPS », « FRAMES TO IMPACT » rendent le ralenti diégétique (une caméra rapide) et donnent un repère qui évolue vers un événement.
- **La promesse de 0 s est payée à 23 s**, puis l'image de fin sort de l'objet (spirale du mur → logo) : aucune pièce gratuite.
- Fond crème uni, un seul objet en couleur (brique), une seule touche rouge (compteur sous 25, mot souligné).

Écart avec nos derniers Reels (h 22/11 : « avant on comprenait tout ») : le passager arrière v4 a **5 plans et 5 coupes franches en 30 s** (4,3 s ; 11,7 s flash ; 15,4 s ; 22,8 s ; 26,5 s), dont une vue de côté en rayons X que le spectateur n'a jamais vue avant. Chaque coupe oblige à relire l'espace (où suis-je, qui est qui). Le Reel de référence a **0 coupe franche** : il change de plan en transformant l'objet.

## 2. Pourquoi l'animation est fluide (mesuré)
| Mesure | Reel de référence | Passager arrière v4 |
|---|---|---|
| Coupes franches | 0 (les pics de différence sont des transformations : fil qui défile, impact) | 5, plus 2 sauts de caméra de 0,25 s |
| Images identiques à la précédente pendant le mouvement | 0 sur les 7 premières s (chaque image est neuve) | 1 à 8 par seconde pendant le 3-2-1 |
| Mouvement de caméra | **un seul** travelling avant de 1,2 à 6,7 s : le mur passe de 138 à 225 px (×1,63) en courbe en S, sans arrêt ; puis recul rapide (×0,64 en 0,33 s) | 3 mouvements de 0,25 s chacun, arrêt d'environ 1 s entre eux (`curve()` = smoothstep par segment : vitesse nulle à chaque clé) |
| Trajectoire | écart boule-mur 50 px (2 s) → 29 (4 s) → 20 (5 s) → 15 (6 s) → 11 (7 s) → 4 (8 s) : ralentit sans jamais s'arrêter (approche asymptotique) | — |
| Changement de plan | réaliste → plan technique (fondu 0,3 s, même cadre) ; scène → écran de téléphone (le cadre du téléphone se dessine autour pendant un zoom arrière de 0,7 s) ; retour plein cadre par zoom avant continu ; briques → trait → logo | coupe franche, ou flash blanc |
| Texte | mot à mot ; chaque mot entre gris clair puis noircit (~0,2 s) ; le mot clé reçoit un soulignement rouge tracé de gauche à droite après la phrase ; la ligne sort par fondu avant la suivante | la phrase entière apparaît d'un coup avec un petit grossissement |
| Flou de mouvement | traits de vitesse fins derrière la boule ; flou sur l'impact et le défilement | aucun |
| Son (niveau seulement) | lit continu (−15 dB ±2) ; creux à −24 dB à 22 s, **juste avant** l'impact ; pic à −9 dB à 23 s | — |
| Rendu | 3D probable (ombrage de sphère, texture de brique, éclatement physique), confiance 70 % | 2D Canvas |

Lecture : la fluidité tient surtout à quatre choix de mise en scène. La 3D n'en fait pas partie.
1. **Continuité de l'espace** : jamais de coupe, donc l'œil ne cherche jamais où il est.
2. **Continuité de la vitesse** : quand ça bouge, ça bouge longtemps, sans arrêt-départ ; la vitesse change progressivement (courbe en S, approche qui ralentit).
3. **Quand l'image tient, le texte bouge** (8-16 s : images presque fixes, mots qui arrivent) : il y a toujours exactement une chose en mouvement.
4. **Flou et traits de vitesse** sur les mouvements rapides : l'œil relie les images entre elles.

## 3. Essai : l'ouverture du passager arrière refaite (avant/après)
`essais/fluidite/passager_apres.html` (copie des plans A+B de `essais/passager_arriere/film.html`, 0 → 12 s, film d'origine non modifié). Trois changements :
1. caméra en **spline monotone** (`spline()`, ajoutée à `tools/univers_canvas.js`) : un seul mouvement de 0 à 12 s, lente poussée pendant la question, passage par le téléphone, le café, puis dans le rétroviseur ; clés 0,2 s après le mot (la caméra part avant) ; le zoom ne s'arrête jamais ; **la coupe A→B disparaît** (on voit le rétroviseur approcher, donc on sait que l'homme est derrière) ;
2. sous-titres **mot à mot** (gris → blanc, montée de 14 px en ease-out, mot clé souligné en orange qui se trace) ;
3. **flou de mouvement** : moyenne de 6 sous-images sur 1/60 s.
Mesures : images identiques 25/358 → 2/358 ; plus grand saut entre deux images 40,7 → 18,5 (luminance moyenne de la différence) ; coupe de 4,3 s supprimée. Rendu 2 min 32 pour 12 s (contre 1 min) à cause des 6 sous-images.
Côte à côte, voix de la v4 : `/mnt/project-files/recherche/reel_De167Hmhesj/passager_avant_apres_fluidite.mp4`.
Limite : la poussée dans le rétroviseur (5,9-6,5 s) est rapide et le flou la rend floue sur 0,6 s ; à juger par h.

## 4. Ce qu'on reproduit en Canvas, par gain attendu
1. **Choisir chaque raccord : plan continu ou coupe** (corrigé après h 23/11 10:42 : « il faut savoir quand le faire et quand utiliser des plans »). Une coupe fait relire l'espace au spectateur ; on ne la paie que si elle rapporte.
   - Continu (la caméra voyage, l'objet se transforme) quand le trajet entre A et B est l'information : un lien spatial (elle devant, lui derrière), une chaîne de mécanisme, une attente qui monte.
   - Coupe quand la rupture est le sens : un choc (la coupe est l'impact), une ellipse de temps, un insert de détail dans un espace déjà compris, un trajet qui n'apprend rien.
   - Passager v4 relu : 4,3 s (vue conductrice → rétroviseur) passe en continu ; 11,7 s (choc frontal) reste une coupe ; 22,8 s (voiture garée, plus tard) reste une coupe ; 26,5 s (rétroviseur → boucle) peut aller dans un sens ou dans l'autre. Le Reel de référence n'a aucune coupe parce que tout le film est une seule attente sur un seul objet.
   Confiance 70 % que les coupes qu'on n'a pas choisies font la plus grosse part de l'écart ressenti.
2. **`spline()` au lieu de `curve()`** pour toute caméra : mouvements longs, anticipés, vitesse jamais nulle au milieu. Coût faible.
3. **Une seule chose bouge à la fois** : image fixe pendant que le texte arrive, texte posé pendant que la caméra bouge.
4. **Texte mot à mot** avec mot clé souligné. Coût faible.
5. **Flou de mouvement** par sous-images, seulement sur les mouvements rapides ; traits de vitesse sur un objet lancé. Coût : rendu ×2,5.
6. **Récit** : approche qui ralentit sans s'arrêter + compteur vers l'événement (pas vers la fin du Reel), silence d'1 s avant le choc.
Non reproductible à bas coût en Canvas : rendu 3D réaliste, éclatement physique en morceaux. Un outil gratuit ferait mieux sur ces deux points (Blender pour la 3D ; Matter.js, MIT, pour une physique 2D en Canvas), mais ce n'est pas là que se joue l'écart : il tient aux choix 1 à 4, que Canvas fait déjà. Pas d'outil neuf recommandé (licences à lire avant toute adoption).

## 5. Procédés versés dans la base (niveau « vu ailleurs »)
`camera-sans-arret`, `raccord-par-transformation`, `mots-qui-arrivent`, `une-chose-bouge`, `flou-de-mouvement`, `approche-sans-fin`, `compteur-vers-evenement`, `silence-avant-choc`, `le-film-prouve-sur-le-spectateur`.
