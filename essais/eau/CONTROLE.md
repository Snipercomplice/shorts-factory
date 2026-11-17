# Contrôle · Reel « jusqu'ici » (en_ep72_sinking, Reel 5 du test d'ouverture, bras N) · v1, 17/11/2026

Export contrôlé : `/mnt/project-files/videos/eau/v1/Eau_Instagram.mp4` (23,3 s, 1080×1920, 30 i/s). Pitch v2 accepté par h
(17/11 21:06Z, « oui ») : `editorial/selection/2026-11-17_voiture_eau.md`. Statut de chaque point : **fait** (comment) ou
**non vérifié** (pourquoi).

## Recette (R1-R5, T1-T7) et faits
- **Fait** : 61 mots (55-72 ✓), aucune consigne d'envoi (voix, carton, légende à écrire sans), aucun interdit du § 3.
- **Écart** : 23,3 s au lieu de 24-27 s. La voix tient en 21,2 s avec des blancs déjà allongés (0,8-1,4 s) ; l'allonger encore
  ralentirait le film. Gardé, dit à h.
- **Écart T4** (déjà ouvert sur le Reel 4, à trancher par h) : résultat (la surface) à 21,8 s = 94 % ; fin 1,5 s après ✓.
- **Fait** : faits revérifiés à la source primaire, Giesbrecht 2016 (AEDR 4(1):5-9) : verre « difficult or impossible to break »
  une fois l'eau contre la vitre ; vitres électriques qui marchent « probably 15-60 seconds » ; flottaison jusqu'à ce que l'eau
  pousse contre la vitre, « survival during this phase simply involves opening the window and exiting ». Étiquette
  « GIESBRECHT, 2016 » dans la coupe.
- **Fait** : temps de la recette dans l'export : énigme/enjeu 0-4,4 s ; croyance en « je » 5,3-7,5 s (le marteau) ; « But »
  + coupe 8,3-12,9 s ; creux 12,9-17,6 s ; geste 18,6-21,2 s ; pic 21,8 s ; carton 22,1 s.

## Trois traits de nos gagnants
- Nuit éclairée par l'objet : **fait**, toute la lumière vient de la voiture (lueur verte des phares sous l'eau, tableau de bord,
  rétroéclairage de l'interrupteur), puis le lampadaire du quai au pic seulement.
- Coupe de l'intérieur de l'objet vers 7-14 s : **fait**, portière tranchée de 8,25 à 12,9 s.
- Ni raton ni décor de jour avant 3 s : **fait**, aucun raton.

## Six questions (film-canvas, point 10), sur l'export
1. Sans le son, à 2 s : une portière crème à moitié dans l'eau noire, la nuit, l'eau qui monte vers le bas de la vitre. On
   sait de quoi on parle ; rien ne donne la réponse (aucun interrupteur, aucun marteau avant 5 s). **Oui.**
2. Destinataire sans consigne : rien ne nomme ni n'appelle à envoyer. Celui à qui l'on pense : le proche qui a un marteau de
   secours sur son trousseau (il apparaît à 5,3 s, gros plan). **Oui, non mesurable avant H+24.**
