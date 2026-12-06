# Analyse et stats

Mesurer ce qui marche. [← index](INDEX.md)

| Document | Contenu |
|---|---|
| `mesures/stats_reels.csv` | relevé horaire automatique (`tools/stats_reels.py`, 1 h à 8 jours après la sortie) |
| [Analyse virale ép. 7-16](/mnt/project-files/recherche/analyse_virale_ep07-16_2026-10-31.md) | rétention et partages par sujet, intérêt de Windsor.ai (31/10) |
| [Reel « retention graph » analysé](/mnt/project-files/recherche/reel_DfrEJGFTZ7J/analyse.md) | 14/11 : grille hook / buildup / payoff d'un créateur (@robertmckeaveney), verbatim des 9 conseils et ce qui s'applique à nos Reels ; appliquée au Reel « la dernière pince » |
| [Pourquoi une idée simple nous bat (pluie @jeetlo.ai)](../recherche/reel_Dfbh8sBkhAT/analyse.md) | 22/11 : Reel 3 M d'un compte de 3 k ; même médiane que nous, 4× plus de Reels > 100 k ; point mort et moteur à l'arrêt ×60-2 000 chez eux ; cause = rôle du spectateur (pari + mesure), règles de fabrication muettes dessus ; lot test « Devine d'abord » proposé |
| [Méta-audit des trouvailles](../recherche/2026-12-06_meta_audit.md) | 6/12 : 24 trouvailles recalculées, 8 tiennent (mesure), 5 contredites, 11 non prouvées (fabrication) ; nuance FB H+12 (phares d'en face) ; actions appliquées |
| [Plan du test de durée 5 contre 5](../recherche/2026-12-06_test_duree_5_contre_5.md) | 6/12 : 45-55 s contre 20-30 s, mêmes jours, dans le créneau ; non lancé, attend le go de h |
| [Test de durée : tirage et calendrier](../recherche/2026-12-06_test_duree_tirage.md) | 6/12 : lancé sur le go de h ; 10 sujets tirés au hasard dans les deux bras, une paire par jour du 7 au 11/12 |
| [Rythme et taux de percée](../recherche/2026-12-03_rythme_et_taux.md) | 3/12 : 79 Reels à H+24 ; 20 % de percées les jours à 4 ou plus contre 22 % les jours à 1 ; jamais plus de 2 percées par jour ; le rythme suit les sujets acceptés |
| [Rafale du 30/10](../mesures/rafale_2026-10-30.md) | 1 Reel toutes les 2 h : cannibalisation, plafond YouTube |
| [Bilan à 2 semaines](/mnt/project-files/strategie/bilan_2_semaines.md) | critères fixés avant de publier ; bilan prévu le 06/11 |
| [Skill analyse-shorts](../.claude/skills/analyse-shorts/SKILL.md) | bilan, diagnostic d'un short faible |
| [Journal des corrections](../production/analyses/journal_corrections.md) | une ligne par diagnostic et son résultat |
| [Bilans des Reels](../mesures/bilans_reels.md) | tableau H+3 / H+24 / H+72 de chaque Reel Instagram, régénéré à chaque relevé automatique (`.github/workflows/stats.yml`) |
| [Motif des Reels qui percent](../recherche/motif_reels_percent_2026-11-16.md) | 16/11 : 16 Reels Canvas + filet comparés (coût, moment, % regardé, partages, 0 s) ; hypothèse coordinateur démentie ; hypothèse « habitude qui coûte cher × situation du moment » et 3 sujets ; [copie](/mnt/project-files/recherche/motif_reels_percent_2026-11-16.md) |
| [Analyste](../mesures/analyste.md) | `tools/analyste.py` : % regardé et partages ‰ par épisode à H+24, calibrage des juges (leur note prédit-elle le % regardé ?) ; même bloc dans la vue d'ensemble |
| `mesures/chaine.csv` | coût (tokens, temps, reprises) par épisode |
| `production/suivi_shorts.csv`, `tools/analyse_suivi.py` | suivi des chiffres |
| [Patterns des Reels qui percent (17/11)](../recherche/2026-11-17_patterns_reels_perces.md) | 29 Reels Canvas, 7 gagnants contre 20 flops, 12 traits codés (Fisher) : coupe de l'objet 7/7 contre 8/20 ; aucun visage de mascotte ni décor de jour à 0-3 s chez les gagnants ; nuit éclairée par l'objet + coupe + sans mascotte = 5/7 contre 0/20 (trouvé après coup) ; menace corps à 0 s réfutée ; deux niveaux (≥ 5 ‰ partages contre < 1 ‰) ; test = Reel 4 et les 4 suivants ; codage `mesures/traits_reels_17-11.csv` ; [copie](/mnt/project-files/analyses/2026-11-17_patterns_reels_perces.md), [planche](/mnt/project-files/analyses/planche_patterns_17-11.jpg) |
| [Données inexploitées (18/11)](../recherche/2026-11-18_donnees_inexploitees.md) | inventaire des relevés et croisements jamais faits : partages nuls pendant l'audition (la percée se décide avant), balayage précoce nécessaire pas suffisant, météo × sujet (6/10 contre 1/13 pendant le gel), Facebook jamais mesuré, commentaires jamais lus ; 8 pistes classées (preuve, coût, arrêt) ; `tools/croisements_stats.py` ; [copie](/mnt/project-files/recherche/2026-11-18_donnees_inexploitees.md) |
| [Traits des gagnants recodés à l'aveugle sur 72 Reels (23/11)](../recherche/2026-11-23_codage_aveugle_reels.md) | planches anonymes codées par des juges Gemini sans stats (`tools/codage_aveugle.py`), puis croisées : seul le gros plan d'objet à 0 s passe la correction (11 gagnants sur 12, confondu avec l'époque) ; coupe utile mais pas nécessaire (9/12) ; « 7/7 », « 0 flop sur 20 », main à 0,3 s et fausse solution jouée réfutés comme séparateurs ; codes et croisements [v2](../mesures/codage_aveugle/croisement.md), [v1](../mesures/codage_aveugle/v1/croisement.md) ; planches `/mnt/project-files/recherche/codage_aveugle_2026-11-22/planches/`, [copie projet](/mnt/project-files/recherche/codage_aveugle_2026-11-22/analyse.md) |
