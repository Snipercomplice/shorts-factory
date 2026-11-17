# Kit de démarrage : projet de la chaîne française (vidéos longues 15-20 min)

À lire en entier au début de chaque fil du projet « chaîne FR ». Écrit le 1/11/2026 depuis le projet « workflow
automatisation vidéo » (chaîne anglaise Under the Hood, Shorts). Les deux projets partagent **ce dépôt** : moteur flat2d,
outils, juges. Ce kit trie ce qu'on a appris : ce qui vaut pour la chaîne FR, et ce qu'il ne faut PAS importer.

## 0. La mentalité (h, 1/11 : « chercher l'optimisation maximale […] je n'ai pas envie de devoir toujours tout re-corriger »)

Le but : h ne voit jamais un défaut qu'un contrôle, une référence ou le bon sens aurait trouvé avant lui.
Ce n'est pas un slogan, ce sont des gestes à faire à chaque livraison :

1. **Viser le meilleur qui existe, pas « correct ».** Avant d'écrire ou de dessiner, regarder comment les meilleures
   chaînes du format le font (référence = médiane la plus haute, pas un coup de chance). Chaque verdict dit l'écart à
   cette référence et ce qu'il n'a pas examiné. « Si une technique 10x meilleure existe et qu'on ne l'a pas vue, c'est
   biaisé » (h, 1/11).
2. **Se relire comme h avant de lui montrer.** Regarder la vidéo et lire le texte en entier, du début à la fin, avec
   les reproches que h a déjà faits (liste ci-dessous). Corriger l'évidence tout de suite, sans demander.
3. **Toute correction de h devient un contrôle automatique**, le jour même (lint, juge, seuil chiffré). Une règle
   non contrôlée par un outil n'est pas appliquée (31/10). h ne doit jamais faire deux fois la même remarque.
4. **Chercher la cause, pas le symptôme.** Avant de corriger, se demander pourquoi la chaîne a laissé passer le défaut,
   et corriger la chaîne. Partir de la vue d'ensemble, pas du dernier défaut signalé.
5. **Proposer avant qu'on demande.** Prévenir de ce qui est logique (« le décor manque », « ce chiffre est faible »),
   proposer l'amélioration suivante en une phrase, avec une recommandation.
6. **Mesurer, puis garder ou jeter.** Comparer chaque version à la meilleure précédente ; ne garder que si c'est mieux.

Ce que h a dû corriger dans le projet anglais (à vérifier soi-même AVANT de livrer) :
- textes « catastrophiques », « embrouillés » : trop de nombres, phrases écrites, réponse avant la question ;
- vidéo « propre mais plate », « un reel comme un autre » : ouverture calme, pas de conséquence montrée ;
- « on dirait une démo de ce qu'on sait faire » : effets décoratifs au lieu d'une idée par plan ;
- « les plans sont souvent les mêmes », « toujours le même arrière-plan » ;
- voiture qui flotte dans le vide, pédale sans plancher : le contrôle « monde réel » (où, quand, sur quel sol) oublié ;
- sujet sans enjeu pour le spectateur ; information fausse ou exagérée ;
- « pas nickel » : publié alors qu'un juge avait un vrai défaut ; « tu es trop gentil » : avis complaisant.

## 1. Décisions de h (1/11/2026)

- Chaîne YouTube **française, nouvelle** (h la crée ; Claude ne crée jamais de compte ni ne saisit de mot de passe).
- Format : **vidéos longues 15-20 min**, 16:9, narration sans visage, 1er essai à 15 min.
- Thème : **comment marchent les objets du quotidien, et ce qu'ils te coûtent ou risquent**. Sujets et portes :
  `sujets/longues_fr.md` (n° 1 recommandé : monoxyde de carbone).
- Voix : **Gemini TTS `Algieba`**, homme, posée, **3,0 mots/s** à l'assemblage (h, 17/11 ; ép. 1 à 2,7), modèle `gemini-3.8-flash-tts` seulement.
  Musique : Mixkit douce (`music_mk168_staring_at_the_night_sky`), adoucie, à −32 dB sous la voix.
- Exigence : **« nickel du début à la fin »** : de vrais sujets, un vrai impact ou conseil, amené de la bonne manière.
  Rien ne sort sans tous les juges ok par chapitre, chaque chiffre sourcé et h qui a regardé la vidéo entière.
- Guide de production : `docs/video_longue_fr.md`. Rétention (14/11, hypothèses) : `docs/chaine_fr/retention.md`. Recherche : `docs/chaine_fr/recherche_video_longue_2026-11-01.md`.

## 2. Ce qui se transfère (leçons du projet anglais, toujours vraies)

Méthode
- Une seule source de règles de production (ici `docs/video_longue_fr.md`) ; toute règle nouvelle dit ce qu'elle
  remplace. Les consignes empilées se sont contredites et ont dégradé la qualité (29/10, 1/11).
- Corrections évidentes tout de suite ; seuls les paris sur la recette se mesurent, une variable à la fois, et chaque
  changement est daté au journal.
