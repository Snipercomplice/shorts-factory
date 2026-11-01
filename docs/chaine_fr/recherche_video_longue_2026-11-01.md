# Vidéo longue en français (15-20 min) : recherche, test de la voix Kore, chiffrage du premier essai (1/11/2026)

Demande de h (1/11 20:35Z) : « 8 minutes c'est peu, je visais 15/20 minutes, mais il faudra assimiler de grosses
quantités d'information par rapport à la diction, la manière de parler, de captiver » ; 20:38Z : « en français cette
fois-ci, on vise notre public ». Guide opérationnel tiré de cette note : `docs/video_longue_fr.md` (dépôt).

## 1. Prémisses vérifiées

- **15-20 min est la bonne fourchette, 8 min était trop court.** Mesuré par yt-dlp (30 dernières vidéos > 3 min de
  chaque chaîne, 1/11) : les chaînes FR sans visage (ou presque) qui marchent publient entre 14 et 37 min de médiane.
  h a raison sur la durée. Ce qui compte pour YouTube reste la durée regardée en minutes et la satisfaction, pas la
  longueur : une vidéo de 15 min regardée 30 % (4 min 30) vaut mieux qu'une de 20 min regardée 20 % (4 min).
- **« Notre public » n'est pas encore francophone.** Tout Under the Hood est en anglais (voix, textes, créneaux de New
  York) ; aucune chaîne FR n'existe (marque/comptes.md). Une vidéo FR sur la chaîne anglaise mélange le signal de langue
  dont YouTube se sert pour recommander. D'où la décision posée à h : nouvelle chaîne FR (recommandé), ou piste audio FR
  ajoutée à une vidéo anglaise (YouTube l'ouvre à tous les créateurs depuis sept. 2025), ou FR sur la chaîne anglaise
  (déconseillé).
- **Une chaîne neuve ne fera pas de vues au 1er essai.** Sans historique, YouTube montre peu une vidéo longue
  (confiance 70 %). Juger le test sur la rétention (%, minutes, courbe par chapitre), pas sur les vues.
- **Pourquoi le long vaut l'effort** : YPP = 1 000 abonnés + 4 000 h de visionnage long sur 12 mois (8 000 h pour une
  demande après le 1/2/2027) ou 10 M vues de Shorts en 90 j (20 M après). 4 000 h ≈ 53 000 vues à 4 min 30 regardées :
  plus atteignable que 10 M vues de Shorts pour nous (≈ 2 000 vues par Reel). Source : air.io, guide YPP 2026. RPM des
  vidéos longues éducatives 15-18 $ contre 0,02-1,48 $ en Shorts (recherche du 1/11, generateurs_ia_monetisation).

## 2. Chaînes de référence (mesuré le 1/11, yt-dlp, 30 dernières vidéos longues)

| Chaîne | Langue | Abonnés | Médiane des vues | Durée médiane (min) | Ce qu'on en prend |
|---|---|---|---|---|---|
| Doc Seven | FR | 2,3 M | 259 500 | 13,7 | listes de 7 récits courts = chapitres naturels, voix off, images d'archive |
| Balade Mentale | FR | 1,15 M | 320 000 | 26,1 | voix off posée, animation, une grande question (« jusqu'au centre de la Terre ») |
| Science Étonnante | FR | 1,52 M | 521 500 | 26,8 | une question, des étapes qui s'enchaînent en « mais » ; visage minoritaire |
| Les Revues du Monde | FR | 1,18 M | 600 000 | 36,5 | récit historique en voix off, longue durée tenue par le récit |
| Monsieur Bidouille | FR | 339 000 | 203 000 | 33,0 | technique expliquée, schémas ; preuve qu'un public FR technique regarde 30 min |
| Animagraffs | EN | 1,94 M | 3 400 000 | 33,3 | **la plus proche de nous** : « How X works » en animation, voitures et machines, sans visage |
| LEMMiNO | EN | 5,9 M | 7 800 000 | 19,2 | documentaire voix off, ouverture à froid, une boucle fermée à la fin |
| Wendover Productions | EN | 4,9 M | 1 050 000 | 19,1 | explicatif voix off, cartes et schémas animés, chapitres |
| The B1M | EN | 4,1 M | 1 300 000 | 16,9 | technique (construction), voix off, 15-20 min |
| Kurzgesagt | EN | 25,8 M | 5 450 000 | 12,7 | animation 2D plate (le plus proche de flat2d), récit en « vous » |

Limite : les sous-titres de ces vidéos n'ont pas pu être lus depuis le cloud (YouTube demande une connexion anti-robot
dès la 1re requête, leçon du 29/10) et Gemini était en 429 pour l'analyse vidéo. À faire sur le Mac par yt-dlp
(`--write-auto-subs --sub-langs fr`) : débit réel en mots/s, tutoiement ou vouvoiement, instants des relances.

