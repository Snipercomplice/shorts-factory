# Benchmark : les dépôts GitHub qui marchent et les chaînes déjà monétisées (astuces à reprendre)

Demande de h (1/11/2026 21:43Z) : « ce qu'il faut ce n'est pas comparer mon GitHub à moi mais les autres GitHub qui
fonctionnent + les autres qui monétisent déjà leurs chaînes pour avoir tous les trucs et astuces ». Méthode : recherche
GitHub par étoiles (38 requêtes, dépôts de production vidéo automatisée), lecture des README des 10 dépôts les plus
suivis ou les plus proches de notre cas, puis créateurs monétisés (sans visage, voix off, explicatif) et stratèges
dont les règles sont publiques (Paddy Galloway, Colin et Samir, Phil Edwards, LEMMiNO, Kurzgesagt, étude Forbes,
étude Lecture Jeunesse sur les vidéastes FR). Chaque astuce finit en ligne de la carte des checkpoints
(`checkpoints_qualite_2026-11-01.md` §14). Sources en fin de document.

## 0. Les 7 conclusions

1. **Les gros dépôts (MoneyPrinterTurbo 137 k étoiles, ShortGPT 8 k) sont des usines à Shorts sur images de banque,
   sans aucun contrôle de qualité** : pas de vérification des faits, pas de logique de rétention, pas de relecture.
   C'est exactement le « contenu inauthentique » que YouTube démonétise depuis juillet 2025. Rien à y prendre, sauf
   l'idée du manifeste de lot (validation de toutes les entrées avant le premier rendu).
2. **La génération 2026 (OpenMontage 74 k, video-podcast-maker 1,7 k, Automated-Video-Generator, faceless-video-engine)
   a ajouté ce qui nous manque** : brief de recherche cité avant le texte, portes d'approbation humaine à 5 étapes,
   score « risque diaporama » avant rendu, auto-contrôle après rendu (ffprobe + 4 images + niveau audio), vérification
   de chaque image contre sa scène (seuil 6/10), audit des nombres et noms propres avant la voix, dictionnaire de
   prononciation, critique automatique avec une seule réécriture, règle « une vidéo par jour », journal des décisions,
   plafond de dépense par vidéo, analyse d'une vidéo de référence (rythme, accroche, structure). Notre chaîne a déjà
   les juges, le dossier de bord, les lints, la planche et qa_video ; il manque 6 briques (§3).
3. **HyperFrames, que notre studio utilise déjà, a 77 k étoiles et des outils qu'on n'exploite pas** : lint intégré,
   registre de ~450 blocs testés, rendu déterministe avec tests de non-régression « golden », `DESIGN.md` de marque.
4. **Les chaînes qui gagnent passent 20-30 % de l'effort sur la première minute et jusqu'à 40 % sur le titre et la
   miniature** ; elles écrivent 30 titres par vidéo en 10 minutes et 3 concepts de miniature différents ; « si on ne
   peut pas titrer et miniaturer une idée, ce n'est pas une idée » (Galloway).
5. **Chiffres de référence d'une chaîne sans visage monétisée** (Vintage Vehicles, Forbes 9/2026) : CTR normal 3-8 % ;
   viser 55-70 % de spectateurs encore là à 30 s ; passer de 15 à 20 min a porté la durée regardée à 4-6 min ;
   monétisation en 45 jours ; 107 vidéos publiées avant un vrai revenu sur la première chaîne. En France le RPM des
   vidéos longues est bas (≈ 2,3 $ pour 1 000 vues, contre 5,9 $ aux États-Unis) : la chaîne doit viser aussi la
   Belgique, la Suisse et le Québec, et dépasser 8 min pour les coupures publicitaires.
6. **Règle du 13/7/2026 (clarification YouTube) : « tout contenu qui se présente comme un expert humain donnant des
   conseils » sur la santé, le droit, l'argent ou la politique, avec une persona IA, ne peut pas être monétisé.** Notre
   sujet n° 1 (monoxyde de carbone) est un sujet santé avec une voix de synthèse : le narrateur ne doit **jamais** se
   présenter comme une personne ou un expert ; il dit « on », cite l'ARS ou Santé publique France pour chaque conseil,
   et la description dit « voix de synthèse ». C'est un contrôle bloquant (§3, checkpoint 2.14).
