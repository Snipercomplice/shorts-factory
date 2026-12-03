# Contrôle · « coup de fatigue : la vitre ouverte ne réveille pas » (en_ep113_drowsy) · 3/12/2026

Numéro 113 (108 était pris par le pot, 112 par le démarreur). Lot 04, n° 2, choisi par Claude seul (règle AUTONOMIE, h 3/12 17:58). Pitch, sources mot pour mot et script :
`editorial/selection/2026-12-03_coup_de_fatigue.md`. Film : `film.html` (27,27 s à l'export, 30 i/s, 1080×1920), un lieu (la place du
conducteur, de nuit), un changement de point de vue (la vue d'en haut de la relance), l'aire de repos à la fin.
- Voix : Kore, prise D (style « quick, tense »), `voix/voix_montee.wav` par `voix/montage.py D` ; prises B et C plus lentes (31 s). Minutage des mots : faster-whisper small (`voix/mots_*.json`).
- Son : `son.py`, uniquement des enregistrements Mixkit (13 sons, provenance `episodes/en_ep113_drowsy/sons.json`), règle de h du 3/12 18:54 (« Ya pas de voix ? Les bruitages sont horribles? »). Aucun son de synthèse.
- Images clés : `img/` (hors dépôt, copie dans `/mnt/project-files/videos/coup_fatigue/img/`) ; comparaison : `comparaison_gagnants.jpg` (câbles, pince, ce film).

**État : non programmé. Sorties en pause depuis le pot (h 18:55) ; la barre câbles-pince (h 19:11, PR #645) n'est pas atteinte sur l'image (voir R02). Film déposé pour que h le voie.**

Procédés : accroche-trois-fonctions, relance-mi-film, connu-puis-chiffre.

## Barre câbles-pince (h 3/12 19:11) : en dessous
- **Image : en dessous.** Les câbles et la pince remplissent le cadre d'un objet éclairé, chaud, détaillé (batterie, pinces, neige), lisible au premier coup d'œil. Ici la nuit est sombre et plate, le bas du cadre est occupé par le moyeu du volant, les bras sont des manches grises sans détail, l'objet du geste (la commande de vitre, le bouton de radio) reste petit. Le visage du raton dans le rétroviseur (ajouté après le premier test à l'aveugle) donne enfin quelqu'un en difficulté, mais l'ensemble n'a pas le niveau de dessin des deux gagnants.
- **Son : au niveau probable**, non entendu par Claude : vrais sons Mixkit (route, moteur de vitre, air froid, radio « The Long Road », battement de cœur, clignotant, gobelet, réveil), voix Kore. `ecoute_mix.py` : 0 bloquant. Point faible : la bande rugueuse est faite d'un moteur de quad haché à 80 Hz (Mixkit n'a pas de bande rugueuse).
- **Rythme : au niveau** : 27,35 s, 53 mots, contre-pied « Didn't matter. » à 6,4 s (repère : avant 5 s, raté de 1,4 s), relance à 40-57 %, geste à 71 %, coupe 1,6 s après le dernier mot.