## 3. Ce qui fait tenir une narration longue (sources)

- **Mémo de production MrBeast** (fuite 2024, reproduit par A. Jarvis) : la 1re minute perd le plus (21 M sur 60 M de
  cliqueurs dans un exemple) ; 1-3 min = passer de la promesse à la démonstration (« arrêtez de dire ce qu'ils vont voir,
  montrez-le ») ; relance vers 3 min puis vers 6 min ; 3-6 min = le contenu le plus fort et le plus simple ; seconde
  moitié = explications plus longues ; ne jamais signaler la fin ; fin abrupte après le gain. Deux vidéos de même durée :
  120 M contre 45 M de vues pour 1 min 38 de durée moyenne regardée en plus.
- **« But / therefore »** (Trey Parker et Matt Stone, cours NYU 2011) : chaque scène s'enchaîne à la précédente par
  « mais » ou « donc », jamais « et puis ». Même principe que notre bascule « but » des Shorts, appliqué entre chapitres.
- **Boucle ouverte** : une question posée au début et fermée à la fin retient (effet Zeigarnik, appliqué par tous les
  documentaires de la liste ; preuve directe sur YouTube = témoignages de créateurs, confiance moyenne).
- **Prosodie française** : accent de durée et d'intensité en fin de groupe rythmique ; débit articulatoire courant
  ~4,9 syllabes/s, débit de parole ~180 mots/min avec pauses (OQLF, Vitrine linguistique). Pour une narration posée on
  vise moins : 2,6-2,9 mots/s (155-175 mots/min).
