---
name: metadonnees-short
description: Préparer le titre, la description, les hashtags et les réglages de publication d'un short validé, pour YouTube, TikTok, Instagram et Snapchat. À utiliser une fois les exports finaux validés, avant toute publication.
---

# metadonnees-short

Lire d'abord `production/chaine.md` (profil de la chaîne, voix, règles, interdits).

Ne publie rien : ce skill produit un fichier `episodes/<id>/publication.md` que l'utilisateur relit, puis publie lui-même (ou valide explicitement un envoi).

## Entrées
- `episodes/<id>/script.json` : `title`, `lines`, `facts`, `lang`.
- Les exports finaux (`exports/<id>/`) : durée réelle.

## Règles communes
- **Titre = la question de l'accroche, mot pour mot** (`script.json` > `title`). C'est la seule recette mesurée sur les outliers de la niche (voir `tools/outliers.py`). Pas de majuscules partout, pas d'emoji dans le titre, pas de « #shorts » dans le titre.
- **Aucun chiffre absent de `facts`.** La description peut détailler un chiffre de la vidéo, jamais en ajouter un.
- **Une seule demande**, la même que la fin de la vidéo (la question à un mot pour les commentaires).
- Unités : km/h et mph, litres et mpg si la chaîne est en anglais.
- Nettoyer chaque texte : `python3 third_party/instagram-agent-skill/humanize.py texte.txt --report` (caractères invisibles, tirets longs, tournures IA).
- **Étiquette « contenu IA / synthétique » activée partout** (voix de synthèse) : décision de l'utilisateur pour tous les comptes.

## Par plateforme

| Plateforme | Titre / légende | Description | Hashtags | Réglages |
|---|---|---|---|---|
| YouTube Shorts | titre = question (≤ 100 caractères, viser ≤ 60) | 2-3 phrases : la réponse en une ligne, le chiffre clé avec sa source courte, la question pour les commentaires | 3 au plus en fin de description (`#cars #howcarswork #shorts`) | Contenu modifié ou synthétique : oui ; « conçu pour les enfants » : non ; catégorie Autos & Vehicles |
| TikTok | légende = question + chiffre clé (≤ 150 caractères visibles) | rien de plus | 3 à 5, niche d'abord | Étiquette « contenu généré par IA » ; compte personnel (pas Business) |
| Instagram Reels | les ~125 premiers caractères portent l'accroche (contrôle : `caption.py --truncate 125`) | 1-2 phrases + la question | 5 au plus | Étiquette IA ; couverture : bloc `couverture` de `publication.json` (question que le spectateur se pose devant l'objet, mot clé `*…*`, seconde du film où objet et enjeu se voient) puis `node tools/couverture.mjs episodes/<id>` → `images/couverture.jpg` (0 ALERTE), envoyée seule par les publieurs IG et FB |
| Snapchat Spotlight | question courte | — | 1 à 3 `#` | Profil public ; longueur maximale à vérifier dans l'app (non vérifiée) |

## Contrôles avant de rendre
```
python3 third_party/instagram-agent-skill/humanize.py episodes/<id>/publication.md --report
python3 third_party/instagram-agent-skill/caption.py legende_instagram.txt --truncate 125
```

## Fichier lu par l'envoi automatique
En plus de `publication.md`, écrire `episodes/<id>/publication.json`, avec exactement les textes YouTube de `publication.md` :
```json
{ "youtube": { "title": "…", "description": "…", "tags": ["cars", "how cars work"] },
  "instagram": { "caption": "… (légende Instagram complète, hashtags compris, ≤ 2 200 caractères)" },
  "tiktok": { "caption": "… (légende TikTok ; collée à la main sur le brouillon, l'API ne la transmet pas)" },
  "commentaire": "50 or 100? Which one surprised you?" }
```
`commentaire` = la question de fin de la vidéo, postée sous le short par `tools/youtube_upload.py --commenter` une fois en ligne, et sous le Reel par `tools/instagram_publish.py`, puis épinglée à la main (aucune des deux API ne sait épingler).

## Ce qu'on rend
`episodes/<id>/publication.md` avec un bloc par plateforme (titre, description, hashtags, réglages à cocher), prêt à copier-coller, et la liste des chiffres utilisés avec leur ligne de `facts`.
