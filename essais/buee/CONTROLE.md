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