## Test d'image à l'aveugle (R25)
Deux juges, trois images (0,7 s, 16,9 s, 26,4 s), sans texte ni son ; `aveugle.json` garde le dernier passage Gemini.
- Gemini (`tools/lisibilite_aveugle.py`, seul `gemini-3.5-flash-lite` a répondu) : 0 sur 3 au premier passage (« no one visible ») ; après le visage dans le rétroviseur : qui et où compris, le « quoi » refusé sur les trois.
- Sous-agents Claude neufs (protocole de `essais/pot_neige/aveugle.json`, consigne DECRIRE mot pour mot) :
  - 0,7 s : « A sleepy or tired raccoon is driving at night, which suggests a funny or cautionary drowsy-driving story. » **compris** ;
  - 16,9 s (l'explication : les yeux se ferment malgré la radio et l'air) : « A raccoon is calmly driving through the night listening to music » **non compris**, trois versions de suite. Les yeux fermés avec la musique se lisent « détendu ». C'est l'image qui porte la phrase « Cold air and loud music don't keep you awake » : en mouvement, la dérive et la voix la portent ; seule, elle ment ;
  - 26,4 s : « Time is up: the alarm has gone off […] parked near a blue parking sign » **compris** (le café n'est pas nommé).
- Verdict : 2 sur 3. R25 non tenu.

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : vue du conducteur parce que l'histoire est ce que vit celui qui s'endort (paupières, route qui dérive, sa patte sur la vitre et la radio) ; vue d'en haut à la relance parce que la distance parcourue endormi ne se voit que de haut ; retour au siège pour l'explication ; l'aire pour le geste. |
| R02 | fait : `comparaison_gagnants.jpg` pose 0,7 / 8,6 / 16,9 / 26,4 s sous les câbles (24 k) et la pince (158 k). verdict : en dessous (image sombre et plate, bas du cadre vide, bras sans détail, objets du geste petits ; voir la barre ci-dessus). |
| R03 | fait : à 0,5 s la route de nuit, le raton qui bâille dans le rétroviseur, les paupières lourdes en haut du cadre, au-dessus du cinquième bas ; la question (va-t-il s'endormir ?) reste ouverte jusqu'au noir de 6,8 s. |
| R04 | fait : orange sur les barres de la radio, la commande de vitre au moment de l'appui, le minuteur et les mots clés. Fond de nuit. |
| R05 | fait : sous-titres, plus un repère à la fois (« 100+ YARDS » dans la vue d'en haut, puis le minuteur 20:00). |
| R06 | fait : CDC, NHTSA et État de New York lus le 3/12, citations dans le pitch et `publication.json` ; « over a hundred yards » = NHTSA « more than 100 yards » à 55 mph (calcul : 4 s = 108 yards). |
| R07 | fait : aucune consigne d'envoi ni d'abonnement. |
| R08 | fait : narratrice en « je », Kore prise D, 53 mots en 25 s de parole (2,1 mots/s avec les silences voulus), sans accélération. |
| R09 | fait : commande de vitre, autoradio, commodo, compteurs, panneau P et téléphone dessinés comme les vrais, simplifiés ; aucune température. |
| R10 | fait : raton de l'univers dans le rétroviseur (pas de mascotte qui parle), sons Mixkit réels, aucun bruitage enfantin. |
| R11 | fait : `tools/controle_film.py` sur l'export, planches regardées autour de la vitre, de la radio, du noir, de la bande rugueuse, de la vue d'en haut et de l'aire (`img/`). Le noir (6,8-8,3 s) est voulu ; des lumières de route passent à travers les paupières pour qu'il ne soit pas figé. Export final : 818 images, aucune image figée plus de 0,5 s ; secondes presque immobiles 7-8 s (le noir), 14-15 s (vue d'en haut), 24-25 s (sieste) ; sauts hors coupes aux changements de plan voulus (fin du noir, retour au siège, aire, réveil). |
| R12 | fait : `tools/ecoute_mix.py` : 0 bloquant, 0 point à revoir, −15,1 LUFS, crête vraie −2,8 dBTP. Musique sous la voix (la radio, Mixkit Stock Music Free License) ; 13 sons Mixkit, aucun CC BY. |
| R13 | fait : la fin rejoue les yeux qui se ferment, cette fois volontairement, puis le réveil sonne, les yeux s'ouvrent grands, la lumière monte. |
| R14 | fait : 1) sujet fort, trois réponses dans le pitch ; 2) contexte à 0 s, raison de rester dans « My eyes kept closing », contre-pied « Didn't matter. » à 6,4 s (repère 5 s : raté) ; 3) croyance jouée (vitre, radio) ; 4) relance 40-57 % (vue d'en haut, 100 yards) ; 5) geste à 71 % (clignotant, café, sieste), dernière phrase affirmative ; 6) peau : nuit, lumière de la radio et des compteurs. |
| R15 | fait : film déposé pour h, rien n'est programmé ; sorties en pause (h 18:55). |
| R16 | fait : pas de pitch soumis (règle AUTONOMIE) ; le pitch écrit est repris tel quel. |
| R17 | fait : la patte appuie sur la commande de vitre, tourne le bouton de la radio, pousse le commodo, pose le gobelet, touche le téléphone. Les gestes sont petits dans le cadre (voir R02). |
| R18 | fait : le repère est la paupière (de plus en plus basse) et la dérive vers la ligne de bord ; le minuteur à la fin. |
| R19 | sans objet : aucune pièce à nommer ; le panneau P et le minuteur se lisent seuls. |
| R20 | sans objet : rien de caché à ouvrir ; la vue d'en haut tient lieu de coupe (où était la voiture pendant le sommeil). |
| R21 | fait : `tools/attention.py` sur l'export final : 0 bloquant (fin calme corrigée : le réveil sonne jusqu'à la coupe) ; au téléphone le mix perd 4,2 dB sous 300 Hz. `tools/contraste_pic.py` et `tools/spectateur.py` non lancés. |
| R22 | fait : couverture réglée dans `publication.json` (image à 0,6 s, « EYES CLOSING. / *WINDOW DOWN?* ») ; hors série. |
| R23 | fait : trois prises Kore (B, C, D), montage sur D, la seule à un débit vif (B et C : 31 s brutes). Prises dans `voix/`. |
| R24 | fait : `images_cles.jpg` = `comparaison_gagnants.jpg` (ouverture, temps fort, fin à côté des câbles et de la pince). verdict : en dessous, comme R02. |
| R25 | fait : geste visible (vitre, radio, clignotant). Test à l'aveugle : 2 images sur 3 comprises par les sous-agents, 0 sur 3 par Gemini flash-lite ; l'image de l'explication est lue « raton détendu qui écoute de la musique ». Non tenu. |
| R26 | fait : `tools/attention.py` 0 bloquant ; le noir porte le battement de cœur et la radio étouffée, l'aire porte le calme puis le réveil. |
