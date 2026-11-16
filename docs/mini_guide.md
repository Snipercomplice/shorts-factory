# Mini-guide « comment GUIDE » : envoi en message privé Instagram

Décision de h (16/11/2026 21:24) : un guide gratuit envoyé en message privé à qui commente GUIDE, réservé aux abonnés, pour bâtir l'audience avant tout produit payant. Guide : `guides/winter_manual/` (« The Winter Driving Manual », 22 pages format téléphone, 7 chapitres, 4 listes à cocher, 19 sources officielles dans `SOURCES.md`). La v1 tirée de nos Reels a été refusée par h (« pas nos vidéos », « pro max », « réelle valeur »). Outil : `tools/guide_dm.py`, interrupteur `config/guide.json`. **En service depuis le 16/11/2026 ~22:00** (go de h 21:53 : « top, il faut le convertir mtn ») : page publique https://snipercomplice.github.io/underthehood-site/manual/ (dépôt `underthehood-site`, PR #1), politique de confidentialité complétée (traces effacées après 90 jours, aucun nom), `tourner` lancé par chaque tournée du Mac (`tools/publier_au_creneau.sh`). La page est publique : le contrôle d'abonnement filtre l'envoi en message privé, pas l'accès au PDF (le partage est voulu, page 22).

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
État (identifiants de commentaires et IGSID, aucun nom) : `~/.config/shorts-factory/guide_etat.json` sur la machine qui tourne, hors git.

## Ce qui reste à la main
- **Mettre à jour le PDF** : refaire le rendu, le copier dans `underthehood-site/manual/winter-driving-manual.pdf` (et les aperçus `cover.jpg`, `card.jpg`).
- **Couper** : `actif: false` dans `config/guide.json` sur main. Délai de réponse = jusqu'à un passage de la tournée du Mac (ManyChat : instantané). Mac éteint = pas d'envoi ; les commentaires restent rattrapables 7 jours.
- Repli sans API : `python3 tools/guide_dm.py liste` sort les commentaires GUIDE à traiter ; h répond depuis l'appli avec le texte de `config/guide.json`.
- ManyChat (offre gratuite : 3 mots-clés, mention « Powered by Manychat », compte à créer par h) : inutile tant que l'API marche.

## « comment GUIDE » et A9 (gel)
Le test en cours juge le bloc A7-A9 sur les 3 premiers Reels (lavage, neige sur le toit, le prochain) avec, entre autres, « commentaires × 3 ». Des commentaires GUIDE gonfleraient ce critère et ajouteraient un signal d'engagement. Proposition :
- la vidéo ne change pas : A9 reste la dernière phrase ;
- la ligne « Free winter cheat sheet: comment GUIDE 👇 » va **dans la légende seulement**, à partir du Reel qui suit le 3e du bloc (un Reel d'attente) ;
- au bilan, les commentaires GUIDE (comptés par média par `verifier`) sont retirés du total ;
- en attendant, l'essai de h et, s'il le veut, un commentaire de notre compte sous 2-3 anciens Reels d'hiver hors bloc (essuie-glaces, statique, antipatinage) testent la demande sans toucher au bloc.
