# Contrôle · « le voyant bleu » (en_ep104_bluelight) · 25/11/2026

Demande de h (25/11 13:16) : « fais-en un dans la foulée », juste après la règle R26. Le pitch v1 « tes phares » a été validé (« Go production »), puis arrêté. h a écrit à 13:33 : « je te laisse le choix, ne choisis pas la simplicité parce que c'est simple ». Le pitch v2 (PITCH2.md) a été validé par le coordinateur à 13:40, sur ce choix délégué. Rien n'est programmé : un feu vert écrit avec l'heure est attendu.

Film : `film.html` (32,5 s, 30 i/s, 1080×1920).
- Voix : `voix/voix_montee.wav` (prise D, Gemini TTS style vide), montée par `voix/montage.py D`. Seuls les silences sont resserrés ; aucune accélération.
- Son : `son.py` ; partition : `timeline.json` ; images clés : `img/` (rendues sans texte).
- Version v1 archivée dans `v1/`.

Procédés : geste-de-la-semaine, enjeu-corps-panne-argent, gros-plan-objet-0s, nuit-eclairee-par-objet, devine-dabord-mesure, partition-a-la-seconde, orange-objet-cle, prompt-voix-minimal (brief : PROCEDES.md ; piège évité : pause-sans-rien, le pari est rempli par 3-2-1).

## Partition (chaque phrase, son image, et de quelle image elle naît)
| t (s) | voix | image | naît de |
|---|---|---|---|
| 0-2,5 | « Dark road, nobody coming. » | Gros plan au volant, de nuit. Combiné avec le voyant vert (croisement) allumé et le bleu (route) éteint, compteur à 45, manette au premier plan. La route défile dans le pare-brise, avec une flaque de lumière courte. Lente poussée. | — (objet éclairé à 0 s) |
| 2,9-3,9 | « Is this blue light on? » | Anneau orange autour du voyant bleu éteint. | le voyant |
| 4,3-7,5 | « Researchers watched thirty-two hundred cars on roads like this. » | Coupe sur 100 voitures vues de dessus, phares courts. Elles apparaissent rangée par rangée, avec un tic par rangée. « 3,200 cars · dark roads · nobody coming » s'affiche sur « cars ». | le « this » de la route du plan 1 |
| 8,1-9,2 | « How many had it on? » | Un voyant bleu éteint et « ? » sous la grille. | la question |
| 9,2-12,2 | (pas de voix) | 3 · 2 · 1 : un grand chiffre orange et un bip net chaque seconde (9,65 / 10,65 / 11,65), sur un souffle tenu au-dessus de 300 Hz. | le pari (R26) |
| 12,2-13,3 | « Eighteen percent. » | 18 voitures sur 100, réparties au hasard, allument leurs pleins phares ; le compteur monte de 0 à 18 %. | la grille |
| 13,65-16,4 | « Forty-five, low beams. » | Zoom dans une des 82 voitures restées en croisement : elle devient ma voiture sur la route vue de dessus, à 45 mph. La route défile, et un cerf sombre approche par le haut. | une voiture de la grille |
| 15,6-17,5 | « I see the deer at three hundred feet. » | Le cerf entre au bout de ma lumière et s'éclaire (éclat sonore) ; règle « 300 ft ». La caméra s'arrête au point où je le vois. | la flaque des phares |
| 17,9-19,3 | « Two and a half seconds to react… » | Pointillés de réaction et chrono 0.0 → 2.5 s. | ma voiture |
| 19,7-21,4 | « …I still hit it at twenty-five. » | Freinage (traces rouges, feux stop, crissement). Au contact (20,82), l'image gèle : éclair, étoile d'impact orange, cerf renversé, « 25 mph » agrandi. | les traces rouges |
| 22,1-24,6 | « Same road. One push. » | Coupe au volant. Une flèche orange montre le sens du geste, puis la manette part vers l'avant au clic (23,89). Le voyant bleu s'allume, la lumière s'allonge et montre le cerf au loin. | le choc (coupe : saut de temps) |
| 24,6-28,3 | « Now I see it at four hundred. I stop forty feet short. » | Coupe sur un écran partagé, avec le même cerf à la même hauteur. À gauche, LOW BEAMS figé au choc (25 mph). À droite, HIGH BEAMS : je le vois à 400 ft, je freine et je m'arrête à 0 mph ; « 40 ft » sur « forty ». | le geste |
| 28,9-32,5 | « I'd have sworn I was in the eighteen. » | L'écran partagé reste, avec une lente poussée ; « 18% » revient sur « eighteen ». | la grille du pari |

