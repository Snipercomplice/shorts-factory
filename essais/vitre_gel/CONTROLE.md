# Contrôle · « la vitre qui redescend toute seule quand il gèle » (en_ep106_windowbounce) · 27/11/2026

Demande de h (27/11, 00:20 Bruxelles) : « essayons un reel à ta manière avec notre moteur ». « À ta manière » = le schéma tiré de l'audit du 26/11 ; « notre moteur » = la chaîne Canvas du dépôt (confirmé à h à 09:04). Pitch `editorial/selection/2026-11-27_vitre_gel.md` accepté par h (« Oui vitre », carte de décision, 09:40).

Film : `film.html` (27,3 s, 30 i/s, 1080×1920), un seul plan continu, un seul lieu.
- Voix : `voix/voix_montee.wav`, prise C (Kore, Gemini TTS style vide, modèle gemini-3.8-flash-tts), montée par `voix/montage.py C`. Seuls les silences sont resserrés, sans accélération. Les prises ont été enregistrées depuis un autre projet (`voix/prises.sh`) : celui-ci n'a pas la clé Gemini.
- Son : `son.py`, entièrement synthétisé (les packs Mixkit de `/mnt/project-files/son/` n'existent pas dans ce projet) ; partition : `timeline.json` ; images clés : `img/`, rendues sans sous-titres ; planches : `planches.py`.

**État : publié sur feu vert de h (27/11 14:39 « tu peux le publier », confirmé 14:42 malgré l'avis du relecteur).** R25 levé par accord de h ; relecteur séparé : fil « Relire l'aperçu vitre au gel » (déconseillait la sortie : vitre qui redescend peu lisible sans le son à 2 s, fin sans changement visible).

Procédés : gros-plan-objet-0s, geste-de-la-semaine, partage-cest-fou, transformation-en-direct, nuit-eclairee-par-objet, main-dans-le-geste, partition-a-la-seconde. Le brief est dans PROCEDES.md. Pièges évités :
- pause-sans-rien : les secondes 2 à 4 étaient presque immobiles au premier rendu (`controle_film.py`) ; un second rebond joué pendant « and my window goes back down », la barrière qui se lève et un appel de phares les remplissent.
- schéma technique : la preuve reste dans la scène (les grains de glace du bord deviennent quatre doigts), aucune coupe d'objet.

## Le schéma, écrit avant production et relu sur le film (registre prospectif, Reel 1 sur 20)
- Image à 0 s : gros plan du bord de la vitre, éclairé par la borne à tickets. Tenu : la tranche de la vitre est le seul orange du décor dès la première image.
- Transformation visible : à 0,55 s la vitre passe de « presque fermée » à « redescendue d'une main », rejouée à 3,2 s puis à 7,1 et 7,6 s sous son doigt ; à 23,1 s, commande tenue, elle passe d'« ouverte » à « plaquée dans le joint ». Tenu.
- Carton-titre : aucun. Thème d'hiver : oui. Publication isolée (pas d'autre Reel dans les 12 h) : à tenir à la programmation.

## Partition (chaque phrase, son image, et de quelle image elle naît)
| t (s) | voix | image | naît de |
|---|---|---|---|
| 0-1,5 | « It's freezing, » | Vu de sa place : la vitre finit de monter, bute sur le joint givré à 0,55 s (éclats de glace, secousse) et redescend d'une main. La moufle tient le ticket, la borne éclaire la tranche de la vitre. | — (objet en gros plan, lumière d'objet à 0 s) |
| 1,5-5,3 | « I just grabbed my ticket, and my window goes back down. » | La barrière se lève, le voyant passe au vert (1,5 s). Sur « and », elle rappuie : la vitre remonte, bute à 3,2 s et redescend pendant la phrase. Appel de phares derrière à 4,3 s. | la vitre ouverte (même plan) |
| 5,5-6,0 | « By itself. » | La neige entre par l'ouverture, son souffle se voit. | — |
| 6,4-9,5 | « I tapped it again. And again. I thought the motor was dying. » | La caméra descend vers la commande. Deux appuis, deux rebonds (7,1 et 7,6 s : elle retape avant la fin de la redescente, la vitre repart d'où elle est). Deux coups de klaxon et deux appels de phares sur « thought ». | les rebonds du début |
| 9,6-15,4 | « The motor's fine. My car feels ice on the seal, and thinks something's trapped. Like my fingers. » | Gros plan sur le bord : la vitre monte lentement, la glace du bord touche celle du joint à 12,5 s (pulsation orange), le moteur force et la vitre tremble. Les quatre gros grains de glace se cernent d'orange puis deviennent quatre doigts et une main : ce que la voiture croit sentir. Elle relâche à 15,4 s. | la butée (glissé continu vers le détail) |
| 15,7-18,3 | « So I knock the ice off. Hands clear. » | La moufle balaie le bord de la vitre, les grains tombent un à un ; la main se retire. | les grains de glace de la preuve |
| 18,5-23,0 | « Then I pull the switch and hold it. Now it won't stop for anything. » | La commande est tirée (anneau orange tant qu'elle est tenue), la vitre remonte ; gros plan : elle pousse dans le givre du joint. | la commande des appuis ratés |
| 23,1-27,3 | « Closed. I almost booked a mechanic. » | Clac : seul éclair du film, le cadre s'ouvre d'un coup, le dehors se tait. La voiture repart, la borne et la barrière glissent vers l'arrière, des voitures garées passent. | la fermeture |

## Écarts au pitch (R16, signalés à h dans le message d'envoi)
- **Durée et mots.** Le pitch annonçait 27-31 s et 65-80 mots ; le film fait 27,3 s et 72 mots (`editorial/en_vigueur.json` interdit plus de 72 mots). Trois répliques raccourcies : « So I knock the ice off. Hands clear. », « Now it won't stop for anything. », « Closed. I almost booked a mechanic. ».
- **Barrière.** Le pitch la levait à la fin. Elle se lève à 1,5 s, dès le ticket pris, comme dans la réalité : cela pose l'enjeu (on l'attend, on klaxonne). La fin devient la voiture qui repart.
- **Second rebond à 3,2 s.** Ajouté pour remplir les secondes 2 à 4 ; le pitch prévoyait un seul rebond avant 1,5 s puis un rappel vers 6 s.
- **Preuve ralentie.** Un vrai antipincement inverse en une fraction de seconde. Le gros plan tient le contact 2,9 s pour laisser voir les doigts : c'est une vue ralentie, la voix ne dit aucune durée.
- **Fin.** 4,2 s entre la fermeture et la dernière image (repère de la recette : 1,5 s) : l'aveu est dit pendant que la voiture repart.
- **Demi-phrase de sécurité.** « Hands clear. » avant le geste et « it won't stop for anything » pendant : la limite est dite deux fois, la légende la répète.

## Limites à connaître
- Vitres à montée automatique par impulsion seulement ; le geste exact varie d'une marque à l'autre (durée de maintien, nombre d'essais) : dit dans la légende.
- Un des deux vérificateurs du pitch avait refusé le sujet : le geste revient à passer outre une sécurité. Le film répond par « Hands clear » et par la légende.
- Sources BMW iX et Ford F-150 lues seulement en résumé : non citées dans la légende.
- Météo : `tools/meteo_public.py --condition froid` (lancé depuis l'autre projet le 27/11) donne 10 à 30 % du public du 27/11 au 03/12, aucun jour au seuil de 40 %.

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : Un seul plan vu de sa place, parce que toute l'histoire tient sur un bord de vitre. La caméra descend vers la commande quand elle retape, monte en gros plan sur le joint quand la voix dit ce que la voiture sent, revient large pour le balayage (il faut voir la main et la glace tomber), repart en gros plan pour la poussée finale, puis s'ouvre d'un coup à la fermeture pour montrer la voiture qui repart. |
| R02 | fait : comparaison_gagnants.jpg met la pince (155 k), le garage (103 k) et le rétro dégivrage (48 k) à côté de 0,5 / 1,2 / 14,9 / 16,7 / 25,2 s. Décor détaillé et éclairé par un objet (borne, écran, voyant), givre, neige, moufle qui agit, comme le rétro dégivrage. Plus froid et plus monochrome que la pince et le garage ; la main fantôme de la preuve est un tracé simple. verdict : au niveau, avec ces deux réserves. |
| R03 | fait : À 0,5 s, la vitre, la borne éclairée et la moufle au ticket remplissent le cadre au-dessus du cinquième bas ; la vitre bute à 0,55 s. La question (pourquoi redescend-elle ?) reste ouverte jusqu'à 12,5 s. |
| R04 | fait : Orange sur la tranche de la vitre, la pulsation au contact, les doigts fantômes, l'anneau de la commande tenue et les mots clés des sous-titres. Fond de nuit. Le rouge de la manche et de la barrière n'est pas de l'orange. |
| R05 | fait : Un seul élément de texte : les sous-titres mot à mot. |
| R06 | fait : Mazda CX-5 « Jam-safe Window », Volvo EX30 « Pinch protection », Kia « Automatic reversal », Mercedes Sprinter 907 : lus mot pour mot le 27/11, citations dans `episodes/en_ep106_windowbounce/publication.json`. Le film ne dit aucun chiffre. « It won't stop for anything » : Kia (« will not operate again ») et Mercedes (« does not react »). |
| R07 | fait : Aucune consigne d'envoi ni d'abonnement, ni dans le film ni dans la légende. L'essai « Comment GUIDE » (h 26/11) n'est pas appliqué : à trancher par h. |
| R08 | fait : Narratrice en « je » qui avoue (« I almost booked a mechanic »). Gemini TTS style vide, sans accélération ; `montage.py` ne coupe que dans les silences (chaque mot vérifié sur du son). |
| R09 | fait : Commande de vitre à bascule sur la portière, borne à tickets (écran, fente verte, bouton), coffre de barrière à voyant rouge puis vert, lisse rayée. Aucune température. |
| R10 | fait : Pas de mascotte ni de visage. Sons secs : glace qui craque, moteur de vitre, relais, klaxon, clac de fermeture. |
| R11 | fait : `tools/controle_film.py` : aucune image figée de plus de 0,5 s, aucune seconde presque immobile. `tools/oeil.py` : 0 à-coup et 4,8 sauts de regard pour 10 s (repères 1 et 4), vitesse p95 3,4 ; quatre des treize sauts sont le pic voulu de la fermeture (23,1-23,6 s), sans eux 3,3. Planches regardées autour des rebonds, de la preuve et de la fermeture. |
| R12 | fait : `tools/ecoute_mix.py` : 0 bloquant, 5 à revoir. −14,1 LUFS, crête vraie −2,9 dBTP. Fond à −14,7 dB sous la voix (cible −20, non atteinte pendant la montée finale à 20 et 22 s). Les écarts de synchro signalés sur deux rebonds sont l'attaque d'un mot de la voix. Aucune musique du commerce, aucun enregistrement : nappe de deux accords et bruitages synthétisés dans `son.py`. |
| R13 | fait : La fin ferme la vitre de l'ouverture avec le seul éclair du film, coupe le bruit du dehors et fait repartir la voiture. `tools/contraste_pic.py` à 23,13 s : voir R21. |
| R14 | fait : 1) sujet : « ta voiture prend la glace pour tes doigts », test du téléphone noté à 55 % au pitch ; 2) moment : barrière de parking un soir de gel, problème en cours à 0,55 s ; 3) croyance : « I thought the motor was dying », 8,0-9,5 s ; 4) preuve : la vitre change d'état deux fois (bute et force à 12,5 s, relâche à 15,4 s) ; 5) geste : glace tombée à 16,2-17,2 s, commande tenue à 18,9 s, fermée à 23,1 s (85 % du film), coupe 4,2 s après ; 6) peau : voix Kore, décor de nuit, son synthétisé. |
| R15 | fait : Aperçu envoyé à h le 27/11 ; rien n'est programmé, aucun feu vert demandé avant sa réponse. |
| R16 | fait : Première phrase du pitch mot pour mot. Écarts écrits ci-dessus et dans le message d'envoi. |
| R17 | fait : La moufle balaie le bord de la vitre en plan rapproché (16,2-17,2 s) ; l'autre moufle tire et tient la commande (18,9-23,6 s). |
| R18 | fait : La tranche orange de la vitre est le repère : sa hauteur dit où en est le problème. Pendant le maintien, un anneau orange entoure la commande. |
| R19 | sans objet : Aucune pièce à nommer, la vitre, le joint et la commande se lisent seuls. |
| R20 | sans objet : Rien à montrer en coupe ; la preuve se joue dans la scène (les grains de glace deviennent des doigts). |
| R21 | fait : `tools/contraste_pic.py` à la fermeture : luminance ×1,69 sur la médiane (repère ×1,4 : atteint) ; mouvement ×9,5 sur la médiane et ×15,1 sur les 5 s d'avant (repère ×15 sur la médiane : non atteint, 1 point à revoir). `tools/attention.py` : 0 bloquant. `tools/spectateur.py` non lancé : son modèle de transcription ne se télécharge pas dans ce projet. |
| R22 | fait : Couverture réglée dans publication.json (image à 1,2 s, « WINDOW GOES / *BACK DOWN?* ») ; hors série, donc pas de repère UH #N. L'image couverture.jpg se fabrique à l'export officiel. |
| R23 | fait : Trois prises : voix/prise_B (Kore, 35,2 s), prise_C (Kore, 27,3 s), prise_D (Callirrhoe, 26,1 s), 72 mots entendus sur 72 dans chacune. Whisper entend « think » pour « thinks » dans les trois (le « s » se fond dans « something's »). Montage sur C : voix de la chaîne, débit naturel ; B est trop lente, D change de voix. Les trois sont envoyées à h, qui choisit à l'oreille. `tools/spectateur.py prises` non lancé (même raison que R21). |
| R24 | fait : images_cles.jpg pose l'ouverture (0,5 s), le temps fort (14,9 s) et la fermeture (23,2 s) à côté de la pince et du rétro dégivrage. Après la première comparaison, la vitre a été rendue givrée (on ne lisait pas qu'elle descendait), la tranche éclairée épaissie et le cadrage des gros plans remonté. verdict : au niveau, avec les réserves de R02. |
| R25 | fait : accord de h : « justement, c'est peut-être tes freins qui font que tu ne fais pas de super bons reels non ? publions-le, et voyons » (27/11 14:42 Bruxelles), après le verdict du relecteur séparé (« en dessous du rétro dégivrage »). Juge aveugle non lancé. |
| R26 | fait : `tools/attention.py` : 0 bloquant ; un passage calme de 1,3 s dans les 3 dernières secondes (exemptées), pendant que la voiture repart. |
