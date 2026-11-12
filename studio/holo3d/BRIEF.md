# Brief unique : produire un épisode « Under the Hood » de bout en bout

Version 2.9 · 02/11/2026 (v2.9 = règle A de l'accroche §2 quater : you + perte ou croyance attaquée + manque, 3 accroches candidates, contrôle `tools/accroche.py` dans check_script et critère C0 du juge texte ; retour externe jugé juste par h le 2/11 « ce n'est pas encore bien » ; remplace pour la 1re phrase la règle 1 du §2 bis ; v2.8 = portes mesurables du sujet §0, file `sujets/file_sujets.json` contrôlée par `tools/sujets.py`, H = le raton laveur peut faire l'erreur, juge sujet à S+E+D+I ≥ 10, h 1/11 « il faut que les SUJETS soient vraiment bien » ; v2.7 = héros muet : le raton laveur fait l'erreur et la subit en comique, critère « drôle ? » §7 O qui remplace le « sourire » du §2 bis, chaque juge annonce un % regardé et des partages ‰ prévus, h 1/11 16:13Z ; v2.6 = un juge par étape, dossier de bord commun, veille hebdomadaire contre les chaînes virales en permanence, §6 bis, h 1/11 ; v2.5 = clarté et impact §2 ter, juge de clarté avant la voix, h 1/11 ; v2 : 30/10, v1 : 29/10 ; v2.2 = exceptions en description ; v2.3 = 4 plans nouveaux ; v2.4 = écriture qui donne envie de partager §2 bis + 2 plans vraiment nouveaux, h 31/10 soir) · remplace STYLE.md, PROCEDURE.md, le plan de reprise du 28/10 et les consignes de
mise en scène dispersées (archivés, voir annexe A). En cas de conflit avec un ancien document, **ce brief gagne**. Seule
exception : une nouvelle consigne écrite de h dans le fil.

**Ce qui change en v2** (chaîne fixe, plan `docs/chaine_fixe_plan_2026-10-30.md` validé par h ; recherche
`recherche/chaine_automatique_modeles_2026-10-30.md` §3, règles 1, 5, 8, 12) : l'IA n'écrit que `script.json` et
`decoupage.json`, le code fixe fait le reste (§6) ; deux portes pour h au lieu de quatre ; premier cadre lisible sans le son
(§2) ; rythme « le meilleur de chaque approche » (§4.3 règle 9) ; son : un son par changement, coupe J, silence avant le
chiffre (§5) ; variété obligatoire d'un épisode à l'autre (§4.5) ; **aucun crédit** nulle part (h, 29/10) ; budget ≤ 60 k
tokens (§9). h, 30/10 : « nous voulons le meilleur de chaque parti, garde l'esprit ouvert » : aucune règle de forme ici
n'est un dogme ; quand un plan demande autre chose, on le fait et on l'écrit dans `decoupage.json` (`note`).

Tu es le fil de production. Tu exécutes ce brief seul, dans l'ordre, sans recherche ni nouvelle idée de style.
Tu ne lis que le dépôt (branche ci-dessous), `/mnt/project-files/lecons_actives.md` (règle du projet) et la fin de
`journal.md`. Tout ce qui est utile du reste est déjà ici.

