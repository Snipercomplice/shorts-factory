# Mini-guide « comment GUIDE » : envoi en message privé Instagram

Décision de h (16/11/2026 21:24) : un guide gratuit envoyé en message privé à qui commente GUIDE, réservé aux abonnés, pour bâtir l'audience avant tout produit payant. Guide : `guides/winter_manual/` (« The Winter Driving Manual », 22 pages format téléphone, 7 chapitres, 4 listes à cocher, 19 sources officielles dans `SOURCES.md`). La v1 tirée de nos Reels a été refusée par h (« pas nos vidéos », « pro max », « réelle valeur »). Outil : `tools/guide_dm.py`, interrupteur `config/guide.json`. **En service depuis le 16/11/2026 ~22:00** (go de h 21:53 : « top, il faut le convertir mtn ») : page publique https://snipercomplice.github.io/underthehood-site/manual/ (dépôt `underthehood-site`, PR #1), politique de confidentialité complétée (traces effacées après 90 jours, aucun nom), `tourner` lancé **sans le Mac** par GitHub Actions dans le workflow « Stats des Reels » (chaque push sur main, chaque tournée de publication, cron horaire ; depuis le 17/11/2026, accord de h 19:20 « abonnement + commentaire guide on envoie en msg privé ») et, en secours, par chaque tournée du Mac (`tools/publier_au_creneau.sh`). **Depuis le 19/11/2026** (h 11:32Z : « il faut que le message arrive directement après », carte « Mac toutes les 60 s ») : un agent launchd du Mac (`tools/com.underthehood.guide.plist`, installé par `bash tools/installer_guide_rapide.sh`) lance `tourner --rapide` toutes les 60 s (médias de moins de 7 jours ; verrou partagé avec la tournée horaire) : réponse en moins d'une minute quand le Mac est allumé, sinon au passage GitHub suivant. Le webhook Meta (instantané 24 h/24) demande un serveur public et sans doute l'accès avancé (examen de l'app) ; ManyChat est gratuit jusqu'à 25 personnes par mois seulement. **Essai réel de h (19/11/2026 11:31-11:45Z)** : la relance est partie, mais le GO est resté sans réponse, pour deux raisons : aucun passage entre le GO et le passage suivant (l'agent 60 s n'était pas encore installé), puis un passage manuel du Mac a renvoyé la relance (son état local ignore celui de GitHub Actions) et ce doublon, arrivé après le GO, le masquait. Depuis : avant toute relance, `tourner` lit les conversations des 7 derniers jours et saute toute personne qui a déjà notre relance ou le guide (l'identifiant de l'auteur d'un commentaire est celui de la messagerie, vérifié par empreinte) ; l'étape 2 lit le dernier message de la personne même si une relance le suit. `python3 tools/guide_dm.py diagnostic` montre, sans rien envoyer, commentaires GUIDE, conversations récentes et ce que `tourner` ferait (identifiants réduits à une empreinte). La page est publique : le contrôle d'abonnement filtre l'envoi en message privé, pas l'accès au PDF (le partage est voulu, page 22).

