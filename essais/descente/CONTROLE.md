# Contrôle qualité : Descente_voix_v1.mp4 (26,0 s, 1080×1920, 30 i/s)

1. **Premières secondes** (fait, images 0,5 / 1,5 s) : montagne, berline qui descend vers nous, panneau STEEP GRADE lisibles dès 0 s ; carton du haut pose la question sans la réponse.
2. **Sans son** (fait, planches lues par moi ; pas de lecture à l'aveugle) : pied sur le frein → disque qui chauffe (SPEED → HEAT, TOO HOT / LESS GRIP) → compteur qui monte malgré BRAKE ON → levier D → L → compte-tours qui monte, disque qui refroidit → carton. Les étiquettes portent le sens.
3. **Rythme** (fait) : pédale écrasée 2,55 (« foot on the brake ») ; SPEED 4,8 / HEAT 6,35 (« speed into heat ») ; TOO HOT 9,95 (« stop gripping ») ; compteur 11,2-13,9 (« less and less ») ; D → L 15,35-15,85 (« lower gear ») ; bulles 17,1 (« engine helps ») ; carton 20,4.
4. **Raccords** (fait, image avant / après chaque coupe sur le fichier exporté) : 4,3 voiture de face → gros plan de roue (insert) ; 11,1 roue → travelling devant la même voiture ; 14,1 → levier vu de dessus ; 17,0 → même travelling, calme.
5. **Identité** (fait) : raton, papa (casquette, lunettes, barbe, chemise à carreaux), berline crème, marine + orange de la série ; bases `tools/univers_canvas.js`, plans neufs (montagne, roue, levier).
6. **Récompense finale** (fait) : papa hoche la tête, carton centré verticalement (830-1090), phrase de partage sous-titrée.
7. **Son** (mesure ; l'oreille de h tranche) : −14,3 LUFS, crête −2,9 dBFS après AAC ; Vastness 292 constante (≈ −11 à −19 dB de la voix avec vent et route), roulement fort sur la roue, moteur Mixkit 1561 qui monte en régime à la rétrogradation, claquement du levier ≈ −6 dB de la voix. Écoute Gemini (3 passes, indice) : voix intelligible partout ; 1553 (quad) écarté ; avec 1561, Gemini n'identifie ni la pédale ni le levier ni le moteur (« souffle grave ») alors que la mesure les place à −5 à −7 dB de la voix : à juger par h. Gemini a classé Vastness « ascenseur » cette fois-ci, l'inverse du fil essence : instable, h a validé Vastness.
8. **Lecture continue** (fait en partie) : planches aux gestes (pédale, levier, étiquettes), freezedetect : aucune image figée ≥ 0,6 s.

## Défauts connus
- La fumée des freins en P3 est à peine visible (roues en bas du cadre, sous le sous-titre).
- Le disque qui rougeoie exagère (un disque de voiture rougeoie seulement en usage extrême) : image, pas affirmation.
- La patte de papa passe la vitesse alors que le raton conduit (licence de dessin animé).
- Bruitages possiblement peu reconnaissables (voir 7).
