# Contrôle qualité · Reel « pneu qui éclate » (en_ep61_blowout) v1

Fichier contrôlé : `/mnt/project-files/videos/pneu_eclate/final/PneuEclate_Instagram.mp4` (27,0 s, 30 i/s, 1080×1920).
Statuts : **fait** (comment) / **non vérifié** (pourquoi). Claude n'entend pas et n'a pas lu le MP4 en continu : fluidité et
son restent à juger par h.

## Recette (`editorial/recette.md`, contrôle 9 de film-canvas)
- **§ 1 sujet** — fait : geste des mains et du pied ; enjeu = le corps (tête-à-queue, tonneau) ; UN geste contre-intuitif
  (ne pas freiner fort, tenir droit, une seconde sur l'accélérateur) ; source primaire Michelin ; pas de doublon (seul
  `en_ep13_tirelight`, voyant de pression, sujet différent). Pas de saison (préférence, pas filtre).
- **§ 2 six temps** — fait : 6 phrases, 79 mots, 27,0 s (voix 24,4 s ×1,04 + carton) ; 0-1,15 s « you » dans la situation,
  objet du geste sous la main (pattes sur le volant), problème en cours, vrai son à 0,0 s, question écrite « WHAT NOW? »
  (2 mots) ; « …right? » joué (pied sur le frein, « ✓? ») ; « But » + danger montré (PULL, coup de frein, SPIN) ; autorité
  (page Michelin surlignée) puis visage inquiet (raton au volant, 14,85-15,7 s) ; « Dad's trick: » et le résultat se voit
  (la voiture reste droite, ralentit, bande d'arrêt, warnings) ; envoi précis ; carton 5 mots « DON'T BRAKE. HOLD IT STRAIGHT. »
- **§ 3 interdits** — fait : pas de question débat, pas de métaphore ni « Be honest », pas de carton GUIDE, < 80 mots, < 30 s.
- **Couleurs (h 17/11)** — fait : orange seulement sur le mot clé des sous-titres ; fond sombre ; voiture bleu cobalt,
  basket rouge, sweat turquoise du raton, chemise rouge de papa, étiquettes jaune / rouge / vert.
- **Écart** — le temps « Dad's trick » dit quatre gestes enchaînés (serrer, rester sur l'accélérateur, tenir droit, lâcher) :
  c'est la consigne Michelin d'un seul tenant ; le carton la résume en un geste (ne pas freiner, tenir droit).

## Image
1. **Premières secondes** — fait : à 0,0 s éclair jaune-blanc et lambeaux noirs en bas à gauche du pare-brise, le volant
   tourne de 0,6 rad en 0,25 s, une patte lâche ; à 1,15 s gros plan vu de dessus sur la roue en lambeaux.
2. **Sans son** — fait : lecture à l'aveugle (Gemini, planche 1 i/s sans texte, `lecture_aveugle.json`, ≈ 3 k tokens) :
   éclatement, freinage et tête-à-queue, conseil, volant tenu, warnings tous compris ; 7/10 ; seul point flou : le petit
   texte de la page Michelin (lisible avec la voix ; le surlignage porte la ligne utile).
3. **Rythme** — fait (images, pas visionnage) : 8 plans, aucun de plus de 6,4 s (C, la voiture tire puis part en
   tête-à-queue, avec 3 événements) ; la lecture continue reste **à vérifier par h**.
4. **Raccords** — fait sur le fichier exporté (planche des 8 coupes, image avant / après) : étiquette « WHAT NOW? » à la
   même place de part et d'autre de 1,15 s ; route et voiture identiques entre A, C et F ; voies élargies (voie 760, voiture
   520) pour que la bande d'arrêt se lise en F.
5. **Identité** — fait : univers de la pince (raton, papa à lunettes non visible ici : ses bras à carreaux rouges), un lieu.
6. **Récompense finale** — fait : la voiture finit droite sur la bande d'arrêt, warnings, carton vert ; centrée sur le sujet.

## Son (`ecoute.json`, `tools/ecoute_mix.py`)
- Sonie −14,3 LUFS, crête vraie −1,6 dBTP, 0 écrêtage : **0 bloquant** (la normalisation de l'export remontait l'attaque de la
  1re image à −0,3 dBTP : les 30 premières ms sont baissées de 7 dB dans `son.py`, **corrigé**).
- Synchronisation : chocs à l'image près (check +10 ms, slam −30, stop 0, page −40, feutre +20, cœur +40, clac +20,
  cloche +30, carton +10).
- Musique Vastness −20,1 dB sous la voix, −14,8 dans les respirations ; coupée avant le tête-à-queue et sur le raton.
- À REVOIR gardés, avec raison :
  - `blow` « aucune attaque détectée / contraste » : l'éclatement est à 0,0 s, le détecteur n'a rien avant pour comparer ;
    au téléphone il passe +3,6 dB au-dessus de la voix ; 58 % de son énergie sous 300 Hz (corps grave pour le casque),
    le claquement et le « hard pop » portent le haut.
  - `slam` attaque 80 ms (coup de pied sur la pédale) : le contraste est fort (+21,6 dB) ; gardé.
  - `stop`, `ring1` contraste 6-7 dB (< 8) : le tourbillon et le tic-tac les précèdent par construction.
  - `haz1` non détecté, `haz0` +150 ms : le tic-tac des warnings passe sous la voix (« coast to the shoulder ») ; visible
    au clignotement ; gardé à ce niveau pour ne pas couvrir la voix.
  - fond −12,5 dB sous la voix pendant qu'elle parle (cible h ≈ −20, qui vise la musique : elle y est) : ce sont les
    claquements du caoutchouc, voulus comme le rythme du film (ralentit jusqu'à l'arrêt).
- **Sons** (tous réels, Mixkit, aucune synthèse ; `episodes/en_ep61_blowout/sons.json`) : éclatement = 1693 « Shatter shot
  explosion » + 2364 « Hard pop click » + 1704 « Explosion hit » ; caoutchouc = 60 ms de 2198 « Strong punches to the body »,
  149 claquements calés sur la phase de la roue dessinée ; route 2463 ; souffles 1490, 1484 ; tourbillon 1493 ; frein 2182 ;
  arrêt 2150 ; page 1104 ; feutre 2998 ; cœur 490 ; clac 2858 ; tic-tac 1047 ; cloche 931 ; moteur qui ralentit 2650 ;
  pop 2356 ; clic 2857 ; carton 2870 « Correct answer tone ». **Pas de crissement de pneu** : Mixkit n'en a pas (cherché :
  tire, skid, brake, screech) ; Pixabay et Freesound refusent le cloud (403).

## Faits
- Michelin « Tire Blowout » : « Do not brake hard during a blowout. The sudden pull toward the failed side combined with hard
  braking can cause a spin or roll » ; « keep your foot on the gas to maintain the momentum » ; « Keep your foot on the
  accelerator briefly… then ease off gradually ». Fait (page lue au pitch, citations dans `voix/script.json`).

## Budget
Tokens bruts : non mesurés précisément dans ce fil (contexte résumé une fois) ; Gemini : voix (1 appel TTS) + lecture à
l'aveugle 2 968 tokens. Non automatisé : choix des sons (écoute impossible, choix sur mesures), validation de h.