## Écarts au pitch (R16, à signaler à h)
- **Première phrase et image d'ouverture.** Elles sont tenues mot pour mot. L'ouverture gagne un combiné complet (compteur, compte-tours) et un volant à branches, pour plus de matière (R02).
- **Voix.** « …and still hit it at twenty-five » devient « Two and a half seconds to react… I still hit it at twenty-five ». La réaction est dite parce que sans elle on ne comprend pas qu'on touche un cerf vu à 300 ft.
- **Durée.** 32,5 s contre ≈ 22 s pour le brouillon. La voix Gemini est posée, et je ne l'accélère pas (R08). Le pari dure 3 s (3-2-1).
- **Un plan de plus.** La manette en gros plan entre le choc et l'écran partagé : le geste méritait son plan.
- **Contact.** Une étoile d'impact et le cerf renversé remplacent l'anneau orange du pitch. Au test à l'aveugle, l'anneau se lisait « système de détection ».
- **Mains.** Deux mains stylisées au volant (doigts éclairés, sans corps) ; la gauche va chercher la manette et la pousse. Sans elles, le test à l'aveugle ne voyait pas qu'on est au volant.
- **Après la relecture séparée** (/mnt/project-files/relectures/phares/RELECTURE.md, 2 graves) : voiture du héros et sa vitesse remontées au-dessus du cinquième bas (vue de dessus et écran partagé) ; manette redessinée en commodo et geste montré. Légende : 2,5 s présentée comme valeur prudente, à 1,5 s on s'arrête juste avant même en croisement. Non repris : « in the eighteen » (refaire la voix), logo UH #N (hors série).
- **Grille.** 100 voitures représentent les ≈ 3 200 observées ; elles illustrent la proportion et ne sont pas un comptage.