3. Avant 8 s, une deuxième raison de rester : le marteau (la réponse qu'il croit connaître) à 5,3 s, et la jauge qui monte. **Oui.**
4. Orange : seulement sur les mots clés des sous-titres (here, hammer, barely breaks, switch, window down). L'ambre de
   l'interrupteur est une lumière d'objet, pas l'orange de marque. **Oui.**
5. Changement d'état par fenêtre de 5 s (son coupé) : 0-5 « l'eau monte, le doigt tape » ; 5-10 « le marteau est arraché,
   l'eau dépasse le bord » ; 10-15 « le verre fléchit, le marteau frappe, le verre tient » ; 15-20 creux voulu (la lumière
   vacille, T5 l'admet) puis « la vitre descend » ; 20-23 « l'eau entre, on sort ». **Oui.**
6. Ce qui arrête le pouce entre 0 et 1,5 s : rupture (impact dans l'eau, son net à 0,0 s, gerbe d'eau, cadre qui tremble) et
   enjeu (voiture dans l'eau). **Oui.**

## Contraste du pic (`tools/contraste_pic.py … 21.8`, `contraste.json`)
- **Fait** : luminance ×5,90 sur la médiane (repère ≥ ×1,4 ; pince ×1,66), mouvement ×67,7 (repère ≥ ×15 ; pince ×36),
  saturation ×2,63. Son +3,5 dB sur la médiane, LRA 3,5 LU (information, la sonie ne sépare pas). 0 point à revoir.
- Creux 12,9-17,6 s : plan presque immobile, image passée au bleu nuit (multiplication), seule lumière l'interrupteur ; son
  étouffé (ambiance « sous l'eau » passe-bas 420 Hz), musique retirée, voix −3 dB. Pic : seul plein écran du film (les plans
  1-5 sont dans un cadre resserré), froid → chaud, sombre → clair, immobile → gerbe, musique pleine.

## Son (`tools/ecoute_mix.py`, `ecoute.json`, carte lue)
- **Fait** : −14,1 LUFS, crête vraie −2,9 dBTP, 0 écrêtage, 0 bloquant. Voix contre fond −12,8 dB pendant qu'elle parle ;
  musique −28 dB sous la voix et −21 dB dans les respirations (cible h ≈ −20).
- Carte : creux visible de 13 à 18 s (niveau téléphone vers −40 dBFS entre les phrases) ; marteau (11,28 s) trait vertical net,
  attaque 10 ms, recalé +10 ms ; clic (18,96 s) à 0 ms ; eau qui entre (20,95 s) à 0 ms ; surface (21,8 s) à 0 ms, saut de −40
  à −12 dBFS.
- À REVOIR gardés, avec la raison :
  - « splash 0,00 s : aucune attaque détectée / mou / contraste 5,4 dB » : le choc démarre à la première image du fichier,
    l'outil n'a pas de « avant » pour mesurer une attaque ; il porte 89 % de son énergie au téléphone.
  - « press : 59 % sous 300 Hz, contraste 6,4 dB » : le clic tombe sur le mot « down » de la voix ; l'énergie grave mesurée est
    celle de la voix, pas du clic (aigu, passe-haut 900 Hz). Le monter davantage faisait dépasser la crête vraie.
  - « surface : attaque 130 ms » : la gerbe Mixkit monte en 130 ms ; un claquement maison de 1 ms d'attaque est posé dessus.
  - « à 0 s le fond à moins de 6 dB de la voix » : c'est l'impact dans l'eau, voulu avant le premier mot (0,7 s).
- Ce que l'outil ne sait pas : si les sons d'eau sont beaux et justes, si la gerbe paraît réelle, si la musique va avec le
  soulagement. **À l'oreille de h.**

## Image, raccords, fluidité
- **Fait** : planches 1 i/s de l'export et 5 i/s autour du geste (18,8-22,2 s) lues ; première version de la vitre qui
  descend illisible (trait faible) corrigée : verre teinté, reflet, bord lumineux qui descend ; l'eau qui passait par-dessus
  le bord pendant « while the water's still below it » (contresens) déplacée après la phrase (20,95 s).
- Raccords : A (dehors) → B (dedans) coupe franche voulue, repère commun = la lueur ambre du tableau de bord ; C (coupe) →
  D (contre-porte) même lumière ambre à droite ; D → E même cadre (raccord dans l'axe) ; E → F coupe franche sur la gerbe.
- **Non vérifié** : la fluidité en lecture continue (pas de lecteur ici) ; lecture à l'aveugle Gemini non faite (économie de
  quota) : **à vérifier par h**.

## Limites connues, dites à h
- La coupe (8,25-12,9 s) reste un dessin technique, même si elle est en matières et courte ; h a jugé « trop de schéma » le Reel 4.
- La vitre qui s'ouvre se lit au bord lumineux qui descend ; la vue de l'habitacle reste très sombre (choix du creux).
- 23,3 s, sous la fourchette 24-27 s de la recette.
