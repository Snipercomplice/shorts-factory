---
name: script-short
description: Écrire ou relire le script d'un short (FR ou EN) pour qu'il accroche dans les 2 premières secondes, sonne humain à l'oral et reste exact. À utiliser pour tout nouveau script.json ou toute réécriture d'accroche.
---

# script-short

> **Portée (12/11/2026)** : Shorts EN à voix seulement (format en réserve, ép. 34). Les mentions de la voix Chatterbox sont dépassées (voix = Gemini TTS Kore). Pour un film d'animation sans voix : skill `film-canvas`.

> **V2 (h 8/12/2026 23:17).** Le texte d'un Reel suit `editorial/recette.md` (V2, validée par h le 8/12/2026 à 23:17 Bruxelles, `docs/refonte_2026-12-08.md`) : chaîne de six étapes, « Écrire et monter pour l'oreille », repère de mots et de durée lu dans `editorial/en_vigueur.json` → `reperes.film`. Là où ce skill donne une autre durée, un autre nombre de mots ou une autre fin (carton d'abonnement, « follow for more », consigne d'envoi en clôture), la recette gagne. Interdits dans un script : « follow for more », « in conclusion », « thanks for watching ». Le juge du texte est rendu par un fil séparé, jamais par le fil qui a écrit.

**Avant d'écrire (15/11)** : la fiche de sélection du skill `cerveau-editorial` (spectateur, ≥ 3 concepts, critique sceptique) fixe l'angle et l'ouverture ; ce skill écrit et relit le texte du concept retenu.

Lire d'abord `production/chaine.md` (profil de la chaîne, voix, règles, interdits).

