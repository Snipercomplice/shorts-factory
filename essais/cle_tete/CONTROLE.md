# Contrôle · « la clé contre la tête » (en_ep152_fobhead) · v1 du 17/12/2026

Fil fabricant : Produire le film 7 viral

Fait main, film 7 (h 10/12 19:04 : un seul filtre, le récit, le dessin, la voix et les sons servent ensemble ce sujet ; les règles R01-R31 ne sont que des alertes ; h 13/12 12:00 : pas de guide de forme, une idée d'image propre à chaque film). Origine : h 17/12 13:33 « fais un beau reel viral grace a ce que tu as appris ».

- Sujet : on ne retrouve plus sa voiture sur le parking du centre commercial avant Noël ; une dame met sa clé contre sa tête et sa voiture répond. Choisi par Claude. Pourquoi : nos Reels les plus envoyés montrent un geste caché qui nous sort d'un moment où l'on est coincé (clé morte ép. 41 : 64 k vues, 1 092 partages ; dégivrage du rétroviseur ép. 101 : 867 partages) ; geste du quotidien qui rate, au « je », dès la première phrase (diagnostic du 8/12) ; concerne toute personne qui a une télécommande ; tombe la semaine des courses de Noël ; ne se devine pas pour la majorité (estimation du lecteur : 20 à 40 % connaissent le geste).
- Test du lecteur avant la voix (fil du juge, `/mnt/project-files/relectures/en_ep152/lecteur_neuf_v1.json`, lecteur non neuf) : 80 % deviné ; ceux qui connaissent partiraient à « her car blinked » (≈ 8 s) ; la chute fait sourire. Réécrit en v2 : un premier essai raté contre la poitrine (Mueller : pire qu'à bout de bras) relance avant la tempe ; « a physicist measured it » retiré (non porté) ; « salty water » devient « mostly water » (Snopes, 73 %) ; « It's real » retiré.
- Script : 106 mots, 9 répliques (`episodes/en_ep152_fobhead/script.json`). Hors repère de longueur : alerte assumée, comme les films 5 et 6.
- Voix : Kore, prise B du 17/12 (41,0 s brute), accélérée de 6 % (atempo 1,06, prise « Bv ») puis remontée à 38,28 s avec ses silences voulus par `voix/montage.py` ; récit fini à 33,97 s. Trois prises (A, B, C ; toutes autour de 41 s). La phrase de fin (« Send this to someone who always forgets where they parked. ») est dite dans la même prise, sans sous-titre (h 14/12 00:50).
- Film : `film.html` (38,28 s, 30 i/s, 1080×1920). Idée d'image : le parking enneigé la nuit, vu de très haut, une mer de toits blancs ; le signal de la clé est une onde de lumière qui s'étale sur la neige et allume les toits qu'elle traverse ; la tête s'allume comme une lanterne ; la tête en transparence se remplit d'eau ; à la fin, tout le parking se couvre d'ondes qui se croisent comme des gouttes sur un étang.
- Plans : 1 le raton vu du ciel, la caméra monte jusqu'à la mer de voitures ; 2 la clé tendue, l'onde ne va nulle part ; 2b vu de haut, l'onde meurt à deux voitures ; 3 la dame (bonnet rouge, lunettes, manteau prune), la clé contre la tête, les yeux plissés ; 4 son onde court le long de la rangée, sa voiture clignote ; 5 contre la poitrine, rien ; 6 à plat contre la tempe, la tête s'allume ; 6b l'onde passe trois rangées, ma voiture clignote ; 7 la tête en transparence, l'eau, l'impulsion, la tête qui rayonne ; 8 le cercle de la main (pointillé), celui de la tête, les voitures gagnées qui s'allument, la carte de simulation avec sa source ; 9 tout le parking, des dizaines d'ondes ; carton de fin.
- Son : `son.py`, enregistrements Mixkit seulement (`episodes/en_ep152_fobhead/sons.json`, 20 fichiers), aucun son de synthèse, pas de musique.
- Carton de fin : celui que h a demandé le 14/12 à 00:50.
- Sources : `sources.md` (Snopes, Siemens Simcenter, Mueller sur Physics Stack Exchange, lus le 17/12).

Procédés : geste du quotidien qui rate, au « je », dès la première phrase ; boucles ouvertes enchaînées (la dame, sa voiture, mon essai raté, mon essai réussi, pourquoi) ; un aparté repris en chute (« thinking really hard ») ; l'explication montrée à travers l'objet (la tête en transparence) ; source à l'écran (Kallaway, 7/12) ; la dernière image élargit à tout le monde.

## Limites connues
- Le gain est réel mais modeste (Siemens : « a few car lengths » ; Mueller : « isn't as marked as one might have expected ») : le film le dit (« It only buys you a few car lengths »). Il dépend de la clé et de l'orientation : écrit en description.
- Un spectateur qui connaît déjà le geste peut partir vers 8 s.
- La voix est accélérée de 6 %.
- Aucun juge séparé des images ni de la voix (mode fait main). Le film est lu par un fil séparé avant d'être montré à h, puis jugé sur l'export avant la sortie.
- Claude n'entend pas le mix : l'oreille de h juge la voix et les sons.
- Juge v2 (`/mnt/project-files/relectures/en_ep152/juge_film_v2.json`, 17/12 12:57Z) : 0 grave ; six points corrigés en v3 (cercle de la tête à +35 % de celui de la main et même échelle partout, « Based on a Siemens Simcenter simulation », deux clignotements nets 0,3 s avant « blinked », clé à la poitrine, caméra qui avance sur la dame, bips −6 dB sur « back »).
- Juge v3 (`juge_film_v3.json`, 13:03Z) : 0 grave, R02 et R29 au niveau ; mineur : bips du final sous « thinking really hard ». v3b : même image, mix où les bips du final ne tombent qu'entre les mots (`/mnt/project-files/videos/cle_tete/Cle_tete_v3b.mp4`, −14,3 LUFS, 0 bloquant).
