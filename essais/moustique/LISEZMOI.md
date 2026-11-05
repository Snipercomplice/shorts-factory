# Essai hors niche : « 3 AM — The Mosquito Boss Fight » (5-6/11/2026)

Reel de 14 s, sans voix, sans texte, sans diagramme : une personne, un moustique, une chambre. Décision de h (5/11 23:06Z,
fil « Produire le Reel moustique hors niche ») ; protocole et hypothèse préenregistrés par GPT dans l'issue #121
(commentaire 6671839184). But : savoir si l'usine sait produire autre chose qu'une explication mécanique. Un seul Reel,
sur le compte actuel, aucune publication automatique : h valide le MP4 final.

## Ce qu'il y a ici
| Fichier | Rôle |
|---|---|
| `scene.html` | la scène entière en canvas 2D, fonction pure de l'instant `draw(t)` ; minutage `T`, palettes jour/nuit, caméra (zoom sur l'interrupteur), moustique, visage, mains ; `window.timeline()` exporte événements sonores et trajectoire |
| `son.py` | bande son à partir de `timeline.json` : bourdonnement synthétisé qui suit le moustique (panoramique, Doppler, « ricanement »), gifle, clics, grincement, ronflement, tic-tac, chute (synthèse numpy, sans licence) + souffles et montée du pack CC0/Mixkit |
| `lecture_aveugle.py` | Gemini lit les planches sans script ni son et raconte l'histoire : contrôle qu'un gag se lit sans mot |
| `tools/rendu_html.mjs` (dépôt) | rend n'importe quelle scène HTML autonome en MP4 (Playwright + ffmpeg), images clés, timeline |

## Chaîne (≈ 4 min de machine pour 14 s)
```
node tools/rendu_html.mjs essais/moustique/scene.html build/muet.mp4 --fps 30 --timeline build/timeline.json   # 57 s
python3 essais/moustique/son.py build/timeline.json build/mix.wav                                              # 2 s
bash tools/export.sh build/muet.mp4 build/mix.wav mosquito_boss_fight build/export                            # −14 LUFS, YouTube/IG/TikTok
ffmpeg -ss 4.7 -t 4.7 -i …_Instagram.mp4 -vf "fps=10,scale=180:-1,tile=8x6" -frames:v 1 planche_b.png         # contrôle 10 i/s à taille téléphone
python3 essais/moustique/lecture_aveugle.py planche_1ips.png planche_c.png                                     # lecture à l'aveugle
```
Vérifications faites avant de montrer à h : 15 images clés, planche 10 i/s de chaque segment à 180 px de large (taille d'une
vignette de téléphone), forme (1080×1920, 30 i/s, 14,0 s), −14 LUFS / crête −1,2 dBFS, aucun écran noir, lecture à l'aveugle.

## Déroulé retenu (14 s)
0,0 nuit, horloge à 3 h, respiration · 1,0 le moustique entre · 1,8 yeux ouverts d'un coup · 2,2-3,5 la main monte en douce ·
3,25 il se pose sur la joue (silence, elle louche) · 3,62 il décolle · 3,72 SLAP sur sa propre joue (secousse, étoiles) ·
3,8 il ricane au-dessus · 4,85 clic, lumière : silence, aucun moustique ; elle cherche, se gratte la tête, regarde le plafond ·
7,40 clic, noir · 7,9 BZZZ plus fort, plongée à l'oreille, yeux énormes · 8,40 clic, lumière ; elle attrape la pantoufle, la brandit ·
10,7-11,7 la caméra glisse vers l'interrupteur : le moustique y est posé · 11,8 il se tourne vers nous · 12,0 lève une patte ·
12,22-12,55 pousse le levier, noir · 12,75 BZZZ · 13,2 elle s'effondre sur l'oreiller, yeux fermés · 13,4 il repart au loin → boucle.

## Ce que l'essai a appris (limites, coûts)
- Le moteur flat2d n'a pas servi : ses scènes sont des machines et des voitures ; une comédie de personnage demande un visage
  expressif (pupilles qui suivent, sourcils, bouche, écrasement à l'impact) que le raton laveur ne sait pas faire. La scène
  a été écrite à la main en canvas, ~600 lignes, en une soirée ; réutilisable comme patron (visage, bras à deux segments, caméra).
- La lecture à l'aveugle (Gemini, 1 image/s) a lu l'histoire et le gag du premier coup, mais a vu « une bombe insecticide »
  à la place de la pantoufle (forme trop abstraite) et un bras « en accordéon » (rayures en pointillés) : corrigés avant le
  rendu final. Un accessoire se dessine par sa silhouette reconnaissable, pas par sa couleur.
- Le détecteur d'image figée (−50 dB, ≥ 1 s) signale l'ouverture (dormeur immobile) : c'est voulu ; respiration amplifiée.
- Son : un bourdonnement qui suit l'image (panoramique + Doppler) coûte 60 lignes de numpy et porte toute la comédie ; le
  silence quand la lumière s'allume est le temps fort sonore. Aucune musique.
- Coût de ce fil (estimation en fin de fil, voir journal.md) : voir l'entrée datée du 6/11 dans /mnt/project-files/journal.md.
