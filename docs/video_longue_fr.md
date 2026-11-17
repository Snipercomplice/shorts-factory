# Guide : vidéo longue en français (15-20 min), narration sans visage

Mode d'emploi pour la routine et le fil qui produira la première vidéo longue. Écrit le 1/11/2026 (h : « 8 minutes c'est
peu, je visais 15/20 minutes » ; « en français cette fois-ci, on vise notre public »). Recherche, mesures et sources :
`/mnt/project-files/recherche/video_longue_fr_2026-11-01.md`. **Ce guide ne s'applique qu'aux vidéos longues** : il ne
change rien au brief des Shorts (`plans/brief_episode_complet.md`), qui reste la règle pour eux.

Statut : **avant le premier test** (prévu après le bilan du 6/11). Chaque règle porte sa preuve : **M** mesuré par nous,
**S** source externe, **?** hypothèse à vérifier sur le test. Après le test, corriger ce guide avec les courbes de rétention.

## 0. Chaîne, thème, exigence (décisions de h, 1/11)

- **Nouvelle chaîne YouTube française** (h la crée ; Claude ne crée aucun compte).
- **Thème** : comment marchent les objets du quotidien, et ce qu'ils te coûtent (argent) ou risquent (danger). Sujets,
  portes et classement : `sujets/longues_fr.md`.
- **« Nickel du début à la fin »** : tous les juges de chaque chapitre ok, chaque chiffre sourcé à la source primaire,
  h regarde la vidéo entière avant toute mise en ligne. Pas d'exception « scène absente ».

## 1. Le format

| Réglage | Valeur | Preuve |
|---|---|---|
| Durée du 1er test | **15 min** (≈ 2 400 mots à 2,7 mots/s) ; 20 min seulement si la courbe du 1er tient | S : 5 chaînes FR sans visage mesurées, durée médiane 14-37 min (Doc Seven 13,7 ; Balade Mentale 26 ; Science Étonnante 27 ; Monsieur Bidouille 33 ; Les Revues du Monde 36) |
| Image | **16:9, 1920 × 1080** (le moteur flat2d est en 9:16 : chantier §6) | S : toutes les chaînes de référence ; une vidéo longue se regarde aussi sur ordinateur et télé |
| Chapitres | 6-8 chapitres de 1 min 30 à 3 min, chacun = une question | S : mémo MrBeast (relances vers 3 et 6 min) ; règle YouTube des chapitres (1er à 00:00, ≥ 3, ≥ 10 s) |
| Sous-titres | **pas incrustés** : fichier SRT tiré de `words.json`, envoyé à YouTube | S : aucune chaîne longue de référence ne les incruste ; ? à confirmer par la rétention |
| Changement d'image | toutes les **4-8 s** (Shorts : 2-3 s), mouvement continu entre deux | S, ? |
| Langue | français de France (nombres « quatre-vingt-dix », pas « nonante ») | marché plus large ; h vit en Belgique : à trancher par h si besoin |
| Musique | Mixkit ou CC0 seulement, aucun crédit ; une musique par chapitre, sous la voix | règle de h (30/10) |

## 2. Structure qui retient (squelette à remplir)

> 14/11 : la grille hook / montée / réponse (Reel analysé le 14/11) est traduite à l'échelle de 15 min dans
> `docs/chaine_fr/retention.md`, avec le diagnostic de l'ép. 1. Hypothèses à mesurer : elles précisent ce squelette
> sans le remplacer. Ajout principal : la grande boucle ne se ferme qu'à la fin, et l'ouverture ne doit pas la montrer.

1. **0-30 s, ouverture à froid.** La conséquence montrée et dite d'abord (c'est ce qui marche chez nous, M : abandon
   faible au départ sur tous les Reels), puis la promesse en une phrase : « à la fin, tu sauras pourquoi … ». Jamais
   « bonjour », jamais « aujourd'hui on va parler de ». Le raton laveur fait l'erreur dans les 10 premières secondes.
2. **30-90 s, le contrat et la boucle ouverte.** Annoncer une question dont la réponse arrive seulement au dernier
   chapitre (« et on verra pourquoi les camions, eux, ne freinent presque pas avec les freins »). Une seule grande boucle,
   fermée à la fin ; elle se rappelle en une phrase à mi-parcours.
3. **Chaque chapitre** = une question au début, une mini-révélation à la fin, et un pont en « mais » ou « alors »
   vers le suivant (règle « but / therefore » de Trey Parker et Matt Stone : jamais « et puis »). Un chapitre ne garde
   que **2 nombres au plus**, comme un Short (M : la clarté passe par ≤ 2 nombres).
