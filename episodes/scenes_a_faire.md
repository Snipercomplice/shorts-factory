# Scènes à dessiner (file de la bibliothèque flat2d)

Écrite par la routine quand elle publie malgré un P0 « scène absente » (consigne point 5 a) ; lue par la routine du
lendemain, qui dessine la **première ligne non cochée** avant de produire (consigne point 1 bis), dans la limite de
tokens. Une ligne = une scène : nom proposé, ce qu'on doit VOIR (le verbe de la voix), épisode qui l'a demandée.
Une scène faite : cocher `[x]`, ajouter la date et le commit, la décrire dans `studio/flat2d/SCENES.md` §1.

- [x] `brakefluid` : liquide de frein dans le circuit, bulles de vapeur qui apparaissent quand il chauffe, la pédale qui s'enfonce sans freiner (`boil_at`) · ép. 17 (freins en descente), 31/10 · FAIT 1/11 (routine, PR « scène brakefluid »)
- [x] `top` en mode ABS : la voiture vue de dessus s'arrête AVANT l'obstacle sans régler `y_start`/`dec` à la main (`stop_before`) · ép. 18, 31/10 · FAIT 2/11 (routine) : `stop_before` (px ou true = 70), décélération calculée, vérifié jour/nuit/flip/2 voies
- [ ] `top` route mouillée : pellicule d'eau et gerbes vues de dessus (`wet`) · ép. 18 (pneus usés sous la pluie), 31/10
- [ ] `dash` : tableau de bord de nuit vu du conducteur, compteurs numériques allumés, commande des phares OFF / AUTO qui tourne (`switch_at`), lueur des feux de jour sur le capot · ép. 21 (feux arrière éteints), 1/11
- [ ] `street` vitrine : voiture garée de nuit devant une vitrine, son reflet montre l'arrière noir puis les feux arrière allumés (`window: true`, `tail` keys) · ép. 21, 1/11
- [x] `personnage` : narrateur 2D récurrent (mécano ou animal) qui VIT la scène (geste, réaction, regard caméra), poses réutilisables, voix hors champ · essai radical n° 1 (`recherche/veille/ESSAIS.md`), validé par h 1/11 · FAIT 1/11 (fil Fable « Créer le personnage 2D narrateur ») : raton laveur mécano « UH », scène `personnage` + médaillon `perso` sur tout plan, SCENES.md §4
- [ ] `cylinder` : cylindre en coupe (piston, soupapes, bougie) ; l'étincelle allume le mélange au bon moment, puis `knock_at` : le mélange explose AVANT l'étincelle (cliquetis, flash orange) ; deux gouttes REGULAR / PREMIUM côte à côte qui brûlent pareil (`split`) · ép. 22 (premium), 1/11 · demandé par 3 juges (planche, vidéo, contradicteur : « montrer le piston dès 0 s »)
- [ ] `windshield` : pare-brise givré vu de face (rue de nuit derrière), bouilloire qui verse, vapeur, fissure qui court depuis un petit impact (`crack_at`) ; le raton dans la gerbe (`splash` water) · sujet `windshield` (file des sujets), 1/11
- [ ] `pickup` : pickup de profil sur route, bulle d'air qui tourne dans la benne et filets d'air au-dessus ; hayon qui s'ouvre (`tailgate_at`), la bulle disparaît, filets qui frappent la benne · sujet `tailgate`, 1/11
- [ ] `tank` : réservoir de voiture en coupe, pompe immergée ; le niveau baisse (`level_at`), la pompe découverte vire à l'orange · sujet `lowfuel`, 1/11
- [ ] `pinch` (test du pincement) : gros plan de deux doigts qui pincent la sangle à l'épaule ; avec manteau, la sangle se plie entre les doigts (le jeu se voit) ; sans manteau, les doigts glissent. Ép. 23 doudoune (manque relevé 4 tours sur 5 par le juge planche), sert à tout sujet ceinture/siège enfant. 1/11.
- [ ] `split` (écran partagé avant/après) : deux moitiés verticales synchronisées, même plan, une variable change (avec/sans manteau, pneu neuf/usé…), étiquettes en haut. Ép. 23 (écart à la référence cité à chaque tour : standard des vidéos de sécurité virales). 1/11.
