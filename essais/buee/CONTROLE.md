# Contrôle qualité : Buee_voix_v1.mp4 (24,6 s, 1080×1920, 30 i/s, voix Kore)

1. **Premières secondes** (fait, images 0-1 s) : voiture de face sur toute la largeur, deux visages lisibles, carton du haut sur bandeau dégradé ; la buée monte dès 0 s.
2. **Sans son** (fait, planche 2 i/s par moi-même ; pas de lecture à l'aveugle) : buée → essuyage inutile → boutons (voyants qui changent, molette au rouge) → air qui monte, buée qui recule → coupe étiquetée → vitre dégagée. Les mots RECIRC / A/C / WATER OUT / DRY / WARM + DRY portent le sens.
3. **Rythme** (fait) : chaque appui tombe sur sa phrase (RECIRC 5,32 sur « off », A/C 7,12 sur « A/C on », molette 7,9-8,4 sur « warm air »).
4. **Raccords** (fait, sur le fichier exporté : `raccords.jpg`) : 4,0 gros plan raton → tableau de bord (son regard) ; 9,2 vitre en haut / fente en bas → coupe (vitre en haut, gaine en bas) ; 19,4 coupe → face, vitre encore embuée qui se dégage.
5. **Identité** (fait) : une voiture, un matin, la série (voiture, raton, papa, coupe marine).
6. **Récompense finale** (fait) : visages qui reviennent, papa hoche la tête, carton centré sur le geste.
7. **Son** (mesuré, pas entendu) : −14,0 LUFS, crête −2,8 dBFS après AAC. Mixkit réel : moteur 1621 (dehors / étouffé), clics 2585, ventilateur 1833 dès l'appui A/C (≈ −6 dB de la voix en P2), musique 599 tout du long qui s'ouvre sur le carton, balayages 175 aux coupes, souffle 166 quand la vitre se dégage. Écoute Gemini non faite (indice seulement) : l'oreille de h tranche.
8. **Lecture continue** (en partie) : freezedetect = seule tenue 22,3-24,6 s (carton final, voulu).

## Défauts connus
- La coupe est un schéma (l'eau de l'évaporateur sort en vrai par un tuyau sous la voiture ; ici un tube vertical).
- P3 dure 10 s sur la voix : le schéma se construit en trois temps, mais c'est le plan le plus long.
- Le dessus du tableau de bord, entre la fente et le panneau, est un aplat sombre.

# Buee_voix_v2.mp4 (14/11 01:40, retour de h « la musique à la fin retire, il faut des bons sons »)
- Musique 599 coupée sur le dernier plan (fondu 18,6 → 19,4 s) : la fin n'a plus que des sons réels.
- Fin : ventilateur 1833 remonté (≈ −22 dB avant ducking), moteur au ralenti dehors (−27 dB), souffle 166 plus présent quand la buée se retire.
- −14,2 LUFS, crête −2,9 dBFS après AAC. Non entendu par Claude : l'oreille de h tranche.

# Buee_voix_v3.mp4 (14/11 13:15, h « TOP!! lesgo » + « à la fin elle doit dire send this to someone… »)
- Phrase ajoutée (prise Kore séparée collée à voix.mp3) : « Now send this to someone whose windshield is always foggy. » à 23,3 s, sous-titrée en bas ; P4 allongé à 28,0 s (deuxième clignement, le raton regarde papa).
- −14,2 LUFS, crête −2,9 dBFS. Exports `tmp/export-en_ep39_defog` (export.sh).

# Buee_grille_v1.mp4 (15/11 ~01:40 Paris, 31,6 s, 1080×1920, 30 i/s, voix Kore réécrite selon la grille rétention ; fiche 8 points : PREPRODUCTION.md § 0)
1. **Premières secondes** (fait, images 0-1 s) : voiture de face, deux visages, la buée gagne dès 0 s, « FOGGED UP. NOW WHAT? » ; léger travelling avant continu (plus d'image figée).
2. **Sans son** (fait, planche 12 images + 4 images de contrôle) : buée → essuyage inutile → regard baissé → sa patte monte le chauffage, allume RECIRC, « ✓? » → coupe : souffle → gouttes → FOG → habitacle : anneau sur RECIRC, souffle qui monte, il essuie, le rond se rembue, buée totale → la patte de papa : RECIRC off, A/C on, la vitre se dégage en arche → face dégagée, carton « RECIRC OFF. A/C ON. / Fog gone, even in winter. »
3. **Rythme** (fait) : molette sur « Heat all the way up » (5,55-6,06), RECIRC sur « recirculation on » (6,65), ✓? sur « right? » (7,5), anneau sur « traps » (13,8), essuyage sur « every breath adds more » (15,8), RECIRC off sur « recirc off » (24,45), A/C sur « the A/C on » (25,35), molette gardée sur « heat up » (26,45).
4. **Raccords** (fait, `raccords_grille.jpg`) : 4,9 regard baissé → tableau de bord ; 8,6 vitre blanche → coupe (vitre en haut) ; 13,3 coupe → même tableau de bord ; 27,9 vitre qui se dégage (POV) → face, vitre à moitié dégagée. Sauts hors coupes = essuyages et pattes (voulus).
5. **Identité** (fait) : une voiture, un matin, la série ; univers inchangé (test « même dessin »).
6. **Récompense finale** (fait) : visages qui reviennent, papa hoche la tête, carton centré, phrase de partage sous-titrée.
7. **Son** (mesuré, pas entendu ; écoute Gemini consultative faite) : −14,0 LUFS, crête −1,4 dBFS après AAC. Tableau dB vs voix dans `son.py` ; clics −9 dB, ventilateur −21 à −26 dB avant ducking, Vastness −31 dB constant.
8. **Lecture continue** (contrôle_film) : images figées > 0,5 s seulement sur la tenue finale (31,0-31,6 s) après correction du hook (travelling) et de la coupe (zoom lent).

## Défauts connus (hérités du dessin, conservés pour le test)
- Le dessus du tableau de bord est un aplat sombre ; la coupe garde 3 étiquettes ; la buée totale (17,8-22,9 s) n'a qu'un événement lent (le rond qui se rembue) et le souffle qui monte.
- Comparaison côte à côte avec la pince : `/mnt/project-files/videos/buee/comparaison_pince_grille.jpg` (la pince est plus riche : nuit, neige, lampadaire ; ici le dessin est celui du 14/11, c'est voulu).

# Buee_grille_v2.mp4 (15/11 01:55 Paris, h 01:40 « oui le mix, le ventilateur, la musique, l'ambiance » ; même image que v1)
- Lits sonores alignés sur la pince : ventilateur −38 dB sauf quand il raconte (molette −30 pendant 1 s, A/C −27 pendant 2 s), moteur étouffé −36 dB, tout coupé sous la coupe (musique seule), moteur dehors −29 dB ; Vastness −31 dB inchangé ; clics et tic inchangés (−9 / −13,6 dB).
- −14,3 LUFS, crête −2,5 dBFS après AAC (limiteur à la sortie). Non entendu par Claude : l'oreille de h tranche ; écoute Gemini consultative refaite.
