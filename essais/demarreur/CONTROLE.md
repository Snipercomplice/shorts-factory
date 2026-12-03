# Contrôle · Reel « dix secondes de démarreur, pas plus » (en_ep112_crankten) · v1, 3/12/2026

Brouillon contrôlé : `/mnt/project-files/videos/demarreur/Demarreur_v1_brouillon.mp4` (27,6 s, 1080×1920, 30 i/s, voix Kore prise C, bruitages Mixkit). Pas d'export officiel : `tools/export.sh` refuse tant que `aveugle.json` n'est pas à `"ok": true` (voir R25).

**État : ABANDONNÉ (3/12, vers 20:25 Bruxelles).** Reprise v2 demandée par le coordinateur : ouverture et fin refaites dans l'habitacle, à la place du conducteur (pare-brise givré, phares qui pulsent sur la neige à chaque compression, voyant de batterie, la patte qui tient la clé sur START, les yeux du raton dans le rétro ; à la fin la clé revient, le voyant s'éteint, les essuie-glaces balaient le givre). Plus aucun plan extérieur ; montage en coupes franches (habitacle large → serré clé et voyant → moteur → serré démarreur → moteur → habitacle), 4 coupes contre 5 pour la pince et 2 pour les câbles. Brouillon : `/mnt/project-files/videos/demarreur/Demarreur_v2_brouillon.mp4`.

Pourquoi il ne sort pas (barre câbles-pince, image) : test à l'aveugle (`aveugle.json`, juges neufs ; Gemini non lite en quota) : l'ouverture et le gros plan moteur passent ; la fin, qui porte le geste réussi (le moteur part), échoue trois fois sur trois dessins (lue « intrus dans le rétro », puis « panne de batterie »). Une fin qu'on ne comprend pas en image seule est sous la pince et les câbles, qui finissent sur un résultat évident. Règle de h (3/12 19:11) : en dessous sur un axe = ne sort pas.

