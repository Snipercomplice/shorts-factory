# Finition visuelle de l'animation 2D en code (Canvas → MP4, Reels 9:16) : dessin, choix des plans, mise en scène, lisibilité

Légende : **PROUVÉ** = étude contrôlée ou donnée mesurée et citée ; **OPINION** = savoir de métier, avis de praticien ou donnée de fournisseur. [VENDEUR] = la source vend un outil ou une formation.
Recherche faite le 23/11/2026, 17 appels outil. Les principes de Disney et de Williams viennent du savoir de métier : je ne les ai pas relus en source primaire pendant cette session, ils sont donc rangés en « Inférences / OPINION ».

## 1. Quels fondamentaux d'animation rapportent le plus de lisibilité pour peu d'effort en code ?

### Takeaway
La donnée la plus solide dit ceci : **dans une animation, c'est le mouvement qui commande le regard**, quelle que soit l'importance de ce qui bouge. Assombrir le reste ne suffit pas à le contrer. Ce qui marche, c'est un repère qui **suit le chemin de la cause à l'effet**. Pour nous, cela fait de la *mise en scène* (une seule chose bouge à la fois, et c'est la bonne) et du *signalement* les deux gains les plus forts. L'appeal, l'exagération et l'anticipation passent après.

### Cited Findings
- **PROUVÉ.** Dans une animation technique (un mécanisme de piano, N = 84), sans aucun repère, le regard va vers les parties visuellement saillantes, qu'elles comptent ou non : les pièces importantes mais peu saillantes ne reçoivent qu'environ 29 % du temps de regard. Atténuer les parties non ciblées (« anti-cueing ») ne change rien (28,8 %). Des bandes colorées qui suivent la chaîne causale font monter ce chiffre à 33,5 % (chemin progressif) et 52,5 % (coordonné local). — [Boucheix, Lowe et al. 2013, PDF](https://tecfa.unige.ch/tecfa/teaching/methodo/boucheix-lowe2012.pdf)
- **PROUVÉ.** Même étude, compréhension du mouvement : 66 % avec le repère progressif, 61 % avec le repère local, 45 % avec l'anti-cueing, 38 % sans repère. Le meilleur prédicteur de la compréhension est le temps passé sur les pièces importantes mais peu saillantes (β = 0,43). Limites : petits groupes (17 à 25 personnes), et l'anti-cueing est confondu avec la méthode de coloration. — [Boucheix et al.](https://tecfa.unige.ch/tecfa/teaching/methodo/boucheix-lowe2012.pdf)
- **PROUVÉ.** Méta-analyse du principe de signalement en multimédia (29 études, 44 effets, 2 726 participants) : effet moyen d = 0,38 sur l'apprentissage, plus fort dans les études de meilleure qualité. Le rythme de présentation modère l'effet. — [Alpizar, Adesope & Wong 2020, ETR&D](https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/A-meta-analysis-of-signaling-principle-in/99900601052901842)
- **PROUVÉ (contexte éducatif).** Les principes de Mayer (signalement, cohérence) sont résumés par l'auteur lui-même ici. — [Mayer, principes de conception multimédia (PDF UNH)](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)

### Inferences
- **Application directe (au rang PROUVÉ).** Notre orange #FF6B1A sur le seul mot ou objet clé est un repère « par entité ». Seul, il risque de faire aussi peu que l'anti-cueing. Mieux vaut que l'orange **se déplace le long de la cause** (pédale → câble → étrier → disque), comme une bande qui avance, au lieu de colorer un objet fixe. *Test au prochain Reel :* dans le plan qui explique le mécanisme, l'orange parcourt la chaîne en ≥ 2 étapes. Un spectateur naïf qui voit le plan muet doit pouvoir dire « A fait bouger B ». **Réussi** si 2 personnes sur 3 le disent.
- **Règle « un seul mouvement » (déduite de Boucheix ; OPINION de métier aussi).** Comme le mouvement aspire le regard, tout mouvement secondaire (fond qui ondule, particules, voyant qui clignote) vole de l'attention à l'objet important. *Test :* dans chaque plan, compter les éléments qui bougent pendant la phrase clé. **Réussi** si on en compte ≤ 1 en mouvement principal, plus au maximum un mouvement ambiant dont l'amplitude fait moins de 2 % de la largeur de l'image.
- **OPINION, savoir de métier (Thomas & Johnston, *The Illusion of Life* ; Williams, *Animator's Survival Kit*), du meilleur rendement au pire pour du code :**
  1. *Staging / silhouette* : une seule idée par plan, lisible en silhouette noire pleine. Coût nul : il suffit de remplir toutes les formes en noir pour tester.
  2. *Slow in / slow out (easing)* : remplacer chaque interpolation linéaire par une courbe. Une ligne de code par mouvement, et c'est l'écart le plus visible entre « PowerPoint » et « animé ».
  3. *Anticipation* : un recul de 5 à 10 % en 3 à 6 images avant chaque geste. Cela prévient l'œil et l'oriente vers le bon endroit.
  4. *Follow-through / overlapping* : les parties souples (câble, aiguille de cadran, doigt) arrivent 2 à 4 images après la masse. On l'obtient avec un ressort amorti.
  5. *Squash & stretch léger* sur les impacts (bouton pressé : écrasement de 8 à 12 %).
  6. *Exaggeration et appeal* : plus chers, ils demandent du dessin.
- **Animation limitée (OPINION).** Tenir les poses (holds) et ne bouger que ce qui compte, à la manière d'UPA ou d'Hanna-Barbera, est cohérent avec la règle « un seul mouvement ». Pour une boucle « vivante » bon marché sur une pose tenue : une légère ondulation de trait (line boil) de 2 à 3 variantes, changées toutes les 2 à 4 images (animation « en deux » ou « en trois »).

### Gaps
- Je n'ai trouvé aucune étude qui mesure séparément l'effet de chacun des 12 principes sur la rétention dans les vidéos courtes. Le classement ci-dessus est de l'OPINION.
- Je n'ai pas relu les textes primaires de Thomas & Johnston ni de Williams pendant cette session.

## 2. Cinématographie des explicatifs animés : valeurs de plan, coupe ou mouvement de caméra, continuité du regard, profondeur

### Takeaway
La hiérarchie d'Walter Murch (émotion 51 %, histoire 23 %, rythme 10 %, trajectoire du regard 7 %, plan 2D 5 %, espace 3D 4 %) est un avis de monteur. Elle rappelle pourtant que la continuité du regard (eye-trace) pèse plus que la cohérence spatiale fine. L'eye-tracking confirme que les coupes faites selon les règles de continuité passent inaperçues plus souvent. Pour nous : **couper en gardant l'objet d'intérêt au même endroit de l'écran**, et réserver les mouvements de caméra aux révélations.

### Cited Findings
- **OPINION (praticien de référence).** La « règle de six » de Murch avec ses pondérations : Emotion 51 %, Story 23 %, Rhythm 10 %, Eye-trace 7 %, 2D plane of screen (règle des 180°, direction à l'écran) 5 %, 3D space 4 %. — [UT Austin RTF wiki](https://cloud.wikis.utexas.edu/wiki/spaces/rtf318/pages/80022510/Murch+s+Rule+of+Six) ; voir aussi [No Film School](https://nofilmschool.com/2016/11/6-rules-good-cutting-according-oscar-winning-editor-walter-murch) [média vidéo, financé par la publicité]
- **PROUVÉ.** « Edit blindness » : environ un quart des coupes entre deux points de vue d'une même scène ne sont pas remarquées, et environ un tiers quand la coupe tombe sur un début de mouvement. Les coupes qui suivent les règles de continuité passent plus inaperçues que celles qui les enfreignent. La plupart des coupes ratées s'expliquent par la cécité d'inattention (le spectateur suit le récit). — [Smith & Henderson 2008, J. of Eye Movement Research](https://bop.unibe.ch/JEMR/article/view/2264)
- **PROUVÉ (même famille de travaux, non relue en détail).** Les travaux de Tim Smith sur la « synchronie attentionnelle » (beaucoup de spectateurs regardent le même point en même temps dans les films montés) sont listés ici. — [UAL research online, Smith](https://ualresearchonline.arts.ac.uk/id/eprint/21208/)

### Inferences
- **Couper sur le mouvement (PROUVÉ par Smith & Henderson, appliqué).** Placer les coupes au début d'un geste (le doigt part vers le bouton) et non pendant une pose tenue. *Test :* sur 5 coupes du Reel, au moins 4 tombent dans les 2 images qui suivent le début d'un mouvement. Vérification à l'image près dans l'animatic.
- **Continuité du regard (Murch, OPINION ; synchronie attentionnelle, PROUVÉ).** Avant chaque coupe, noter la position (x, y) du point d'intérêt dans le plan A, puis dans le plan B. *Test :* l'écart est inférieur à 15 % de la hauteur de l'image (≈ 290 px sur 1920), ou bien un mouvement du plan A conduit l'œil vers la nouvelle position. Facile à automatiser : chaque plan déclare son `focus:{x,y}` et un script signale les sauts.
- **Valeurs de plan en 9:16 (OPINION).** Sur un téléphone, le plan large perd les détails. On alterne donc gros plan sur l'objet (bouton, cadran), plan moyen sur la main et l'objet, et plan d'ensemble bref (≤ 1,5 s) seulement pour situer (voiture entière, habitacle). Cela prolonge notre règle « gros plan objet à 0 s ». *Test :* ≥ 60 % de la durée en gros plan ou plan moyen, l'objet clé occupant ≥ 25 % de la surface de l'image.
- **Coupe ou caméra (OPINION).** La coupe sert à changer d'idée. Le mouvement de caméra (push-in lent de 3 à 8 % d'échelle sur 1 à 2 s, ou travelling latéral) sert à garder une idée en la rapprochant, ou à révéler une cause hors champ. Une seule caméra active par plan, toujours avec easing (jamais linéaire).
- **Direction à l'écran (Murch, 2D plane ; OPINION).** Le sens du flux causal (énergie, mouvement de la voiture) reste le même pendant tout le Reel, par exemple de gauche à droite. *Test :* aucune inversion non motivée sur l'ensemble des plans.
- **Profondeur bon marché (OPINION).** 3 couches : un fond flou et sombre, un plan principal net, un premier plan partiel (bord de volant, montant de portière) assombri à 60 %. La parallaxe se fait en faisant bouger les couches à 0,3, 1 et 1,6 fois le déplacement de la caméra. On répond ainsi au problème « schéma, pas monde » : un premier plan coupé par le cadre suggère un lieu. *Test :* ≥ 1 plan sur 2 a un élément de premier plan coupé par le cadre.
- **Flou de mouvement et tremblement (OPINION).** En Canvas, on simule le flou de mouvement en accumulant 4 à 8 sous-images par image (alpha 1/n), uniquement sur les mouvements rapides. Le tremblement de caméra se réserve à un seul impact par Reel (amplitude ≤ 12 px, amorti en 6 à 10 images, piloté par du bruit et non par du hasard brut).

### Gaps
- Je n'ai trouvé aucune étude d'eye-tracking propre au format vertical court ou aux Reels animés.
- Je n'ai pas récupéré de chiffres sur la synchronie attentionnelle (Mital et al. 2011).

## 3. Techniques et bibliothèques côté code : gratuites et licence compatible avec un usage commercial

### Takeaway
Pour une chaîne d'une personne, toutes les briques suivantes sont utilisables en commercial : GSAP (gratuit, plugins compris, depuis le 30/04/2025), Remotion (gratuit pour un individu ou une entreprise de ≤ 3 salariés), Motion Canvas (resté MIT, le passage en GPL a été abandonné), runtimes Rive (MIT). L'éditeur Rive gratuit ajoute un écran de démarrage aux exports runtime. Inutile de changer de moteur : le gain vient de l'easing, du ressort, de la texture et des ombres, réalisables dans notre Canvas actuel.

### Cited Findings
- **GSAP** : Webflow le déclare « 100 % gratuit pour tous » le 30/04/2025, Club plugins compris (SplitText, MorphSVG…), avec une licence standard étendue à l'usage commercial. — [Webflow blog](https://webflow.com/blog/gsap-becomes-free) ; texte de licence : [GSAP Standard "No Charge" License (scancode)](https://scancode-licensedb.aboutcode.org/gsap-standard-no-charge-2025.html). *À vérifier dans le texte :* une clause exclut, de mémoire, les outils qui concurrencent les constructeurs visuels de Webflow. Elle ne nous concerne pas, mais elle n'a pas été confirmée pendant cette session.
- **Remotion** : la licence gratuite couvre les individus, les entreprises à but lucratif de 3 salariés au plus, les associations et l'évaluation. Au-delà, une « Company License » est nécessaire. — [LICENSE.md Remotion](https://raw.githubusercontent.com/remotion-dev/remotion/HEAD/LICENSE.md) ; [FAQ licence](https://www.remotion.dev/docs/license/faq)
- **Motion Canvas** : le passage de MIT à GPL a été proposé le 29/03/2024 puis « reporté indéfiniment » le 04/04/2024. Le mainteneur précise que la licence ne s'applique pas aux œuvres produites (les vidéos restent à leur auteur, commerce compris). — [GitHub discussion #1015](https://github.com/orgs/motion-canvas/discussions/1015)
- **Rive** : runtimes sous MIT, « no royalties, no revenue share, no runtime fees ». — [rive.app/runtimes](https://rive.app/runtimes). L'éditeur gratuit exporte « with a Rive splash screen ». Cadet coûte 17 $/siège/mois (108 $/an) sans cet écran. — [Rive pricing docs](https://rive.app/docs/account-admin/pricing). Rive se pilote dans un éditeur graphique : il sort de notre règle « tout en code », et nous ne l'avons pas testé.

### Inferences
- **Licences non revérifiées pendant cette session (à contrôler avant ajout au tableau du README)** : rough.js, paper.js, two.js, lottie-web, canvas-sketch, perfect-freehand et simplex-noise sont publiées sous MIT d'après le savoir antérieur. Vérifier le fichier LICENSE de chaque dépôt avant de les adopter.
- **Gains en code, du moins cher au plus cher (OPINION) :**
  1. *Bibliothèque d'easing et de ressort* (cubic-bezier, ressort amorti k/c) dans `tools/` : remplace tous les `lerp` linéaires. *Test :* `grep` ne trouve aucune interpolation linéaire non justifiée dans les scènes.
  2. *Grain et texture* : un calque de bruit (simplex ou bruit blanc) à 3–6 % d'opacité, régénéré toutes les 2 images. Il casse l'aplat « vectoriel bon marché » sur fond sombre et limite le banding des dégradés à l'export H.264. *Test :* sur une capture à 100 %, aucun palier de dégradé (banding) visible sur le fond #0E1621.
  3. *Éclairage d'objet* : dégradé radial clair sur la face éclairée, ombre portée douce (shadowBlur et décalage, ou ellipse floue au sol), liseré clair (rim light, crème à 40 %) côté opposé à la lumière. Cela donne « un objet dans un monde » au lieu d'un pictogramme. *Test squint* (voir §6) : l'objet clé est la zone la plus claire ou la plus contrastée quand on plisse les yeux.
  4. *Trait vivant* : perfect-freehand (trait à pression variable) ou rough.js à « roughness » faible (0,3–0,8). Ne pas utiliser rough.js par défaut : le style « croquis » peut accentuer l'effet « schéma ». À tester sur un seul plan.
  5. *Ombrage SDF ou doux* : pour des formes simples (bouton, cadran), un dégradé et un léger flou intérieur suffisent. Le SDF en WebGL ne se justifie pas pour nous.
- **Ne pas migrer de moteur au milieu d'un Reel (OPINION)** : Motion Canvas et Remotion apportent surtout un éditeur de timeline et un rendu. La qualité perçue vient du dessin et de la mise en scène, pas du moteur.

### Gaps
- Je n'ai pas trouvé de vitrine Motion Canvas « polie » vérifiée dans le temps imparti. Le dépôt d'exemples existe : [motion-canvas/examples](https://github.com/motion-canvas/examples/blob/master/README.md).
- Je n'ai pas vérifié la licence de manim (3Blue1Brown, MIT pour la version communautaire selon le savoir antérieur).

## 4. Dessiner mains, voitures, tableaux de bord et boutons : stylisés mais crédibles

### Takeaway
Kurzgesagt décrit son propre procédé : esquisser des métaphores visuelles par scène avant d'illustrer, mélanger de l'aplat 2D avec des éléments 3D, et donner du relief par la lumière. Sur les mains et la crédibilité, je n'ai trouvé que du savoir de métier, sans preuve. La règle la plus utile pour nous : **dessiner la main comme une masse (moufle et pouce), et non comme des phalanges**, et la placer **en contact** avec l'objet (recouvrement et ombre de contact).

### Cited Findings
- **OPINION (procédé décrit par le studio lui-même).** Procédé de Kurzgesagt : recherche, script, puis « after sketching visual metaphors for each scene, artists build the visuals ». Ils combinent « classic 2D flat animation with 3D elements ». La voix donne le timing de l'animation. — [kurzgesagt.org/youtube](https://kurzgesagt.org/youtube/)

### Inferences (toutes OPINION, savoir de métier, non sourcées pendant cette session)
- **Mains (contre l'effet « main robotique ») :** silhouette en moufle (paume et doigts groupés en 1 ou 2 masses, pouce séparé), 3 doigts visibles au plus, aucun cercle aux articulations, doigts effilés avec un bout arrondi. Contact : la main *recouvre* l'objet (dessinée par-dessus, avec le pouce derrière si l'objet est saisi), une ombre de contact sombre (5–10 px, flou) apparaît sous les doigts, et l'objet réagit (bouton enfoncé de 4–8 px, léger squash) à l'image même du contact. *Test :* silhouette noire de la main seule, montrée à 3 personnes : « main humaine » à 3/3. Main et objet : « elle appuie dessus » et non « elle est à côté », à 3/3.
- **Voiture :** construire sur des volumes simples (boîte et cylindres), angle de 3/4 plutôt que profil pur pour suggérer la 3D, roues légèrement elliptiques, reflets en 2 bandes claires sur la carrosserie, ombre au sol. *Test :* reconnue comme « voiture » en silhouette à 128 px de haut.
- **Tableau de bord et boutons :** pictogrammes connus (normes ISO 2575 pour les témoins) plutôt que pictogrammes inventés. Bouton = disque, liseré clair en haut, ombre en bas, symbole gravé. Un seul témoin en orange. Ne pas réinventer l'habitacle à chaque Reel : constituer une **bibliothèque de décors réutilisables** (habitacle, volant, console, compartiment moteur), ce qui répond au problème « décors inventés trop vite ». *Test :* le prochain Reel réutilise ≥ 1 décor existant, et chaque nouveau décor passe le test silhouette avant d'être animé.
- **« Corporate flat » ou style plus riche :** l'aplat pur (le style dit « Alegria / corporate Memphis ») se lit vite mais paraît générique. Ce qui fait « monde » : la lumière directionnelle, la texture, le premier plan, les contours de couleur sombre plutôt que noirs.

### Gaps
- Je n'ai pas récupéré de fils Reddit (r/animation, r/motiondesign) ni d'articles de School of Motion [VENDEUR de formations] dans le budget de recherche.
- Il n'existe pas de source vérifiée sur la norme ISO 2575 dans cette session.

## 5. Preuves sur la qualité visuelle et la performance en format court

### Takeaway
Aucune étude indépendante ne montre que plus de finition donne plus de vues en format court. La seule donnée chiffrée trouvée vient d'un fournisseur et dit l'inverse (le lo-fi gagne de +40 % en vues), mais elle porte sur des marques filmées et non sur de l'animation. Pour un explicatif animé, la finition qui compte est celle qui **accélère la compréhension**, pas l'ornement.

### Cited Findings
- **OPINION / [VENDEUR].** Dash Social, 150 marques, ≈ 2 000 Reels (janvier–septembre 2022) : les Reels lo-fi obtiennent en moyenne environ 40 % de vues et 30 % de portée de plus que les hi-fi. Aucune méthode de sélection ni aucun test de significativité n'est donné. Il s'agit de vidéo filmée de marques. — [Dash Social](https://www.dashsocial.com/blog/lo-fi-vs-hi-fi-video-performance)
- **PROUVÉ (apprentissage, pas rétention de plateforme).** Le signalement améliore l'apprentissage, d = 0,38. — [Alpizar et al. 2020](https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/A-meta-analysis-of-signaling-principle-in/99900601052901842)

### Inferences
- « Lo-fi gagne » veut dire « authentique et humain gagne contre la pub léchée ». Pour une animation, le pendant n'est pas « moche » mais « clair et avec une personnalité ». Le seuil de finition suffisant : **les 3 images clés passent le test d'1 s sans texte et le squint test**. Au-delà, l'effort supplémentaire n'est pas démontré.
- *Test au niveau de la chaîne :* comparer la rétention à 3 s (Instagram Insights) entre le prochain Reel « fini » (éclairage, grain, mains en moufle) et la médiane des 5 précédents. C'est un seul point de mesure, à lire avec prudence.

### Gaps
- Je n'ai trouvé aucune donnée Meta ou Instagram publique sur l'effet de la qualité de production d'animations sur la rétention.
- Le mémoire d'Essex (2026) trouvé en recherche n'a pas été lu : [Bai, thèse](https://repository.essex.ac.uk/43953/1/phd_thesis_bai_20261005.pdf).

## 6. Grille de contrôle pratique par image et par plan

### Takeaway
La grille rassemble des tests rapides et binaires. On peut en automatiser la moitié : contraste, nombre d'éléments en mouvement, saut du point d'intérêt.

### Cited Findings
- Le principe du signalement (guider l'œil vers l'élément pertinent) fonde les tests 3 et 4. — [Boucheix et al.](https://tecfa.unige.ch/tecfa/teaching/methodo/boucheix-lowe2012.pdf) ; [Alpizar et al.](https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/A-meta-analysis-of-signaling-principle-in/99900601052901842)
- La continuité aux coupes fonde le test 6. — [Smith & Henderson 2008](https://bop.unibe.ch/JEMR/article/view/2264)

### Inferences (grille proposée ; seuils = OPINION, à calibrer)
1. **Test silhouette** : toutes les formes remplies en noir sur blanc. L'action reste nommable. Réussi / raté.
2. **Squint test** : flou gaussien de 20 px (ou image réduite à 1/8). La zone la plus contrastée est l'objet clé. Réussi / raté.
3. **Test vignette** : image réduite à 270×480 (taille d'une vignette du fil), vue à 40 cm. Objet et action reconnus.
4. **Test 1 seconde sans texte** (règle existante) : 3 personnes naïves voient l'image clé 1 s. 2 sur 3 disent l'objet et l'action.
5. **Contraste** : objet clé contre fond ≥ 4,5:1 (seuil WCAG du texte, pris comme repère), texte ≥ 7:1. Pour mémoire, la crème #F4F1EA sur #0E1621 donne environ 16:1, mais l'orange #FF6B1A sur #0E1621 n'atteint qu'environ 6–7:1 (calcul approximatif, à vérifier par script).
6. **Saut du point d'intérêt** à la coupe : < 15 % de la hauteur de l'image, sinon il faut un mouvement qui guide l'œil.
7. **Un seul mouvement principal** pendant la phrase clé.
8. **Aucune interpolation linéaire visible** (scruter les départs et les arrivées).
9. **Main en contact** : recouvrement, ombre de contact et réaction de l'objet à la même image.
10. **Zone sûre Reels** : rien d'essentiel dans les ≈ 250 px du bas ni dans les ≈ 220 px du haut (interface Instagram). Valeurs approximatives, non sourcées ici.

### Gaps
- Les zones sûres exactes de l'interface Instagram Reels en 2026 n'ont pas été vérifiées.
- Il manque une validation empirique des seuils (15 %, 4,5:1) pour la vidéo courte animée.
