# Contrôle · Reel « jusqu'ici » (en_ep72_sinking, Reel 5 du test d'ouverture, bras N) · v3, 17/11/2026

Export contrôlé : `/mnt/project-files/videos/eau/v3/Eau_Instagram.mp4` (24,25 s, 1080×1920, 30 i/s), planche 1 i/s
`videos/eau/v3/planche.png`. v1 (23,3 s) refusée par h 17/11 21:43Z : « le montage et le design pas ouf ». Défauts reconnus de
la v1 : ouverture illisible (aplat crème, ressemblait à un tiroir), 8 s presque noires avec un interrupteur à 10 % de la
largeur, coupe-schéma (« trop de schéma », Reel 4), cartes encadrées et décors sans lien. v3 sur « oui, v3 comme proposé »
(22:29Z). Même texte, même voix (blancs rallongés : 0,9 s d'impact seul, 1,7 s avant « What actually »).

## Ce qui change
- Deux lieux, plein écran, plus de cadre : DEHORS 0-4,95 s (la berline vue de face, caméra à fleur d'eau, phares allumés sous
  l'eau, conducteur à contre-jour dans la lueur du tableau de bord, lampadaire du quai) ; DEDANS 4,95-22,3 s (la portière
  conducteur vue du siège passager, une caméra qui glisse sans coupe : trousseau au premier plan → vitre → interrupteur).
- La jauge est réelle : la ligne d'eau monte sur la carrosserie vers le bas des vitres (un trait de lumière court sur ce bord à
  « here », 4,29 s), puis l'eau monte sur la vitre sur « up here » (9-9,95 s).
- Le marteau frappe le verre dans le même cadre (11,3 s, dans le blanc avant « the glass ») : éclair, petite étoile, le verre
  fléchit et tient. Plus de coupe technique ni d'étiquette « WINDOW EDGE » ; reste « GIESBRECHT, 2016 » en haut à gauche.
- Retour en arrière 12,95-13,55 s (l'eau redescend sous le bord, l'étoile s'efface, flou, souffle inversé) : on revient à
  « maintenant », où la vitre peut encore descendre.
- Creux 13,55-19,1 s : habitacle froid, seul l'interrupteur éclaire ; il occupe ≈ 75 % de la largeur (platine) dès 16,2 s.
- Geste : le doigt appuie à 19,68 s (« down »), la vitre descend 19,74-20,65 s (bord lumineux qui glisse), l'eau passe par-dessus
  le bord à 22,0 s, après « still below it ». Pic et carton inchangés.

## Recette (R1-R5, T1-T7) et faits
- **Fait** : 61 mots, 24,25 s (24-27 s ✓), aucune consigne d'envoi, aucun interdit du § 3.
- **Fait** : résultat (vitre baissée) à 20,65 s = 85 % ; surface 22,75 s, fin 1,5 s après.
- **Fait** : faits inchangés depuis la v1, Giesbrecht 2016 (AEDR 4(1):5-9).

## Trois traits de nos gagnants
- Nuit éclairée par l'objet : **fait** (phares sous l'eau, tableau de bord, interrupteur ; le lampadaire est au loin).
- Coupe de l'intérieur de l'objet vers 7-14 s : **écart voulu**. La coupe-schéma est retirée (« trop de schéma ») ; on est
  dans l'habitacle de 4,95 à 22,3 s, l'intérieur de l'objet, sans tranche.
- Ni raton ni décor de jour avant 3 s : **fait**.

## Six questions, sur l'export
1. À 2 s, sans son : une voiture vue de face, à moitié dans l'eau la nuit, phares allumés sous l'eau. Rien ne donne la réponse. **Oui.**
2. Destinataire : rien ne le nomme. Celui à qui l'on pense : le proche qui a un marteau de secours sur ses clés (gros plan 5-7,4 s). **Non mesurable avant H+24.**
3. Avant 8 s, une deuxième raison de rester : l'eau qui monte vers le bord, puis le marteau. **Oui.**
4. Orange : seulement sur les mots clés des sous-titres. **Oui.**
5. Un changement d'état par fenêtre de 5 s : 0-5 la voiture plonge, l'eau monte ; 5-10 le marteau arraché, l'eau monte sur la
   vitre ; 10-15 le marteau frappe, le verre tient, retour en arrière ; 15-20 creux puis la vitre descend ; 20-24 l'eau entre,
   on sort. **Oui.**
6. Ce qui arrête le pouce à 0-1,5 s : impact à 0,0 s (gerbe, cadre qui tremble) et enjeu (une voiture qui coule avec quelqu'un dedans). **Oui.**

## Contraste du pic (`contraste_pic.py … surface`, `contraste.json`)
- **Fait** : luminance ×2,38 sur la médiane (repère ≥ ×1,4), mouvement ×21,2 (repère ≥ ×15), 0 point à revoir. Moins que la v1
  (×5,9 / ×68) : le film n'a plus de cadre noir et l'ouverture est éclairée, donc la médiane monte.

## Son (`ecoute_mix.py`, `ecoute.json`)
- **Fait** : −14,1 LUFS, crête vraie −2,9 dBTP, 0 écrêtage, 0 bloquant ; corrélation voix/mix 0,92 ; marteau à +10 ms de l'image,
  attaque 50 ms (déplacé dans le blanc avant « the glass » : sur le mot, l'outil mesurait 240 ms).
- À REVOIR gardés (mêmes raisons qu'en v1) : impact à 0 s (première image du fichier, aucun « avant ») ; clic sur le mot « down » ;
  gerbes Mixkit à 120-130 ms d'attaque ; fond fort à 0 s (l'impact, voulu avant le premier mot) ; contraste du marteau 7,3 dB
  (repère 8). À l'oreille de h.

## Non vérifié
- Fluidité en lecture continue (planche 1 i/s et images clés seulement) ; lecture à l'aveugle non faite ; mains gantées encore
  sommaires (cadrées au bord ou à contre-jour). **À juger par h.**
