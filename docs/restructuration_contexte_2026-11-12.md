# Restructuration du contexte de démarrage (12/11/2026)

Décision de h du 12/11 (« GO POUR LA RESTRUCTURATION — ACTIONS 1 ET 2 »), d'après l'audit
`/mnt/project-files/audit/audit_contexte_2026-11-12.md`. Ce document dit où est passée chaque leçon, ce que coûte le
démarrage avant/après, ce qui reste ambigu et ce que h doit faire lui-même.

## 1. Ce qui a changé

| Avant | Après |
|---|---|
| `/mnt/project-files/lecons.md` (80 Ko, ≈ 215 leçons) lu en entier au début de chaque fil | `lecons_actives.md` (8,0 Ko, 7 998 octets) lu au démarrage, copie versionnée `docs/lecons_actives.md` (secours si le fichier externe manque) ; `lecons_archive.md` (copie intégrale, ligne 3 barrée) consulté par `grep` ; `lecons.md` = renvoi de 6 lignes |
| « lire en entier » dans : instructions du projet, `CLAUDE.md`, `plans/routine_consigne.md` point 1, `bibliotheque/00_reference.md`, `studio/holo3d/PROCEDURE.md` | retiré partout (instructions du projet changées par le coordinateur le 12/11 11:42 Paris, texte proposé par ce fil) |
| Méthode jasmin dispersée dans la mémoire, le journal et `essais/jasmin/cartoon/LISEZMOI.md` | skill `.claude/skills/film-canvas/` (`SKILL.md` 21,7 Ko + `techniques_canvas.md` 3,6 Ko), chargé seulement quand on réalise un film |
| Skills et profil de chaîne au 22/10 présentés comme actuels | bandeaux : `production-quotidienne` OBSOLÈTE, `script-short` « Shorts à voix seulement », `production/chaine.md` « en partie dépassé ». Rien supprimé, rien désactivé |

Aucun fichier du moteur, aucun outil, aucun épisode modifié.

## 2. Mesure : coût du démarrage d'un fil

Méthode : octets mesurés, convertis en tokens au ratio 3,3 octets/token (calibré sur l'audit : lecons.md 80 Ko ≈ 24 k
tokens ; pas de compteur de tokens Claude joignable depuis le cloud, confiance ± 15 %). Même modèle, même tail du journal
(6 Ko), même mémoire.

| Lu au démarrage | Avant | Après |
|---|---|---|
| Instructions du projet | 0,6 Ko | 0,9 Ko |
| `CLAUDE.md` | 1,6 Ko | 2,3 Ko |
| Leçons | 80,1 Ko | 8,0 Ko |
| Fin du journal (tail) | ≈ 6 Ko | ≈ 6 Ko |
| **Total** | **≈ 88 Ko ≈ 27 k tokens** | **≈ 17 Ko ≈ 5 k tokens** |

Gain ≈ 22 k tokens par démarrage, **relus à chaque appel** tant qu'ils restent dans la conversation : un fil de 100
appels relit ≈ 2,2 M tokens de moins. Non compté : `MEMORY.md` (≈ 2,7 k, inchangé) et la charge de la plateforme (liste
des skills et connecteurs, estimée 15-25 k par appel par l'audit, que seul h peut réduire, voir § 5). Le skill film-canvas
(≈ 6,8 k tokens avec sa référence, mesuré) ne se charge que dans un fil qui réalise un film ; il remplace la relecture de la
mémoire jasmin et du LISEZMOI (≈ 10 Ko).

### Mesure par compteur (12/11 ~12:20 Paris)
Comptage réel avec le compteur de tokens de Gemini (`countTokens`, gemini-3.6-flash, via le proxy) : le compteur de Claude
n'est pas joignable d'ici, mais un même compteur appliqué avant et après mesure bien l'écart relatif (le tokenizer de
Claude compte en général un peu plus sur du français).

| Fichier | Octets | Tokens (Gemini) |
|---|---|---|
| CLAUDE.md avant / après | 1 604 / 2 299 | 457 / 647 |
| lecons.md (archive) / lecons_actives.md | 81 002 / 7 998 | 24 283 / 2 149 |
| fin du journal (6 Ko, identique) | 6 000 | 1 866 |
| **Démarrage avant / après** | **88,6 Ko / 16,3 Ko** | **≈ 26 600 / ≈ 4 650 (−82 %)** |
| skill film-canvas + techniques (seulement quand on réalise un film) | 25 256 | 6 779 |

