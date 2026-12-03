# Contrôle · la sortie cachée des portes électriques (en_ep95_doorrelease) · 21/11/2026

Export contrôlé : `/mnt/project-files/videos/porte_secours/SortieCachee_Instagram.mp4` (1080×1920, 30 i/s, 28,8 s). Sujet n° 6 du
lot 02 (`editorial/selection/2026-11-21_lot_02.md`), accepté par h le 21/11 (« ok la les sujets sont bien »). **État : programmé
dimanche 22/11 à 18:30 Bruxelles sous la validation par lot ; « attends » ou « tue la porte » l'arrête.**
Chaîne : `episodes/en_ep95_doorrelease/script.json` → voix (Gemini TTS, Kore, 31,8 s brute, une prise) → `voix/montage.py`
(20 segments, tempo 1,04) → `reperes.js` → `film.html` (rendu_html.mjs, timeline.json) → `son.py` → `tools/export.sh`.
Couverture : `episodes/en_ep95_doorrelease/images/couverture.jpg` (« DEAD BATTERY? / PULL THIS », le doigt sur la palette orange).

## Faits et sources
| Ce que le film affirme | Source |
|---|---|
| Tesla, porte avant : palette devant les lève-vitres, à tirer vers le haut | Model 3 Owner's Manual, « Opening Doors with No Power » : « pull up the manual door release located in front of the window switches » (lu le 21/11) ; Model Y : même texte |
| Tesla, porte arrière : sous un cache au fond du vide-poche, un câble | Même page : « At the bottom of the rear door pocket, there is a slot in front of the release cover. […] lift to remove the cover. » « Pull the mechanical release cable forward. » |
| Lexus : tirer la commande deux fois | Lexus UK Magazine, 6/8/2026 : « pull the door opener switch towards you twice » (LBX, NX, RX, RZ, LM à e-Latch). **Article du constructeur, pas le manuel** |
| « Electric doors have no handle. Just a button. » | Vrai pour les portes à bouton montrées (Tesla) ; **généralisation** : une Lexus garde une commande en forme de poignée. Limite du script |
| « My car's battery died with me inside » | Situation mise en récit, pas un fait vécu ; la page Tesla parle d'une situation « unlikely » |

Non dit par le film : sur d'anciennes Model 3 (2017-2023) certaines portes arrière n'auraient pas de commande mécanique (souvenir de Claude, page 2017-2023 non relue le 21/11) ; la
légende renvoie au manuel de chaque voiture (« Locations differ by model and year »).

## Fonctions (F1-F6)
| Fonction | Dans l'export |
|---|---|
| F1 attente tenue | 0,3 s : le plafonnier vacille et s'éteint (0,55 s), « battery died with me inside » ; « comment elle sort ? » reste ouverte jusqu'à 17,9 s |
| F2 chaque phrase change la situation | panne (0-3 s) → trois appuis pour rien (4,0-5,3 s) → la cause en coupe, l'impulsion meurt dans le fil (6,1-10,4 s) → le noir, la lueur (11,5-13,7 s) → avant (14,5 s) → arrière (18,6 s) → Lexus (24,0 s) → retour (25,8 s) |
| F3 relance | 11,7 s « But there's a second way out. Hidden. » : la lueur orange apparaît à 13,4 s ; seconde relance à 18,8 s « In the back, it's worse » |
| F4 fin qui paie puis coupe | « Find yours while the battery still works. » sur la palette qui luit ; coupe 0,3 s après le dernier mot |
| F5 compris sans le son | lumière qui meurt, doigt qui appuie trois fois, batterie barrée, objet orange tiré, trait de lumière au bord de la porte (trois fois). **Limite : le plan arrière (cache qui se lève) est le moins lisible ; pas de lecture à l'aveugle faite** |
| F6 rythme varié | phrases de 1 à 12 mots ; trois sorties à 17,9 s, 23,4 s, 25,4 s |

