# Contrôle · ta voiture a une boîte noire (en_ep91_blackbox) · 20/11/2026

Export contrôlé : `/mnt/project-files/videos/boite_noire/BoiteNoire_Instagram.mp4` (1080×1920, 30 i/s, 29,7 s). Reel « chef »
demandé par h (20/11 18:03Z : « LE REEL […] avec toi en chef ») : sujet, script, montage et son choisis par Claude ; pitch
`editorial/selection/2026-11-20_boite_noire.md`. **État au 20/11 21:30 Bruxelles : en ligne sur Instagram depuis 21:20 (statut.json : publié 20:20Z, tournée GitHub), programmé pour 21:30 sur le choix de h
(carte « Ce soir 21:30 », 19:11Z) ; pronostic de h : « potentiel énorme », sans tranche chiffrée.**
Chaîne : `episodes/en_ep91_blackbox/script.json` → voix (1 requête Gemini TTS, Kore, lecture propre en 33,0 s) →
`voix/montage.py` (17 segments, tempo 1,05, 0,28 s de silence en tête pour laisser le choc seul) → `reperes.js` → `film.html`
(rendu_html.mjs, timeline.json) → `son.py` → `tools/export.sh`.
Couverture : `episodes/en_ep91_blackbox/images/couverture.jpg` (« YOUR CAR HAS A / BLACK BOX », image muette à 8,35 s).

## Voix
- 81 mots, voix 28,9 s, film 29,7 s. Kore a lu le script mot pour mot (faster-whisper small.en, vérifié par `montage.py` ;
  il entend « A cop » sur la prise entière et « The cop » sur l'extrait seul : le sous-titre suit le script, à l'oreille de h).
- **Porte des 2 s (moteur à scripts) : PASSE** (« compris à ~1,09 s » sur le texte ; sur l'audio monté, « You just
  rear-ended someone. » finit à 1,5 s, après le choc entendu seul à 0,10 s).
- Fait qui étonne dit à 8,1 s (« Its black box saved the five seconds ») ; relances : « But your car already answered »
  (6,2 s), « So who gets to read that? » (18,0 s), « And it works both ways » (24,1 s).

## Contrôle d'assemblage (h 20/11 13:31Z ; 4e Reel de la série de 8 s'il sort)
1. **À 0,3 s, à la place du spectateur** : vu du siège, le sac gonflable vient de partir dans le volant, les deux mains sont
   sur la jante, le capot est plié, les feux de la voiture touchée remplissent le pare-brise. Problème en cours ; la décision
   (que répondre ?) s'ouvre à 1,9 s avec le policier. **Limite** : la main ne fait pas un geste, elle subit le choc.
2. **Une scène, pas des couches** : 2 décors (habitacle vu du siège ; la boîte entre les sièges et son enregistrement).
   Au plus 2 éléments de texte à la fois : sous-titre + enregistrement (une interface, libellés du règlement), ou sous-titre +
   étiquette de la loi. Aucun plan hors de la situation avant 5 s (la boîte arrive à 7,7 s). **Limite** : l'enregistrement
   porte 4 libellés, 4 valeurs et un axe ; une seule valeur est allumée à la fois.
3. **Balayage H+1 ≤ 24 %** et **audition ≥ 1 000 comptes à H+3** : à lire après une sortie.

## Six questions (film-canvas, point 10)
1. **Sans le son, à 2 s** : un choc par l'arrière vu du volant, un sac gonflable, des gyrophares dans le rétroviseur.
2. **Destinataire, sans consigne** : aucun envoi dit. Le film vise « regarde ça » : ta voiture a gardé tes 5 dernières
   secondes. Non vérifiable avant sortie (voir « Non vérifié »).
3. **Questions en chaîne** :
   | s | phrase | question ouverte | à l'image |
   |---|---|---|---|
   | 0-1,5 | (choc) You just rear-ended someone. | que s'est-il passé ? | choc, sac gonflable, capot plié, vapeur |
   | 1,9-3,7 | The cop asks how fast you were going. | que répondre ? | gyrophares, silhouette à chapeau, lampe dans les yeux |
   | 4,3-5,7 | You say thirty. Anyone would. | ça passe ? | le compteur : aiguille en pointillés sur 30 |
   | 6,2-7,5 | But your car already answered. | comment ça ? | creux, puis plongée blanche |
   | 8,1-13,8 | Its black box saved the five seconds before the crash: speed, gas, brake, seatbelt. | qu'a-t-elle gardé sur moi ? | le module entre les sièges ; l'enregistrement monte, le curseur écrit onze mesures ; une ligne s'allume par mot |
   | 14,4-17,5 | Forty-seven. No brake until the last half second. | qui peut lire ça ? | 47 [76] en orange ; neuf cases OFF, puis ON à −0,5 s |
   | 18,0-19,2 | So who gets to read that? | (dite) | retour à l'habitacle : la lampe sur la prise de diagnostic, une fiche s'approche |
   | 19,7-23,3 | By U.S. law, that data is yours. Police need your consent or a court order. | donc elle ne sert que contre moi ? | étiquette de la loi ; la main couvre la prise, la fiche recule ; 30 et 47 sur le compteur |
   | 24,1-26,5 | And it works both ways. It can prove you braked. | et la mienne ? | l'enregistrement se retourne : frein ON dès −2,5 s, la vitesse tombe |
   | 27,0-28,9 | Five seconds. What would yours say? | (ouverte) | l'enregistrement vide, « ? », le curseur repart vers 0 : boucle sur le choc |
   Plus long passage sans question nouvelle : 5,7 s (la liste des quatre données).