- **Gemini TTS** (doc Google Cloud) : entrée ≤ 8 192 jetons, sortie ≤ ~655 s puis coupure ; balises de pause
  `[short pause]` ~250 ms, `[medium pause]` ~500 ms, `[long pause]` ≥ 1 s, « à éviter en excès ». Forum Google
  (sept. 2026) : voix différente d'un appel à l'autre, débit qui ralentit et accent qui dérive sur les longues entrées,
  aucune graine pour figer la voix ; en flux continu, coupures après ~70 s (le non-flux va jusqu'au bout).

## 4. Test de Kore en français (1/11, mesuré)

Texte : 3 paragraphes de ~100 mots (freinage : vitesse → chaleur → liquide qui bout), profil « documentaire posé ».
Prises et script : `/mnt/project-files/voix/kore_fr_longue_2026-11-01/` (`kore_fr_3_morceaux_108s.mp3`,
`kore_fr_prise_unique_99s.mp3`, `kore_fr_profil_short_27s.mp3`, `tts.py`).

| Mesure | 3 morceaux | Prise unique | Profil Short |
|---|---|---|---|
| Débit (mots/s) | 2,83 / 2,83 / 2,66 | 3,00 | 3,63 |
| F0 médiane (Hz) | 166 / 176 / 163 | 175 | 174 |
| Variation de hauteur (demi-tons) | 4,3 / 4,4 / 3,2 | 4,0 | 3,6 |
| Pauses ≥ 0,15 s (moy. / max) | 0,48-0,32-0,51 / 1,03 | 0,44 / 1,06 | 0,27 / 0,42 |
| Mots retrouvés (Whisper small, FR) | 97,3 % | 95,3 % | — |
| Temps de génération | 10-11 s par morceau | 17 s | 8 s |

Juge audio Gemini 3.6-flash sur la prise unique : 8/10, « natif FR », aucune erreur de prononciation ni liaison fautive,
aucune couture, « tiendrait 20 min » ; reproche : fins de phrase qui remontent de façon prévisible. Les autres passages
ont pris des 429 (quota du jour épuisé) : **un seul avis machine, l'oreille de h tranche**.

Verdict (confiance 65 %) : Kore tient le français et le format **par morceaux d'un paragraphe**, avec un profil posé et un
contrôle de couture par le code. Risques : monotonie sur 15 min (fins de phrase), écart de timbre entre morceaux
(1,3 demi-ton mesuré, à la limite de l'audible), quota gratuit (≈ 30-40 appels pour 15 min, plus les reprises) : le
palier payant que h vient d'accepter le lève. Ce qui ferait changer d'avis : h entend un accent ou une voix « robot » ;
alors test à l'aveugle Chatterbox Multilingual (MIT) sur les mêmes 3 paragraphes.

## 5. Le moteur actuel peut-il tenir 15-20 min ?

| Pièce | État | Ce qu'il faut |
|---|---|---|
| Image flat2d | 9:16 seulement (1080 × 1920), zone sûre des Shorts | mode 16:9 : canevas paramétrable, scènes recadrées, zone sûre 16:9 |
| Bibliothèque de scènes | 15 scènes + personnage + 12 décors | suffisant pour un sujet freinage (pedal, brakefluid, wheel, rain, road, rear, street) ; 2-4 scènes neuves probables (étrier en coupe, maître-cylindre, bulles de vapeur) |
| Rendu | ≈ 10 s de calcul par seconde (ép. 22 : 5 min pour 31 s) | 15 min ≈ 2 h 30 de calcul : rendu par chapitre en tâche de fond, assemblage ffmpeg |
| Voix | une requête par épisode, profil Short | `--long` : un morceau par paragraphe, contrôle de couture |
| Calage | Whisper anglais | Whisper `small` multilingue (testé ici, 97 % des mots) |
| Lint, juges | règles des Shorts (≤ 7 phrases, 30-45 s) | règles par chapitre (guide §5), juge planche par chapitre |
| Sous-titres | incrustés | SRT envoyé à YouTube, pas d'incrustation |
| Publication | Upload-Post épuisé jusqu'au 28/11 ; API YouTube non auditée = privé | h met la vidéo en ligne dans Studio (2 min) |

## 6. Chiffrage du premier test

Base mesurée (mesures/chaine.csv) : un Short de 30 s coûte 50-150 k jetons (médiane ~100 k), dont la plus grosse part
vient des tours d'images et des juges, pas des secondes. Une vidéo longue se compte donc en plans et en chapitres.

| Poste | Jetons | Remarque |
|---|---|---|
| Chantier moteur (16:9, chapitres, voix longue, lint long) — une seule fois | 300-450 k | comparable au chantier « chaîne fixe » (330 k, 30/10) ; fil Fable |
| Texte FR 2 400 mots + vérification des sources | 80-120 k | 7 chapitres, juge de clarté par chapitre |
| Voix (30-40 morceaux) + contrôle + calage | 30-50 k | mesures par le code |
| Découpage + planches : 7 chapitres × ~20 plans | 175-280 k | 25-40 k par chapitre (≈ un Short chacun) |
| Rendu, son, qa, assemblage, SRT, description | 30-50 k | rendu en tâche de fond |
| **Vidéo seule (les suivantes)** | **≈ 320-500 k** | ≈ 3-5 Shorts, soit 1 à 1,5 jour de routine |
| **1er test, chantier compris** | **≈ 0,65-0,95 M** | |

Rapport à une vidéo de 8 min : ~180-280 k ; 15-20 min ≈ ×1,8-2 sur la partie qui se répète (l'estimation « environ le
double » tient), mais le premier essai porte en plus le chantier unique.

Argent : voix Kore en palier payant ≈ 30 000 jetons audio pour 20 min (25 jetons/s), × 3 avec les reprises :
quelques dollars au plus (tarif TTS payant non vérifié, ordre de grandeur) ; juges flash ≈ 1-3 ct par appel, ~30 appels ;
musique Mixkit 0 $ ; calcul cloud inclus. **Total < 5 $.**

Temps : chantier 1 jour (fil Fable) ; production 2 jours (dont ~2 h 30 de rendu) ; h : écouter, choisir la chaîne,
regarder la vidéo, la mettre en ligne.

## 7. Recommandation et calendrier

- **Sujet proposé** (à confirmer au bilan du 6/11, qui doit désigner les 2-3 épisodes qui retiennent le mieux) :
  « Ce qui se passe vraiment quand tu freines à fond » — réunit les sujets qui retiennent le plus chez nous
  (ép. 7 prétensionneur 72 %, ép. 18 pneus usés 64 %, ép. 10 ABS 61 %, ép. 17 freins qui chauffent 47 %) et la
  bibliothèque sait déjà le montrer. Boucle ouverte : « pourquoi un camion qui descend un col ne se sert presque pas de
  ses freins ».
- **Calendrier** : 2-5/11 h écoute les prises FR et choisit la chaîne (rien ne change pour les Shorts, test de clarté
  en cours) ; 6/11 bilan → sujet ; 7/11 chantier moteur (fil Fable) ; 8-9/11 production ; 10/11 h regarde (veto) et met
  en ligne ; J+7 lecture des courbes.
- **Critères (les nôtres, à recaler)** : continuer vers 20 min si ≥ 65 % des spectateurs sont encore là à 1 min et si la
  durée moyenne regardée ≥ 4 min 30 ; sinon refaire les 3 premières minutes avant une 2e vidéo. Lire la courbe chapitre
  par chapitre : une chute à un changement de chapitre = pont raté.

Sources : [mémo MrBeast (A. Jarvis)](https://www.alexanderjarvis.com/memo-how-to-succeed-in-mrbeast-production/) ·
[Gemini TTS, doc Google Cloud](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts) ·
[forum Google : voix et dérive sur longues entrées](https://discuss.ai.google.dev/t/gemini-tts-gemini-3-1-flash-tts-in-production-voice-consistency-across-runs-long-input-cutoffs-accent-drift-emotional-range-guidance-roadmap/182191) ·
[forum Google : coupure en flux après ~60 s](https://discuss.ai.google.dev/t/gemini-3-1-flash-tts-preview-streamgeneratecontent-truncates-audio-finishreason-other-past-60s-while-generatecontent-non-streaming-works/169063) ·
[YPP 2026 et février 2027 (AIR)](https://air.io/en/monetization/youtube-partner-program-requirements-2026-the-complete-guide) ·
[pistes audio multilingues pour tous (TechCrunch, sept. 2025)](https://techcrunch.com/2025/09/10/youtubes-multi-language-audio-feature-for-dubbing-videos-rolls-out-to-all-creators/) ·
[pistes audio multilingues (aide YouTube)](https://support.google.com/youtube/answer/13338784?hl=en) · règle des chapitres (00:00, ≥ 3, ≥ 10 s) : aide YouTube, non relue ce jour ·
[prosodie, OQLF](https://vitrinelinguistique.oqlf.gouv.qc.ca/24512/la-prononciation/notions-de-base-en-phonetique/la-prosodie-et-les-prosodemes) ·
mesures yt-dlp et test Kore : ce fil.
