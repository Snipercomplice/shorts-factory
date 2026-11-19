# Contrôle · lave-glace à l'eau (en_ep79_washerwater) · 19/11/2026

Échantillon pince n° 1 (bras B, en parallèle du gabarit second frein, h 19/11 00:38Z). Pitch
`editorial/selection/2026-11-19_lave_glace_eau.md`, choisi par h 18/11 23:49Z, « go! » 19/11 00:09Z.

Export contrôlé : `/mnt/project-files/videos/lave_glace/Lave_glace_Instagram.mp4` (1080×1920, 30 i/s, 29,7 s, 28 Mo).
Chaîne : `voix/voix.mp3` + `voix/envoi/voix.mp3` → `voix/montage.py` → `voix_montee.wav`, `reperes.json` → `film.html`
(rendu_html.mjs) → `son.py` → `tools/export.sh`.

## Voix
- Kore « conteur », 2 requêtes Gemini TTS (script 6 lignes, envoi dit en prise séparée). Kore a répété « Nothing else » : coupé au montage.
- 76 mots en 29,7 s (recette pince : 27-29 s ; recette générale : 65-80 mots). Débit moyen 3,8 syll/s.
- Fins mesurées (spectateur.py) : « Plain water? » et « …fine, right? » montantes (+6,3 dt), comme une vraie question ; le reste descendant ou plat.
- Whisper entend « wash your fluid » pour « washer fluid » (23,6 s) : le sous-titre écrit « washer fluid ». **À l'oreille de h.**

## Temps
| Temps pince | Voix (film) | Image |
|---|---|---|
| Question-souvenir + texte 3 mots, vrai son à 0 s | 0,27 « What's in your washer tank right now? » | jet des gicleurs à 0,00 s, givre, voile blanc à 65 mph, klaxon 1,45 s, « WATER IN THERE? » |
| Croyance « right? ✓? » | 3,44 « It's forty out… right? » | réservoir, eau du robinet versée, pastilles JUST WATER (4,0) / 40°F (4,66), ✓? à 6,5 |
| « But » + danger montré | 7,30 et 11,89 | route : jet 8,78, loupe COLD GLASS 9,35-11,75, quatre coups de balai, lueur des phares, klaxon 15,30 |
| Manuel | 15,72 « Mazda's manual warns » | page Mazda, surligneur 18,5-20,4 |
| Dad's trick | 21,36 (72 %) | même réservoir, liquide bleu antigel versé, le bleu se mélange 22,8-24,6 |
| Envoi dit (h 19/11 00:04Z) | 26,33 | route nette, jet bleu 26,05, un coup de balai propre 26,45, carton COLD OUT? / NO WATER. 26,9 |

## Image
- Planches 5 i/s sur 0-2,1 / 12,9-15,8 / 25,8-29,7 s et images clés à 3,3 / 4,9 / 6,8 / 10,5 / 18,9 / 23,5 / 29,4 s.
- Coupes : 2,32 (route → réservoir), 7,2 (→ route), 15,62 (→ manuel), 21,25 (→ réservoir), 25,98 (→ route). Plan le plus long 8,4 s
  (route, avec la loupe en incrustation 9,35-11,75).
- Image figée (freezedetect 0,6 s) : 7,43-8,43 s (route avant le jet, seuls les pointillés défilent, voix « But on cold glass ») et
  27,7-28,6 s (carton final). Gardées : la première prépare le jet, la seconde laisse lire le carton.
- **Corrigé** : sous-titres sur deux lignes (« And your wipers / smear it white. », « washer fluid / with antifreeze. ») : la 2e ligne
  tombait dans le cinquième bas (y 1564 > 1536). Coupés en deux sous-titres successifs, ou en une ligne.
- **Corrigé** : texte du manuel qui débordait du cadre WARNING (« washer » sur la bordure) ; remis sur 7 lignes.
- Pic (`contraste_pic.py`) :
  - 15,25 s (klaxon, pulsation rouge, secousse, coupe vers le manuel) : luminance ×1,60, mouvement ×28,3, son +4,1 dB : **0 point**.
    Limite : la seconde mesurée contient la coupe de 15,62 s, qui fait une partie du mouvement.
  - 13,4 s (lueur des phares dans le voile) : luminance ×1,40, mouvement ×4,1 : À REVOIR sur le mouvement. Gardé : ce moment est
    l'aveuglement qui monte, le pic voulu est le klaxon.

