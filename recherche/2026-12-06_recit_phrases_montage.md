# Pourquoi nos Reels sonnent IA : récit, phrases, montage, voix (6/12/2026)

Demande de h (6/12 16:17-16:19 Bruxelles) : « on a la mauvaise intonation aussi je pense, il faut un bon ton », « la manière de tourner l'histoire c'est tout un art, fais une recherche », « psychologie du fait de captiver les gens », « à intégrer », « c'est les phrases, ça fait trop IA j'te jure », « tu comprendras par là comment ils ont orienté leur editing face au script ».

Document complet (tableaux, exemples, sources) : Claude Doc https://claude.ai/artifact/41sYjtCVbcodv8AzHjYXba

## Ce qui a été fait
- 65 Reels à voix off de 7 comptes (classement du 28/11 : 34 percés, au moins 5 fois la médiane du compte ; 31 ratés des mêmes comptes) téléchargés par `tools/decortiquer_compte_ig.py` et transcrits mot à mot avec l'heure de chaque mot (faster-whisper small) : `2026-12-06_recit_phrases_montage/transcriptions/<code>.json` (compte, classe, ratio à la médiane inclus).
- Nos 72 scripts publiés avec relevé Instagram, mesurés avec `tools/style_script.py` (même calcul).
- 6 viraux alignés phrase par image (image au milieu de chaque phrase, coupes pendant la phrase) : planches dans `/mnt/project-files/recherche_recit_2026-12-06/` (hors dépôt, ce sont des images de comptes tiers).

## Résultats à ne pas redécouvrir
| Mesure (anglais) | Autres, percés (29) | Autres, ratés (27) | Nous ≥ 10 k (9) | Nous < 10 k (62) |
|---|---|---|---|---|
| Mots par Reel | 161 | 155 | 71 | 82 |
| Mots par phrase | 9,1 | 9,3 | 5,4 | 8,8 |
| Écart-type des longueurs | 4,5 | 4,8 | 3,1 | 3,0 |
| Phrases de 3 mots ou moins | 11 % | 14 % | 30 % | 15 % |

- Ces mesures ne séparent pas percés et ratés chez les autres : le style est le ticket d'entrée (ce que l'oreille de h entend), pas ce qui trie. Nos percées étaient les plus hachées : le public a toléré le style jusqu'ici (confiance 60 %, 9 Reels).
- Le constat « nos phrases font 5-7 mots contre 15 » était déjà dans `2026-11-19_fonctions_corps_fin_reel.md` et n'est jamais entré dans la recette.
- Chez eux : phrases complètes reliées par so / but / because / now ; mécanisme raconté en événements comme corps du film (contredit notre « explication ≤ 20 % ») ; source nommée, chiffre converti en objet, analogie de la maison ; une phrase d'évaluation (Labov : ce que l'événement change pour quelqu'un) ; fin en récapitulatif de quatre mots puis phrase coupée qui reboucle ; 40-80 s.
- Cinq constructions qui percent : cascade de réflexes qui échouent (allkindsostuff ×81), mythe / on ouvre / la peur / ce qui se passe vraiment (mrr_scroller ×1 223), toi contre ton ami mesuré (howitactually ×60), un être vulnérable et une conséquence (mr_engineer ×147), contre-pied sourcé (pergelexplains ×469).
- Montage : l'image change à chaque phrase et montre l'objet ou le geste que la phrase nomme ; étiquettes de chapitre calées sur les panneaux parlés ; la page du manuel à l'écran quand la voix la cite (contredit notre « pas de source à l'écran »). Le plus vu en ratio (allkindsostuff) a un dessin plat et un seul décor : c'est le script montré phrase par phrase qui tient.
- Voix : la confiance perçue est le levier le mieux établi (Van Zant et Berger 2019, d 0,15-0,28, volume et variation de volume) ; débit en cloche (étude 2024, N = 3 958) ; nos consignes demandaient « friendly explainer… never dramatic ». Voix de synthèse : 23 percés, 7 ratés (codage Gemini du 28/11), elle n'empêche pas de percer.

## Ce qui entre dans la recette
Les sept règles d'écriture et de montage, section « Écrire et monter pour l'oreille » de `editorial/recette.md`, avec l'outil `tools/style_script.py`. Critère de réussite : sur les 3 prochains Reels, h n'entend plus « IA », et au moins un dépasse 2 800 vues Instagram à H+2 (médiane des 10 derniers : 2 010). Sinon, le style n'était pas le frein principal.