4. **Relances à ~3 min et ~6 min** : un moment fort, simple, visuel (gag du raton laveur, expérience montrée, image
   choc). Le contenu le plus fort et le plus simple va entre 3 et 6 min (S : mémo MrBeast, « si on leur fait regarder la
   première moitié, il y a de très fortes chances qu'ils regardent jusqu'au bout »).
5. **Seconde moitié** : les explications plus longues y ont leur place, mais chaque chapitre rouvre une question.
6. **Fin** : la grande boucle se ferme, une phrase « à retenir », puis arrêt net. Ne jamais annoncer la fin
   (« pour conclure », « on arrive à la fin ») : la courbe tombe dès qu'on l'annonce (S : mémo MrBeast).

## 3. Écrire pour l'oreille, en français

Les règles orales des Shorts restent (phrases parlées d'au moins 5-6 mots, mot neuf en fin de phrase, une bascule
« mais », chaque grandeur traduite pour le spectateur ; `recherche/ecriture_orale_2026-10-28.md`). En plus, pour 15 min :

- **Le mot important en fin de groupe.** En français l'accent tombe sur la dernière syllabe du groupe de mots : c'est
  la place naturelle du mot à retenir. Groupes de 3 à 8 syllabes, une idée par phrase.
- **Une adresse unique** : « tu » partout (immersion « tu roules à quatre-vingt-dix… », ton des Shorts) ou « vous »
  partout, jamais les deux. ? Les chaînes FR de référence semblent vouvoyer ; à vérifier sur leurs sous-titres (Mac).
- **Rythme varié.** Alterner 2-3 phrases courtes de récit et une phrase plus longue d'explication ; une question
  rhétorique toutes les ~45 s au plus (au-delà, ça sonne « vendeur »).
- **Récit avant mécanisme.** Chaque chapitre part d'une scène vécue (le spectateur, le raton laveur, un fait réel
  daté), puis explique. Un exemple concret par notion abstraite.
- **Rappels.** Toutes les ~3 min, une phrase qui résume où on en est (« donc : la vitesse est devenue de la chaleur.
  Reste à savoir où elle va »). Un spectateur long décroche puis revient ; le rappel le raccroche.
- **Nombres en lettres** dans le texte envoyé à la voix (« quatre-vingt-dix » et non « 90 ») ; unités en km/h et °C.
- **Exactitude** : chaque chiffre a sa source primaire notée à côté du texte, comme pour les Shorts.

## 4. Diction et voix

**Voix choisie par h (1/11 21:00Z) : Gemini TTS `Algieba`, homme, voix posée, musique douce derrière** (h : « il faut un
homme qui parle, voix posée, musique un peu douce derrière » ; « la voix 2 direct »). Profil « documentaire posé » au
masculin, consigne « lent et posé » : 2,57 mots/s mesurés, Whisper 97,7 %. Modèle `gemini-3.8-flash-tts` seulement (le
modèle de secours change le timbre). Musique : film score doux Mixkit (`music_mk168_staring_at_the_night_sky`),
passe-bas 3,5 kHz + compression douce, à **−32 dB** sous la voix normalisée à −16 LUFS (h 21:03Z : « la musique un peu
moins intense » → version A, `voix2_musique_douce_A_moins32dB.mp3`). Prises de référence : `/mnt/project-files/voix/voix_homme_fr_2026-11-01/` (duel_voix_2_Algieba.mp3).
Kore reste la voix des Shorts anglais. Mesures ci-dessous faites avec Kore, valables pour la méthode par morceaux :

Mesuré le 1/11 sur 300 mots (3 morceaux de ~35 s et une prise unique de 99 s, profil « documentaire posé ») :

| Mesure | 3 morceaux séparés | Prise unique 99 s | Profil Short (comparaison) |
|---|---|---|---|
| Débit | 2,66-2,83 mots/s | 3,00 mots/s | 3,63 mots/s |
| Hauteur médiane (F0) | 163-176 Hz (écart 1,3 demi-ton entre morceaux) | 175 Hz | 174 Hz |
| Variation de hauteur | 3,2-4,4 demi-tons | 4,0 | 3,6 |
| Pauses ≥ 0,15 s | moy. 0,32-0,51 s, max 1,03 | moy. 0,44, max 1,06 | moy. 0,27 |
| Mots retrouvés par Whisper | 97,3 % | 95,3 % | — |

Juge audio Gemini (1 passage, les autres ont pris des 429) : accent « natif FR », 8/10, aucune couture entendue,
« tiendrait 20 min ». **Un seul juge et 100 s : à confirmer par l'oreille de h** (prises dans
`/mnt/project-files/voix/kore_fr_longue_2026-11-01/`).