Leçon : un « ça a marché » se dessine mal depuis l'habitacle (un moteur qui tourne n'a pas de signe propre vu de dedans) ; la fin d'un Reel de geste doit se jouer là où l'effet se voit (le pot qui fume, l'objet qui bouge), pas là où l'on est assis.

## Sujet et choix (autonomie, h 3/12 17:58)
- Famille qui a gagné : batterie (pince 158 k vues IG, câbles 25 k ; `mesures/stats_reels.csv`). Geste ordinaire qui tourne mal : un matin de gel, le moteur tourne sans partir et on garde la clé tournée. Pas de niche (toute voiture à démarreur, par temps froid). Pitch : `editorial/selection/2026-12-03_demarreur_dix_secondes.md`.
- Source primaire lue le 3/12 (PDF officiels Ford, lus par un agent de lecture de pages, citations courtes) : supplément diesel Ford 2011, « Cold weather starting », p. 9, et 2008, p. 12 : « Do not crank the engine for more than 10 seconds as starter damage may occur. » ; « If the engine fails to start, turn the key to 3 (off) and wait 30 seconds before trying again. » Même texte dans le manuel Ford Escape 2e génération (« 10 seconds at a time »). Mécanisme (échauffement) : Capitol Toyota, centre de service (2/3/2020) : « could actually cause it to overheat and sustain damage » ; batterie froide « may have lost as much as 60 percent of its starting power ». Le film dit « Ford's manual » pour la règle ; l'échauffement repose sur un concessionnaire (source secondaire), à dire dans la légende.
- Procédés : trois-reponses-du-sujet, geste-de-la-semaine, gros-plan-objet-0s, relance-mi-film, transformation-suit-la-cause.

## Barre câbles-pince (h 3/12 19:11) · `barre_cables_pince.jpg`
| Axe | Constat | Verdict |
|---|---|---|
| Image | Le gros plan batterie + démarreur (8,5 à 24 s) reprend le dessin du Reel des câbles à grande échelle : jauge, bornes, couronne, démarreur qui rougit, braises ; il tient à côté. Les plans extérieurs (0 à 7 s, 24 à 27,6 s : berline de profil, raton dans la vitre) sont plus pauvres que la pince et les câbles, qui restent toujours en gros plan sur un objet détaillé éclairé par une lampe ; la vitre et le raton se lisent mal au téléphone. | **en dessous** (extérieurs) |
| Son | Voix Kore (3 prises, C retenue), bruitages Mixkit réels (démarreur qui tourne sans partir, démarrage, trousseau, vent d'hiver, tic d'horloge, souffle) ; −14,4 LUFS comme la pince (−13,8) et les câbles (−14,2) ; fond −16,8 dB sous la voix. Aucune oreille humaine ne l'a entendu. | au niveau sur la mesure, non entendu |
| Rythme | 0 coupe franche (caméra qui glisse dans un plan unique) contre 5 pour la pince et 2 pour les câbles ; une chose change toutes les 1 à 2 s (compteur, jauge, chaleur, retour en arrière). | au niveau, à confirmer à l'oreille |
Ce qui manque pour sortir : refaire l'ouverture en gros plan intérieur (la clé, le voyant, la patte, le givre du pare-brise) au lieu du profil extérieur, et la fin sur la vapeur du pot en gros plan ; puis un test à l'aveugle passé avec un juge non « lite ».

## Règles du film (`editorial/regles_film.json`)
| Règle | Constat |
|---|---|
| R01 | fait : la fenêtre du conducteur (on vit l'échec avec lui), le profil dans l'allée (la voiture qui tremble dans le froid), le gros plan sous le capot (là où se joue la cause), retour au profil pour la vapeur du pot quand le moteur prend. |
| R02 | fait : `comparaison_gagnants.jpg` (pince, garage, rétro dégivrage) et `barre_cables_pince.jpg`. verdict : au niveau pour le gros plan ; les plans extérieurs restent sous la pince et les câbles (voir la barre) : le film ne part pas pour cette raison. |
| R03 | fait : à 0,5 s, le raton crispé au volant, voyant de batterie rouge, la voiture tremble ; la question (pourquoi ça ne part pas ?) reste ouverte jusqu'au gros plan. |
| R04 | fait : orange sur la jauge, le démarreur chaud et les mots clés ; fond de nuit. |
| R05 | fait : au plus le sous-titre et le compteur de secondes. |
| R06 | fait : 10 s et 30 s lus dans les manuels Ford (voir plus haut) ; l'échauffement vient d'un concessionnaire, dit dans la légende. |
| R07 | fait : aucune consigne d'envoi ni destinataire. |
| R08 | fait : narratrice en « je », prise C non accélérée ; silences insérés au montage seulement. |
| R09 | fait : voyant de batterie dessiné comme le vrai (pictogramme + et −), clé et volant ; aucune température dite. |
| R10 | fait : raton de la série, pas de bruitage enfantin (tout Mixkit). |
| R11 | fait : planches à 10 images autour du clic (14,3 s), du retour en arrière (16,3 s) et du démarrage (24,1 s) regardées sur le rendu ; `tools/oeil.py` : 1,1 à-coup et 3,6 sauts par 10 s. |
| R12 | fait : `ecoute.txt` (0 bloquant, 9 à revoir : choc du démarrage sous 300 Hz, contraste +5 dB) ; aucun média CC BY, licence Mixkit lue (`episodes/en_ep112_crankten/sons.json`) ; pas de musique. |
| R13 | fait : fin sur le moteur qui prend, vapeur et phares, plus lumineuse que l'ouverture. |
| R14 | fait : 1 sujet (fort à 55 %), 2 ouverture à 0 s mais contre-pied à 7,1 s (« That's how starters die ») au lieu d'avant 5 s, 3 croyance jouée (je garde la clé), 4 relance au clic à 14,3 s (52 %), 5 geste à 23,6 s puis fin, 6 voix Kore, Mixkit. |
| R15 | fait : h a levé la règle le 3/12 18:31 (« Oui, publie seul ») ; nouvelle pause du 3/12 18:54 respectée : rien n'est programmé. |
| R16 | sans objet : sujet choisi seul (autonomie du 3/12 17:58), pas de pitch soumis à h. |
| R17 | fait : la patte sur la clé à 0 s, la clé coupée à 20,3 s (trousseau), le nouvel essai. |
| R18 | fait : jauge de batterie et compteur de secondes, couleur du démarreur. |
| R19 | fait : « + », « − », « 12V » ; aucune étiquette de pièce écrite (le démarreur est nommé par la voix). |
| R20 | fait : la tôle s'ouvre puis le gros plan montre batterie, câble, démarreur et couronne. |
| R21 | fait : `contraste_pic.py` au démarrage : luminance ×1,66, mouvement ×7,1 (repère ×15, à revoir) ; `spectateur.py` non passé (torch absent dans ce conteneur). |
| R22 | fait : couverture non encore rendue ; `publication.json` écrit sans série (hors série). À faire avant toute sortie. |
| R23 | fait : trois prises Kore (A 30,6 s, B 26,3 s, C 27,8 s) mesurées (débit, étendue de hauteur, mots) ; B coupe la phrase au mauvais endroit (« drains a battery. The cold… »), A trop lente ; C retenue. Pas envoyées à h (autonomie). |
| R24 | fait : décor neuf (allée au petit matin) : `images_cles.jpg` à côté de la pince et du rétro. verdict : au niveau pour le gros plan, en dessous pour l'extérieur (même réserve que R02). |
| R25 | v2 : 2 sur 3 avec des juges neufs (fin ratée trois fois), voir l'état en tête. v1 : passé 3 sur 3 à 18:00 sur l'avant-dernière version ; repassé à 18:28 sur la version finale avec les seuls modèles « lite » disponibles (quota) : 1 sur 3. Bloquant tant qu'il n'est pas repassé. |
| R26 | fait : `attention.py` 0 bloquant (avertissement : 26,2-27,6 s, ralenti seul en fin de film). |