## 0. Avant tout : le sujet (ajouté le 29/10 après le verdict de h sur l'ép. 7)
Vérifier dans `episodes/CATALOGUE.md` du dépôt que le mécanisme n'a pas déjà été expliqué ni cité en passant, et que le
sujet explique un mécanisme que le spectateur ignore (pas un conseil connu de tous). Sinon, ne pas produire : proposer un
autre sujet du catalogue à h. Un sujet n'est jamais gardé parce que son texte ou son décor existent déjà.
Lire aussi le dernier radar des tendances (`recherche/radar/<date>.md`, chaque lundi) : à note égale, le sujet qui
répond à une question qui monte, à une actu ou à la saison passe devant (ajouté le 29/10, h : « s'ouvrir aux tendances »).
Il faut aussi une **fausse intuition** répandue à contredire (ce que le spectateur croit sur ce mécanisme) ; si on n'en
trouve pas, le sujet est faible (ajouté le 29/10, « ok intuition » de h).

**Grille de partage** (29/10, h : « choix des sujets… qui permet aux spectateurs d'envoyer aux autres ») : chaque sujet
est noté avant le texte, 0 à 3 par critère, total sur 12. ~~On ne produit qu'à **≥ 9**~~ (remplacé le 1/11 par les
portes ci-dessous : l'ép. 16, noté 9, a fait 30 % regardé et 0 partage) ; le classement tenu à jour est dans
`episodes/CATALOGUE.md`, généré depuis `sujets/file_sujets.json`.

| Critère | 0 | 3 | Question de contrôle |
|---|---|---|---|
| **S** Surprise | rien à contredire | la plupart des gens croient l'inverse | Quelle phrase « You'd think… » la majorité dirait-elle ? |
| **E** Enjeu pour « you » | curiosité pure | argent, sécurité ou usure, avec un geste à changer demain | Que fait le spectateur autrement après ? |
| **D** Destinataire | personne | une personne précise vient en tête (le père qui laisse chauffer, l'ami qui pompe le frein) | « Je l'envoie à … parce que … » se complète-t-il tout de suite ? |
| **I** Une image | il faut une coupe abstraite | le mécanisme se voit en une image, texte caché | Quelle image unique raconte tout ? |

Calage sur nos deux seules données : ép. 7 ceinture S3 E2 D1 I3 = 9 (rétention en plateau 50 %) ; ép. 8 différentiel
S1 E0 D0 I3 = 4 (chute continue). 0 partage sur les deux : D n'était pas travaillé. La phrase à partager vient de D
(« Raison de partager », §2). Pourquoi ces critères : surprise et utilité pratique augmentent le partage d'un contenu
(Berger et Milkman 2012), on partage ce qui fait bien paraître ou règle un débat (Berger, *Contagious*, STEPPS).
Confiance moyenne : deux épisodes seulement ; recaler les notes au bilan du 06/11 avec les partages réels.

**Portes mesurables** (v2.8, 1/11, h : « il faut que les SUJETS soient vraiment bien » ; remplacent le seuil ≥ 9 et
la sélection « au jugé » dans le catalogue). Un sujet n'entre en production que s'il est dans `sujets/file_sujets.json`
et passe `python3 tools/sujets.py --prochain` (portes vérifiées par le CODE), PUIS le juge indépendant
`tools/juges.py sujet` (jugement ; seuils revérifiés par le code sur sa grille) :
1. **S+E+D+I ≥ 10 sur 12, E ≥ 2 et D ≥ 2** (un sujet sans enjeu ou sans destinataire ne se partage pas : ép. 8, 16).
2. **H ≥ 2, le héros** : le raton laveur peut FAIRE l'erreur du spectateur par un geste visible et la SUBIR (action
   flat2d pride, slip, splash, smoke, thrown, sweat ; §4.6). Pas de geste-erreur = sujet faible pour nous.
3. **Preuve que la croyance est répandue** (source, saisie YouTube du radar, panneau, enquête) : une fausse intuition
   que personne ne croit ne règle aucun débat.
4. **Perte visible à 0 s** : corps, voiture ou argent avec un montant qui compte (« 1-2 cents par plein » = non). Un
   « conseil de saison » sans perte montrée à 0 s ne passe pas (ép. 13, 15, 16 : 30-44 % regardé).
5. **Scènes de la bibliothèque** (SCENES.md §1) ; une scène manquante met le sujet « en attente de scène » (ligne dans
   `episodes/scenes_a_faire.md`) au lieu de le produire mal.
6. **Espacement** : pas de mécanisme voisin (`proche_de`) dans les 3 derniers épisodes.

Classement = S+E+D+I + H + bonus mesuré par type (`python3 tools/sujets.py --bilan` : au 1/11, « danger pour le corps »
retient le mieux, 61 % regardé médian ; « mythe d'argent » se partage le mieux, 1,3 ‰ ; « conseil de saison » retient le
moins, 39 %). Confiance faible (1 Reel par sujet) : le bonus départage, il ne choisit pas. Recalage au bilan du 06/11 :
si les sujets passés par les portes n'ont pas une médiane ≥ 50 % regardé et ≥ 2 ‰ de partages sur 6 épisodes, revoir
les portes. Juge refuse → `python3 tools/sujets.py --rejeter <id> "raison"` et sujet suivant, sans discuter.
Publié → `python3 tools/sujets.py --fait <id> <episode_id>`. La file se remplit par la veille du mardi et le radar du
lundi : moins de 3 sujets éligibles = en ajouter avant la routine du lendemain.

## 1. Le but, le public, le critère

- **But** : un short vertical en anglais qui fait comprendre UN mécanisme de voiture à quelqu'un qui scrolle, et
  qui le retient jusqu'au bout. Expliquer passe avant montrer ce qu'on sait faire (h, 29/10).
- **Public** : conducteurs anglophones, téléphone, souvent sans le son, 2-3 s d'attention par plan.
- **Réussi si** : (1) un inconnu qui voit les images clés **texte caché** raconte le mécanisme ; (2) aucune image
  vide, floue ou buggée à 10 i/s ; (3) h dit « ok vidéo ép. N ». Les stats jugent ensuite.

## 2. Structure de l'épisode (texte = `episodes/<id>/script.json`, déjà validé ou à faire valider)

| Temps | Rôle | Ce que dit la voix | Ce que montre l'écran |
|---|---|---|---|
| 0-3 s | Accroche | Une phrase parlée qui ouvre un manque : « you » + une perte (argent chiffré, corps, voiture) ou une croyance attaquée, la cause cachée jusqu'à 5-8 s (règle A, §2 quater) | **Le premier cadre se comprend SANS le son** (règle 1) : le sujet ET la tension visibles à 0 s (la voiture qui pile, la roue qui bloque, la jauge qui monte), un texte court en gros ; plus de la moitié des lectures démarrent sans son, la décision de balayer se prend en 1,4-2,3 s. Contrôle planche : l'image 0 s est jugée sous-titre caché (§7 A0). Rien d'autre d'écrit avant d'être dit |
| 3-5 s | Fausse intuition JOUÉE | Une personne fait le geste dans la scène (« your foot resting on the brake the whole way down ») : le spectateur se reconnaît et parie en silence. Jamais « You'd think » deux épisodes de suite (§2 bis, règle 7) | L'indicateur (§4.3) montre l'état attendu en blanc : c'est le pari du spectateur |
| 5-8 s | Le chiffre | Le chiffre surprenant qui contredit l'intuition, traduit pour « you » | L'indicateur bascule sur le mot ; révélation avant 8 s |
| 8-20 s | Les étapes | Le mécanisme, une étape par phrase, une seule bascule « but » | Une étape = un plan = un verbe visible ; barre d'étapes |
| 20-25 s | Verdict | La règle à retenir, en une phrase | Image fixe ≥ 2 s, A et B côte à côte si « A ou B ? » (l'image qu'on enregistre) |
| fin | Rôle | La fin donne un rôle au spectateur (« you've got one sentence to fix it ») ou retombe sur la personne de la règle 2 ; en alternance un épisode sur deux : « Send this to someone who <geste> » (test A/B, 31/10) | La personne visée ou le geste, plan le plus parlant |

**Interaction subtile** (h, 29/10 : « ok intuition », « faut les faire interagir subtilement ») : on ne donne aucun
ordre au spectateur ; il parie en silence (intuition), découvre qu'il avait tort (chiffre), vérifie au verdict. Moyens :
« you » + une situation qu'il a vécue ; une question à laquelle il répond dans sa tête en 1 s ; l'indicateur montre son
pari avant de basculer. Interdits : « comment below », « pause the video », « guess what », sondage ou compte à rebours
à l'écran. La question oui/non de la description reprend le pari (« Did you think the A/C cost more? »). Source :
thèse de D. Muller (2008, vidéos de physique : partir de l'idée reçue fait mieux apprendre qu'une explication claire
seule). Non mesuré sur des shorts : à juger sur nos stats au bilan.

Deux montages : **YouTube ≤ 30 s** (on fait celui-là d'abord) ; **TikTok/Reels 35-45 s** = mêmes plans + les
phrases `lines_tiktok` (une preuve chiffrée en plus), fait **après** le verdict de h sur le YouTube, pour ne pas
rendre deux fois une direction refusée. La question oui/non (vécu du spectateur) va en description (dernière
ligne) et en 1er commentaire posté par la tournée (YouTube et Instagram), jamais dans la vidéo. Pas d'épinglage :
aucune API ne le permet et h ne fait plus ce geste (31/10).

## 2 bis. Écriture qui donne envie d'écouter, de comprendre et de partager (h, 31/10 : « drastiquement », « subliminal », « plus profond, plus factuel, plus charismatique »)

Diagnostic du 31/10 : % regardé Instagram 71 % (ép. 7) → 31 % (ép. 16) pendant que l'image s'améliorait ; neuf textes de
suite avec le même moule (« You'd think », « But + chiffre », « Send this to someone who »). Recherche :
`recherche/viralite_psychologie_exemples_2026-10-31.md` (moteurs du partage : paraître, émotion activante, utilité,
clin d'œil à un proche, protéger ; Berger 2014, Berger & Milkman 2012, Brady 2017, Muller 2008, Mosseri 2024) et
`recherche/ecriture_envie_partager_2026-10-31.md` (réécritures). Contrôle : `tools/check_script.py` section « envie ».

Avant d'écrire, deux mots en tête de `script.json` (`emotion`, `moteur`) : l'émotion activante visée (étonnement,
inquiétude, amusement ; jamais tristesse ni calme) et le moteur de partage (paraître malin, protéger un proche, clin d'œil).

Les onze règles (elles s'ajoutent au §3, qui reste en vigueur) :
1. ~~**Une scène, pas un sujet.** La 1re phrase met « you » quelque part, en train de faire le geste, au présent.~~ **2/11 : la scène passe en 2e phrase** (« fausse intuition JOUÉE », 3-5 s) ; la 1re phrase suit la règle A du §2 quater. Le mécanisme arrive dans la scène, jamais avant.
2. **Une personne dans le texte.** Le proche qui fait le geste existe dans les mots (« the one who rides the brake every ski trip », « whoever kicks their feet up on the dash »).
3. **Une ligne à répéter**, 7 mots ou moins, vraie, qu'on redit au dîner (« Hot brakes are soft brakes. »).
4. ~~**Un sourire par épisode** : une exagération juste, une pique tendre, une image familière. Jamais un gag.~~ **1/11 (h : « héros muet, gestes drôles ») : un moment DRÔLE VU, pas écrit** : le raton laveur fait l'erreur de l'épisode et la subit à l'image (il glisse, se fait éclabousser, noircir, projeter, sa fierté retombe : `actions`, §4.6). Le texte reste sérieux et factuel ; c'est l'image qui fait sourire. Contrôlé par le juge planche (§7 O), jamais par le texte seul.
5. **Le cadeau** : le geste à changer dit comme un copain mécano, avec son bénéfice immédiat.
6. **Rythme de parole** : une longue puis deux courtes ; respiration avant le chiffre ; un mot refrain.
7. **Zéro moule visible** : les deux premiers mots des phrases 1-2 et la dernière phrase ne reprennent aucun des 5 derniers épisodes (ALERTE) ; trois formes tournent (vécu, pari, enquête).
8. **La fin donne un rôle** (voir tableau §2) ; « Send this to someone who » un épisode sur deux, pour mesurer.
9. **La preuve dans la phrase** : le chiffre clé vient avec sa source dite en trois mots (« in NHTSA's tests », « trauma surgeons call it »).
10. **Répondre à l'objection sarcastique avant qu'on l'écrive** : `objection` dans `script.json` = le commentaire moqueur le plus probable ; une phrase de la vidéo y répond.
11. **Une voix qui sait** : pas de « can », « might », « some say », « maybe » ; le conteur affirme, chiffre à l'appui, et dit ce qu'il ferait lui.

Mesure : partages pour 1 000 vues Instagram à J+2 (base 31/10 : médiane 1,3 ‰, meilleur 3,3 ‰), % regardé,
enregistrements. Cible sur 6 épisodes : médiane ≥ 3 ‰ et % regardé ≥ 50 %. Sous 2 ‰ après 6 épisodes, on revient
au tableau §2 seul et on cherche ailleurs. Le juge planche/vidéo note aussi les règles 1, 2, 3, 9, 10 (0/1).

## 2 ter. Clarté et impact : une écoute suffit (h, 1/11 : « des fois je suis embrouillé devant le reel, ça doit être concis, clair, et que le gars se rappelle via l'impact »)

**Cette section prime sur le §2 bis.** Les règles 2, 4, 9, 10 du §2 bis se glissent DANS les 7 phrases (un mot, une
incise), jamais en phrase de plus ; si elles n'y tiennent pas, on les laisse tomber. Diagnostic et preuves :
`recherche/clarte_impact_ep07-21_2026-11-01.md` (ép. 19 = 6 nombres et 12 phrases, ép. 20 = 5 nombres et 9 phrases,
contre 1-2 nombres et 7 phrases pour les épisodes les mieux regardés : ép. 7 73 %, ép. 18 65 %, ép. 10 62 %).

- **C1 Un chiffre-clé, deux nombres au plus** dans la voix (la vitesse de la scène compte). Les autres grandeurs passent
  en image (la voiture qui s'arrête après l'obstacle), jamais en mots. `check_script` : ALERTE dès 4 nombres.
- **C2 Une idée, sept phrases.** Une seule chaîne cause → conséquence ; tout ce qui n'y sert pas sort (loi, année,
  organisme, cas particulier : en description, ligne « Good to know: »). ALERTE dès 9 phrases.
- **C3 Chaque phrase se comprend seule** : sujet + verbe, 5 mots au moins, aucun pronom flou, un seul mot pour une même
  chose d'un bout à l'autre (pas « low beams » puis « your light » puis « halogen »). ALERTE sous 5 mots.
- **C4 `ligne_cle`** dans `script.json` = la phrase à retenir, dite mot pour mot, placée au verdict (20-25 s) ; c'est
  aussi la carte finale. Test : un juge qui entend le texte une fois doit la restituer (`critique_planche.py --texte`).
- **C5 `image_choc`** dans `script.json` = la conséquence qu'on VOIT pour le corps, la voiture ou l'argent, dite et
  montrée avant 8 s (les jambes, la voiture qui finit dans celle de devant). Un pourcentage, un degré, une densité ne
  sont pas un impact. Sujet sans image choc = sujet faible (§0, critère I).
- **C6 La voix appuie une seule phrase** : `voix_gemini.py` lit `ligne_cle` et demande une respiration avant et un débit
  plus lent sur elle seule (mesuré : 0,00 s de pause avant le mot-clé sur les ép. 7-21). Pas d'`atempo` au-dessus de
  1,05 : couper un mot plutôt qu'accélérer la voix.
- **C7 Fin dite en clair** : le geste à faire ou la phrase à dire à quelqu'un. Une fin implicite (test A/B du §2 bis)
  reste permise si la `ligne_cle` a déjà donné le geste ; jamais une devinette.

## 2 quater. Règle A : l'accroche ouvre un manque (2/11, retour externe sur les ép. 22-24 jugé juste par h : « ce n'est pas encore bien »)

**Ce qu'elle remplace** : pour la 1re phrase seulement, la règle 1 du §2 bis (« une scène, pas un sujet » : you en train
de faire le geste). Cette règle produisait des descriptions de la situation sans enjeu ni question (« You change your oil
every 3,000 miles, like the sticker says. », « On freezing mornings, you start the car and wait. », « Clocks just went
back. ») ; la scène reste, en 2e phrase. Tout le reste (§2 ter, ≤ 3 s, 5 mots au moins, langage parlé) reste en vigueur.

Mesure de départ (`python3 tools/accroche.py --historique`, 2/11) : 13 accroches publiées sur 19 n'ont ni perte ni
croyance attaquée ; % regardé IG approché médian 42 % pour elles, contre 50 % (perte sans manque visible, n = 5) et 69 %
(ép. 7, croyance attaquée, n = 1). Confondu avec le type de sujet (danger retient mieux) : indice, confiance faible.
`hookscore.py` notait déjà l'accroche de l'ép. 24 « WEAK, point faible STAKES », en ATTENTION que personne ne lisait.
Référence : outliers auto du 20/10 (« the motor blew up », « don't do this to your customers », question mot pour mot),
Loewenstein 1994 (curiosité = manque précis, comblable vite).

- **A1 Parler à « you »** : you / your, ou un impératif (« Never… », « Stop… »).
- **A2 Une perte pour lui** : argent avec un montant qui compte, corps ou voiture ; ou une croyance qu'il a, attaquée
  (« Premium gas is a waste of your money in most cars. »). Une situation décrite sans perte = refusée.
- **A3 Un manque précis, pas comblé** : la cause, l'objet ou le pourquoi reste caché jusqu'au chiffre (5-8 s). Ne pas
  donner la réponse en 1re phrase (ép. 13, 16 : 30-33 %) ; pas de piège à clic que la vidéo ne paie pas avant 8 s ;
  vraie telle quelle (pas de « might », règle 11 du §2 bis : on affirme ce qui est vrai, « in most cars » si besoin).
- **A4 Trois candidates** dans `script.json` → `hooks`, une par forme (perte chiffrée et cause cachée ; interdiction et
  objet caché ; croyance attaquée et pourquoi caché) ; le juge texte choisit et `lines[0]` reprend la retenue. La forme
  tourne d'un épisode à l'autre (règle 7 du §2 bis).
- **A5 L'écran dit la même perte à 0 s** : la `note` à `at: 0` (question-titre, A0 du §7) porte le même mot de perte
  que la voix.

Contrôles : `check_script.py` section « accroche » (A1, A2 en ALERTE ; A3, A4 en ATTENTION) ; juge texte
`critique_planche.py --texte` critère **C0** (P0 si aucune question précise après la 1re phrase, aucune perte, réponse
déjà donnée ou promesse non tenue). **Pari mesuré** (seules les accroches changent, le reste de la recette non) : sur les
6 Reels suivants, médiane des vues IG à 24-48 h ≥ 3 000 (base ép. 18-23 : ~2 050) sans % regardé médian sous 50 %
(base 55 %), et taux de balayage à 3 s (`mesures/accroche_ig.csv`, si l'API le donne) plus bas que la médiane des ép.
18-23. Sinon on revient à l'accroche du §2 et on cherche ailleurs. Bilan dans la vue d'ensemble.

## 3. Écriture orale (vérifier avant la voix ; `tools/check_script.py` doit sortir 0 ALERTE)

Langage parlé : phrases complètes de 8 à 15 mots (jamais de fragment de 2 mots, aucune au-delà de 16),
contractions, liaisons « so / and / but ». Le mot neuf ou le chiffre en fin de phrase. Une chose neuve par phrase.
Aucune réponse avant la question, aucune répétition de 3 mots entre phrases voisines. Une seule bascule « but »,
des « so » qui découlent vraiment. Interdits : *the other way around, the opposite, vice versa*, phrases clivées,
« : » et « — ». Chaque grandeur suivie de sa conséquence pour « you ». Une image par mécanisme (« like a
parachute »). **Une idée, un chiffre, aucun calcul.** Tout chiffre dit figure dans `facts` avec sa source. Écran et
description : mph + km/h arrondis à l'unité (30 mph = 48 km/h), distances en mètres.

## 4. L'image : motion design 2D `flat2d` (h, 29/10 21:19Z : « PERFECT »), la 3D `holo3d` passe en archive

**Depuis le 29/10, le style de la série est le motion design 2D** : fond `"type": "flat2d"`, charte
`studio/flat2d/CHARTE.md` (palette marque, voiture crème dessinée, graphes qui se tracent, schémas de flux, chrono
persistant, mouvement continu et coupes rares depuis le 30/10, boucle fin = début), référence à copier : `episodes/en_ep09_warmup_2d/`.
Rendu complet DANS LE CLOUD (~4 min pour 27 s) : l'étape 6 (rendu Mac) ne sert plus pour un épisode 2D, la planche
puis le rendu se font dans le fil. Les règles de mise en scène §4.3-4.4, le contrôle §7, le son §5 et les portes §6
restent valables ; ce qui suit sur `holo3d` (§4 ci-dessous, réglages 3D) ne sert que pour reprendre un ancien épisode.

### Archive : scène `holo3d` en direction « v3 clarté » (validée par h le 29/10 01:37Z)

Référence à copier : `episodes/en_ep06_v3/episode.json`. DSL complet : `studio/holo3d/README.md` +
en-têtes de `studio/runtime/elements/hud.js` (`hud`, `callout`, `steps`, `arrow`, `versus`).

### 4.1 Réglages fixes (ne pas toucher sans raison écrite)
- Fond : `"variant": "Torched Graphite", "bloom": 0.5, "bloom_threshold": 1.4, "exposure": 1.45, "env": 1.1,
  "fog": 0.006, "fill": 1.1, "vignette": 0.12, "scanlines": 0, "aberration": 0, "bg_glow": 0, "rim_color": "#8fb4ff"`.
  Thème `bg #1d2a3d`, `bg2 #2a3c56`, accent `#FF6B1A`, froid `#38d6ff`. Image **claire**, objet entier et éclairé.
- Chaque plan 3D : `look: "solid"`, `air: 0`, `swirl: 0`, `grid: 0`, `pool: 0`, `platform: 0`, `reflect: 0.1`,
  `drift: 0.35`, `exposure: 1.0`, `lights: 1`.
- **Interdits** : flash blanc (`flash_at`), balayage (`scan_at`), rayons X Fresnel en bloc, particules `air`,
  EdgesGeometry sur tout le modèle, carrosserie en primitives, macro sur le maillage « Engine » (c'est une boîte),
  rotation autour de la voiture « pour faire joli », lettres qui défilent, chiffre inventé.

### 4.2 Montrer le mécanisme (boîte à outils)
| Pour montrer… | Recette |
|---|---|
| L'air qui glisse / entre | `flow` 0-1 (lignes à tirets blanches), `flow_open` 0-1 (lignes orange qui entrent par la vitre et font le sillage), `flow_speed` |
| L'intérieur | `hide: ["roof"]` (toit + vitres ôtés, vue `top` ou `side`) ; `hide: ["hood_all"]` (capot ôté) |
| Une pièce qui travaille | `ac: 1` (compresseur + courroie animée), `heat: 1` + `fx_in`, `cold`, `exhaust` (fumée du pot, `exhaust_hot` 0-1 blanc→orange) |
| Une force, un trajet | élément `arrow` qui se trace (`anchor` 3D + `pts`, `dur` 0,6-0,7, `width` 14-26) |
| Un mouvement | `drive` (m/s) + `drive_at` + `stop_at` ; le plan suivant repose la voiture avec `x` |
| Le moment clé | `slow` (0,2-0,25, 1,5-2 s) dès le mot d'avant + `shake_at` (0,05-0,08) + `hud` (`hit_at`) + riser/impact |
| Nommer une pièce | `callout` posé sur la pièce au mot qui la nomme |
| Décor qui raconte | `tunnel` 0,35 (soufflerie), `city` 1 (en ville), `wall` 1 (mur + immeuble de 3 étages) |

Cadrages (`cam` → `cam_to`, un seul mouvement par plan, figé pendant une révélation) : `hero`, `hero_tight`,
`side`, `door`, `rear34`, `top`, `hood`, `wall`… (table du README). Sens fixe : la voiture regarde vers la droite.
Une pièce absente du modèle se code seulement si c'est une pièce simple (siège, courroie, mannequin articulé en
segments) ; vérifier sa licence si c'est un fichier (CC0 ou dessin maison seulement : h refuse tout crédit, donc plus de CC-BY).

### 4.3 Mise en scène : les 12 règles (elles priment sur la beauté)
1. Un plan = une phrase = **un verbe visible** qui arrive à un objet.
2. Un seul point focal, ≥ 1/3 de l'image ; le reste plus sombre.
3. Cause et effet dans le même cadre, reliés par un mouvement (ligne d'air, flèche, courroie).
4. **Un indicateur persistant** choisi avant le découpage (balance A/B, jauge, flèche de force) : même place,
   change quand la voix le dit, porte le verdict. Pas de chiffre sans source dessus.
5. **Orange = ce qui coûte, une seule chose orange par plan.** Blanc = neutre, cyan = froid, gris = décor.
6. Rien n'apparaît avant d'être dit (sauf la question-titre). Révéler sur la 2e moitié du plan.
7. Une **phrase-clé de 2 à 5 mots** par plan, en haut (y 230, Inter 900, ≤ 6 mots/ligne), qui dit la conséquence ;
   sous-titres petits et discrets (`captions` : `max_chars` 30, `group` 5, `size` 40).
8. Une grandeur se compare à une référence visible (flèche à côté de son fantôme, barre à côté d'une autre).
9. ~~**Rythme : une coupe toutes les 2 à 3 s, jamais < 2 s (sauf accroche 0-3 s), jamais > 3 s.**~~ **Rythme = le meilleur
   des deux approches** (h, 30/10 : mouvement continu par défaut, puis « le meilleur de chaque parti, garde l'esprit
   ouvert ») : (a) par défaut la caméra ne s'arrête jamais, chaque changement de décor passe par un mouvement (`cam`,
   scènes qui bougent d'elles-mêmes) et un changement visuel tombe sur un mot au moins toutes les 4 s (lint) ; (b) une
   **coupe franche** quand le plan la demande : un pic (chiffre, échec), un changement d'échelle (vécu → mécanisme), ou
   un contraste à faire claquer (avant/après). Pas de quota : 0 coupe si rien ne l'appelle, 4 si l'épisode est une suite
   de chocs ; ce qui est interdit, c'est la coupe sans raison et le plan figé (les explicatifs à millions de vues ont 0-2
   coupes en 30-50 s ; MrBeast coupe toutes les 2 s : les deux marchent parce que chaque choix sert le plan).
   Chaque coupe change le cadrage ET reprend un objet du plan d'avant (raccord). Jamais deux plans de suite au même cadrage.
10. Barre d'étapes `steps` (points seuls, `labels: false`) : le spectateur sait où il en est.
11. Abstraire quand le mécanisme est caché (toit/capot ôtés, schéma simple) ; la 3D n'est pas un but.
12. Un effet = une information ; sinon il saute.

### 4.4 Relier les plans : le scénario visuel (ajouté le 29/10, « ok » de h ; détail et sources :
`/mnt/project-files/recherche/scenarisation_modeles_2026-10-29.md`)
Les 12 règles règlent chaque plan ; celles-ci règlent ce qui les relie. Non mesuré sur des shorts : à juger sur la
rétention 8-20 s.
- **T1. Donc / mais** : chaque phrase découle de la précédente (donc) ou la contredit (mais), jamais « et puis ».
  Contrôle : entre deux lignes, « donc » ou « mais » s'insère ; sinon réécrire ou couper.
- **T2. Fil rouge visuel** : un OBJET (pas l'indicateur, qui porte une valeur) présent du plan 1 au verdict et qui
  change d'état (traces de pneus, goutte d'essence, flèche de force). Contrôle : visible sur ≥ 4 images de la planche.
- **T3. Transformer au lieu de remplacer** : l'objet d'un plan devient celui du suivant (arc → barre, barre → boîte).
  Au moins 2 transformations par short ; toute autre coupe garde un raccord de forme ou d'objet.
- **T4. Montrer le contre-exemple** : la fausse intuition a son plan où l'on VOIT ce qui casserait sans le mécanisme
  (ripage, choc, surchauffe), avant la solution. C'est le pic de tension.
- **T5. Vécu → mécanisme → vécu** : on entre dans la pièce par un zoom continu (sans coupe) et on ressort sur la
  voiture entière pour le verdict.
- **T6. Planter / payer** : l'image du verdict est plantée dès le plan 1 ; le verdict reprend la forme et le cadrage du
  plan 1 (la fin répond au début, boucle).
- **T7. Courbe de tension** : chaque plan noté 1-5 ; profil 3 accroche, 4 chiffre, 5 contre-exemple, 2 explication,
  4 verdict ; jamais deux plans de suite à 2 ou moins ; plans plus courts avant un pic.

Zone sûre (vérifiée par `tools/qa_video.py` sur un rendu SAFE_ZONE, plus sur chaque image de la planche) : rien
d'important dans les 230 px du haut, sous y = 1440, ni dans les 230 px de droite entre y 900 et 1440. Sous-titres
y 1370, largeur ≤ 600 px / 16 caractères (défaut de `make_episode.py`), étiquettes de scène bornées à x 840, carton final
à y 850 (corrections du 30/10 : l'ép. 10 publié avait 4 textes sous les bandes de l'interface).

### 4.5 Variété : chaque épisode a une chose qu'aucun autre n'a (règle 12, ajoutée en v2)

**31/10 soir (h : « beaucoup de plans se ressemblent » malgré les 4 plans « nouveaux ») :** un miroir, une teinte ou la pluie sur la même scène restent la même image pour l'œil. En plus des 4 plans nouveaux au sens de `plans_vus.py`, chaque épisode a **au moins 2 plans vraiment nouveaux** : scène ou action jamais vue dans les 10 derniers épisodes (coupe du mécanisme de l'épisode, scène vécue de la règle 1 du §2 bis). `plans_vus.py` les compte à part (« vraiment nouveaux ») ; sous 2, la routine dessine la scène manquante (consigne point 1 bis, 40 k tokens) avant de rendre.
YouTube démonétise une chaîne entière pour « contenu inauthentique » (15/07/2025) quand les vidéos sont « produites en
série avec des différences superficielles » ; l'IA est autorisée, la bibliothèque figée est le risque. Donc, par épisode :
- **une chose neuve** : une scène de la bibliothèque jamais utilisée, une scène neuve (codée par Fable, ≈ 30 k tokens,
  versée à `SCENES.md`, au plus une par épisode), un décor ou une métaphore qu'aucun épisode n'a (noté dans
  `decoupage.json` → `nouveaute`, contrôlé par le lint quand le champ existe, sinon sur la planche) ;
- **accroche, premier visuel et musique différents** des 3 derniers épisodes (musique : lint ; premier visuel : la
  planche de l'épisode précédent est regardée à côté, deux images 1 qui se ressemblent = refaire) ;
- si deux épisodes de suite se ressemblent sur la planche, la scène neuve passe de « au plus une » à « obligatoire » ;
- **au moins 4 plans nouveaux par épisode** (h, 31/10 : « les plans sont souvent les mêmes, il faut au moins 4 nouveaux
  plans par reel ») : 4 plans que les 5 épisodes précédents n'ont pas montrés (nouvelle scène, nouvelle action, ou deux
  changements parmi ambiance, cadrage, angle : pluie + gros plan, miroir + crépuscule…). Porte bloquante du lint
  (`tools/plans_vus.py`) ; leviers sans dessin dans `studio/flat2d/SCENES.md` §4 bis ; **un décor par épisode selon le mood** (h 1/11 soir, 12 ambiances `decor` sur street/road/station, SCENES.md §4 ter, plus de neige avant décembre, lint : décor absent des 3 derniers épisodes) ; le même plan au plus 2 fois
  dans un épisode (la boucle début = fin compte pour 2). Mesure du 31/10 : ép. 14 = 2, ép. 15 = 2, ép. 16 = 1.

### 4.6 Le héros muet : le raton laveur fait l'erreur et la subit (h 1/11 16:13Z, carte « Héros muet, gestes drôles »)

Pourquoi (écart au viral du 1/11, `strategie/ecart_viral_2026-11-01.md` §2-4) : 0 humour en 22 épisodes, partages 0,7 ‰ ;
chez Zack D. Films un personnage fait l'erreur et en subit la conséquence à l'écran ; notre raton laveur de l'ép. 22
regardait la scène (facepalm), il ne faisait rien. h : « soit il fait plus de gestes drôles, soit il parle, pas un
entre-deux » → **muet, voix Kore hors champ, gestes**. Règles :
- **Il fait l'erreur du sujet, à l'image, dans la scène** (`perso.in_scene`, à l'échelle du décor : il met le premium
  avec fierté, il appuie sur la pédale chaude, il roule pieds sur le tableau de bord) ; puis **il la subit en comique**
  (`actions` : `pride` → `slip` / `splash` / `smoke` / `thrown` / `sweat`, `studio/flat2d/SCENES.md` §4). Un spectateur
  qui n'est pas lui regarde la scène : c'est lui qui vit.
- **Une chute par épisode au moins**, calée sur le mot du chiffre ou de la conséquence (la voix dit, l'image montre le
  corps qui encaisse) ; la conséquence vraie reste à l'image (fumée, compteur $, distance), le gag ne la remplace pas.
- **Jamais de bouche synchronisée**, jamais de mot dans sa bouche : la bulle porte « ? », « ! » ou la ligne à retenir.
- **Dosage inchangé** : mécanisme à l'image dès 0 s, `personnage` plein cadre ≤ 2 plans ; le reste `in_scene` ou médaillon.
- Mesure (6 Reels, `ESSAIS.md` n° 1) : partages médians ≥ 3 ‰, % regardé ≥ 55 %, ≥ 1 Reel > 5 000 vues IG ; sinon retour
  au narrateur sans personnage.

## 5. Son et voix
- **Voix : Gemini TTS « Kore », profil « conteur »** (`python3 tools/voix_gemini.py episodes/<id>`, cloud, clé injectée
  par le proxy ; `voice_style` dans `script.json` ; `--tiktok` pour la version longue). Ne jamais relancer une génération
  pour « réessayer » ; si une phrase est fautive, régénérer cette phrase seulement (avec la phrase d'avant, puis couper
  au silence). Repli : Chatterbox variante B. Puis **calage mot à mot par la tournée du Mac, sans session Claude** :
  commiter `voix.mp3` + `script.json`, `bash tools/calage.sh demander episodes/<id>` (branche `tmp/align-<id>`), la
  tournée launchd cale en ≤ 30 min (faster-whisper), `bash tools/calage.sh recuperer episodes/<id>` ramène
  `words.json` + `timeline.json`. En attendant : `estimate_words.py` pour une planche provisoire, jamais pour le rendu.
  Le lint vérifie ensuite : aucun silence > 0,5 s dans une phrase, aucun mot interpolé.
- **Charte (règle 8)** : (1) musique **Mixkit seulement** (h : aucun crédit ; `lint_episode.py` refuse le reste ; 10
  pistes listées dans `studio/flat2d/SCENES.md` §3 avec leur `peak_in_file`), différente des 3 derniers épisodes, qui
  **monte** et dont le pic tombe sur le chiffre (`son.pic`), fondu 1,6 s ; (2) **un son par changement visuel**, posé
  par le code fixe : souffle sur chaque changement de décor, pop sur chaque texte, tic sur chaque étape, impact + riser
  sur le pic, sons de geste par scène (`schema.json` → `sound.auto_scenes`) ; (3) **coupe J** : le son du changement
  commence 0,12-0,35 s AVANT l'image (c'est ce que `build.mjs` fait pour les souffles ; un `cues` explicite se place
  avec `offset` négatif) ; (4) **silence soudain** comme interrupteur : `son.silence_before_pic: true` tait la musique
  0,4 s avant le chiffre (une fois par short, sur le chiffre le plus fort) ; (5) son lié au sujet (vent, sifflement,
  crissement) via `cues`. Export −14 LUFS, musique −18 dB sous la voix. Pack : `/mnt/project-files/son/pack_v1`
  (MANIFEST.md : licences prouvées, aucune piste CC BY ne sert plus).

## 6. Déroulé et validations : la chaîne fixe (v2 ; ne sauter aucune porte)

**Exigence de h (29/10 09:03Z)** : impactant, intelligent, facile à comprendre, **bien scénarisé** (plans, texte), workflow sans
faille, organisé comme une chaîne de production de cinéma. En v2 l'IA (Opus 5.5 en routine) écrit **deux fichiers** :
`script.json` (texte, faits, grille de partage) et `decoupage.json` (une ligne par plan : phrase, scène de la bibliothèque,
paramètres, heures « ligne:mot±s » ; format `studio/flat2d/SCENES.md`). Elle ne touche ni au code, ni à `episode.json`,
ni aux images en routine ; les contrôles sont des scripts, pas des inspections d'images. Pré-production = étapes 0-4
(c'est là que se joue la qualité), production = 5-6, post-production = 7-9. La porte texte seule disparaît : h lit le
texte sur la planche.

**Portes automatiques (v2.1, choix de h sur carte le 30/10 10:25Z : « Oui, avec veto » ; « on la sort dès qu'elle est
prête »).** Les portes « ok planche » et « ok vidéo » sont tenues par un juge : `python3 tools/critique_planche.py
episodes/<id> --times …` (planche) puis `--video <export>` (après qa_video ; planche contact 2 i/s), Gemini vision avec la
grille §7 + contrôle « monde réel », verdict JSON P0/P1 (cible découpage | scène | texte) dans `episodes/<id>/critique_*.json`.
On corrige et on relance, 2 tours au plus ; P0 de cible « scène » → le fil qui a codé la scène. Verdicts ok → publication
dès que prête (statut `video_validee`, fusion, la tournée publie) ; vidéo et verdicts sont postés à h, qui peut l'arrêter
d'un mot. Juge encore bloquant après 2 tours → on demande à h (le juge varie d'un passage à l'autre : ép. 11, défaut
« fond vide » signalé alors que le décor était là ; on vérifie soi-même l'image avant de lui donner raison).
**Garder/jeter (30/10, boucle « autoresearch » de Karpathy) : on garde la meilleure version notée, pas la dernière.** Chaque
passage du juge est journalisé avec sa note et son découpage (`critique_<planche|video>_essais.jsonl`) ; un essai qui fait
moins bien (pas ok, plus de P0, ou note plus basse) est jeté : l'outil écrit `decoupage_meilleur.json`, qu'on remet en
`decoupage.json` avant le rendu ou l'envoi.

| # | Étape | Où | Porte |
|---|---|---|---|
| 0 | Sujet (§0 : catalogue, radar, fausse intuition, grille ≥ 9/12) ; branche `claude/<fil>` depuis `main` | cloud | — |
| 1 | `script.json` (§2-3, §2 ter : `ligne_cle`, `image_choc`), `python3 tools/check_script.py episodes/<id>` → 0 ALERTE, puis `python3 tools/critique_planche.py episodes/<id> --texte` (juge de clarté, texte seul, avant la voix ; 2 tours au plus ; ses réécritures sont des pistes : chaque fait se revérifie à la source) | cloud | — |
| 2 | Voix Kore (`tools/voix_gemini.py`), écoute de contrôle phrase par phrase, commit de `voix.mp3` ; `bash tools/calage.sh demander episodes/<id>` → la tournée Mac cale ; `bash tools/calage.sh recuperer episodes/<id>` | cloud + tournée Mac (0 session) | — |
| 3 | `decoupage.json` : 8-16 plans, un verbe par plan (§4.3), fil rouge, indicateur, pic, musique Mixkit, une chose neuve et 4 plans nouveaux (§4.5, `tools/plans_vus.py --idees` avant d'écrire), rythme (règle 9), `silence_before_pic` si le chiffre le mérite ; fiche de plan = les champs `phrase`, `verbe`, `fil`, `note` de chaque ligne | cloud | — |
| 4 | `python3 tools/make_episode.py episodes/<id>` → `episode.json` ; `python3 tools/lint_episode.py episodes/<id>` → 0 ALERTE ; `bash tools/planche.sh episodes/<id>` → une image (8 vues + texte + minutage) dans `/mnt/project-files/videos/<id>/planche.png`, passée à la grille §7 par Claude (≤ 1 tour de correction), puis envoyée à h | cloud | **« ok planche ép. N »** (ou une phrase à changer → retour à 1 ou 3) ; jamais de rendu avant |
| 5 | `bash studio/produce.sh episodes/<id>` : rendu 60 i/s, son (`sound.py`, `mix.py`), 4 exports (YouTube, Reels, Facebook, TikTok ≤ 9,8 Mo) ; ~6 min dans le cloud, 0 Mac | cloud | — |
| 6 | `python3 tools/qa_video.py episodes/<id>` → 0 ALERTE (format, durée = voix ± 0,3 s, −14 LUFS ± 1, aucune image noire ou figée, zone sûre par pixels) ; en cas d'alerte seulement, planche à 10 i/s et correction du découpage, puis retour à 4 | cloud | — |
| 7 | Envoi à h : exports dans `/mnt/project-files/videos/<id>/` + lien ; rien n'est publié | — | **« ok vidéo ép. N »** |
| 8 | Après ce ok seulement : `statut.json` → `video_validee` + `publish_at`, exports poussés sur `tmp/export-<id>`, `publication.json` : description avec question oui/non + ligne **« Good to know: »** dans CHAQUE texte (YouTube, Instagram, Facebook) qui nomme les exceptions du sujet (diesel, grand froid, voiture sans le système…), listées dans le champ `exceptions` (`texte` + `source` vérifiée à la source primaire, en même temps que le chiffre) ; `python3 tools/lint_episode.py --publication episodes/<id>` → 0 ALERTE ; **aucun crédit** (musique, modèle, décor), synthétique = Oui ; CATALOGUE, CHANGELOG, journal, fusion dans main ; la tournée du Mac publie YouTube + Facebook + Instagram au créneau et supprime les branches `tmp/*-<id>` | cloud, puis tournée Mac | **jamais publier sans ce ok** |
| 9 | Compte rendu : une ligne dans `mesures/chaine.csv` (tokens, minutes, tours, sessions Mac, secondes validées) ; ce qui a manqué au brief ou à la bibliothèque, une ligne par manque, dans le journal | cloud | — |

Une scène qui manque à la bibliothèque (§4.5) se demande à Fable dans un fil à part (≈ 30 k tokens) avant l'étape 3 ;
en routine, Opus 5.5 ne code pas. Les anciens épisodes 3D (`holo3d`) se reprennent avec le déroulé v1 (annexe A).

## 6 bis. Supervision : un juge par étape, un dossier de bord commun (h 1/11 : « chaque maille du workflow supervisée par un agent qui va juger et faire des recherches pour être réellement à la page […] et tous communiquent ensemble pour une harmonie »)

**Remplace** : « le juge de la planche et de la vidéo voit tout » (31/10). Le sujet, la voix et la publication n'avaient
aucun juge ; chaque juge ne voyait que son étape ; nos juges ne se comparaient qu'à nos propres règles (h : « si une
technique 10x mieux existe et qu'il ne l'a pas vue, c'est biaisé »).

| Étape | Juge (Gemini, ≈ 0 token Claude) | Bloque si |
|---|---|---|
| 0 Sujet | `python3 tools/juges.py sujet episodes/<id> "titre, mécanisme, enjeu"` : indépendant (ne voit ni le texte ni la note de l'auteur), note la grille §0 lui-même, catalogue, radar | grille < 9, déjà traité, pas de fausse intuition, perte invisible |
| 1 Texte | `critique_planche.py --texte` (§2 ter) | P0 |
| 2 Voix | `python3 tools/juges.py voix episodes/<id>` : Gemini ÉCOUTE `voix.mp3` (mots, ligne à retenir appuyée, première phrase, artefacts) ; débit et durée mesurés par le code | P0 ; ligne_cle dite à plat ; > 3,1 mots/s |
| 4 Planche, 6 Vidéo | `critique_planche.py` (grille §7) | P0 |
| 6 bis | `python3 tools/juges.py contradicteur episodes/<id> --video <export>` : SANS brief, notre Reel contre un Short d'une chaîne « recette » du radar ; dit lequel il regarde jusqu'au bout et les 3 techniques qui nous manquent (transposables ou non) | jamais (nourrit la veille) |
| 8 Publication | `python3 tools/juges.py publication episodes/<id>` : contrôles par le code (longueurs, question, « Good to know: », crédit, 4e Short du jour NY, lint) + Gemini (promesse du titre = vidéo, chiffres = texte, exception vraie) | P0 |
| 9 Stats | `python3 tools/analyste.py` (chaque matin, routine) : % regardé et partages par épisode, **calibrage** de chaque juge (sa note prédit-elle le % regardé ?), bloc de la vue d'ensemble | jamais (renvoie au juge mal calibré) |

**Règles communes** (`tools/bord.py`, `episodes/<id>/bord.jsonl`) :
1. chaque juge lit les verdicts des étapes d'avant (le juge voix connaît la ligne à retenir et ce que le juge texte a retenu) ;
2. un défaut est **renvoyé à l'étape qui l'a causé** (`renvoi`), pas à celle qui le voit : `python3 tools/bord.py episodes/<id> --renvois` ;
3. chaque verdict liste ce qu'il **n'a pas examiné** et l'**écart à la référence externe** (la meilleure pratique qu'on n'utilise pas) ;
4. tous lisent la même vue d'ensemble (mesurée) et la même référence externe de leur étape (`recherche/veille/REFERENCES.md`) ;
5. avant `video_validee` : `python3 tools/bord.py episodes/<id> --complet` → COMPLET (sujet, texte, voix, planche, vidéo, publication ok).
Juge indisponible (code 3) : même règle qu'au §6 (juge Claude) ; pour la voix, Claude n'entend pas : retranscription whisper (V1), le reste en `non_examine`.

**Veille hebdomadaire** (`python3 tools/veille.py`, le mardi après le radar du lundi ; une étape par semaine en rotation :
sujet, texte, voix, planche, son, publication) : Gemini regarde les Shorts les plus vus des chaînes **virales en
permanence** (plus haute médiane de vues, `recherche/radar/<date>.json`, section 0 du radar) et ceux qui explosent, décompose
leur recette élément par élément (transposable chez nous : sans visage, voix IA, 2D ?), balaie les autres étapes en une ligne
(« une technique 10x ? »), et réécrit la section de l'étape dans `REFERENCES.md`. Deux sorties :
- **correctifs** évidents : appliqués tout de suite dans ce brief (h 1/11 : « il y a des choses qu'on peut changer même sans
  attendre les résultats »), chacun **remplace** une règle citée (un ajout pur est refusé : le texte grossissait) ;
- **essai radical** (personnage, format, structure) : file `recherche/veille/ESSAIS.md`, **un créneau par semaine** (le
  créneau A du mercredi), `script.json` → `"essai": "<nom>"`, jugé sur les stats contre la médiane de `mesures/analyste.md`
  après 3 créneaux. Le reste de la chaîne ne change pas pendant l'essai, pour savoir ce qui a joué.
Budget : Gemini seulement pour les juges ; ≤ 30 k tokens Claude par veille (lire le rapport, appliquer).

## 7. Grille de contrôle de chaque image clé (P0 = corriger avant le rendu)
A0. **Image 0 s, sous-titre caché** : on voit le sujet ET la tension, et un texte court lisible sur 360 px (P0, règle 1).
A. **Texte caché**, je décris l'image en une phrase : c'est le verbe de la voix (P0). B. Les images seules, dans
l'ordre, racontent l'histoire ; deux voisines ne se ressemblent pas (P0). C. En 0,5 s l'œil va au point focal (P0). J. Tout objet qui bouge vérifié en pleine résolution sur ses contacts : rien ne traverse un siège, un plancher, une carrosserie (P0).
D. Une seule chose orange, et c'est ce qui coûte (P1). E. L'indicateur est là, dans l'état que la voix vient de
dire (P0). L. Planche texte caché : le fil rouge se suit, au moins 2 transformations, une image montre l'échec, la dernière image rime avec la première (boucle : image 1 ≈ image 8, P1). M. Variété : une chose que l'épisode précédent n'a pas ; image 1 et musique différentes des 3 derniers (P1, §4.5). K. Le plan de la fausse intuition montre le pari (état attendu) et le plan du chiffre le fait basculer (P1).
F. Rien d'affiché que la voix n'a pas dit (P0). F2. **Aucune image ne contredit le texte** (2/11, ép. 22) : voix coupée, chaque image prise seule (graphe, chiffre, étiquette) dit la même chose que la `ligne_cle` ; une courbe, une barre ou un compteur qui montre la croyance sans être étiquetée comme telle (« YOU'D THINK ») ni barrée une fois démentie = P0 (cible decoupage). C'est le défaut que verrait un mécanicien en pause sur l'image. N. Clarté (§2 ter) : une seule idée suivie d'un bout à l'autre ; l'image choc visible avant 8 s ; la `ligne_cle` lisible en carte à la fin (P0). G. Phrase-clé lisible sur une vignette **360 px** (P0).
O. **Drôle ?** (1/11, remplace le « sourire » du §2 bis) : au moins une image où le personnage FAIT l'erreur du sujet et la SUBIT (chute, éclaboussure, fumée, projection, fierté qui retombe), lisible texte caché, calée sur le mot qui la motive ; aucune = P1, et P0 quand l'épisode a le personnage (`perso` ou `personnage`). Le juge note `drole` 0/1/2. H. Zone sûre respectée (P0). I. Aucun défaut « fait par IA » : voiture qui flotte, objet coupé au bord, titre qui
bouge après s'être posé, lueur partout, même cadrage répété (P1).

## 8. Pièges connus (tous déjà vécus)
Mot introuvable → vérifier `words.json` (et la ligne) ; une référence `{word: "you"}` prend aussi « your » : viser un
mot sans ambiguïté. Changer une ligne de texte → nouvelle voix, nouveau calage (`calage.sh demander` : le md5 change),
et chercher les heures « ligne:mot » de l'ancien texte dans `decoupage.json`. Clés d'heure = `at`, `out`, `*_at`
seulement (« t0 » ou « gaps » restent des objets → NaN). Le Mac ne publie et ne cale que par la tournée launchd,
jamais par une session Claude. Vérifier écran vs description (mph/km/h) avant l'envoi. La 2D se rend dans le cloud ;
seul un ancien épisode 3D passe par le Mac (annexe A). Mixkit coupe au-delà de ~60 requêtes rapides (429) : espacer.

## 9. Budget et compte rendu
~~Cible ≤ 300 k tokens pour le montage YouTube complet, ≤ 2 tours de planche.~~ v2 : **≤ 60 k tokens** par épisode en
routine (≤ 2 k par seconde publiée), ≤ 45 min d'horloge, 0 session Mac, ≤ 1 tour de planche (ép. 7 en v1 : 240 k
tokens, 5 tours). À la fin : une ligne dans `mesures/chaine.csv` et, dans le journal, ce qui a manqué au brief ou à
la bibliothèque (une ligne par manque). Si un épisode sort du budget, on en cherche la cause (scène manquante, voix
refaite, planche refusée) avant d'en produire un autre.

## 10. Épisode test : ép. 7 « Why does a 30 mph crash hit like a three-story fall? »

Texte : `episodes/en_ep07_crash/script.json` (réécrit le 28/10, PR #17, **pas encore validé par h** : demander
« ok ép. 7 » ; corriger le champ `voice` qui dit encore Chatterbox → Kore). L'ancien `episode.json` 2D est
renommé `episode_2d.json` (rien n'est supprimé). Fin = titre de l'ép. 8 « How can an electric car get by with one gear? ».

Indicateur persistant : **une jauge verticale de hauteur à gauche, graduée en 3 étages**, qui monte avec le
compteur de vitesse (la vitesse devient une hauteur), puis reste visible. Orange = le corps non attaché (ce qui
coûte). À coder : un mannequin de crash-test articulé en segments (look crash-test réel, pièce simple autorisée),
assis à l'arrière, et une ceinture blanche (présente/absente). Si le modèle n'a pas de place arrière, cadrer de
profil toit ôté et ajouter une assise simple.

| # | Phrase | Verbe visible | Phrase-clé | Recette |
|---|---|---|---|---|
| 1 | Skip your belt in the back… | mannequin arrière sans ceinture, voiture qui roule | NO BELT IN THE BACK? (titre-question au-dessus) | `side`, `hide: ["roof"]`, `drive` |
| 2a | At thirty miles an hour… | le compteur monte à 30 | 30 MPH · 48 KM/H | `hud` + jauge qui monte |
| 2b | …a fall off a three-story roof. | la jauge atteint le 3e étage à côté de l'immeuble | = A 3-STORY FALL | `wall` 1, immeuble, caméra figée |
| 3 | The car stops in a blink, but your body keeps going. | la voiture s'arrête au mur, le corps continue (flèche orange) | THE CAR STOPS. YOU DON'T. | `drive` + `stop_at`, `slow`, `shake_at`, `arrow` |
| 4 | Without a belt, nothing holds you back. | place vide de la ceinture (fantôme blanc) | NOTHING HOLDS YOU | serré sur la place arrière, `callout` NO BELT |
| 5 | So your whole body slams into the person sitting in front. | le mannequin arrière percute le siège avant | YOU HIT THEM | ralenti, impact, aucune violence graphique |
| 6 | So buckle up in the back, on every single ride. | même choc rejoué, ceinture blanche : le corps reste | BUCKLE UP IN THE BACK | image fixe ≥ 2 s, A/B (`versus` NO BELT / BELT) |
| 7 | And next time, how can an electric car get by with one gear? | la voiture repart, plan neuf | NEXT: 1 GEAR? | `hero`, `drive` |
