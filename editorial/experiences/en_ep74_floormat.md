# en_ep74_floormat · Le tapis d'hiver posé sur le tapis d'origine

Créée avant publication (hypothèses), complétée à H+3, H+24, H+72. Statuts : fait / observation / hypothèse.

## Concept
- **Origine** : mandat de nuit de h (18/11 01:59Z : « compile tout, analyse toi-même, crée un reel entièrement et publie-le ») ;
  premier Reel dont le sujet vient du moteur à sujets avec toutes ses portes (lot 3, `sujets/moteur/lot_2026-11-18c.md`) et
  le script du moteur à scripts relu par Claude. Condition froid du frein à main fausse (meteo_public.py : 0-30 % du public
  sur 7 jours), d'où le lot 3.
- **Sujet** (fait, manuel Mazda, section Floor Mat) : « the retention pins can only keep one floor mat from sliding forward » ;
  « If using an all-weather mat for winter use always remove the original floor mat » ; un tapis libre gêne l'accélérateur et
  le frein. NHTSA 29/09/2009 : tapis non fixés, pédale d'accélérateur bloquée. Geste de saison (on pose les tapis d'hiver).
- **Forme** : Reel 7 du test d'ouverture, bras **É** (tiré au sort, graine 20261118 ; Reels 5-6 gelés), ouverture du moteur
  « That second mat isn't locked to anything on your floor. » ; T1-T7 ; jauge « GAP » entre le bord du tapis et la pédale ;
  coupe du plancher ; pic à 17,38 s (la pédale s'enfonce, le rouge du compte-tours envahit le cadre) ; résultat 20,6-21,9 s
  (88 %), fin 23,4 s. 70 mots, aucune consigne d'envoi. Écart : 23,4 s au lieu de 24-27 s (voix de 22,3 s, T4 prioritaire).
- **Enjeu** : corps (pédales gênées). Universel : tapis, goupille et pédales partout.

## Hypothèses écrites avant publication
- Pronostic Claude : P(> 10 k à H+24) ≈ 20 %, P(> 100 k) ≈ 4 %, vues H+24 médianes attendues ≈ 3-5 k (confiance faible, n = 1).
  Pour : geste de la semaine (tapis d'hiver), inversion d'un réflexe de soin, enjeu corps, destinataire évident (celui qui vient
  de poser les tapis). Contre : demande prouvée faible (63 k vues max trouvées, partages non mesurés), objet peu spectaculaire,
  pas de vrai mouvement du corps.
- **Hypothèse testée (H-moteur)** : un sujet qui passe toutes les portes du moteur (universel, inversion, enjeu, semaine) SANS
  demande prouvée forte fait au moins la médiane post-pince (3 744 vues à H+24). Si oui : les portes suffisent, la demande
  reste un bonus. Si non (< 3 744) : la preuve de demande (DE ≥ 1, ≥ 100 k vues ailleurs) devient une porte du moteur.
- Abandon à 3 s ≈ 27-30 % (pas de choc à 0 s, énigme dite à 1,4 s, question écrite en haut).
- Pronostic de h : non donné (h dormait ; mandat). À lui demander à son réveil, avant H+24.

## Publication
- Créneau : 2026-11-18 13:45Z (08:45 New York, 14:45 Bruxelles), comme le garage (13:52Z) et le second frein (13:40Z) ;
  1er Reel du jour new-yorkais 18/11. h peut l'arrêter d'un « attends » avant.
- Publié : Instagram 2026-11-18 13:36Z (id 18419661211095806, tournée GitHub lancée à la main à 13:25Z : créneau < 10 min avancé) ; Facebook programmé 13:45Z (id 1683633780061189) ; YouTube abandonné (quota).

## Stats
| Âge | Vues | Comptes touchés | % regardé / durée moy. | Abandon < 3 s | J'aime | Commentaires | Enregistrements | Partages | Abonnés | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| H+1 | | | | | | | | | | |
| H+3 | | | | | | | | | | |
| H+2 | ≈ 2 000 | | | | | | | | | h 18/11 15:20Z (IG) |
| H+24 (H+22,9) | 3 236 IG + 384 FB | 2 285 | 13,7 s (≈ 58 % de 23,4 s) | | 27 | 0 | 2 | 4 | | stats.yml 19/11 12:32Z |
| H+72 | | | | | | | | | | |

## Verdict H+24 (19/11)
- **H-moteur réfutée, de peu** : 3 236 vues IG à H+22,9, sur un plateau (3 235 puis 3 236), sous la médiane post-pince (3 744). Un sujet qui passe toutes les portes sans forte demande prouvée ne suffit pas. Sur n = 1, c'est une règle provisoire.
- Pronostic de Claude : P(> 10 k) 20 %, non arrivé ; fourchette 3-5 k, atteinte par le bas. Pronostic de h : non donné. h a vu « 2 k en 2 h » avant tout pronostic, qui n'aurait donc plus été aveugle.
- Ce qui va bien : durée moyenne 13,7 s sur 23,4 s (≈ 58 %, au-dessus des 51 % du frein) : le film retient ceux qui restent. Ce qui manque : la diffusion (4 partages, 1,2 ‰). La faible demande du sujet était le point faible annoncé avant publication.
- Proposition à h (pas appliquée) : dans `tools/moteur_sujets.py`, faire de la demande prouvée une porte (DE ≥ 1 : au moins une vidéo à 100 k vues ou plus sur le sujet) au lieu d'un simple point du barème.
