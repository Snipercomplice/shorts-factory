# @voiture.expliquee : tout ce qu'il fait et que nous ne faisons pas (19/11/2026)

Demande de h (19/11 15:08Z) : « analyse scrupuleusement tout ce qu'il fait qu'on fait peut-être pas. Tu négliges des
points qui sont peut-être primordiaux. » Fil « Appliquer le contenu du Reel jugé capital ». Lecture seule sur nos
règles : rien ne change sans h. Planches : `/mnt/project-files/recherche/voiture_expliquee_ecarts/`
(`ouv_paires.jpg` 0-3 s lui / nous, `full_hits.jpg` ses deux plus gros Reels en entier, `covers.jpg`, `nous.jpg`).
Vidéos non conservées (contenu d'autrui). Ne jamais traduire ni revoicer ses scripts.

## Matériel
- **Lui** : ses 7 plus gros Reels (516 k à 3,7 M lectures de grille) et 5 ratés (10-22 k), téléchargés par l'embed
  public, transcrits (faster-whisper small), coupes (ffmpeg scene > 0,3), volume (EBU R128), images à 2 i/s sur 0-3 s
  et à 0,3-0,5 i/s sur tout le film, couvertures, légendes. Les commentaires ne sont pas exposés par l'embed.
- **Nous** : nos versions des mêmes sujets (`en_ep14_coasting` 1,8 k, `en_ep32_parkclunk` 3,1 k, `en_ep61_blowout`
  3,9 k) et trois Reels récents (second frein 35 k, volant v2 35 k, lave-glace 2,4 k à H+4).

## Les mesures, côte à côte
| | Lui, 7 succès | Lui, 5 ratés | Nous, 6 films |
|---|---|---|---|
| Durée | 30-70 s (médiane 46) | 34-58 s | 22-32 s (médiane 29) |
| Mots | 104-274 (médiane 173) | 144-220 | 66-88 |
| Débit | 3,5-4,3 mots/s (français) | 3,9-4,4 | 2,7-3,3 (anglais) |
| Voix dès | 0,0 s | 0,0 s | 0,0-0,7 s |
| Coupes franches | 0 à 12 (les deux plus gros : **0**, caméra continue) | 0 à 15 | 1 à 11 |
| Volume | −14,1 LUFS | −14,1 | −13,9 à −14,4 |
| Fin | « Envoie ça à… » + feuille de partage montrée + « abonne-toi » + page du profil montrée | idem | envoi dit (gabarit, pince) ou question en légende ; jamais d'abonnement |

**Dans son compte, succès et ratés ont exactement la même forme** (débit, durée, coupes, fin, voix). Ce qui les sépare
est le sujet : les succès sont un geste quotidien où le réflexe du spectateur est faux (point mort, fermeture éclair,
P / frein à main, buée, chauffage) ou une urgence où il doit agir (pneu, moteur qui s'emballe) ; les ratés sont un
conseil d'achat (diesel en ville), un rappel connu (pression des pneus), un voyant, deux règles du code (rond-point,
appel de phare). **Mais sa médiane est de 226 500 lectures, la nôtre d'environ 3 000.** La forme fixe le niveau du
compte ; le sujet fait varier autour. Nous avons optimisé le sujet à l'intérieur d'un niveau bas : c'est le point que
h pressentait.

## Les écarts, du plus probable au moins probable
Poids = part probable de l'écart de niveau entre ses Reels et les nôtres. Confiance entre parenthèses.

### 1. L'image : scènes riches, en couleur, de jour, avec un conducteur (poids fort, confiance moyenne)
- **Lui** : décors illustrés détaillés (voiture sur route de montagne, conducteur en pull orange au volant, 0,0 s du
  point mort ; rue en pente vue du siège, P / frein à main 0,0 s) ou **3D en volumes simples avec caméra qui se
  déplace** (fermeture éclair, 0-46 s sans une coupe). Couleurs saturées, ciel, herbe, ciel rose du soir. Coupes
  techniques très dessinées (piston, injecteur, calculateur, 6-20 s du point mort). Médaillon zoomé sur le geste
  (main sur le levier, 0,5 s).
- **Nous** : fond sombre presque monochrome, objets isolés en gros plan dessinés en Canvas, peu de décor, pas de
  personne (planche `nous.jpg`). Nos « patterns gagnants » du 17/11 (nuit, aucun visage, aucun décor de jour à 0-3 s)
  ont été tirés de **nos** Reels, tous à bas niveau ; ses succès font l'inverse sur les trois points. Ces règles
  sont peut-être un artefact de notre propre échantillon.
- **Automatisable** : la 3D en volumes simples (Three.js, gratuit, caméra et voitures en code) oui, c'est exactement
  ce qu'il fait pour la fermeture éclair. Les illustrations détaillées viennent sans doute d'un générateur d'images
  (« vidéo réalisée avec l'aide de l'IA ») : nos générateurs gratuits sont exclus depuis le 11/11 ; à rouvrir seulement
  si h le décide, licence lue.

### 2. La densité : il explique le mécanisme, 45 s et 170 mots (poids fort, confiance moyenne)
- **Lui** : situation → « ça paraît logique » → **pourquoi c'est faux, montré dans la machine** (le moteur doit tourner
  seul, l'injecteur, « un demi-litre à un litre par heure », la coupure d'injection, « zéro ») → le bon geste → un
  bonus (« en prime, le moteur freine ») → envoi. Chiffre et source dits (« dans le Minnesota, ils l'ont mesuré :
  jusqu'à 40 % »).
- **Nous** : 28 s figées par le gabarit, 66-88 mots, mécanisme résumé en une phrase ou absent. Notre durée moyenne
  regardée est de 13-17 s ; on ne sait pas si la sienne est plus longue (non exposée), mais un film de 45 s qui
  retient la moitié du temps donne plus de temps regardé qu'un film de 28 s.
- **Automatisable** : oui (script et animation par scènes).

### 3. L'ouverture : la croyance du spectateur posée comme une question, puis validée (poids moyen, confiance moyenne)
- **Lui** : « Descendre au point mort pour économiser du carburant ? Ça paraît logique. » ; « Le P ou le frein à main ?
  Lequel en premier ? » avec la main qui hésite entre les deux étiquettes « 1er ? » ; « Tu fais la queue sagement…
  resquilleur ? » ; « Ton moteur s'emballe… tu fais quoi ? ». Le spectateur se reconnaît et répond dans sa tête.
- **Nous** : affirmation (« Coasting downhill in neutral burns more gas than… », ep14 0-3 s) ou « …right? ».
  Notre propre corpus le disait déjà : « 1re phrase = question au spectateur sur sa situation » sépare les Shorts qui
  explosent (15 % contre 9 %, p = 0,014). On ne l'a pas appliqué.
- **Automatisable** : oui (porte de script).

### 4. Une jauge chiffrée à l'écran du début à la fin (poids moyen, confiance moyenne)
- **Lui** : compteur de consommation « 0,0 l/h » vert → « 0,8 l/h » rouge dès 1 s au point mort, « ? l/h » pendant
  l'explication, « 0,0 l/h » géant à 20 s ; rapport engagé affiché en permanence. Dans « Plus de freins » : vitesse qui
  monte de 59 à 83 km/h puis redescend à 2. Le spectateur suit un chiffre qui doit changer.
- **Nous** : T1-T7 prévoit une jauge de menace, mais elle est souvent abstraite (barre « pressure on the pin ») ou
  absente ; rarement un chiffre que le spectateur connaît (L/100, mph, $).
- **Automatisable** : oui.

### 5. Un sujet dont on discute (poids moyen, confiance faible)
- **Lui** : 1 197 commentaires sur le point mort, 696 sur la fermeture éclair (« resquilleur ? »), 409 sur le moteur
  qui s'emballe ; ses ratés en ont 2 à 9. Ses succès font réagir parce que beaucoup de gens font l'inverse.
- **Nous** : la recette interdit l'« accroche débat » ; le moteur à sujets a bloqué la fermeture éclair (porte
  UNIVERSEL). Nos meilleurs Reels ont 1-2 commentaires.
