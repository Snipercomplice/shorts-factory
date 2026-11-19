# Ceinture « nouvelle forme » (v2) : contrôle et comparaison avec la v1

Demande de h (19/11 15:53Z, go 16:02Z) : refaire la ceinture dans la nouvelle forme (écrire en fonctions, leçons
@voiture.expliquee et Kallaway, `recherche/2026-11-19_fonctions_corps_fin_reel.md`), puis montrer les deux côte à côte.
La v1 (`essais/ceinture_enfant/moteur/`, épisode `en_ep80_childbelt`, suspendue) n'est pas touchée.

## Ce qui change, fonction par fonction

| Fonction | v1 (28,6 s) | v2 (35,8 s) |
|---|---|---|
| F1/F5 attente posée à 0 s, comprise sans le son | « Your kid pulls the seatbelt all the way out… » ; scène de nuit | **La preuve** : « A Toyota manual says if this belt traps your kid, you may need scissors. » ; ciseaux ouverts, manuel en médaillon, « SCISSORS FOR A SEATBELT? » en haut |
| Croyance cassée avant 4 s | « Most people think it's jammed » (4,5 s) | « It isn't jammed. It's doing its job. » (4,2 s) ; jauge NOT JAMMED → LOCKED BY DESIGN |
| F2 marches (mais / donc) | 2 | 4 : bloquée → second mode → sens unique → l'enfant → on ne peut rien → ciseaux |
| F3 relance vers 20 s | aucune | 13-22 s : la scène chez soi (sangle vide tirée à fond, elle revient cran par cran, pic sur « only tightens »), puis « That's why the manual says scissors » boucle sur 0 s |
| Attente payée | 23 s / 28 (82 %) | geste à 23 s / 36 (64 %), remise à zéro 27-30 s (83 %) |
| F4 fin | « Every ride. Now send this to someone with a car seat in the back. » | règle à répéter « Back seat rule: no empty belt left unbuckled. » + « Follow, and send this… », boutons montrés et touchés à l'écran |
| F6 voix | 75 mots, 2,7 mots/s, 27 % de blancs ≥ 0,25 s | 138 mots, 3,9 mots/s, 8 % de blancs ; phrases de 7 à 22 mots |
| Image | nuit éclairée par l'objet, sous-titres en bas | jour en couleur (lunette sur ciel et arbres, rehausseur bleu canard), sous-titres dans le tiers haut, jauge BELT permanente |
| Contenu nouveau | — | remise à zéro (Kia, Toyota) : la bobine rentre à fond, le cliquet se relève (médaillon) |

GUIDE : absent (sources contradictoires, consigne du fil rétention). Aucun chiffre inventé.

## Contrôles du moteur (export `export/Ceinture_v2_Instagram.mp4`, hors dépôt)
- R-coupe, R-nuit, R-cran, R-creux (4,0 s), R-fin (84 %), R-jauge, R-textes, Chef : ok.
- Durée 35,8 s : hors recette 24-27 s, voulu (nouvelle forme, comme le pitch P à 36-38 s).
- Contraste du pic : mouvement ×92 ok ; luminance ×1,3 (repère ≥ ×1,4) **à revoir** : de jour, l'image est déjà claire,
  l'éclat rouge ressort moins. Le repère vient des Reels de nuit ; à garder ou non selon ce que h voit.
- Spectateur : `spectateur/compte_rendu.md`, planches `spectateur/planche_0-3s.jpg` et `planche_film.jpg`.

## Moteur
Trois clés de fiche facultatives ajoutées (aucun film existant ne change) : `jour` (pas de nuit, vignette légère, question
contournée), `sous_titres_y` (sous-titres à la hauteur voulue, étiquettes dessous), `souffles` (respirations entre phrases).

## Fichiers
- Script `script.json` (fonction de chaque phrase), voix `voix.mp3` (prise 1, Whisper : texte exact), fiche `fiche.json`,
  objet `objet.js`, son `son_v2.py`.
- Refaire : `python3 tools/moteur_realisateur.py voix|decouper|film fiche.json`, `node tools/rendu_html.mjs film_moteur.html
  muet.mp4 --timeline timeline.json`, `python3 son_v2.py`, `bash tools/export.sh muet.mp4 mix_v2.wav Ceinture_v2 export`.
- Côte à côte : `/mnt/project-files/videos/ceinture_enfant/Ceinture_cote_a_cote_son_avant.mp4` et `…_son_nouvelle.mp4`
  (1080×1080, v1 à gauche figée sur sa dernière image après 28,6 s).

Rien ne se publie sans feu vert écrit de h pour cette vidéo.

## Ouverture refaite (19/11 17:40Z, h 17:31Z « applique ce changement… si tu penses qu'il n'est pas quali »)
Diagnostic (`essais/park/ouverture/DIAGNOSTIC.md`) : la voix ouvrait sur une autorité (« A Toyota manual says… »), l'enjeu
n'arrivait qu'à 2,5 s. Nouvelle ouverture, en fonctions :
1. 0-4,3 s, ce que vit le spectateur, sur l'objet en gros plan : « Your kid's seatbelt winds back in, click, click, click,
   and now it won't let go. » La sangle tirée à fond rentre dès 1,1 s, un cran par « click » (2,2 / 2,5 / 2,6 s), puis serre
   en rouge sur « won't let go » (3,6 s) ; jauge WINDING IN → WON'T LET GO.
2. 4,4-7,1 s, la preuve : « Toyota's manual says you may need scissors. » ; ciseaux et médaillon du manuel.
Voix : nouvelle prise Kore pour ces deux phrases (accélérée ×1,08, niveau égalisé à 0,1 dB près), le corps reste la prise
de 16:00 que h a vue. Durée 39,0 s. Contrôles moteur ok ; luminance du pic ×2,0, mouvement ×105.
Épisode : `en_ep85_childbelt3` (nouvel id : le Mac garde en cache les exports d'un épisode) ; `en_ep84_childbelt2` retirée
avant sortie. Avant/après de l'ouverture : `/mnt/project-files/videos/ceinture_enfant/Ceinture_ouverture_avant_apres.mp4`.
