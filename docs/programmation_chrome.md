# Programmer un short validé par le Chrome du Mac

Décision du 23/10/2026 : en attendant l'audit de l'API YouTube (et faute d'API TikTok accessible pour ce cas d'usage), Claude programme chaque short validé en pilotant le Chrome du Mac par Remote Control. L'utilisateur garde ses deux accords (« ok ép. N », « ok vidéo ép. N ») et épingle le commentaire.

## Déclencheur
Uniquement un message de l'utilisateur « ok vidéo ép. N » (ou une validation groupée qui nomme les épisodes). Alors :
1. `statut.json` → `video_validee`, puis `python3 tools/planning.py --assigner` s'il n'a pas encore de créneau ;
2. programmation sur chaque plateforme ci-dessous, à l'heure `publish_at` (affichée en heure de Paris par `planning.py`) ;
3. `statut.json` → `programme`, avec `youtube_id` et une ligne par plateforme dans `"plateformes"` (`programmé <date>` ou la raison d'un échec).

## Par plateforme
Textes : `episodes/<id>/publication.md`, à copier tels quels. Fichiers : `exports/<id>/`.

| Plateforme | Où | Fichier | À régler |
|---|---|---|---|
| YouTube | studio.youtube.com > Créer > Importer | `*_YouTube_60fps.mp4` | titre, description, pas pour enfants, catégorie Autos & Vehicles, langue anglais, « contenu modifié ou synthétique » = Oui, Visibilité > **Programmer** au créneau |
| TikTok | tiktok.com/tiktokstudio/upload (planificateur web) | `*_TikTok.mp4` | légende, « contenu généré par IA » activé, Programmer (le planificateur web accepte jusqu'à 10 jours d'avance) |
| Instagram | **plus par Chrome** : API, `tools/instagram_publish.py` publie seul au créneau (docs/instagram_api.md) | `*_Instagram.mp4` | rien, sauf épingler le commentaire dans l'appli |
| Facebook | **pas par Chrome** : API, `tools/facebook_publish.py` programme la Page dès la validation | `*_Instagram.mp4` | rien |
| Snapchat | à la main par l'utilisateur pour l'instant | `*_Snapchat.mp4` | — |

## Garde-fous
- Ne jamais cliquer sur « Publier maintenant » : seulement « Programmer », à l'heure du créneau.
- Si un fichier dépasse la limite d'import du navigateur piloté (10 Mo vue le 22/10), passer par le serveur local autorisé utilisé ce jour-là, jamais par un service tiers.
- Aucun mot de passe saisi par Claude : si une plateforme demande une connexion, s'arrêter et le dire à l'utilisateur.
- Le commentaire épinglé reste à l'utilisateur : après publication, lui rappeler le texte de `publication.json` > `commentaire`.
- Une fois l'audit YouTube obtenu, `tools/youtube_upload.py` reprend YouTube ; TikTok reste par Chrome ; Instagram est déjà par l'API depuis le 23/10.
