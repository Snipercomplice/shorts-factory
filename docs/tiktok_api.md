# TikTok : brouillons envoyés par l'API

Décision du 23/10/2026 (choix de l'utilisateur) : TikTok reçoit chaque short en **brouillon** dans la boîte de réception de l'appli (Content Posting API, « upload to inbox »), à l'heure du créneau. L'utilisateur touche la notification, colle la légende, active « Contenu généré par IA » et publie (~30 s). La publication directe est exclue : TikTok n'audite pas les outils internes, et sans audit elle reste privée.

Script : `tools/tiktok_upload.py`, lancé toutes les 15 min par `tools/publier_au_creneau.sh` (launchd).

## Mise en place (une fois, par l'utilisateur)
1. Mini-site en ligne (dépôt GitHub public `underthehood-site` + Pages) : il porte les pages de confidentialité et de conditions exigées par TikTok, et `tiktok.html`, la page de retour de connexion qui affiche le code à coller.
2. developers.tiktok.com > se connecter avec le compte TikTok de la chaîne > Manage apps > **Connect an app** (« Under the Hood Uploader »).
3. Renseigner : icône (`marque/uh_2_nuit_orange_800.png`), catégorie, description, URL des conditions et de la confidentialité (mini-site). Plateforme : **Web**, URL du site.
4. Ajouter les produits **Login Kit** (redirect URI : `https://snipercomplice.github.io/underthehood-site/tiktok.html`) et **Content Posting API**. Autorisations : `user.info.basic`, `video.upload` seulement. Ne pas activer « Direct Post ».
5. **Sandbox** d'abord : créer un sandbox, ajouter le compte de la chaîne comme « target user », puis tester (étape 6). Si le brouillon ne passe pas en sandbox : « Submit for review » avec une vidéo de démo (connexion, consentement, brouillon reçu dans l'appli).
6. Terminal du Mac : `python3 tools/tiktok_upload.py --connexion` → client key, client secret (onglet de l'appli), puis le code affiché par la page de retour. Il doit afficher « Compte TikTok « … » : jeton valide ».

## Limites
- Pas de légende ni d'étiquette IA par l'API pour un brouillon : à faire dans l'appli au moment de publier (la légende est dans `publication.json` > `tiktok.caption` et affichée par le script).
- Jeton d'accès 24 h renouvelé automatiquement ; jeton de renouvellement valable 365 jours.
- Non vérifié : fonctionnement du brouillon en sandbox (confiance ~50 %).