## Assemblage
1. **À 0,3 s** : la contre-porte vue du siège, le bouton d'ouverture éclairé, la lumière qui vacille. **Limite : pas de main avant 1,9 s** ; l'ouverture montre un objet et une panne, pas un geste.
2. **Une scène** : la contre-porte, de nuit ; la coupe (6,1 s) et le plan Lexus (24,0 s, autre garniture) en sortent. Texte à l'écran : une étiquette de marque + le sous-titre, jamais plus.
3. Orange : uniquement la commande de secours (palette, câble, commande Lexus) et six mots clés.
4. Balayage H+1 et audition H+3 : à lire après la sortie.

## Son
−14,3 LUFS, crête vraie −3,4 dBTP, LRA 2,6 LU, 0 bloquant, 0 point à revoir (`tools/ecoute_mix.py`). Sons nets : le bouton enfoncé
pour rien (trois fois), la commande mécanique, la serrure qui lâche (trois fois). Musique « Vastness » −19 dB, creusée de 11,5 à 13,4 s.

## Écarts et non vérifié
- 81 mots pour une cible 65-80 ; 28,8 s dans la cible.
- **Voix non entendue par Claude** ; whisper a transcrit « press » pour « pressed » et « Alexis » pour « a Lexus » : **à l'oreille de h**, le mot « Lexus » peut être mal dit. L'étiquette « LEXUS · e-Latch » est à l'écran au même moment.
- Dessin schématique : la palette Tesla réelle est plus discrète, non orange ; le cache arrière réel est un petit rectangle de moquette.
- Sujet centré sur deux marques : le public sans porte électrique peut ne pas se sentir concerné.
- Fluidité en lecture continue : planche 1 i/s et images clés regardées, pas la vidéo en continu.

## v2 du montage (21/11 19:55 Bruxelles), sur la remarque de h « le montage est moins bon pour les derniers reels »
- Cause : une garniture sombre et abstraite, un doigt en bâton, de grandes zones vides, pas de lieu.
- Changé : la rue de nuit derrière la vitre (maisons éclairées, lampadaire, gouttes), rétroviseur extérieur et montant ; le lampadaire éclaire la contre-porte ; baguette, haut-parleur, coutures ; une vraie main (paume, doigts repliés, manche) ; le volant et la cuisse du conducteur au premier plan ; bouteille et parapluie dans le vide-poche ; le plan Lexus est dans le même habitacle. Tout le film est retourné : conduite à gauche, l'avant de la voiture à droite, la palette bien DEVANT les lève-vitres et le câble tiré vers l'avant, comme le dit le manuel (la v1 les montrait du mauvais côté pour une Tesla à conduite à gauche).
- Voix, texte, son et durée inchangés (28,8 s, 0 bloquant). Export : `/mnt/project-files/videos/porte_secours/SortieCachee_v2_Instagram.mp4` ; planche buée / v1 / v2 : `comparaison_v1_v2.jpg`.
- Reste faible : le plan de la porte arrière (19-23 s) est le plus sombre et le moins lisible. **État : en pause, rien de programmé ; attend le verdict de h.**

## v3 de l'ouverture (3/12/2026), avant de soumettre le film à h avec les cinq autres films prêts
- Cause : posée à côté de la pince, du garage et du rétro dégivrage (`comparaison_gagnants.jpg`), l'ouverture de la v2 était trop faible : 2,6 s d'une contre-porte sans personne, le seul événement étant un voyant qui s'éteint.
- Changé, dans `film.html` (plan A seulement) : la main est à l'image dès 0 s, se fige quand le plafonnier meurt (0,55 s), cherche une poignée le long de la contre-porte (1,0 à 3,3 s), puis monte au bouton (3,75 s) pour le premier appui à 4,03 s ; plafonnier plus chaud avant la panne, pour que l'extinction se voie.
- Inchangé : voix, texte, son, durée, tous les instants (`timeline.json` identique, vérifié par `cmp`). La piste son est celle de l'export v1 (branche `tmp/export-en_ep95_doorrelease`), recopiée sans réencodage : les packs de sons de `/mnt/project-files/son/` n'existent pas dans le projet où cette v3 a été faite, `son.py` n'y tourne pas.
- Export : `/mnt/project-files/videos/porte_secours/SortieCachee_v3_Instagram.mp4` (1080×1920, 30 i/s, 28,8 s, 8 Mbit/s, mêmes réglages que `tools/export.sh`, lancé à la main parce que `son.py` ne tourne pas ici). Pas d'export YouTube ni TikTok.
- Restent faibles : le plan de la porte arrière (19-23 s), sombre ; un montage haché (voir R11) ; aucun accent de couleur avant 13,4 s.
- **État au 3/12 09:55 Bruxelles : film mis de côté par h (« Je ne suis pas convaincu par sortie cachée »), après réception de la v3 dans le fil « Auditer shorts-factory pour l'Exosquelette ». Carte retirée, rien n'est sorti, rien n'est programmé. Ne pas reproposer sans demande de h.**