- **Automatisable** : la note de sujet peut compter « beaucoup font l'inverse et le défendraient » ; décision de h.

### 6. Une seule identité, deux Reels par jour depuis le premier jour (poids moyen, confiance faible)
- **Lui** : 36 Reels en 18 jours, même voix, même habillage, mêmes fins, mêmes heures (11:00-19:30 UTC, déjeuner et
  soir en France).
- **Nous** : en un mois sur le même compte, hologrammes, raton laveur, papa, Shorts à voix, gabarit, pince, volant v2 ;
  rythme et heures changeants (gel, tests). L'algorithme a plus de mal à savoir à qui nous montrer.
- **Automatisable** : oui, c'est une décision de rythme et de format (h).

### 7. Une couverture dessinée (poids faible à moyen, confiance moyenne)
- **Lui** : depuis le 13/11, chaque Reel a une couverture : grosse question en capitales (« LE P OU LE FREIN À MAIN EN
  PREMIER ? », « RESQUILLEUR ? », « PARTIE 2 : FIXE OU CLIGNOTANT ? »). Sa grille de profil se lit comme un catalogue.
- **Nous** : aucune couverture choisie (`cover_url` absent de nos publieurs) : l'image de départ.
- **Automatisable** : oui (une image par Reel + paramètre de l'API).

### 8. L'abonnement demandé, montré, et des suites (poids faible sur les vues, moyen sur les abonnés ; confiance faible)
- **Lui** : « abonne-toi pour plus d'astuces auto » + sa page de profil à l'écran avec le bouton (42 s fermeture
  éclair) ; « T'es en manuel ? Abonne-toi, la partie 2, c'est pour toi » (49 s P / frein à main) ; légendes « Partie 2 ».
- **Nous** : jamais. Notre corpus YouTube voyait l'appel à s'abonner plus souvent dans les flops (15 % contre 9 %,
  p = 0,12, non significatif) : effet probable sur les abonnés, pas sur les vues.
- **Automatisable** : oui.

### 9. L'envoi montré (poids faible, confiance faible)
- **Lui** : un téléphone à l'écran avec la feuille « Partager », des contacts, un doigt qui appuie sur « Envoyer »
  (26-28 s du point mort), pendant qu'il dit « Envoie ça à celui qui… ».
- **Nous** : dit dans le gabarit et la pince, jamais montré.
- **Automatisable** : oui (une scène réutilisable).

### 10. Les sous-titres en haut (poids faible, confiance faible)
- **Lui** : 2-4 mots à la fois, en capitales, **dans le tiers haut** de l'image, mot clé dans un rectangle de couleur.
  Le bas reste libre pour l'image et l'interface d'Instagram.
- **Nous** : tiers bas (≈ 75 % de la hauteur), au-dessus de l'interface.
- **Automatisable** : oui (réglage du gabarit de sous-titres).

### 11. La légende (poids faible, confiance faible)
- **Lui** : accroche + « Regarde jusqu'au piège de la fin 👇 », le fond du film en liste ✅, la source (« Chiffres :
  MnDOT »), « simulation illustrative », envoi, abonnement, mention IA, 3-10 mots-dièse en français.
