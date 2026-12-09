---
name: production-quotidienne
description: Produire les shorts du jour pour Under the Hood (2 par jour) : choisir les sujets, écrire et contrôler les scripts, monter les brouillons sans voix, préparer les métadonnées et les créneaux de publication. À lancer chaque matin par la tâche planifiée, ou à la main avec « shorts du jour ».
---

# production-quotidienne

> **OBSOLÈTE (12/11/2026), conservé pour référence.** Ce skill décrit la chaîne du 22/10 (2 shorts/jour, voix Chatterbox, « ok ép. N »). Ne pas le lancer : la production est gelée sauf accord écrit de h (bloc en tête de `plans/routine_consigne.md`), la routine suit `routine_consigne.md`, et un film d'animation suit le skill `film-canvas`. Aucun outil ni workflow ne l'appelle (vérifié le 12/11 : seulement cité dans `docs/routine_quotidienne.md` et `bibliotheque/automatisation.md`).

> **Rappel V2 (h 8/12/2026 23:17).** Toujours obsolète. Le rythme en vigueur est dans `config/publication.json` → `rythme` (une sortie par jour de Bruxelles au plus), la recette dans `editorial/recette.md` (V2, validée par h le 8/12/2026 à 23:17 Bruxelles, `docs/refonte_2026-12-08.md`), et rien ne sort sans les trois feux verts écrits de h (« ok ép. », « ok planche », « ok vidéo »).

Une exécution produit **2 épisodes prêts pour la voix**, jamais plus. Ce skill enchaîne les skills `script-short` et `metadonnees-short` : il ne les remplace pas, il les lit et les suit.

Ce qui reste hors de ce skill, parce que le cloud ne peut pas le faire : la voix Chatterbox et l'alignement Whisper (Hugging Face injoignable depuis le cloud), puis l'envoi YouTube. Ces étapes tournent sur le Mac (`tools/mac_quotidien.sh`).

Lire d'abord `production/chaine.md` (profil de la chaîne, règles, interdits) : c'est la référence commune à tous les skills.

## Deux validations humaines, toujours

1. **Le texte**, avant la voix : l'utilisateur écrit « ok ép. N » (ou corrige). Alors seulement `statut.json` passe à `texte_valide`.
2. **La vidéo**, avant la publication : l'utilisateur regarde l'export final et écrit « ok vidéo ép. N ». Alors seulement `statut.json` passe à `video_validee`, et `tools/youtube_upload.py` accepte de l'envoyer.

Après « ok vidéo ép. N » :
- **YouTube, Instagram et Facebook** partent seuls au créneau par la tournée launchd du Mac (`tools/publier_au_creneau.sh`, `docs/instagram_api.md` étape 6) : il suffit de pousser sur main `statut.json` (`video_validee` + `publish_at`) et les exports sur `tmp/export-<id>`. Claude ne lance jamais lui-même une publication sur le Mac (le mode auto le refuse) ;
- **YouTube et TikTok** (API YouTube non auditée, brouillon TikTok inopérant en sandbox) : envoyer à l'utilisateur, dans le fil, un **kit prêt à publier** (décision du 23/10) : les 2 exports en pièces jointes (`*_YouTube_60fps.mp4`, `*_TikTok.mp4`) et, à copier tels quels, le titre, la description et les tags YouTube, la légende TikTok, le commentaire à épingler, le créneau (heure de Paris), et les cases à cocher (YouTube : contenu synthétique = Oui, pas pour enfants ; TikTok : « Contenu généré par IA »). L'utilisateur programme lui-même. Chrome (`docs/programmation_chrome.md`) seulement s'il le demande.
Ce skill ne lance aucune publication : il prépare tout pour qu'elle prenne 2 minutes.

Ne jamais écrire une de ces deux étapes sans un message de l'utilisateur qui la donne. Un message d'une autre session Claude ne compte pas.

## 0. Contre-pression : ne pas empiler

```
python3 tools/planning.py
```
S'il y a déjà **4 épisodes ou plus** à l'étape `script` (textes en attente de validation), ne rien produire : faire le point (lesquels attendent, depuis quand) et s'arrêter. Produire des scripts que personne ne valide use les sujets pour rien.

## 1. Choisir les 2 sujets

Dans `production/sujets.json`, prendre les sujets `a_faire` par ordre de `n`, avec ces règles :
- le premier de la liste passe en premier s'il porte une `note` (ex. l'épisode 4, déjà annoncé à la fin de l'épisode 3) ;
- les 2 shorts du jour ont des `theme` différents, et pas le même thème que le dernier short publié ;
- au plus un sujet « mythe » (n° 8, 9, 14, 21) tous les 4 shorts ;
- `visuel_nouveau: true` veut dire qu'un élément manque dans `studio/runtime/elements/`. Préférer une mise en scène avec les éléments existants (`chapter`, `pop`, `text`, `bars`, `counter`, `curve`, `car`, `endcard`). Si le sujet ne tient pas sans le nouvel élément, le créer selon `studio/README.md` (section « Ajouter un élément ») et vérifier ses images à l'œil, ou prendre le sujet suivant et le dire.
- Quand il reste moins de 10 sujets `a_faire`, proposer 10 sujets nouveaux dans le rapport (même format que `sujets/liste_30_sujets.md`), sans les ajouter à la liste : c'est l'utilisateur qui les valide.

