# Audit complet « Under the Hood » — état au 16/11/2026

Document autonome, écrit pour un relecteur qui ne connaît rien du projet (Gemini Pro). Il décrit le but, la chaîne de production, la méthode éditoriale, tous les chiffres publiés, ce qui est bloqué, les règles du propriétaire, puis les questions auxquelles on n'a pas de réponse. Rédigé par Claude (l'IA qui produit les vidéos) le 16/11/2026 vers 01 h 30, heure de Paris.

## 0. Comment lire ce document

Chaque affirmation porte un statut :

- **[F] Fait vérifié** : chiffre lu dans l'API Instagram, une capture d'écran du propriétaire ou un fichier ; source indiquée.
- **[O] Observation** : constat sur nos propres données, petit effectif (n ≤ 5), aucune causalité établie.
- **[H] Hypothèse** : explication plausible, non testée, ou affirmation d'une source extérieure.
- **[R] Règle** : décision du propriétaire, appliquée telle quelle.

Vocabulaire :
- **h** : le propriétaire du projet (Belgique, francophone). Il décide de tout ce qui est publié.
- **Claude** : l'IA qui choisit les sujets, écrit, dessine, monte et prépare la publication.
- **Vues** : compteur Instagram « vues » (lectures, revisionnages compris). **Portée** : comptes distincts touchés.
- **H+3, H+24, H+72** : âge du Reel en heures depuis sa sortie réelle sur Instagram.
- **‰ partages** : partages pour 1 000 vues. Le panneau Instagram compte, lui, en % des comptes touchés : on écrit l'unité à chaque fois.
- **Lot d'essai** : notre nom pour le premier groupe de comptes (non abonnés) auquel Instagram montre un Reel. Le mécanisme exact de l'algorithme n'est **pas** documenté publiquement ; ce que nous en disons est déduit de nos chiffres [H].

---

## 1. Résumé en douze lignes

