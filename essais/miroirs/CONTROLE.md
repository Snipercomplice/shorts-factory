# Contrôle · « un seul rétro le dit » v2 (en_ep105_mirror) · 25/11/2026

Demande de h (25/11, 15:53) : « Yes, fais-en un maintenant », sur la règle « je sais → je savais, mais pas comme ça ». Le pitch a été validé (« Go production »). Sur la v1, h a répondu à 16:51 « j'aime la structure mais je suis pas convaincu, c'est encore brouillon », puis à 16:52 « faut un effet de surprise, pas juste un 321 ; même le 321 est mal fait ». La v2 (aperçu envoyé à 17:15) a reçu à 17:22 : « Bon, publie on verra ». La v1 est archivée dans `v1/` ; sa relecture séparée est dans /mnt/project-files/relectures/miroirs/RELECTURE.md (0 grave, 8 mineurs).

Film : `film.html` (28,0 s, 30 i/s, 1080×1920).
- Voix : `voix/voix_montee.wav`, prise B (Kore, Gemini TTS style vide, modèle gemini-2.5-flash-preview-tts), montée par `voix/montage.py B`. Seuls les silences sont resserrés, sans accélération.
- Son : `son.py` ; partition : `timeline.json` ; images clés : `img/`, rendues sans sous-titres.

Procédés : connu-puis-chiffre, croyance-barree, devine-dabord-mesure, gros-plan-objet-0s, partition-a-la-seconde, orange-objet-cle. Le brief est dans PROCEDES.md. Pièges évités :
- piege-sujet-deja-connu : on part de la gravure connue, puis on la retourne à 2,8 s.
- pause-sans-rien : le pari est tenu par la question affichée et par un anneau 3-2-1.

