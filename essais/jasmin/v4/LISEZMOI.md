# Jasmin V4 : preuves en médias réels (10/11/2026)

Essai de la règle « chercher avant de fabriquer » sur le Reel jasmin : une preuve de 8 à 12 s montée uniquement avec
des photos et des vidéos existantes, sans aucune image générée ni dépense. Rien n'est publié. Rapport complet pour h :
Claude Doc « Jasmin V4 — preuve hybride en médias réels ». Méthode générale : `docs/montage_medias_reels.md`.

## Ce que contient le dossier

| Fichier | Rôle |
|---|---|
| `nuit.json` | **La preuve présentée** (9,2 s, 4 plans) : bouton vu de dessus, bouton de profil, lune en accéléré réel, fleur ouverte. Trois photos de la même série (Rafael Rodrigues, Unsplash), une vidéo (Pexels). |
| `preuve.json` | Variante « une seule plante » (9,4 s, 3 plans) : boutons et fleurs du seul clip vidéo libre de *Jasminum sambac* correct (Imam Hossain, Pexels) et la même lune. Image molle, moins de 2 px par seconde de mouvement. |
| `son.py` | Bande son des deux versions : musique Mixkit « Opalescent » calée sur les coupes, grillons Mixkit n° 1787, gain fixe mesuré vers −14 LUFS. |

## Refaire les fichiers

```bash
python3 tools/montage.py essais/jasmin/v4/nuit.json build/jasmin/v4/nuit_muet.mp4          # 4 min environ
python3 essais/jasmin/v4/son.py build/jasmin/musique/593.mp3 build/jasmin/sourcing/son/audio/mixkit_sfx_1787.wav build/jasmin/v4/son_nuit.wav
ffmpeg -v error -y -i build/jasmin/v4/nuit_muet.mp4 -i build/jasmin/v4/son_nuit.wav -map 0:v -map 1:a \
  -c:v libx264 -profile:v high -pix_fmt yuv420p -preset slow -b:v 8M -maxrate 12M -bufsize 16M -g 60 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -shortest -movflags +faststart \
  build/jasmin/v4/jasmin_v4_nuit.mp4
```

Variante : `preuve.json` → `v4b_muet.mp4`, puis `son.py … --version plante`. Les médias sources sont dans
`/mnt/project-files/medias/jasmin/v4/` (hors dépôt) et tous inscrits « retenu » dans `bibliotheque/medias.csv` ; la
musique (`593.mp3`) et les grillons se retéléchargent depuis Mixkit. Sorties livrées :
`/mnt/project-files/videos/jasmin/v4/`.

## Ce que le montage ajoute (à dire tel quel)

- Recadrage vertical et exposition relevée sur les trois photos (+0,35 à +0,4).
- Plan de lune : accéléré × 20 avec moyenne de 16 images, ciel assombri par mélange de canaux et courbe (« nuit
  américaine »). La lune n'a pas été filmée au-dessus du jasmin.
- Plan final : une avancée de 11 % qui ralentit. C'est le seul mouvement de cadre fabriqué.
- Les trois photos montrent trois fleurs différentes du même type de plante (jasmin d'Arabie à fleur double), à trois
  stades : aucune fleur n'est suivie dans le temps.

## Historique du jour et verdicts

1. Premier montage à 4 plans (boutons Pexels 36666888 puis clip Hossain) : **retiré**, deux cultivars différents
   s'enchaînaient comme une seule fleur.
2. Variante « une seule plante » et premier montage de nuit (ouverture sur 2,6 s de ciel de crépuscule Mixkit 1938).
   Critique à l'aveugle face à la v3 générée : nuit 26/50, plante 23/50, v3 21/50 ; à l'impact au format téléphone la v3
   restait devant (ouverture vide, fleur petite et sombre).
3. Montage de nuit corrigé (`nuit.json` actuel) : ouverture sur le bouton, sujet plus grand et plus clair, coupes
   franches sur les notes. Troisième critique à l'aveugle face à la v3 : 26/50 contre 22/50 (beauté 6 et 6, naturel 7
   et 2, mise en scène 5 et 5, mouvement 2 et 4, cohérence 6 et 5). À l'impact au format téléphone la v3 reste devant ;
   la preuve est jugée « en partie un diaporama ». Corriger le montage n'a pas déplacé la note (26 avant, 26 après) :
   la limite est la matière, aucun plan où la fleur bouge. Pas de quatrième montage.

Constat : les banques gratuites donnent de très belles photos de *Jasminum sambac* et un seul clip vidéo médiocre ;
aucune éclosion filmée, aucun arbuste de nuit. Dans la preuve, la fleur ne bouge jamais : seul le plan de lune est un
mouvement réel. Deux des huit critères de passage fixés par h sont manqués (meilleure que la v3 à taille téléphone,
un moment qui arrête le défilement).

Recommandation remise à h le 10/11 : ne pas produire le film complet (16 à 22 s) avec les seuls médias gratuits ;
continuer seulement si une vraie captation d'éclosion est autorisée par écrit par son auteur (pistes : lignes
« piste » de l'index, la meilleure étant le time-lapse 4K d'Adance ; brouillon de demande dans le rapport et modèle
dans `docs/montage_medias_reels.md` § 5). Sans réponse le 17/11 : arrêter le film jasmin, payer le plan d'éclosion ou
le filmer soi-même, au choix de h.
