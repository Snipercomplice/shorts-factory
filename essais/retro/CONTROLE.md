# Contrôle qualité : Retro_muet_v1.mp4 (18,6 s, muet, 1080×1920, 30 i/s)

Statut de chaque point : **fait** (comment) ou **non vérifié** (pourquoi). Pas de note.

1. **Premières secondes** (fait, images 0,2 / 1,0 / 2,0 s) : la voiture de face occupe toute la largeur dès 0 s ; à 1 s, le trait de lumière barre les yeux du raton, qui plisse les yeux ; le carton du haut pose la question « quelle languette ? » sans dire laquelle. À 0,2 s l'éblouissement n'est pas encore là (il monte en 0,8 s) : à surveiller dans la rétention à 1 s.
2. **Sans son** (fait, lecture de planches par moi-même ; pas de lecture à l'aveugle Gemini) : cause (halo de la voiture derrière, bord du rétroviseur allumé) → effet (yeux plissés) → geste (patte de papa sur la languette) → image vive qui sort du miroir → coupe BRIGHT / DIM → soulagement. Le mot BRIGHT/DIM porte le sens de la coupe.
3. **Rythme** (fait, mesures de temps) : P2 garde 1,1 s d'éblouissement avant l'entrée de la patte, puis 2 s de calme après la bascule (le temps de lire les deux points). P3 : 1,4 s de « jour » avant la bascule à 2,6 s, étiquettes à 3,5 s.
4. **Raccords** (fait, sur le fichier exporté, image avant / image après de chaque coupe : `raccords.jpg`) : 3,6 s face → contrechamp sur le rétroviseur (motivé : ce qui l'éblouit) ; 8,4 s miroir assombri → coupe (le miroir reste à droite du cadre, l'éblouissement repart de « jour ») ; 13,6 s coupe → face, éblouissement éteint, même voiture, même lieu.
5. **Identité** (fait) : une nuit, une voiture, une route ; voiture, raton et papa de la série (pneus) ; coupe dans le style schéma de la série, languette orange en repère commun entre P2 et P3.
6. **Récompense finale** (fait) : le raton sourit, papa hoche la tête, carton centré « That little tab is night mode. / Flip it back by day. » ; centrée sur le vrai sujet (la languette).
7. **Son** : non vérifié, film muet ; son après GO (Mixkit réel, mesuré en LUFS).
8. **Lecture continue** (fait en partie) : planches à 10 i/s autour du geste (4,6-7,0 s) et de la bascule de la coupe (10,8-13,2 s), freezedetect sans image figée hors plans voulus. La fluidité en lecture réelle reste **à vérifier par h**.

## Défauts connus
- Coupe : l'angle du coin est exagéré (≈ 20°, réel quelques degrés) et la réfraction dans le verre n'est pas dessinée : schéma, pas mesure.
- Le haut de la coupe (pavillon) est un aplat sombre assez vide.
- La patte de papa reste petite dans le contrechamp ; on lit surtout la manche à carreaux qui monte jusqu'à la languette.
- Les visages derrière le pare-brise sont teintés de nuit : moins lisibles qu'en plein jour (voulu, mais à juger sur téléphone).

# Version voix : Retro_voix_v1.mp4 (23,3 s, 14/11)

- **Voix** : Kore « conteur », 7 phrases, prise unique (contrôle clic/bruit : propre), posée phrase par phrase (`voix/poser.py`) ; aucun chiffre dit. « Flip it » tombe sur l'appui de la patte (5,65 s), « Flip the tab » sur la bascule de la coupe (13,8 s), « It's night mode » sur le carton (19,3 s).
- **Image** : P3 allongé de 5,2 à 9,8 s par la table `WARP3` (image validée ralentie et tenue, rien de redessiné) ; P4 : carton avancé avec la voix. `?muet` redonne le film validé.
- **Sous-titres** : en bas (y 1500 ≈ 78 %), bandeau sombre, pas sur l'accroche ni sur le carton (déjà écrits).
- **Son** (`son.py`, Mixkit réel seulement) : grillons 1787 + roulement 1621 dehors (P1, P4), roulement étouffé dans l'habitacle (P2), clic d'interrupteur 2585 sur la languette (P2 net, P3 doux), « Possible Dreams » 599 qui s'ouvre sur le carton. Mesures : −14,4 LUFS intégré, crête −1,4 dBFS après AAC ; clic P2 ≈ −8 dB de la voix, ambiance P4 ≈ −3 dB (la voix s'est tue).
- **Écoute Gemini** (indice, instable) : 1re passe, ambiance et clics « inaudibles », fin « souffle » → grillons non filtrés, roulement baissé en P4, clics +7 dB, musique +5 dB ; 2e passe : voix dominante partout, grillons, habitacle et piano reconnus.
- **Image figée** : freezedetect relève des tenues de 1,1-1,2 s dans la coupe (schéma qui se dessine lentement pendant la voix) : voulu, à juger par h.
- **À l'oreille de h** : niveau du clic, réalisme des grillons, musique sur le carton.

# Retro_voix_v2.mp4 (14/11 01:15, retour de h « a little song all along, a little more pure FX (soft) »)
- Musique 599 tout du long (−30 dB sous la voix avant ducking, la phrase qui s'ouvre toujours sur le carton à 19,3 s).
- Bruitages doux ajoutés, Mixkit réel : voiture qui suit (1538, filtrée 50-2500 Hz, pic à ≈ 1 s, ≈ −19 dB de la voix), souffle léger quand l'image vive quitte le miroir (166, 5,9 s), balayage discret aux coupes 8,5 et 18,3 (175).
- −14,4 LUFS, crête −2,0 dBFS après AAC. Écoute Gemini non faite (quota 429) : l'oreille de h seule.