## Partition (chaque phrase, son image, et de quelle image elle naît)
| t (s) | voix | image | naît de |
|---|---|---|---|
| 0-2,6 | « Everyone's read this a thousand times. » | Le rétro droit vu par la vitre passager, au-dessus de la portière, avec la pastille RIGHT. Le reflet montre un couchant, des collines, des lampadaires qui s'éloignent et une voiture phares allumés. La gravure est sur deux lignes, soulignée en orange de « this » à « times ». | — (objet en gros plan, lumière d'objet à 0 s) |
| 2,7-4,9 | « But your other mirror doesn't say it. » | Glissé vers le rétro gauche (pastille LEFT) : même voiture, plus grosse, pas de gravure. Sur « doesn't », un cadre orange en pointillés marque la place vide. | le rétro droit (glissé continu : le lien est l'info) |
| 5,2-7,7 | « Two cars behind me. Which one is closer? » | Coupe sur les deux rétros empilés en grand : LEFT en haut, RIGHT en bas, sur la route au crépuscule. Les deux voitures arrivent sur « cars ». « WHICH CAR IS CLOSER? » s'affiche sur « Which ». | les deux rétros du plan 2 |
| 7,8-10,4 | (pas de voix) | 3 · 2 · 1 : un petit chiffre dans un anneau orange qui se vide (0,9 s chacun), entre les deux rétros. La question reste affichée, les voitures roulent et les lampadaires défilent. | le pari (R26) |
| 10,4-12,6 | « Same distance. Thirty feet. » | LA SURPRISE. La caméra monte d'un coup (de ×2,6 à ×1 en 0,45 s), avec un éclat, et passe en vue de dessus : asphalte, ma voiture, une voiture dans chaque voie voisine. Deux règles orange identiques « 30 ft » sur « Thirty ». | la question (coupe : la réponse contredit ce qu'on croyait) |
| 12,8-17,4 | « My mirror is flat. The right one bulges, and shrinks the car to less than half. » | Retour aux rétros empilés. FLAT apparaît sur « flat », CURVED en orange sur « bulges ». Sur « shrinks », la silhouette de la voiture du haut se pose en pointillés sur celle du bas. Sur « less », barres de hauteur (pointillé blanc, orange plein) et petit coup de zoom. | la vue de dessus (même voitures) |
| 18,1-22,0 | « Small looks far. So before I move right, I turn my head. » | Au volant, sans mains. Coup d'œil au rétro droit : la voiture y est minuscule. Clignotant (manette, flèche verte, relais). Je tourne la tête vers la vitre passager : la voiture remonte de l'angle mort et elle est juste là. Le rétro, toujours dans le champ, la montre loin. | les rétros (coupe : on passe de la comparaison au geste) |
| 22,6-28,0 | « Twenty years reading that line. Never noticed it's only on one side. » | Les rétros empilés. Pointillés en haut sur « Never », la gravure du bas s'allume en orange sur « only ». Zoom continu sur la gravure jusqu'à la dernière image. | la première image |

## Écarts au pitch (R16, signalés à h)
- **Pari.** « How big in the right one? » est remplacé par « Which one is closer? », suivi de « Same distance ». C'est la demande de h : une vraie surprise où la réponse contredit le spectateur. La voix a été réenregistrée.
- **Le 3-2-1.** Les chiffres géants orange sont remplacés par la question affichée et un petit anneau, comme dans le rétro dégivrage.
- **Vues de dessus.** Il n'en reste qu'une, celle de la surprise, texturée et éclairée. La seconde vue (« small looks far ») est remplacée par le coup d'œil au rétro au volant.
- **Vue conducteur.** Pas de mains (relecture : « pattes »). Le combiné, le volant et la portière passager sont dessinés, et la voiture voisine remonte de l'angle mort.
- **Distance.** « Small looks far » reste sans chiffre de distance perçue (UMTRI : la distance est surestimée, mais moins que le rapport de taille). La v2 ne dit plus « shorter than it looks ».

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : Les plans viennent de l'histoire. Gros plan du rétro droit parce que le « je sais » est la gravure. Glissé continu vers le gauche parce que le lien entre les deux est l'info. Rétros empilés en grand parce que le pari compare deux reflets. Vue de dessus pour la réponse parce que seule une vue d'en haut montre deux distances égales. Retour aux rétros pour l'explication, sur les mêmes voitures. Volant parce que le geste est un regard. Fin sur la gravure. |
| R02 | fait : comparaison_gagnants.jpg met la pince (155 k), le garage (103 k) et le rétro dégivrage (48 k) à côté de 0,5 / 8,6 / 11,2 / 22,3 s. Le reflet a une vraie lumière (couchant, lampadaires, faisceaux), la coque est peinte et le verre a de la poussière ; la vue de dessus a l'asphalte texturé, des ombres et des faisceaux. C'est plus sombre que le garage et sans main, à la différence du dégivrage. verdict : au niveau, avec cette réserve signalée à h. |
| R03 | fait : À 0,5 s, le rétro en gros plan avec la gravure lisible (52 px), au-dessus du cinquième bas. La bascule tombe à 2,8 s, la question à 6,9 s, la surprise à 10,5 s. |
| R04 | fait : L'orange est réservé au soulignement, au cadre vide, au mot CLOSER?, à l'anneau, aux règles 30 ft, à CURVED, à la barre de hauteur, à la gravure qui s'allume et aux mots clés des sous-titres. |
| R05 | fait : Sous-titres mot à mot, coupés au sens. Repères : pastilles LEFT / RIGHT, FLAT / CURVED, règles 30 ft. |
| R06 | fait : Source : FMVSS 111, 49 CFR 571.111 (eCFR, lu le 25/11). S5.2.1 : rétro conducteur « of unit magnification » (plan). S5.4 : convexe permis côté passager. S5.4.2 : gravure obligatoire sur le convexe. S5.4.3 : rayon de 889 à 1 651 mm. Optique : à 30 ft, la taille apparente dans le convexe vaut 0,26 à 0,48 de celle du plan, donc « less than half » ; le film montre 0,42. La scène 30 ft / 30 ft est construite (illustration). La légende borne la règle aux États-Unis et au Canada (CMVSS 111) et dit qu'en Europe les deux rétros sont souvent bombés et sans gravure (mineur 3 de la relecture). |
| R07 | fait : Aucune consigne d'envoi ni d'abonnement. |
| R08 | fait : Narratrice en « je » qui avoue. Gemini TTS style vide, sans accélération ; seuls les silences sont resserrés. |
| R09 | fait : Rétros dessinés comme les vrais (coque asymétrique, joint, verre ; gravure sur le seul convexe), combiné en mph, flèche de clignotant. Aucune température. |
| R10 | fait : Pas de mascotte ni de corps. Sons réels ou secs (relais de clignotant, clac de manette, voiture qui passe, coup de la surprise). |
| R11 | fait : tools/controle_film.py aux coupes 2,66 / 5,2 / 10,38 / 12,84 / 18,12 / 22,58 s : aucune seconde presque immobile, une image tenue 0,53 s à 19,1 s (sous R26). Les creux noirs aux coupes ont été supprimés : coupes franches (mineur 8). |
| R12 | fait : tools/ecoute_mix.py : 0 bloquant, 0 à revoir. −14,1 LUFS, crête vraie −3,0 dBTP. La surprise : souffle, coup sec, sub et note, musique coupée net puis revenue. Musique « Vastness » (Mixkit, licence gratuite commerciale) ≈ −20 dB sous la voix. Aucun média CC BY. |
| R13 | fait : La fin revient sur la gravure lue à 0 s, l'allume d'un seul côté et s'en approche jusqu'à la dernière image, avec l'aveu. |
| R14 | fait : Les six étapes, avec la seconde : 1) sujet : un objet que tout le monde regarde, plus un fait que personne n'a vu (vérifiable dans sa voiture) ; 2) moment : la gravure à 0 s ; 3) croyance : « Which one is closer? », de 6,9 à 10,4 s ; 4) preuve : « Same distance », 30 ft / 30 ft à 10,5 s ; 5) résultat : la tête tournée et la voiture juste là (21,4-22,0 s) ; 6) peau : voix « je », sous-titres, son mesuré. |
| R15 | fait : Aperçu v2 envoyé à h ; h : « Bon, publie on verra » (25/11 17:22 Bruxelles) ; publish_at à l'heure de la fusion. |
| R16 | fait : Écarts écrits ci-dessus et dans le message d'envoi de la v2. |
| R17 | fait : Le geste est le regard. Coup d'œil au rétro droit (18,0-18,6 s), clignotant (manette relevée, flèche, relais), puis la tête tourne vers la vitre passager (21,3-22,1 s) : la voiture remonte de l'angle mort jusqu'à la vitre. Pas de mains (h 24/11, « pantin = amateur » ; relecture v1 : mains lues comme des pattes). |
| R18 | fait : L'anneau du 3-2-1, puis les barres de hauteur haut / bas. |
| R19 | fait : LEFT / RIGHT, FLAT / CURVED, règles 30 ft. |
| R20 | sans objet : Rien de caché dans un objet. |
| R21 | fait : tools/contraste_pic.py sur la surprise (« Same », 10,48 s) : 0 point à revoir, mouvement ×32,5 sur la médiane. tools/attention.py : 0 bloquant. |
| R22 | fait : Couverture images/couverture.jpg : ouverture sans sous-titres, « ONLY ONE / *MIRROR* / SAYS IT ». Hors série WHAT YOUR CAR HIDES (pas de logo UH #N, mineur 2 : à trancher par h pour la suite). |
| R23 | fait : Trois prises v2 : voix/prise_B (Kore, 26,2 s), prise_C (Kore, 23,5 s), prise_D (Callirrhoe, 22,9 s), toutes sur le modèle de repli. Lecture whisper : B colle au texte (« Thirty », points), C et D lisent « 30 » et « 20 » en chiffres. Montage sur B ; les trois ont été envoyées à h, qui a dit « publie » sans en choisir une autre. |
| R24 | fait : Après le « brouillon » de h, j'ai comparé image par image avec le dégivrage ; reflet, coque, rétros empilés et vue de dessus ont été redessinés et regardés à côté des gagnants (comparaison_gagnants.jpg) avant le rendu final. verdict : au niveau, avec la réserve de R02. |
| R25 | fait : accord de h. aveugle.json donne 2/4 à la dernière passe (25/11, juge Gemini flash-lite) et varie d'une passe à l'autre ; toutes les passes v2 sont notées. Ouverture (0,5 s) : 4/4 passes. Vue de dessus (11,2 s) : 3 passes sur 4 (« trois voitures, deux derrière la blanche »). Pari (8,6 s) : compris à chaque passe (« un puzzle : laquelle des deux voitures dans les rétros est la plus proche »), mais classé « sur un écran de téléphone ». Vue conducteur (22,3 s) : la voiture voisine n'est pas vue par le juge, alors qu'elle occupe le tiers droit (après une portière ajoutée, une voiture qui remonte de l'angle mort et plus éclairée). Demandé à h dans le message d'envoi (« écris ok aveugle et j'exporte ») ; réponse de h à 17:22 : « Bon, publie on verra ». |
| R26 | fait : tools/attention.py : 0 bloquant. Le pari est tenu par la question affichée et l'anneau 3-2-1 (bip toutes les 0,9 s) sur un souffle qui monte ; le zoom continu de la fin évite l'image figée. |
