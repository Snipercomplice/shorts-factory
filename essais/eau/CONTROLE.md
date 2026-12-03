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

## v4 de l'image (3/12/2026), pendant l'analyse des films prêts demandée par h
- Cause : de 13 à 22 s, la portière, la vitre et la main gantée se perdaient dans le noir au format téléphone ; seul l'interrupteur se lisait.
- Changé dans `film.html` : le voile froid est deux fois plus clair (multiplication par 118/150/196 au lieu de 66/92/132), il retombe à 0,25 au lieu de 0,45 quand la main arrive (19,1 s), la lueur du tableau de bord reste à 0,62 au lieu de 0,35, le gant passe du noir au gris (`GL`, `GL2`, `GRIP`). Planche avant/après regardée par Claude : la vitre, la ligne d'eau dehors et la main qui appuie se lisent ; 13 à 15 s reste le moment le plus sombre (creux voulu).
- Inchangé : texte, voix, tous les instants (`timeline.json` identique après rendu complet, 24,25 s). La piste son de l'export v3 (`videos/eau/v3/Eau_Instagram.mp4`, dans les fichiers de l'autre projet) reste donc valable ; elle n'est pas joignable depuis le projet où cette v4 a été faite, et `son.py` n'y tourne pas (packs de `/mnt/project-files/son/` absents).
- Faits relus le 3/12 dans Giesbrecht G., « The evidence base for a new "Vehicle in Water" emergency dispatch protocol », Annals of Emergency Dispatch & Response, 2016;4(1):5-9 (copie PDF hébergée par jgllaw.com, lue par un outil de lecture de pages, citations courtes) :
  - « the glass barely breaks » : « During the Sinking Phase when water is exerting more force on the outside of the window […] it is difficult or impossible to break the window » (section « Breaking of windows », résultats non publiés d'Operation ALIVE) ;
  - « Put the window down now » : « electric windows will work for a limited time (probably 15-60 seconds) after impact with water » (estimation de l'auteur, pas une mesure) ; phase de flottaison « about one to two minutes » ;
  - l'article recommande aussi un marteau de secours ou un pointeau à ressort pour casser la vitre AVANT que l'eau ne la plaque : le film ne dit pas que le marteau est inutile, il dit qu'il ne suffit plus une fois l'eau « up here ». À garder tel quel dans la légende.
- Manque avant toute sortie : la piste son (fichier de l'export v3), le tableau des règles R01-R26 (le film date d'avant le verrou), une couverture (`episodes/en_ep72_sinking/images/` n'existe pas), un `publication.json`, puis le film montré à h avec son pronostic et une heure.
- **État au 3/12 : en attente de la réponse de h au classement des films prêts ; rien de programmé.**
