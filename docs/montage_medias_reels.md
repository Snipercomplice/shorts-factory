# Monter un film avec des médias réels existants

Règle de h (10/11/2026) : **script → chercher les meilleurs médias → construire le montage → ne fabriquer que ce qui manque.**
Un bon réalisateur choisit ses images avant d'en fabriquer. Si un sujet demande dix plans introuvables, c'est une
information sur le sujet, à peser avant de le choisir.

## 1. La méthode, dans l'ordre

1. **Script visuel.** Chaque moment de la narration reçoit une *fonction d'image* : preuve (on montre le fait),
   ambiance (on installe un lieu, une heure, une humeur : jamais présentée comme une observation), révélation
   (l'image que le spectateur attendait). Une fonction, pas une illustration mot à mot.
2. **Recherche.** D'abord l'index `bibliotheque/medias.csv`, puis les banques (Pexels, Pixabay, Unsplash, Wikimedia
   Commons, Flickr, iNaturalist, NASA), puis les créateurs (YouTube, Reddit, Vimeo) et les banques payantes pour les
   plans rares. Une recherche limitée aux banques gratuites rate les captations rares (leçon du 10/11 : les
   time-lapses d'éclosion du jasmin existaient, sur YouTube).
3. **Contrôle de chaque média, en le regardant** : identité du sujet (les étiquettes sont souvent fausses), licence
   relue sur la page, auteur réel (pas une re-publication), pas d'image générée, qualité après recadrage 9:16.
4. **Droits.** Sans crédit : Pexels, Pixabay, Unsplash (hors Unsplash+), Mixkit, Coverr, CC0, domaine public, NASA.
   CC BY : seulement si h accepte une ligne de crédit. Écartés : CC BY-SA, NC, ND, « editorial ». Licence standard
   YouTube / Reddit / Vimeo : autorisation écrite de l'auteur (modèle de demande dans le dossier du film), ou achat
   si l'auteur vend le plan en banque payante. On ne télécharge jamais une vidéo d'une plateforme sans licence libre.
5. **Index.** Chaque média contrôlé a sa ligne dans `bibliotheque/medias.csv` (statut `retenu`, `reserve`,
   `ecarte`, ou `piste` pour une captation dont les droits restent à obtenir).
6. **Montage** avec `tools/montage.py` : il refuse toute source absente de l'index ou non `retenu`.
7. **Ce qui manque** seulement : le fabriquer (image générée, 3D, animation), ou changer le script.

## 2. L'outil `tools/montage.py`

```bash
python3 tools/montage.py decoupage.json --planche planche.jpg    # deux images par plan : on regarde avant de rendre
python3 tools/montage.py decoupage.json --image 7.5 image.png    # une image précise
python3 tools/montage.py decoupage.json sortie.mp4 --echelle 0.5 # brouillon rapide
python3 tools/montage.py decoupage.json sortie.mp4               # rendu final muet (1080×1920, 30 i/s)
python3 tools/montage.py decoupage.json --manifeste sources.md   # tableau plan → source → licence → auteur
```

Le son se mixe à part (voix, musique, ambiance), puis `tools/export.sh` assemble. Pour une pièce courte sans voix,
assembler directement avec ffmpeg (recette dans `essais/jasmin/v4/LISEZMOI.md`) : `export.sh` applique `loudnorm` et un
débruitage qui ne conviennent pas à 10 s de musique et de grain voulu.

### Format du découpage

```json
{
  "format": {"l": 1080, "h": 1920, "ips": 30},
  "duree": 18.0,
  "ouverture": 0.5, "fermeture": 0.8,
  "credits_acceptes": false,
  "look": {"ombres": [0.94, 0.99, 1.07], "hautes": [1.03, 1.0, 0.96], "force": 0.6,
           "contraste": 1.04, "saturation": 0.95, "vignette": 0.30, "grain": 0.012},
  "sources": {
    "bouton": {"fichier": "/mnt/project-files/medias/jasmin/x.jpg", "page": "https://…", "licence": "Pexels", "auteur": "…"}
  },
  "plans": [
    {"source": "bouton", "debut": 0.0, "fin": 3.4,
     "cadre": {"de": [0.45, 0.50, 0.95, 0], "a": [0.45, 0.50, 0.62, -1], "courbe": "lineaire"},
     "entree": {"type": "fondu", "duree": 0.5},
     "video": {"depart": 4.0, "vitesse": 0.6, "interp": "melange", "filtres": "deshake"},
     "etalonnage": {"blanc": {"cible": [1.0, 0.985, 0.955], "force": 0.7, "lum": 0.80},
                    "exposition": -0.3, "contraste": 1.05, "saturation": 0.9, "verts": 0.7, "temperature": -0.1},
     "flou": [[0, 10], [1.2, 0]],
     "derive": 0.004, "miroir": false}
  ],
  "textes": [{"texte": "Send this to someone who loves jasmine. 🌸", "debut": 16.4, "fin": 18.0, "y": 0.80, "taille": 46, "fondu": 0.6}]
}
```

- **`sources`** : `page` est l'URL de la page du média, celle de l'index. `fichier` est le fichier local (hors dépôt,
  dans `/mnt/project-files/medias/<sujet>/`).
- **`cadre`** : `[cx, cy, h, rot]`. `cx, cy` = point visé, en fraction de la source (0 à 1) ; `h` = part de la
  hauteur de la source couverte par l'image (1 = toute la hauteur, 0,5 = zoom ×2) ; `rot` = roulis en degrés.
  `de` seul = cadre fixe : c'est le choix par défaut (voir § 4). `de` → `a` sur la durée du plan ; `courbe` :
  `lineaire` (défaut : un mouvement constant se coupe mieux), `lisse`, `entree`, `sortie`. Plus de deux positions :
  `"cles": [[t, cx, cy, h, rot], …]` (t en secondes).
- **`entree`** : `coupe` (défaut), `fondu` (enchaîné), `fondu_noir`. Pendant un fondu, le plan précédent continue.
- **`video`** : `depart` (seconde de la source), `vitesse` (0,5 = ralenti ×2 ; 14 = accéléré ×14, un vrai
  time-lapse à partir d'un plan fixe), `interp` : `proche`, `melange` (images fondues), `mouvement` (interpolation
  de mouvement, à regarder de près) ; `filtres` : filtres ffmpeg libres.
- **`etalonnage`** : `blanc` mesure les pixels les plus clairs du plan (les pétales) et les ramène vers un blanc et
  une luminance cibles : c'est la référence commune qui fait tenir ensemble des images d'origines différentes
  (`zone` = `[x0, y0, x1, y1]` pour mesurer dans une partie de l'image). Puis `exposition` (diaphragmes),
  `temperature` (+ chaud), `teinte` (+ magenta), `contraste`, `pivot`, `noirs`, `gamma`, `saturation`, `verts`
  (saturation du feuillage seul). `exposition`, `saturation`, `contraste`, `temperature` acceptent des clés
  `[[t, valeur], …]` : la lumière peut tomber pendant le plan.
- **`flou`** : nombre ou clés `[[t, rayon], …]` : mise au point qui se fait ou se défait.
- **`derive`** : dérive lente de caméra tenue (0,003 à 0,006), pour qu'une photo respire.
- **`look`** : appliqué à tout le film après les raccords : virage des ombres et des hautes lumières (R, V, B),
  contraste, saturation, vignette, grain.
- **`textes`** : centrés, `y` en fraction de la hauteur, `police` : `serif`, `serif-italique`, `sans` ; émojis en couleur.

### Garde-fous

- Source absente de `bibliotheque/medias.csv`, ou statut autre que `retenu…` : rendu refusé (`--sans-controle`
  seulement pour un brouillon de travail qui ne sort pas du dossier `build/`).
- Licence à crédit obligatoire : rendu refusé tant que `credits_acceptes` n'est pas `true` (décision de h).
- Un cadre qui sort de la source est signalé (le bord serait rempli par effet miroir).

## 3. Ce que l'outil ne fait pas

Il n'invente aucun pixel : pas de morphing, pas d'image intermédiaire, pas de parallaxe reconstruite, pas de retouche.
Deux points de vue différents se raccordent par une coupe ou un fondu, jamais par une déformation (leçon du 10/11).
Un élément gênant dans une prise réelle (un insecte dans la fleur, une signature) se règle par un autre cadre, un autre
média, ou une décision explicite de h : l'effacer change la nature de l'image.

## 4. Mise en scène : ce que les preuves jasmin V4 ont fixé (10/11)

Exemple complet : `essais/jasmin/v4/` (découpages `nuit.json` et `preuve.json`, bande son `son.py`, mode d'emploi
`LISEZMOI.md`). Trois montages se sont succédé le même jour ; chaque règle ci-dessous vient d'un défaut relevé par un
contrôle indépendant.

- **Ouvrir sur le sujet, grand et clair.** Un plan d'ambiance en tête (2,6 s de ciel) a été jugé « écran vide » : c'est
  la fenêtre où le défilement se décide. Le sujet occupe au moins la moitié de la largeur, au centre ou au-dessus, hors
  du cinquième bas que l'interface d'un Reel recouvre. Une photo sombre se relève (`"exposition": 0.35`) et se contrôle
  (99e centile de luminance sous 235).
- **Cadre fixe par défaut.** Un zoom lent posé sur chaque photo fait un diaporama. Au plus une avancée par film, sur la
  révélation, amortie (`"courbe": "sortie"`), et dite comme telle : c'est un mouvement de cadre fabriqué.
- **Le mouvement vient du sujet, et il se mesure** en déplacement net sur une seconde, à l'échelle de l'écran. Le flux
  image à image le surestime. Sous 5 px par seconde, le plan est perçu fixe. Ne jamais simuler une caméra tenue à la
  main (`derive`) pour faire passer une photo pour une vidéo.
- **Accéléré réel.** Un plan fixe de 52 s où la lune dérive de quelques pixels devient, à `vitesse: 20` avec
  `tmix=frames=16` (flou de pose longue), un mouvement de 54 px par seconde. C'est du temps réel compressé : on peut le
  présenter tel quel.
- **Chaque coupe a un sens, et elle peut être franche.** Changer d'axe sur le même sujet (plongée, puis profil) donne du
  rythme sans rien fabriquer. Relais de forme : la forme claire garde sa place à l'écran d'un plan au suivant (bouton,
  lune, cœur de la fleur) ; les cadres se calculent à partir des positions mesurées dans les sources.
- **L'éclosion se raconte par une ellipse** tant qu'aucune captation réelle n'est autorisée : bouton, coupe, fleur
  ouverte. Aucun plan ne prétend montrer l'ouverture, aucun fondu ne relie deux fleurs différentes.
- **Une seule plante par film.** Formes simple et double ne se suivent pas ; le plus sûr est la série d'un même
  photographe (même pied, même fond). La colonne `identification` de l'index porte la forme. L'identité se contrôle en
  pleine résolution (calice, feuilles) : une vidéo « jasmine » retenue sur vignette était un rosier.
- **Cohérence des astres.** Un fin croissant au crépuscule et une lune gibbeuse ne tiennent pas dans la même nuit.
- **Une seule palette.** On aligne les plans d'ambiance sur le plus beau média du sujet. Un ciel de crépuscule devient
  nuit par mélange de canaux puis courbe dans `video.filtres` (`colorchannelmixer=rr=1:gr=0.7:gg=0.3:br=0.8:bb=0.2`,
  puis `curves`) : étalonnage « nuit américaine », à déclarer.
- **Son.** La coupe se pose une image avant l'attaque de la note (mesurer l'enveloppe par tranches de 10 à 20 ms). Une
  pièce de moins de 15 s se met à niveau par un gain fixe mesuré (`ebur128`) ; la normalisation `loudnorm` en deux
  passes dérive sur une durée aussi courte. Limiteur à −2 dB : l'encodage AAC remonte la crête de quelques dixièmes.
- **Un regard indépendant avant de livrer.** Une critique à l'aveugle (essais renommés, face à la version précédente)
  a relevé à chaque fois ce que l'auteur du montage ne voyait plus.
- **Ce que les banques gratuites n'ont pas** pour une fleur précise : l'éclosion filmée, la plante entière de nuit, le
  vent sans crédit. Ces plans passent par une autorisation écrite de l'auteur d'une captation, jamais par un
  téléchargement de plateforme.

## 5. Demander une autorisation à un auteur

Une captation trouvée sur YouTube, Vimeo, Reddit ou Bilibili reste sous licence standard : elle s'inscrit à l'index en
« piste », on n'en télécharge rien, et elle n'entre dans un montage qu'après une réponse écrite de son auteur.

- La demande est envoyée par h (commentaire sous la vidéo, courriel ou page publique de l'auteur), jamais par un fil.
- Elle dit l'usage exact : durée empruntée, plateformes, chaîne monétisée, transformations (recadrage vertical,
  étalonnage). Elle ne propose aucun paiement et demande les conditions de l'auteur, ainsi que le fichier d'origine.
- La réponse se garde comme preuve : capture, adresse et date dans la colonne `qualite` de la ligne de l'index, qui
  passe alors à « retenu ». Un crédit demandé par l'auteur est une exception à la règle « pas de ligne de crédit » : h
  décide.

Modèle (à adapter) :

> Hello! Your jasmine time-lapse is beautiful. I make short vertical videos for Instagram, Facebook and YouTube Shorts
> (a small monetized channel). May I use about 6 to 10 seconds of this footage in one short video about Arabian
> jasmine? I would only crop it to vertical and adjust the colour. Please tell me your conditions, and whether you
> could share the original file. A written reply here is enough. Thank you!
