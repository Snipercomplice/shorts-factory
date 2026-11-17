# Deux Reels « physique satisfaisante » envoyés par h (17/11/2026)

Fil « Écrire la recette des Reels qui percent ». h a envoyé sans commentaire @theballrace DfdAivDJ5aX (« Will It Overflow? »,
1,27 M j'aime, 49 s) et @nexusboxlab DdMVHogTA7u (presse qui duplique des billes, 731 k j'aime, 20 s), après avoir dit que nos
« tink » étaient faibles. Mesures faites sur le Mac (yt-dlp sans connexion, ffmpeg ebur128, numpy) ; fichiers bruts hors dépôt
(`ref_DfdAivDJ5aX/`, `ref_DdMVHogTA7u/` dans le dossier de travail du Mac). Vues non fournies sans connexion.

## Faits
| | Billes qui débordent | Presse | Notre pince |
|---|---|---|---|
| Image | simulation 2D, plan unique, fond bleu nuit | simulation 2D, plan unique, fond noir | dessin Canvas, 6 plans |
| Texte | « Will It Overflow? » fixe dès 0 s | aucun (règle dans la légende) | « WHERE DOES THIS GO? » à 0 s |
| Voix | aucune | aucune | Kore, 15,4 dB au-dessus du fond |
| Règle | « every hit splits a ball » | chaque fermeture duplique dans une couleur neuve | — |
| Relances | chaque contact ; croissance exponentielle ; l'anneau éclate à 44 s ; boucle | une fermeture toutes les 2,40 s exactement, une couleur neuve chacune ; débordement à 17,5 s | une relance toutes les ≤ 2 s (pastilles, bulles, étincelle…) |
| Niveau | −14,3 LUFS, le niveau monte de −33 à −13 dB RMS du début à la fin | −14,1 LUFS, plat (basse continue −12,6 dB) | −13,8 LUFS, plat sous la voix |
| Chocs | « plink » tonal + transitoire, crêtes −5 à +1 dB, 58 % de l'énergie totale au-dessus de 2 kHz ; 13 silences > 0,3 s dans les 14 premières s | 8 chocs graves à +1,4 / +4,1 dB, de plus en plus aigus (5 → 13 % > 2 kHz) | claquement + étincelle à 0 s : crête −1 / 0 dB, 63-72 % > 2 kHz ; ensuite des sons sous la voix |

## Lecture
- **Observation** : chez eux, chaque événement à l'image a son son, fort, calé à l'image, sans voix par-dessus ; le son monte
  avec la tension jusqu'à un climax. Chez nous, le seul son de ce niveau est le claquement de la pince à 0 s ; les autres
  passent sous la voix. C'est la cause la plus probable des « tink faibles » (confiance moyenne : je n'entends pas, ce sont des mesures).
- **Suite** : la proposition « tous les gestes au niveau du claquement » (PR #322) n'a pas été retenue. h (17/11 12:16-12:17) : le son « ne doit pas automatiquement répondre ou accentuer, il est là pour sublimer », « un mix des deux car les sons nets sont importants aussi » → recette § 2 : ambiance qui sublime + sons nets sur 2-3 moments clés (PR #337). Les mesures ci-dessus servent de repère de niveau pour ces 2-3 sons.
- **Non repris** : leur format (sans voix, une règle, croissance exponentielle, boucle) est un autre genre. Il rejoint
  `reels_satisfaisants_2026-11-16/analyse.md` (même famille à 4 M vues, mais le même style sur les mêmes comptes fait des flops) ;
  à tester à part si h le décide, jamais dans un Reel de la recette.
