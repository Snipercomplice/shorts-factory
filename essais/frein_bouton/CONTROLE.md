# Contrôle · le bouton du frein à main (en_ep94_handbrake) · 21/11/2026

Export contrôlé : `/mnt/project-files/videos/frein_bouton/FreinBouton_Instagram.mp4` (1080×1920, 30 i/s, 30,4 s). Sujet n° 1 du
lot 02 (`editorial/selection/2026-11-21_lot_02.md`), accepté par h le 21/11 (« ok la les sujets sont bien »). **État : programmé
dimanche 22/11 à 13:00 Bruxelles sous la validation par lot ; « attends » ou « tue le frein » l'arrête.**
Chaîne : `episodes/en_ep94_handbrake/script.json` → voix (Gemini TTS, Kore, 32,2 s brute) → `voix/montage.py` (17 segments,
tempo 1,04) → `reperes.js` → `film.html` (rendu_html.mjs, timeline.json) → `son.py` → `tools/export.sh`.
Couverture : `episodes/en_ep94_handbrake/images/couverture.jpg` (« PRESS IT / OR LET IT CLICK? », la main sur le levier, bouton orange).

## Faits et sources
| Ce que le film affirme | Source |
|---|---|
| On serre le levier sans appuyer sur le bouton | Manuel Honda Jazz 2016, Parking Brake : « To apply: Pull the lever fully up without pressing the release button. » (lu le 21/11) ; Mazda CX-3, même consigne |
| Chaque clic est une dent : le cliquet tombe derrière elle et tient le levier | Principe du cliquet (secteur denté + cliquet à ressort) ; dessin schématique, pas le plan d'un modèle précis |
| Bouton tenu puis lâché entre deux dents : le levier redescend jusqu'à la dent du dessous | Déduction mécanique du même principe (le cliquet ne trouve une butée qu'à la dent inférieure) ; **aucun manuel ne le dit en ces mots** : c'est la limite du film |
| « I thought the clicks were wearing it out » | Croyance répandue (vidéo de référence du lot : 41 M de vues) ; le film dit seulement que le clic est le verrouillage, pas que le bouton abîme quoi que ce soit |

## Fonctions (F1-F6)
| Fonction | Dans l'export |
|---|---|
| F1 attente tenue | 0,25 s « For ten years, I pressed this button » : l'aveu ouvre « et alors, c'est mal ? », fermée seulement à 23 s par le manuel |
| F2 chaque phrase change la situation | geste (2,3-5,2 s) → raison crue (5,5-7 s) → coupe du mécanisme, six clics (7,3-12 s) → conséquence (13-19 s) → côte (20,4 s) → manuel (23 s) → nouveau geste (25,4-29,8 s) |
| F3 relance | 13,1 s « And here's the part nobody told me » ; à l'image le levier repart de zéro, pouce sur le bouton |
| F4 fin qui paie puis coupe | « So now, I let it click. » : six clics à l'image et au son, dernier clic à 29,8 s, coupe 0,6 s après |
| F5 compris sans le son | pouce sur le bouton orange, levier, cliquet qui tombe dent après dent, jauge de crans, levier qui retombe d'un cran à 18,9 s, voiture dans une côte, page du manuel. **Limite : « retombe d'un cran » se lit sur la jauge, pas vérifié par une lecture à l'aveugle** |
| F6 rythme varié | clics à intervalles inégaux (0,55 s puis 0,85-1,0 s) ; série finale régulière à 0,425 s |

## Assemblage
1. **À 0,3 s** : une main sur un levier de frein à main, le bouton orange au bout ; le pouce l'enfonce à 2,35 s. Objet en gros plan sous une main.
2. **Une scène** : l'habitacle (levier de profil) ; trois sorties courtes : coupe du cliquet (7,3 s), côte (20,4 s), manuel (23,0 s).
3. Balayage H+1 et audition H+3 : à lire après la sortie.

## Son
−14,4 LUFS, crête vraie −2,9 dBTP, LRA 2,2 LU, 0 bloquant, 0 point à revoir (`tools/ecoute_mix.py`). Sons nets : le clic du cliquet
(un rien plus aigu à chaque cran), la retombée du levier (18,9 s), le dernier clic. Musique « Vastness » −19 dB.

## Écarts et non vérifié
- **30,4 s** pour une cible 27-29 s et **83 mots** pour 65-80 : gardé, la phrase du manuel ferme l'attente ; à raccourcir si la rétention décroche après 23 s.
- **Voix non entendue par Claude** : lue mot pour mot (faster-whisper), tempo 1,04 pour ne pas « manger les mots » (remarque de h du 21/11) ; le jeu reste à l'oreille de h.
- « Handbrake » est britannique ; le public est US à 33 % (« parking brake », « e-brake »). Gardé : le mot se comprend à l'image.
- Beaucoup de voitures récentes ont un frein électrique : le sujet ne les concerne pas.
- Fluidité en lecture continue : planche-contact et images clés regardées, pas la vidéo en continu.

## v2 du montage (21/11 18:50 Bruxelles), sur la remarque de h « le montage est moins bon pour les derniers reels »
- Cause relevée sur planche (`/mnt/project-files/videos/frein_bouton/comparaison_montage_2026-11-21.jpg`) : le levier de profil sur un fond gris vide, sans lieu.
- Changé : l'habitacle est dessiné (voiture à conduite à droite, cohérente avec « handbrake ») : vitre du passager avec la rue en pente, maisons éclairées, gouttes ; contre-porte, poignée, accoudoir ; siège du passager ; planche de bord, écran, levier de vitesses ; porte-gobelets, soufflet ; au premier plan le siège et la cuisse du conducteur. Caméra un peu plus large (1,26 au lieu de 1,42). Voix, texte, mécanisme, son et durée inchangés.
- Export : `/mnt/project-files/videos/frein_bouton/FreinBouton_v2_Instagram.mp4` (30,4 s, 0 bloquant) ; planche v1/v2 contre la buée : `comparaison_v1_v2.jpg`. **État : en pause, rien de programmé ; attend le verdict de h sur le niveau.**