## Ce que l'API officielle permet (pages Meta relues le 16/11/2026)
| Point | Fait | Source |
|---|---|---|
| Message privé en réponse à un commentaire (« private reply ») | `POST /me/messages` avec `recipient.comment_id` ; **un seul message** par commentaire, **dans les 7 jours** du commentaire | developers.facebook.com/docs/instagram-platform/private-replies |
| Suite de la conversation | seulement si la personne répond, et dans les **24 h** qui suivent sa réponse | même page |
| Vérifier l'abonnement | `GET /{IGSID}?fields=is_user_follow_business` ; exige le **consentement** : la personne doit avoir écrit au compte (ou touché un menu). Un simple commentaire ne suffit pas | « Instagram User Profile API » |
| Notre jeton | lit compte, commentaires et **conversations** (testé en lecture seule le 16/11 20:31Z, Actions « Mini-guide (vérification) ») → `instagram_business_manage_messages` présent. Compte vu par l'API : **@underthehood1.cars** | `tools/guide_dm.py verifier` |
| Examen de l'app | **non requis** pour une app qui ne sert qu'un compte qu'on possède (accès standard) | page « App Review » |
| Webhook des commentaires (temps réel) | exige l'**accès avancé** (donc l'examen) + app en mode Live + un serveur HTTPS public → écarté ; on relit commentaires et conversations à chaque passage | page « Webhooks » |
| Limites | 750 private replies/heure, 2 appels/s aux conversations, 300 envois texte/s | « Messenger Platform rate limits » |
| Bot | les échanges automatisés doivent pouvoir être reconnus comme tels (obligatoire là où la loi l'exige) → « (Automated message) » dans chaque texte | « Messenger Platform and IG Messaging API policy » |
| Portée | Instagram (@creators, mai-juin 2024) : demander de commenter un mot précis peut limiter la portée ; puis précision : l'usage façon ManyChat (vraie demande, pas gonflement) n'est pas visé | Social Media Today, 05/06/2024 |
| Abonnement obligatoire | aucune règle Meta trouvée qui l'interdit (la politique développeurs 2.7 vise l'achat/échange d'abonnés) ; pratique courante. Confiance moyenne | developers.facebook.com/devpolicy |

Non vérifié (à lever par le premier essai) : qu'un message privé parte bien vers un commentateur **sans rôle** dans l'app en accès standard, et que l'app soit en mode Live. Un essai suffit : h commente GUIDE depuis un compte perso.

## Parcours
1. Commentaire « GUIDE » (mot entier, majuscules indifférentes) sur un de nos médias, moins de 7 jours → relance privée : « Free for followers: make sure you follow, then reply GO ».
2. La personne répond (consentement + fenêtre de 24 h).
3. Abonnée → bouton « Open the guide » (lien du PDF). Pas abonnée → « Tap Follow, then reply GO again » (2 fois au plus).
4. Un message direct contenant « guide » sans commentaire suit la même voie.
État (identifiants de commentaires et IGSID, aucun nom, purgé à 90 jours) : sur GitHub Actions, cache `guide-etat-*` restauré et réenregistré à chaque passage (jamais dans git) ; sur le Mac, `~/.config/shorts-factory/guide_etat.json`. Les deux ne se parlent pas : `tourner` relit donc la conversation (dernier mot déjà le nôtre, guide déjà parti, rappels comptés d'après nos messages) et compte sur la règle Meta d'un seul message privé par commentaire (page « Private Replies », relue le 17/11/2026). Reste un cas : deux passages à la même seconde peuvent envoyer le guide deux fois.

**Abonnement + GUIDE (règle de h, 17/11/2026)** : vérifiable par l'API officielle (`is_user_follow_business`, page « User Profile », relue le 17/11/2026), mais seulement après que la personne a écrit au compte : un commentaire seul ne donne pas le consentement. D'où la relance « abonne-toi puis réponds GO ».

## Ce qui reste à la main
- **Mettre à jour le PDF** : refaire le rendu, le copier dans `underthehood-site/manual/winter-driving-manual.pdf` (et les aperçus `cover.jpg`, `card.jpg`).
- **Couper** : `actif: false` dans `config/guide.json` sur main. Délai de réponse = jusqu'au prochain passage : en journée, quelques minutes à une heure (les push sur main déclenchent le workflow) ; la nuit, le cron horaire de GitHub saute souvent des passages, le Mac allumé comble (ManyChat : instantané). Les fenêtres Meta laissent de la marge : 7 jours pour la relance, 24 h pour le guide après « GO ».
- Repli sans API : `python3 tools/guide_dm.py liste` sort les commentaires GUIDE à traiter ; h répond depuis l'appli avec le texte de `config/guide.json`.
- ManyChat (offre gratuite : 3 mots-clés, mention « Powered by Manychat », compte à créer par h) : inutile tant que l'API marche.

## « comment GUIDE » et A9 (gel) : décidé par h le 16/11/2026 22:00
Le prochain Reel (3e du bloc A7-A9) reste normal. Les suivants : après la question A9, carton final de 2 s sans voix
« Comment GUIDE + follow / free Winter Driving Manual », même ligne en légende (décision archivée le 17/11 : la recette retire le carton de la vidéo, la légende peut garder la ligne ; `editorial/archive/reglement_2026-11-16.md`, section
« Fin comment GUIDE »). Au bilan, les commentaires GUIDE comptés par `verifier` sont retirés du total des commentaires.
Risque connu : Instagram a dit en 2024 que demander un mot en commentaire peut limiter la portée (usage façon ManyChat
non visé) ; à surveiller sur le balayage 3 s et les vues des Reels à carton.
