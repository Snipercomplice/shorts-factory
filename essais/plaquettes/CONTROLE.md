# Contrôle · « Le couinement des freins » (en_ep66_brakesqueal)

Contrôle fait par Claude à la place de h (consigne de h 17/11 01:30Z, déléguée pour les 5 Reels de la nuit seulement).
Fichier contrôlé : `/mnt/project-files/videos/plaquettes/final/Plaquettes_Instagram.mp4` (28,3 s, 1080×1920, 30 i/s ; le
même fichier, sans la signature C2PA du dossier partagé, est sur `tmp/export-en_ep66_brakesqueal` pour la tournée).

## Recette (`editorial/recette.md`) et forme
- Durée 28,3 s (27-29 s) ; 78 mots (65-80). **Fait** (`voix/reperes.json` : 26,6 s de voix + 0,3 s + 1,4 s de carton).
- Six temps : situation au « you » + objet + vrai son à 0,0 s (roue qui freine, couinement) ; « …right? » à 7,8 s ; « But » +
  danger montré à 8,7 s (coupe, languette) ; autorité à 12,7 s (« Car manuals warn », page surlignée) puis raton inquiet à
  15,8 s ; « Dad's trick » à 17,7 s + résultat visible (« PADS » écrit le mardi, tampon « $150 ») ; contre-exemple « WAIT… »
  (métal sur métal, 150 → 500) ; envoi à 25,1 s + carton « IT SQUEALS? BOOK PADS. » (4 mots). Aucun interdit du § 3. **Fait.**
- **Écarts assumés** : enjeu d'argent (le freinage en arrière-plan) ; le temps fort est le contre-exemple après le geste, pas le
  résultat du geste (forme « coût qui grimpe » demandée par le brief).
- Couleurs : fond sombre, objets colorés (étrier rouge, garniture brune, languette cyan, étiquette crème, notes jaunes/roses/
  cyan, calendrier blanc, feutre vert), orange seulement sur le mot clé des sous-titres. **Fait** (planches).

## Image (images clés, planche des raccords et séquences à 10 i/s : `/mnt/project-files/videos/plaquettes/controle.png`)
1. **Premières secondes** : à 0,03 s la roue occupe ≈ 85 % de la largeur, l'étrier rouge est en haut à droite, les branches
   tournent floues et ralentissent ; ondes blanches du couinement sur l'étrier ; étiquette « $150 » qui tombe à 3,3 s. **Fait.**
2. **Radio (4,6-8,5 s)** : la patte turquoise attrape le bouton (5,0 s) et le tourne, VOL 8 → 30, notes de couleur ; les ondes
   du couinement restent en bas à gauche ; « IT CAN WAIT? » à 7,0 s, coche verte sur « right? ». **Fait.**
3. **Coupe (8,5-12,55 s)** : deux plaquettes serrent le disque qui défile ; « PAD » ; « METAL TAB » (languette cyan) à 9,3 s ;
   la garniture s'use 150 → 34 px (10,0-11,85 s), la languette touche le disque : étincelles + ondes à 11,85 s. Épaisseurs non
   chiffrées (aucune source primaire lue pour des millimètres ; étiquette « mm » retirée). **Fait.**
