# Publier sans le Mac (GitHub Actions)

Depuis le 31/10, la publication YouTube + Facebook + Instagram tourne aussi sur GitHub (`.github/workflows/publier.yml` → `tools/publier_cloud.sh`), toutes les 30 min de 9 h à 23 h UTC et dès qu'un `statut.json` change sur main. La tournée launchd du Mac continue : le premier des deux qui passe publie, l'autre voit le verrou et s'abstient. Un Mac en veille ne fait donc plus rater de créneau.

**Créneau proche (15/11).** GitHub ne lance qu'une petite partie des crons (3 passages planifiés sur ~30 le 15/11) : en pratique, c'est le push de `statut.json` qui publie. Pour qu'un Reel validé « maintenant » parte sur les deux plateformes dans le même passage, Instagram traite comme échu un `publish_at` à moins de 10 min, le seuil où Facebook publie tout de suite. La tournée GitHub attend en plus un créneau Instagram situé à moins de 30 min (`instagram_publish.py --attendre-min 20`) et relit `statut.json` sur main avant l'envoi (un « attends » de h l'arrête). Un envoi Instagram raté avant la publication est refait une fois, puis le verrou est libéré. Un créneau plus lointain reste à la merci d'un cron sauté : Mac allumé, ou push de `statut.json` à l'heure.

## À faire une fois par h : copier 3 jetons du Mac vers GitHub (5 min)

Les jetons ne passent ni par le chat ni par git. Pour chacun des trois :

1. Dans le Terminal du Mac, copier le fichier dans le presse-papiers :
   - `pbcopy < ~/.config/shorts-factory/uploadpost_key.txt`
   - `pbcopy < ~/.config/shorts-factory/facebook_token.json`
   - `pbcopy < ~/.config/shorts-factory/instagram_token.json`
2. Ouvrir https://github.com/Snipercomplice/shorts-factory/settings/secrets/actions/new
3. Name = respectivement `UPLOADPOST_API_KEY`, `FACEBOOK_TOKEN_JSON`, `INSTAGRAM_TOKEN_JSON` ; Secret = Cmd+V ; « Add secret ».

Variante si `gh` est installé et connecté sur le Mac (une seule commande) :

```bash
cd ~/.config/shorts-factory && gh secret set UPLOADPOST_API_KEY -R Snipercomplice/shorts-factory < uploadpost_key.txt \
  && gh secret set FACEBOOK_TOKEN_JSON -R Snipercomplice/shorts-factory < facebook_token.json \
  && gh secret set INSTAGRAM_TOKEN_JSON -R Snipercomplice/shorts-factory < instagram_token.json
```

Comment savoir si ça marche : onglet **Actions** du dépôt → « Publication sans le Mac » : les exécutions sont vertes ; après le créneau suivant, `statut.json` de l'épisode porte ses identifiants (commit « Tournée GitHub : identifiants de publication ») et le verrou dit qui a publié (`python3 tools/verrou.py etat <id>`). Un secret absent = cette plateforme reste au Mac. Une exécution rouge = une plateforme a échoué (GitHub envoie un e-mail).

**Refaire le jeton Instagram sans le Mac (30/12).** Le secret `INSTAGRAM_TOKEN_JSON` ne contient que deux champs : `{"access_token": "<jeton>", "renouvele": "<date ISO avec +00:00>"}`. Générer le jeton dans le tableau de bord Meta (`docs/instagram_api.md`, étape 5) avec le compte @underthehood1.cars, composer la ligne dans une note, la coller dans le secret, supprimer la note, puis lancer « Publication sans le Mac » avec `test` coché pour vérifier. Page Meta non essayée sur téléphone.

Le jeton Instagram de GitHub n'est pas renouvelé (un secret ne peut pas être réécrit par la tournée) : il expire 60 jours après son dernier renouvellement sur le Mac. Dix jours avant, la tournée ajoute une puce dans `episodes/A_FAIRE_H.md` : refaire l'étape 1 pour `instagram_token.json` seulement. Le jeton de Page Facebook n'expire pas ; la clé Upload-Post non plus.

## Comment les deux tournées évitent la double publication

- **Verrou** (`tools/verrou.py`) : avant tout envoi, le script crée la branche `verrou/<id>/<plateforme>` (commit vide, message JSON `en_cours`). La création est atomique chez GitHub : un seul des deux publieurs y arrive. Après l'envoi, le verrou passe à `fait` avec l'identifiant obtenu ; l'autre publieur le recopie dans son `statut.json` sans rien envoyer. Un verrou `en_cours` de plus de 40 min (publieur planté avant l'envoi) peut être repris.
- **Fusion des statut.json** (`tools/fusion_statut.py`, `.gitattributes`) : quand le Mac et GitHub ont chacun ajouté des clés au même `statut.json`, git fusionne clé par clé au lieu de bloquer la synchro.
- **Nettoyage** (`tools/nettoyer_branches.sh`) : branches `tmp/*-<id>` et verrous supprimés quand l'épisode est publié partout.

## Ce qui reste au Mac

- Le relevé des stats (`stats_reels.py`, yt-dlp pour YouTube), le radar du lundi (yt-dlp) et la mise à jour des descriptions (`maj_descriptions.py`) : rien de tout ça ne fait rater un créneau.
- Le calage : la routine cale déjà dans le cloud (`PYTHONPATH=tools/whisper_cloud WHISPER_MODEL=small.en python3 tools/align_voice.py …`) ; la branche `tmp/align-<id>` calée par le Mac n'est qu'un secours.

## Coût

~30 exécutions par jour à 1 min + ~5 min par épisode publié (jusqu'à 20 min d'attente de plus pour un créneau Instagram proche) ≈ 1 300 min/mois, dans les 2 000 min gratuites d'un dépôt privé (GitHub Free). cloudflared (tunnel pour Instagram) : Apache 2.0.