4. **Couleur** : orange sur les mots clés, l'aiguille enregistrée (47), la vitesse et la ligne du frein quand elles accusent.
5. **Changement d'état** (fenêtres de 5 s) : 0-5 le sac **part** et **retombe**, les gyrophares **arrivent**, la lampe
   **éblouit**, l'aiguille 30 **se pose** ; 5-10 creux, **plongée**, l'enregistrement **monte**, le curseur **écrit** ; 10-15
   quatre lignes **s'allument**, 47 **vire à l'orange** ; 15-20 le frein **passe à ON**, retour, la fiche **s'approche** ;
   20-25 la main **couvre** la prise, l'enregistrement **se retourne** ; 25-30 six cases **se remplissent**, tout **se vide**,
   le curseur **repart**.
6. **Ce qui arrête le pouce entre 0 et 1,5 s** : des feux stop qui foncent, un éclair blanc, un sac gonflable.
   **Faiblesse mesurée** : image sombre à 0 s (luminance 35, film 47 ; buée 61), objet à 19 % de l'image (buée 38 %).

## Image et raccords
- Planches (`spectateur/planche_0-3s.jpg`, `planche_film.jpg`) relues : 3 coupes (7,7 s, 17,8 s, 23,9 s).
- Pic (`contraste_pic.py` à C, la plongée) : luminance ×3,92, mouvement ×18,4 sur la médiane : 0 point.
- **Mouvement faible** (spectateur.py, par seconde) : 19-23 s (≈ 2,2 : la scène de la loi) et 28-30 s (≈ 2).
- Le module et sa place entre les sièges sont un **schéma de principe** (boîtier d'aluminium, pattes vissées, connecteur
  jaune) : aucune image de constructeur relevée, contrairement à la règle du voyant réel (h 16:43Z) ; à dire à h.
- L'enregistrement n'est pas la copie d'un rapport réel : ses libellés sont les noms des données de 49 CFR 563.7
  (« Speed, vehicle indicated », « Accelerator pedal, % full », « Service brake », « Safety belt status, driver »), onze mesures
  de −5,0 à 0 s (2 par seconde), la ceinture en une seule mesure à −1,0 s, vitesse en « MPH [km/h] ».
- Le sac gonflable sort à 47 mph : cohérent avec le choc ; le conducteur est montré indemne.

## Son (`ecoute_mix.py` sur l'export)
- 0 bloquant, 4 à revoir : le choc a une attaque mesurée de 300 ms (cible provisoire ≤ 60) ; le coup sourd de la plongée est
  à 96 % sous 300 Hz (faible au téléphone, doublé d'un claquement) ; à 0 s et à 7 s le fond est à moins de 6 dB de la voix
  (le choc avant la première phrase, la plongée après « answered. » : voulus).
- Fond sous la voix : −13,2 dB (tics et clics comptés ; la musique seule est à −19,9 dB). Synchronisation : choc −10 ms,
  plongée +6 ms, « ON » 0 ms.
- Tous les sons sont des enregistrements Mixkit (liste : `episodes/en_ep91_blackbox/sons.json`) : chocs de métal 1687 et 2980,
  verre, coup sec pour le sac gonflable, sirène de police américaine 1643 (un coup, bas), ville la nuit, vapeur (bouilloire),
  tics d'horloge pour les mesures. **Aucun n'est l'enregistrement d'un vrai accident ni d'un vrai sac gonflable.**

## Faits et droits (bloquants)
- Relus à la source le 20/11 : 49 CFR 563.7, Table I (vitesse, accélérateur, frein de −5,0 à 0 s à 2 mesures par seconde ;
  ceinture du conducteur à −1,0 s ; déclenchement à 8 km/h de variation en 150 ms) ; Driver Privacy Act of 2015 (FAST Act,
  Sec. 24302 : la donnée « is the property of the owner, or, in the case of a leased vehicle, the lessee ») ; NHTSA, Federal
  Register 2024-29862 (« 99.5 percent of model year 2021 passenger cars and other vehicles ») ; NHTSA (ni son ni vidéo).
- **Simplification dite** : la loi permet l'accès sur autorisation « a court or other judicial or administrative
  authority », par consentement, et dans trois autres cas (enquête NTSB/DOT, secours d'urgence, recherche anonymisée) ; des
  lois d'État s'y ajoutent. La voix dit « your consent or a court order » ; la légende donne les exceptions.
- « Its black box » : la voix ne dit pas « toutes les voitures » ; 99,5 % vaut pour l'année-modèle 2021 (légende).
- Non dit dans le film : l'Europe (règlement 2019/2144 non relu à la source), le passage à 20 s d'enregistrement (règle de
  2024, application à partir de septembre 2028).
- Sons Mixkit (licence Sound Effects Free, sans attribution) ; voix Gemini TTS ; dessin maison.

## Non vérifié
- Fluidité perçue, justesse de la voix, force du choc : à l'oreille de h.
- « Les gens connaissent » : confiance de Claude que la majorité ignore ce que la boîte garde et à qui c'est : 65 %.
- Le partage : hypothèse écrite dans `editorial/experiences/en_ep91_blackbox.md` (partages ≥ 2 ‰ des vues à H+24).
- Légende : format habituel (résumé du Reel). Le nouveau format (question, source, mots de recherche) attend h.
