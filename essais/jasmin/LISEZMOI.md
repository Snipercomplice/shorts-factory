# Pilote hors niche : « The Flower That Disappears » (jasmin, 6/11/2026)

Reel de 18-21 s demandé par h (fil « Produire le Reel jasmin The Flower That Disappears », concept et sources GPT dans
l'issue #121, commentaire 6696817142) : pourquoi retire-t-on les fleurs du thé au jasmin ? Jasminum sambac s'ouvre le soir ;
les fleurs fraîches parfument les feuilles à sec pendant la nuit, puis sont (souvent) retirées ; le parfum reste.
Fin : « The flowers leave. Their fragrance stays. » ; « Yesmine » gravé sur la tasse finale, sans explication.
Gel de production en vigueur : ce dossier ne contient que l'ÉPREUVE MUETTE demandée par h avant toute production.

## Ce qu'il y a ici
| Fichier | Rôle |
|---|---|
| `scene.html` | épreuve muette 7,5 s, canvas 2D, même patron que `essais/moustique/scene.html` (`draw(t)` pure, `DUR`, `timeline()`) : plan A bouton qui s'ouvre au soir (0-3,8 s), plan B tamis secoué, feuilles qui tombent, fleurs emportées (3,8-7,5 s) |
| `lecture_aveugle.py` | variante de celle du moustique : Gemini raconte les planches sans script (beauté et clarté au lieu du gag) |

## Chaîne (≈ 1 min machine)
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