## Règles du film (editorial/regles_film.json)
| Règle | État |
|---|---|
| R01 | fait : Gros plan au volant parce que la question porte sur un voyant que le spectateur a devant lui. Grille vue de dessus parce que la réponse est une proportion (18 sur 100). Zoom dans une des 82 parce que ma voiture fait partie de la majorité : le lien est l'info, donc pas de coupe. Route vue de dessus parce que l'enjeu est une distance (300 ft contre l'arrêt). Coupe vers la manette parce que c'est un saut (le même trajet rejoué). Écran partagé parce qu'on compare deux issues du même instant. |
| R02 | fait : comparaison_gagnants.jpg met la pince (155 k), le garage (103 k) et le rétro (48 k) à côté de 0,5 / 21,3 / 24,3 / 28,6 s. Ouverture et manette : objets éclairés en gros plan dans un habitacle de nuit (voyants dessinés comme les vrais, compteur, volant, manette striée), au niveau de la pince et du rétro pour la lumière d'objet. Grille et route vue de dessus : plus nues que la pince et le garage (pas de matière ni de personnage), comme la forme vue de dessus de « 20 ou 30 ». verdict : au niveau, avec cette réserve signalée à h. |
| R03 | fait : À 0,5 s, deux voyants de phares au centre, le bleu éteint ; la question « Is this blue light on? » arrive à 2,9 s, et la réponse (18 %) à 12,2 s. |
| R04 | fait : Fond nuit ; l'orange est réservé à l'anneau du voyant bleu, aux chiffres 3-2-1 et 18 %, à l'étoile d'impact, au « 25 mph », à « 40 ft », à la flèche du geste et aux mots clés. |
| R05 | fait : Sous-titres plus un repère (règle 300/400 ft, chrono, vitesse) ; les étiquettes LOW / HIGH BEAMS du partage tiennent lieu de repère. |
| R06 | fait : IIHS Status Report, mars 2016 (lu le 25/11) : ≈ 3 200 véhicules isolés, 18 % en feux de route. AAA, fiche AET Headlights (mai 2015, PDF lu le 25/11) : halogène réflecteur, 300 ft en croisement et 400 ft en route ; LED 450 / 500 ft. Calcul AASHTO (2,5 s, 11,2 ft/s²) : arrêt à 359,5 ft depuis 45 mph ; contact à 24,9 mph pour un objet vu à 300 ft ; arrêt 40,5 ft avant un objet vu à 400 ft. La légende donne le lieu de l'étude, le type de phares, les hypothèses et le cas LED (55 mph). |
| R07 | fait : Aucune consigne d'envoi ni d'abonnement. La légende rappelle seulement de rebasculer en croisement quand quelqu'un arrive (sécurité, pas un appel à partager). |
| R08 | fait : Narratrice en « je » qui avoue (« I'd have sworn I was in the eighteen »). Gemini TTS style vide, aucune accélération (TEMPO 1.0) ; coupes entre phrases et silences resserrés seulement. |
| R09 | fait : Voyants de feux de croisement (vert, traits inclinés) et de route (bleu, traits horizontaux) dessinés selon les symboles ISO ; compteur en mph ; aucune température. |
| R10 | fait : Pas de mascotte ; cerf debout de trois quarts ; sons réels ou synthétiques secs (clic de manette, coup du choc), sans bruitage enfantin. |
| R11 | fait : Planches regardées autour de 3,9 s (coupe vers la grille), 13,6-14,4 s (zoom), 20,8 s (choc), 22,1 s (coupe vers la manette), 23,9 s (clic), 24,6 s (coupe vers le partage), 27,2 s (arrêt). |
| R12 | fait : tools/ecoute_mix.py : 0 bloquant, 0 à revoir. −14,1 LUFS, crête vraie −1,6 dBTP. Synchro : choc à ±0 ms, clic à −30 ms. Le choc et le clic ont un éclat 1-5 kHz que le téléphone joue (choc : 51 % de l'énergie au-dessus de 300 Hz ; clic : 98 %). Musique « Kodama Night Town » (Mixkit, licence gratuite commerciale) ≈ −20 dB sous la voix, baissée au pari, coupée au choc. Aucun média CC BY. |
| R13 | fait : La fin montre le prix du geste : même cerf, touché à 25 contre arrêt 40 ft avant, plus l'aveu. C'est plus fort que l'ouverture (une question), et sur le sujet même. |
| R14 | fait : Les six étapes, avec la seconde : 1) sujet : un geste de la semaine (nuits de novembre), réflexe faux chiffré (18 %), vérifiable ce soir ; 2) moment : voyant bleu éteint à 0 s ; 3) croyance : le pari 8,1-12,2 s ; 4) preuve : 18 % à 12,2 s, choc à 25 mph à 20,8 s ; 5) résultat : la manette (23,9 s) puis l'arrêt 40 ft avant (27,2 s) ; 6) peau : voix « je », sous-titres, son mesuré. |
| R15 | fait : Rien de programmé ; film envoyé à h avec les trois prises et le pronostic ; feu vert écrit avec l'heure attendu. |
| R16 | fait : Écarts écrits ci-dessus et signalés à h dans le message d'envoi. |
| R17 | fait : Le geste se voit en gros plan (corrigé après la relecture séparée, qui le jugeait absent) : la manette est un vrai commodo qui sort du capot de colonne derrière le volant, à gauche ; au plan 4, la caméra remonte, la main gauche lâche la jante (22,2-23,3 s), saisit le bout de la manette et la pousse vers l'avant (23,6-23,9 s), clic, le voyant bleu s'allume ; une flèche orange donne le sens. Mains stylisées (doigts éclairés, sans corps : h 24/11, « pantin = amateur ») ; le volant vit un peu (petits coups de volant). |
| R18 | fait : Le compteur de vitesse qui suit ma voiture (45 → 25, gelé au choc), le chrono de réaction, puis 45 → 0 en feux de route. |
| R19 | fait : LOW BEAMS / HIGH BEAMS avec leur voyant, règles 300 ft / 400 ft, « 40 ft ». |
| R20 | sans objet : Rien de caché dans un objet ; l'« intérieur » montré est la décomposition réaction (pointillés) + freinage (rouge). |
| R21 | fait : tools/contraste_pic.py au choc (20,82 s) : luminance ×2,2, mouvement ×35, 0 point à revoir. tools/oeil.py : à-coups 2,2/10 s (coupes et choc voulus), sauts de regard 7,4/10 s. tools/spectateur.py non lancé en entier (torch absent du conteneur). |
| R22 | fait : Couverture images/couverture.jpg : ouverture sans texte, « IS YOUR / BLUE LIGHT / ON? ». Repère de série sans objet : hors série WHAT YOUR CAR HIDES (geste de conduite), à confirmer par h. |
| R23 | fait : Trois prises : voix/prise_B (31,4 s), prise_C (33,0 s), prise_D (31,1 s, modèle de repli gemini-2.5-flash-preview-tts, quota du jour épuisé). tools/spectateur.py prises bloque sans torch. Lecture whisper : B finit par « eighteen percent », hors texte ; C dit peut-être « stopped » ; D colle au texte. Montage sur D, les trois envoyées à h : son oreille tranche. |
| R24 | fait : avec retard. Les quatre images du pitch v2 ont été dessinées avant l'animation, mais la comparaison aux gagnants (images_cles.jpg, comparaison_gagnants.jpg) a été faite sur le film animé. L'ouverture a été refaite après coup (combiné complet, volant à branches, manette striée) et le contact redessiné. verdict : au niveau, avec la réserve de R02. |
| R25 | fait : aveugle.json "ok": true, sur 4 images (0,5 / 21,3 / 24,0 geste / 28,6 s), passe du 25/11 14:55 après corrections. Tous les passages, sans tri : choc 8/8 ; écran partagé 7/8 ; ouverture 1/6 sans mains (« qui » raté : personne de visible ; feux lus « croisement allumés » 4 fois sur 5), puis 3/4 avec les mains ; geste (nouveau commodo) 1/2, l'échec lit « pousser ou tirer le levier de clignotant ». Le juge varie d'une passe à l'autre ; la voix (« one push ») et l'allumage du bleu portent le geste. Grille (13,0 s) : la distinction croisement / route n'est pas lue sans voix, ce n'est pas une image clé. |
| R26 | fait : tools/attention.py : 0 bloquant (« quelque chose à entendre et à voir partout »). Le pari est rempli par 3-2-1 (bip et chiffre chaque seconde) sur un souffle au-dessus de 300 Hz. L'image figée de 1,07 s à l'arrêt en feux de route a été corrigée par une lente poussée jusqu'à la fin. Il reste des avertissements < 1 s (chiffres tenus entre deux bips, gel du choc 0,6 s). |
