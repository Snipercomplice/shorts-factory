# Contrôle · Reel « écrous avant le cric » (en_ep51_lugnuts) · 15/11/2026

Film : `film.html` (un plan, 23,6 s, 30 i/s) · voix `voix/voix_montee.wav` (Kore, 22,8 s) · son `son.py` (timeline.json) ·
exports `/mnt/project-files/videos/ecrous/final/Ecrous_{Instagram,YouTube_60fps,TikTok,Snapchat}.mp4`.

## Mesures
| Point | Résultat |
|---|---|
| Images figées > 0,5 s (`tools/controle_film.py`) | aucune (v1 : 3,70-4,23 s, corrigé : la roue amorce sa rotation dès que la clé est posée) |
| Sauts hors coupes, secondes presque immobiles | aucun |
| Sonie / crête | −14,1 LUFS intégrés, crête −2,2 dBFS |
| Bruitages vs voix (dB) | cric à 0 s −18 ; roue libre −18 ; caisse sur le cric −7 ; retour en arrière −29 ; CRAC de l'écrou −9 |
| Musique | Vastness −38 dB, coupée de 0,2 s avant « Flip the order » jusqu'au crac (silence avant la réponse) |
| Lecture aveugle (Gemini, 9 images, `lecture_aveugle.json`) | histoire comprise en entier (roue qui tourne en l'air, risque de chute du cric, la route tient, ½ tour au sol puis lever) ; lisibilité 8/10 ; défaut cité : citation du manuel trop petite → agrandie (56 px), export refait |

## Exactitude
- **Vérifié (manuels, relus le 15/11)** : desserrer avant de lever, ½ à 1 tour (Volvo XC40, Lexus GS430, Kia 2024, Haynes) ; « the vehicle can easily roll off the jack » (Kia, citation exacte à l'écran, dite « can »).
- **Raisonnement, non écrit tel quel dans un manuel** : la roue en l'air tourne avec la clé (vrai pour une roue que ni le frein à main ni la boîte ne retient ; on dessine une roue avant) ; au sol, le frottement du pneu sur la route tient la roue.
- Non dit : aucun couple chiffré ; pas de marque autre que Kia nommée à voix haute.

## Écarts assumés
- S1 : 6,7 s après la dernière fermeture (geste chiffré + envoi + fiche ① ②).
- Pas de juges flat2d (scène Canvas hors moteur).
- Claude n'entend pas : l'oreille de h tranche sur le cliquetis du cric, le crac de l'écrou et la musique.
