# Contrôle · « attendre de tourner à gauche, roues droites » (en_ep149_leftwait) · v2 du 13/12/2026

Fil fabricant : Produire trois Reels faits main captivants

Fait main, film 4 (h 10/12 19:04 : un seul filtre, le récit, le dessin, la voix et les sons servent ensemble ce sujet ; les règles R01-R31 ne sont que des alertes ; h 13/12 12:00 : pas de guide de forme, une idée d'image propre à chaque film). Origine : h 13/12 22:41 « 19.4k! je t'ai dis on tient un truc » (farine) ; Claude annonce le film 4 à 22:50 ; h 23:24 « parfais,go ».

Historique : v1 envoyée à h le 13/12 à 23:36. h 23:38 : « ok bien mais le camion arrie trop tard , je comprends que tu laisses le temps a l'explication mais ducoup a l'image t'aurais pu bouger ». v2 à 23:50 : le temps du film n'est plus celui de la rue (`tauDe`) ; le choc en vrai puis au ralenti, un retour sur l'attente roues braquées dont la fin est le choc revu de près, puis la poussée au ralenti devant un camion déjà là (il passe 2,6 s réelles après le choc, contre 10 s dans la v1).

Sujet refait : ép. 77 (19/11, gabarit « second frein »), archivé par h sur Instagram après 16 minutes pour son image, 19 035 vues sur Facebook. Rien n'est repris de ce film.

- Film : `film.html` (31,05 s, 30 i/s, 1080×1920). Un carrefour de ville, la nuit, sous la pluie. Huit plans : l'attente et le choc vus de l'arrière gauche, la voiture part à gauche au ralenti ; retour avant le choc, le coin avant gauche au ras du sol (clignotant, roue braquée, phares qui grossissent derrière) ; la voiture poussée dans la voie d'en face devant le camion qui arrive (téléobjectif, ralenti) ; le camion qui passe devant le capot ; le raton derrière sa vitre ; vue du dessus (la voiture revient en arrière, ses pneus avant s'allument en orange à travers la caisse, le clignotant pose un tiret par battement là où pointent les roues, puis les roues se redressent et les tirets se déplient tout droit) ; le choc rejoué roues droites (la voiture suit ses tirets, le camion passe à côté) ; la vitre du conducteur, des phares qui s'arrêtent derrière, le départ.
- Idée d'image : le clignotant bat la mesure du film et dessine, tiret après tiret, l'endroit où la voiture ira si on la pousse.
- Script : 97 mots, 8 répliques (`episodes/en_ep149_leftwait/script.json`). Hors repère de longueur (65 à 80 mots) et de durée (27 à 30 s) : alertes assumées, comme la farine (95 mots, 32,2 s).
- Voix : Kore, prise B du 13/12 (32,5 s brute), remontée à 31,05 s par `voix/montage.py`, sans accélération. Deux prises (A trop lente, 40,7 s).
- Son : `son.py`, enregistrements Mixkit seulement (`episodes/en_ep149_leftwait/sons.json`), aucun son de synthèse, pas de musique. −14,2 LUFS, crête vraie −2,8 dBTP ; `tools/ecoute_mix.py` : 0 bloquant, 4 points à revoir (le choc à 1 s, le choc revu à 7,4 s dans un silence de la voix, le klaxon à 11 s, un silence de voix à 14 s : le fond y passe à moins de 6 dB de la voix).
- Aperçu : `/mnt/project-files/videos/roues_droites/Roues_droites_v1.mp4` (SHA-256 25c81e9429e6…), envoyé à h le 13/12 à 23:36 ; `Roues_droites_v2.mp4` (SHA-256 40717640b66c…), envoyé à 23:50. Les aperçus sont rendus par morceaux puis raccordés (même `film.html`) ; l'export de sortie sera rendu d'une traite.
- Sources : `sources.md` (New York DMV, California Driver Handbook, critères d'examen DL 955, relus le 13/12).

Procédés : geste du quotidien qui rate, au « je », dès la première phrase ; un seul lieu, caméra qui voyage dedans ; un seul sujet éclairé par image ; l'erreur rejouée puis le bon geste, dans le même décor ; un élément du récit (le clignotant) qui devient l'outil du schéma ; fin en retour (la vitre, le raton).

## Limites connues
- Les manuels écrivent « could be pushed » : le film montre un choc franc, pas un simple contact.
- Circulation à droite : le geste concerne le virage à gauche (à dire en description pour les pays qui roulent à gauche).
- Le choc rejoué (23,75 à 27,4 s) est une hypothèse (« If somebody hits me now ») filmée comme un fait ; la phrase suivante (« Nobody hit me tonight ») la referme.
- Aucun juge séparé des images ni de la voix (mode fait main). Le film est jugé par un fil séparé avant la sortie.
- Le film ne porte pas le repère de série dessiné.
- Claude n'entend pas le mix : l'oreille de h juge la voix et les sons.
