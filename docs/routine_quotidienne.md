# Routine quotidienne : 2 shorts par jour

Plan du 22/10/2026, mis à jour le même jour au soir (demande : « un skill qui crée 2 vidéos chaque jour, à des publications calculées »).

## Ce qui tourne où

| Quand | Où | Quoi | Outil |
|---|---|---|---|
| Chaque matin, 7 h 40 Paris | Cloud, tâche planifiée | 2 scripts vérifiés + brouillons sans voix + métadonnées, dans une PR en brouillon | skill `production-quotidienne` |
| Quand l'utilisateur écrit « ok ép. N » | — | `statut.json` → `texte_valide`, créneau attribué | `tools/planning.py --assigner` |
| Chaque jour sur le Mac | Mac | voix Chatterbox, alignement, rendu final, exports | `tools/mac_quotidien.sh` |
| Quand l'utilisateur écrit « ok vidéo ép. N » | — | `statut.json` → `video_validee` | — |
| Après « ok vidéo ép. N » | Mac, Chrome piloté par Claude | programmation YouTube Studio, TikTok (planificateur web), Instagram (Meta Business Suite) | `docs/programmation_chrome.md` ; plus tard `tools/youtube_upload.py` |
| À la main | Utilisateur | épingler le commentaire ; Snapchat | — |
| Chaque jour sur le Mac | Mac | copie des commentaires des shorts publiés (lecture seule) | `tools/youtube_upload.py --lire-commentaires` |
| J+1 et J+3 | Cloud, même tâche | tri des commentaires, réponses à relire, sujets proposés | skill `commentaires-short` |
| J+2 et J+7 | Utilisateur puis cloud | chiffres Studio envoyés, recopiés dans `production/suivi_shorts.csv` | skill `analyse-shorts`, `tools/analyse_suivi.py` |
| J+14 (≥ 10 shorts), puis chaque semaine | Cloud | bilan ; diagnostic de chaque short en retrait | skill `analyse-shorts` |

Le cloud ne peut ni télécharger depuis Hugging Face ni joindre YouTube : la voix et l'envoi restent sur le Mac. Toute génération se lance sous `caffeinate -i` (déjà dans `mac_quotidien.sh`), sans jeu ouvert à côté.

## Horaires de publication (config/publication.json)

- **A : 12 h 00 heure de New York** (18 h Paris, 17 h entre le 25/10 et le 1/11, quand une seule des deux villes a changé d'heure).
- **B : 19 h 00 heure de New York** (1 h Paris).
- Pourquoi : la chaîne est en anglais, donc l'audience à viser est surtout nord-américaine ; 12 h et 19 h couvrent la pause de midi et le début de soirée côte Est, et l'après-midi côte Ouest. Sept heures d'écart : les deux shorts du jour ne se disputent pas le même premier public.
- Confiance : faible à moyenne (environ 40 %). Sur Shorts, l'heure compte moins que l'accroche, parce que le fil redistribue un short pendant des jours. Les créneaux restent fixes pendant 2 semaines pour qu'on puisse comparer A et B au bilan (colonne « créneau » du suivi) ; ensuite, YouTube Studio > Analytics > Audience > « Quand vos spectateurs sont sur YouTube » décide.

## Paliers (risque « contenu produit en masse »)

YouTube refuse ou retire la monétisation d'une chaîne dont les vidéos se ressemblent toutes et semblent produites en série. Le nombre de vidéos par jour ne suffit pas à le déclencher ; la ressemblance, si. D'où :
- 2 par jour jusqu'au bilan (au plus tôt le 06/11/2026) ; 3 par jour seulement si le bilan est au vert ; jamais plus de 4 sans revue ;
- chaque short varie l'accroche, le premier visuel et la musique (skill `script-short`, section 7) ;
- les deux validations humaines restent : le texte avant la voix, la vidéo avant la publication.

## Ce qui bloque encore l'automatique complet

1. **Fusion des PR #2 à #5** (et de celle-ci) dans `main` : la tâche planifiée part d'un clone neuf du dépôt.
2. ~~Le script de voix~~ : rapatrié le 22/10 dans `tools/voix_chatterbox.py` (commit 5933bc2), utilisé par défaut par `mac_quotidien.sh`. Pas encore lancé depuis le dépôt : le premier passage donnera la durée réelle.
3. **L'API YouTube** : créer un projet Google Cloud, activer « YouTube Data API v3 », créer un identifiant OAuth « Application de bureau », placer le fichier dans `~/.config/shorts-factory/client_secret.json`. Un projet non audité ne peut publier qu'en privé : demander l'audit « YouTube API Services » tout de suite (gratuit, quelques semaines). En attendant, Claude programme par le Chrome du Mac (décision du 23/10, `docs/programmation_chrome.md`).
4. **TikTok, Instagram** : par le Chrome du Mac (l'audit API TikTok n'est pas accordé pour ce cas d'usage). **Snapchat** : à la main.
