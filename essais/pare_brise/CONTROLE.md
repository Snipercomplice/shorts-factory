# Contrôle qualité · Reel « eau chaude sur pare-brise gelé » v5 puis v5.1 (en_ep49_hotwater) · 15/11/2026

**v5.1 (audit DA de h, 20:36)** : 23,5 s, 705 images ; `controle_film.py` : aucune image figée > 0,5 s (secondes calmes 8-9 et 12-13 s, dans la tranche, voix portante) ; export Instagram **−13,9 LUFS, crête −1,8 dBFS** (rupture baissée de 3 dB, la v5.1 première passe sortait à −0,9) ; bandeau WHY DID IT CRACK TODAY? lisible de 0 à 3,6 s ; « CAN TOP $1,500 » visible 18,3-19,5 s ; pare-brise et module caméra visibles derrière la tranche ; planche `videos/pare_brise/planche_v51_1ips.png`. Oreille et fluidité : **à h**. La v5 (28,6 s) est gardée dans `videos/pare_brise/v5/`. Le tableau ci-dessous décrit la v5.

Fichier contrôlé : `/mnt/project-files/videos/pare_brise/final/PareBrise_Instagram.mp4` (28,6 s, 30 i/s, 1080×1920). Le contrôle de la v1 est dans l'historique git.
Statut : **fait** (comment) / **non vérifié** (pourquoi).

| # | Point | Observation | Statut |
|---|---|---|---|
| 1 | Premières secondes | 0,0 s : bouilloire rouge déjà en train de verser, pastille MON ✓, sous-titre « He's done this » ; TUE ✓ à 0,95 s, WED à 1,9 s ; la fissure part à 2,65 s ; « UP TO $1,500? » sur la fissure à 3,8 s (H2 : coût avant 5 s). | fait (planche 1 i/s) |
| 2 | Sans son ni texte | lecture à l'aveugle (Gemini 3.6, 24 images `--set MUET=1`, `lecture_aveugle_v5.json`, 2 508 tokens) : comprend bouilloire → choc thermique → fissure → spray dégivrant + grattoir plastique ; ne lit pas les barres orange/bleu sans leurs étiquettes, ni les trois matins, ni la caméra. Avis de lecture, pas un oracle. | fait |
| 3 | Rythme | `controle_film.py` : **aucune image figée > 0,5 s** (une plage 11,7-12,7 s corrigée par une poussée lente dans la tranche jusqu'à la rupture) ; secondes calmes 10-11, 13-15 s (dans la tranche, la voix porte). | fait |
| 4 | Raccords | un plan, aucune coupe ; plongée dans la tranche 6,2-6,8 s, ressortie 18,2-18,8 s, glissement vers la voisine 22,5-23,4 s : travellings répartis sur 15-30 images. | fait (mesuré) ; fluidité **à vérifier par h** |
| 5 | Identité | berline crème, givre blanc, bouilloire rouge seul objet vif ; orange = chaud / coût / grattoir ; bleu = froid ; plus de bras-tuyau ni de ① ② ; pas de loupe plaquée (la caméra entre dans le verre). | fait |
| 6 | Récompense finale | voisine : spray, le givre fond, un passage de grattoir, ✓ NO HEAT SHOCK ; fiche HOT WATER CAN CRACK IT · DE-ICER SPRAY + PLASTIC SCRAPER (deux lignes, dans le cadre). | fait |
| 7 | Son | timeline 36 événements ; coulée ×3, souffle + ✓ par matin, crac + verre 759, gémissement quand la tension converge, **musique coupée 0,45 s avant la rupture**, crépitement jusqu'à la caméra, pings du recalibrage, pschit synthétique du spray, grattoir. Export Instagram **−13,8 LUFS, crête −2,0 dBFS**. | fait (mesures) ; oreille **à h** |
| 8 | Lecture continue | MP4 non visionnable en continu ici : planche 1 i/s (`videos/pare_brise/planche_v5_1ips.png`), planche muette, détecteur. | **à vérifier par h** |

Faits : `PREPRODUCTION.md` § 2 et § 5 (AAA, Safelite, Glass Doctor, California Casualty) ; « can crack », « Intact glass can survive it ».
Limites connues : « up to fifteen hundred dollars » sous-estime AAA (« 1 500 $ et plus ») ; fin 7 s après la dernière fermeture de boucle (S1 ≤ 3 s) ; 28,6 s au lieu des ~22 s suggérés ;
voix sur le modèle de repli 2.5.
Coût (estimation) : ≈ 110 k tokens générés sur la v5, 4 rendus complets (0 token), 1 prise de voix v5, 1 lecture à l'aveugle (2 508 tokens).
