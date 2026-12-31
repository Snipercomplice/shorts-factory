# Contrôle : « le cerf : freine, ne l'évite pas » (en_ep142_deerswerve), 8/12/2026

Demande de h (8/12 20:42 Bruxelles) : « le cerf ! mais la cinématique doit vraiment suivre », puis « le script est à retravailler » (la première version était une liste de faits). Le film applique les sept règles de la recherche du 8/12 (Doc « Récit, sons et image qui captivent », https://claude.ai/artifact/EdDhWsJtJDnra3UEZreHbQ).

Sujet : un cerf bondit devant la voiture. Le réflexe est de donner un coup de volant ; c'est ce qui tue (voie d'en face, arbre). Il faut freiner fort et rester dans sa voie, même si on le touche. Les cerfs vont en groupe, novembre double les collisions juste après la tombée de la nuit, et en pleins phares leurs yeux s'allument avant qu'on voie leur corps.

## Écriture (règles du 8/12)
- Une scène vécue au « you », 60 mots, six phrases reliées par « so / but / and » : la question à 0,4 s (que faire ?), l'obstacle (le réflexe des mains), la réponse (freiner), la relance (un deuxième cerf), le contexte (novembre), le geste final (pleins phares). Fin sur l'image, sans morale.
- Sources dans `episodes/en_ep142_deerswerve/script.json` : Consumer Reports / State Farm (20/10/2020), AARP (HLDI, NY DOT, AAA Ohio), Utah DWR. « Twice the usual crashes » : HLDI via AARP, « November remains the most dangerous month, when twice as many collisions as usual » ; « right after dark » : NY DOT, deux heures après le coucher du soleil.

## Fabrication
- Voix : Kore, quatre prises (A à D), prise D retenue (posée, pause tenue après « Don't. »), montée à 23,1 s par `voix/montage.py D`.
- Univers : route de campagne en novembre, de nuit, bruine et brume basse, asphalte mouillé, arbres nus ; seule lumière : nos phares. Neuf par rapport aux Reels précédents (pas de jour, pas de neige, pas de parking, pas de voisin).
- Sept plans, un changement franc d'angle ou d'échelle à chaque coupe, coupes sur la voix : vue conducteur (le cerf bondit, la caméra pousse vers lui) ; les mains gantées qui tournent le volant puis se figent sur « Don't » ; vue du dessus, la trajectoire fantôme part en face (le camion klaxonne et fait un appel de phares) puis dans l'arbre ; contrechamp à hauteur du cerf, la voiture freine et plonge ; vue conducteur à l'arrêt, le cerf repart, la caméra le suit puis se tourne vers le buisson qui craque ; vue aérienne, le jour tombe en accéléré ; vue conducteur, pleins phares, les yeux s'allument et un cerf sort des arbres.
- Sons : Mixkit seulement (provenance `episodes/en_ep142_deerswerve/sons.json`), `son.py`. Un événement visible = un son : craquement avant le cerf (le son annonce l'image), sabots, battements de cœur sur les mains, coup sourd et musique coupée sur « Don't », klaxon, rembobinage, choc dans l'arbre et verre, voiture qui freine, craquement à droite, déclic de la commande des phares, bruine sur les plans où on la voit. Aucun souffle automatique sur les coupes.
- `ecoute_mix.py` : −14,3 LUFS, crête vraie −3,0 dBTP, 0 bloquant, 0 point à revoir.
- Procédés : consequence-visible-audible, orange-objet-cle.

## Mouvement (règle du 8/12 : mouvement 0-3 s ≥ 1,0, figé < 5 %, changements ≥ 0,85/s)
| Version | mouvement 0-3 s | figé | changements/s |
|---|---|---|---|
| premier rendu | 0,65 | 19 % | 0,52 |
| v1 envoyée | 0,91 | 0,4 % | 0,74 |

Deux repères sur trois restent un peu en dessous. Le film est sombre (nuit, une seule source de lumière), et l'écart image par image y est faible par construction. Pour passer, il faudrait des éclairs ou des secousses sans cause dans l'histoire, ce qui va contre la règle 7 (la caméra ne bouge que pour révéler) et contre h le 8/12 à 17:01 (« juste bouger les images n'est pas la solution »). Choix assumé : envoyé à h tel quel, avec cet écart dit.

## Planche
`planche_v1.png` : film entier à 2 i/s, relu (coupes, continuité du cerf, lisibilité des sous-titres, aucune zone vide).

## Statut
Film : /mnt/project-files/videos/cerf/Cerf_v1.mp4. Pas de statut.json : rien n'est programmé, avis de h attendu.