Règles tirées de trois dépôts MIT, lus le 20/10/2026 et adaptés au projet :
[vyralcontent/content-skills](https://github.com/vyralcontent/content-skills) (accroches, rétention),
[Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) (structure de script),
[blader/humanizer](https://github.com/blader/humanizer) (tics d'écriture IA).

## 0. Partir de l'exemple validé

Avant d'écrire, lire [exemple_ep03_en.md](exemple_ep03_en.md) : le dernier script validé par l'utilisateur, ligne par ligne, avec ce qui le fait marcher. Le ton voulu (« posé, humain, subtil ») s'imite mieux qu'il ne se décrit. On reprend la méthode (longueur des phrases, chiffre précis, une seule demande, annonce exacte), jamais les phrases ni la formule d'accroche. Quand un nouvel épisode est validé, l'ajouter comme exemple et garder les deux plus récents.

## 1. L'exactitude passe avant l'accroche

- Chaque chiffre dit à voix haute figure dans `facts` de `script.json`, avec son calcul ou sa source.
- Une accroche qui promet plus que ce que la vidéo démontre est refusée (exemple vécu : « 40 % de carburant en plus » alors que c'est la résistance de l'air qui augmente de 40 %).
- On n'invente aucun chiffre pour rendre une phrase plus forte. S'il en manque un, on écrit la phrase sans.

## 2. L'accroche (écrite avant le reste du script)

**Règle A du brief §2 quater (2/11, prime sur ce paragraphe)** : you + une perte (argent chiffré, corps, voiture) ou une croyance attaquée + la cause cachée jusqu'au chiffre ; `check_script.py` la bloque, le juge texte (C0) tranche le manque.

Écrire au moins 3 accroches, chacune d'un type différent :
- **Conséquence chiffrée** : le coût ou le gain concret pour le spectateur (« un quart de carburant en plus pour gagner huit minutes »).
- **Contre-pied** : une croyance réelle du public, puis ce qui se passe vraiment. Seulement si la vidéo le démontre.
- **Enquête** : « la vraie raison pour laquelle… », en nommant la catégorie de la réponse sans la donner.
- **Devinette courte** : une question à laquelle le spectateur répond dans sa tête en une seconde.

Chaque accroche doit passer ce contrôle :
- elle tient en moins de 2 secondes à voix haute (environ 6 à 9 mots en anglais) ;
- elle contient un nombre, un objet concret ou un enjeu nommé dès sa première moitié ;
- elle ouvre une question que la vidéo referme explicitement ;
- les trois couches disent la même chose : l'image du premier plan, la voix et le texte à l'écran (3 à 7 mots, qui précisent la voix sans la répéter).

Trois autres types utiles (Melvynx/video-agent-skills, MIT) : **coût caché** (ce qu'une habitude coûte sans qu'on le voie), **A contre B** (deux choix que le spectateur départage), **la question qu'on nous pose** (tirée des commentaires). Ne jamais reprendre la formule de l'épisode précédent.

Interdits en ouverture : présentation de la chaîne, « today we're going to talk about », teaser vague (« you won't believe… »), appel à s'abonner, ordre du type « stop scrolling », mise en place de plus d'une phrase avant l'enjeu.

## 3. La structure

1. **Accroche** (0 à 2 s).
1 bis. **Fausse intuition** (2 à 5 s, ajouté le 29/10, « ok intuition » de h) : une phrase qui dit ce que « you » croit, comme une évidence partagée (« You'd think… », « Most drivers… »). Le spectateur prend parti en silence, puis le chiffre le contredit avant 8 s. Interaction subtile : aucun ordre (« comment below », « pause », « guess what » interdits), seulement « you », une situation vécue et une question à laquelle on répond dans sa tête en 1 s. La question oui/non de la description reprend ce pari. Sans fausse intuition réelle, le sujet est faible (brief §0). Source : thèse de D. Muller (2008) ; non mesuré sur des shorts.
2. **Rétention** : une idée par phrase, chaque phrase associée à un plan qui montre quelque chose (`episode.json`). Une relance toutes les 8 à 10 s (un chiffre, une question, un changement de plan).
3. **Récompense** : la réponse promise par l'accroche, dite clairement.
   Une relance obligatoire entre 40 et 60 % de la vidéo (nouvelle question, chiffre ou retournement).
4. **Fin = question-titre exacte de l'épisode suivant** (décidé par h le 28/10, carte « Comment finir chaque short ? ») : la dernière phrase dite pose, mot pour mot, la question-titre du prochain épisode (« And next time, why does… »). La question d'avis oui/non sort de la vidéo : elle va dans le commentaire épinglé et la description (`publication.md/json`). Jamais d'appel à s'abonner avant la récompense.

Durée visée : 30 à 45 s (révisé le 23/10 d'après la rétention Instagram de l'ép. 3, voir section 7). Avec la voix posée actuelle, compter environ 2,2 mots par seconde en anglais, soit 65 à 100 mots. L'épisode 3 (58 s) reste l'exemple de ton, pas de longueur.

## 4. Sonner humain à l'oral

Relire le script à voix haute et supprimer :
- les contrastes artificiels « ce n'est pas X, c'est Y » (garder seulement si X est une croyance que le public a vraiment) ;
- les phrases de conclusion qui répètent la phrase d'avant (« That's the real reason. ») ;
- les listes de trois par réflexe ;
- les mots gonflés (« crucial », « game-changer », « incredible ») ;
- la question-révélation (« The result? »), les fragments en rafale (« No fluff. Just facts. »), les rappels de fin (« In short… »), les exemples inventés (« imagine a driver who… »).

La dernière phrase reprend un mot fort de l'accroche (souvent le chiffre) : la boucle pousse au revisionnage.

**Une idée, un chiffre, aucun calcul** (h, 23/10) : le spectateur ne doit pas réfléchir. Un short = une seule idée et une seule paire de chiffres, pas de chaîne de raisonnement (carré, temps de réaction, total…). La question de fin porte sur l'expérience du spectateur (« yes or no? »), jamais sur une réponse déjà donnée dans la vidéo.

**Langage parlé, jamais écrit** (règle impérative de h, 23/10) : chaque ligne doit pouvoir se dire telle quelle à un ami. Donc des phrases complètes avec sujet et verbe, des contractions (« that's », « there's »), des mots de liaison parlés (« so », « and », « then »), et pas de style télégraphique. Pas de bout de phrase sans verbe (« Tesla's family SUV. », « Same brakes. »), pas de « ? » sur un fragment (« An electric motor? »), pas de « Next: » ni de deux-points de titre. Une phrase fait au moins 5-6 mots, sauf une vraie question courte. Les fragments passent à l'écrit et sonnent faux à la voix.

Préférer des phrases assez courtes pour tenir en un souffle, à la deuxième personne, avec des mots de tous les jours, en variant leur longueur. Les nombres s'écrivent en toutes lettres (« a hundred and thirty ») pour que la voix les lise correctement.

Voix Chatterbox Turbo : au plus une balise d'émotion par vidéo, parmi celles confirmées sur la fiche du modèle (`[chuckle]`, `[laugh]`, `[cough]`), et seulement sur une phrase légère.

## 4 bis. Écrire pour l'oreille (28/10, après « les textes sont catastrophiques », h)

L'oreille ne relit pas : ce qui compte, c'est l'ordre des mots dans la phrase et le fil entre les phrases. Sources et fiabilité : `/mnt/project-files/recherche/ecriture_orale_2026-10-28.md`. Les règles marquées (auto) sont contrôlées par `check_script.py` (section « oral »).

1. **Le neuf à la fin** (auto) : le chiffre ou le mot clé est dans les 3 derniers mots de la phrase. En anglais, l'accent tombe par défaut sur le dernier mot plein, et la voix de synthèse suit cette règle. Jamais de fin sur it, them, there, you, more, much, around…
2. **Une chose neuve par phrase** : au plus un nom nouveau ; la phrase commence par ce qu'on connaît déjà (« That air… », « So your engine… »). Débit vif = moins d'idées par phrase, pas plus.
3. **Pas de réponse avant la question, pas de répétition** (auto pour la répétition) : aucune suite de 3 mots reprise de la phrase d'avant ; si l'accroche ouvre une question, la réponse arrive après 60 % de la durée.
4. **Un fil And-But-Therefore** (auto pour le « but ») : une situation, une seule bascule « but », une conséquence « so » qui découle vraiment de la phrase d'avant. Un « So » de remplissage est retiré.
5. **Aucune inversion mentale** (auto, ALERTE) : pas de « the other way around », « the opposite », « vice versa », « the former/latter », ni de phrase clivée (« X is what costs you », « it's the A/C that… »). On nomme la chose.
6. **Chaque grandeur traduite pour « you »** : un pourcentage de traînée, de couple ou de pression est suivi, dans la même phrase ou la suivante, de ce qu'il change pour le spectateur (essence, argent, mètres, secondes).
7. **Une image par mécanisme** : « like a parachute », « like your hand out the window » ; jamais un verbe qu'on ne voit pas (« pulls back on the car »).
8. **Longueur au souffle** (auto) : 6 à 16 mots par phrase, moyenne 10-13, varier.
9. **L'accroche n'a pas à résumer** (h, 28/10) : anticipation visuelle (« Watch what happens when… »), ~~situation vécue (« You're on the highway and… »)~~ (2/11 : une situation sans perte n'accroche pas, elle passe en 2e phrase ; règle A du brief §2 quater, contrôlée par `tools/accroche.py`), contre-pied, en plus des types du §2. Garde-fou : la promesse est tenue à l'image avant 8 s, et le titre écrit à l'écran porte la question.
10. **Test de l'ami** : lire d'une traite au débit de la voix ; si on reprend son souffle au milieu, couper. Une écoute à froid doit suffire pour redire la conclusion en une phrase.
11. **Voix de synthèse** : diriger l'intention dans les notes du profil (Gemini TTS : Style, Pacing) et laisser le texte porter l'accent (règle 1) ; au plus une balise en ligne, sur la bascule ; ni « : » ni « — », une virgule ou un point.

## 4 ter. Donner envie d'écouter, de comprendre et de partager (31/10, h : « drastiquement », « les gens ne partagent pas juste parce qu'on dit de partager »)
Les règles complètes sont au brief §2 bis (`studio/holo3d/BRIEF.md`), contrôlées par `check_script.py` section « envie ». L'essentiel :
1. Une scène, pas un sujet : « you » fait le geste dans la 1re phrase, au présent ; le mécanisme vient dans la scène.
2. Une personne nommée dans le texte (dad, buddy, the one who…, whoever…) : le partage naît de « c'est lui tout craché ».
3. Une ligne à répéter de 7 mots ou moins (« Hot brakes are soft brakes. »).
4. Un sourire, jamais un gag. 5. Le geste à changer dit comme un copain mécano, avec son bénéfice. 6. Une longue, deux courtes ; respiration avant le chiffre.
7. Zéro moule : « You'd think », « But + chiffre » en 3e phrase, « Send this to someone who » ne reviennent pas deux épisodes de suite (ALERTE sur les 2 premiers mots des phrases 1-2 et la dernière phrase vs les 5 derniers épisodes).
8. La fin donne un rôle au spectateur ou retombe sur la personne ; « Send this to someone who » un épisode sur deux (A/B).
9. La source du chiffre dite en trois mots. 10. `objection` dans script.json = le commentaire sarcastique probable, et une phrase y répond. 11. Pas de « can / might / maybe / some say » : le conteur affirme.
`script.json` porte `emotion` (étonnement | inquiétude | amusement) et `moteur` (paraître | protéger | clin d'œil) avant le texte.
Exemple validé par h le 31/10 : réécriture A de l'ép. 17 dans `/mnt/project-files/recherche/ecriture_envie_partager_2026-10-31.md` §3.

## 4 quater. Clarté d'abord (1/11, h : « des fois je suis embrouillé… concis, clair, que le gars se rappelle via l'impact ») — PRIME sur 4 ter
Brief §2 ter : un chiffre-clé (2 nombres au plus), une idée, 7 phrases au plus, chaque phrase seule et d'au moins 5 mots,
un seul mot pour une même chose. `script.json` porte `ligne_cle` (LA phrase à retenir, dite mot pour mot, au verdict) et
`image_choc` (la conséquence qu'on voit, dite avant 8 s). Les règles 4 ter se glissent dans ces 7 phrases ou tombent.
Après `check_script.py` : `python3 tools/critique_planche.py episodes/<id> --texte` doit sortir ok avant la voix.

## 5. Contrôle automatique, avant de générer la voix

```
python3 tools/estimate_words.py episodes/<id>/script.json
python3 tools/check_script.py episodes/<id>
```

Ajouter les accroches candidates dans `script.json` sous `"hooks": [...]` pour qu'elles soient toutes notées. Le script signale : accroche dite en plus de 3 s, phrase de plus de 4 s, image figée plus de 4 s, pas de relance entre 40 et 60 %, pas de boucle, tics IA. Les notes d'accroche et d'écriture ne marchent qu'en anglais ; ce sont des aides, pas des juges : la règle 1 (exactitude) passe avant.

Pour le titre et la description de chaque plateforme : `python3 third_party/instagram-agent-skill/humanize.py texte.txt --report` (retire les caractères invisibles et les tirets longs), puis, pour Instagram, `caption.py` (les ~125 premiers caractères visibles avant « … plus » doivent porter l'accroche ; 5 hashtags au plus).

## 6. Ce qu'on rend

- Les accroches candidates, avec leur type, et celle qu'on recommande (aussi dans `"hooks"` de `script.json`).
- La sortie de `check_script.py`, et ce qu'on a corrigé ou gardé exprès.
- Le `script.json` complet (clés de phrases inchangées si un `episode.json` existe déjà), le nombre de mots et la durée estimée.
- La liste des ancres de `episode.json` à mettre à jour si des mots ont changé.

## 7. Viralité : les trois signaux qui décident de la diffusion

Un short est d'abord montré à un petit échantillon ; il est poussé plus loin si ces trois signaux sont bons. Chaque règle ci-dessous sert l'un d'eux. Tout passe après la règle 1 (exactitude) : une erreur relevée en commentaire coûte plus qu'une accroche faible.

**Regardé plutôt que balayé (la première seconde)**
- La première image parle seule, sans le son : la question écrite en gros (3 à 7 mots) et un objet déjà en mouvement à 0,1 s. Pas de fondu d'ouverture, pas de logo.
- La voix commence avant 0,3 s.
- Titre = question de l'accroche mot pour mot, avec un chiffre précis juste après (seule recette mesurée sur les outliers de la niche, 20/10).

**Pourcentage regardé et revisionnage**
- 30 à 45 s. Plus court remonte le pourcentage regardé ; ne pas descendre sous 30 s, la réponse doit rester complète.
- Premier changement visible avant 3 s, puis une relance toutes les 5 à 8 s (chiffre qui surgit, changement de plan, question).
- L'accroche tient en une phrase, suivie tout de suite d'une image nouvelle : pas trois phrases de mise en place.
- Un chiffre « à retenir », utile au volant, affiché en gros vers la fin : c'est ce qu'on enregistre.

Mesure qui fonde ces règles (ép. 3 EN, Instagram, 1 h après publication, 23/10) : 8,7 % d'abandon dans les 3 premières secondes, donc l'accroche retient ; mais la rétention tombe à 50 % vers 12 s et 25 % vers 25 s, pendant une accroche de trois phrases (environ 10 s) avant la première explication. Durée de vue moyenne 16 s sur 58 s, 0 enregistrement. Un seul short et une heure de recul : à confirmer au bilan.
- Donner la réponse promise après 60 % de la durée, pas avant : la promesse tient le spectateur.
- Dernière phrase qui retombe sur l'accroche (le même chiffre ou le même objet), pour que la reprise du début paraisse naturelle.

**Commentaires et partages**
- Une seule demande : une question d'avis à un mot, choix binaire (« 50 or 100? »), dite à la fin, écrite dans la description et postée en commentaire épinglé.
- Un fait que le spectateur a envie d'envoyer à quelqu'un : utile au volant, ou qui contredit une croyance répandue. Le choix du sujet compte plus que l'écriture.
- Pas d'appel à liker, ni de « comment X for part 2 » : YouTube et TikTok les traitent comme de l'appât à interactions.

**Ce qui protège la chaîne (survie du compte)**
- Chaque short apporte une explication propre, avec ses chiffres sourcés : c'est ce qui sépare une série d'un « contenu produit en masse » au sens des règles de monétisation de YouTube.
- Varier la forme d'un short à l'autre (accroche, premier visuel, musique), garder la même voix et la même identité.
- Mention « contenu modifié ou synthétique » toujours cochée.
- Ne jamais republier une vidéo déjà en ligne, même retouchée, ni supprimer puis renvoyer un short qui marche mal.
- Cadence régulière (mêmes créneaux chaque jour, `config/publication.json`), sans rafale.

Confiance : moyenne (environ 70 %) sur la durée cible et le placement de la réponse, déduits du fonctionnement connu du fil Shorts et pas encore mesurés sur nos chiffres. Le bilan à 2 semaines tranche : si « pourcentage regardé » est bas, raccourcir encore ; si « choisi de regarder » est bas, retravailler seulement la première seconde.
