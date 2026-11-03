# Présélection de procédés à montrer (3/11/2026)

Fil « Choisir le prochain procédé à montrer ». Source : rapport GPT « Viralité et narration Under the Hood » (3/11, texte collé par h ; notes complètes sur le Mac de h, `~/Documents/ChatGPT/CLAUDE/`).
Décision de h appliquée : on choisit d'abord ce que le spectateur aura envie de **voir se produire** ; épreuve visuelle brute (sans voix) avant toute voix ; entrée / maintien / partage mesurés séparément ; aucun score prédictif.

Test commun (leçon du 3/11, ép. 28) : écrire les états ; **si la dernière question du spectateur se ferme avant la moitié, changer de sujet.**

## 1. Doublons (CATALOGUE.md, file_sujets.json, scenes_a_faire.md)

| Candidat | Déjà fait ou proche | Verdict |
|---|---|---|
| Filet arraché + insert | Aucun. L'ép. 24 (vidange) a le bouchon de vidange à l'image (scène `oilchange`, `drain_at`) mais parle d'intervalle, pas de filet | Libre ; décor réutilisable pour l'ouverture |
| Montage thermique | Aucun épisode ; la dilatation est citée en passant (ép. 13 air froid, sujet `windshield` choc thermique) | Libre, voisin |
| Verrouillage de ceinture | Ép. 7 (prétensionneur : même enrouleur en coupe), ép. 23 (doudoune et ceinture) ; `sujets.py` met déjà « P6 trop proche » sur les sujets ceinture | **Proche** : 3e sujet ceinture en 10 épisodes |
| Soudage par friction | Aucun | Libre |

## 2. Fiches-brief

### A. Filet arraché : comment une vis retrouve-t-elle une prise ? (recommandé)

| Champ | Contenu |
|---|---|
| Public et objet familier | Quiconque a serré « un dernier tour » : bouchon de vidange dans un carter en aluminium (et, hors voiture, toute vis qui tourne dans le vide) |
| Intérêt dominant | Procédé (obstacle → solution), avec erreur reconnaissable |
| Question du spectateur | « Le trou n'a plus de filet : comment refaire tenir ce bouchon ? » |
| Résultat désiré | Voir le bouchon d'origine **mordre** et se serrer dans des filets neufs en acier, sans fuite |
| Déroulement (états) | 1. Le raton serre trop (pose `pride`) → crac : le bouchon tourne dans le vide, ruban d'alu arraché dans la coupe, goutte d'huile. 2. **Paradoxe** : on perce le trou abîmé *plus gros* (copeaux) → « pourquoi agrandir ? ». 3. Un taraud taille de nouveaux filets, plus larges. 4. Un **ressort** en fil d'acier à section en losange se visse dedans : dans la coupe, les losanges remplissent les filets d'alu. 5. Languette cassée ; le bouchon d'origine entre dans le ressort, mord, se serre ; plus de goutte. |
| Ce qui reste à attendre | Après 1 : comment réparer ? Après 2 : pourquoi agrandir ? Après 4 : un ressort, ça tient ? Réponse seulement à 5 (dernier tiers). **Test passé.** |
| Visuel indispensable | Coupe longitudinale trou + bouchon (profils en dents de scie) ; contact filet/filet qui mord ou glisse ; le ressort qui descend en hélice (losanges qui défilent dans la coupe) |
| Sources et limites | Böllhoff (fabricant HELICOIL) : profil **rhombique**, « thread repair », recommandé dans les matériaux à faible résistance au cisaillement comme l'aluminium, « no internal thread wear » ; aucun chiffre de résistance publié → ne pas dire « plus solide que neuf ». Kits « drain plug repair » vendus pour carters (Cal-Van n° 38400). Limites (description) : bouchon surdimensionné ou carter neuf = autres réparations ; pas une procédure à suivre (pas de couple, pas de cotes). |
| Transmission | « À celui qui serre tout comme un bourrin » / qui fait sa vidange lui-même |
| Faisabilité | Ouverture : `oilchange` existe. Le reste : **une scène neuve** `thread` (coupe du filet, 5 états) ; 2D simple (dents de scie, losanges), le mouvement à prouver = vissage en coupe |
| Hypothèse de l'essai | Une construction « obstacle → solution » en 4-5 états garde les spectateurs au-delà de la moitié mieux que nos explicatifs à révélation unique (médiane IG 45-54 % regardé). Contredit si % regardé ≤ médiane, ou si la courbe chute juste après l'étape « percer ». |