- Juger sur les stats (rétention par minute et par chapitre), pas sur l'impression.
- Une seule question ouverte à la fois à h ; Claude proactif ; toute modification GitHub faite par Claude, jamais
  demandée à h ; chaque fil fusionne ou ferme sa PR avant de se clore.
- Un fil = une livraison, puis fermé : les fils longs coûtent cher en jetons. L'inspection d'images est le poste le plus
  cher ; préférer les contrôles par le code.

Écriture
- Langage **parlé**, jamais écrit : phrases complètes d'au moins 5-6 mots, pas de fragments, mots de liaison parlés.
- Mot neuf et important en fin de phrase ; une bascule « mais » ; chaque grandeur traduite pour le spectateur ; une
  image par mécanisme ; pas de réponse avant la question.
- Une idée et au plus 2 nombres par bloc (par chapitre ici) : au-delà, h est « embrouillé ».
- Conséquence montrée et dite d'abord, ton direct (« c'est un reel comme un autre » quand ça ouvre calme).
- Chaque chiffre vérifié à la source primaire avant la voix ; les réécritures d'un juge IA inventent des faits.

Voix
- Gemini TTS sans gabarit lit les consignes à voix haute : gabarit `# AUDIO PROFILE / ## THE SCENE / ### DIRECTOR'S
  NOTES / #### TRANSCRIPT`.
- Un morceau par paragraphe (prise longue = plus rapide, moins articulée, dérive) ; régénérer une phrase avec la
  précédente puis couper au silence ; mesurer mots ÷ durée après chaque prise ; `atempo` léger plutôt que couper le
  texte ; retranscrire la voix finale entière (Whisper) avant de valider.
- Clé Gemini jamais dans le code ni le chat : injectée par le proxy du cloud.

Image et rendu (flat2d)
- Une idée par plan montrée littéralement ; une planche se juge texte caché : si l'image ne montre pas le verbe de la
  voix, le plan est à refaire.
- Jamais d'écran vide ; tout objet qui « pose » touche son sol ; vérifier une scène neuve au cadrage réel, dans les deux
  palettes ; le comique vient d'une action subie, jamais d'une échelle fausse.
- `studio/build.mjs` et `render.sh` vident `build/<id>` ; un rendu long se lance en tâche de fond
  (`run_in_background`), jamais avec `&` ; après tout changement, refaire la planche avant le juge.

Juges
- Les juges Gemini sont utiles mais instables : ne retenir que les signaux répétés sur ≥ 3 tours ; vérifier chaque P0
  sur l'image ; un juge ne mesure rien (durées, débits, comptes = le code).
- Lire le corps d'un 429 : « limit: 0 » ou « PerDay » = sauter le modèle.

Licences et argent
- Vérifier la licence commerciale avant toute brique ; lire le texte de la licence, pas un guide tiers.
- **Aucun crédit** en description : musique et sons Mixkit ou CC0 seulement.
- Ne jamais relancer une génération payante pour réessayer.

## 3. Ce qu'il ne faut PAS importer (règles propres aux Shorts anglais)

- Durée 30-45 s, ≤ 7 phrases, accroche ≤ 3 s, coupe toutes les 2-3 s, sous-titres incrustés, zone sûre des boutons.
- Créneaux de New York, 3 Shorts par jour, « Send this to someone who… », voix Kore, profil « conteur ».
- Le personnage raton laveur et la marque Under the Hood (à décider pour la chaîne FR : nouvelle identité).
- `check_script.py` et `lint_episode.py` tels quels : leurs seuils sont ceux des Shorts (un mode `--long` est à écrire).

## 4. Outils du dépôt à réutiliser

| Besoin | Outil |
|---|---|
| Voix | `tools/voix_gemini.py` (à étendre : `--long`, voix `Algieba`, profil documentaire) |
| Calage mot à mot | `tools/align_voice.py` + `tools/whisper_cloud` (Whisper `small` multilingue pour le français) |
| Images | `studio/flat2d` (à passer en 16:9), `tools/make_episode.py`, `tools/planche.sh` |
| Juges | `tools/critique_planche.py` (`--texte`, planche, `--video`), `tools/juges.py`, `tools/bord.py` |
| Son | `studio/sound.py`, `tools/mix.py`, pack Mixkit (`studio/flat2d/SCENES.md` §3) |
| Contrôle vidéo | `tools/qa_video.py` |
| Veille | `tools/veille.py`, `tools/radar.py` (à régler sur des chaînes FR de référence) |

## 5. Premier travail du nouveau projet

1. Lire ce kit, `docs/video_longue_fr.md` et `sujets/longues_fr.md`.
2. Chantier moteur (un fil, une fois) : flat2d en 16:9, épisode en chapitres rendus séparément, voix par morceaux,
   lint long, sous-titres SRT.
3. Duels à l'aveugle avec h, une variable à la fois (débit, pauses, chaleur de la voix, niveau de musique) : h répond
   gauche ou droite, sans avoir à expliquer.
4. 1er sujet (après le bilan du 6/11 du projet anglais) : sources primaires, texte par chapitre, juges, voix, rendu, h
   regarde, h met en ligne.
