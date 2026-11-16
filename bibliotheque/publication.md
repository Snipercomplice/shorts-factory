# Publication

Envoyer les vidéos sur YouTube, Instagram, Facebook (TikTok abandonné). [← index](INDEX.md)

| Document | Contenu |
|---|---|
| [docs/publication_cloud.md](../docs/publication_cloud.md) | publier sans le Mac : GitHub Actions, jetons en secrets, verrou (31/10) |
| [docs/instagram_api.md](../docs/instagram_api.md) | Instagram et Facebook par l'API officielle, tournée launchd (étape 6) |
| [Autorisations Meta](/mnt/project-files/strategie/autorisations_meta.md) | permissions de l'appli « Under The Hood Uploader » (23/10) |
| [Combien de Shorts par jour ?](/mnt/project-files/recherche/rythme_publication_2026-10-30.md) | cadence par plateforme (30/10) ; décision actuelle : 3/jour, créneaux 7/12/17 h New York (`config/publication.json`) |
| [Metricool pour publier ?](/mnt/project-files/recherche/metricool_publication.md) | Metricool vs Upload-Post (22/10) ; YouTube passe par Upload-Post |
| [Audit YouTube API : réponses](/mnt/project-files/audit/youtube_audit_reponses.md) | formulaire prêt à copier ; preuves dans `/mnt/project-files/audit/youtube/` et `audit/site/` |
| [YouTube à la main ép. 16-18](/mnt/project-files/publication/youtube_main_ep16-18.md) | publication manuelle de secours (31/10) |
| [Skill metadonnees-short](../.claude/skills/metadonnees-short/SKILL.md) | titre, description, hashtags, exceptions |
| [Mini-guide « comment GUIDE »](../docs/mini_guide.md) ([guide](../guides/winter_cheat_sheet/LISEZMOI.md), [sources du guide](../guides/winter_cheat_sheet/SOURCES.md)) | guide gratuit réservé aux abonnés envoyé en message privé : ce que l'API permet (private reply 7 j, consentement avant contrôle d'abonnement, pas d'examen en accès standard, webhooks = accès avancé), parcours, ce qui reste manuel, articulation avec A9 |
| [Skill commentaires-short](../.claude/skills/commentaires-short/SKILL.md) | tri et réponses aux commentaires à J+1 / J+3 |
| [docs/tiktok_api.md](../docs/tiktok_api.md), [docs/programmation_chrome.md](../docs/programmation_chrome.md) | TikTok brouillons et programmation par Chrome (23/10, dépassés) |

Outils : `publier_cloud.sh`, `publier_au_creneau.sh`, `instagram_publish.py`, `facebook_publish.py`, `youtube_uploadpost.py`, `youtube_upload.py`, `verrou.py`, `fusion_statut.py`, `reprogrammer.py`, `maj_descriptions.py`, `planning.py`.