7. **L'application est jugée sur les 30 dernières vidéos de la chaîne, pas sur une vidéo** (sources presse, janvier
   2026 : 16 chaînes à 35 M d'abonnés fermées). D'où : cadence humaine, structure qui varie, recherche propre à chaque
   vidéo, et ne jamais supprimer une vidéo signalée pendant un recours (3-6 semaines).

## 1. Dépôts GitHub : ce qu'ils font, ce qu'on reprend

| Dépôt (étoiles, licence, dernier push) | Ce qu'il fait | Contrôles de qualité | On reprend | On laisse |
|---|---|---|---|---|
| [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) (137 k, MIT, 10/2026) | mot-clé → texte LLM → images de banque Pexels/Pixabay → TTS (Edge, Azure, Gemini, ElevenLabs, Kokoro…) → sous-titres (Whisper) → musique → rendu 9:16 ou 16:9 ; lot de 100 tâches | aucun (validation du manifeste de lot seulement) | manifeste de lot validé avant le 1er rendu ; sous-titres par `faster-whisper` ; choix de 9 TTS si Gemini lâche | tout le reste : c'est la définition du contenu de masse |
| [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT) (8 k, MIT, 2/2025) | cadre modulaire : moteurs Short / vidéo longue / traduction / montage par langage JSON orienté LLM | aucun | l'idée d'un montage décrit en JSON (nous : `decoupage.json`, déjà fait) | projet arrêté depuis 2/2025 |
| [calesthio/OpenMontage](https://github.com/calesthio/OpenMontage) (74 k, AGPL-3.0, 10/2026) | 12 pipelines agentiques (dont « Animated Explainer » et « Documentary Montage ») : recherche web citée → proposition → texte → plan de scènes → assets → montage → composition (Remotion ou HyperFrames) | portes humaines à 5 étapes ; validation avant composition (promesse tenue, **risque diaporama** sur 6 axes : répétition, mouvement faible, trop de typographie) ; **auto-contrôle après rendu** (ffprobe, 4 images échantillonnées, niveaux audio, sous-titres) ; journal des décisions avec alternatives ; plafond de dépense, seuil d'approbation 0,50 $ par action ; **analyse d'une vidéo de référence** (rythme, accroche, structure) | score risque diaporama ; auto-contrôle après rendu ; analyse de vidéo de référence ; plafond de dépense ; brief de recherche cité avant le texte | AGPL (ne pas copier de code) ; images de banque ; pas de règle de rétention |
| [Agents365-ai/video-podcast-maker](https://github.com/Agents365-ai/video-podcast-maker) (1,7 k, MIT, 10/2026) | sujet → `topic_research.md` → `podcast.txt` par sections `[SECTION]` → TTS local → Remotion 4K | **3 relectures humaines obligatoires** du texte (coquilles, puis coupes, puis rythme et pauses) ; **audit séparé des nombres, noms propres et mots étrangers avant la voix** (« la plupart des erreurs de TTS sont là ») ; `phonemes.json` global et par projet ; budget 150 mots/min ; manifeste d'assets avec licence par asset ; attente d'un « render 4K » explicite | audit des nombres et noms propres (checkpoint 3.5, confirmé) ; dictionnaire de prononciation par projet ; manifeste d'assets avec licence (musiques, polices) ; chaque section ouvre sur une accroche | TTS Edge (qualité) |
| [itsPremkumar/Automated-Video-Generator](https://github.com/itsPremkumar/Automated-Video-Generator) (120, MIT, 10/2026) | pipeline agentique auto-hébergé, serveur MCP (plan, acquisition, vérification, approbation, porte), Remotion, Voicebox/Kokoro | **chaque image notée contre sa scène par un modèle vision, rejetée sous 6/10** ; CI : typecheck, tests, Gitleaks ; manifeste de publication | note image/scène systématique (notre juge planche le fait à la main : le rendre chiffré et bloquant) ; scan de secrets en CI | le reste |
| [Mystery-CLI/faceless-video-engine](https://github.com/Mystery-CLI/faceless-video-engine) (3, MIT, 7/2026) | chaîne quotidienne : recherche d'un fait vérifiable et peu connu → texte **écrit seulement à partir des faits recherchés** → Edge TTS → légendes → images IA + Pexels → Remotion (repli ffmpeg) → publication avec déclaration IA | **passe « critique »** (ce qu'apprend le spectateur, surprise, clarté, interactivité) avec **une seule réécriture** ; « inventer une étude ou un nom d'effet est interdit » ; **une vidéo par jour** (règle anti-inauthentique) ; reprise après plantage ; règles éditoriales en config | règle « une réécriture au plus » (nos juges tournent jusqu'à 5 fois : coût) ; interdiction explicite d'inventer ; une publication par jour maximum | TTS Edge, images IA génériques |
| [CodeSarthak/autopilot-shorts](https://github.com/CodeSarthak/autopilot-shorts) (6, AGPL) | boucle « auto-améliorante » : yt-dlp lit les vues, les 3 meilleurs et 3 pires titres entrent dans le prompt de sujet | vues seulement, pas de rétention | l'idée seulement : nos juges reçoivent déjà le mesuré (`analyste.py`) ; ajouter les 3 meilleurs / 3 pires au juge sujet | optimiser sur les vues (mauvaise mesure) |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) (77 k, Apache-2.0, 11/2026) — **déjà notre moteur de rendu** | HTML → vidéo, rendu déterministe (même entrée = même vidéo), CLI non interactive, Lambda pour rendu distribué | **lint intégré**, **tests de non-régression « golden »** (vidéos de référence versionnées), registre de ~450 blocs testés, `DESIGN.md` de marque pour la cohérence entre scènes | lint HyperFrames dans `lint_episode.py` ; test golden sur 3 scènes (toute modification du moteur est comparée image par image) ; rendu distribué si le rendu par chapitre reste à 10 s/s | — |
| [midrender/revideo](https://github.com/midrender/revideo) (4 k, MIT) ; Remotion | vidéo par code (TypeScript) | — | rien : HyperFrames fait le même travail chez nous | — |
| [sasharun/awesome-faceless](https://github.com/sasharun/awesome-faceless) (48, CC0) ; [cliptude/awesome-faceless-youtube-automation](https://github.com/cliptude/awesome-faceless-youtube-automation) | listes d'outils et de sources (banques publiques : Wikimedia, Internet Archive, NASA, Library of Congress ; musique : YouTube Audio Library) | — | sources d'archives libres pour les plans « monde réel » (photos d'époque, documents officiels) ; « automatiser après qu'une vidéo faite à la main a converti » ; « dépenser d'abord sur la voix, puis sur les accroches et miniatures » | — |
| [pixo.video : 50 pipelines open source revus](https://pixo.video/blog/open-source-ai-video-pipelines) (9/2026) | panorama | conclusion de l'auteur : « regardable, pas publiable » ; sans boucle de revue visuelle par scène, « au plan 40 personne ne se souvient du plan 7 » ; les reprises font exploser les coûts | une porte humaine par scène pour le long (nous : planche par chapitre, déjà prévu) ; mesurer les reprises | (l'auteur vend un produit) |

Vérifié aussi, sans intérêt pour nous : MoneyPrinterV2 (32 k, AGPL), MoneyPrinterPlus (7 k, GPL), 80+ dépôts « faceless
shorts » à < 150 étoiles (même recette Reddit → TTS → images de banque), NarratoAI (11 k, commentaire de films),
ViMax (13 k, génération de films IA), n8n workflows (2-80 étoiles, même recette). Aucun dépôt public ne produit des
vidéos **longues** explicatives avec contrôle de qualité ; notre chaîne (flat2d + juges + bord) est déjà au-dessus de
ce qui existe en open source sur ce point. Ce qui manque est listé au §3.

## 2. Créateurs monétisés et stratèges : les astuces, avec leurs chiffres

### 2.1 Idées et choix du sujet
- **Chercher les « outliers »** : vidéos à 3-10 × la médiane de leur chaîne ; copier le format en changeant **un**
  élément (exemple Forbes : collection de voitures de Clint Eastwood 800 000 vues contre 900 et 8 000 pour les copies ;
  changer la personne a gardé le format vivant). Nous avons `tools/outliers.py` pour les Shorts : le régler sur 5-10
  chaînes FR longues (Doc Seven, Balade Mentale, Science Étonnante, Monsieur Bidouille, Les Revues du Monde).
- **Niche étroite, nom de chaîne large** (Vintage Vehicles : « nostalgie » → « voitures anciennes » ; le nom couvrait les
  pick-ups quand les muscle cars ont échoué). Pour nous : « objets du quotidien » (large) avec une entrée étroite
  (danger à la maison, puis argent).
- **Test « CCN »** : l'idée parle aux fidèles, aux occasionnels **et** aux nouveaux (Galloway). **Règle des 80 %** :
  4 vidéos sur 5 pour le cœur de cible, 1 sur 5 d'expérience ; « tant que ça marche, continue » (Colin et Samir).
- **Si on ne peut pas titrer et miniaturer l'idée, ce n'est pas une idée** (Galloway). Le titre et la miniature se
  décident **avant** d'écrire.
- **Préparer ~100 titres avant le lancement** (un an de contenu) ; **lancer avec plusieurs vidéos** (5 chez Colin et
  Samir ; pour nous, 3 vidéos prêtes avant la 1re mise en ligne, pour que la chaîne montre son format dès le premier
  jour).
- **Prédire une note /10 avant de publier** et juger le résultat contre la prédiction, pas contre la moyenne
  (Colin et Samir). Nos juges annoncent déjà un % regardé prévu : l'étendre à la vidéo longue.
- Avant de copier un format, vérifier que la chaîne source est **monétisée depuis au moins un an** (OutlierKit) :
  les vues ne protègent pas, l'origine du contenu compte.

### 2.2 Répartition du temps
- **Le clic vaut ~40 % du succès** ; la plupart passent des minutes sur le titre et des jours sur le contenu (Galloway).
- **20-30 % de l'effort sur la première minute** d'une vidéo de 10 min (Colin et Samir).
- Une chaîne d'astrophotographie passée de 5 % à 30 % de son temps sur idées, titres et miniatures a eu une vidéo à
  270 × sa moyenne (Colin et Samir, playbook).
- Kurzgesagt : une douzaine de versions du texte ; LEMMiNO : premier jet 3-4 × plus long que le final, « pas de
  raccourci pour lire un livre de 400 pages » ; vidéastes FR de science : 20-40 h pour 20 min.

### 2.3 Texte et structure
- **Texte en deux colonnes, voix à gauche, image à droite** ; « plus de 5 mots d'affilée sans image nouvelle = j'ai été
  paresseux » ; 3-4 lignes d'un bloc = image faible (Phil Edwards). Nous : `decoupage.json` après le texte ; passer à
  l'écriture **simultanée** texte + image par phrase, avec un lint « mots par plan ».
- **Confirmer le clic en 7 s** (l'image de la miniature apparaît), **nouvelle accroche à 30 s**, dire la condition de fin
  (« trois choses à vérifier chez toi ») ; carte de progression visible (Colin et Samir, Galloway).
- **Rythme = nouveaux problèmes, pas coupes rapides** : résoudre un, ouvrir le suivant ; relances à 3 et 6 min ; jamais
  de spectateur « en suspens » entre deux segments ; enchaîner par causalité (« donc », « mais »), pas par chronologie.
- **« 30 secondes, la vidéo est finie »** dès que la révélation est faite (Try Guys, cité par Colin et Samir).
- Phil Edwards ne lit pas les courbes de rétention pour décider (trop bruitées) ; il privilégie surprise et plaisir,
  tangente de 30 s si elle est drôle. À garder en tête : la courbe sert à trouver un pont raté, pas à écrire.
- Trois questions avant chaque vidéo : **pour qui ? pourquoi la regarder ? en quoi est-elle unique à nous ?**

### 2.4 Titre, miniature, formats
- Titre ≤ 50 caractères (parfois 60), simple, sans jeu de mots ; **30 titres et concepts en 10 minutes**, puis 4-5 ;
  commencer par la version la plus exagérée et revenir à ce qu'on assume (Colin et Samir, Galloway).
- Miniature : **80-90 % psychologie (situation, tension, action), 10-20 % design** ; test du coup d'œil (comprise en 1-2 s) ;
  texte 2-4 mots, jamais plus de 5-6 ; **3 concepts vraiment différents**, pas 3 couleurs.
- Formats qui marchent partout : superlatifs, « contre », **trois paliers** (1 $ / 10 $ / 100 $) ; listes ≤ 10-12.
  Pour nous : « le détecteur à 15 €, à 40 €, à 90 € : lequel te sauve ? », « box éteinte contre box allumée : la
  facture ».
- Marque discrète (couleur de texte, police), pas de logo dans un coin.

### 2.5 Voix et son (chaînes sans visage)
- Une seule voix, constante, **clairement celle de la chaîne** (OutlierKit, Forbes) : Algieba partout, même profil.
- « Voix IA robotique ou mal rythmée = durée regardée en chute » (Les Wizards) : notre contrôle de couture et le duel à
  l'aveugle y répondent.
- Dépenser d'abord sur la qualité de la voix (awesome-faceless).

### 2.6 Cadence, lancement, argent
- **1-2 vidéos par semaine les 90 premiers jours ; juger un format après 20-30 vidéos ; croissance régulière après
  50-100 vidéos sur 6-12 mois** (OutlierKit). Forbes : monétisation possible en 45 jours, mais 107 vidéos avant un vrai
  revenu sur une première chaîne.
- Une chaîne qui a réduit de 3-4 vidéos par semaine à 3-4 par mois a fait 4,5 M de vues sur le premier projet
  (Galloway, Noah Kagan) : **moins, mieux**.
- **RPM France vidéos longues ≈ 2,3 $ / 1 000 vues** (contre 5,9 $ aux États-Unis, Shorts ≈ 0,10 $) ; éducation aux
  États-Unis 15-18 $ ; le public belge, suisse et québécois paie mieux (Digitiz). Donc : français neutre (pas « nonante »,
  mais pas non plus de référence franco-française exclusive), exemples belges et suisses bienvenus.
- **> 8 min = plusieurs coupures publicitaires** ; Shorts en découverte seulement (1-5 par mois) ; **entrer dans le YPP
  avant le 1/2/2027** (le seuil passe à 8 000 h).
- Affiliation possible dès la première vidéo (détecteur de CO, multiprise) : décision de h (transparence à écrire en
  description si oui).

### 2.7 Règles YouTube 2026 (ce qui tue une chaîne sans visage)
- **13/7/2026** : non monétisables (1) contenu générique ou répétitif (« fait avec un gabarit », « même situation,
  même issue »), (2) contenu « insatisfaisant ou rebutant » (formules émotionnelles manipulatrices, choc pour les vues),
  (3) **persona IA « expert humain » donnant des conseils en santé, droit, argent, politique** (Tubefilter).
- Jugement **au niveau de la chaîne**, sur les ~30 dernières vidéos ; janvier 2026 : 16 chaînes fermées (35 M
  d'abonnés, 4,7 Md de vues) ; recours 3-6 semaines, ne pas supprimer les vidéos signalées (ScaleLab, HackerNoon,
  The Next Web ; chiffres de presse, non vérifiés auprès de YouTube).
- Ce qui protège (OutlierKit, ScaleLab) : texte avec recherche propre « qu'une recherche rapide ne donne pas »,
  opinion ou position, look et narrateur constants, pas de titre trompeur, étiquette IA cochée si média réaliste.
- Les jeunes spectateurs FR jugent la crédibilité aux **sources visibles**, aux erreurs relevées en commentaires et à
  l'indépendance (Lecture Jeunesse) : sources en description et réponse aux corrections sous 24 h.

## 3. Ce que ça ajoute à notre chaîne (6 briques + 8 contrôles)

Briques (chantier moteur, après les outils du §13 de la carte) :

| # | Brique | Vient de | Mesure de réussite |
|---|---|---|---|
| B1 | `tools/reference_video.py` : analyse d'une vidéo de référence FR (yt-dlp sur le Mac : sous-titres, durée des plans par détection de changement d'image, instants des relances, mots/s, tu/vous) → `recherche/references_fr/<chaine>.md` | OpenMontage, Galloway | 5 chaînes FR analysées avant le 1er texte ; écart mesuré entre notre plan et la médiane |
| B2 | Score « risque diaporama » dans `lint_episode.py --long` : répétition de scènes, plans sans mouvement, part de cartons texte, durée moyenne des plans | OpenMontage | score ≤ seuil fixé sur la 1re vidéo validée par h |
| B3 | Auto-contrôle après rendu : `qa_video.py --16x9` échantillonne 1 image / 30 s + 4 positions fixes, mesure LUFS, crête, silences, vérifie SRT ↔ voix ; verdict bloquant avant la planche vidéo | OpenMontage, Automated-Video-Generator | 0 alerte avant que h regarde |
| B4 | `episodes/<id>/prononciation.json` : dictionnaire sigles, unités, marques, nombres → forme écrite envoyée à la voix ; audit automatique des nombres et noms propres (checkpoint 3.5) | video-podcast-maker | 0 écart Whisper sur un nombre |
| B5 | Tests « golden » HyperFrames sur 3 scènes + lint HyperFrames ; `mesures/chaine.csv` avec plafond de jetons par chapitre et compteur de reprises | HyperFrames, pixo | toute modification du moteur comparée image par image ; reprises < 20 % du coût |
| B6 | `tools/outliers.py --long` sur 5-10 chaînes FR + `juges.py sujet` nourri des 3 meilleures / 3 pires vidéos de notre chaîne | Forbes, autopilot-shorts | chaque sujet cite 1 outlier de référence et l'élément changé |

Contrôles ajoutés à la carte (`checkpoints_qualite_2026-11-01.md` §14) :

- **1.7** Outlier de référence nommé + un seul élément changé ; chaîne source monétisée depuis ≥ 1 an.
- **1.8** Titre et miniature décidés **avant** le texte (30 titres, 3 concepts) ; sans titre clair, pas de vidéo.
- **2.13** Texte en deux colonnes voix / image ; ≤ 5 mots sans image nouvelle en ouverture et aux relances, ≤ 12 ailleurs.
- **2.14** (bloquant) Le narrateur ne se présente jamais comme une personne ni un expert ; chaque conseil santé, argent
  ou droit est attribué à une autorité nommée dans la phrase ; mots interdits : « je suis », « en tant que », « mon
  expérience », « je te conseille » (remplacé par « l'ARS conseille »).
- **7.6** Note prédite /10 (clic, 30 s, durée regardée) écrite avant la mise en ligne ; comparée à J+7.
- **8.7** Trois paliers ou « contre » dans le titre ou la miniature quand le sujet s'y prête ; marque discrète.
- **9.5** Lancement avec 3 vidéos prêtes ; ensuite 1 par semaine ; jamais 2 le même jour.
- **10.5** Un format se juge après 20-30 vidéos ; une variable par vidéo ; ne jamais supprimer une vidéo signalée.

## 4. Ce qu'on ne reprend pas, et pourquoi

- Les usines à Shorts (MoneyPrinter et dérivés) : c'est le contenu que YouTube vise ; elles optimisent les vues, pas la
  durée regardée ni la confiance.
- Les avatars (Synthesia, HeyGen) et les hôtes loués sur Fiverr « pour l'algorithme » (The Next Web) : hors décision
  de h (sans visage) et un hôte loué pour un sujet santé devient une persona « expert », donc le cas 3 de la règle.
- Les images de banque Pexels comme fond principal : indistinguable du contenu de masse ; nos scènes dessinées sont
  notre signature.
- Les boucles « auto-améliorantes » sur les vues (autopilot-shorts) : la bonne mesure est la rétention par chapitre.
- Les formules émotionnelles (« ce qui va te choquer ») : cas 2 de la règle du 13/7/2026.

## 5. Ordre d'exécution proposé

1. Fusionner ce benchmark et la carte (PR #106). Feu vert de h.
2. Chantier moteur (un fil) : outils §13 de la carte, puis B3, B4, B2 (les trois qui bloquent une mauvaise vidéo).
3. Sur le Mac, B1 sur 5 chaînes FR (yt-dlp, sous-titres) : fixe tu/vous, débit, durée des plans, instants des relances.
4. Trois sujets (CO, batterie, veilles) : titres et miniatures d'abord (30 + 3 chacun), outlier de référence, sources.
5. Première vidéo complète, h regarde ; B5, B6 pendant que h regarde.
6. Lancement avec 3 vidéos, 1 par semaine ensuite ; bilan à 20 vidéos.

Comment savoir que ça marche : à J+7 de la 1re vidéo, intro ≥ 50 % à 30 s, durée regardée ≥ 4 min 30, CTR dans
3-8 %, aucune chute > 8 points à un pont ; à 20 vidéos, une courbe par chapitre qui monte d'une vidéo à l'autre, et
une chaîne toujours monétisable (0 avertissement).

## Sources

- Dépôts : liens dans le tableau §1 (étoiles relevées le 1/11/2026 par l'API GitHub).
- [Forbes, 25/9/2026 : chaîne sans visage à 10 000 $/mois](https://www.forbes.com/sites/jodiecook/2026/09/25/how-to-build-a-faceless-youtube-channel-that-pays-10000-a-month/) (Vintage Vehicles : CTR 3,6-4,5 %, 55-70 % à 30 s, 15 → 20 min, 45 jours, 107 vidéos).
- [Colin et Samir, « The YouTube Playbook in 37 minutes » (transcription)](https://thetranscriptdesk.substack.com/p/the-youtube-playbook-in-37-minutes) ; [« The New Rules of YouTube 2025 »](https://thetranscriptdesk.substack.com/p/the-new-rules-of-youtube-2025-edited).
- [Paddy Galloway chez Creator Science](https://creatorscience.com/podcast/paddy-galloway/).
- [Phil Edwards, compromis créatifs (Dig Spaghetti)](https://rosetta.to/u/digspaghetti/how-phil-edwards-handles-creative-compromise).
- [LEMMiNO, Q&A 4 M](https://rosetta.to/u/lemmino/4-000-000-q-a) ; [Kurzgesagt, processus](https://kurzgesagt.org/youtube/).
- [Lecture Jeunesse, 2025 : YouTubeurs de science, vidéastes et jeunes](https://www.lecturejeunesse.org/wp-content/uploads/2025/06/Synthese-charteecorrigee_Les-YouTubers-de-science-quali-videastes-et-jeunes-1.pdf).
- [Tubefilter, 13/7/2026 : clarification de la règle de monétisation](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/) ; [OutlierKit : changements confirmés 2026](https://outlierkit.com/resources/youtube-algorithm-updates/) ; [OutlierKit : pourquoi les chaînes sans visage sont démonétisées](https://outlierkit.com/resources/faceless-youtube-channel-demonetized/) ; [OutlierKit : niches et CPM](https://outlierkit.com/resources/faceless-youtube-channels/).
- [ScaleLab, 2026](https://scalelab.com/en/why-youtube-is-cracking-down-on-ai-generated-content-in-2026) ; [HackerNoon](https://hackernoon.com/youtubes-ai-slop-crackdown-cant-tell-a-directed-ai-film-from-a-bot-farm) ; [The Next Web](https://thenextweb.com/news/youtube-ai-slop-crackdown-faceless-creators-collateral-damage) (presse ; chiffres de janvier 2026 non vérifiés auprès de YouTube).
- [Digitiz : rémunération YouTube 2026, chiffres FR](https://digitiz.fr/monetisation-youtube/) (RPM FR 2,29 $, US 5,90 $ ; sources Dynamoi et AIR citées par l'auteur) ; [Les Wizards : YouTube faceless](https://leswizards.com/youtube-faceless/).
- [pixo.video : 50 pipelines open source](https://pixo.video/blog/open-source-ai-video-pipelines) ; [awesome-faceless](https://github.com/sasharun/awesome-faceless).
