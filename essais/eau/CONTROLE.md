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
- 3/12 10:02 Bruxelles, h, après l'image seule de la v4 : « Oui ok celui la est bien « eau » mais on reste trop académique trop carré trop IA […] les gens veulent pas être instruit […] ils veulent surtout se sentir happé et concerné ». Suite donnée : l'étiquette « GIESBRECHT, 2016 / Annals of Emergency Dispatch & Response » est retirée de l'image (la source passe dans la légende, `publication.json`) ; instants inchangés (`cmp` de la timeline).
- Ajoutés le 3/12 : `episodes/en_ep72_sinking/publication.json` (légende, source, couverture), `episodes/en_ep72_sinking/images/couverture.jpg` (« CAR IN WATER. / WHAT FIRST? », image du film à 1,0 s), `comparaison_gagnants.jpg`.
- **État au 3/12 10:30 : sujet et image acceptés par h ; il manque la bande-son (fichier de l'export v3, demandé à h), puis le film complet montré à h, son pronostic et une heure. Rien de programmé.**

## Règles du film (`editorial/regles_film.json`), relues le 3/12 sur la v4
Le film date du 17/11, avant le verrou du 22/11 : tableau rempli après coup, sur le rendu v4 (image seule). Les lignes qui dépendent du son restent ouvertes tant que la bande-son n'est pas là.

| Règle | Constat |
|---|---|
| R01 | fait : trois lieux tirés de cette histoire. Dehors, la berline de face à fleur d'eau : l'accident se comprend de là. Dedans, la portière vue du siège : c'est là que se prend la décision. La surface, plein écran : la sortie. |
| R02 | fait : `comparaison_gagnants.jpg` met la pince (158 k), le garage (103 k) et le rétro dégivrage (60 k) à côté de 1,0 / 4,3 / 11,35 / 17,0 / 19,9 / 22,9 s. L'ouverture (phares sous l'eau, conducteur à contre-jour) et le marteau tiennent à côté d'eux. Réserve : de 13 à 22 s l'habitacle reste plus sombre que les trois gagnants, malgré l'éclaircissement de la v4 ; h a vu ce passage et a dit « celui la est bien ». verdict : au niveau, avec cette réserve. |
| R03 | fait : à 0,5 s, une voiture dans l'eau, phares allumés sous la surface, au centre du cadre et hors du cinquième bas. « You've got until it gets up to here » ouvre la question : que se passe-t-il quand l'eau arrive là ? |
| R04 | fait : orange sur quatre mots clés et sur la lueur de l'interrupteur ; fond de nuit. |
| R05 | fait : le sous-titre seul ; l'étiquette de source est retirée le 3/12. Carton de fin : deux lignes. |
| R06 | fait : Giesbrecht 2016 (AEDR 4(1):5-9) relu le 3/12, citations dans la section v4 ci-dessus et dans `publication.json`. |
| R07 | fait : aucune consigne d'envoi ni d'abonnement. |
| R08 | fait : narratrice en « je » (« I kept a little hammer on my keys for this »), voix Kore du 17/11. Même prise le 3/12 (`voix/voix.mp3`, montage rejoué : repères identiques). |
| R09 | fait : interrupteur de lève-vitre dessiné avec son pictogramme de vitre ; aucune température. |
| R10 | fait : ni mascotte ni bruitage enfantin ; marteau, vitre et interrupteur en gros plan. |
| R11 | fait : planches à 10 i/s regardées le 3/12 autour de la coupe dehors/dedans (4,95 s), du coup de marteau (11,3 s), de l'appui et de la vitre qui descend (19,7 à 20,65 s), de l'eau qui entre et de la surface (22 à 23 s). `tools/oeil.py` sur l'image seule : 3,7 à-coups et 15,2 sauts de regard pour 10 s (repère 1 et 4) : dépassement dû aux sous-titres mot à mot et aux bulles ; non corrigé. Film non vu en continu par Claude. |
| R12 | fait : bande-son refaite le 3/12 sur la v4. La banque Mixkit de l'autre projet est injoignable d'ici (réseau fermé, Mac non accessible) : `son.py` prend alors les sons de secours de `sons_synth.py`, faits en numpy comme pour les câbles (eau, bulles, gerbes, marteau sur le verre, clés, clic, moteur de vitre, nappe de deux accords) ; aucun enregistrement, aucun crédit. La respiration et l'inspiration de la v3 ne sont pas refaites. Voix du 17/11 inchangée. `tools/ecoute_mix.py` sur l'export : −14,0 LUFS, crête vraie −4,4 dBTP, 0 écrêtage, 0 bloquant, 9 points à revoir (10 sur la v3) ; marteau, appui et surface calés à l'image ; fond à −12,6 dB sous la voix (−13,2 sur la v3). Non entendu par Claude ; h l'entend sur le film publié. |
| R13 | fait : la fin crève la surface en plein écran, plus claire que tout le reste du film, sur le geste du film (la vitre baissée). Mesure du pic refaite avec le son en R21. |
| R14 | fait : étapes de la recette révisée le 28/11, sur un film écrit avant elle. 1) sujet : situation rare, enjeu maximal (la vie), geste possible dans toute voiture. 2) moment : la voiture touche l'eau à 0 s ; raison de rester à 4,3 s (« until it gets up to here ») ; contre-pied à 9-11 s (le marteau), après le repère des 5 s. 3) croyance : « I kept a little hammer on my keys for this », un pari que le spectateur ferait aussi. 4) preuve : le marteau frappe, le verre tient (11,3 s, 47 % : relance dans la fenêtre). 5) geste : l'interrupteur (19,7 s), vitre baissée à 20,65 s (85 %), surface à 22,75 s, fin 1,5 s après. 6) peau : nuit éclairée par les phares et l'interrupteur, une coupe, aucun schéma. |
| R15 | fait : feu vert de h le 3/12 à 15:38 Bruxelles (« ok publie l'eau en corrigeant quelques trucs »), puis à 15:40, en réponse à la carte de l'heure et à l'annonce « je te montre le film complet avant l'heure choisie » : « touyt de suite ». h a vu l'image seule de la v4 à 10:02 (« celui la est bien ») ; il n'a pas entendu la bande-son refaite avant la sortie, c'est dit dans le message de sortie. |
| R16 | fait : pitch `editorial/selection/2026-11-17_voiture_eau.md` (sujet accepté le 17/11 20:23Z, v2 21:06Z) ; écart accepté par h le 17/11 22:29Z (« oui, v3 comme proposé ») : l'ouverture se fait dehors, de face, et plus sur le doigt qui tape la vitre. |
| R17 | fait : le marteau qui frappe (11,3 s) et le doigt sur l'interrupteur (19,7 s) en gros plan. |
| R18 | fait : la ligne d'eau sert de jauge : elle monte sur la carrosserie (0 à 4,9 s), puis sur la vitre (9 à 9,95 s), et le film se joue contre elle. |
| R19 | sans objet : aucune pièce à nommer ; l'interrupteur porte son pictogramme. |
| R20 | sans objet : la coupe technique de la v1 a été retirée le 17/11 à la demande de h (« trop de schéma ») ; le film reste dans la scène. |
| R21 | fait : `tools/contraste_pic.py` sur l'export v4, pic à 22,75 s : luminance ×1,97 sur la médiane (×2,38 sur la v3, le film est plus clair partout), mouvement ×19,4, 0 point à revoir ; son au pic +0,4 dB sur la médiane (information, sans seuil). `tools/spectateur.py` non relancé (pas de clé Gemini dans ce fil). |
| R22 | fait : couverture du 3/12 (`episodes/en_ep72_sinking/images/couverture.jpg`). Pas de repère de série : le film précède l'essai de la série. |
| R23 | sans objet : voix du 17/11, avant la règle des trois prises ; pas de clé Gemini dans ce fil pour d'autres prises. h jugera la voix à l'oreille sur le film complet. |
| R24 | sans objet : décors du 17/11, antérieurs à la règle ; comparaison aux gagnants faite en R02 sur la v4. |
| R25 | fait : accord de h le 3/12 à 10:02 Bruxelles, sur l'image seule de la v4 : « Oui ok celui la est bien « eau » ». Juge aveugle (`tools/lisibilite_aveugle.py`) non lancé : pas de clé Gemini dans ce fil. |
| R26 | fait : `tools/attention.py` sur l'image v4 et le mix : 0 bloquant. Le passage 17,9-19,3 s (1,4 s sans voix ni son net une fois la respiration retirée) est rempli par des bulles qui enflent avant le geste. |

Procédés : gros-plan-objet-0s, relance-mi-film.
