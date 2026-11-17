# Contrôle qualité · Reel muet à compteur « un texto = 5 s à l'aveugle » (en_ep63_textblind) v1

Fichier contrôlé : `/mnt/project-files/videos/compteur_texto/final/TexteAveugle_Instagram.mp4` (22,4 s, 30 i/s, 1080×1920,
−14,4 LUFS, crête vraie −1,5 dBTP). Statuts : **fait** (comment) / **non vérifié** (pourquoi). Claude n'entend pas. Publié sans
visionnage de h, sur sa consigne du 17/11 01:30Z (« tu dois pouvoir vérifier comme si c'était moi ») : ce contrôle tient lieu
de son regard.

## Forme (2e des 5 Reels « radicalement différents »)
- **Muet à compteur** — fait : aucune voix, aucune musique ; pulsation 120 BPM dès 0 s (un tic réel par demi-seconde, 10 tics =
  les 5 s comptées, premier tic de palier accentué) ; note qui monte par palier (sonnette réelle à 61 yd, transposée d'une
  quarte à 110 yd) ; au 3e palier le moteur monte, les tics s'arrêtent à 16,4 s, silence 16,85-17,4 s (−102 dBFS), choc à 17,4 s.
- **Recette** — faits sourcés, couleurs (orange seulement sur « 5 seconds », « saw it », « texts and drives » ; fond sombre ;
  terrain vert, en-buts bleus, voiture turquoise, voiture arrêtée rouge), phrase d'envoi précise : fait. Six temps : non
  appliqués (voulu, forme muette).
- **Écart assumé** : pas de Dad's trick (la conduite à tenir, ne pas lire, est évidente) ; la collision est une illustration.

## Image
1. **Premières secondes** — fait : à 0,05 s, titre « 1 text = 5 seconds eyes off the road », compteur 0, badge 25 MPH, raton,
   voiture sur la ligne de départ du terrain ; le compteur part à 0,4 s, l'anneau du médaillon se vide. Le cul de la voiture
   déborde de 50 px dans le cinquième bas pendant 1 s (pas de texte dedans).
2. **Sans son** — fait : lecture à l'aveugle (Gemini 3.6 Flash, 22 images à 1 i/s avec textes, `lecture_aveugle.json`,
   ≈ 25,7 k tokens) : histoire, chiffres et message tous compris ; 9/10 ; seul point : « NHTSA » petit.
3. **Rythme** — fait (planches à 10 i/s autour du choc, images clés de chaque palier) : la caméra recule à chaque palier,
   la voiture arrêtée entre dans le cadre vers 15 s (le spectateur la voit avant le raton), la caméra la suit puis s'approche
   après le choc (icônes ×2,3). Fluidité continue non vérifiée (pas de lecteur continu).
4. **Raccords** — sans objet : un seul plan continu.
5. **Récompense** — fait : la question « jusqu'où ? » reste ouverte jusqu'à 17,4 s ; réponse 159 yd + choc.
6. **Technique** — fait : ffmpeg blackdetect / freezedetect (≥ 1 s) : 0 image noire, 0 image figée (feux de détresse et carton
   qui pulse sur la fin) ; textes au-dessus de y = 1530.

## Son (`ecoute.json`, carte `/mnt/project-files/videos/compteur_texto/carte.png`)
Bilan `tools/ecoute_mix.py` : **0 bloquant, 0 à revoir**. 33 événements calés à ≤ 1 image (tics à 0 ms, choc −10 ms).
Réglages faits pour y arriver : tics −7 dB (ils fixaient le limiteur et la crête vraie après AAC), battement de cœur baissé,
claquement de tôle + pop sec ajoutés au choc (part jouée au téléphone 35 % → 51 %), limiteur suréchantillonné ×4 au
multiplexage (`volume=3dB,aresample=192000,alimiter=limit=0.63,…`). Ce que l'outil ne sait pas : si c'est beau ; à juger par h.

## Faits
- Fait (NHTSA, page « Distracted Driving », lue le 17/11/2026) : « Sending or reading a text takes your eyes off the road for
  5 seconds. At 55 mph, that's like driving the length of an entire football field with your eyes closed. »
- Calcul : distance = vitesse × 5 s ; 25 mph → 61,1 yd ; 45 mph → 110,0 yd ; 65 mph → 158,9 yd (affiché 159). Cohérent avec la
  NHTSA (55 mph → 134 yd ≈ un terrain de 120 yd).
- « THE WHOLE FIELD » à 110 yd : de la ligne de but de départ à la ligne de fond opposée (terrain de 120 yd en-buts compris).

## Droits
Dessin Canvas maison ; 13 bruitages Mixkit réels (Mixkit Sound Effects Free License, sans crédit ; ids dans
`episodes/en_ep63_textblind/sons.json`). Deux sons de la banque sans provenance écrite (clock_single, cooking_bell) écartés et
remplacés par clock_tick (1059) et service_bell (931). Aucun crédit en légende.

## Productivité
1 essai de 10 images clés, 3 rendus complets (≈ 2 min chacun, 0 token), 1 appel Gemini (lecture à l'aveugle). Le format est
neuf : scène écrite de zéro (≈ 230 lignes), son.py réutilise `son_canvas` et la banque mesurée.
