# Plan « chaîne fixe » : un épisode 2D presque automatique, 5 à 10 fois moins de tokens (30/10/2026)

> **État au 8/12/2026 : chaîne en réserve.** Aucun Reel n'est sorti par cette chaîne depuis le 14/11 ; le chemin nominal de la V2 est le film Canvas (`essais/<nom>/film.html`, skill `film-canvas`), validé par h le 8/12 à 23:17 Bruxelles (`docs/refonte_2026-12-08.md`, point P1). Ce plan reste le mode d'emploi de la chaîne fixe, gardée pour le pilote ép. 143 et pour un retour éventuel.
> **Ce que la V2 annule dans ce plan**, où que ce soit écrit plus bas : le carton « FOLLOW FOR MORE! » et le carton de partage (fin V2 : boucle de phrase ou promesse de série, `editorial/recette.md`) ; « 65-95 mots » et « durée voix ≤ 30 s (YouTube) » (repère unique : `editorial/en_vigueur.json` → `reperes.film`). Les outils de cette chaîne (`tools/lint_episode.py`, `tools/make_episode.py`, `tools/check_script.py`) lisent le repère et n'ajoutent plus ce carton depuis le bloc C de la refonte (9/12/2026).

Validé par h le 30/10 00:47Z (carte : « Oui, mouvement continu »).
But (h, 29/10) : une chaîne de production de shorts quasi automatique, peu coûteuse en tokens, au niveau « viral », pas « démo ».
Recherche qui fonde ce plan : `/mnt/project-files/recherche/chaine_automatique_modeles_2026-10-30.md`.
Point de départ mesuré : ép. 7 avec le brief = 240 k tokens, 45 min, 5 tours d'images, 1 session Mac ; l'ép. 9 en 2D se rend dans le cloud en 4 min.

## 1. Architecture cible

```
catalogue + radar ─► sujet ─► texte ─► voix Gemini ─► calage (Mac, tournée) ─► découpage.json ─► episode.json ─► lint ─► planche ─► h ─► rendu cloud ─► son ─► exports ─► qa_video ─► h ─► statut.json ─► tournée Mac
      IA (Opus 5.5)   IA      IA      script         script, 0 token            IA (20 lignes)   script       script   script    PORTE 1   script       script  script    script     PORTE 2   script          publie
```