## Règles du film (`editorial/regles_film.json`), relues le 3/12 sur la v3
Le film date du 21/11, avant le verrou du 22/11 : tableau rempli après coup, sur l'export v3.

| Règle | Constat |
|---|---|
| R01 | fait : sept plans tirés de cette histoire. A, la contre-porte vue du siège : la panne se vit de là. X, la coupe : seule façon de montrer que le bouton a besoin de courant. H, le noir et la lueur : la relance. F, gros plan sur la palette : le geste. B, le bas de la porte arrière : « it's worse ». L, autre garniture : autre marque. G, retour au plan A : la fin se fait là où la panne a eu lieu. |
| R02 | fait : `comparaison_gagnants.jpg` met la pince (158 k), le garage (103 k) et le rétro dégivrage (60 k) à côté de 0,5 / 4,0 / 13,5 / 17,9 / 22,0 / 25,3 s de la v3. Ouverture de la v2 jugée trop faible et refaite (main dès 0 s). Réserves : aucun accent de couleur avant 13,4 s, là où les trois gagnants en ont un dès la première image ; plan arrière sombre. verdict : au niveau, avec ces réserves. |
| R03 | fait : à 0,5 s, une main, un bouton de porte éclairé, la lumière qui meurt ; le bouton est à mi-hauteur, hors du cinquième bas. La question « comment sort-on ? » reste ouverte jusqu'à 17,9 s. Réserve : qui n'a jamais vu de porte à bouton ne reconnaît l'objet qu'à « door button » (3,5 s). |
| R04 | fait : orange réservé à la commande de secours (palette, câble, commande Lexus) et à six mots clés ; fond sombre partout. |
| R05 | fait : jamais plus que le sous-titre et une étiquette de marque à la fois. |
| R06 | fait : sources lues le 21/11 (Tesla Model 3 Owner's Manual, « Opening Doors with No Power » ; Lexus UK Magazine du 6/8/2026, article du constructeur). Non relues le 3/12 : tesla.com ne répond pas depuis ce fil. « Electric doors have no handle » reste une généralisation (tableau des faits plus haut). |
| R07 | fait : aucune consigne d'envoi ni d'abonnement ; la dernière phrase demande un geste pour soi (« Find yours »). |
| R08 | fait : narratrice en « je » (Kore, une prise du 21/11, tempo 1,04). Voix non entendue par Claude ; « a Lexus » peut être mal dit, à l'oreille de h. |
| R09 | fait : bouton d'ouverture dessiné comme celui d'une Tesla ; la palette réelle est plus discrète et n'est pas orange (convention du film, déjà notée) ; aucune température. |
| R10 | fait : ni mascotte ni bruitage enfantin ; objets en gros plan ; sons nets de bouton, de métal et de serrure. |
| R11 | fait : planche à 10 i/s de 0 à 4,2 s (nouvelle ouverture : mouvement continu, arrêt voulu de 0,55 à 0,95 s) et les six coupes avant et après, regardées le 3/12. `tools/oeil.py` : 6,3 à-coups et 9,1 sauts de regard pour 10 s (v2 : 7,0 et 7,7 ; repère 1 et 4 ; les câbles : 0,8 à-coup). Le dépassement vient des sept plans, des sous-titres mot à mot et des trois portes qui s'entrouvrent ; non corrigé, dit à h. Film non vu en continu par Claude. |
| R12 | fait : −14,3 LUFS, crête −3,4 dBFS, mesurés le 3/12 sur l'export v3 ; `ecoute_mix.py` du 21/11 : 0 bloquant ; sons Mixkit (licence commerciale sans crédit), musique sous la voix à −19 dB. |
| R13 | fait : la fin revient sur la palette qui luit en orange, plus lumineuse et plus saturée que l'ouverture, centrée sur l'objet du film ; le pic (17,9 s) sort à ×2,5 en luminance. |
| R14 | fait : étapes de la recette révisée le 28/11, sur un film écrit avant elle. 1) sujet : enjeu fort (enfermé), vécu rare (voitures à portes électriques), envoi probable à qui a une Tesla. 2) moment : contexte à 0 s, raison de rester à 3,5-5,3 s (trois appuis pour rien), contre-pied à 11,7 s seulement : repère « avant 5 s » manqué. 3) croyance : « une porte s'ouvre toujours de l'intérieur », implicite ; pari non demandé à h au pitch. 4) preuve : coupe 6,1-10,4 s, relance à 11,7 s (41 %, dans la fenêtre). 5) geste : palette tirée à 17,9 s, câble à 23,3 s, commande Lexus à 24,7 et 25,2 s ; dernière phrase affirmative. 6) peau : une scène, de nuit, orange réservé. |
| R15 | fait : v3 montrée à h le 3/12 à 01:50 Bruxelles dans le fil ; réponse de h à 09:55 : « Je ne suis pas convaincu par sortie cachée ». Pas de feu vert : le film ne sort pas. |
| R16 | fait : pitch du lot 02, n° 6 (« la batterie lâche, la porte ne s'ouvre plus »), repris tel quel ; le pitch ne fixait ni image d'ouverture ni première phrase. Écart de la v3 (la main dès 0 s) signalé à h avec le film. |
| R17 | fait : le doigt sur le bouton (4,0 s), le doigt qui lève la palette (17,9 s), la main qui tire le câble (23,3 s), la commande Lexus tirée deux fois (24,7 et 25,2 s), tous en gros plan. |
| R18 | sans objet : aucune jauge ni compteur dans ce film ; pendant la preuve, le point focal est l'impulsion qui part dans le fil et meurt, puis l'objet orange. Manque assumé, pas un respect de la règle. |
| R19 | fait : « TESLA · front door », « TESLA · rear door », « LEXUS · e-Latch ». |
| R20 | fait : coupe de 6,1 à 10,4 s (bouton, fil, batterie barrée, serrure). |
| R21 | fait : `tools/contraste_pic.py` le 3/12 sur la v3, pic à 17,9 s : luminance ×2,49, mouvement ×45, son +5,2 dB, 0 point à revoir. `tools/spectateur.py` non relancé (pas de clé Gemini dans ce fil). |
| R22 | fait : couverture prête (`episodes/en_ep95_doorrelease/images/couverture.jpg`, « DEAD BATTERY? / PULL THIS »). Pas de repère de série : le film précède l'essai de la série. |
| R23 | sans objet : voix faite le 21/11 en une seule prise, avant la règle ; pas de clé Gemini dans ce fil pour d'autres prises. h juge la voix à l'oreille sur le film joint. |
| R24 | sans objet : décor de la v2 du 21/11, antérieur à la règle ; la comparaison aux gagnants est faite en R02 sur la v3. |
| R25 | refusé par h le 3/12 09:55 (« Je ne suis pas convaincu par sortie cachée ») ; juge aveugle (`tools/lisibilite_aveugle.py`) non lancé, pas de clé Gemini dans ce fil. Le verrou reste fermé, c'est voulu. |
| R26 | fait : `tools/attention.py` le 3/12 sur la v3 : un passage calme de 10,5 à 11,7 s (1,2 s, au seuil), le creux voulu avant la relance « But there's a second way out » (musique creusée de 11,5 à 13,4 s) : ATTENTION_OK="creux avant la relance". Deux images figées de 0,53 s en avertissement ; celle de 2,6 à 3,3 s de la v2 a disparu avec la nouvelle ouverture. |

Procédés : accroche-trois-fonctions (partielle), relance-mi-film.
