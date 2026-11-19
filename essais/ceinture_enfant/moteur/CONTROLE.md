# Contrôle · Reel 3 du gabarit second frein · la ceinture en mode siège enfant (en_ep80_childbelt)

Export : `essais/ceinture_enfant/moteur/export/Ceinture_Instagram.mp4` (copie `/mnt/project-files/videos/ceinture_enfant/`), 28,6 s, image montée par le moteur verrouillé, son `son_gabarit.py` (mix du second frein). Images clés vues sur planche avant le montage : `essais/ceinture_enfant/images_cles.html` (copie `/mnt/project-files/videos/ceinture_enfant/images_cles_v1.jpg`).

## Règles du moteur
R-coupe 10,03 s · R-nuit · R-cran · R-creux 4,2 s · R-fin 83 %, fin 0,75 s après · R-jauge · R-textes · chef : tout passe (16 décisions écrites dans `fiche.json` → vocabulaire).
Recette durée 28,6 s : hors 24-27 (règle T suspendue par le gabarit) ; gabarit 28,5 ± 0,5 : tenu.
Contraste du pic (14,18 s) : luminance ×6,0, mouvement ×193 sur la médiane.

## Six questions (film-canvas phase 4 point 10)
1. **Sans le son, à 2 s** : banquette de nuit, rehausseur vide, la sangle sort du renvoi et s'allonge (étiquette PULLED ALL THE WAY à 1,5 s), jauge BELT · NORMAL. Objet et geste lisibles ; l'enjeu (elle serre) arrive à 3-6 s, pas à 2 s (règle des 2 s suspendue par le gabarit ; point faible).
2. **Destinataire** : phrase d'envoi du gabarit, destinataire précis (« someone with a car seat in the back »).
3. **Avant 8 s** : « won't let go » à 5,5 s (la sangle serre, traits rouges, jauge ONLY TIGHTENS), croyance à 7,2 s.
4. **Couleur** : orange sur les mots appuyés seulement ; rouge = sangle qui serre, cliquet engagé, flèche « ne ressort plus » ; bleu = rentrer, BUCKLED.
5. **Changement d'état** par fenêtre de 5 s : 0-5 la sangle sort à fond, butée, rentre cran par cran ; 5-10 elle serre, la main tire, rien ne vient ; 10-15 coupe : la bobine se vide, le cliquet bascule, la bobine rentre cran par cran, pic ; 15-20 manuel ouvert, sangle sous tension ; 20-25 ciseaux, la sangle file, place d'à côté, la languette entre dans la boucle (clac) ; 25-28,6 bouclée, loupe BUCKLED, carton.
6. **0-1,5 s** : voix à 0,0 s, la sangle qui file dès 0,85 s ; pas de rupture forte avant la butée (2,4 s).

## Son (`tools/ecoute_mix.py`, sans Gemini)
−14,1 LUFS, crête −3,1 dBTP, 0 échantillon écrêté, 0 bloquant, 0 point à revoir. Niveaux par rapport à la voix : sangle qui file −18,5 dB, cran −10,6, pic −3,4, ciseaux −6,2, clac de la boucle +0,2, résultat −4,3 ; route −20 dB, musique −19 à −20 dB.
Le clic `click_check` de la banque n'a pas d'identifiant Mixkit : écarté, remplacé par le 2857 (clic métallique court).

## Spectateur (`tools/spectateur.py`)
Premier mot à 0,0 s ; 6 mots en 2 s ; étendue 10,7 demi-tons. Pauses longues : 1,22 s à 15,3 s (après le pic), 1,04 s à 21,1 s (ciseaux), 0,82 s à 6,4 s. Compte rendu : `spectateur/compte_rendu.md`.

## Écarts au gabarit et au pitch
- Voix : prise 2 (la prise 1 avalait « let » dans « won't let go », entendu « will not go » par deux modèles Whisper) ; ralentie ×1,07 (atempo 0,935) pour tenir 28,5 s, comme les roues.
- « Every ride. » rattaché à la phrase d'envoi pour tenir R-fin (82-88 %), comme « Turn when it's clear. » dans les roues.
- L'enfant n'est jamais dessiné : la sangle serre sur le rehausseur vide ; l'insert du pic montre la sangle qui serre (ONLY TIGHTENS), sans corps.
- Le geste montre la place d'à côté (rehausseur hors champ) : la languette va à la boucle, clac. La remise à zéro (laisser rentrer à fond) n'est que dans la légende.
- Fluidité vue sur planches seulement ; lecture continue par h.

## Corrections après la 1re planche
- La caméra qui recule (zoom 0,9 de la croyance) montrait le bord du décor : décor tiré avec 200 px de marge.
- La manche du gant traversait l'écran comme une bande grise : manche sombre et courte qui se perd dans la nuit.
- La jauge restait sur CUT FREE pendant le geste : EMPTY BELT puis BUCKLED.