Règles qui en découlent :
- **Un morceau par paragraphe (30-60 s), jamais une prise de plusieurs minutes.** Limite dure ≈ 655 s par requête
  (S : doc Google Cloud), mais les prises longues accélèrent et articulent moins bien (M : 3,0 contre 2,7-2,8 mots/s,
  Whisper 95 % contre 97 %) et la voix dérive (S : forum Google, sept. 2026). Un morceau se régénère seul.
- **Profil « documentaire posé »** (`tts.py` du dossier des prises) et non le profil « conteur » des Shorts : le
  profil Short parle à 3,6 mots/s, intenable 15 min. **Débit : 3,0 mots/s** (h, 17/11, version « B » du duel
  `voix/_duel_debit` : même consigne posée, prise amenée à 3,0 à l'assemblage ; remplace « viser 2,6-2,9 ») ; 2,8 sur le
  paragraphe « à retenir ». Réglé par `debit_cible` dans script.json (défaut 3,0 depuis `texte_long.py` ; ép. 1 figé à l'ancien
  réglage), contrôlé par `voix_long.py` (ALERTE si le débit médian reste sous la cible).
- **Contrôle de couture, par le code** : chaque morceau mesuré (débit, F0 médiane, volume) ; régénérer si sa F0
  médiane s'écarte de plus d'1 demi-ton de la médiane de l'épisode ou si son débit sort de 2,5-3,0. Normaliser le volume
  par morceau avant l'assemblage. Le juge Gemini n'annonce aucun chiffre (leçon du 1/11).
- **Pauses** : 0,3-0,5 s entre phrases, ~1 s entre deux idées, 1,5-2 s aux changements de chapitre (la musique monte
  dans le blanc). Balises `[medium pause]` / `[long pause]` permises, avec parcimonie (S : doc Google).
- **Contre la monotonie** sur 15 min : un profil par type de passage (récit = plus vif ; explication = plus posé ;
  révélation = plus bas et plus lent), musique et décor qui changent à chaque chapitre.
- **Repli si h n'aime pas Kore en français** : Chatterbox Multilingual (MIT, français pris en charge) en test à
  l'aveugle sur le même texte ; aucune voix payante (h).

## 5. Contrôles avant la voix et avant le rendu (à coder au chantier §6)

- Texte : par chapitre ≤ 450 mots, ≤ 2 nombres, une question d'ouverture, un « mais/alors » de sortie ; boucle ouverte
  déclarée et fermée ; aucune phrase « pour conclure ». Juge de clarté par chapitre (`critique_planche.py --texte`).
- Voix : contrôle de couture §4 ; Whisper retrouve ≥ 97 % des mots ; aucun silence > 2,2 s hors changement de chapitre.
- Image : planche par chapitre (une image par plan, `--times`), zone sûre 16:9 (pas de bande de boutons, mais rien
  dans les 5 % du bord), ≥ 1 plan neuf par minute.
- Publication : chapitres horodatés dans la description, question oui/non en description, limite connue du sujet.
  Claude ne publie pas : h met la vidéo en ligne (l'API YouTube non auditée ne publie qu'en privé, Upload-Post est
  épuisé jusqu'au 28/11).

## 6. Ce que le moteur doit gagner (chantier unique, avant le 1er test)

**État au 1/11 : points 1 à 4 écrits et testés sur un banc d'essai de 3 chapitres** (voix de remplacement : la vraie voix attend la clé Gemini dans l'environnement cloud). Rendu mesuré : ≈ 2,6 s de calcul par seconde à 30 i/s, pas 10. Mode d'emploi : `docs/chaine_fr/moteur_long.md`.

1. **flat2d en 16:9** : taille de canevas paramétrable (`format: "16x9"` dans episode.json), scènes recadrées en
   largeur (les décors `street`, `road`, `station` s'y prêtent ; les gros plans `pedal`, `wheel`, `brakefluid` gagnent un
   panneau d'explication à côté), zone sûre 16:9 dans `qa_video.py`.
2. **Épisode en chapitres** : un `decoupage.json` par chapitre, rendu chapitre par chapitre en tâche de fond (≈ 10 s de
   calcul par seconde de vidéo, soit ~25 min par chapitre de 2 min 30 ; un rendu de 15 min d'un bloc dépasse la limite de
   2 h d'une tâche), puis assemblage ffmpeg sans réencodage.
3. **Voix par morceaux** : `voix_gemini.py --long` (un appel par paragraphe, la phrase d'avant en contexte, mesures et
   régénération automatique §4), calage Whisper français (`openai-whisper small`, déjà installable dans le cloud).
4. **Lint long** : `check_script.py --long` (règles §5) ; sous-titres SRT depuis `words.json`.