### B. Montage thermique : comment assembler deux pièces dont l'ajustement paraît impossible ?

| Champ | Contenu |
|---|---|
| Question | « L'arbre est plus gros que le trou : comment le faire entrer ? » |
| Déroulement | Forcer → bloque ; chauffer la bague → elle grossit → glisse ; refroidit → serrée au point qu'on ne la retire qu'en la coupant (ex. couronne de démarreur sur volant moteur, roulements SKF) |
| Ce qui reste à attendre | « Chauffe-la » est devinable et tombe vers 40 % ; il reste « ça tient ? » (refroidissement). Test passé de justesse. |
| Visuel indispensable | La dilatation réelle est ~0,1 mm : **invisible**, elle doit être amplifiée et signalée à l'écran. L'interaction centrale est donc une convention, pas une chose vue. |
| Verdict | Faisable et peu cher, mais la récompense visuelle est faible. Réserve. |

### C. Verrouillage de ceinture : pourquoi suit-elle un mouvement lent puis se bloque-t-elle d'un coup ?

| Champ | Contenu |
|---|---|
| Question | Très quotidienne (« tout le monde l'a vécu ») |
| Déroulement | Tirage lent = libre ; tirage sec = cliquets centrifuges qui sortent ; freinage = bille qui roule, levier, cliquet engagé. Deux déclencheurs = deux révélations, dernière vers 70 %. Test passé. |
| Sources | ZF (communiqué cité par le rapport) ; architecture précise à choisir |
| Verdict | Bon sujet, mais 3e ceinture en 10 épisodes et même enrouleur que l'ép. 7 : **à espacer** (après 2-3 autres sujets). |

### D. Soudage par friction (remplaçant) : comment deux barres deviennent-elles une seule pièce sans flamme ?

| Champ | Contenu |
|---|---|
| Déroulement | Une barre tourne, l'autre est pressée contre → l'interface chauffe et devient pâteuse **sans fondre** (état solide, TWI) → bourrelet qui sort en chassant oxydes et saletés → arrêt, force de forgeage → coupe : une seule pièce. Possible chute : essai de rupture qui casse à côté de la soudure (à sourcer). |
| Ce qui reste à attendre | Jusqu'au bout (« ça tient vraiment ? »). Test passé. |
| Sources et limites | TWI : étapes ci-dessus, « solid-state » ; application automobile listée = **essieux et carters de camion** seulement. Turbo, soupapes : autre source à trouver avant d'en parler. |
| Faisabilité | Transformation plastique progressive à animer : coût moyen à élevé. Peu de lien avec « you ». |
| Verdict | Spectaculaire, 2e choix si A échoue à l'épreuve visuelle. |

## 3. Recommandation

**A, le filet arraché**, ouvert sur le bouchon de vidange. Motifs : quatre états visiblement différents, chacun laisse une question ouverte, la dernière ne se ferme qu'au dernier tiers ; l'erreur du raton est naturelle (serrer trop) ; l'objet est touché par le public ; le décor d'ouverture existe ; le reste tient en une scène 2D simple. Risque principal : que la coupe soit illisible sur téléphone (filets trop fins) → c'est exactement ce que l'épreuve brute doit trancher.

## 4. Épreuve visuelle brute

Animation sans voix, hors moteur (HTML/SVG autonome), ~15 s : les 5 états en coupe, le mouvement clé = le ressort qui se visse puis le bouchon qui mord. Elle valide la lisibilité et l'envie de voir la suite, pas l'habillage. Script et voix seulement après le « ok » de h.
