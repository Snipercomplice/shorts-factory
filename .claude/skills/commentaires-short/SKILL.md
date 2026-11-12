---
name: commentaires-short
description: Trier les commentaires d'un short publié, préparer des réponses à relire, repérer les questions qui reviennent (futurs sujets) et ce qu'il faut masquer. À lancer à J+1 et J+3 après publication, ou à la main avec « commentaires de l'ép. N ».
---

# commentaires-short

Ne publie rien, ne masque rien, ne répond à personne : ce skill écrit un fichier que l'utilisateur relit, puis il répond lui-même (ou valide un envoi explicitement). Idée reprise du « pack YouTube » de La Fabrik (skill `youtube-commentaires`), réécrite pour nos Shorts ; leur texte n'est pas copié (conditions d'utilisation).

## Entrées
- `production/chaine.md` (voix, règles, interdits) : à lire d'abord.
- Les commentaires : `production/commentaires/<id>_<date>.json` (écrit sur le Mac par `python3 tools/youtube_upload.py --lire-commentaires`), ou collés par l'utilisateur pour TikTok, Instagram et Snapchat (préciser la plateforme).
- `episodes/<id>/script.json` (`facts` : les seuls chiffres qu'on a le droit de citer) et `publication.json` (la question de fin).

## 1. Trier
Une ligne par commentaire, dans une de ces classes :
- **réponse à la question** (« 130 », « 110 ») : on les compte, c'est le vote ;
- **question** sur le sujet ;
- **correction** (le spectateur pense qu'on s'est trompé) ;
- **désaccord** ;
- **positif** ;
- **idée de vidéo** (« do one on turbos ») ;
- **spam ou insulte**.

## 2. Vérifier chaque correction avant tout
Une correction est soit juste, soit fausse, jamais « intéressante ». Refaire le calcul ou trouver une source :
- si le spectateur a raison : le dire à l'utilisateur en tête du fichier, proposer la réponse qui le reconnaît, et ajouter une leçon dans `/mnt/project-files/lecons_archive.md` (fin du fichier ; aussi dans `lecons_actives.md` si la règle vaut pour tous les fils) ;
- s'il a tort : réponse courte avec le fait et sa source, sans ironie.

## 3. Préparer les réponses
Pour les 10 commentaires les plus utiles au plus (questions, corrections, désaccords d'abord ; puis les plus aimés) :
- 1 à 2 phrases en anglais, dans la voix de `chaine.md`, avec une relance quand elle vient naturellement (une question en retour) ;
- aucun chiffre absent de `facts` ou d'une source citée ;
- jamais deux réponses identiques, jamais « Great question! » ;
- rien de juridique, médical ou financier ; rien qui promette une vidéo à une date.

## 4. Ce qu'on en tire
- **Vote** : décompte des réponses à la question de fin (ex. « 110 : 14, 130 : 9 »). Il peut nourrir l'accroche d'un prochain épisode (type « la question qu'on nous pose » de `script-short`).
- **Questions qui reviennent** (au moins 2 personnes, ou 1 très aimée) : les proposer comme sujets, au format de `sujets/liste_30_sujets.md`, en fin de fichier. Ne pas les ajouter à `production/sujets.json` : l'utilisateur valide.
- **À masquer** : spam et insultes, sans y répondre.
- **À épingler** : la question de fin si elle n'est pas encore épinglée, sinon le meilleur commentaire de spectateur.

## 5. Rendre
`production/commentaires/<id>_<date>_reponses.md` :
1. en tête, ce qui demande une action : corrections justes, commentaires à masquer, commentaire à épingler ;
2. tableau commentaire | classe | réponse proposée ;
3. le vote ;
4. les sujets proposés.

Contrôle avant de rendre : chaque réponse sonne comme `chaine.md` ; chaque chiffre est dans `facts` ou sourcé ; chaque correction a été vérifiée.
