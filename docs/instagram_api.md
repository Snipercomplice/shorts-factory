# Instagram et Facebook par l'API officielle (sans navigateur)

Décision du 23/10/2026 : Instagram passe par l'API (« Instagram API with Instagram Login ») plutôt que par Chrome, pour économiser des jetons. Pas de Page Facebook nécessaire, pas d'App Review : l'appli reste en accès standard et ne sert qu'à nos propres comptes (rôle « testeur »). Source : developers.facebook.com/docs/instagram-platform (aperçu + Content Publishing).

L'API ne programme pas : `tools/instagram_publish.py` publie lui-même à l'heure du créneau, lancé toutes les 15 min par launchd sur le Mac (`tools/publier_au_creneau.sh`, voir l'étape 7). Il ne touche qu'aux épisodes validés (« ok vidéo ép. N ») dont `publish_at` est passé depuis moins de 6 h.

## Mise en place (une fois, ~10 min, par l'utilisateur)
Les intitulés du tableau de bord Meta changent souvent : si un bouton a un autre nom, prendre le plus proche et le signaler.
1. **Compte pro** : @underthehoodcars doit être un compte Créateur (déjà le cas).
2. **Appli Meta** : developers.facebook.com > Mes applis > Créer une appli. Nom « Under the Hood Uploader ». Cas d'usage : « Gérer les messages et le contenu sur Instagram ». Pas de portefeuille business. (Première fois : accepter les conditions développeur, vérification par téléphone possible.)
3. **Rôle testeur** : dans l'appli, Rôles de l'appli > Rôles > Ajouter des personnes > **Testeur Instagram** > `underthehoodcars`. Puis dans l'appli Instagram : Paramètres > Applis et sites web (ou instagram.com/accounts/manage_access) > **Invitations de testeur** > Accepter.
4. **Autorisations** : dans « Configuration de l'API avec connexion Instagram », vérifier que `instagram_business_basic`, `instagram_business_content_publish` et `instagram_business_manage_comments` sont listées.
5. **Jeton** : même page, section « Générer des jetons d'accès » > Ajouter un compte > se connecter avec @underthehoodcars > **Générer un jeton** > copier. Ne jamais le coller dans le chat. Dans le Terminal du Mac :
   ```
   cd ~/shorts-voix-test/repo && python3 tools/instagram_publish.py --jeton
   ```
   (coller, Entrée : rien ne s'affiche, c'est normal). Le script affiche le compte et le quota : c'est le test.
6. **Tunnel et lancement automatique** :
   ```
   brew install cloudflared
   sed -e "s#__REPO__#$HOME/shorts-voix-test/repo#" -e "s#__HOME__#$HOME#" tools/com.underthehood.instagram.plist > ~/Library/LaunchAgents/com.underthehood.instagram.plist
   launchctl load ~/Library/LaunchAgents/com.underthehood.instagram.plist
   ```
   Journal : `~/Library/Logs/underthehood-instagram.log`.
7. **Tournée 100 % automatique (29/10)** : la tournée tourne dans un dossier à elle, où personne ne travaille à la main,
   et publie aussi YouTube (Upload-Post). Plus aucune commande de publication ne passe par Claude.
   ```
   cd ~/shorts-voix-test/repo && git fetch origin main && git worktree add -b tournee ~/shorts-voix-test/tournee origin/main
   launchctl unload ~/Library/LaunchAgents/com.underthehood.instagram.plist
   sed -e "s#__REPO__#$HOME/shorts-voix-test/tournee#" -e "s#__HOME__#$HOME#" ~/shorts-voix-test/tournee/tools/com.underthehood.instagram.plist > ~/Library/LaunchAgents/com.underthehood.instagram.plist
   launchctl load ~/Library/LaunchAgents/com.underthehood.instagram.plist
   ```
   Chemin d'un épisode : « ok vidéo » → le cloud pousse `statut.json` (étape `video_validee`, `publish_at`),
   `publication.json` et `exports/<id>/` sur une branche `tmp/export-<…>` → à chaque passage, `tools/tournee_sync.py`
   copie l'épisode dans la tournée tant que rien n'est parti, Facebook et YouTube sont programmés tout de suite,
   Instagram part au créneau → les identifiants sont poussés sur `origin/tournee-statut` (à reporter dans main).

## Ce que fait chaque publication
1. Sert `exports/<id>/*_Instagram.mp4` en local et l'expose quelques minutes par un tunnel Cloudflare éphémère (adresse aléatoire, coupée juste après) : l'API exige une URL publique.
2. Crée le Reel (`media_type=REELS`, légende = `publication.json` > `instagram.caption`, `is_ai_generated=true`, partagé dans le fil), attend la fin du traitement, publie.
3. Poste `commentaire` sous le Reel. **L'épinglage reste à faire dans l'appli** (pas d'API).
4. Écrit `instagram_id` et `plateformes.instagram` dans `statut.json`.

## Limites
- Le Mac doit être allumé (pas forcément ouvert sur Chrome) au créneau ou dans les 6 h qui suivent. Le créneau B (19 h New York = 1 h Paris) tombe la nuit : laisser le Mac sur secteur, en veille, et autoriser le réveil (`sudo pmset repeat wake MTWRFSU 00:55:00`, à vérifier sur le premier soir : le réveil programmé d'un MacBook couvercle fermé n'est pas garanti).
- 100 publications par l'API par 24 h glissantes (`content_publishing_limit`).
- Jeton valable 60 jours, renouvelé automatiquement s'il a plus de 7 jours : si le Mac n'a pas tourné pendant 60 jours, refaire l'étape 5.
- Couverture du Reel : Instagram prend une image de la vidéo par défaut. Le paramètre `cover_url` existe mais demande une seconde URL publique : pas utilisé pour l'instant.

## Facebook (même appli Meta, ajouté le 23/10)
La Page reçoit ses propres Reels par la Reels Publishing API (`tools/facebook_publish.py`), sans dépendre du partage automatique d'Instagram. Facebook **sait programmer** (entre 10 min et 29 jours d'avance) et accepte l'envoi direct du fichier : pas de tunnel, le script tourne dès la validation (appelé par `mac_quotidien.sh`). Étiquette IA : `is_ai_generated=true`. Limite : 30 Reels par 24 h. Durée max 90 s.

Mise en place (une fois, par l'utilisateur) :
1. Une **Page** Facebook « Under the Hood » (pas un profil perso), dont tu es admin.
2. Dans l'appli : Cas d'utilisation > Ajouter > « Gérer tout sur votre Page » > autorisations `pages_show_list`, `pages_manage_posts`, `pages_read_engagement`, `pages_read_user_content` et `pages_manage_engagement` (commentaires : lire, répondre, poster la question) (+ `business_management` si la Page est dans un portefeuille business).
3. Outils > **Explorateur de l'API Graph** : choisir l'appli, cocher ces autorisations, « Generate Access Token », accepter pour la Page.
4. Terminal du Mac : `python3 tools/facebook_publish.py --jeton` → coller l'ID de l'appli, sa clé secrète (Paramètres > Général) et le jeton de l'Explorateur (rien ne s'affiche). Le script fabrique un jeton de Page sans expiration et n'enregistre ni l'ID ni la clé. Il doit afficher « Page « Under the Hood » … jeton valide ».

Si le partage automatique Instagram → Facebook est aussi activé dans l'Espace Comptes, **le désactiver** pour les Reels : sinon chaque short apparaîtrait deux fois sur la Page.
