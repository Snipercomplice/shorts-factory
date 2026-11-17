# Contrôle qualité · en_ep59_keyrelay « Do you leave your keys by the front door? » (v5, 29,7 s)

Pitch accepté par h 16/11 20:17 UTC (O1+O2). Variable : l'accroche et ses relances. Fichier contrôlé :
`/mnt/project-files/videos/cles_porte/final/ClesPorte_Instagram.mp4`.

## v5 après le retour de h (16/11 22:17)
h : « décroché à 3 s : pourquoi la voiture part et les clés sont là ? » ; sous-titres décalés ; explication et voiture brouillonnes.
Diagnostic : la v4 montrait l'effet (la voiture qui fonce et part) sans la cause ; le voleur n'apparaissait qu'à 10 s. Les
sous-titres étaient coupés au prorata des lettres (jusqu'à ≈ 0,3 s d'écart sur « Investigators tried this | on 35 cars »).
- **Ouverture, un seul plan 0-5,6 s** : un voleur surgit et plaque son boîtier contre ta porte (choc à 0,2 s), ta clé au crochet
  clignote derrière la vitre (0,42 s), bip-bip et clignotants de ta voiture, déjà dans le cadre à droite (0,62 / 0,82 s) ; recul :
  la voiture part ; poussée vers ta clé restée au crochet. Question écrite = la phrase dite : KEYS BY THE FRONT DOOR?
- **Un seul décor** pour l'explication et le geste (maison + allée, même cadrage) ; retour en arrière par un rembobinage (◀◀,
  0,4 s) au lieu de l'horloge 3:07 → 3:05 ; voiture de face (R2) supprimée ; ta main nue sur la poignée (R1) au lieu du gant ;
  « THAT'S ALL IT HEARS » → « ONLY 2.3 ft » ; « TEST IT AT YOUR CAR » retiré (la voix le dit) ; R2 = 35 voitures qui tombent.
- **Sous-titres** : chaque morceau démarre sur une pause mesurée de la voix (silencedetect −32 dB, 35 ms, écrite dans reperes.json) ;
  « Three a.m. » coupé au montage ; voix à 0,5 s au lieu de 0,9 s.
- Contrôle son v5 : 0 bloquant, 6 à revoir. chirp −100 ms et grab +132 ms = le détecteur prend le blip de la clé (0,42-0,52 s)
  et le souffle de la main (la section Impacts mesure grab à 30 ms, slam, unlock, pull à ± 2 ms) ; unlock « mou » = bip discret
  volontaire ; fond proche de la voix à 0 s (choc + bip sous « Do you leave »), 16 s (départ de la voiture), 28 s (carton). −14,0 LUFS,
  −1,8 dBTP. freezedetect : seule plage 27,43-28,50 s (carton, voulu). Lecture à l'aveugle non refaite sur la v5.

## Historique v2-v4
## Changement après la courbe de la neige sur le toit (fil voisin, 16/11 21:37)
La neige perdait 100 → 50 % entre 2 et 3 s, pile sur l'arrêt sur image + coupe vers un autre lieu. La v1 de ce film faisait
pareil (gel, noir à 2,27 s, coupe vers la maison). **v2/v3 : un seul plan de 0 à 7 s** : la voiture fonce, fait un écart et
nous frôle (sort à droite à 2,05-2,43 s), la maison qui était derrière elle reste à l'image (la clé est déjà visible dans la
fenêtre de l'entrée dès 0 s), puis poussée vers la clé. Aucun noir, aucune coupe avant 7 s.

## Fiche (fait / non vérifié)
1. **Premières secondes** — fait (images à 0,05 / 0,9 / 1,6 / 1,95 / 2,2 s) : à 0,0 s clignotants orange + bip, voiture ≈ 45 %
   de la largeur, maison et clé derrière ; 0,45 s phares plein feux ; la voiture grossit jusqu'à ≈ 100 % de la largeur à 1,95 s,
   puis s'écarte. Question ouverte écrite : WHO UNLOCKED YOUR CAR? (0,12-2,7 s) ; voix A7 dès 0,9 s.
2. **Sans son** — fait : lecture à l'aveugle (planche muette 1 i/s, sans textes, Gemini 3 Flash, `lecture_aveugle.json`) :
   histoire, danger (vol par relais) et parade (pochette) compris ; 8/10 ; non compris : la grille de voitures (statistique,
   portée par le texte), la nature exacte des boîtiers. Avis de lecture, pas un oracle.
