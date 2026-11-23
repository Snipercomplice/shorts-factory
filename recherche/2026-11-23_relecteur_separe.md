# Relecteur séparé : conception et test à rebours (23/11)

Demande : h 23/11 11:51 (« ok top » au point 1 de la proposition du coordinateur). Le fil qui fabrique un film le jugeait
lui-même et laissait passer des défauts que h attrapait après coup. Outil : `tools/relecteur.py`, appelé par
`tools/export.sh` après l'encodage.

## Conception
- Le relecteur voit le rendu final (image et son), la légende et les sources si on les donne, les contrôles bloquants
  des leçons (A2). Il ne voit ni le pitch, ni CONTROLE.md, ni l'auto-évaluation. Une seule question : qu'est-ce qui sonne
  faux, se lit mal ou est inexact ? Il relève d'abord plan par plan (texte à l'écran mot pour mot, sons et leur
  évolution), puis juge. Un passage avec son, un passage muet.
- Relecteur principal : Gemini via le proxy, sans modèle « lite ». Repli quand le quota est épuisé : `--pour-claude`
  prépare des planches à 2 i/s horodatées, un relevé du son par demi-seconde (niveau, brillance, graves) et un brief ;
  un agent Claude neuf, qui n'a pas fabriqué le film, écrit RELECTURE.md.
- Verrou : défaut grave → `export.sh` sort en erreur tant que CONTROLE.md n'a pas « Relecture : réponse : … ».
  RELECTURE.md part toujours avec le film chez h.

## Test à rebours (films où h a trouvé un défaut + un témoin)
Le brief ne nomme aucun des défauts cherchés. Relectures complètes : `/mnt/project-files/recherche/relecteur_2026-11-23/relectures.md`.

| Film | Défaut trouvé par h | Gemini lite (2-3 passages) | Agent Claude neuf |
|---|---|---|---|
| Point mort v1 | moteur qui monte en régime au point mort | raté | **attrapé, grave** : « le son inverse l'état des moteurs », montées 103→929 Hz à 4,5-5,5 s et 8-9,5 s |
| Airbag v2 | images incompréhensibles | raté | **causes attrapées, graves** : jauge ON/OFF qui bascule toutes les 0,5 s et affiche ON sur « doesn't read like » ; airbag qui se gonfle sous « AIRBAG OFF ». Mais histoire jugée comprise (les sous-titres portent tout) |
| Levier v2 | « check your manual » à l'écran | raté | **vu, mal jugé** : relevé mot pour mot, classé mineur pour la mise en page, pas pour la crédibilité |
| Passager v4 (témoin, aimé de h) | aucun | 1 grave (sous-titres en bas) | 1 grave : femme blonde dans le rétro, conductrice brune de profil |

Un passage gemini-4-hydrogen (seul modèle fort encore servi à 11 h, puis épuisé) a fait comme l'agent Claude sur le
levier (mention relevée, classée mineure) et a trouvé sur le passager des incohérences vraies (levier sur D pendant
« before I start the car », compteur à 0 sur l'autoroute).

Défauts nouveaux, vérifiés sur image : levier v2, 18-21,5 s, le pommeau n'est pas dessiné, la main flotte sur la grille.

## Lecture (confiance 70 %)
- Le relecteur séparé attrape ce que le fabricant ne voit plus : incohérences entre son et état, objet qui disparaît,
  jauge qui contredit la phrase, continuité des personnages. 2 défauts de h sur 3 ont été attrapés ou expliqués.
- Il n'a pas le goût de h : un renvoi au manuel ne le choque pas ; un film sous-titré lui paraît compris. Ces jugements
  restent à h ; une règle de h déjà écrite reste au verrou (`regles_film.json`), pas dans le brief.
- Les modèles Gemini « lite » ne servent à rien ici (0/3) ; les bons modèles sont souvent hors quota dès la fin de
  matinée (partagés entre fils) : le repli Claude sera fréquent (≈ 90 k tokens par film).
- Le témoin a aussi un « grave » : le verrou bloquera souvent. C'est voulu (le fabricant corrige ou répond par écrit,
  h voit les deux) ; si ça devient du bruit, relever le seuil.
- Mesure de réussite proposée par le coordinateur : sur les 5 prochains films, h attrape moins de défauts que le
  relecteur.

## Décision de h (23/11 12:58)
« Je préfère que ce soit Claude qui relise dans un nouveau fil, le but est de sortir des reels de qualité qui percent. »
Gemini sort de la chaîne (reste en aide `--gemini`). L'export prépare `/mnt/project-files/relectures/<film>/` ; le fil
fabricant demande au coordinateur un fil « Relire <film> » ; le film part chez h avec son RELECTURE.md. Le blocage
automatique de l'export disparaît (un script ne peut pas attendre un fil) : le passage par le fil de relecture tient à la
procédure (skill film-canvas, mémoire du coordinateur).
