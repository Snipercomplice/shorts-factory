# Contrôle qualité : Reel « la portière gelée » v5 (`film2.html`, 33,0 s)

Fil « Réaliser le Reel portière gelée sur le bord de porte », 15/11/2026, Fable 5.1. GO de h 03:12 Paris (« top ! le ✓ du right? arrive un
peu en retard, mais sinon oui c'est la vibe et la direction ») → ✓? avancé de 8,9 à 8,45 s (début du mot « right? » mesuré sur l'enveloppe de
la voix), tic 1120 déplacé avec lui dans `son.py`. Livré : `/mnt/project-files/videos/portiere/v5/Portiere_v5_Instagram.mp4` (+ YouTube 60 i/s).
Chaque point : observation concrète + **fait** (comment) ou **non vérifié** (pourquoi).

| # | Point | Observation | Statut |
|---|---|---|---|
| 1 | Premières secondes | à 0,3 s : poignée 600 px de large (56 %), vitre givrée, croûte de glace cyan dans le jour de porte, patte sur la barre ; texte « FROZEN SHUT. PULL HARDER? » dès la 1re image ; clic réel à 0,02 s | fait (image t0_30, comparaison compare_v5_1.png) |
| 2 | Sans son | planche 1 i/s : prise, tractions, 2e patte, ✓?, loupe sur le joint, 3 cases, joint étiré, poignée fendue, paume + ① PUSH, éclats, ② PULL, porte ouverte, carton. L'enchaînement se suit sans sous-titres ; la raison (joint collé par la glace) demande la loupe + les cases | fait sur planche ; lecture à l'aveugle Gemini non lancée (quota, et avis consultatif) |
| 3 | Rythme | relances listées en PREPRODUCTION §7 ; `freezedetect` (n=0,001, d=1,2 s) sur le rendu 1 : une plage figée 18,77-20,03 s (joint décollé, pattes immobiles) → tremblement d'effort ajouté (pattes, barre, porte dans la loupe) ; rendu 2 : voir ligne « rendu 2 » ci-dessous | fait |
| 4 | Raccords | aucun : un seul plan, caméra continue (6 mouvements : 5,0-5,9 recul, 9,6-10,4 avance, 20,1-20,6, 22,3-23,2, 29,5-30,7) | fait |
| 5 | Identité | une seule palette (crème, nuit bleue, glace cyan, orange de la série), lampe du porche fixe en coordonnées monde ; loupe et cases dans le style des pastilles de la série | fait |
| 6 | Récompense finale | la glace éclate (28,4), la porte s'ouvre et l'habitacle s'allume (29,7-30,6), carton « DON'T PULL. PUSH FIRST. » (31,0). Plus fort que l'ouverture (lumière + mouvement). L'ouverture est une triche 2D (le panneau se raccourcit vers la charnière) : lisible comme « la porte bouge » plus que comme « elle s'ouvre vers nous » | fait ; faiblesse connue, dite à h |
| 7 | Son | `son.py` : enregistrements Mixkit calés sur T ; bruitages de −12,7 (0 s) à −5,3 dB (traction 7,6) sous la voix, porte −8,0 ; ambiance+musique −13 à −22 dB ; export : **−14,0 LUFS**, crête vraie ≤ −1,5 dB (loudnorm TP −1,5 de `export.sh`) | fait (mesures) ; écoute : non vérifiée (Claude n'entend pas), l'oreille de h tranche |
| 8 | Lecture continue | planches 10 i/s autour des tractions (0,8-2,2, 4,1-5,0, 7,4-8,4), du joint étiré (16,4-21,6) et de la fin (28,2-31,0) : mouvements continus, pas de saut ; fluidité du MP4 **à vérifier par h** | non vérifié en continu |

Rendu 2 (tremblement ajouté, 03:36) : `freezedetect` (n=0,001, d=1,2 s) : **0 plage figée** ; export Instagram : **−14,0 LUFS** ; durée 33,0 s ; planche 10 i/s 18,4-20,4 s : pattes, barre et porte de la loupe bougent en continu.

Limites assumées : tirer/pousser vont vers la caméra (patte tendue, barre qui bascule, secousse, poussière de givre) ; solution à 68 % (voix
inchangée) ; la loupe est un encart (schéma), pas un plan.
