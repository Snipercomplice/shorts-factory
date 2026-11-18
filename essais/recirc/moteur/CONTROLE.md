# Contrôle · Reel 1 du gabarit second frein · air recyclé (en_ep76_recirc)

Export : `essais/recirc/moteur/export/Recirc_moteur_Instagram.mp4` (copie `/mnt/project-files/videos/recirc/`), 29,42 s, monté par le moteur verrouillé.

## Règles du moteur
R-coupe 10,59 s · R-nuit · R-cran · R-creux 5,0 s · R-fin 84 %, fin 0,60 s après · R-jauge · R-textes · chef : tout passe.
Recette durée 29,4 s : hors 24-27 (règle T suspendue par le gabarit ; gabarit 28,5 ± 0,5 : écart de 0,4 s, gardé).
Contraste du pic (18,41 s) : luminance ×5,0, mouvement ×131 sur la médiane ; 0 point à revoir.

## Six questions (film-canvas phase 4 point 10)
1. **Sans le son, à 2 s** : oui pour le problème et l'enjeu (route de nuit, alerte rouge « TAKE A BREAK », étiquette EYES CLOSING, clignement à 0,9 s) ; l'objet n'est qu'un témoin vert dans une console noire jusqu'à 4 s. L'image ne donne pas la réponse.
2. **Destinataire sans consigne** : écart voulu. Le gabarit validé par h (19:24Z) fige la phrase d'envoi du second frein (« send this to someone who drives home late »). La personne visée (quelqu'un qui rentre tard par l'autoroute) est évoquée par l'image dès 0 s.
3. **Avant 8 s** : oui. Trou de curiosité à 2-4 s (« There's a button that can do this. You touch it every day. »), puis la croyance à 6,3 s.
4. **Couleur** : orange sur les mots clés seulement (every day, smells, same air, loss of vehicle control, Tap it off, late). Rouge = alerte et pic, vert = témoins.
5. **Changement d'état** par fenêtre de 5 s : 0-5 clignement, témoin révélé ; 5-10 fumées qui butent sur la console, étiquette RECIRCULATED AIR ; 10-15 coupe, l'air tourne en boucle, jauge qui monte ; 15-20 jauge STALE, la voiture quitte la route ; 20-25 le gant tape, le témoin bascule, l'air entre ; 25-29 l'aire de repos approche, jauge FRESH. Résultat à 84 %, fin 0,6 s après.
6. **0-1,5 s** : enjeu (alerte rouge pulsée + « Your eyes keep closing on the highway », voix à 0,0 s) et rupture (paupières noires à 0,9 s).

## Son (`tools/ecoute_mix.py`, sans Gemini)
v1 (rejetée par h 21:02Z « c'est quoi ce son en arrière-plan ») : l'alarme Mixkit 1006 (13,8 s, un bip toutes les 1,2 s) et le tic d'horloge (11,7 s) jouaient en entier, car le moteur pose un son jusqu'à la fin du fichier ; fond à −11,8 dB sous la voix.
v2 : un seul bip (`son/en_ep76_recirc/alerte_1coup.wav`), un seul tic par cran (`tic_1coup.wav`), souffle de 3 s (`souffle_3s.wav`). −14,2 LUFS, crête −3,8 dBTP, 0 bloquant ; fond à −15 dB sous la voix pendant qu'elle parle, −16 dans les respirations ; plus aucun masquage. Restent 2 points du mix verrouillé : attaques molles du pic (80 ms) et du tap (110 ms). L'oreille de h tranche.

## Spectateur (`tools/spectateur.py`)
Premier mot à 0,0 s ; 7 mots en 2 s ; étendue 11 demi-tons ; chaque mot du script entendu. Pauses longues : 1,24 s à 5,1 s, 1,12 s à 14,2 s, 1,48 s au pic (19,8 s). Compte rendu : `spectateur/compte_rendu.md`.

## Écarts au gabarit
- Voix ×1,05 au lieu de 0,92 : la prise Kore était plus lente que celle du second frein ; ×1,05 rend son débit (≈ 2,9 mots/s).
- « Pull over. » rattaché à la phrase d'envoi pour tenir R-fin (82-88 %).
- Bruitages discrets du moteur en plus des 3 sons nets (ouverture, pic, résultat) : c'est le mix du moteur verrouillé.
- Fluidité : vue sur planches à 1 i/s seulement ; à vérifier par h en lecture continue.

## Son v3 (h 21:13Z « à l'opposé de satisfaisant »)
Mix du moteur remplacé par celui du second frein (`son_gabarit.py`, mêmes fichiers et niveaux que `essais/frein_secours/son.py`) : roulement 1621, verrou 2858 + interrupteur 2585 + coup sourd au pic, clic + moteur de volet au tap, claquement au résultat, Vastness −34 dB. −14,4 LUFS, crête −3,9 dBTP, 0 bloquant ; synchro ≤ 5 ms sur les 3 sons nets. À revoir (mesure) : clic du tap à attaque lente (210 ms, le moteur électrique qui suit), résultat surtout grave, fond proche de la voix à 14 s et 24-25 s (voix basse sur « mile » et « Pull over »). Oreille de h.