3. **Rythme** — fait : freezedetect (n = 0,002, ≥ 1 s) sur la v2 : 5,7-6,8 s (clé), 8,3-9,3 s (main sur la poignée), 28,7-29,8 s
   (carton). v3/v4 : poussée lente ajoutée sur la clé et sur la poignée ; le carton reste fixe 1,2 s (texte à lire, puis 3 choix).
4. **Raccords** — coupes à 6,96 (maison → poignée), 11,12 (poignée → maison, 3:07 → 3:05), 17,81 (R2), 18,33, 22,52, 23,85,
   25,81, 28,41 s. Repère commun à chaque fois : l'horloge (B/D), la poignée (C/F2), la clé (A/G). À vérifier en mouvement par h.
5. **Identité** — une seule œuvre : nuit bleue, berline crème de la série, orange de la marque, cyan = la question de la voiture,
   orange = la réponse de la clé, du début à la fin.
6. **Récompense finale** — A8 la clé devient golden retriever et répond à tous les appels (sujet = la clé) ; A9 WHERE ARE YOUR
   KEYS RIGHT NOW? avec trois réponses.
7. **Son** — `tools/ecoute_mix.py` sur l'export : voir « Contrôle son » ci-dessous.
8. **Lecture continue** — non faite (pas de lecteur continu dans le cloud) : fluidité à vérifier par h.
9. **Accents** — « your » dès la 1re phrase (0,9 s) ; maillons : qui a ouvert ? → la voiture demande « key? » → elle n'entend
   qu'à 2.3 ft → deux boîtiers → la clé répond à travers le mur → 18/35 (≥ 3) ; « c'est pour ça que » : « That's why your door
   opens the second you grab it » (manuel Toyota : portée 2,3 ft autour de la poignée) ; chiffres vivants : rayon 0.0 → 2.3 ft
   qui se dessine, compteur 0 → 18 / 35.

## Contrôle son (export v4)
Export v4 (`ClesPorte_Instagram.mp4`, 31,0 s), `tools/ecoute_mix.py` → `ecoute.json` : **0 bloquant, 9 à revoir** ; sonie −14,0 LUFS,
crête vraie −1,6 dBTP, 0 écrêtage ; musique −19,9 dB sous la voix (−14,5 dB dans les respirations), voix/mix corrélation 0,97.
- chirp +90 ms à 0,00 s : gardé. Effet de bord de l'outil à t = 0 (la fenêtre d'avant est vide) ; blink2, construit pareil, mesure +10 ms.
- grab +138 ms : gardé. La section Impacts mesure son attaque à 30 ms ; la détection d'attaque de la synchro est masquée par le whoosh posé juste avant.
- unlock +147 ms : gardé. Son volontairement discret (−19 dB) ; le déverrouillage se lit aux clignotants.
- lights, pass, R2on : contraste 7,1-7,7 dB contre un seuil provisoire de 8 dB ; gardé (au-dessus de la voix au téléphone pour chirp, pass, grab, R2on).
- lights mou (110 ms), pass mou (aucune attaque) : gardé. Un allumage de phares et un passage de voiture n'ont pas d'attaque par nature ; les chocs francs sont chirp, grab, R2on (10-50 ms).
- 17 s fond −10 dB contre voix −5 : fin de « yes » + R2 (phares) ; le moteur démarre après le mot ; à confirmer à l'oreille par h.
- freezedetect (n = 0,002, ≥ 1 s) sur l'export v4 : seule plage 28,77-29,80 s (carton final, voulu).

## Faits et sources
- 2.3 ft / 0,7 m, « weak radio waves », mode économie : manuel Toyota Prius 2018, Smart key system. D'autres marques diffèrent : la voix
  dit « is my key close? », l'écran 2.3 ft.
- 35 / 19 / 18 : NICB 07/12/2016 (Claims Journal), tests dits « unscientific » ; écran NICB TEST · 2016.
- Clés loin de la porte, pochette : PSNI « Preventing keyless car theft » ; tester la pochette à côté de la voiture : Thatcham Research
  (Auto Express, 04/2019).
- Mise en scène (non affirmée) : 3:07 / 3:05, la maison, le plan vu de dessus et le cercle de portée du boîtier (« within a few metres »,
  PSNI), la queue de golden retriever.

## Limites connues
- Sujet préparé le 15/11 (essais/cle_relais, jamais publié, autre film) : pas un doublon au sens de la règle 3 (aucun Reel publié).
- Le bip agit avec le son ; son coupé, le premier déclencheur est le flash des clignotants puis la voiture qui fonce.
- Le corps des voleurs reste en silhouette (le code dessine mal les corps) ; la main gantée est en gros plan à plat.