**Portée de ce chiffre** : il mesure le contexte **initial** lu au démarrage, avec le tokenizer de Gemini. Ce n'est pas le coût total d'un film produit par Claude, qui dépend du nombre d'appels, des images lues et des retours ; il reste à mesurer au prochain film (tableau « productivité du studio »). Mesuré sur les versions du 12/11 ~12:35 Paris (après les corrections de h et la revue GPT).

## 3. Où est passée chaque leçon (vérification « rien d'important perdu »)

Toutes les leçons restent dans `lecons_archive.md`, mot pour mot. Le tableau dit lesquelles restent dans le contexte
actif (A = permanentes, B = conventions, C = production en service), lesquelles vont dans le skill, lesquelles ne sont
plus lues d'office.

| Section de l'archive | Destination |
|---|---|
| Coûts et générations (19-20/10) | A1 (« go » vérifié dans le bon fil), A6 (pas de relance facturée, plus aucun service payant). Voix Chatterbox/Kore : archive |
| Licences (19-21/10) | A3 en entier (texte de la licence, pas un guide tiers) |
| Exactitude des scripts (ép. 3, 4) | A5 (source primaire) ; chiffres d'épisode : archive |
| Contenu et format (23/10), Rétention et format | brief et `script-short` (Shorts à voix) ; « monter le volume par paliers » → C ; ouverture sur le sujet, pas d'écran vide → skill § 2 |
| Environnement et machines | B (répartition Mac/cloud, RC ne peut pas écrire dans les sous-dossiers) ; détails zsh, veille, Chrome 10 Mo : archive |
| Comptes et plateformes | A4 (mot de passe, compte, chaîne « Yaya ») ; règles TikTok/Snapchat/YouTube de création de chaîne : archive |
| Méthode de travail (22-23/10) | B (un fil = un sujet, tester avant de croire un outil) ; épinglage, tunnel cloudflared, audit TikTok : archive |
| Montage flat2d, zone sûre, `notes`, découpage (23/10-5/11, ≈ 60 lignes) | archive (moteur flat2d, format en réserve) ; principe « contrôler zone sûre avant rendu » → skill § 2 (cinquième bas) |
| FLUX, holo3d/three.js, HyperFrames (28-29/10) | archive (abandonnés) ; « le moteur n'est pas le réalisateur », « juger l'adéquation objet ↔ primitive » → skill préambule et § 3 |
| Chaîne cinéma, brief unique, GitHub = Claude (29/10) | A7 (GitHub) ; A9 (choix créatifs) ; brief unique : reste la règle des Shorts à voix (C) |
| Juges Gemini (30/10-3/11, ≈ 49 lignes) | A2 (juges pas ok = pas de publication), A10 (juges ne prédisent pas) ; réglages des juges : archive |
| Publication, tournée, verrou, cron, `publish_at` (29/10-6/11) | C en entier (tournée, verrou, quart d'heure, nuit, pilote `merge.statut`, retrait FB, IG non supprimable en A2) |
| Clarté, supervision, sujets, grille (1-5/11) | A9 (plusieurs concepts, choix de h, file vide ne déclenche rien), A10 (mesure honnête, règle provisoire) ; grille et portes : archive |
| Vidéo longue FR (1/11) | archive (projet séparé, kit `docs/chaine_fr/DEMARRAGE.md`) |
| Voix Gemini WAV, décodage (2/11) | B (fichier d'API décodé selon son type) |
| Regard extérieur (2/11 nuit) | A5 (règle de plateforme vérifiée le jour même), A10 (règle provisoire) |
| Moustique (6/11) | skill § 6, § 7 (lecture à l'aveugle), § 8 (son en deux passes) ; `techniques_canvas.md` |
| Jasmin v2-v5, médias réels (6-10/11) | skill (§ 1 histoire d'abord, § 2 ouverture, § 4 storyboard) ; morphing, banques, botanique des médias : archive ; C2PA → C ; coût des fils → B |
| Animation Canvas, jasmin, style nuit (11-12/11) | skill § 3-§ 7 et `techniques_canvas.md` (toutes les lignes) |

Décisions sensibles explicitement conservées dans le contexte actif : validation humaine (A1), contrôles avant
publication (A2), droits et crédits (A3), secrets et comptes (A4), exactitude (A5), aucun service payant (A6), GitHub
(A7), stabilisation des outils (A8), choix créatifs et gel (A9), mesure (A10).

## 3 bis. Test du skill par un lecteur neuf

Un agent sans aucun historique a lu seulement les deux fichiers du skill, puis traité un brief fictif (« Reel sur
l'erreur de faire chauffer le moteur 5 min à l'arrêt »). Résultat : un seul lieu en écran partagé (deux voitures, deux
jauges), pas de personnage attachant, fin = verdict net « parce que le sujet appelle un verdict », hook = contradiction ;
cadres clés et lecture à l'aveugle avant le rendu. Il n'a reproduit ni les cinq plans, ni le papillon, ni la fin
féerique du jasmin. Ses critiques, corrigées dans le skill : pas d'étape de vérification des faits (ajoutée en § 0) ;
« h choisit le concept » contre « pas de validation avant chaque rendu » (précisé : avancer sur le concept recommandé
sans rendu complet) ; arbitrage muet / texte / voix absent (ajouté en § 2) ; « un lieu, une caméra » trop lié au décor
du jasmin (écran partagé et schéma admis) ; exemples tous tirés de deux contes (autres formes listées) ; budget sans
cible (cible chiffrée demandée dans la fiche).

### Mise à jour 12/11 ~12:10 Paris : méthode de studio de h
h a fixé dans le fil jasmin une méthode en quatre phases. Le skill est réorganisé autour d'elle : préproduction (concept,
carte spatiale, identité graphique, storyboard plan par plan, images clés, planche des raccords, animatic léger),
validation unique GO / À CORRIGER puis verrouillage, production par scènes séparées, contrôle qualité en 8 points avec
statut fait / non vérifié, conditions de fin, limitation des retouches (plan fautif seulement, basse résolution d'abord,
stop après deux essais ratés). Les quatre erreurs à empêcher (hook qui révèle, plans-illustrations, sujet hors du meilleur
plan, animation mécanique) sont en tête. Cible de h : un prompt de trois phrases (sujet, émotion, contraintes).

### Revue GPT du 12/11 (sur la PR) et corrections
1. Règles trop absolues du skill rendues conditionnelles, avec leurs cas d'écart : « un lieu, une caméra, une histoire »
   (trajet, comparaison, ellipse, avant/après), taille du sujet à l'ouverture (repère, pas seuil), plan d'ambiance en tête
   (résultat spectaculaire, décor-énigme), raccords (coupe franche légitime pour surprendre), hook (attente plutôt que
   « une question dans la première seconde »), attente (temps fort par temps fort, respiration voulue admise).
2. Portabilité : copie versionnée `docs/lecons_actives.md` ; `CLAUDE.md` dit de la lire si le fichier externe manque et de
   la recopier à chaque modification des actives. L'archive de 80 Ko n'est pas dupliquée.
3. Chiffres resynchronisés sur les fichiers effectifs (tableaux ci-dessus) ; `lecons_actives.md` ramené sous 8 000 octets.

## 4. Ambiguïtés laissées à h (rien n'a été tranché ici)

1. **`plans/brief_episode_complet.md` dit encore « prime sur tout »** (chaîne flat2d à voix), alors que la direction du
   11/11 l'a remplacé pour les films d'animation. Ce fil l'a laissé intact et l'a rangé comme « règle des Shorts à voix,
   format en réserve » dans `CLAUDE.md` et les leçons actives. À trancher : l'archiver, ou le garder pour l'ép. 34.
2. **`plans/routine_consigne.md`** : seule la consigne de lecture a changé (point 1, et le renvoi aux leçons flat2d du
   point 1 bis). Environ 85 % du fichier décrit la production flat2d sous gel (audit § 1.C). Réécriture = autre chantier.
3. **Mémoire du projet** : 72 fiches dont ≈ 35 périmées (audit § 1.D), rappelées automatiquement sans date de validité.
   Non touchée ici (hors mission, et le coordinateur tient l'index).
4. **`docs/chaine_fr/DEMARRAGE.md`** dit « à lire en entier » : c'est le kit du projet « chaîne FR » (9 Ko), pas les
   leçons de ce projet. Laissé tel quel.
5. **Le skill film-canvas n'a pas encore servi** : sa valeur se mesurera au prochain film (tokens, retours de h).

## 5. Ce que h doit faire lui-même

1. **Débrancher les plugins et connecteurs sans rapport avec le projet** (Twilio, Bright Data, S&P Global, Slack,
   ServiceNow, Revolut X, Indeed, Jobs ; et ElevenLabs, Canva, Higgsfield, que la direction du 11/11 interdit) : leur
   liste est envoyée à chaque appel (≈ 15-25 k tokens selon l'audit, confiance moyenne), autant que lecons.md. Réglages
   claude.ai → Connecteurs / Plugins. Mesure de contrôle : le coût d'un fil comparable avant/après.
2. Rien d'autre : les instructions du projet ont été modifiées par le coordinateur.