1. **But** : une chaîne de Reels courts (23-35 s) en anglais, astuces auto « de papa » documentées, compte Instagram @underthehoodcars (et la Page Facebook liée), produite à plus de 90 % par une IA, à coût monétaire nul. [R]
2. **Volume** : 40 Reels publiés sur Instagram entre le 23/10 et le 15/11 (25 en Shorts à voix « flat2d » du 23/10 au 5/11, gel du 6 au 12/11, puis 13 films d'animation Canvas du 13 au 15/11, plus 2 Reels hors voiture). [F]
3. **Résultat dominant** : un plafond très net. Sur les 30 Reels qui ont au moins 20 h de relevés, **24 finissent entre 1 400 et 3 200 vues** ; la médiane est ≈ 2 100. [F]
4. **Trois sorties du plafond** : « dernière pince » (câbles de démarrage) **145 675 vues à H+24** ; « bouchon de vidange trop serré » 11 406 vues à H+192 ; « clé mains-libres morte » plus de 10 k selon h (non relevé). Un quatrième, « essence premium », monte à 4 313. [F, sauf la clé : déclaré]
5. Les flops ont reçu **en médiane 92 % de leurs vues dans les 3 premières heures** (de 55 à 99 %) : la décision de diffusion se prend tôt. [O]
6. **Abonnés** : 17 le 14/11, 62 après la pince (le 15/11). Presque toutes les vues viennent de non-abonnés. [F]
7. **La mesure automatique est aveugle depuis le 14/11 18:37 UTC** : aucun relevé n'est arrivé dans le dépôt depuis. Les 11 Reels publiés après ne sont mesurés que par des captures d'écran envoyées à la main. C'est le défaut opérationnel le plus grave du moment. [F]
8. **Publication** : automatique (GitHub Actions + un Mac en secours) d'après un fichier de statut ; un correctif du 15/11 a réglé le décalage Facebook/Instagram. Limites restantes : le cron GitHub ne se déclenche presque jamais (≈ 3 passages sur 30 planifiés le 15/11), et ne tourne pas du tout entre 23 h et 9 h UTC. [F]
9. **YouTube est à l'arrêt** (quota de l'intermédiaire d'envoi épuisé jusqu'au 28/11) ; **Facebook ne donne aucun chiffre** (permission de lecture manquante). Instagram est donc la seule plateforme mesurée. [F]
10. **Méthode éditoriale** : un filtre de sujet tiré des 3 succès (« geste que presque tout le monde fait + conséquence immédiate et visible + geste utile ») et une check-list de rétention de 10 points. Les deux sont fondés sur n = 3 et ont été réécrits plusieurs fois en 48 h. [F sur l'existence, H sur la validité]
11. **Cette nuit** : le Reel « ceinture qui se bloque » a été refusé par h avant publication ; un Reel concurrent au style graphique très proche fait 4,6 M de vues avec un sujet que notre propre filtre avait éliminé ; le Reel « écrous avant le cric » perd 22 points de rétention entre 3 et 14 s. [F]
12. **Question centrale** : pourquoi 9 Reels sur 10 restent dans le lot d'essai, et quels signaux mesurables font sortir les autres. Nous n'avons pas de réponse prouvée (§ 11).

---

## 2. Le projet

### 2.1 But et contraintes
- **Format** : Reel vertical 9:16, 23-35 s (un essai à 53 s refusé), anglais, sous-titré, voix de synthèse. [F]
- **Sujet** : « trucs et astuces malins documentés, de papa, vraiment utiles » sur la voiture. Chaque fait dit à l'écran est vérifié à une source primaire (manuel constructeur, norme fédérale américaine, organisme officiel). [R]
- **Public visé** : conducteurs anglophones ; aucune donnée démographique réelle n'a été lue (géographie, âge, sexe du public inconnus dans ce document). [F]
- **Coût** : aucun service payant (pas de générateur d'images ou de vidéos IA payant, pas de voix payante). Le coût se compte en jetons (tokens) Claude. [R]
- **Argent** : aucune source de revenu active. Constats du 2/11 : les liens des descriptions de Shorts ne sont pas cliquables ; le programme partenaire YouTube demande, pour les nouvelles chaînes à partir du 1/2/2027, 8 000 h de visionnage sur 365 jours ou 20 M de vues Shorts sur 90 jours ; la monétisation de contenu Facebook est sur invitation. [F au 2/11, à revérifier]

### 2.2 Les acteurs
| Qui | Rôle |
|---|---|
| h | choisit parfois le sujet sur une carte de 3 propositions, regarde le film fini, donne le feu vert écrit avec une heure, envoie les captures de stats |
| Claude (plusieurs sessions en parallèle, une par sujet) | sources, script, voix, dessin, son, montage, contrôle, préparation de la publication, analyse |
| Un Mac (MacBook Air de h, disque presque plein) | publication de secours toutes les 15 min, **relevé des statistiques**, transcription locale |
| GitHub Actions | publication sans le Mac (en théorie toutes les 30 min, en pratique au push) |
| Gemini (API Google, quota gratuit) | voix de synthèse, « lecture à l'aveugle » des images, juges consultatifs |

### 2.3 Chronologie
| Période | Ce qui s'est passé | Résultat |
|---|---|---|
| 19-22/10 | Création du dépôt, essais de voix, moteur de montage | — |
| 23/10-5/11 | **Ère 1** : 25 Shorts EN à voix, style « flat2d » (motion design 2D, personnage raton laveur), jusqu'à 5 par jour, sur YouTube, Instagram, Facebook | IG : médiane ≈ 2 100 vues ; un succès (bouchon de vidange, 11 k) |
| 31/10 | Constat YouTube : les 4e et 5e Shorts du jour font ≈ 20 vues à H+24-45 contre 1 100-3 000 pour les 3 premiers | règle « 3 par jour » |
| 2-3/11 | Premier audit extérieur ; essai contrôlé « accroche A contre S » lancé ; gel des nouveautés jusqu'au bilan du 16/11 | — |
| 6-12/11 | Aucune publication (gel, chaîne française longue en préparation) | — |
| 13-15/11 | **Ère 2** : films d'animation 2D en Canvas/JavaScript, un plan continu, sans personnage récurrent ; 13 Reels en ≈ 50 h (6 le 14/11, 5 le 15/11 en heure UTC) | un très gros succès (pince), un succès probable (clé morte), le reste au plafond ou inconnu |
| 15/11 | Nouvelle « mission » : Claude choisit seul sujet et angle, h juge le film fini ; méthode de rétention ; refus de 5 sujets ou films par h | — |

---

## 3. La chaîne de production d'un Reel (ère 2, en service)

| Étape | Outil | Où | Humain |
|---|---|---|---|
| 0. Choix du sujet | skill « cerveau éditorial » : ≥ 3 concepts comparés, critique d'un spectateur sceptique, filtre des succès, contrôle des doublons au catalogue, fiche de sélection écrite | cloud | h choisit sur carte après 2 refus de sujet |
| 1. Sources | lecture des sources primaires (manuels, normes FMVSS/49 CFR, Transport Canada, AAA…) avant toute voix | cloud | — |
| 2. Script | 60-90 mots ; check-list de rétention 10 points (§ 4.3) | cloud | — |
| 3. Voix | Gemini TTS, voix « Kore » (quota gratuit ≈ 10 par jour, repli sur un modèle plus ancien quand il est épuisé), puis resserrage des pauses (×1,1-1,25) | cloud | — |
| 4. Dessin et animation | un fichier HTML Canvas 2D par film, dessiné en code (bibliothèque commune d'objets : voitures, tableau de bord, pièces) ; rendu image par image dans un navigateur sans tête | cloud | — |
| 5. Son | enregistrements réels de la banque Mixkit (licence gratuite, sans crédit) et bruits de synthèse, posés sur la timeline exportée par l'animation ; mesure de sonie (−14 LUFS, crête ≤ −1 dB) | cloud | l'oreille de h tranche (Claude n'entend pas) |
| 6. Contrôle | détecteur d'images figées et de sauts, planches de 10 images/s autour des gestes, « lecture à l'aveugle » par Gemini (24 images muettes : l'histoire est-elle comprise ?) | cloud | — |
| 7. Exports | 4 fichiers (Instagram, Facebook, YouTube, TikTok) | cloud | — |
| 8. Livraison | film envoyé à h | — | **h regarde, refuse ou donne un feu vert écrit avec une heure** |
| 9. Publication | statut passé en « vidéo validée » avec une heure ; la tournée publie | GitHub / Mac | — |
| 10. Mesure | relevé automatique horaire pendant 8 jours (API Instagram) → fichier CSV dans le dépôt ; bilans H+3, H+24, H+72 dans une fiche d'expérience par Reel | **Mac seulement** | captures de h en secours |

**Coût mesuré [F]** : 55 k à 130 k jetons générés et 4 M à 23 M jetons relus (contexte) par film ; ≈ 60-95 k jetons générés pour les films du 15/11. Temps de rendu : quelques minutes par film. La limite réelle est le plafond de jetons par fenêtre de 5 h, pas l'argent.

**Ce qui n'est pas automatisé [F]** : le choix final (h) ; l'écoute ; le feu vert ; le relevé des stats quand le Mac est éteint ; les stats Facebook ; YouTube.

**Note sur la documentation [F]** : le mode d'emploi principal du dépôt (README) décrit encore la chaîne de l'ère 1 (découpage en plans, juges automatiques, validations « ok planche ») qui n'est plus celle utilisée pour les Reels Canvas. Un audit du 14/11 l'avait déjà relevé.

---

## 4. La méthode éditoriale

### 4.1 Le « cerveau éditorial »
Procédure écrite que Claude suit avant toute voix : partir de ce que le spectateur vit et croit, produire au moins 3 concepts réellement différents (dont un hors des mécanismes des 3 derniers Reels), les soumettre à un « spectateur sceptique » simulé, choisir et défendre, écrire les hypothèses mesurables **avant** publication, puis compléter la fiche à H+3/H+24/H+72. Une bibliothèque de 17 « mécanismes » (croyance renversée, défi A/B, urgence et escalade d'enjeu, voyager dans l'objet, donc/mais…) sert de répertoire, avec un statut par mécanisme (observé, essayé, tendance, règle). [F]

### 4.2 Le filtre de sujet (15/11 au soir)
Tiré des 3 Reels à plus de 10 k vues (pince, bouchon de vidange, clé morte) :
1. un **geste que presque tout le monde fait ou fera de ses mains** ;
2. une erreur qui a une **conséquence physique immédiate et visible** (étincelle, huile au sol, voiture qui ne démarre pas) : « l'urgence » ;
3. un **geste ou un procédé utile** à la fin ;
4. pas de doublon d'un Reel déjà publié.

Statut : [H], n = 3. Contre-exemple déjà connu : le Reel concurrent à 4,6 M (§ 7.2) n'a aucune conséquence immédiate à l'écran.

### 4.3 La check-list de rétention (10 points, avant la voix)
| # | Point | Statut |
|---|---|---|
| E1 | 0 s : un objet du spectateur, gros, un événement déjà en cours, un vrai son, ≤ 5 mots écrits | tendance |
| H1 | 0-2 s : la conséquence se montre, sans phrase de contexte | tendance |
| H2 | 2-4 s : ce que ça coûte, en une image | hypothèse |
| H3 | ≤ 5 s : une promesse **sans la réponse** | hypothèse |
| C1 | boucles : jamais zéro question ouverte avant les 3 dernières secondes, 2 boucles au plus, la dernière se ferme après 65 % de la durée | hypothèse |
| C2 | chaque temps est relié au précédent par « donc », « mais », « parce que », jamais « et puis » | règle de métier (scénaristes), non mesurée chez nous |
| C3 | une information nouvelle comprise toutes les 1-3 s, sans changer de lieu ; un silence de 0,3-0,6 s avant la réponse | hypothèse |
| A1 | motif d'envoi écrit : « X l'envoie à Y pour… » (protéger Y, trancher une dispute) | hypothèse |
| A2 | une vraie question laissée ouverte pour les commentaires ; jamais d'erreur volontaire | règle |
| S1 | ≤ 3 s entre la dernière réponse et la fin | hypothèse |

Principe affiché : « le sujet fixe la base, la structure multiplie » (même structure : pince 145 k, portière gelée 2,6 k). [O]

### 4.4 La grille tirée du compte @robertmckeaveney (conseils aux créateurs, 494 k abonnés)
Analyse de ses 66 Reels (médiane 295 k lectures, 16 au-dessus d'1 M). Ses règles, telles qu'il les énonce (ce sont **ses** affirmations, non vérifiées) [H] :
1. prendre un format qui marche et y mettre son sujet ;
2. une bonne accroche crée une question ; il ne doit jamais y avoir un moment sans question ouverte ;
3. Instagram compare chaque Reel à « ta vidéo typique » : 3 mauvais d'affilée font baisser la base, donc publier moins et mieux ;
4. republier un gagnant un mois plus tard avec une composante changée (il le fait : 2,3 M puis 1,8 M sur le même Reel republié).
Ce que nous en avons repris : enchaîner 2-3 questions, question visible dès 0 s, gabarit « lequel des deux ? » (testé avec l'âge des pneus). Pas encore appliqué : republier le bouchon de vidange vers le 4/12.

### 4.5 Grille de rétention (avant le 15/11)
Après la pince, comparaison de 8 scripts : la pince est la seule à combiner (1) une accroche-question sur un souvenir du spectateur sans la réponse, (2) une croyance validée puis renversée (« …right? »), (3) la solution après 70 % de la durée. Confiance ≈ 60 % que cela explique le décollage (le sujet, la saison, l'enjeu explosion et l'image jouent aussi). La règle « solution après 70 % » a été remplacée le 15/11 par « la dernière boucle se ferme après 65 % », parce que la clé morte donnait la solution dès la 2e phrase et a quand même passé 10 k. [O]

---

## 5. Publication

### 5.1 Fonctionnement [F]
- Chaque épisode a un fichier `statut.json` sur la branche principale du dépôt GitHub. Quand h donne le feu vert, Claude le passe en « vidéo validée » avec une heure de publication.
- Deux publieurs lisent ce fichier : un workflow GitHub Actions (planifié deux fois par heure de 9 h à 23 h UTC, et déclenché à chaque push) et une tâche planifiée du Mac (toutes les 15 min quand il est allumé). Le premier qui passe prend un verrou par plateforme ; l'autre voit le verrou.
- Instagram et Facebook partent par leurs API officielles (Instagram va chercher la vidéo à une adresse publique ouverte par un tunnel). YouTube passait par un service intermédiaire (Upload-Post).
- La question du public part en premier commentaire.

### 5.2 Correctif du 15/11 (décalage Facebook / Instagram) [F]
Problème : Facebook publiait tout de suite un créneau à moins de 10 min, Instagram attendait l'heure exacte. Un push à 22:29 pour un créneau à 22:30 publiait Facebook, pas Instagram, et comme GitHub ne lance qu'une petite partie de ses crons planifiés, aucun passage suivant ne venait : Instagram partait 20 min plus tard, ou pas du tout sans relance manuelle. C'est arrivé deux fois le 15/11.
Correctif : Instagram traite aussi comme échu un créneau à moins de 10 min ; le workflow GitHub attend dans le même passage un créneau Instagram à moins de 30 min (en relisant le statut avant l'envoi) ; un envoi raté avant la publication finale est refait une fois puis le verrou est libéré. Testé hors ligne avec une API simulée. Le feu vert reste obligatoire.

### 5.3 Limites restantes [F]
- Un créneau à plus de 30 min du push ne part que si le Mac est allumé ou si GitHub lance un cron (≈ 10 % des crons planifiés s'exécutent réellement d'après le 15/11), et **jamais entre 23 h et 9 h UTC** par GitHub.
- Le code de publication n'exige pas techniquement la mention du feu vert de h (constat de l'audit du 14/11, non corrigé).
- Les exécutions GitHub sont souvent rouges à cause du refus YouTube (429), ce qui masque les vraies erreurs.
- Le jeton Instagram copié dans GitHub n'est pas renouvelé automatiquement (expire 60 jours après son dernier renouvellement sur le Mac).
- Une légende Instagram ne se corrige pas par l'API ; un Reel Instagram ne se supprime pas par l'API.

---

## 6. Mesure

- Le relevé automatique (`stats_reels.py`) tourne **uniquement sur le Mac** : toutes les heures pendant 8 jours après la sortie, il lit l'API Instagram (vues, portée, durée moyenne, partages, enregistrements, j'aime) et pousse un CSV dans le dépôt. [F]
- **Dernier relevé présent dans le dépôt : 14/11/2026 18:37 UTC.** Depuis, rien. Les Reels « descente » et « volant bloqué » (14/11) n'ont jamais été relevés ; la pince n'est connue que par des captures et un relevé forcé à H+24 ; portière, garage, âge des pneus, pare-brise et écrous n'ont pas de relevé automatique. [F]
- Les données qui comptent le plus pour Instagram (courbe de rétention, taux d'abandon à 3 s, provenance des vues) ne sont **pas** dans l'API utilisée : elles viennent de captures d'écran de h. [F]
- Facebook : aucune donnée (permission `read_insights` absente du jeton). YouTube : plus rien depuis le blocage. [F]
- Abonnés relevés à part, jamais attribués à un Reel. [F]

---

## 7. Tous les chiffres

### 7.1 Instagram, tous les Reels publiés
Source : CSV de relevé automatique (API Instagram) jusqu'au 14/11 18:37 UTC, complété par les captures de h et le relevé forcé du 15/11 pour la ligne de la pince. Heure de sortie en heure de Paris. « — » = pas de relevé à cet âge. Les Shorts de l'ère 1 durent ≈ 30 s (24-37 s), ce qui donne un % regardé d'environ durée moyenne ÷ 30.

**Ère 1 : Shorts EN à voix, style flat2d (personnage raton laveur)**

| Reel | Sortie IG | Vues H+3 | Vues H+24 | Vues H+72 | Dernier relevé | Portée | Durée moy. | Partages | Enreg. |
|---|---|---|---|---|---|---|---|---|---|
| Freinage (distance) | 23/10 23:35 | — | — | — | 1 217 (H+191) | 1 076 | 11,2 s | 1 (0,8 ‰) | 0 |
| Clim et vitres | 28/10 21:04 | — | — | 160 | 160 (H+192) | 147 | 6,5 s | 0 | 0 |
| Prétensionneur de ceinture | 29/10 11:10 | — | 3 024 | 3 025 | 3 026 (H+191) | 2 120 | 22,2 s / 31,7 s | 0 | 2 |
| Différentiel | 29/10 17:15 | — | 2 142 | 2 146 | 2 146 (H+191) | 1 746 | 13,9 s | 0 | 2 |
| Chauffer le moteur à l'arrêt | 29/10 22:36 | — | 2 207 | 2 211 | 2 213 (H+192) | 1 879 | 13,1 s | 4 (1,8 ‰) | 0 |
| ABS qui vibre | 30/10 00:54 | — | 2 672 | 2 676 | 2 677 (H+192) | 2 249 | 17,3 s | 0 | 1 |
| Airbag | 30/10 12:33 | 2 658 | 2 854 | 2 862 | 2 870 (H+191) | 2 514 | 14,7 s | 4 (1,4 ‰) | 2 |
| Start-stop | 30/10 16:11 | 2 152 | 2 292 | 2 294 | 2 298 (H+192) | 1 932 | 13,4 s | 3 (1,3 ‰) | 8 |
| Voyant pneus | 30/10 18:14 | 1 333 | 1 836 | 1 837 | 1 837 (H+192) | 1 679 | 9,9 s | 1 (0,5 ‰) | 2 |
| Roue libre au point mort | 30/10 20:02 | 1 789 | 1 820 | 1 822 | 1 823 (H+192) | 1 628 | 13,2 s | 6 (3,3 ‰) | 4 |
| Batterie | 30/10 22:03 | 1 400 | 1 932 | 1 936 | 1 936 (H+192) | 1 700 | 12,7 s | 2 (1,0 ‰) | 2 |
| Faire le plein le matin | 31/10 17:11 | — | 833 | 876 | 876 (H+192) | 771 | 9,7 s | 0 | 0 |
| Pneus usés | 31/10 19:32 | 1 951 | 1 998 | 2 010 | 2 011 (H+191) | 1 803 | 18,0 s | 2 (1,0 ‰) | 2 |
| Freins qui chauffent | 31/10 22:05 | 2 167 | 2 273 | 2 284 | 2 285 (H+192) | 2 007 | 13,8 s | 0 | 1 |
| Phares | 01/11 11:23 | 1 235 | 1 438 | 1 480 | 1 481 (H+192) | 1 209 | 9,7 s | 0 | 0 |
| Coller la voiture devant | 01/11 12:10 | 1 921 | 2 005 | 2 009 | 2 010 (H+191) | 1 700 | 15,2 s | 1 (0,5 ‰) | 0 |
| Feux arrière éteints | 01/11 12:42 | 2 092 | 2 108 | 2 111 | 2 113 (H+192) | 1 760 | 17,9 s | 0 | 1 |
| **Essence premium** | 01/11 15:52 | 2 329 | 3 650 | 4 175 | **4 313** (H+191) | 3 466 | 18,4 s | 13 (3,0 ‰) | 2 |
| Doudoune et ceinture | 01/11 21:19 | 2 166 | 2 181 | 2 182 | 2 183 (H+192) | 1 753 | 16,6 s | 0 | 2 |
| Vidange tous les 3 000 miles | 02/11 21:13 | 2 239 | 2 748 | 2 863 | 2 945 (H+191) | 2 447 | 16,7 s | 4 (1,4 ‰) | 3 |
| Pneus neufs à l'arrière | 03/11 01:18 | 1 974 | 2 082 | 2 084 | 2 089 (H+191) | 1 889 | 10,1 s | 1 (0,5 ‰) | 2 |
| **Bouchon de vidange trop serré** | 04/11 01:25 | 3 137 | 8 714 | 10 986 | **11 406** (H+192) | 8 470 | 23,6 s / 34,5 s (68 %) | 17 (1,5 ‰) | 8 |
| Friction | 04/11 18:24 | 1 961 | 2 104 | 2 135 | 2 136 (H+192) | 1 837 | 16,1 s | 0 | 1 |
| Deuxième démarrage | 04/11 23:53 | 1 149 | 2 076 | 2 080 | 2 081 (H+192) | 1 709 | 14,7 s | 0 | 0 |
| Clonk en position P | 05/11 04:27 | 2 603 | 3 109 | 3 134 | 3 182 (H+191) | 2 746 | 14,6 s | 5 (1,6 ‰) | 5 |

**Hors voiture, même compte**

| Reel | Sortie IG | Vues H+3 | Vues H+24 | Vues H+72 | Dernier relevé | Portée | Durée moy. | Partages | Enreg. |
|---|---|---|---|---|---|---|---|---|---|
| Moustique (entrée muette) | 06/11 00:59 | 1 328 | 2 032 | 2 034 | 2 035 (H+191) | 1 404 | 7,7 s | 1 | 0 |
| Jasmin (explicatif) | 12/11 20:35 | 1 572 | 1 780 | — | 1 791 (H+47) | 1 216 | 14,6 s | 0 | 2 |

**Ère 2 : films d'animation Canvas, un plan continu**

| Reel | Sortie IG | Durée | Vues H+3 | Vues H+24 | Dernier chiffre connu | Portée | Durée moy. / % | Partages | Enreg. | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| Odeur de clim | 13/11 22:04 | ≈ 30 s | 1 564 (H+2) | 1 849 (H+22) | 1 849 | 1 428 | 15,5 s | 1 | 2 | API |
| Pression des pneus | 13/11 23:21 | ≈ 30 s | 1 853 | 2 029 (H+20) | 2 029 | 1 775 | 12,9 s | 0 | 3 | API |
| Languette du rétroviseur | 14/11 13:15 | ≈ 30 s | 1 708 (H+2) | — | 1 807 (H+7) | 1 426 | 11,4 s | 6 | 2 | API |
| **Clé mains-libres morte** | 14/11 17:34 | 27,4 s | 1 759 (H+2) | — | **> 10 000** | — | — | — | — | API à H+2 puis **déclaré par h, non relevé** |
| Clic de la pompe / essence | 14/11 18:36 | ≈ 30 s | 1 695 (H+2) | — | 1 695 (H+2) | 652 | 13,0 s | 0 | 1 | API |
| Descente | 14/11 20:24 | ≈ 30 s | — | — | aucun relevé | | | | | — |
| Volant bloqué | 14/11 20:24 | 28 s | — | — | aucun relevé (sorti à la même minute que « descente ») | | | | | — |
| **Dernière pince** (câbles de démarrage) | 14/11 22:28 | 29 s | ≈ 27 000 (H+3,1) | **145 675** | 145 675 (H+24) | 92 268 | 22,7 s / 29 s (78 %) | **448** (3,1 ‰ des vues, 4,9 ‰ de la portée) | 559 | API (H+2,7) + captures (H+13) + relevé forcé (H+24) |
| Portière gelée | 15/11 04:17 | 33 s | — | — | 2 605 (≈ H+9) | — | 15 s / 33 s (45 %) | 0,1 % des comptes | 0,1 % | captures de h |
| Garage (chauffer moteur porte ouverte) | 15/11 14:55 | ≈ 30 s | — | — | inconnu | | | | | — |
| Âge des pneus (défi A/B) | 15/11 16:45 | 28,8 s | — | — | inconnu | | | | | — |
| Eau chaude sur pare-brise gelé | 15/11 21:29 | 23,5 s | — | — | inconnu | | | | | — |
| Écrous avant le cric | 15/11 23:47 | 23,6 s | — | — | courbe à H+0,7 seulement (§ 8.3) | | | | | capture de h |

Détails de la pince [F] :
- À H+1,6-2 : 3 342 vues, 60 % regardé, **0 partage**, abandon à 3 s 24,3 %. Les autres Reels du 13-14/11 au même âge : 1 564-2 118 vues, 44-56 % regardé. Différence visible tôt : le % regardé et une portée qui monte encore alors que les autres plafonnent.
- À H+2,7 : 19 528 vues, 7 890 comptes, 61 %, 7 partages (0,36 ‰ des vues), 15 % quittent avant 3 s.
- À ≈ H+13 : 95 577 vues, 59 702 comptes, 21 s / 29 s, courbe ≈ 70 % à 5 s puis plateau ≈ 55 %, abandon 22,6 %, 304 enregistrements, 91,6 % des vues depuis l'onglet Reels.
- À H+24 : 145 675 vues, 92 268 comptes, 448 partages, 559 enregistrements, 2 351 j'aime, 32 commentaires ; rythme retombé à 2 200-4 100 vues/h (17 000/h à 2-3 h). Abonnés 20 → 62.

### 7.2 Le concurrent à 4,6 M (référence extérieure)
Reel « Stop at the first click » du compte @whatmakesitrun (140 k abonnés), publié le 10/10/2026 [F, compteur de la page publique] :
- 4 573 570 vues, 187 289 j'aime, 1 395 commentaires ; ses 6 Reels les plus récents font 100 à 373 j'aime → l'écart vient du Reel, pas du compte (confiance ≈ 80 %).
- **Même famille graphique que nous** : 2D plat, fond bleu nuit, orange, voiture en coupe, schéma technique.
- 64,7 s, 194 mots ; 2-6 mots écrits en haut avec un mot clé orange ; voix seule, presque aucun bruit entre les phrases.
- Sujet : le clic qui coupe la pompe à essence et le réflexe de « remettre un peu ». Accroche en « you » sur un geste que presque tous font chaque semaine ; mécanisme inconnu de presque tous (« No electronics, no computer, just air ») révélé à 34 % ; deuxième boucle (le canister à charbon) ; coût seulement à 82 % ; fin = geste + rappel de l'accroche.
- **Notre grille de sujets avait refusé ce même sujet le 3/11** au motif « perte pas visible à 0 s ». Il ne respecte ni H1 ni H2 de notre check-list.

### 7.3 Lecture des chiffres
- [F] 24 des 30 Reels relevés à H+20 ou plus finissent entre 1 400 et 3 200 vues. Médiane ≈ 2 100.
- [F] Pour les Reels au plafond, les vues à H+3 représentent en médiane 92 % du total à 8 jours (55 à 99 %, n = 19). Le bouchon de vidange (3 137 à H+3 → 11 406) et l'essence premium (2 329 → 4 313) sont les seuls à avoir eu une seconde vague.
- [F] Partages des Reels au plafond : 0 à 6, souvent 0 ; médiane ≈ 0,5 ‰ des vues.
- [O] **Le taux de partage par vue ne sépare pas la pince des flops** : pince 0,36 ‰ à H+2,7 et 3,1 ‰ à H+24 ; « roue libre » et « rétroviseur » sont à 3,3 ‰ sur 2 000 vues. Les partages de la pince sont arrivés **après** son décollage.
- [O] **Le % regardé seul ne les sépare pas non plus** : « prétensionneur » ≈ 70 % de durée moyenne et 3 000 vues ; pince 60 % à 2 h puis 78 % ; bouchon de vidange 68 %.
- [O] Trois sorties de plafond sur ≈ 38 Reels voitures : taux de base ≈ 8 %. Avec un tel taux, 3 échecs d'affilée ne disent presque rien d'une méthode (probabilité ≈ 78 % par hasard).

---

## 8. Les leçons de cette nuit (15-16/11)

### 8.1 La ceinture refusée [F]
Film de 53 s testant la « recette » du concurrent (accroche « You grab your seatbelt… and it stops dead », un seul schéma en coupe construit pièce par pièce, révélation « No sensor. No wire. Just a weight that can't keep up. », norme fédérale citée à voix haute). Sources : 49 CFR 571.209, brevet TRW, manuels. Refus de h : « horrible… tout part d'une belle idée. Celle-là est nulle et trop connue. » Leçon retenue : la structure du concurrent ne sauve pas un mécanisme que le spectateur devine déjà. [O, n = 1, et c'est un jugement de h, pas une mesure]

### 8.2 Les refus de la journée [F]
Cinq sujets ou films refusés par h le 15/11 avant publication : pédale coincée (urgence rare), bouchon de radiateur, tapis d'hiver (« pas intéressant pour les 3/4 des gens »), phares fantômes (« le sujet est nul, il ne crée pas du tout d'urgence » ; c'était en plus un doublon d'un Reel du 1/11 à 2 113 vues non vu par Claude), ceinture. Coût : ≈ 60-95 k jetons générés par film refusé.

### 8.3 Écrous avant le cric : la fuite de 3 à 14 s [F]
Film de 23,6 s, sujet choisi par h sur carte, structure de la pince (« Flat tire. First move: jack the car up… right? », réponse à 59 %, l'écrou cède à 72 %). Courbe Instagram à ≈ H+0,7 (capture de h, effectif inconnu) :
- ≈ 28 % partis à 3 s ;
- **de 72 % à 50 % entre 3 et 14 s** (la partie « problème ») ;
- plateau ≈ 50 % de 14 à 22 s ; ≈ 25 % à la fin ;
- 96 % des vues depuis l'onglet Reels.
Lecture provisoire [H] : la fuite principale est le temps avant la première réponse, plus que l'accroche. Une version 2 « commencer par la fin » (22 s, ouverture sur le danger) et un Reel « neige / antipatinage » (21,8 s, première réponse à 3,9 s) attendent le verdict de h.

### 8.4 Le concurrent à 4,6 M [O]
Voir § 7.2. Ce qu'il remet en cause chez nous : le critère « dégât visible à 0 s » (devenu non éliminatoire), la durée courte (64,7 s chez lui), la densité sonore (lui : voix seule).

---

## 9. Ce qui est bloqué

| Blocage | Effet | Ce qui le lèverait |
|---|---|---|
| YouTube : quota gratuit de l'intermédiaire d'envoi épuisé jusqu'au 28/11 ; notre propre accès API YouTube attend une validation Google | aucune publication YouTube | payer la formule Basic (24 $/mois, refusé jusqu'ici), publier à la main, ou obtenir la validation |
| Stats Instagram : relevé seulement sur le Mac ; rien poussé depuis le 14/11 18:37 UTC ; le jeton Instagram n'est pas utilisé par GitHub pour lire les stats | boucle d'apprentissage aveugle sur les 11 derniers Reels | faire tourner le relevé dans GitHub Actions avec le jeton déjà en secret, ou rallumer et réparer la tournée du Mac |
| Stats Facebook : jeton de Page sans `read_insights` | Facebook publié mais jamais mesuré | refaire le jeton avec cette permission (geste de h) |
| Voix : quota gratuit Gemini ≈ 10 voix par jour sur le meilleur modèle | repli sur un modèle plus ancien en cours de journée | prépaiement Gemini (refusé pour l'instant) |
| Mac : disque presque plein, doit rester allumé pour le secours et les stats | publications de nuit et stats dépendantes du Mac | voir ci-dessus |

---

## 10. Les règles de h (en vigueur)

1. **Rien ne se publie sans feu vert écrit de h avec une heure.** « Attends » = arrêt immédiat. [R]
2. **Rythme** : au plus 3 Reels par jour, espacés (décidé le 14/11 à 20:54 : « on publie trop ») ; aucun créneau sans décision de h. [R] — **Constat** : le 15/11 a compté 5 publications Instagram (heure UTC), chacune sur feu vert de h ; aucun outil ne contrôle ce plafond. [F]
3. **Exactitude** : tout chiffre ou fait dit ou montré est revérifié à une source primaire ; un cas rare de la presse ne devient pas la conséquence normale. [R]
4. **Droits** : licence d'usage commercial vérifiée pour chaque brique ; aucun crédit en description, donc ressources sans attribution seulement (Mixkit, CC0, dessin maison) ; CC BY et CC BY-SA exclus. [R]
5. **Gratuit** : aucun générateur ni service payant. [R]
6. **Secrets** : jamais de jeton ni de mot de passe dans le chat, le code ou le dépôt ; Claude ne crée aucun compte, ne saisit aucun mot de passe, ne lance pas de commande de publication (la tournée publie). [R]
7. **Choix créatifs** : Claude choisit sujet et angle (depuis le 15/11) ; après 2 refus de sujet, h choisit sur une carte de 3 sujets avant production. [R]
8. **Qualité attendue** (h, 15/11) : « beau, simple, efficace, intrigant, compréhensible, agréable, pédagogique » ; un objet du problème gros, coloré, beau dès 0 s ; un lieu, une action continue ; mécanisme visible sans étiquette ; pas de bras en bâton ; son juste, pas de fond musical continu ; sous-titres en bas, pas de titre statique en haut. [R]
9. **Fin** : une phrase de partage adressée (« Now send this to someone who… »), ≤ 2-3 s après la réponse. [R]
10. **Mesure honnête** : juger sur les stats H+24 et H+72, pas sur l'avis d'un juge IA (corrélation mesurée ≈ 0 entre nos juges IA et les vues). [R]
11. **Direction artistique** : 2D dessinée en code, cartoon lisible sans le son ; un lieu ou un angle neuf par film. [R]
12. **Le dépôt** doit pouvoir être repris tel quel : la branche principale reflète l'état réel. [R]

---

## 11. Ce qui me paraît faux, à moi (Claude), avec mon niveau de confiance

Ces points sont mon propre diagnostic ; ils sont là pour être contredits.

1. **On décide sans mesurer.** Depuis le 14/11 18:37 UTC, 11 Reels sont partis sans relevé automatique, pendant les 48 h où la méthode a le plus changé. Chaque règle de la nuit repose sur des captures partielles et des refus subjectifs. Confiance que c'est le premier problème à régler : ≈ 85 %. Ce qui me ferait changer d'avis : des relevés complets qui montreraient que les 5 Reels du 15/11 confirment les règles.
2. **Les règles naissent de n = 1 à 3 et changent trop vite.** En 48 h : « solution après 70 % » → « dernière boucle après 65 % » ; « dessinable » retiré ; « danger » → « urgence » ; « perte visible à 0 s » éliminatoire puis non éliminatoire ; check-list 8 points → 10 points. Avec un taux de succès de base ≈ 8 %, aucun de ces changements ne peut avoir été validé par nos chiffres. Risque : surapprentissage sur la pince. Confiance ≈ 80 %.
3. **Plusieurs variables changent à chaque Reel** (sujet, accroche, structure, durée, heure, style, densité de publication), ce qui rend toute comparaison ininterprétable. Confiance ≈ 75 %.
4. **Le sujet compte plus que tout le reste, et notre façon d'en choisir est faible.** Les 3 succès ont des sujets « que tout le monde a vécus » ; mais le concurrent à 4,6 M montre que la curiosité sur un geste banal suffit sans dégât. Notre filtre, tiré de 3 cas, élimine des sujets gagnants. Confiance ≈ 65 %.
5. **Le goût de h n'est pas mesuré non plus.** Les juges IA ont été écartés parce que leur note ne prédit pas les vues ; personne n'a mesuré si les refus de h prédisent mieux. Le moyen le plus simple : h écrit une prédiction de vues avant chaque publication. Confiance que c'est utile ≈ 70 % ; je ne prétends pas que son goût soit mauvais.
6. **Le volume du 14-15/11 a peut-être nui** (11 Reels en 2 jours, deux à la même minute). La théorie de la « base » de @robertmckeaveney n'est pas vérifiée ; mais notre propre constat YouTube du 31/10 (4e et 5e Short du jour à ≈ 20 vues) va dans ce sens. Confiance ≈ 40 %.
7. **Le format est peut-être trop court pour un mécanisme.** Nos films font 22-33 s ; le concurrent 65 s avec une seule idée déroulée. La ceinture à 53 s a été refusée pour son sujet, pas pour sa durée : la durée longue n'a jamais été testée en ligne. Confiance ≈ 35 %.
8. **Le compte n'a pas d'identité stable** : un personnage raton laveur puis plus de personnage, deux Reels hors voiture (moustique, jasmin) sur un compte auto, puis un changement complet de style le 13/11. Effet sur la diffusion : inconnu. Confiance qu'il y a un effet ≈ 30 %.
9. **La publication de nuit en Europe** (04:17, 01:25, 23:47 heure de Paris) vise le soir américain ; c'est voulu, mais l'heure n'a jamais été isolée comme variable. Confiance ≈ 25 %.

---

## 12. Questions ouvertes (sans réponse chez nous)

1. Le plafond de 1 400-3 200 vues est-il le lot d'essai d'Instagram pour un petit compte, et quel signal précis du lot fait ouvrir le lot suivant ? Nos données montrent que ni le taux de partage ni le % regardé, pris seuls, ne séparent les succès.
2. La pince a décollé avec 0 partage à 2 h et 60 % regardé. Est-ce le % regardé relatif à la durée, les revisionnages, le taux de « passer » à 3 s, la portée qui continue à monter, ou un facteur extérieur (sujet de saison, heure du samedi soir américain) ?
3. Le succès d'un Reel a-t-il un effet sur les suivants ? Après la pince (62 abonnés), la portière a fait 2,6 k : la diffusion semble se jouer Reel par Reel.
4. Publier 5-6 Reels par jour pénalise-t-il le compte (théorie de la « base »), ou chaque Reel est-il un tirage indépendant ? Les deux mènent à des stratégies opposées (« moins et mieux » contre « plus de tickets »).
5. Combien de Reels faut-il pour juger une règle avec un taux de succès de base de 8 % ?
6. La durée (23 s contre 65 s chez le concurrent) change-t-elle la chance de sortir du lot d'essai pour un sujet à mécanisme ?
7. Republier le bouchon de vidange avec une seule composante changée (vers le 4/12) donnerait-il une mesure plus propre que n'importe quel Reel neuf ?
8. Faut-il garder Facebook, qui consomme du temps de publication sans aucune mesure ?
9. Un compte entièrement produit par IA, en dessin animé, est-il désavantagé par Instagram (étiquette « AI info », contenu « non original ») ? Les fichiers écrits par Claude portent une signature C2PA ; l'effet sur l'étiquette Instagram n'a pas été vérifié.

---

## 13. Questions précises pour Gemini

Merci de répondre point par point, en distinguant ce qui est documenté (source) de ce qui est votre avis.

1. **Diagnostic** : d'après le tableau du § 7.1, quel est selon vous le facteur le plus probable du plafond à ≈ 2 000 vues : le sujet, l'accroche des 3 premières secondes, la rétention de 3 à 15 s, l'absence de partages, la taille du compte, la fréquence de publication, ou autre chose ? Classez-les et dites ce qui, dans nos données, soutient ou contredit votre classement.
2. **Signal de sortie** : que dit la documentation officielle d'Instagram (Adam Mosseri, Creators, centre d'aide), à jour en novembre 2026, sur les signaux qui font élargir la diffusion d'un Reel à des non-abonnés ? Citez les sources et datez-les.
3. **La pince** : avec les chiffres du § 7.1 (0 partage à 2 h, 60 % regardé, puis 145 k à H+24), quelle explication privilégiez-vous ? Qu'aurions-nous dû mesurer à H+1 pour le prévoir ?
4. **Méthode** : notre filtre de sujet (§ 4.2) et notre check-list (§ 4.3) sont-ils surappris sur 3 succès ? Quelles règles garderiez-vous, lesquelles supprimeriez-vous ?
5. **Protocole** : proposez un plan de tests sur 2 semaines, compatible avec la règle de 3 Reels par jour au plus, qui isole UNE variable à la fois, avec la taille d'échantillon et le critère de décision. Tenez compte d'un taux de succès de base ≈ 8 %.
6. **Fréquence** : y a-t-il une preuve publique qu'une fréquence élevée de publication ou une série de Reels faibles réduit la diffusion des Reels suivants sur Instagram ? Ou est-ce un mythe de créateurs ?
7. **Sujets** : parmi les sujets auto, quels types ressemblent au Reel à 4,6 M (§ 7.2) : geste hebdomadaire de presque tous + mécanisme inconnu + petite dispute familiale ? Donnez-en 10, à vérifier ensuite à des sources primaires.
8. **Format** : pour un explicatif animé 2D sur un mécanisme, recommandez-vous 20-30 s ou 45-65 s, et sur quelle base ?
9. **Écrous** : avec la courbe du § 8.3 (fuite de 72 % à 50 % entre 3 et 14 s), que changeriez-vous en premier ?
10. **Organisation** : notre chaîne (une IA qui produit, un humain qui juge le film fini sur son goût, une mesure en panne) vous paraît-elle capable d'apprendre ? Qu'est-ce qui manque en priorité ?
11. **Risques** : voyez-vous un risque de conformité ou de distribution pour un compte de dessins animés produits par IA (étiquetage, « contenu non original », publication en masse) ?
12. **Ce que nous ne voyons pas** : qu'est-ce qui, dans ce document, vous semble faux, incohérent ou absent ?

---

## Annexe A. Glossaire des outils cités
| Nom | Ce que c'est |
|---|---|
| Canvas 2D | dessin en JavaScript dans un navigateur ; chaque film est un fichier HTML rendu image par image |
| flat2d | ancien moteur de motion design 2D (ère 1), par plans et scènes réutilisables |
| HyperFrames | outil de montage et de rendu (licence Apache 2.0) utilisé pour l'ère 1 et l'assemblage |
| Gemini TTS « Kore » | voix de synthèse anglaise de Google (quota gratuit) |
| Mixkit | banque de sons et musiques à licence gratuite sans crédit |
| statut.json | fichier d'état d'un épisode ; il porte le feu vert et l'heure de publication |
| Tournée | le passage automatique (GitHub ou Mac) qui lit les statuts et publie |
| Lecture à l'aveugle | Gemini regarde 24 images muettes et raconte ce qu'il comprend, sans connaître le script |

## Annexe B. Ce que ce document ne contient pas
- Les chiffres Instagram des 5 Reels du 15/11 (relevé en panne) : à joindre en captures si disponibles.
- Les chiffres Facebook et YouTube (non mesurés ou bloqués).
- La démographie du public.
- La chaîne française longue (en préparation, hors sujet ici).
