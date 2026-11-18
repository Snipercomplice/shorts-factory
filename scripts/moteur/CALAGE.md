# Moteur à scripts : ce que nos données disent des 2 premières secondes (calage du 18/11/2026)

Question : la règle de h (« il comprend en 2 s, ou c'est assez accrocheur pour qu'il suive », 18/11 01:16) se voit-elle
dans nos chiffres, et sur quoi le moteur doit-il appuyer : le texte de la 1re phrase, ou la façon de la dire ?

## Données
- 36 Reels Instagram (ép. 19 à 64) qui ont à la fois un balayage à 3 s relevé entre H+16 et H+40
  (`mesures/accroche_ig.csv`, `reels_skip_rate` = % qui balaient avant 3 s), les vues au même relevé
  (`mesures/stats_reels.csv`) et un `voix.mp3` + `script.json`. Dont 25 films Canvas (ép. 35 à 64).
- Script : `calage/jeu_de_donnees.py` ; mesures de voix : `calage/prosodie_grossiere.py` (autocorrélation maison
  de `tools/audio_lib.py`, 16 kHz, 110-400 Hz : grossière, à refaire avec l'outil du fil « Voir et entendre nos Reels ») ;
  table : `calage/reels_36.csv`.
- Codage de la 1re phrase (objet nommé dans les 6 premiers mots, problème nommé, enjeu dit, question, débat) :
  `calage/codes_ouvertures.csv`, **codé par Claude, pas à l'aveugle**.

## Résultats (fait)
| Mesure | Lien avec le balayage 3 s (rho de Spearman, p par permutation) |
|---|---|
| Balayage 3 s ↔ vues à H+24 (25 Canvas) | −0,30 ; balayage < 27 % : 4 Reels sur 6 au-dessus de 10 k vues, contre 2 sur 19 au-dessus de 27 % |
| Objet nommé dans les 6 premiers mots | −0,13 (p 0,45) |
| Problème nommé dans les 6 premiers mots | +0,15 (p 0,37) ; Canvas +0,31 (p 0,12), sens contraire à la règle |
| Enjeu dit dans la 1re phrase | +0,08 (p 0,63) |
| Question | +0,04 ; question débat (5 Reels) médiane 34 % contre 30 % |
| **Étendue de hauteur de la voix, 0-2 s (p10-p90, demi-tons)** | **−0,37 (p 0,03) ; Canvas −0,44 (p 0,03)** |
| Étendue de hauteur sur toute la voix | −0,25 (p 0,15) ; Canvas −0,48 (p 0,02) |
| Syllabes entendues dans 0-2 s | −0,38 (p 0,02) ; Canvas −0,22 (p 0,28) |
| Débit moyen, hauteur moyenne, attaque, fin de la 1re phrase, niveau 0-2 s | |rho| ≤ 0,14 |

Étendue 0-2 s ≥ 10 demi-tons : médiane de balayage **26,5 %** (15 Reels, 4 au-dessus de 10 k vues) contre **32,5 %**
(21 Reels, 2 au-dessus de 10 k).

## Ce que j'en tire (et mon niveau de confiance)
1. Les 3 premières secondes comptent pour la diffusion chez nous (balayage bas → plus souvent > 10 k). Confiance ≈ 75 %.
2. **La forme du texte de la 1re phrase ne se voit pas dans le balayage** sur nos 36 Reels : nommer objet + problème
   n'a pas fait balayer moins (16 Reels qui le font : médiane 31,3 % ; 20 qui ne le font pas : 29,9 %). Le meilleur
   balayage revient à des ouvertures où l'image fait l'événement (métal incandescent 17 %, bouchon de vidange 18 %,
   eau chaude sur pare-brise 20 %, pince 22 %), y compris une énigme vague (« He's done this for years. So why did it
   crack today? », 20 %). La règle des 2 s de h reste la règle du moteur (décision de h, et rien ne la contredit
   non plus) ; le moteur ne prétend pas qu'une tournure de texte fait gagner des points de balayage.
   Confiance ≈ 60 % : 36 Reels, codage non aveugle, l'image n'est pas codée (le fil « Voir et entendre » la mesure).
3. **La voix compte** : une mélodie large dans les 2 premières secondes va avec moins de balayage. Confiance ≈ 55 % :
   15 mesures testées, une ou deux peuvent sortir par hasard à p 0,03 ; l'étendue peut aussi suivre le type de phrase.
   Ce qui la ferait monter : la même mesure refaite avec Praat donne le même sens, et les prochaines prises choisies
   à étendue ≥ 10 demi-tons balaient moins. Ce qui la ferait tomber : aucun lien avec la mesure Praat.
4. D'où le moteur : portes de texte = règles de h codées (pas de pari sur une tournure) ; consigne de voix par phrase
   avec, pour l'ouverture, attaque dès la 1re syllabe et mélodie large ; cible de prise `plage_2s_st_min = 10`.

## Contre-mesure Praat (fil « Voir et entendre », 18/11 01:58, `tools/spectateur.py`, 26 Reels voiture)
Étendue p10-p90 0-2 s sur voix.mp3 : rho −0,29 (p 0,14) ; sur l'export mixé : −0,14 (p 0,48) ; ≥ 10 demi-tons : médiane
29,0 % (8 Reels) contre 32,4 % (18). Syllabes 0-2 s : −0,14 à −0,16 (p ≈ 0,45). **Même sens pour l'étendue, plus faible et
non significatif ; les syllabes ne tiennent pas.** Confiance dans le point 3 ramenée à ≈ 40 % : `cibles_voix` reste un
repère pour choisir entre deux prises (`spectateur.py prises`), jamais une porte.

## Débit de Kore (pour le test des 2 s)
14 prises alignées (`mots_bruts.json`) : 4,6 syllabes/s en parole (4,0 à 5,8), ~0,3 s par virgule, ~0,7 s par point,
1er mot à 0,0 s. Dans 2 s, Kore dit 8 à 10 syllabes, soit 6 à 8 mots courts.
