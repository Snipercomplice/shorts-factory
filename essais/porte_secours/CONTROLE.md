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
