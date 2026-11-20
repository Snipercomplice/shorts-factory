# « 3 Reels faibles d'affilée = public de départ réduit » : vérifié sur nos chiffres (21/11)

Demande de h (20/11 23:27Z) : Reel https://www.instagram.com/reels/DfY-8rETTPs/ (@robertmckeaveney, 546 k abonnés,
679 k vues sur l'embed, 52 s), « ce qu'il dit à la fin sur les vidéos consécutives et la couverture », puis « tout ce qu'il dit ».
Vidéo téléchargée par l'embed public, transcrite (faster-whisper small) ; non gardée dans le projet.

## Transcription complète
- 0,0 « 10 out of 10 content strategies but it gets increasingly more niche. »
- 3,3 « Watchtime is the main factor that makes all videos go viral; if it does not have good watchtime it will not go viral. »
- 8,3 « Structure your videos with a hook, buildup and payoff to achieve high watchtime. »
- 11,7 « At the start of your video, your hook should make the viewer ask a question and at the end of the video, your payoff should answer that question. »
- 17,4 « If a video does well, change one or two components and repost it one month later. »
- 21,5 « Instead of only posting one version of each video, make five different versions, post all of them to trial reels and share the best performing one to everyone. »
- 28,5 « Make the format of an already viral video and plug in your own topic to make it yours. »
- 32,8 « Every viral video has at least one of the three E's of value: entertainment value, educational value and emotional value. »
- **38,8 « If three of your videos underperform in a row, your next video will have a smaller initial audience, but if three of your videos outperform in a row, your next video will have a larger initial audience. »** (écran : « 8. Base line », deux courbes façon Insights)
- 47,7 « If you want to learn about all of these strategies more in depth, then make sure to follow the best marketer in the world. »

Rien sur la miniature (couverture) : « couverture » lu comme « initial audience » (portée de départ).

## Meta, officiel
- Instagram Ranking Explained (lu le 21/11) : signaux Reels, par ordre d'importance : activité du spectateur, historique avec l'auteur,
  infos sur le Reel, **infos sur l'auteur : « popularity signals such as number of followers or level of engagement »**.
  Prédictions principales : repartage, regarder jusqu'au bout, j'aime, page audio. Moins visibles : Reels « already posted on Instagram ».
- « Avoid showing too many posts from the same person in a row » : vaut pour le fil d'un spectateur, pas pour la diffusion d'un Reel.
- Aucune mention d'un seuil « 3 d'affilée ».

## Nos chiffres (mesures/stats_reels.csv, Instagram, vues relevées entre H+1 et H+3)
| Depuis le 14/11 | n | médiane H+1-3 | min-max |
|---|---|---|---|
| 3 Reels précédents tous < 6 k | 14 | 1 850 | 1 258-3 152 |
| au moins un des 3 précédents > 20 k | 10 | 1 954 | 1 079-3 122 |
| écart au Reel précédent < 3 h (tout l'historique) | 28 | 1 855 | |
| écart ≥ 3 h | 23 | 1 779 | |

Percées et leurs 3 précédents : jumpstart 157 k (4,2/2,0/2,4 k), wheellock2 78 k (3,7/2,1/5,7 k), deadfob 61 k (2,0/2,2/2,3 k),
epbbrake 36 k (1,6/4,2/2,8 k), defog 22 k (4,2/7,5/1,8 k). 20/11 : boîte noire, 4e Reel du jour, 2 388 à H+1,2 (buée 2 679, flocon 2 892).

**Verdict** : effet « série » invisible chez nous (écart 6 %, bruit) ; confiance ≈ 75 %. Ce qui ferait changer : un Reel sous 1 200 vues
à H+1 juste après une série faible. Rythme, espacement, couverture : inchangés.

## Le reste, en une ligne chacun
1. Temps regardé n° 1 : à moitié (Meta met le repartage en tête ; chez nous les partages séparent).
2-3. Accroche-montée-chute, question posée puis répondue : déjà dans `editorial/recette.md`.
4. Reposter une version changée : confirmé chez nous (wheellock 2 380 → wheellock2 77 886) ; copie identique pénalisée par Meta.
5. **Reels d'essai** : fonction officielle (`trial_params` de l'API), proposée le 16/11 (`recherche/algorithme_instagram_2026-11-16.md`), jamais lancée ; seuil relayé 200 abonnés, atteint le 20/11. Seul apport neuf.
6. Forme d'un viral + notre sujet : déjà fait ; paroles jamais reprises (protection de contenu IG).
7. « 3 E » : générique. 9. Appel à s'abonner.

## Action
h regarde si l'option « Reel d'essai » apparaît à la publication et dit si un essai compte dans les 3 Reels/jour ;
si oui, premier essai sur « le compteur qui ment » : ouverture actuelle contre ouverture à enjeu dans les 2 s, garder la meilleure (balayage, vues H+3).