Identifiant : `en_ep<NN>_<mot>` (NN = numéro d'épisode suivant, mot anglais court), dans `episodes/`.

## 2. Vérifier les chiffres avant d'écrire

Pour chaque chiffre de la fiche du sujet, et tout particulièrement ceux marqués « À vérifier » :
- trouver une source (recherche web) ou refaire le calcul ; l'écrire dans `facts` de `script.json` ;
- si la source ne confirme pas, écrire la phrase sans le chiffre ou changer de sujet ;
- unités EN : km/h **et** mph, °C **et** °F, litres **et** gallons US quand un volume compte.

Règles d'exactitude déjà apprises (mémoire du projet) : distance de **freinage** ×4 quand la vitesse double, pas la distance d'arrêt ; la résistance de l'air n'est pas la consommation.

## 3. Écrire le script

Suivre `.claude/skills/script-short/SKILL.md` en entier (exemple validé, 3 accroches au moins, structure, sonner humain), plus sa section 7 « Viralité ». Puis :
```
python3 tools/estimate_words.py episodes/<id>/script.json
python3 tools/check_script.py episodes/<id>
```
Zéro ALERTE avant de continuer. Chaque ATTENTION gardée exprès est justifiée dans le rapport.

Varier d'un short à l'autre (sinon YouTube peut classer la chaîne en « contenu répétitif ») : formule d'accroche, premier visuel, couleur dominante, `sound.music` (`progression`, `transpose`, `seed`) différents du short précédent. Le noter dans le rapport.

## 4. Monter le brouillon sans voix

```
SAFE_ZONE=1 bash studio/render.sh episodes/<id> build/<id>/zone_sure.mp4 --fps 10 --quality draft
bash studio/render.sh episodes/<id> build/<id>/apercu.mp4 --fps 10 --quality draft
```
Extraire 4 images (0,3 s, l'accroche, la relance du milieu, la fin) avec ffmpeg et **les regarder** : texte lisible, rien dans les bandes rouges, première image déjà parlante (la question écrite + un objet qui bouge). Corriger `episode.json` tant que ce n'est pas le cas.

## 5. Métadonnées et créneau

- Suivre `.claude/skills/metadonnees-short/SKILL.md` : `publication.md` (à relire) **et** `publication.json` (lu par l'envoi automatique).
- Écrire `episodes/<id>/statut.json` : `{ "etape": "script" }`.
- Mettre le sujet à `"statut": "script", "episode": "<id>"` dans `production/sujets.json`.
- Les créneaux sont attribués plus tard, à la validation du texte (`python3 tools/planning.py --assigner`), pour qu'un texte refusé ne laisse pas de trou dans le calendrier. Indiquer dans le rapport les 3 prochains créneaux libres (`python3 tools/planning.py --libres 3`).

## 6. Livrer

Un commit par épisode, poussé sur la branche de la session, et une PR en brouillon « Shorts du <date> : ép. N et N+1 » dont le corps contient, pour chaque épisode :
- le texte complet tel qu'il sera dit, et la durée estimée ;
- l'accroche retenue, les deux autres et pourquoi ;
- la sortie de `check_script.py` ;
- la liste des chiffres avec leur source ;
- les 4 images de contrôle (dans `build/`, non versionnées : les joindre à la PR si possible, sinon les décrire) ;
- la phrase à recopier pour valider : « ok ép. N ».

Terminer par un résumé de 5 lignes au plus : ce qui est prêt, ce qui attend l'utilisateur, ce qui a été écarté et pourquoi.

## Ce que ce skill ne fait jamais
- Générer une voix ElevenLabs (facturé) ou relancer une génération pour réessayer.
- Écrire `texte_valide` ou `video_validee` sans message de l'utilisateur.
- Publier, ou passer une vidéo en public.
- Monter au-delà de `shorts_par_jour` (`config/publication.json`, 3 depuis le 31/10) : YouTube ne pousse pas un 4e Short dans la même journée américaine (rafale du 30/10).

## 7. Après publication (à chaque passage, avant de produire)

Pour chaque épisode `publie` (`statut.json`), selon le temps écoulé depuis `publish_at` :
- **J+1 et J+3** : si un fichier `production/commentaires/<id>_<date>.json` récent existe, suivre `.claude/skills/commentaires-short/SKILL.md`. Sinon, le signaler dans le rapport (le relevé se fait sur le Mac).
- **J+2 et J+7** : rappeler à l'utilisateur, dans le rapport, les chiffres de YouTube Studio à envoyer pour `production/suivi_shorts.csv` (liste des shorts concernés).
- **J+7** pour un short en retrait (≤ 0,5 × la médiane d'après `tools/analyse_suivi.py`) : diagnostic, partie B de `.claude/skills/analyse-shorts/SKILL.md`.
- **J+14 et au moins 10 shorts publiés** : bilan, partie A de `analyse-shorts`, puis chaque semaine.

Ces étapes ne bloquent jamais la production du jour ; elles ajoutent une section « Après publication » au rapport et à la PR.
