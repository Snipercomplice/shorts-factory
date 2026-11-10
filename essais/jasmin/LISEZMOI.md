# Pilote hors niche : « The Flower That Disappears » (jasmin, 6/11/2026)

Reel de 18-21 s demandé par h (fil « Produire le Reel jasmin The Flower That Disappears », concept et sources GPT dans
l'issue #121, commentaire 6696817142) : pourquoi retire-t-on les fleurs du thé au jasmin ? Jasminum sambac s'ouvre le soir ;
les fleurs fraîches parfument les feuilles à sec pendant la nuit, puis sont (souvent) retirées ; le parfum reste.
Fin : « The flowers leave. Their fragrance stays. » ; « Yesmine » gravé sur la tasse finale, sans explication.
Épreuve muette validée par h (6/11 22:15Z, « production complète autorisée ») ; Reel complet produit le même soir (v1).

## Ce qu'il y a ici
| Fichier | Rôle |
|---|---|
| `scene.html` | épreuve muette 7,5 s, canvas 2D, même patron que `essais/moustique/scene.html` (`draw(t)` pure, `DUR`, `timeline()`) : plan A bouton qui s'ouvre au soir (0-3,8 s), plan B tamis secoué, feuilles qui tombent, fleurs emportées (3,8-7,5 s) |
| `reel.html` | Reel complet 23 s, cinq plans : accroche = le tamis emporte les fleurs (0-3,6), floraison au soir (3,6-9,4), fleurs posées sur les feuilles puis la nuit passe (9,4-14), tamis : feuilles tombent, fleurs emportées, vide (14-18), tasse, vapeur, « Yesmine » (18-23) ; textes : question à 0 s, dernière phrase à la fin |
| `voix.py` | une prise Gemini TTS du texte entier, profil intime (Kore retenue ; Sulafat comparée, plus théâtrale) |
| `mix.py` | voix replacée par segments, musique Mixkit « Opalescent » (593) avec automation (−26 dB à l'accroche, −15 à la floraison, −30 au retrait des fleurs, −12 sur la tasse), ducking −5 dB, bruitages numpy (tamis, pétales, grillons, vapeur), normalisation deux passes |
| `lecture_aveugle.py` | variante de celle du moustique : Gemini raconte les planches sans script (beauté et clarté au lieu du gag) |

## Chaîne du Reel complet (≈ 5 min machine)
```
python3 essais/jasmin/voix.py Kore build/jasmin/voix/kore.wav                      # puis silencedetect → segments dans mix.py
python3 essais/jasmin/mix.py build/jasmin/voix/kore.wav build/jasmin/musique/593.mp3 build/jasmin/mix.wav
node tools/rendu_html.mjs essais/jasmin/reel.html build/jasmin/reel_muet.mp4 --fps 30   # 226 s
bash tools/export.sh build/jasmin/reel_muet.mp4 build/jasmin/mix.wav flower_that_disappears build/jasmin/export
```
Test décisif (6/11, Gemini 3.6-flash) : sans son = histoire lue juste (planches) ; audio seul = 8,5/10, voix toujours intelligible, musique ne couvre pas ; ensemble = ressent 7/10, regarderait jusqu'au bout 8/10, point fort = floraison 4-8 s, faiblesses = vecteurs raides à 0-2 s, nom sur la tasse qui apparaissait en fondu (corrigé : présent dès le plan, découvert par le rapproché).

## Chaîne de l'épreuve muette (≈ 1 min machine)
```
node tools/rendu_html.mjs essais/jasmin/scene.html build/jasmin/epreuve_jasmin_muet.mp4 --fps 30 --timeline build/jasmin/timeline.json   # 59 s
ffmpeg -ss 0 -t 3.8 -i build/jasmin/epreuve_jasmin_muet.mp4 -vf "fps=5,scale=180:-1,tile=7x3" -frames:v 1 planche_A.png      # contrôle taille téléphone
python3 essais/jasmin/lecture_aveugle.py planche_1ips.png planche_A.png planche_B.png --sortie lecture_aveugle.json          # ~4 k tokens Gemini
```
Livré dans les fichiers du projet : `videos/epreuves/jasmin/` (MP4, planches, verdict aveugle).

## Réutilisé du moustique (rien de neuf dans `tools/`)
`tools/rendu_html.mjs` tel quel ; squelette de scène (easing, `seg`, caméra par `translate/scale`, palettes, `timeline()`) ;
méthode (images clés → planche → lecture à l'aveugle → rendu). Neuf : pétales (bézier, deux verticilles, faux relief par
profondeur), bouton ovoïde qui se résorbe, ciel qui se refroidit, tamis à maille, feuilles de thé, fleurs à 5 pétales,
particules déterministes (`hash(i,k)`), tas qui grandit. Aucun visage ni bras du moustique : pas de personnage ici.

## Lecture à l'aveugle (gemini-3.6-flash, 6/11)
Histoire lue juste : fleur qui s'ouvre la nuit → panier de fleurs secoué au-dessus d'un plateau → feuilles de thé qui
pleuvent → panier emporté, feuilles parfumées restent. Lisible téléphone 7/10, beau 8/10. Doute : « les bouts verts qui
tombent sont-ils des feuilles de thé ? ». Le mélange initial (feuilles ET fleurs dans le tamis) a été lu « panier de fleurs » :
dans le Reel complet, la couche fleurs/feuilles (7-13 s) doit l'établir avant le tamis.

## Limites connues de l'épreuve
- Pétales stylisés (un sambac simple a 5-9 pétales arrondis ; ici 7 + 5, faux 3D par ordre de profondeur) ; pas de rosée, pas de vent.
- Mains schématiques (paume + doigts sur le rebord) ; aucun visage. Pas de son, pas de musique : l'épreuve juge l'image seule.
- Deux plans sur les cinq du Reel ; ni couche fleurs/feuilles, ni tasse, ni « Yesmine » encore.

## Recadrage v2 (7/11) : réaliser, pas illustrer
h (7/11 02:01Z, #121 commentaire 6700706266) : la v1 illustre les phrases une par une ; il veut une mise en scène de
réalisateur (cadrages, raccords, caméra qui découvre, profondeur, matières) et doute que le Canvas 2D suffise.
Storyboard v2 (6 plans), évaluation du Canvas et alternative hybride : doc « Jasmin v2 — storyboard réalisateur et
faisabilité » (artefact Claude). Test de faisabilité = plan 2 « Entrer dans la fleur » en 3D :
| Fichier | Rôle |
|---|---|
| `plan2_3d/src.js` | scène three.js (MIT, `studio/node_modules`) : pétales en surfaces paramétriques translucides (transmission), calice, contre-jour couchant, lune, ciel en dégradé animé, bokeh (BokehPass), caméra qui entre dans le calice ; expose `draw(t)`/`DUR` comme une scène canvas |
| `plan2_3d/bundle.mjs` | esbuild → `build/jasmin/plan2_3d.html` + `.bundle.js` (page autonome) |
| `tools/rendu_html.mjs --gl` | nouveau : Chromium avec SwiftShader (cloud) ou Metal (Mac) pour une page WebGL |
```
cd studio && npm ci                                              # three + esbuild (une fois par conteneur)
node essais/jasmin/plan2_3d/bundle.mjs build/jasmin/plan2_3d.html
node tools/rendu_html.mjs build/jasmin/plan2_3d.html build/jasmin/plan2_3d_test.mp4 --gl --fps 30   # ~2,5 s/image dans le cloud
```

## Recadrage définitif du 10/11 : la fleur comme star (v3)

h : le plus beau Reel possible sur le jasmin ; plus de thé, de tasse ni de prénom ; fin « Send this to someone who loves
jasmine. 🌸 ». Canvas géométrique et 3D procédurale abandonnés pour la fleur. Direction et scénario : doc « Jasmin v3 —
la fleur comme star : direction visuelle et test » (artefact Claude).

Méthode retenue : images clés photographiques générées (même cadrage, états successifs) + morphing à flot optique.
| Fichier | Rôle |
|---|---|
| `eclosion.py` | relie les clés `bud, q1, half, q3, hero, night` (PNG, même cadrage) : flot optique DIS (OpenCV, Apache 2.0), fondu resserré, travelling avant, poussières, halo, grain → MP4 1080×1920 |
| `image_gemini.py` | image ou variation d'image par Gemini via le proxy ; refusé le 10/11 (quota gratuit à 0 pour les modèles d'image tant que le prépaiement n'est pas activé) |
```
pip install opencv-python-headless
python3 essais/jasmin/eclosion.py dossier_cles build/jasmin/v3/eclosion.mp4      # ~3 min pour 7,6 s dans le cloud
```
Les clés du test (10/11) viennent du connecteur Canva (génération d'image avec image de référence pour garder le cadrage,
944×1680) ; elles sont dans `/mnt/project-files/videos/jasmin/test_botanique/cles/`. Pour sortir une image de Canva en
pleine définition : la poser dans un design puis l'exporter en PNG. Limites : passage trois quarts → ouverte trop rapide
(il manque une clé), morphing moins fluide qu'une vraie vidéo, quota IA Canva atteint après six images.

### Épreuve du mouvement (10/11, 12:50 Paris)
h valide la direction, pas encore le mouvement : le morphing trois quarts → ouverte change l'orientation de la fleur.
Constat : les clés bud → q3 sont de profil, `hero` est de face ; aucune interpolation ne relie proprement deux points
de vue. Une clé de plus demandée « entre q3 et hero » est ressortie de profil (inutilisable), puis le quota d'images
Canva s'est épuisé. Remède sans nouvelle image : `--coupe 3.4` (morphing de profil jusqu'à q3, coupe franche vers un
plan serré de la fleur ouverte de face, la nuit tombe ensuite). Halo ramené à une diffusion constante (`--halo 0.08`).
Règle pour la suite : toutes les clés d'un même plan gardent le même point de vue ; un changement de point de vue = une coupe.
