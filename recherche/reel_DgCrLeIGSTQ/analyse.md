# Reel @titouan.ia « Instagram + Claude = une semaine de Reels sans rien toucher » (DgCrLeIGSTQ)

22/11/2026, fil « Évaluer l'outil montré dans un Reel ». Envoyé par h : « je sais qu'on a déjà, mais observe bien et dis-moi si ce ne serait pas plus pratique pour toi et moi ». Lecture : embed public + Gemini 3.6-flash (voix mot pour mot, plans) + planche 1 i/s. Vidéo non gardée.

## Ce que montre le Reel (52 s, 13,7 k abonnés, 641 vues à l'embed, 21 j'aime)
1. Claude.ai → Personnaliser → Connecteurs → « Ajouter un connecteur personnalisé » → URL `https://mcp.•••••.ai/mcp` (domaine **masqué**).
2. Page du tiers `connecteur.•••••.ai` : « Continuer avec Google / e-mail » (**création de compte**), choix Instagram / TikTok / YouTube, droits « Profil et médias », « **Publier du contenu** », « Statistiques ».
3. « Méga prompt » (obtenu en commentant CLAUDE) : lis mon profil, trouve ce qui marche dans ma niche, écris 7 hooks et 7 scripts, motion design + voix + musique, une semaine de Reels, publie un Reel par jour.
4. Fin : communauté payante « La Fabrik », lien en bio.

## Ce que l'auteur veut dire, et ce qu'il fait
- Message : « branche ton Instagram à Claude et il devient ton studio complet, sans toi ».
- Fonction réelle : **aimant à leads** (comment-to-DM → prompt → La Fabrik). Le domaine du connecteur est caché exprès : il se vend en DM.
- Tout l'écran est une **maquette animée** (compteurs 0→204 posts, 0→7 prêts, tampon « CONNECTÉ »), pas une capture. Aucune preuve qu'un Reel sort réellement de ce prompt.

## Comparaison avec ce qu'on a
| Promesse du Reel | Chez nous |
|---|---|
| Lire profil + statistiques | `stats.yml` + `tools/stats_reels.py` toutes les heures (jeton Meta à nous, même API Graph), relance à la demande (`workflow_dispatch force`), `mesures/stats_reels.csv`, tableau des Reels quotidien |
| Trouver ce qui marche dans la niche | corpus 20 chaînes, `tools/moteur_sujets.py`, `tools/decortiquer_compte_ig.py`, skill `cerveau-editorial` |
| Hook, script, motion, voix, musique | recette en chaîne, skill `film-canvas` (Canvas), voix Kore, Mixkit, verrou des règles |
| Publier chaque jour | tournée Mac + `publier.yml` d'après `statut.json` |

Un connecteur tiers passe par **la même API Graph d'Instagram** que notre jeton : il ne peut pas donner une donnée que nous n'avons pas (pas de courbe de rétention par seconde, par exemple). Il remplacerait un tuyau qui marche par un tuyau d'un inconnu.

## Verdict : non (confiance 85 %)
- Gain réel : seulement demander « les stats du dernier Reel » depuis l'app Claude sans ouvrir de fil. Le tableau épinglé et `stats_reels.csv` (relevé 17:31 Z ce jour) le donnent déjà.
- Coûts : création de compte chez un tiers (interdit) ; tarif inconnu, probablement payant ou bridé ; droit de **publier** sur un compte où rien ne se supprime ; le « 7 Reels sans rien toucher » est le contraire de la règle de h « pas de Reel pour faire un Reel ».
- Ce qui me ferait changer d'avis : un connecteur officiel Meta, gratuit, en lecture seule, ou une donnée absente de l'API Graph actuelle. Aucun dans le registre des connecteurs le 22/11 (seulement Windsor.ai, Supermetrics, Adspirer, vidIQ : comptes tiers, payants pour la plupart).