- **L'IA n'écrit que deux choses** : `script.json` (texte, faits, grille de partage) et `decoupage.json` (une ligne par plan : phrase, scène de la bibliothèque, paramètres, moment des changements). Elle ne touche ni au code, ni à `episode.json`, ni aux images en routine.
- **Le code fixe fait le reste** : `make_episode.py` (découpage → `episode.json`, moments résolus sur les mots réels), `lint_episode.py` (contrôles avant rendu), `planche.sh` (8 images clés + texte + minutage en une seule planche), `qa_video.py` (contrôles après rendu), `produce.sh` (déjà là).
- **Bibliothèque de scènes paramétrées** (`studio/runtime/elements/flat2d.js`, 11 scènes aujourd'hui : rue, route, pédale, roue, vue de dessus, volant, coupe moteur, graphe, schéma de flux, téléphone, carton ; 2 indicateurs : chrono, pédale). Chaque scène est décrite dans `studio/flat2d/SCENES.md` par **le verbe qu'elle montre** (freiner, bloquer, braquer, chauffer, envoyer), ses paramètres et un exemple. Le découpage choisit une scène par verbe de la voix.
- **Une scène neuve par épisode, pas plus** : codée par Fable (≈ 30 k tokens), versée à la bibliothèque, documentée dans SCENES.md. Elle garantit que chaque épisode a une chose qu'aucun autre n'a (règle YouTube « contenu inauthentique » et leçon Trilogy : un gabarit à cases uniformise). Après 10 épisodes la bibliothèque couvre la plupart des sujets voiture.
- **Deux portes pour h** : la planche (texte + 8 images + durée, en une image) et la vidéo. La porte texte seule disparaît : le texte se lit sur la planche. La voix est générée avant la planche (3 k tokens, régénérée si h change une phrase) pour que la planche ait le vrai minutage.
- **Le Mac ne fait plus que des tâches sans Claude** : calage mot à mot (faster-whisper) comme étape de la tournée launchd (branche `tmp/align-<id>` poussée par le cloud, `words.json` renvoyé par la tournée), radar, publication. Plus de session Remote Control en routine.
- **Deux modèles** : Fable 5.1 pour le gabarit (ce chantier) et les scènes neuves ; Opus 5.5 pour la routine (sujet, texte, découpage). Jamais Sonnet.

## 2. Contrôles automatiques (remplacent mes inspections d'images)

Avant rendu (`lint_episode.py`, sur `episode.json` + `words.json`) :
- schéma respecté, chaque mot cité existe, aucun silence > 0,5 s dans la voix, durée voix ≤ 30 s (YouTube) ;
- aucun intervalle > 4 s sans changement visuel (règle 6), aucun plan sans scène (écran vide), transitions ≤ 0,35 s de fondu ;
- indicateur présent dans tous les plans, fil rouge présent dans ≥ 4 plans, une seule chose orange par plan, boucle (première et dernière scène de même famille) ;
- musique différente des 3 derniers épisodes, « FOLLOW FOR MORE! » ≤ 1 s, carton partage présent ;
- texte : `check_script.py` 0 alerte, 65-95 mots, ≤ 2,7 mots/s, une seule bascule « but ».

Après rendu (`qa_video.py`, sur les exports) :
- durée vidéo = durée voix ± 0,3 s, −14 LUFS ± 1, 1080×1920, 60 i/s ;
- `blackdetect`/`freezedetect` ffmpeg : aucune image noire ou figée > 0,4 s (défaut de l'ép. 4 et des shaders) ;
- rendu brouillon `SAFE_ZONE=1` à 2 i/s puis détection des cadres jaunes par pixels : 0 débordement ;
- sous-titres : aucun groupe > 18 caractères, aucun mot interpolé dans `words.json` ;
- planche de contrôle à 10 i/s produite automatiquement (ce que je regarde si un test échoue, pas avant).

Chaque contrôle est un test de régression : il doit rattraper un défaut déjà vécu (écran vide 0,4 s, blanc de 2 s, coche dans la bande droite, roue invisible NaN).

## 3. Étapes ordonnées, avec critère de réussite

| # | Étape | Qui | Critère mesurable |
|---|---|---|---|
| 0 | Relever le coût de l'ép. 10 (compteur du fil) comme référence | coordinateur | chiffre noté dans `mesures/` |
| 1 | `studio/flat2d/SCENES.md` + `studio/flat2d/schema.json` (scènes, verbes, paramètres, exemples) ; `decoupage.json` écrit à la main pour les ép. 9-2D et 10 | Fable, 1 fil | les deux épisodes se décrivent entièrement avec le schéma |
| 2 | `tools/make_episode.py` générique + `tools/lint_episode.py` | Fable, même fil | `make_episode` régénère l'ép. 10 et le rendu est identique ; un découpage volontairement cassé (mot absent, trou de 6 s, deux oranges) est refusé avec un message clair |
| 3 | `tools/planche.sh` : build + 8 images clés à l'échelle 0,5 + texte + minutage → une image dans `/mnt/project-files/videos/<id>/planche.png` | Fable | ≤ 2 k tokens pour que Claude la lise ; h la juge seule |
| 4 | `tools/qa_video.py` + tests sur les anciens défauts | Fable | les 4 défauts connus sont rattrapés sur les anciens fichiers |
| 5 | **LIVRÉ 30/10** : calage dans la tournée Mac (`tools/calage.sh` + `publier_au_creneau.sh` étape 5, protocole testé sur un dépôt local ; le vrai premier calage se mesure à l'ép. 11) ; brief v2 (`studio/holo3d/BRIEF.md`, règles 1, 5, 8, 12 ; §6 à 2 portes) ; pack : 10 musiques Mixkit ; `silence_before_pic` ; champ `nouveaute` | Fable | un `voix.mp3` poussé sur `tmp/align-<id>` revient aligné en ≤ 30 min, 0 Remote Control |
| 6 | Skill `episode-2d` (la procédure pour Opus 5.5) + ép. 11 produit par **Opus 5.5** avec Fable en relecture seulement | Opus 5.5 | ≤ 60 k tokens, ≤ 45 min, ≤ 1 tour de planche, « ok vidéo » de h |
| 7 | Routine 7h40 remise sur le skill (1/jour), 2/jour après le bilan du 06/11 si les stats tiennent | coordinateur | 5 épisodes de suite dans le budget, sans scène neuve codée par Fable plus d'une fois sur deux |

Ordre imposé par les dépendances : 1 → 2 → 3 → 4 en un seul fil Fable (≈ 1 journée, estimation ≈ 400 k tokens une fois pour toutes), 5 en parallèle si possible, 6 seulement quand 1-5 passent.

## 4. Métriques d'usine (relevées à chaque épisode dans `mesures/chaine.csv`)

| Métrique | Aujourd'hui | Cible |
|---|---|---|
| Tokens par épisode (routine) | 240 k (ép. 7) ; ép. 10 à relever | ≤ 60 k, soit ≤ 2 k par seconde publiée |
| Temps d'horloge cloud | 45 min + session Mac | ≤ 45 min, 0 session Mac |
| Tours de reprise (planche ou vidéo refusée) | 2-5 tours d'images | ≤ 1 |
| Secondes validées par jour | ~30 s | 30 s, puis 60 s après le bilan |
| Qualité (stats IG/YT à H+24) | ép. 7 : 55 % à 8 s, partages 0 | ≥ 50 % à 8 s, partages ≥ 0,5 %, abandon ≤ 26 % |

Si un épisode sort du budget tokens, on cherche la cause (scène manquante, voix refaite, planche refusée) avant d'en produire un autre : c'est le « taux de reprise » de Zack D Films.

## 5. Ce qui reste à h

- Porte 1 : « ok planche ép. N » (ou une phrase à changer) ; porte 2 : « ok vidéo ép. N ». Rien d'autre en routine.
- Arbitrage **tranché par h le 30/10 (carte) : mouvement continu**, coupe franche seulement sur un pic (chiffre, échec) ; charte flat2d et brief règle 9 mis à jour.
- Épinglages et réponses aux commentaires restent manuels (limites des API).

## 6. Risques et ce qui ferait changer le plan

- **Uniformité** (confiance haute que c'est le risque n° 1) : si deux épisodes de suite se ressemblent sur la planche, la scène neuve passe de « 1 max » à « 1 obligatoire ».
- **Calage sur le Mac** : si le Mac est éteint, l'épisode attend ; repli = `estimate_words.py` recalé sur le dernier épisode (planche provisoire), calage réel avant rendu.
- **Opus 5.5 n'atteint pas la qualité** : on le verra à l'ép. 11 (tours de planche > 1, texte réécrit par Fable). Alors : découpage par Fable, texte par Opus, et on remesure.
- **Gemini TTS indisponible (503)** : repli Chatterbox sur le Mac via la tournée (même mécanisme que le calage).
