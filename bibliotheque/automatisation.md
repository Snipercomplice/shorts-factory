# Automatisation

La chaîne qui produit sans h : outils, juges, routine, coûts. [← index](INDEX.md)

| Document | Contenu |
|---|---|
| [README : la chaîne étape par étape](../README.md#comment-ça-marche) | chaque étape, son outil, où elle tourne |
| [Usine à Reels, gabarit vue conducteur (3/12)](../production/gabarit_conducteur/README.md) et [premiers films comparés à la barre](../production/gabarit_conducteur/essais_2026-12-03.md) | un sujet en une ligne → brouillon contrôlé : menaces, sources officielles, neuf temps, voix, son Mixkit, contrôles, barre câbles-pince à la validation ; limites (quota voix, écriture) |
| [Gabarit « geste + coupe » de l'usine (4/12)](../production/gabarit_geste/README.md) | le geste du spectateur puis l'intérieur de la machine ; deux gestes sourcés, premiers films (porte et aveugle passés, image sous la barre) |
| [Base des procédés du moteur (22/11)](../editorial/procedes/README.md) | comment un fil ou un moteur interroge le savoir du projet par étape de la recette, et comment la base apprend des stats H+24 |
| [Moteur de la vidéo longue 16:9 (chaîne FR)](../docs/chaine_fr/moteur_long.md) | projet « chaîne FR » : ordre des commandes du texte au kit (voix par paragraphe, rendu par chapitre, −14 LUFS, SRT, contrôles), garde-fou « Shorts identiques », ce qui manque (1/11) |
| [Plan « chaîne fixe »](../docs/chaine_fixe_plan_2026-10-30.md) (copie [projet](/mnt/project-files/plans/chaine_fixe_plan_2026-10-30.md)) | épisode 2D presque automatique, 5 à 10 fois moins de tokens (30/10) |
| [Consigne de la routine 7 h 40](/mnt/project-files/plans/routine_consigne.md) | la routine qui produit les 3 épisodes du jour |
| [docs/routine_quotidienne.md](../docs/routine_quotidienne.md) | ancien plan de routine (22/10, 2 shorts/jour) |
| [Skill production-quotidienne](../.claude/skills/production-quotidienne/SKILL.md) | OBSOLÈTE (12/11) : ancienne chaîne 2 shorts/jour |
| [Comment font les chaînes automatisées qui marchent](/mnt/project-files/recherche/chaine_automatique_modeles_2026-10-30.md) | optimisation des tokens, chaîne quasi automatique (30/10) |
| [Karpathy sur GitHub](/mnt/project-files/recherche/karpathy_github.md) | règle garder/jeter (autoresearch), rien à installer (30/10) |
| [Mesure tokens/temps holo v2](/mnt/project-files/mesures/holo_v2_tokens_temps_2026-10-28.md) | coût d'un fil de création (28/10) ; suivi courant : `mesures/chaine.csv` |
| [Audit du contexte chargé par Claude (12/11)](/mnt/project-files/audit/audit_contexte_2026-11-12.md) | ce que chaque fil charge, tailles, verdicts par document et fiche mémoire ; base de la restructuration |
| [mods/vue-ensemble](../mods/vue-ensemble/README.md) | panneau « vue d'ensemble » (ce qui attend h, épisodes en cours) |
| [Références externes par étape](../recherche/veille/REFERENCES.md) | ce que font les chaînes virales en permanence, étape par étape ; lu par chaque juge (brief §6 bis, `tools/veille.py`) |
| [Veille 1/11 : voix](../recherche/veille/2026-11-01_voix.md) | 1re veille : recette vocale de Zack D. Films, ChrisFix, Kurzgesagt ; balayage « 10x » des autres étapes |
| [Veille 3/11 : planche](../recherche/veille/2026-11-03_planche.md) | veille hebdo du juge planche (gemini-3.5-flash-lite) contre les chaînes de référence du radar du 2/11 |
| [Essais radicaux](../recherche/veille/ESSAIS.md) | un créneau par semaine (mercredi A) ; n° 1 = personnage 2D narrateur |
| [Spectateur : voir et entendre un Reel sans Gemini (18/11)](../recherche/spectateur_2026-11-18.md) ([copie projet](/mnt/project-files/recherche/spectateur_2026-11-18/spectateur_2026-11-18.md)) | `tools/spectateur.py` : compte rendu seconde par seconde (voix au mot, hauteur, fins de phrase, émotion, sons, coupes, OCR, objet à 0-2 s) + planches sous-titrées ; classement des prises de voix ; corpus de 28 Reels : aucune mesure de forme de l'ouverture ne sépare nettement (étendue de hauteur 0-2 s : même sens que le moteur à scripts, ρ = −0,29, p = 0,14) ; 100 Shorts d'autres chaînes comparés dans chaque chaîne : musique, montage, bruitages ne séparent pas |
| [Récolte des petits comptes Instagram qui percent (19/11)](../recherche/outliers_ig/2026-11-19.md) | `tools/outliers_ig.py` : 12 comptes, 28 outliers (lectures ≥ 2× la médiane et ≥ 3× les abonnés) ; @voiture.expliquee lu en entier : 5 de ses 7 plus gros Reels sont nos anciens sujets, 100-1 000× plus vus ; lecture dans [l'analyse du Reel @shirley.contenu](../recherche/reel_DfsIMU4oofm/analyse.md#suite--le-récolteur-est-construit-h-1911-1159z--oui-maintenant-) |

Outils de la chaîne (usage en tête de chaque fichier) : juges `bord.py`, `juges.py`, `analyste.py`, `veille.py` (brief §6 bis), `make_episode.py`, `lint_episode.py`, `plans_vus.py`, `planche.sh`, `critique_planche.py` (juge Gemini + secours), `qa_video.py`, `test_chaine_fixe.py`, `bibliotheque.py`.
- [Base des procédés : copie du plan](/mnt/project-files/procedes/plan_base_procedes.md) et [exemple de brief (levier)](/mnt/project-files/procedes/exemple_brief_levier.md) : 22/11 : copies projet du plan et d'un brief produit par `tools/procedes.py`
- [Relecteur séparé : conception et test à rebours (23/11)](../recherche/2026-11-23_relecteur_separe.md) : `tools/relecteur.py` (Gemini, repli agent Claude neuf) sur levier v2, point mort v1, airbag v2 et le témoin passager v4 ; attrape les contradictions son/image, pas le goût de h ; [relectures complètes](/mnt/project-files/recherche/relecteur_2026-11-23/relectures.md)
| [Les 3 premières secondes contre les virales](../production/gabarit_conducteur/trois_secondes_2026-12-04.md) | planches 0-3 s des virales du créneau contre nos films, écarts, porte de forme mesurée branchée dans l'usine (4/12) |
