# Forme « volant v2 » : règles extraites et test sur 3 anciens sujets (19/11/2026)

> **ARCHIVÉ, EN PAUSE : PAS EN VIGUEUR.** h, 19/11 18:15Z : « Ne publie pas … focus sur les nouveaux ». Aucun fil n'applique
> F1-F10 ni ne publie les films de ce test (rétro v2 `en_ep81_mirrortab2`, neige v2 `en_ep82_snowtrac`, statut `en_pause`).
> Gardé pour trace ; une reprise demande une nouvelle décision de h (et renuméroter : en_ep81 est aussi `en_ep81_parkpawl`).

Fil « Tester la forme du volant v2 sur anciens sujets ». Demande de h (19/11 09:51Z, « Oui tu peux ! ») : refaire 2-3 sujets
restés sous 3 k à H+24 avec exactement la forme du volant v2, pour savoir si cette forme est une recette.
Sources lues : `episodes/en_ep78_wheellock2/` (script, légende), `essais/volant_v2/` (CONTROLE.md, timeline.json),
`essais/volant/PREPRODUCTION.md` (v1), `mesures/stats_reels.csv` (relevé 19/11 09:51Z).

## 1. Ce qui sépare v1 et v2 (même sujet, mêmes manuels)

| | v1 (ép. 43, 14/11) | v2 (ép. 78, 18/11) |
|---|---|---|
| Vues IG | 2 176 à H+24 | 37 406 à H+10,7 (49 partages) |
| Durée, mots | 28,6 s | 22,5 s, 66 mots, 4,6 syll/s |
| Temps moyen regardé | 14,4 s (50 %) | 15,1 s (67 %) |
| Décor | allée de garage au matin, berline vue de face | nuit, habitacle éclairé par le tableau de bord seulement |
| Personnages | raton conducteur + papa passager, papa sourit et approuve | une main gantée, aucun visage, aucun corps |
| Voix | « Don't force it », « Dad's trick », envoi « send this to someone… » | récit en direct à la 2e personne, sans « je », sans « But », sans autorité dite, sans envoi |
| Ouverture | la clé bute ; « Your key won't turn, and your steering wheel won't budge. Don't force it. » | la clé bute à 0,06 s avec un clac ; 3 phrases courtes : « Your key won't turn. Your wheel won't budge. Your car thinks you're stealing it. » |
| Mécanisme | coupe de la colonne avec étiquettes | plongée dans le moyeu sans coupe à 4,8 s, pêne d'acier ; jauge de tension en haut de l'écran |
| Fausse solution | dite (« can't pull it back ») | jouée : la clé force, la jauge passe au rouge (13 s) |
| Fin | carton centré 4,6 s + papa + envoi | « Pin out. Key turns. Engine on. » à 84,5 %, phares qui inondent le plan, fin 1,25 s après |

Le temps moyen regardé est presque le même (14,4 s contre 15,1 s) : v2 garde autant de secondes avec 6 s de moins, donc
un % regardé bien plus haut. C'est le signal qu'Instagram lit (confiance moyenne : n = 1, et v2 change dix choses à la fois).

## 2. Ce qui a déjà échoué avec la recette T1-T7

La recette « transformation » (T1-T7, en vigueur depuis le 17/11) a été appliquée avant le volant v2 : second radiateur
(3 313 à H+24) et capot v4 (894). Ces deux films gardaient une narratrice en « je » (« I froze myself… »), un « But », une
autorité dite, une métaphore (« like a lid on a pan fire ») ou une morale (« The car can be replaced. You can't. »).
Le volant v2 n'a rien de tout ça. L'hypothèse testée est donc plus étroite que « T1-T7 marche » : **la voix décrit ce que
l'objet fait à l'écran, au moment où il le fait, et rien d'autre.**

## 3. Les règles de la forme (à appliquer telles quelles)

- **F1 · Voix = image.** Chaque phrase dit l'état que l'objet montre à cet instant, au présent, à la 2e personne. Pas de
  « je », pas de « But… right? », pas d'autorité dans la voix (le manuel va dans la légende), pas de métaphore, pas de
  morale, pas d'envoi, pas de « Dad's trick ».
- **F2 · Ouverture.** Le geste raté dès 0,06 s avec un vrai son net. Trois phrases de 3 à 5 mots : symptôme, symptôme,
  retournement qui fait sourire (« Your car thinks you're stealing it »). Objet + problème entendus à 2 s, enjeu avant 4,5 s.
- **F3 · Mécanisme.** Vers 5 s, plongée dans l'objet sans coupe, jusqu'à la pièce cachée ; une jauge de menace en haut
  de l'écran reste visible jusqu'au résultat.
- **F4 · Fausse solution jouée.** Entre 10 et 15 s, le réflexe du spectateur est fait à l'écran et puni sur la jauge
  (une phrase : « Forcing it jams it harder »).
- **F5 · Geste.** Une phrase d'action vers 70 % (« Take the pressure off: wiggle the wheel while you turn the key »),
  écran partagé geste / pièce.
- **F6 · Résultat en trois temps.** Trois groupes de 2 mots, chacun synchronisé à un changement d'état, le dernier à
  82-88 % ; pic de lumière (×1,4 au moins, `contraste_pic.py`) ; film fini ≤ 1,5 s après le dernier mot.
- **F7 · Durée.** 22-24 s, 60-68 mots, voix rapide (≈ 4,5 syll/s) ; le film suit la voix.
- **F8 · Image.** Nuit, lumière venue de l'objet ; mains gantées seulement ; aucun visage, aucun corps, aucune voiture vue
  de l'extérieur ; un changement d'état par fenêtre de 5 s ; sous-titres à 60 % de la hauteur, orange sur les mots clés.
- **F9 · Son.** Trois sons nets synchronisés (geste raté, pièce cachée, résultat) dans des trous de voix ; ambiance
  filtrée ; musique « Vastness » ≈ −20 dB sous la voix.
- **F10 · Légende.** « Your car isn't broken. » ou équivalent, le mécanisme en deux phrases, la citation du manuel, la
  limite de validité ; pas de question au spectateur.

Contrôles inchangés : skill `film-canvas` (six questions, `ecoute_mix.py`, `spectateur.py`, planches 10 i/s), faits relus
à la source primaire avant la voix.

## 4. Sujets proposés (sous 3 k à H+24, IG)

Critère de choix : un sujet de la même famille que le volant (quelque chose bloque ou va mal tout de suite, le réflexe du
spectateur aggrave, un geste des mains règle tout à l'écran), dessinable en gros plan d'objet, déjà sourcé.

| Sujet (ép.) | H+24 IG | Objet, jauge, fausse solution, geste, résultat | Sources déjà lues |
|---|---|---|---|
| 1. Rétroviseur jour/nuit (ép. 37) | 2 143 | rétro ébloui par des phares ; jauge d'éblouissement ; plisser les yeux, tourner le rétro à la main ; basculer la languette ; le prisme renvoie 4 % au lieu de 90 %, le plan s'assombrit d'un coup | FMVSS 111 S11, brevet US 4 679 906, manuel Kia Sportage 2026 |
| 2. Coincé dans la neige, antipatinage (ép. 52) | 2 817 | roue qui patine dans la neige ; jauge de puissance qui chute ; écraser l'accélérateur ; bouton TRAC/VSA OFF + gaz doux ; la roue mord, la voiture sort | Toyota Tundra (« If the vehicle becomes stuck »), Honda VSA |
| 3. Galette (ép. 70) | 1 981 | roue de secours sur l'autoroute ; jauge de chaleur du pneu ; rouler à 70 ; lever le pied sous 50 ; le pneu refroidit, arrivée au garage | Toyota Prius 2016, Kia 2024 |

Écartés : capot (déjà refait en T1-T7, 894 ; le geste est « ne pas ouvrir », rien ne se transforme), siège couché (il faut
un corps qui glisse sous la ceinture : le code dessine mal les corps). Réserve : bouchon de radiateur (ép. 62, 2 482),
mais la famille surchauffe a déjà échoué trois fois.

Limite du sujet 3 : le geste se fait au pied et le résultat est lent ; c'est le plus éloigné du volant.
Limite du sujet 2 : il ne vaut que là où il neige (porte UNIVERSEL à moitié) ; le froid US joue pour lui en ce moment.

## 5. Critère et pronostic (écrits avant production)

- Verdict à H+24 sur Instagram : au moins 2 sur 3 au-dessus de 10 k = forme confirmée ; 0 sur 3 = forme réfutée comme
  recette seule ; 1 sur 3 = zone grise.
- Au hasard, 2 sur 3 arrive 1 fois sur 100 au taux d'après la pince (1 Reel sur 17 > 10 k) et 15 fois sur 100 au taux
  moyen depuis le 14/11 (7 sur 29) : le test est sévère.
- Pronostic de Claude : P(> 10 k) ≈ 20 % par Reel, P(au moins 2 sur 3) ≈ 10 %. Mes pronostics passés étaient 3 à 4 fois
  trop hauts (audit du 19/11), d'où ce chiffre bas. Ce qui le changerait : le volant v2 au-dessus de 100 k à H+24.
- Pronostic de h : avant toute vue. Hypothèse recopiée dans l'issue #121 avant la première publication.
- Créneaux : au moins 5 h des Reels du gabarit et de la pince, 3 Reels par jour au plus (journée de New York).

## 6. Roues et lave-glace suivent-ils cette forme ?

Non, et c'est voulu : chacun appartient à un autre bras du test, bâti sur un autre succès.
- **Roues droites v3** (gabarit second frein, bâti sur le second frein à 34 k) : 29,5 s, 74 mots, « Most people… But »,
  autorité dite (« Driver's manuals say »), envoi dit. En commun avec le volant : nuit, sans mascotte, jauge, fin en trois
  temps (« Wheels straight. Wait. Turn when it's clear. ») à 82 %.
- **Lave-glace** (méthode pince, bâtie sur la pince à 155 k) : question au spectateur, « …right? », « But », autorité dite,
  « Dad's trick », 29,7 s, 76 mots. Il ne suit pas F1, F2 ni F7.
Les modifier maintenant mélangerait les trois tests ; ils sortent tels qu'ils ont été validés.
