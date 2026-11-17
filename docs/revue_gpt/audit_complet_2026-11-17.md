# Audit complet « Under the Hood » — état au 17/11/2026, 12 h 40 (heure de Paris)

Document autonome, écrit pour un relecteur qui ne connaît rien du projet (DeepSeek). Il décrit le but, l'historique, la chaîne de production, tous les chiffres publiés, les analyses faites sur nos vidéos et sur d'autres comptes, les recettes d'écriture successives et pourquoi elles ont changé, les décisions du propriétaire, ce qui est bloqué, ce que cela coûte, puis les questions auxquelles nous n'avons pas de réponse. Rédigé par Claude (l'IA qui produit les vidéos). Il remplace l'audit du 16/11 (écrit pour Gemini Pro), dont il reprend et met à jour le contenu.

Aucune clé, aucun jeton, aucun mot de passe ni aucune adresse e-mail ne figure ici.

## 0. Comment lire ce document

Chaque affirmation porte un statut :

- **[M] Mesuré** : chiffre lu dans l'API Instagram, dans un fichier du dépôt ou sur une page publique ; source indiquée.
- **[P] Probable** : observation sur nos données avec un petit effectif, ou raisonnement appuyé sur des faits ; niveau de confiance donné en %.
- **[I] Inconnu** : hypothèse non testée, affirmation d'une source extérieure non vérifiée, ou donnée que nous n'avons pas.
- **[D] Décision** : choix du propriétaire, appliqué tel quel, qu'il soit prouvé ou non.

Vocabulaire :

- **h** : le propriétaire du projet (Belgique, francophone). Il décide de tout ce qui est publié.
- **Claude** : l'IA qui choisit ou propose les sujets, écrit, dessine, monte, contrôle et prépare la publication. Plusieurs sessions Claude travaillent en parallèle, une par sujet (« fil ») ; un Claude « coordinateur » les répartit. Le projet compte 201 fils au 17/11.
- **Reel** : vidéo verticale courte sur Instagram. **Vues** : compteur « vues » d'Instagram (revisionnages compris). **Portée** : comptes distincts touchés.
- **H+3, H+24, H+72** : âge du Reel en heures depuis sa sortie réelle sur Instagram.
- **‰ partages** : partages pour 1 000 vues (sauf mention « ‰ de la portée »).
- **Abandon à 3 s** : part des vues quittées avant 3 s (métrique `reels_skip_rate` de l'API Instagram ; plus bas = meilleure ouverture).
- **Lot d'essai** : notre nom pour le premier groupe de non-abonnés à qui Instagram montre un Reel. Instagram dit officiellement tester un Reel auprès d'un petit groupe de non-abonnés et l'élargir s'il fait « mieux que prévu » ; le détail n'est pas public [I].

Toutes les heures sont en heure de Paris sauf mention « Z » (UTC). Dernier relevé de chiffres utilisé : 17/11 11:14Z.

---

## 1. Résumé en quinze lignes

1. **But** : des Reels courts (22-41 s) en anglais, astuces auto « malines, documentées, vraiment utiles », sur Instagram (@underthehood1.cars) et la Page Facebook liée, produits à plus de 90 % par une IA, sans aucun service payant. Objectif écrit par h : « 90 % des Reels au-dessus de 100 k vues » ; cible réaliste notée par Claude : au moins 1 Reel sur 5 au-dessus de 100 k. [D]
2. **Volume** : 55 Reels publiés sur Instagram du 23/10 au 17/11 : 25 Shorts à voix en motion design « flat2d » (23/10-5/11), 3 hors voiture, puis 27 films d'animation 2D Canvas (13-17/11). [M]
3. **Résultat dominant : un plafond.** Sur 45 Reels ayant au moins 20 h, 35 finissent entre 1 400 et 4 500 vues ; médiane 2 270. [M]
4. **Sept sorties du plafond (> 10 k)** : dernière pince 154 498 vues ; garage (CO) 88 485 ; clé morte 41 005 ; pédale de frein dure 14 867 ; bouchon de vidange 11 406 ; eau chaude sur pare-brise 11 126 ; essuie-glaces givrés 10 925. Taux : 1 sur 25 dans l'ère flat2d, **6 sur 18 dans l'ère Canvas**. [M]
5. **Deux façons de passer 10 k** : les trois Reels au-delà de 30 k ont 5 à 11 partages pour 1 000 comptes touchés ; les quatre à 10-15 k en ont 0,2 à 2 pour 1 000. [M, n = 7]
6. **Ce qui ne sépare pas les succès** : le % regardé seul, le taux de j'aime, l'abandon à 3 s (faiblement), la note de nos juges IA (corrélation ≈ 0). [M]
7. **Abonnés Instagram** : 16 le 13/11, 116 le 17/11 ; presque toutes les vues viennent de non-abonnés. Facebook : 5 abonnés, aucune statistique lisible. [M]
8. **La mesure, aveugle du 14 au 16/11, est réparée** : relevé automatique dans le cloud (GitHub Actions) depuis le 16/11 02:00, avec des trous quand le planificateur GitHub ne se déclenche pas. [M]
9. **Les règles d'écriture ont changé huit fois en 72 heures** (§ 9), chaque fois sur la base de 1 à 3 Reels, et aucun test n'est allé jusqu'à son verdict. C'est, selon moi, le premier défaut de méthode. [M sur les faits, P sur le diagnostic]
10. **Rythme** : règle de h « 3 Reels par jour au plus » (14/11) ; réalité 5 à 8 publications par jour du 14 au 17/11, chacune sur feu vert de h. [M]
11. **Critique de h du 17/11 (11:07)** : papa (personnage raton laveur) était devenu la direction artistique ; la façon d'amener le sujet ne donne pas envie de continuer ; le rendu fait enfantin. Il en sort le principe « un adulte doit être pris pour un adulte » et cinq règles R1-R5, plus une règle son (§ 10). [D]
12. **Reel en cours** : « le frein de parking électrique, tenu en roulant, est un frein de secours » ; premier Reel écrit selon R1-R5, en fin de production à 12 h 40. [M]
13. **Bloqués** : YouTube (quota de l'intermédiaire d'envoi épuisé jusqu'au 28/11), statistiques Facebook (permission absente), voix de synthèse (≈ 10 par jour au meilleur modèle gratuit). [M]
14. **Coût** : 0 € de service ; 55 k à 130 k jetons générés et 4 M à 29 M jetons relus par film ; la limite est le plafond de jetons Claude, pas l'argent. [M, estimations de fil]
15. **Question centrale** : pourquoi 4 Reels sur 5 restent au lot d'essai, et sur quoi agir pour que les autres passent 100 k. Nous n'avons pas de réponse prouvée (§ 17-18).

---

## 2. Le projet

### 2.1 But et contraintes

- **Format** : Reel vertical 9:16, en anglais, sous-titré, voix de synthèse féminine (Gemini TTS, voix « Kore »), un film d'animation 2D dessiné en code. [M]
- **Sujet** : trucs et astuces auto documentés ; chaque fait dit ou montré est vérifié à une source primaire (manuel constructeur, NHTSA, CDC, norme fédérale américaine, AAA). [D]
- **Public visé** : conducteurs anglophones (Amérique du Nord surtout ; publication calée sur le soir de New York). La démographie réelle du public n'a jamais été lue. [I]
- **Argent** : aucun revenu. Aucun service payant n'est accepté (pas de générateur d'image ou de vidéo payant, pas de voix payante, pas de formule payante d'envoi YouTube). Le coût se compte en jetons Claude. [D]
- **Droits** : seulement des ressources sans obligation de crédit (Mixkit, CC0, dessin maison). CC BY et CC BY-SA exclus. Licence d'usage commercial lue dans le texte même avant d'adopter une brique. [D]
- **Validation humaine** : rien ne se publie sans feu vert écrit de h pour cette vidéo. Instagram ne permet pas de supprimer un Reel par l'API : une erreur publiée est définitive. [D, M]

### 2.2 Les acteurs
| Qui | Rôle |
|---|---|
| h | accepte ou tue chaque sujet sur un pitch de 8 lignes, regarde le film fini, donne le feu vert, écrit parfois un pronostic de vues, envoie des Reels de référence |
| Claude (une session par sujet + un coordinateur) | recherche de sujets et de sources, script, voix, dessin, son, montage, contrôle, préparation de la publication, analyse des chiffres, tenue du dépôt |
| Un Mac (ordinateur de h) | publication de secours toutes les 15 min, lecture de vidéos YouTube/Instagram publiques pour l'analyse (yt-dlp, Whisper), tâches qui demandent une connexion locale |
| GitHub Actions | publication et relevé des statistiques sans le Mac |
| Gemini (API Google, quota gratuit) | voix de synthèse ; « lecture à l'aveugle » des images ; écoute comparative A/B |

### 2.3 Les chantiers à côté

- **Shorts YouTube en anglais** (même contenu, ère flat2d) : publiés du 23/10 au 5/11, puis à l'arrêt (quota). [M]
- **Mini-guide « comment GUIDE »** : manuel gratuit « The Winter Driving Manual » (22 pages, 7 chapitres, 19 sources officielles) envoyé en message privé à qui commente GUIDE ; en service depuis le 16/11, pas encore essayé par h, aucun envoi mesuré. [M]
- **Chaîne YouTube française longue** : outils prêts, chaîne non créée (geste de h). [M]
- **Tableau des Reels** : page privée régénérée toutes les 2 h (top des vues, derniers sortis, règles en vigueur). [M]

---

## 3. Chronologie complète

| Période | Ce qui s'est passé | Résultat |
|---|---|---|
| 19-22/10 | Création du dépôt, essais de voix (Chatterbox, ElevenLabs, Gemini), moteur de montage, essais 3D | — |
| 23/10-5/11 | **Ère 1 « flat2d »** : 25 Shorts à voix en motion design 2D, personnage raton laveur, jusqu'à 5 par jour, YouTube + Instagram + Facebook + TikTok (manuel) ; juges Gemini à chaque étape | IG : médiane ≈ 2 100 vues ; un succès (bouchon de vidange, 11,4 k) |
| 31/10 | YouTube : les 4e et 5e Shorts du jour font 20-35 vues contre 1 200-3 300 pour les 3 premiers | règle « 3 par jour » |
| 2-3/11 | Audit extérieur par GPT ; essai contrôlé « accroche A contre S » lancé ; gel des nouveautés | essai interrompu, jamais conclu |
| 6-12/11 | Pause de publication (préparation de la chaîne française, essais de médias réels) ; 2 Reels hors voiture (moustique, jasmin) | ≈ 2 k chacun |
| 13-15/11 | **Ère 2 « Canvas »** : films d'animation 2D en JavaScript, un plan continu ; 13 Reels en ≈ 50 h | pince 154 k, garage 88 k, clé morte 41 k |
| 15/11 | Claude reçoit le choix du sujet ; 5 sujets ou films refusés par h ; un concurrent à 4,6 M vues analysé | filtre de sujet + check-list de rétention en 10 points |
| 16/11 01:30 | Audit pour Gemini Pro ; sa critique : « règles surapprises » | h : « on est là pour contredire nos règles » |
| 16/11 01:46 | **Règlement simplifié** en 14 règles, gel de 10 Reels pour juger | — |
| 16/11 02:00 | Relevé des statistiques déplacé dans le cloud | mesure rétablie |
| 16/11 jour | 8 Reels publiés ; ajouts successifs au règlement : accents A1-A6 (12:58), A7-A9 (17:12), structures S2 puis S1 (18:55-19:15), « accroche qui déclenche » (21:02), carton GUIDE | pédale 14,9 k, pare-brise 11,1 k, essuie-glaces 10,9 k ; tous les Reels A7-A9 < 5 k |
| 17/11 00:58 | h : « pas ouf… on s'est éloigné de quelque chose, reprends les formats des Reels qui ont percé » | analyse des scripts des succès |
| 17/11 01:32 | **Recette d'une page** (format « Dad's trick », 6 temps, 27-29 s) remplace le règlement | — |
| 17/11 02:30 | h délègue une **nuit autonome** : 5 Reels « radicalement différents », publiés au fil de l'eau | 4 publiés (radiateur, texto, quiz, papa dit) + pneu et appui-tête sortis juste avant ; tous ≈ 1,5-2,7 k à H+2-11 |
| 17/11 11:07 | **Critique de h** : papa = DA, sujets mal amenés, look enfantin | diagnostic des débuts (§ 7.6) |
| 17/11 11:19 | **R1-R5** « un adulte doit être pris pour un adulte » ; le 5e Reel de la nuit (plaquettes) est retenu et ne sort pas | Facebook programmé supprimé, jamais sur Instagram |
| 17/11 12:16 | Règle son : ambiance de fond + sons nets sur 2-3 moments clés | — |
| 17/11 12:21 | Pitch « frein de parking électrique » accepté (« Vas-y go ») | en production |

---

## 4. La chaîne de production d'un Reel (en service au 17/11)

| Étape | Outil | Où | Humain |
|---|---|---|---|
| 0. Sujet | recherche de sujets (vues de vidéos tierces sur le sujet via yt-dlp, sources primaires), filtre de la recette (§ 10), contrôle des doublons dans le catalogue, le journal et les essais | cloud | **h accepte ou tue le pitch de 8 lignes** avant tout dessin |
| 1. Sources | lecture des manuels constructeurs, NHTSA, CDC, AAA… ; tout chiffre revérifié le jour même | cloud | — |
| 2. Script | 6 phrases, 65-80 mots, gabarit de la recette | cloud | — |
| 3. Voix | Gemini TTS, voix « Kore » (≈ 10 voix par jour sur le meilleur modèle gratuit, repli sur un modèle plus ancien) ; mode dialogue à deux voix possible depuis le 17/11 | cloud | — |
| 4. Film | un fichier HTML Canvas 2D par film, dessiné en code, calé sur la voix ; bibliothèque commune (« univers de la pince » : nuit, voitures, tableau de bord, pièces, impacts) ; rendu image par image dans un navigateur sans tête | cloud | — |
| 5. Son | enregistrements réels Mixkit (banque mesurée de 81 sons : attaque, crête, part > 2 kHz), musique d'ambiance ≈ −20 dB sous la voix, sonie −14 LUFS ; outil d'écoute par mesures (`ecoute_mix.py` : sonie, crêtes, bande téléphone, synchro son/image, masquage de la voix) | cloud | **l'oreille de h tranche** (Claude n'entend pas) |
| 6. Contrôle | planches à 10 images/s autour de chaque geste, image avant/après chaque coupe, détecteur d'images figées, zone sûre ; « lecture à l'aveugle » (Gemini voit 24 images muettes et raconte l'histoire) | cloud | — |
| 7. Exports | Instagram, Facebook, YouTube, TikTok | cloud | — |
| 8. Livraison | film envoyé à h avec un créneau proposé | — | **feu vert écrit de h**, parfois pronostic |
| 9. Publication | fichier `statut.json` passé en « vidéo validée » avec une heure ; la « tournée » publie | GitHub ou Mac | — |
| 10. Mesure | relevé horaire API Instagram pendant 8 jours ; bilans H+3/H+24/H+72 ; tableau des Reels | GitHub Actions | — |

- **Licences** [M] : HyperFrames (Apache 2.0), faster-whisper et openai-whisper (MIT), pyloudnorm (MIT), yt-dlp (Unlicense), cloudflared (Apache 2.0) ; sons et musiques Mixkit (licence gratuite sans crédit) ; dessins propriété du projet ; Gemini TTS sous conditions de l'API Google (« à vérifier avant revente » dans notre tableau des licences).
- **Ce qui n'est pas automatisé** [M] : l'acceptation du sujet, le feu vert, l'écoute finale (h). Le reste de la chaîne tourne sans geste humain. L'objectif de h du 14/11 est « si tout le Reel est faisable en automatique, on a la recette ». [D]
- **Limite du dessin en code** [P, 80 %] : le moteur rend bien les objets en gros plan, les coupes techniques et les têtes de face ; mal les corps entiers et les véhicules en mouvement (h l'a relevé sur le pneu qui éclate). D'où la règle « sujet facile à illustrer en gros plan d'objet ».

---

## 5. Publication et mesure

### 5.1 Publication [M]

- Deux publieurs lisent `statut.json` sur la branche principale du dépôt : un workflow GitHub Actions (déclenché au push et, en théorie, par un planificateur) et une tâche du Mac toutes les 15 min. Un verrou par plateforme évite les doublons.
- Instagram et Facebook partent par leurs API officielles. YouTube passait par un intermédiaire payant à l'usage (formule gratuite de 10 envois par mois, épuisée).
- Correctif du 15/11 : Facebook et Instagram partent dans le même passage. Nouvelle limite apprise le 17/11 : la tournée GitHub publie Instagram jusqu'à 30 min **avant** l'heure prévue.
- Le planificateur GitHub saute la plupart des passages (3 sur ≈ 30 le 15/11) : en pratique, c'est le push qui publie.
- Instagram ne permet ni de supprimer un Reel ni de corriger une légende par l'API. Un Facebook programmé se retire par script (fait pour les plaquettes le 17/11).

### 5.2 Mesure [M]

- Depuis le 16/11 02:00, `stats.yml` (GitHub Actions) relève l'API Instagram chaque heure théorique, à chaque push et après chaque publication : vues, portée, durée moyenne, partages, enregistrements, j'aime, commentaires, abandon à 3 s. Les trous du planificateur font perdre des jalons (H+3 de deux Reels du 16/11 perdus).
- Les 11 Reels sortis entre le 14/11 18:37Z et le 16/11 n'ont pas de relevé H+3 ; ils ont été rattrapés à partir du 16/11.
- **Pas dans l'API** : la courbe de rétention seconde par seconde et la provenance des vues. Elles viennent de captures de h (5 courbes relevées le 16/11).
- Facebook : aucune donnée (permission `read_insights` absente). YouTube : rien depuis le 7/11.
- Les abonnés sont relevés pour le compte entier, jamais attribués à un Reel.

---

## 6. Tous les chiffres Instagram

Source : `mesures/stats_reels.csv` et `mesures/accroche_ig.csv` (API Instagram), relevé le plus proche de chaque jalon (H+3 : 2,5-4,5 h ; H+24 : 20-30 h). « — » = pas de relevé dans la fenêtre. « (tard) » = abandon à 3 s relevé seulement après H+6. % regardé = durée moyenne ÷ durée de la vidéo. Chiffres au 17/11 11:14Z.

### 6.1 Ère 1 : Shorts à voix en motion design flat2d, personnage raton laveur (23/10-5/11)

| Reel | Durée | Vues H+3 | Vues H+24 | Dernier relevé | Portée | Durée moy. (% regardé) | Partages (‰ vues) | Enreg. | Abandon 3 s (≈ H+3) |
|---|---|---|---|---|---|---|---|---|---|
| Distance de freinage | ≈ 30 s | — | — | **1 217** (H+191) | 1 076 | 11,2 s | 1 (0,8 ‰) | 0 | — |
| Clim ou vitres | ≈ 30 s | — | — | **160** (H+192) | 147 | 6,5 s | 0 (0,0 ‰) | 0 | 74 % (tard) |
| Prétensionneur de ceinture | ≈ 30 s | — | 3 024 | **3 026** (H+191) | 2 120 | 22,2 s | 0 (0,0 ‰) | 2 | 26 % (tard) |
| Différentiel | ≈ 30 s | — | 2 142 | **2 146** (H+191) | 1 746 | 13,9 s | 0 (0,0 ‰) | 2 | 27 % (tard) |
| Chauffer le moteur à l'arrêt | ≈ 30 s | — | 2 207 | **2 213** (H+192) | 1 879 | 13,1 s | 4 (1,8 ‰) | 0 | 45 % (tard) |
 ABS qui vibre | ≈ 30 s | — | 2 672 | **2 677** (H+192) | 2 249 | 17,3 s | 0 (0,0 ‰) | 1 | 30 % (tard) |
| Airbag (pieds sur le tableau) | ≈ 30 s | 2 658 | 2 854 | **2 870** (H+191) | 2 514 | 14,7 s | 4 (1,4 ‰) | 2 | 29 % (tard) |
| Start-stop | ≈ 30 s | 2 152 | 2 292 | **2 298** (H+192) | 1 932 | 13,4 s | 3 (1,3 ‰) | 8 | 40 % (tard) |
| Témoin pneus au froid | ≈ 30 s | 1 333 | 1 836 | **1 837** (H+192) | 1 679 | 9,9 s | 1 (0,5 ‰) | 2 | 45 % (tard) |
| Roue libre au point mort | ≈ 30 s | 1 789 | 1 820 | **1 823** (H+192) | 1 628 | 13,2 s | 6 (3,3 ‰) | 4 | 36 % (tard) |
| Batterie | ≈ 30 s | 1 400 | 1 932 | **1 936** (H+192) | 1 700 | 12,7 s | 2 (1,0 ‰) | 2 | 43 % (tard) |
| Plein le matin | ≈ 30 s | — | 833 | **876** (H+192) | 771 | 9,7 s | 0 (0,0 ‰) | 0 | 49 % (tard) |
| Pneus usés | ≈ 30 s | 1 951 | 1 998 | **2 011** (H+191) | 1 803 | 18,0 s | 2 (1,0 ‰) | 2 | 37 % (tard) |
| Freins qui chauffent | ≈ 30 s | 2 167 | 2 273 | **2 285** (H+192) | 2 007 | 13,8 s | 0 (0,0 ‰) | 1 | 34 % (tard) |
| Feux au changement d'heure | ≈ 30 s | 1 235 | 1 438 | **1 481** (H+192) | 1 209 | 9,7 s | 0 (0,0 ‰) | 0 | 54 % (tard) |
| Coller la voiture devant | ≈ 30 s | 1 921 | 2 005 | **2 010** (H+191) | 1 700 | 15,2 s | 1 (0,5 ‰) | 0 | 27 % (tard) |
| Feux arrière éteints | ≈ 30 s | 2 092 | 2 108 | **2 113** (H+192) | 1 760 | 17,9 s | 0 (0,0 ‰) | 1 | 31 % (tard) |
| Essence premium | ≈ 30 s | 2 329 | 3 650 | **4 313** (H+191) | 3 466 | 18,4 s | 13 (3,0 ‰) | 2 | 28 % (tard) |
| Doudoune et ceinture | ≈ 30 s | 2 166 | 2 181 | **2 183** (H+192) | 1 753 | 16,6 s | 0 (0,0 ‰) | 2 | 25 % (tard) |
| Vidange tous les 3 000 mi | ≈ 30 s | 2 239 | 2 748 | **2 945** (H+191) | 2 447 | 16,7 s | 4 (1,4 ‰) | 3 | 30 % |
| Pneus neufs à l'arrière | ≈ 30 s | 1 974 | 2 082 | **2 089** (H+191) | 1 889 | 10,1 s | 1 (0,5 ‰) | 2 | 33 % |
| Bouchon de vidange trop serré | ≈ 30 s | 3 137 | 8 714 | **11 406** (H+192) | 8 470 | 23,6 s | 17 (1,5 ‰) | 8 | 21 % |
| Soudage par friction | ≈ 30 s | 1 961 | 2 104 | **2 136** (H+192) | 1 837 | 16,1 s | 0 (0,0 ‰) | 1 | 17 % |
| Deuxième démarrage (eau) | 31,0 s | 1 149 | 2 076 | **2 081** (H+192) | 1 709 | 14,7 s (47 %) | 0 (0,0 ‰) | 0 | 27 % |
| Clonk en position P | 30,0 s | 2 603 | 3 109 | **3 182** (H+191) | 2 746 | 14,6 s (49 %) | 5 (1,6 ‰) | 5 | 40 % |

### 6.2 Hors voiture, même compte

| Reel | Durée | Vues H+3 | Vues H+24 | Dernier relevé | Portée | Durée moy. (% regardé) | Partages (‰ vues) | Enreg. | Abandon 3 s (≈ H+3) |
|---|---|---|---|---|---|---|---|---|---|
| Moustique | 14,0 s | 1 328 | 2 032 | **2 035** (H+191) | 1 404 | 7,7 s (55 %) | 1 (0,5 ‰) | 0 | 41 % |
| Jasmin | 26,8 s | 1 572 | 1 780 | **1 811** (H+112) | 1 229 | 14,5 s (54 %) | 0 (0,0 ‰) | 2 | 36 % |
| Yeux invisibles | 34,8 s | 1 676 | — | **2 023** (H+8) | 1 639 | 17,4 s (50 %) | 1 (0,5 ‰) | 0 | 28 % |

### 6.3 Ère 2 : films d'animation Canvas (13-17/11), dans l'ordre de sortie

| Reel | Durée | Vues H+3 | Vues H+24 | Dernier relevé | Portée | Durée moy. (% regardé) | Partages (‰ vues) | Enreg. | Abandon 3 s (≈ H+3) |
|---|---|---|---|---|---|---|---|---|---|
| Odeur de clim | 28,4 s | 1 564 | 1 877 | **1 933** (H+86) | 1 489 | 15,6 s (55 %) | 1 (0,5 ‰) | 2 | 33 % |
| Pression des pneus | 24,2 s | 1 853 | 2 062 | **2 166** (H+85) | 1 880 | 12,8 s (53 %) | 0 (0,0 ‰) | 3 | 24 % |
| Languette du rétro | 23,3 s | 1 708 | 2 143 | **2 254** (H+71) | 1 760 | 17,8 s (76 %) | 10 (4,4 ‰) | 2 | 37 % |
| Clé morte | 27,4 s | 2 313 | 13 870 | **41 005** (H+67) | 33 644 | 13,6 s (50 %) | 364 (8,9 ‰) | 284 | 32 % |
| Clic de la pompe | 26,3 s | 2 118 | 4 068 | **4 179** (H+66) | 3 434 | 14,3 s (54 %) | 16 (3,8 ‰) | 3 | 32 % |
| Descente | 26,0 s | 1 604 | 1 818 | **1 945** (H+64) | 1 597 | 14,4 s (55 %) | 6 (3,1 ‰) | 1 | 42 % |
| Volant bloqué | 28,6 s | 1 747 | 2 176 | **2 357** (H+64) | 2 042 | 14,4 s (50 %) | 5 (2,1 ‰) | 9 | 31 % |
| Dernière pince (câbles) | 29,0 s | 15 472 | 143 470 | **154 498** (H+62) | 98 289 | 22,7 s (78 %) | 509 (3,3 ‰) | 600 | 18 % |
| Portière gelée | 33,0 s | — | 3 533 | **3 717** (H+56) | 3 023 | 16,2 s (49 %) | 2 (0,5 ‰) | 5 | 30 % (tard) |
| Garage (CO) | 28,6 s | — | 65 808 | **88 485** (H+45) | 70 212 | 16,6 s (58 %) | 513 (5,8 ‰) | 115 | 28 % (tard) |
| Âge des pneus (A/B) | 28,8 s | — | 2 324 | **2 340** (H+44) | 1 988 | 12,2 s (42 %) | 0 (0,0 ‰) | 1 | 29 % (tard) |
| Eau chaude pare-brise | 23,5 s | 6 109 | 11 063 | **11 126** (H+39) | 8 371 | 13,3 s (57 %) | 2 (0,2 ‰) | 1 | 20 % |
| Écrous avant le cric | 23,6 s | — | 3 695 | **3 729** (H+36) | 2 904 | 13,5 s (57 %) | 11 (2,9 ‰) | 12 | 31 % |
| Coincé dans la neige | 22,0 s | — | 2 817 | **2 838** (H+35) | 1 967 | 13,5 s (61 %) | 2 (0,7 ‰) | 2 | 30 % (tard) |
| Pédale de frein dure | 30,9 s | — | 14 077 | **14 867** (H+33) | 10 147 | 19,4 s (63 %) | 8 (0,5 ‰) | 9 | 30 % |
| Essuie-glaces givrés | 24,3 s | 7 289 | 10 925 | **10 925** (H+24) | 8 292 | 14,6 s (60 %) | 3 (0,3 ‰) | 6 | 30 % |
| Statique à la pompe | 31,3 s | 3 500 | 4 430 | **4 430** (H+22) | 3 428 | 16,6 s (53 %) | 7 (1,6 ‰) | 3 | 26 % |
| La file d'à côté | 40,7 s | 2 058 | 2 270 | **2 270** (H+20) | 1 811 | 19,1 s (47 %) | 1 (0,4 ‰) | 3 | 30 % |
| Laver en hiver | 31,8 s | 2 054 | — | **4 067** (H+18) | 3 595 | 13,6 s (43 %) | 4 (1,0 ‰) | 5 | 33 % |
| Neige sur le toit | 37,6 s | 1 761 | — | **1 851** (H+15) | 1 650 | 21,9 s (58 %) | 2 (1,1 ‰) | 0 | 24 % |
| Clés à la porte | 29,7 s | 1 853 | — | **2 048** (H+13) | 1 619 | 14,2 s (48 %) | 4 (2,0 ‰) | 0 | 34 % |
| Appui-tête et vitre | 32,9 s | 1 750 | — | **1 924** (H+11) | 1 460 | 16,1 s (49 %) | 1 (0,5 ‰) | 2 | 26 % |
| Pneu qui éclate | 27,0 s | 2 208 | — | **2 492** (H+10) | 2 082 | 15,0 s (56 %) | 4 (1,6 ‰) | 9 | 28 % |
| Bouchon de radiateur | 28,6 s | 1 825 | — | **1 968** (H+9) | 1 682 | 12,5 s (44 %) | 5 (2,5 ‰) | 1 | 38 % |
| Texto à l'aveugle | 22,4 s | 1 553 | — | **1 561** (H+6) | 1 334 | 12,5 s (56 %) | 2 (1,3 ‰) | 0 | 37 % |
| Quiz des voyants | 30,9 s | 2 436 | — | **2 690** (H+4) | 2 288 | 11,6 s (38 %) | 2 (0,7 ‰) | 7 | 44 % |
| Ce que papa dit | 27,8 s | 2 427 | — | **2 427** (H+2) | 1 841 | 15,8 s (57 %) | 0 (0,0 ‰) | 4 | 32 % |

Les 12 Reels sortis à partir du 16/11 13:54 (statique à la pompe et suivants) n'avaient pas 24 h au dernier relevé ; **aucun verdict ne doit être tiré d'eux avant leur H+24** (la clé morte avait 2 313 vues à H+3 et 41 005 à H+67).

### 6.4 YouTube (ère 1 seulement) [M]
Derniers relevés à H+191 : différentiel 3 300, chauffer le moteur 3 200, prétensionneur 2 400, start-stop 1 400, airbag 1 300, témoin pneus 1 200, clim 664 ; trois Shorts à 26-35 vues (ABS, roue libre, batterie), dont les 5e et 6e d'une même journée. Rien depuis : quota de l'intermédiaire épuisé, notre propre accès API attend une validation de Google. TikTok : publications manuelles en octobre, aucune donnée relevée.

### 6.5 Abonnés Instagram [M]
14 (3/11) → 16 (13/11) → 27 (14/11) → 65 (15/11) → 98 (16/11) → 116 (17/11 11:13Z). Gains concentrés les jours qui suivent la pince (+38 le 15/11) et le garage (+33 le 16/11). Facebook : 5.

### 6.6 Totaux [M]
445 275 vues Instagram cumulées sur 55 Reels ; la pince, le garage et la clé morte en font 284 k (64 %).

---

## 7. Ce que nous avons analysé sur nos propres vidéos

### 7.1 Le plafond [M]

- 35 des 45 Reels à H+20 ou plus finissent entre 1 400 et 4 500 vues ; médiane 2 270.
- Les Reels au plafond reçoivent l'essentiel de leurs vues dans les 3 premières heures (médiane 92 % du total à 8 jours, ère 1, n = 19).
- Taux de sortie > 10 k : 7 sur 45 (16 %) ; ère flat2d 1 sur 25 (4 %) ; ère Canvas 6 sur 18 (33 %). **Attention** : l'ère Canvas coïncide avec l'hiver (sujets de saison), la croissance du compte et la période où Instagram « auditionne » un compte neuf ; le style n'est pas isolé. [P]

### 7.2 Deux routes au-dessus de 10 k [M, n = 7]
| Reel | Vues | Partages ‰ de la portée | Enreg. ‰ de la portée | Abandon 3 s |
|---|---|---|---|---|
| Pince | 154 498 | 5,2 | 6,1 | 18 % |
| Garage | 88 485 | 7,3 | 1,6 | 28 % |
| Clé morte | 41 005 | 10,8 | 8,4 | 32-35 % |
| Pédale dure | 14 867 | 0,8 | 0,9 | 26-30 % |
| Bouchon de vidange | 11 406 | 2,0 | 0,9 | 19-21 % |
| Pare-brise | 11 126 | 0,2 | 0,1 | 20 % |
| Essuie-glaces | 10 925 | 0,4 | 0,7 | 30 % |

Lecture [P, 65 %] : au-delà de 30 k, il faut des envois (partages en message privé) ; un Reel peut atteindre 10-15 k sans presque aucun envoi, par la seule rétention ou la seule audition. Les partages de la pince sont arrivés **après** son décollage (0 partage à H+1,6, 7 à H+2,7, 448 à H+24) : ils ne prédisent pas tôt.

### 7.3 Ouverture et rétention [M]

- **Abandon à 3 s vers H+3** : sous 27 %, 3 Reels sur 7 dépassent 10 k ; à 27 % ou plus, 3 sur 15. Séparation faible ; la clé morte (32 %) a percé, la pression des pneus (24 %) et le soudage (17 %) non.
- **Courbes de rétention (5 captures, 16/11)** : fuite de 15 à 36 points entre 3 et 12 s quand la voix commence l'explication technique ; après 12 s presque plus de pertes ; carton final −5 à −11 points. Les trois succès fuient comme les autres (pince −15, clé morte −23, garage −28) : **la fuite du milieu n'explique pas les succès** [P, 70 %].
- **% regardé seul** : prétensionneur 72 % → 3 k vues ; pince 78 % → 154 k. Ne sépare pas.
- **Le 17/11** (moins de 24 h) : quiz 44-50 % d'abandon à 3 s (record), radiateur 38 %, texto 37 %, contre 18-28 % pour la pince et le garage. Ces trois Reels sont aussi ceux que la critique de h vise (§ 10).

### 7.4 Ce qui ne prédit rien [M]

- **Juges IA** (Gemini notant le texte, la vidéo, etc.) : corrélation de rang avec le % regardé ρ = +0,04 (texte, n = 8), +0,16 (vidéo, n = 15). Écartés de toute décision.
- **J'aime par vue ↔ vues** : ρ = 0,01 (n = 37). **Partages par vue ↔ vues** : ρ = 0,40.
- **Étiquettes** (n petits) : mascotte oui 2 464 vues médianes contre non 2 240 ; accroche « A » 2 817 contre « S » 2 108 (essai interrompu) ; fin implicite / explicite / ancienne : 2 817 / 2 188 / 2 207. Rien de significatif.

### 7.5 Le goût de h, mesuré [M, n = 4]
Pronostics écrits avant les chiffres : pédale « > 10 k » → 14,9 k (juste) ; essuie-glaces « 3-10 k » → 10,9 k (juste à la marge) ; statique à la pompe « 5 k » → 4,4 k (juste). Claude : pédale « < 10 k à H+72 » (faux). Les refus de h ne sont pas mesurables (les films refusés ne sortent pas).

### 7.6 Diagnostic des débuts (17/11, après la critique de h)
Images à 0,1 / 1 / 2 / 3 / 5 / 9 s des 10 films, voix et abandon à 3 s comparés [P, 60 %] :

- **Sujet** : la pince (où va la dernière pince ?), la clé morte (une clé vide démarre quand même), le garage (porte ouverte = danger quand même) ont une réponse que l'adulte ignore ou devinerait mal. Texto au volant, « n'ouvre pas le radiateur chaud », « voyant rouge = arrête-toi », « ça couine = plaquettes » : réponse connue, effet « code de la route ».
- **Formulation** : la pince ouvre sur une énigme (« Think about where your last clamp went »), la clé morte sur un gain (« Don't call a tow truck yet »). Les Reels du 17/11 prêtent une faute au spectateur (« your hand goes for the radiator cap »), lui donnent un ordre et un prix (« Fix it now: as little as $150 »), lui font passer un quiz, ou ouvrent sur un visage sans sujet (papa). L'image donne parfois la réponse (étiquette NEVER OPEN WHEN HOT sur le bouchon ; un seul voyant rouge parmi deux jaunes).
- **Tics parent → enfant** : « …right? » suivi d'une correction (4 Reels sur 7 le 17/11), « Dad's trick », « Told you. », « Annoying? Yes. Wrong? Never. ».
- **Look** : ratons anthropomorphes à bras-tubes turquoise et moufles, pastilles arrondies, « ✓? », rose bonbon : grammaire de l'éducatif jeunesse. La consigne du 17/11 01:18 « plus coloré » a poussé dans ce sens ; la pince doit son air adulte à l'inverse (nuit, métal, étincelle, lumière qui vient de l'objet).

### 7.7 Fréquence [M sur YouTube, I sur Instagram]
YouTube le 31/10 : 4e et 5e Short du jour à 20-35 vues contre 1 200-3 300 pour les trois premiers. Sur Instagram, l'effet de 5 à 8 Reels par jour n'a jamais été isolé ; les Reels du 16/11 au soir et du 17/11 sont tous au plafond pour l'instant, mais ils changent aussi de règles d'écriture.

---

## 8. Ce que nous avons analysé sur d'autres comptes

| Référence | Chiffres (page publique, date du relevé) | Ce qu'on en a retenu | Limite |
|---|---|---|---|
| @whatmakesitrun, « Stop at the first click » (pompe à essence) | 4,57 M vues, 187 k j'aime ; ses Reels récents 100-373 j'aime ; 64,7 s, 194 mots ; même famille graphique que nous (2D, bleu nuit, orange) | un geste hebdomadaire de presque tous + un mécanisme inconnu (« No electronics… just air ») suffit sans dégât visible ; **notre propre filtre avait refusé ce sujet le 3/11** | un seul Reel ; 65 s |
| @brainsnack.sience, machine à laver | 770 k vues, compte de 3 publications ; le Reel suivant 14 k | l'écart vient du Reel, pas du compte | — |
| @abiodun_studio, mouton diesel | 19,1 M vues ; même compte, même facture : 3,8 k à 333 k, dont un mécanisme d'embrayage à 5,5 k | « la facture fixe le plancher, pas l'exception » ; une voiture n'est pas un sujet porteur en soi | contenu partiellement généré par un outil payant |
| @whiskerzzz75 (perles, polyrythme) et @bit_wonder (fission) | 4,35 M et 4,25 M vues, sans voix ; leurs autres Reels du même style : 109 à 17 k | le « satisfaisant » visuel et sonore peut porter seul ; même style sur les mêmes comptes = flops | autre genre que le nôtre |
| @theballrace, @nexusboxlab (envoyés par h) | 1,27 M et 731 k j'aime | chaque événement a un son fort calé à l'image, le niveau monte jusqu'au climax ; nos sons passaient sous la voix | sans voix |
| Math Mellow (néon, bande pliée ; envoyé par h) | 247 k j'aime, 1 211 commentaires, 32 s | ambiance qui sublime + quelques sons nets ; un processus beau à regarder tient sans explication → règle son du 17/11 | — |
| @robertmckeaveney (conseils aux créateurs, 494 k abonnés) | 66 Reels, médiane 295 k | ses règles (format qui marche, question toujours ouverte, « 3 mauvais d'affilée font baisser ta base », republier un gagnant) | ses affirmations ne sont pas vérifiées [I] |
| 45 chaînes YouTube auto (yt-dlp) | Engineering Explained frein à main 41,5 M ; ChrisFix neige 27,1 M ; Animagraffs 1,27 M ; **Why Cars Work, notre jumeau de format : meilleur Short 3,7 k** ; une vidéo sur notre sujet exact (pédale dure) : 6,8 k | les Shorts auto qui explosent tranchent un débat sur un geste du spectateur ; expliquer un mécanisme en animation ne suffit pas | depuis le 31/03/2025, YouTube compte chaque relecture |
| 28 Shorts voiture (22 > 1 M, 6 contre-exemples) | question oui/non : 2 sur 22 au-dessus, 1 sur 6 dessous ; chute drôle : 7 sur 22 contre 3 sur 6 | **ne sépare pas** : la forme de la 1re phrase, la chute drôle. **Revient** : le geste du spectateur, l'objet sous la main dès 0 s (EE : 4 sur 5 au-dessus, 0 sur 3 dessous). 0 commentaire sur 420 ne dit « je l'envoie » | YouTube, pas Instagram |
| Animations explicatives pour adultes (Jared Owen, Animagraffs, @rick.theengineer) | Jared Owen > 3 M abonnés ; @rick.theengineer 108 k abonnés (chiffres de Reels non vérifiés) | l'objet est le héros, coupé, éclairé, matières réelles, pas de mascotte ; ouverture qui nomme un mystère → R5 | pas de relevé image par image sur Instagram |
| Sujets « les gens ne savaient pas » (vues YouTube tierces) | bouton START en roulant 18,4 M ; frein de parking électrique 921 k et 911 k ; voiture qui coule 5,3 M | preuve de curiosité pour le pitch du 17/11 | vues = curiosité, pas ignorance ; commentaires non lus (YouTube exige une connexion depuis le cloud) |

---

## 9. Les recettes successives, et pourquoi elles ont changé

| # | Date | Règles | Pourquoi elle est née | Pourquoi elle a été remplacée | Résultat pendant sa durée |
|---|---|---|---|---|---|
| 1 | 23/10-5/11 | **Brief flat2d** (document de 50 Ko) : 6 portes de sujet chiffrées, juges Gemini à chaque étape, raton laveur qui fait l'erreur, accroche A ou S tirée au sort | produire vite et beaucoup | plafond à ≈ 2 k ; juges sans valeur prédictive ; audit GPT du 2/11 | 1 succès sur 25 |
| 2 | 13-15/11 | **Ère Canvas + « cerveau éditorial »** : ≥ 3 concepts, spectateur sceptique simulé ; filtre des succès (geste que tous font + conséquence immédiate visible + geste utile) ; check-list de rétention en 10 points | changer d'image ; tirer des règles de la pince | règles nées de n = 3, réécrites plusieurs fois en 48 h ; un concurrent à 4,6 M viole le filtre | pince, garage, clé morte, pare-brise |
| 3 | 16/11 01:46 | **Règlement simplifié** (14 règles), gel de 10 Reels pour juger, pitch accepté par h avant dessin | critique de Gemini Pro : surapprentissage | ajouts le jour même (voir 4-6) ; gel rompu vers 7/10 | pédale 14,9 k, essuie-glaces 10,9 k |
| 4 | 16/11 12:58 | **Accents A1-A6** : spectateur héros au « your », ≥ 3 maillons, « c'est pour ça que… », chiffre vivant, accroche paradoxe | 2 Reels longs à 770 k et 19 M envoyés par h : « on garde notre durée mais on accentue tout le reste » | supplanté par A7-A9 | statique 4,4 k |
| 5 | 16/11 17:12 | **A7-A9** : question débat oui/non en titre, chute drôle (métaphore), question finale « Be honest: do you…? » | relevé de 45 chaînes YouTube (§ 8) | 0 sur 3 > 5 k ; le relevé du 17/11 montre que question et chute ne séparent pas | lavage 4,1 k, neige toit 1,9 k, clés 2,0 k (avant H+24) |
| 6 | 16/11 18:55-21:02 | **Structures S1/S2** (ironie dramatique, compte à rebours), « accroche qui déclenche », carton GUIDE en fin | recherche « 10 squelettes narratifs » à la demande de h ; mini-guide | empilement : chaque case tombe au même endroit dans chaque film | idem |
| 7 | 17/11 01:32 | **Recette d'une page** « Dad's trick » : sujet à fort enjeu réglé par UN geste ; 6 temps, 27-29 s, 65-80 mots (situation au « you » → « …right? » → « But » + danger montré → autorité → « Dad's trick » + résultat → « send this to someone who… ») ; test de 5 Reels jugés à H+24 (≥ 2 sur 5 > 10 k) | h : « on s'est éloigné, reprends les formats des Reels qui ont percé » ; les 3 succès ont exactement ce format | la nuit autonome a fait varier le format au lieu du seul sujet ; critique de h à 11:07 | appui-tête, pneu : < 2,5 k à H+10-11 (non jugeables) |
| 7 bis | 17/11 02:30 | **Nuit autonome** : 5 Reels « radicalement différents » (coût qui grimpe, muet à compteur, quiz, humour papa, plaquettes) | consigne de h ; explorer | critique de h | 4 publiés, 1,5-2,7 k à H+2-9 ; plaquettes retenu |
| 8 | 17/11 11:19 | **R1-R5 « pour adultes »** + règle son (12:16), voir § 10 | critique de h ; abandon à 3 s record des Reels du 17/11 | en vigueur | 1er Reel en production |

**Lecture** [M sur les dates, P 85 % sur le diagnostic] : en 72 heures, huit régimes d'écriture. Aucun n'a atteint son propre critère de verdict (gel de 10 Reels, test de 5 Reels à H+24). Les trois succès qui fondent les régimes 2, 3, 7 et 8 datent tous du 14 au 15/11. À notre taux de base (≈ 16 % au-dessus de 10 k), un test de 5 Reels donne « 2 sur 5 » par hasard environ 4 fois sur 10 : aucun de ces tests, même mené au bout, n'aurait prouvé grand-chose.

---

## 10. La critique de h du 17/11 et la recette en vigueur

### 10.1 La critique (h, 17/11 11:07, puis 11:19-11:20 et 12:11-12:17)

1. Papa (le raton laveur) doit faire des apparitions ponctuelles ; il était devenu la direction artistique et le fil de chaque Reel.
2. Les animations sont bonnes, mais le sujet, la manière de l'amener et la formulation ne donnent pas envie de continuer dès le lancement.
3. Animation oui, mais qualitative, **pour adultes**, pas enfantine.
4. **« Un adulte doit être pris pour un adulte »** (ton, formulation, visuel).
5. Le sujet doit être une chose que **les gens ne savaient pas** (modèle : la pince, la clé morte). **Si on connaît la réponse au bout de 2 s, le Reel n'a plus rien à offrir.**
6. Son : il ne doit pas « répondre automatiquement » à chaque geste, il est là pour sublimer ; **une ambiance de fond + des sons nets sur 2-3 moments clés**.

### 10.2 La recette en vigueur (`editorial/recette.md`, résumé fidèle)

- **R1, sujet** : un adulte qui conduit depuis dix ans se tromperait ; la réponse ne se devine ni par le bon sens ni à l'image ; pas de message de prévention connu (texto, alcool, voyant rouge, radiateur chaud, « ça couine = plaquettes »). L'enjeu (corps, panne sur place, centaines de $) vient en plus. UN geste contre-intuitif règle le problème. Source primaire. Pas de doublon.
- **Film** : six temps, 27-29 s, 65-80 mots.
  - 0-4 s, **R2** : une énigme ou un gain, jamais une faute, un ordre, un quiz, ni le prix ; l'objet du geste en gros plan, le problème déjà en cours, l'ambiance dès 0,0 s ; question écrite de ≤ 5 mots permise ; rien à l'image ne donne la réponse.
  - 4-10 s, **R3** : la croyance dite comme « ce que fait la plupart des gens » ; « …right? » au plus un Reel sur trois.
  - 10-17 s : « But » + le danger caché, montré en coupe.
  - 17-21 s : une autorité en une ligne (manuel, CDC).
  - 21-26 s, **R4** : le geste dit par le narrateur comme un mécanicien ; une main gantée le fait, le résultat se voit ; papa au plus un Reel sur trois, quelques secondes.
  - 26-29 s : « Now send this to someone who… » + carton de ≤ 5 mots qui répète le geste.
- **R5, look** : l'objet est le héros ; nuit, matières réelles (métal, vapeur, étincelle), la lumière vient de l'objet ; gants de mécanicien ; raton en clin d'œil ; étiquettes techniques fines ; ni pastilles arrondies, ni rose ou turquoise ; orange seulement sur le mot clé des sous-titres ; fond sombre.
- **Son** : ambiance de fond + sons nets et forts réservés à 2-3 moments clés (0 s, la révélation, le résultat), enregistrements réels, calés dans un trou de voix.
- **Interdits** : accroche débat « Should you / Do you », métaphore ou « Be honest » en fin, couches empilées, plus de 80 mots ou 30 s, carton GUIDE dans la vidéo.
- **Règle de méthode** : une règle d'écriture nouvelle remplace une ligne ou n'entre pas ; jugement à H+24, jamais avant.
- **Critère de réussite écrit** : abandon à 3 s sous 30 % sur les 3 prochains Reels et au moins 1 sur 3 au-dessus de 10 k à H+24. Confiance de Claude que R1-R5 baissent l'abandon à 3 s : ≈ 60 % ; qu'ils suffisent à refaire une pince : ≈ 25 %.

---

## 11. Le Reel en cours et les sujets en réserve

### 11.1 Frein de parking électrique (en production, 17/11 12:40) [M]

- **Sujet** : sur beaucoup de voitures récentes, tirer **et tenir** le bouton du frein de parking électrique en roulant freine la voiture de façon contrôlée (ABS actif) ; on croit qu'il bloquerait les roues. Utile si la pédale de frein lâche.
- **Sources** : manuel Kia 2024 (CV1) « Emergency braking » (« emergency braking is possible by pulling up and holding the EPB switch », « braking is possible only while you are holding the EPB switch », mise en garde hors urgence) ; recoupé avec Mazda et Hyundai.
- **Preuve de curiosité** : vidéos tierces « que se passe-t-il si on tire le frein de parking électrique en roulant » à 921 k et 911 k vues.
- **Production** : script de 74 mots, voix Kore 26,3 s, 6 plans dans un habitacle de nuit, main gantée ; son : ambiance de route + 3 sons nets (pédale qui s'enfonce, bouton, arrêt). Reste : contrôle qualité, envoi à h avec un créneau.
- **Pronostic de Claude** : P(> 10 k à H+24) ≈ 40 % (confiance faible).

### 11.2 En réserve (sources primaires lues)

- Bouton START en roulant : une pression ne coupe rien ; il faut tenir 2 s ou presser 3 fois en 1,5 s (manuel Nissan Juke 2025) ; vidéo tierce à 18,4 M vues.
- Voiture qui coule : sortir par la vitre dans la première minute, ne pas appeler les secours d'abord (Giesbrecht 2016) ; sujet déjà très couvert.
- Écartés : clé cachée dans la télécommande (« trop faible », h), radiateur (refusé deux fois), plaquettes (prévention connue).

---

## 12. Les décisions de h (en vigueur sauf mention)

| Date | Décision |
|---|---|
| 30/10 | Aucun crédit en description → seulement des ressources sans attribution ; CC BY exclus |
| 31/10 | 3 Shorts par jour au plus (YouTube) |
| 11/11 | Aucun générateur ni service payant |
| 12/11 | Contrôles bloquants (faits, droits, règles de plateforme, défauts techniques) / consultatifs (avis artistiques des juges IA) ; outils : stabiliser, pas d'outil neuf par curiosité |
| 13/11 | Sujets : « trucs et astuces malins documentés, vraiment utiles » ; h accepte ou tue un pitch avant production |
| 14/11 20:54 | « On publie trop » : 3 Reels par jour au plus, espacés |
| 14/11 | Objectif : « si tout le Reel est faisable en automatique, on a la recette » ; coût compté en jetons, jamais en $ ; ambition « 90 % > 100 k » |
| 15/11 | Claude = directeur éditorial, réalisateur, contradicteur ; qualité attendue « beau, simple, efficace, intrigant, compréhensible, agréable » |
| 16/11 01:46 | Règlement simplifié (« on est là pour contredire nos règles ») — archivé le 17/11 |
| 16/11 01:54 | Relevé des statistiques dans le cloud |
| 16/11 12:41 | « On garde notre durée mais on accentue tout le reste » (A1-A6) — archivé |
| 16/11 17:12 | Accroche débat, chute drôle, question finale (A7-A9) — archivé, puis interdit |
| 17/11 00:58 | Revenir au format des Reels qui ont percé |
| 17/11 01:18 | Orange réduit au mot clé ; « plus coloré » — remplacé en partie par R5 |
| 17/11 01:32 | « ok recette » |
| 17/11 02:30 | Nuit autonome : 5 Reels délégués, publiés au fil de l'eau (mandat limité à ces 5) |
| 17/11 11:07-12:17 | Critique, principe adulte, R1-R5, plaquettes retenu, règle son |
| 17/11 12:21 | Frein de parking électrique : production lancée |
| permanent | Feu vert écrit avant toute publication ; « attends » = arrêt ; sources primaires ; jamais de verdict avant H+24 ; pronostic de h avant publication |

---

## 13. Hypothèses : mesuré, probable, inconnu

| Énoncé | Statut | Ce qui le soutient ou le contredit | Ce qui trancherait |
|---|---|---|---|
| Le plafond ≈ 2 k est le lot d'essai d'Instagram pour un petit compte | P 70 % | 35/45 Reels entre 1,4 k et 4,5 k ; texte officiel d'Instagram sur l'audition des non-abonnés | données de provenance des vues (appli) sur 10 Reels |
| Les succès se décident souvent par une 2e vague entre H+12 et H+24 | M (n = 3) | clé morte 2,3 k → 13,9 k → 41 k ; garage 9 k à H+12 → 66 k à H+24 ; pince déjà 15 k à H+3 | — |
| Au-delà de 30 k, il faut des envois | M (n = 3) / P 65 % | les trois > 30 k ont 5-11 ‰ de partages (portée) ; les 10-15 k 0,2-2 ‰ | un Reel > 30 k avec < 2 ‰ |
| L'abandon à 3 s sépare les succès | M : faiblement | 3/7 sous 27 % contre 3/15 au-dessus | n ≥ 30 |
| Le % regardé, les j'aime ou nos juges IA prédisent les vues | M : non | ρ ≈ 0 à 0,16 | — |
| L'enjeu fort (corps, panne, $) sépare les Reels « Dad's trick » | P 55 % | 3 succès à fort enjeu contre 4 ratés à faible enjeu (n = 7) | 5 Reels à fort enjeu, même format |
| Un sujet « que les gens ne savaient pas » (R1) remonte le taux | I | cohérent avec pince et clé morte ; le garage est discutable (risque du CO connu) | les 5 prochains Reels R1 à H+24 |
| Le look enfantin et les tics « parent » font fuir dès 3 s | P 50 % | abandon 37-50 % sur radiateur, texto, quiz ; mais sujets connus en même temps (deux variables mêlées) | Reel R1-R5 à plus de 35 % d'abandon = démenti |
| Publier 5-8 Reels par jour pénalise le compte | I | YouTube : 4e-5e Short du jour à 20-35 vues ; rien d'isolé sur Instagram | alternance de jours à 1 et à 3 Reels |
| L'hiver (sujets de saison) aide | P 50 % | pince, garage, pare-brise, essuie-glaces ; contre-exemples : pédale (pas de saison) a percé, portière et neige toit non | — |
| Le passage au style Canvas a fait passer le taux de 4 % à 33 % | I | style, saison, croissance du compte et période confondus | republier un ancien sujet en Canvas |
| Un format plus long (45-65 s) sert les sujets à mécanisme | I | concurrent à 4,6 M en 65 s ; Engineering Explained 54-57 s ; jamais testé chez nous | 2 Reels de 50 s sur des sujets R1 |
| Une ouverture débat (« Should you…? ») aide | M : non | 2/22 contre 1/6 sur les Shorts > 1 M ; 0/3 chez nous | — |
| L'étiquette « AI info » / la signature C2PA nuit à la diffusion | I | fichiers signés C2PA par l'outil ; effet jamais vérifié | vérifier l'étiquette dans l'appli sur 3 Reels |
| L'heure de publication compte | I | jamais isolée | — |
| Le goût de h prédit mieux que nos juges IA | P 60 % | 3 pronostics justes sur 3 ; trop peu | 20 pronostics |

---

## 14. Ce qui est bloqué

| Blocage | Effet | Ce qui le lèverait |
|---|---|---|
| YouTube : quota gratuit de l'intermédiaire d'envoi épuisé jusqu'au 28/11 ; notre accès API attend une validation Google | aucune publication YouTube depuis le 5/11 | publier à la main, payer (refusé), ou obtenir la validation |
| Facebook : jeton de Page sans permission `read_insights` | Facebook publié, jamais mesuré | refaire le jeton avec cette permission (geste de h) |
| Voix : ≈ 10 voix par jour sur le meilleur modèle Gemini gratuit ; erreurs 429 | repli sur un modèle plus ancien | prépaiement (refusé) |
| Planificateur GitHub peu fiable (≈ 10 % des passages) | jalons de mesure perdus, créneaux lointains dépendants du Mac | relancer à la main aux jalons ; un planificateur externe |
| Courbes de rétention et provenance des vues hors API | captures manuelles de h | aucune solution par l'API |
| YouTube refuse les commentaires depuis le cloud sans connexion | preuve « je ne savais pas » non relevée | lecture par le Mac |
| Moteur de dessin en code | corps et véhicules en mouvement peu crédibles | rester sur les gros plans d'objets |
| Mac (disque presque plein) | secours de publication de nuit | — |

---

## 15. Ce que ça coûte

- **Argent** : 0 € de service tiers. Refusés : formule YouTube payante (24 $/mois), prépaiement Gemini, générateurs d'images et de vidéos. [M]
- **Jetons par film Canvas** (estimations de fil, l'outil n'expose pas l'usage exact) : 55 k à 130 k jetons générés, 4 M à 29 M jetons relus en cache, contexte final 190-290 k ; un film refusé coûte autant (≈ 60-95 k générés). [M/P]
- **Jetons par épisode flat2d** (relevés de l'ère 1) : 45 k à 260 k. [M]
- **Analyses** : un point de recherche ≈ 8-12 k ; un audit ou une recherche de comptes ≈ un fil entier. [P]
- **Temps** : un film Canvas ≈ 1 h 20 à 1 h 30 du pitch accepté à la livraison (estimations des fils) ; rendu en quelques minutes. [P]
- **Temps humain de h** : accepter un pitch, regarder chaque film, donner le feu vert, écouter ; non mesuré. [I]
- La vraie limite est le plafond de jetons par fenêtre de 5 heures du compte Claude, pas l'argent. [P]

---

## 16. Victoires et défaites

**Victoires** [M]

- Trois Reels viraux pour un compte de 16 à 116 abonnés : pince 154 k (98 k comptes, 509 partages, 600 enregistrements), garage 88 k (513 partages), clé morte 41 k (364 partages, 284 enregistrements) ; quatre autres au-dessus de 10 k.
- Une chaîne entièrement automatique du pitch accepté à la publication, sans service payant, avec feu vert humain obligatoire.
- La mesure automatique rétablie dans le cloud (16/11) ; publication Facebook/Instagram synchronisée (15/11).
- Outils d'écoute par mesures, banque de sons réels mesurés, impacts Canvas, voix à deux personnages.

**Défaites** [M]

- Aucune des règles d'écriture n'a été validée par un test mené au bout (§ 9).
- Les 12 Reels sortis depuis le 16/11 13:54 sont, à ce jour, tous sous 4,5 k (aucun n'avait 24 h au dernier relevé).
- Le 17/11, h juge le rendu enfantin et le sujet mal amené ; le Reel plaquettes est retiré après production.
- Au moins 6 films ou sujets produits puis refusés par h depuis le 15/11 (ceinture à 53 s, phares fantômes — un doublon non vu —, tapis d'hiver, pédale coincée, radiateur du 15/11, plaquettes), soit ≈ 0,4 à 0,6 M de jetons générés.
- Le plafond « 3 Reels par jour » n'est tenu par aucun outil : 5 à 8 publications par jour du 14 au 17/11.
- YouTube à l'arrêt ; Facebook jamais mesuré ; essai « accroche A/S » jamais conclu.
- Le filtre de sujet du 3/11 a refusé le sujet d'un Reel concurrent à 4,6 M.

---

## 17. Mon diagnostic (Claude), avec confiance

Ces points sont là pour être contredits.

1. **Nous changeons de règles plus vite que nos chiffres ne peuvent répondre.** Huit régimes en 72 h, chacun fondé sur 1 à 3 Reels, aucun mené à son verdict. Tant que cela dure, aucune leçon n'est mesurable. Confiance ≈ 85 %. Ce qui me ferait changer d'avis : la preuve qu'Instagram récompense la variété de formats en elle-même.
2. **Le sujet décide presque tout, et le bon critère est celui de h (« les gens ne savaient pas »), avec l'enjeu en plus.** La pince et la clé morte en sont le modèle ; le concurrent à 4,6 M aussi. Confiance ≈ 60 %. Ce qui la ferait baisser : 5 Reels R1 à fort enjeu tous sous 5 k à H+24.
3. **Les envois font passer de 10 k à 100 k ; or rien dans nos films n'est conçu pour être envoyé à une personne précise, sauf la phrase finale.** Confiance ≈ 55 %.
4. **Nous publions trop, pour mesurer trop peu.** 5 à 8 Reels par jour, avec plusieurs variables changées à chaque fois, fabriquent du bruit. Un Reel par jour sur 10 jours avec la même forme et des sujets différents serait plus informatif que 40 Reels variés. Confiance ≈ 70 % (sur l'intérêt pour la mesure ; l'effet sur la diffusion est inconnu).
5. **Le look pèse moins que le sujet, mais il peut tuer l'ouverture.** Les Reels du 17/11 cumulent sujet connu et look enfantin ; on ne peut pas encore séparer les deux. Confiance ≈ 45 %.
6. **Le format court (27-29 s) est peut-être un plafond pour les sujets à mécanisme.** Nos succès sont courts, mais les plus grands succès de notre famille graphique font 55-65 s. Jamais testé en ligne. Confiance ≈ 30 %.
7. **Notre taux de 33 % au-dessus de 10 k dans l'ère Canvas est probablement surestimé** (période d'audition d'un compte neuf, saison). Le taux des 12 derniers Reels (0 au-dessus de 10 k pour l'instant, avant H+24) le suggère. Confiance ≈ 50 %.

---

## 18. Questions pour DeepSeek

Merci de répondre point par point et de distinguer ce qui est documenté (avec la source et sa date) de ce qui est votre avis.

1. **Diagnostic** : d'après les tableaux du § 6, classez les causes probables du plafond à ≈ 2 k (sujet, 3 premières secondes, rétention 3-12 s, envois, taille du compte, fréquence, style, autre). Dites ce qui, dans nos données, soutient ou contredit votre classement.
2. **Deux routes** : nos Reels à 10-15 k n'ont presque aucun partage, ceux au-delà de 30 k en ont 5-11 ‰ de la portée (§ 7.2). Cette lecture vous paraît-elle juste ? Que faudrait-il mesurer à H+1-H+3 pour savoir quelle route un Reel prend ?
3. **Signaux officiels** : que disent les sources officielles d'Instagram (Adam Mosseri, Instagram Creators, centre d'aide), à jour fin 2026, sur ce qui fait élargir la diffusion d'un Reel aux non-abonnés ? Le nombre de publications par jour y est-il mentionné ?
4. **Méthode** : avec un taux de base ≈ 16 % au-dessus de 10 k, combien de Reels faut-il pour juger une règle d'écriture ? Proposez un protocole sur 2 semaines, au plus 3 Reels par jour, qui isole une variable à la fois, avec taille d'échantillon et critère de décision.
5. **Recette en vigueur** (§ 10.2) : quelles règles garderiez-vous, lesquelles retireriez-vous comme surapprises ? Le format en six temps est-il trop figé ?
6. **Sujet** : le critère « un adulte qui conduit depuis dix ans se tromperait » est-il le bon ? Proposez 10 sujets auto qui le remplissent, avec l'enjeu et la source primaire probable à vérifier (nous vérifierons chaque fait).
7. **Envoi** : quelles constructions d'un Reel explicatif poussent réellement à l'envoyer à une personne précise ? Citez des cas mesurés si vous en connaissez.
8. **Durée** : pour un explicatif animé 2D sur un geste ou un mécanisme, 27-29 s ou 45-65 s ? Sur quelle base ?
9. **Ton adulte** : qu'est-ce qui fait qu'une animation explicative 2D est perçue comme adulte plutôt qu'enfantine (dessin, couleur, voix, rythme, texte) ? Donnez des repères concrets.
10. **Fréquence** : existe-t-il une preuve publique qu'une fréquence élevée ou une série de Reels faibles réduit la diffusion des suivants sur Instagram, ou est-ce un mythe de créateurs ?
11. **Compte IA** : un compte de dessins animés produits par IA, signés C2PA, risque-t-il l'étiquette « AI info », un déclassement « contenu non original » ou « contenu de masse » ? Que dit la documentation de Meta à ce jour ?
12. **Republier** : republier la pince ou la clé morte un mois plus tard avec une seule composante changée donnerait-il une mesure plus propre qu'un Reel neuf ? Risques ?
13. **Organisation** : une IA qui produit, un humain qui accepte le sujet et juge le film fini sur son goût, des règles qui changent chaque jour : qu'est-ce qui manque en priorité pour que cette chaîne apprenne ?
14. **Angle mort** : qu'est-ce qui, dans ce document, vous semble faux, incohérent ou absent ?

---

## Annexe A. Glossaire
| Nom | Ce que c'est |
|---|---|
| Canvas 2D | dessin en JavaScript dans un navigateur ; chaque film est un fichier HTML rendu image par image |
| flat2d | ancien moteur de motion design 2D (ère 1), par plans et scènes réutilisables |
| Gemini TTS « Kore » | voix de synthèse anglaise de Google (quota gratuit) |
| Mixkit | banque de sons et musiques gratuite, sans crédit |
| Dad's trick | fin des Reels de la recette du 17/11 01:32 : « le truc de papa » + un geste ; remplacée par R4 (geste dit par le narrateur) |
| statut.json | fichier d'état d'un épisode ; il porte le feu vert et l'heure de publication |
| Tournée | passage automatique (GitHub ou Mac) qui lit les statuts et publie |
| Lecture à l'aveugle | Gemini regarde 24 images muettes et raconte ce qu'il comprend, sans le script |
| Abandon à 3 s | `reels_skip_rate` de l'API Instagram |

## Annexe B. Ce que ce document ne contient pas

- Les vues Facebook et TikTok (non mesurées), la démographie du public, la provenance des vues.
- Les courbes de rétention autres que les 5 captures du 16/11.
- Les verdicts H+24 des 12 Reels sortis à partir du 16/11 13:54 (attendus le 17-18/11).
- Les adresses des comptes, jetons et identifiants techniques (volontairement retirés).
