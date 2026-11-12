# Profil de la chaîne : Under the Hood (cars)

> **En partie dépassé (12/11/2026)** : voix Chatterbox, 2 shorts/jour, TikTok/Snapchat ne sont plus la chaîne réelle (voix Gemini TTS Kore, 3 créneaux max par journée de New York, YT+FB+IG ; production gelée sauf accord de h). Règles en vigueur : `/mnt/project-files/lecons_actives.md` ; films d'animation : skill `film-canvas`. Les règles d'exactitude et d'écriture ci-dessous restent valables pour les Shorts à voix.

Fichier lu par tous les skills (`script-short`, `metadonnees-short`, `production-quotidienne`, `commentaires-short`, `analyse-shorts`) avant d'agir. Une décision de l'utilisateur qui change la chaîne s'écrit ici, datée, et nulle part ailleurs dans les skills. Rien n'y entre sans avoir été dit ou validé par l'utilisateur.

## Identité
- Marque mère « Under the Hood », une chaîne par univers ; celle-ci = voitures, en anglais.
- YouTube : « Under the Hood », @Underthehoodcars (compte underthehood1.cars@gmail.com). TikTok, Instagram : @underthehood.cars. Snapchat : nom court ≤ 15 caractères, à confirmer.
- Couleurs : nuit #0E1621, orange #FF6B1A, crème #F4F1EA. Photo de profil : monogramme UH (`uh_2_nuit_orange`). Bannière A « plan technique ».

## Promesse et public
- Expliquer en moins d'une minute comment marche une voiture, avec un chiffre précis et exact, pour un public anglophone curieux (surtout Amérique du Nord : créneaux en heure de New York).
- Format unique pour l'instant : Short vertical animé (HyperFrames), voix de synthèse, 35-50 s, 2 par jour jusqu'au bilan (au plus tôt le 06/11/2026).

## Voix
- Voix féminine Chatterbox, posée, chaude, humaine, subtile ; pas de petit rire. « La voix fait tout. »
- Phrases courtes, deuxième personne, mots de tous les jours. Pas de tics IA (voir `script-short`, section 4).
- Exemple de ton validé : `.claude/skills/script-short/exemple_ep03_en.md`.

## Règles fixes
- Exactitude d'abord : chaque chiffre a sa source dans `facts` ; aucun chiffre inventé (leçons : ép. 3 consommation, ép. 4 distance de freinage).
- Accroche = question mot pour mot (= titre) + chiffre précis juste après, ≤ 3 s.
- Une seule demande en fin : question binaire (ex. « 110 or 130? »), aussi dans la description et en commentaire épinglé.
- Unités doubles : km/h et mph, °C et °F, litres et gallons US.
- Étiquette contenu IA / synthétique : oui partout.
- Deux validations humaines par short : le texte (« ok ép. N »), puis la vidéo (« ok vidéo ép. N »).
- Varier accroche, premier visuel et musique d'un short à l'autre (risque « contenu répétitif »).

## Interdits
- Publier, créer un compte ou saisir un mot de passe à la place de l'utilisateur sans accord explicite.
- Relancer une génération payante pour réessayer.
- Promettre en titre ou en accroche ce que la vidéo ne démontre pas.
- Toucher à la chaîne perso « Yaya » du même compte Google.
- Copier les phrases ou les visuels d'une autre chaîne (on reprend une structure, jamais un texte).

## Indicateurs suivis
`strategie/bilan_2_semaines.md` (seuils) et `production/suivi_shorts.csv` (relevés J+2 et J+7, calculs par `tools/analyse_suivi.py`).

## Journal des décisions
- 20/10/2026 : chaîne explications voitures en anglais d'abord ; voix féminine Chatterbox.
- 22/10/2026 : identifiant YouTube @Underthehoodcars ; 2 shorts/jour ; 2 validations gardées.
- 23/10/2026 : profil centralisé dans ce fichier (idée reprise du « pack YouTube » La Fabrik).