- **Nous** : accroche, une phrase de fond, « Dad's trick », question oui / non, source, 5 mots-dièse.
- **Automatisable** : oui.

### Non actionnable ou inconnu
- **Langue et marché** : français ; nous visons les États-Unis (33 % de notre public). Il peut y avoir moins de
  concurrence en français : le facteur le plus sérieux que nous ne pouvons pas tester sans changer de langue.
- **Voix** : masculine, synthétique, tutoiement ; nous : Kore, féminine. Effet inconnu.
- **Durée regardée, partages, enregistrements** : non exposés pour lui.

## Ce qu'il ne fait pas mieux que nous
Voix dès 0,0 s, mot clé coloré, coupe technique, envoi dit, source dite, volume −14 LUFS : nous le faisons aussi.
Ses ratés ont tout cela et restent à 10-22 k : ces traits ne suffisent pas, ils accompagnent.

## Proposition de test (décision de h, aucune règle changée)
Un Reel « forme voiture.expliquee » sur un sujet qu'il a prouvé et que nous avions raté (point mort ou P / frein à
main), réécrit par nous : 40-50 s, ouverture « croyance en question + ça paraît logique », mécanisme montré, jauge
chiffrée du début à la fin, décor de jour en 3D simple (Three.js) ou en 2D colorée, sous-titres en haut, couverture
dessinée, fin envoi montré + abonnement. Comparé à notre version d'origine (1,8 k / 3,1 k) : un écart ≥ ×5 à H+24
désignerait la forme ; moins de ×2, la langue et le marché. Écarts 1 à 4 et 7 automatisables dans la chaîne actuelle,
sauf les illustrations détaillées (générateur d'images exclu).
