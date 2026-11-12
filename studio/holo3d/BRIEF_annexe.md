# Annexe du brief unique (29/10/2026) : arbitrages et archives

Règle d'arbitrage : la décision la plus récente de h l'emporte ; à défaut de décision de h, la règle la plus récente
qui a survécu à un verdict de h. Brief : [BRIEF.md](BRIEF.md).

## A. Anciennes règles archivées (rien supprimé)
| Document | Statut |
|---|---|
| `studio/holo3d/STYLE.md` (branche PR #21) et sa §0 « Mise en scène » (PR #22) | Archivés : en-tête « remplacé par BRIEF.md ». §0 fondue dans le brief §4.3 et §7. |
| `studio/holo3d/PROCEDURE.md` | Archivé : étapes fondues dans le brief §6 ; les commandes restent justes. |
| `studio/holo3d/README.md` | **Reste la référence technique** (DSL, cadrages). Pas archivé. |
| `plans/reprise_episodes_2026-10-28.md` | Archivé : partie « images FLUX » dépassée ; structure et fin reprises. |
| `recherche/mise_en_scene_2026-10-29.md`, `tri_motion_11outils_DBQ_2026-10-29.md`, `viralite_recherche_2026-10-28.md`, `ecriture_orale_2026-10-28.md` | Restent des notes de recherche (le « pourquoi »), plus des consignes. |
| `lecons.md` (scindé le 12/11 : `lecons_actives.md` + `lecons_archive.md`) | Reste à lire ; les leçons dépassées sont barrées avec renvoi au brief. |

## B. Contradictions tranchées
| # | Sujet | Positions en conflit | Tranché | Source de la décision |
|---|---|---|---|---|
| 1 | Direction visuelle | FLUX photoréaliste (28/10 17:24Z) → hologramme « au maximum » (20:35Z) → clarté d'abord (29/10 00:52Z) | Scène 3D `holo3d` en direction **v3 clarté** ; pas de FLUX | h 29/10 00:52Z + « ok go » sur la planche v3 (01:37Z) |
| 2 | Lumière | STYLE §1 : voiture graphite sombre, contre-jour orange, scanlines, aberration | Image claire (exposure 1,45, scanlines 0, aberration 0, contre-jour neutre `#8fb4ff`) | planche v3 validée ; DBQ « palette claire » |
| 3 | Rendu de la voiture | rayons X Fresnel (v2) ; « opaque + EdgesGeometry » (IA externe) ; toit/capot ôtés (v3) | `solid` + `hide` (coupe) ; pas de rayons X en bloc ; EdgesGeometry exclu (leçon « soupe de fils ») | v2 rejetée (bloc orange illisible) ; v3 validée |
| 4 | Air | particules GPU `air` (v2) ; splines à tirets (IA externe, v3) | lignes `flow` / `flow_open` ; `air: 0` | v3 validée |
| 5 | Flash | « flash + ralenti sur le moment clé » (STYLE §1.6) ; « ≤ 2 flashs » (§0) ; v3 sans flash | **Aucun flash** ; le moment clé = ralenti + secousse + son | h a signalé les flashs comme bugs (29/10) ; v3 |
| 6 | Rythme | coupes 1-2 s (leçon 3D 28/10), 1,5 s, 2-3 s, max 4 s | **2-3 s**, < 2 s seulement dans l'accroche, jamais > 3 s | h 28/10 17:32Z « images trop rapides » ; étude 16 viraux ; v3 redécoupée > 3 s |
| 7 | Texte à l'écran | karaoké mot à mot ; phrase-clé + sous-titres discrets | phrase-clé 2-5 mots + sous-titres petits | v3 validée ; DBQ |
| 8 | Accroche | question + chiffre à 0 s (20/10) ; question seule (v3) ; contraste de chiffres (DBQ) | Écran à 0 s = question-titre seule ; chiffre dit et montré avant 8 s | v3 (« +20 % à 0 s grille la révélation ») ; courbe ép. 4 (révélation avant 6-8 s) |
| 9 | Fin | question oui/non en fin de vidéo (22/10) | question-titre de l'épisode suivant ; oui/non en commentaire + description | h 28/10 16:58Z |
| 10 | Voix | Chatterbox B (20-23/10, encore écrit dans `script.json` ép. 7) | Gemini TTS **Kore** ; Chatterbox B en repli | h 28/10 17:44Z |
| 11 | Zone sûre | v3 met sous-titres (y 1500) et barre d'étapes (y 1700) sous y 1440 | Zone sûre maintenue (règle de plateforme) : sous-titres y 1300-1400, barre ≤ 1420 | leçon 20/10 ; arbitrage du brief, à vérifier sur la planche (confiance moyenne : la barre de points n'est pas vitale) |
| 12 | Ordre des montages | YouTube + TikTok ensemble (PROCEDURE) | YouTube d'abord, TikTok après le verdict de h | v3 l'a fait ainsi ; h inquiet du coût en tokens (28/10 22:04Z) |
| 13 | Nombre d'images de planche | 6 (PROCEDURE) ; 8 (v3) | 6 à 8 | — |
| 14 | Vérification | 8 images ; 10 i/s | 10 i/s sur toute la vidéo | leçon 29/10 (bugs v2 invisibles sur 8 images) |
| 15 | Budget | ≤ 150 k tokens (PROCEDURE) ; v2 ≈ 2,3 M | cible ≤ 300 k pour le YouTube, mesurée et notée | le test sert justement à mesurer |
| 16 | Bibliothèques | pmndrs/postprocessing, MeshLine proposés | rien d'ajouté : les lignes à tirets existent en three.js pur | fil v3 (01:27Z) |

## C. Choix du sujet test : ép. 7 « choc à 30 mph »
Pour : c'est l'épisode annoncé à la fin de l'ép. 6 (chaîne des fins) ; le texte existe et passe `check_script` ;
le décor clé (mur + immeuble de 3 étages) est déjà dans `holo3d` ; le sujet a une image forte (le choc) et une
cause → effet très visuelle (la voiture s'arrête, le corps continue).
Contre : il faut coder un mannequin et une ceinture (absents du modèle). C'est aussi un test utile : le brief doit
tenir quand un objet manque. Ép. 8 (une seule vitesse) demanderait un moteur et une boîte : plus de code neuf.
Conclusion : ép. 7, confiance moyenne-haute.