## Son (`ecoute_mix.py` sur l'export ; `ecoute.json` ; carte `/mnt/project-files/videos/lave_glace/carte_son.png`)
- −14,1 LUFS, crête vraie −2,7 dBTP, 0 écrêtage : **0 bloquant**. Au téléphone, le mix perd 1,8 dB.
- Première mesure : fond à 6 dB ou moins de la voix à 1, 2, 11 et 15 s. **Corrigé** : klaxons d'ouverture −4 dB, balais −2 à −3 dB,
  roulement −3 dB, klaxon du pic déplacé de 15,18 à 15,30 s dans le trou de voix (15,32-15,72), pulsation et secousse recalées dessus.
- Restent 2 points, gardés : à 11 s, la seconde contient le trou entre « look » et « And your wipers » ; à 15 s, le klaxon est le temps
  net voulu, il commence avec la fin de « speed ».
- Fond pendant la voix −12,5 dB (cible h ≈ −20 pour la musique) : la mesure compte les bruitages ; la musique seule est à −17/−21 dB
  sous la voix (son.py). **À l'oreille de h.**
- Trois temps nets : ouverture (jet + givre + balais + klaxon), klaxon du pic, balai propre de la fin. Aucun son synthétique enfantin ;
  craquements de givre synthétisés (bruit filtré 2,5-9 kHz).

## Six questions (film-canvas, point 10)
1. **Sans le son, à 2 s** : nuit, route, 65 MPH, les gicleurs projettent, le givre prend, les balais étalent un voile blanc,
   « WATER IN THERE? » : objet (lave-glace) + problème (le pare-brise blanchit) + enjeu (aveugle à 65 mph). La réponse (antigel) n'est
   montrée qu'à 22,8 s. Comparé à la pince (pince serrée + question à 0 s) : même niveau de lisibilité, plus d'enjeu.
2. **Destinataire, sans consigne** : l'image d'ouverture évoque celui qui remplit au robinet (le bidon TAP WATER à 3 s). L'envoi est
   **dit** à 26,3 s, par décision de h (19/11 00:04Z), en écart à la règle « ENVOI SUBTIL » pour les échantillons pince.
3. **Avant 8 s** : la croyance cochée (✓? à 6,5) puis « But » à 7,3 : deuxième question « alors c'est dangereux ? ».
4. **Couleur** : orange sur le cadre « WATER IN THERE? », la flèche vers le réservoir, le cadre WARNING du manuel et NO WATER ; ✓ vert,
   pulsation rouge au klaxon. Pas d'orange décoratif.
5. **Changement d'état par 5 s** : 0-5 le pare-brise gèle, blanchit ; on verse l'eau. 5-10 coché ; le jet part, le givre prend.
   10-15 le givre gagne, les balais étalent, la lueur grossit, klaxon. 15-20 le surligneur avance (pas d'objet qui change : seule fenêtre
   faible). 20-25 le liquide bleu se mélange, le réservoir bleuit. 25-29,7 le jet bleu, le balai nettoie. Résultat (pare-brise net) à
   26,45 s = 89 % ; fin 3,25 s après, parce que l'envoi est dit (écart T4 assumé, décision de h).
6. **Arrêt du pouce, 0-1,5 s** : rupture sonore (jet à 0,00 s), enjeu (voile blanc à 65 mph, klaxon 1,45 s), trou de curiosité
   (« WATER IN THERE? » + « What's in your washer tank right now? »).

## Faits et droits (bloquants)
- Relus le 19/11 : Mazda3 2018 et CX-50 2026 (« below 4 degrees C (40 degrees F) … washer fluid without anti-freeze protection is
  dangerous as it could cause impaired windshield vision and result in an accident ») ; Kia MQ4a 2026 et Hyundai LX3 2026 (antigel par
  temps froid). Liens dans `episodes/en_ep79_washerwater/publication.json`.
- **Écart à signaler** : la voix pose la croyance à « forty out » ; le manuel dit « below forty ». Un spectateur pointilleux peut le
  relever. Le film reste vrai sur le fond (à 40 °F et en dessous, le verre de nuit peut être plus froid que l'air), mais cette dernière
  idée n'est dans aucune des trois sources. Corriger coûterait une voix (« It's in the forties » ne règle pas mieux) : laissé, écrit.
- Droits : sons Mixkit (licence sans attribution, `sons.json`), voix Gemini, dessin maison. Aucune marque dessinée hors citation du
  manuel Mazda en texte.

## Ce qui n'est pas vérifié
- Fluidité en lecture continue (planches et mesures seulement) : à vérifier par h.
- Justesse et beauté des sons : à l'oreille de h.
- Lecture à l'aveugle Gemini non faite (quota gardé pour la voix).
