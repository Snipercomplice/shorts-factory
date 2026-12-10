# Pitch ép. 145 : l'éclat du pare-brise au premier gel (`en_ep145_chipfrost`), premier essai 100 % Muse

Statut : pitch envoyé à h le 10/12/2026, attend son « ok ép. ». Rien n'est dessiné.
Base : branche `claude/recette-v2-confrontation-main` (PR 697, brouillon) : cinq formes de Muse, sans portes « But », « I » en phrase 2 ni quiz ;
mots, phrases et durée en avertissement (h, 10/12 11:40). Repères et règles bloquantes de main inchangés.

- **Sujet** : `chipwinter`, accepté par h le 9/12 (juge 10 sur 12), jamais filmé. L'éclat qui n'a pas bougé de l'été devient une fissure au premier gel.
- **Pourquoi ce sujet pour l'essai** : il a passé le même juge que les phares ternis (ép. 144). Seule la forme change, la comparaison isole le moteur.
- **Forme** : `mystere` (Muse). Phénomène étrange nommé en phrase 1, une fausse piste écartée, la cause montrée, boucle. L'ép. 144 suit la forme « prédiction » : on compare deux formes vraiment différentes.
- **Première phrase** : « All summer, this chip didn't move. One frosty night, it ran across my windshield. »
- **Texte à 0 s** : « 6 MONTHS. 1 NIGHT. »
- **Fausse piste** : « It's not the ice scraper. »
- **Cause montrée** : le froid contracte le verre, l'effort se concentre sur le bord de l'éclat ; sous 0 °C un éclat a 60 % de risques en plus de se fissurer, 80 % sous -10 °C.
- **Geste** : faire réparer l'éclat avant le prochain gel (une goutte de résine, au lieu d'un pare-brise).
- **Fin** : boucle sur la phrase 1 (« …before the first frost does it for you. »).
- **Image d'ouverture (0 s)** : macro sur un pare-brise à l'aube, lumière bleue ; un éclat en étoile gros comme une pièce ; le givre pousse en fougères sur le verre, puis un fil de fissure part de l'éclat et traverse le cadre d'un coup, avec un petit claquement de verre. Univers : allée de banlieue au petit jour, bleu froid et ambre du lampadaire, aucun habitacle, aucune route de nuit (rien de l'ép. 144).
- **Source** : AAA Northeast, citant une étude de la Motor Industry Research Association : « windshield chips are 60% more likely to crack in temperatures under 32 degrees and 80% more likely when temperatures drop below 14 degrees » (https://magazine.northeast.aaa.com/?p=100244, relu le 10/12).
- **Limites** : étude MIRA citée de seconde main, jamais lue ; aucun coût lu (la résine contre le pare-brise reste qualitative, comme la forme « enjeu » le permet) ; voisin de l'ép. 49 (eau chaude), où c'est le conducteur qui casse la vitre ; le mécanisme de contraction est à confirmer dans une source avant le script.

## Suite
- **« ok ép. » de h : 10/12/2026 12:10 Bruxelles** (carte « Ok ép., forme mystère »).
- La première phrase validée échoue à la porte des 2 s (`noter` : compris à ~3,2 s, le problème arrive trop tard ; l'outil n'avait pas été lancé au pitch, erreur de Claude). Proposée à h : les deux moitiés inversées, « One frosty night, this chip ran across my windshield. All summer, it didn't move. » (compris à ~1,6 s). **h, carte du 10/12 12:13 : « Garder telle quelle ».** La phrase du pitch reste mot pour mot (R16) ; l'échec à la porte des 2 s est une exception accordée par h, à recopier dans CONTROLE.md et `mesures/passages_outre.csv` avec le film.
- Mécanisme sourcé : Safelite (« the outer surface of your windshield cools and contracts while the inner surface, warmed by your car's heater, stays relatively warm ») ; UAF Geophysical Institute (« The cold outside surface of the glass contracts as the hot surface expands. At the interface, cracks expand. »).
- Moteur de Muse, forme `mystere`, ouverture imposée : 1 script sur 4 passe au premier tour, détecté « inclassable » par le moteur lui-même, sans fausse piste, sans chiffre ni geste, fin en boucle agrammaticale (« That sudden split happens every time it ran across »). Sortie brute : `scripts/moteur/eclat_premier_gel/script_moteur_brut.json`.
- Script retenu, réécrit à la main dans la structure mystère et repassé aux portes (`noter --forme mystere` : PASSE, détecté mystère ; `style_script` : 0 tic) : `scripts/moteur/eclat_premier_gel/script_main.json`, 72 mots, 6 phrases, première phrase d'origine (seul échec : la porte des 2 s, exception de h).
- **Juge texte (fil séparé, 10/12 12:15)** : 6 sur 10, un P0 (phrase 4 : le chauffage suppose qu'on roule, la fissure arrive sur une voiture garée la nuit ; temps cassé). Corrigé par le mécanisme que Safelite écrit pour la nuit de gel : l'eau entrée dans l'éclat gèle et écarte le verre. P1 repris : « a chip is » (plus de possessif), source dite à la voix (« says a study AAA quotes »), enjeu dit (« Now it's the whole windshield »). 77 mots, ~30 s.
- Images clés (`essais/chipfrost/film.html`, `cles/`, `planche.jpg`) : ouverture de nuit (la phrase dit « night »), éclat en étoile, fissure qui traverse ; coupe de l'éclat où l'eau devient glace et écarte le verre ; fin au petit jour, fissure d'un bord à l'autre, seringue de résine sur le capot.
- **Juge texte, 2e passage (12:19)** : ok, 8 sur 10, zéro P0 ; P1 repris (« from inside the chip », « had gotten »). **Juge images, 1er passage** : R24 en dessous, R25 non compris (coupe : on ne voit pas qui est la glace ni qu'on est dans un pare-brise ; fin : dessin en aplats, pas de givre, tube illisible). Redessinés : coupe avec la surface givrée et l'éclat en haut, tranche verte de pare-brise feuilleté, eau bleue devenue glace blanche à facettes, fissure arrêtée par le film ; fin vue de la portière, pare-brise givré fendu, seringue de résine grosse et lisible.
- **Juge images, 3e passage (12:24)** : planche au niveau (R24), comprise (R25). Réserves non bloquantes appliquées : sachet du kit remonté hors du cinquième bas et réduit à son pictogramme (deux textes à l'écran au plus). Planche : `essais/chipfrost/planche.jpg`. Attente : « ok planche » de h.