4. **Manuel (12,55-15,55 s)** : texte exact Kia, sans marque ni logo ; surligneur « Continuing to drive with worn brake pads »
   (sur « driving on worn pads »), puis « can damage the braking system ». Texte en 35-44 px : petit au téléphone (la lecture
   à l'aveugle le dit) ; le sous-titre porte le sens. **Gardé.**
5. **Raton (15,55-17,5 s)** : il sursaute, sourcils de l'inquiétude, bouche ronde, goutte de sueur ; ondes qui montent du bas. **Fait.**
6. **Calendrier (17,5-20,5 s)** : « SQUEAL » rouge le lundi (18,5 s) ; la patte de papa (manche à carreaux) écrit « PADS » au
   feutre vert le mardi et l'entoure (19,5-20,15 s, vu à 10 i/s : lettres révélées une à une) ; tampon « ✓ $150 » à 20,28 s. **Fait.**
7. **Contre-exemple (20,5-24,75 s)** : « WAIT… », la garniture disparaît (20,66-21,25 s), « METAL ON METAL », étincelles,
   disque qui rougit et se raye ; « + ROTORS » ; l'étiquette vire au rouge, tremble et grimpe 150 → 500 (21,8-24,25 s), « $500 »
   sur « five hundred ». **Fait.**
8. **Fin** : coupe nette sur la roue calme, étiquette verte « $150 » cochée ; carton à 25,1 s. **Fait.**
9. **Raccords** : sept coupes franches, chacune sur la phrase qui nomme le nouvel objet ; l'étrier rouge et l'étiquette relient
   roue, coupe et fin ; retour à 150 $ au dernier plan motivé par la coche (le geste de papa). **Fait.**
10. **Zone sûre** : sous-titres à y = 1500, étiquettes entre y = 300 et 1340, carton à y = 330. L'étiquette de prix chevauche le
    haut du disque dans la coupe (lisible, voulu). **Fait.** Détecteur d'image figée (0,6 s) : aucune. **Fait.**
11. **Lecture continue** : non lue en temps réel dans le cloud ; fluidité perçue **non vérifiée** (à h).

## Lecture à l'aveugle (`lecture_aveugle.json`, Gemini, planche 1 i/s AVEC sous-titres, SANS son)
8/10 lisible au téléphone ; histoire, mécanisme (languette voulue), geste et chiffres compris (« $150… up to nearly $500 ») ;
partage : « to drivers who turn up the radio ». Défaut cité : texte de la page du manuel petit (point 4).

## Son (`tools/ecoute_mix.py` sur l'export, `ecoute.json`, carte `/mnt/project-files/videos/plaquettes/carte.png`)
−14,1 LUFS, crête vraie −2,3 dBTP après AAC, 0 écrêtage ; voix recalée à 0,301 s ; musique −18,6 dB sous la voix.
**0 bloquant, 16 À REVOIR, chacun traité :**
- **squeal0 « aucun son sur l'image », « choc mou »** : faux positif de bord connu (pas de fenêtre avant 0 s) ; mesuré sur
  l'export : −22 dBFS dès les 5 premières ms, pic à 0,1 s ; le couinement tenu n'a pas d'attaque franche par nature, le
  raclement de métal (Mixkit 809) en donne une.
- **touch +7,0 dB, gone +6,6 dB, p500 +7,1 dB de contraste** (seuil 8) : chacun tombe pendant la voix (« gone », « grinding »,
  « hundred ») ; éclats aigus ajoutés (raclement passé au-dessus de 400-600 Hz, clic métallique) ; les monter masquerait les
  mots. Gardés.
- **gone / p500 ≈ 50 % sous 300 Hz, p500 attaque 240 ms** : la meuleuse et le sac de pièces ont du grave ; éclat 1-5 kHz posé
  dessus (clic métallique, poignée de pièces à attaque de 40 ms). Gardés.
- **gone « collé au plafond »** : le grincement est un son tenu (facteur de crête 8,7 dB normal pour une meuleuse), pas un choc.
- **cran400 −48 ms** : poignée de pièces dans la suite rapide 22,5-23,6 s, l'attaque détectée est la queue de la précédente ;
  les autres crans +18/+10 ms.
- **fond à moins de 6 dB de la voix à 1, 12, 17, 20, 23, 24 s ; fond moyen −11,5 dB (cible −20)** : ce sont le couinement
  (le sujet), la languette, le raton, le tampon et le grincement, baissés de 14 dB sous la voix ; à 23-24 s, grincement −5 dB
  et pièces −11,6 dB par rapport à la voix sur « up to five hundred ». Musique seule : −18,6 dB. Gardés : ce sont des sons qui
  racontent ; **risque de masquer « $500 »** noté pour h.
- Silence 24,77-24,92 s (coupe du grincement) : passe (aucun point).
Synchro mesurée : languette 0 ms, tampon +10 ms, acier sur acier 0 ms, crans +18 ms, « $500 » +10 ms.
**Ce que l'outil ne sait pas** : le couinement est un vrai frein de train (Mixkit 1629) filtré 1,3-7 kHz ; une écoute Gemini à
l'aveugle de l'extrait seul y a entendu « une bouilloire qui siffle », et son identification des autres extraits était fausse
(un sac de pièces pris pour un frein) : indice faible. Avec l'image, le couinement se lit probablement ; **à l'oreille de h**.

## Faits (sources primaires lues le 17/11/2026)
- Kia, manuel (ownersmanual.kia.com/full_webhelp/MQ4A/2025/en_US/topics/t00360.html) : « When your brake pads are worn and new
  pads are required, you will hear a high-pitched warning sound… whenever you press the brake pedal » ; CAUTION « Continuing to
  drive with worn brake pads can damage the braking system and result in costly brake repairs ». Le film dit « Car manuals warn:
  driving on worn pads can damage the braking system » et montre ce texte. **Fait.**
- Mazda CX-5, manuel (« Brake Pad Wear Indicator ») : « the built-in wear indicators contact the disc plates. This causes a
  screeching noise to warn that the pads should be replaced ». Le film dit « a metal tab, built to scrape the disc when your pads
  are almost gone ». **Fait.** (Mazda précise qu'un couinement par temps humide n'est pas une panne : le film parle du couinement
  au freinage qui revient.)
- AAA, « How Much to Replace Brake Pads » : plaquettes 150-350 $ par essieu ; plaquettes + disques 250-500 $ par essieu ;
  « Worn pads can score the metal discs ». Le film dit « as little as a hundred fifty bucks » (bas de la fourchette plaquettes)
  et « up to five hundred » (haut de la fourchette plaquettes + disques) ; la légende donne les deux fourchettes. **Fait.**
- Aucun délai entre couinement et grincement n'est affirmé. **Fait.**

## Droits
Dessin Canvas maison ; voix Gemini TTS Kore ; musique « Vastness » Mixkit ; bruitages Mixkit réels (Mixkit Sound Effects Free
License, sans crédit), provenance dans `episodes/en_ep66_brakesqueal/sons.json` (dont 7 sons déjà pris pour en_ep65). Aucune
marque ni logo (la page de manuel ne nomme pas Kia ; la voix dit « car manuals »). **Fait.**

## Limites dites franchement
- Le couinement vient d'un train : c'est le maillon le plus incertain (voir Son).
- L'enjeu est l'argent ; nos trois succès avaient un enjeu de corps ou de panne. C'est la variable que ce Reel teste.
- Le résultat du geste (étiquette qui reste à 150 $) est moins spectaculaire qu'un moteur qui démarre.
