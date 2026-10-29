# Brief unique : produire un épisode « Under the Hood » de bout en bout

Version 1 · 29/10/2026 · remplace STYLE.md, PROCEDURE.md, le plan de reprise du 28/10 et les consignes de mise en
scène dispersées (archivés, voir annexe A). En cas de conflit avec un ancien document, **ce brief gagne**. Seule
exception : une nouvelle consigne écrite de h dans le fil.

Tu es le fil de production. Tu exécutes ce brief seul, dans l'ordre, sans recherche ni nouvelle idée de style.
Tu ne lis que le dépôt (branche ci-dessous), `/mnt/project-files/lecons.md` (règle du projet) et la fin de
`journal.md`. Tout ce qui est utile du reste est déjà ici.

## 0. Avant tout : le sujet (ajouté le 29/10 après le verdict de h sur l'ép. 7)
Vérifier dans `episodes/CATALOGUE.md` du dépôt que le mécanisme n'a pas déjà été expliqué ni cité en passant, et que le
sujet explique un mécanisme que le spectateur ignore (pas un conseil connu de tous). Sinon, ne pas produire : proposer un
autre sujet du catalogue à h. Un sujet n'est jamais gardé parce que son texte ou son décor existent déjà.
Il faut aussi une **fausse intuition** répandue à contredire (ce que le spectateur croit sur ce mécanisme) ; si on n'en
trouve pas, le sujet est faible (ajouté le 29/10, « ok intuition » de h).

**Grille de partage** (29/10, h : « choix des sujets… qui permet aux spectateurs d'envoyer aux autres ») : chaque sujet
est noté avant le texte, 0 à 3 par critère, total sur 12. On ne produit qu'à **≥ 9** ; le classement tenu à jour est
dans `episodes/CATALOGUE.md`.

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

## 1. Le but, le public, le critère

- **But** : un short vertical en anglais qui fait comprendre UN mécanisme de voiture à quelqu'un qui scrolle, et
  qui le retient jusqu'au bout. Expliquer passe avant montrer ce qu'on sait faire (h, 29/10).
- **Public** : conducteurs anglophones, téléphone, souvent sans le son, 2-3 s d'attention par plan.
- **Réussi si** : (1) un inconnu qui voit les images clés **texte caché** raconte le mécanisme ; (2) aucune image
  vide, floue ou buggée à 10 i/s ; (3) h dit « ok vidéo ép. N ». Les stats jugent ensuite.

## 2. Structure de l'épisode (texte = `episodes/<id>/script.json`, déjà validé ou à faire valider)

| Temps | Rôle | Ce que dit la voix | Ce que montre l'écran |
|---|---|---|---|
| 0-3 s | Accroche | Une phrase parlée, concrète, avec l'enjeu pour « you » | Le sujet concret plein cadre dès l'image 1 + la **question-titre** écrite (seule chose affichée avant d'être dite) |
| 3-5 s | Fausse intuition | Ce que « you » croit, dit comme une évidence partagée (« You'd think… », « Most drivers… ») : le spectateur prend parti dans sa tête | L'indicateur (§4.3) montre l'état attendu en blanc : c'est le pari du spectateur |
| 5-8 s | Le chiffre | Le chiffre surprenant qui contredit l'intuition, traduit pour « you » | L'indicateur bascule sur le mot ; révélation avant 8 s |
| 8-20 s | Les étapes | Le mécanisme, une étape par phrase, une seule bascule « but » | Une étape = un plan = un verbe visible ; barre d'étapes |
| 20-27 s | Verdict = **phrase à partager** | Le fait à envoyer à quelqu'un, dit juste avant l'appel au partage (voir « Raison de partager ») | Image fixe ≥ 2 s, la phrase écrite en entier, A et B côte à côte si « A ou B ? » (l'image qu'on enregistre et qu'on envoie) |
| fin (2-3 s) | **Appel au partage** (h, 29/10 19:52Z) | « Send this to someone who <le geste à changer> » (D de la grille de partage), à défaut « Send it to someone who needs it. » L'épisode suivant n'est plus annoncé | « SEND THIS TO » + la personne visée, sur l'image du verdict qui reste |

**Interaction subtile** (h, 29/10 : « ok intuition », « faut les faire interagir subtilement ») : on ne donne aucun
ordre au spectateur ; il parie en silence (intuition), découvre qu'il avait tort (chiffre), vérifie au verdict. Moyens :
« you » + une situation qu'il a vécue ; une question à laquelle il répond dans sa tête en 1 s ; l'indicateur montre son
pari avant de basculer. Seule exception : l'appel au partage de la fin (§2, choix de h). Interdits : « comment below », « pause the video », « guess what », sondage ou compte à rebours
à l'écran. La question oui/non de la description reprend le pari (« Did you think the A/C cost more? »). Source :
thèse de D. Muller (2008, vidéos de physique : partir de l'idée reçue fait mieux apprendre qu'une explication claire
seule). Non mesuré sur des shorts : à juger sur nos stats au bilan.

**Raison de partager** (h, 29/10 « oui » ; ép. 7 et 8 : 0 partage sur Instagram) : la phrase juste avant l'appel au
partage est un fait que le spectateur a envie d'envoyer à quelqu'un. Elle :
- contredit la fausse intuition du début (on l'envoie à celui qui y croit encore, ou pour avoir raison) ;
- se comprend **seule**, sans la vidéo : sujet concret + le chiffre (ou le fait surprenant) traduit pour « you », 8-12 mots, mots simples ;
- vise quelqu'un que le spectateur connaît (celui qui conduit, qui ouvre les vitres, qui a eu un accrochage) ;
- reste un fait vrai et sourcé dans `facts`, jamais une exagération pour faire réagir.
Exemple ép. 7 : « It grabs you hard first, then gives a little, like a catcher's glove. » (image, rien à envoyer) →
« The seat belt you wear every day hides a tiny explosive. » Puis l'appel : « Send this to someone who never buckles
up in the back. » (une personne qu'on voit, pas « everyone »). Contrôle **M** (texte) : la phrase, envoyée seule par SMS à un ami, se comprend et le fait
réagir ; sinon réécrire. Cible : partages ≥ 0,5 % des vues Instagram à 24 h, à partir de l'ép. 9.

Deux montages : **YouTube ≤ 30 s** (on fait celui-là d'abord) ; **TikTok/Reels 35-45 s** = mêmes plans + les
phrases `lines_tiktok` (une preuve chiffrée en plus), fait **après** le verdict de h sur le YouTube, pour ne pas
rendre deux fois une direction refusée. La question oui/non (vécu du spectateur) va en description et en
commentaire épinglé, jamais dans la vidéo.

## 3. Écriture orale (vérifier avant la voix ; `tools/check_script.py` doit sortir 0 ALERTE)

Langage parlé : phrases complètes de 8 à 15 mots (jamais de fragment de 2 mots, aucune au-delà de 16),
contractions, liaisons « so / and / but ». Le mot neuf ou le chiffre en fin de phrase. Une chose neuve par phrase.
Aucune réponse avant la question, aucune répétition de 3 mots entre phrases voisines. Une seule bascule « but »,
des « so » qui découlent vraiment. Interdits : *the other way around, the opposite, vice versa*, phrases clivées,
« : » et « — ». Chaque grandeur suivie de sa conséquence pour « you ». Une image par mécanisme (« like a
parachute »). **Une idée, un chiffre, aucun calcul.** Tout chiffre dit figure dans `facts` avec sa source. Écran et
description : mph + km/h arrondis à l'unité (30 mph = 48 km/h), distances en mètres.

**Clarté pour non-natifs** (h, 29/10 : « des fois on a du mal à suivre si on n'est pas natif à 100 % ») : une
bonne part du public parle anglais en 2e langue. Compatible avec le langage parlé ci-dessus (phrases complètes,
contractions) :
- **Mots courants** : ceux d'un manuel d'anglais de lycée. Pas d'idiome, d'argot ni de référence américaine
  (ép. 7 : *yanks*, *rock-hard*, *catcher's glove* ; ép. 8 : *hop*). Verbes à particule seulement les plus courants
  (*slow down*, *speed up*). Comparaisons tirées de la vie de partout (porte, ballon, coureurs).
- **Un seul mot technique** par épisode (le nom du mécanisme) : décrit d'abord en mots simples, puis nommé, écrit
  à l'écran au même moment, et ensuite toujours le même mot (pas de synonyme : *reel* puis *retractor*, non).
- **Phrases simples** : sujet concret en tête, une seule proposition principale, au plus une subordonnée, pas de
  relative emboîtée. Toujours 8-15 mots. **Un seul concept par phrase** : un mot nouveau OU un chiffre, pas les deux.
- **Débit** : ≤ 2,7 mots/s mesurés sur `words.json` (≈ 160 mots/min). Ép. 7 et 8 étaient à 3,3 mots/s (Kore
  ≈ 3 mots/s + accélération ×1,1) : on n'accélère plus la voix. Donc **≤ 80 mots** pour le YouTube ≤ 30 s (ép. 7-8 :
  100). Texte trop long → couper une étape, jamais accélérer. Compter les mots avant le « ok ép. N ».
- **Sous-titres collés au mot dit** : chaque groupe apparaît sur le `start` de son premier mot (écart ≤ 0,1 s), le mot
  dit en surbrillance, jamais un groupe à cheval sur deux phrases. Vérifié à 10 i/s (§6 étape 8).
Non mesuré sur nos shorts (règles d'enseignement de l'anglais langue étrangère) : à juger sur la rétention 8-20 s,
là où l'ép. 8 perdait des spectateurs.

## 4. L'image : scène `holo3d` en direction « v3 clarté » (validée par h le 29/10 01:37Z)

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
| Une pièce qui travaille | `ac: 1` (compresseur + courroie animée), `heat: 1` + `fx_in`, `cold` |
| Une force, un trajet | élément `arrow` qui se trace (`anchor` 3D + `pts`, `dur` 0,6-0,7, `width` 14-26) |
| Un mouvement | `drive` (m/s) + `drive_at` + `stop_at` ; le plan suivant repose la voiture avec `x` |
| Le moment clé | `slow` (0,2-0,25, 1,5-2 s) dès le mot d'avant + `shake_at` (0,05-0,08) + `hud` (`hit_at`) + riser/impact |
| Nommer une pièce | `callout` posé sur la pièce au mot qui la nomme |
| Décor qui raconte | `tunnel` 0,35 (soufflerie), `city` 1 (en ville), `wall` 1 (mur + immeuble de 3 étages) |

Cadrages (`cam` → `cam_to`, un seul mouvement par plan, figé pendant une révélation) : `hero`, `hero_tight`,
`side`, `door`, `rear34`, `top`, `hood`, `wall`… (table du README). Sens fixe : la voiture regarde vers la droite.
Une pièce absente du modèle se code seulement si c'est une pièce simple (siège, courroie, mannequin articulé en
segments) ; vérifier sa licence si c'est un fichier (CC0/CC-BY seulement, crédit en description).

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
9. **Rythme : une coupe toutes les 2 à 3 s, jamais < 2 s (sauf accroche 0-3 s), jamais > 3 s.** Chaque coupe
   change le cadrage ET reprend un objet du plan d'avant (raccord). Jamais deux plans de suite au même cadrage.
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

Zone sûre (vérifiée sur chaque image) : rien d'important dans les 230 px du haut, sous y = 1440, ni dans les 230 px
de droite entre y 900 et 1440. Sous-titres vers y 1300-1400, barre d'étapes ≤ y 1420 (la v3 les avait à 1500 et
1700 : à corriger).

## 5. Son et voix
- **Voix : Gemini TTS « Kore »** (`python3 tools/voix_gemini.py episodes/<id>`, cloud, clé injectée par le proxy ;
  `--tiktok` pour la version longue). Ne jamais relancer une génération pour « réessayer » ; si une phrase est
  fautive, régénérer cette phrase seulement. Repli : Chatterbox variante B. Puis calage mot à mot
  `tools/align_voice.py` **sur le Mac** ; vérifier dans `words.json` : aucun silence > 0,5 s, aucun mot interpolé.
- **Charte** (`sound` de la v3 à copier) : musique sombre qui monte, pic calé sur le dernier moment fort
  (`music_1_steel_and_seething`, `peak_in_file` 27,0), fondu 1,6 s ; souffle automatique sur chaque coupe ;
  `riser` qui finit sur le chiffre et sur le choc + `impact` ; `zap` + `hum` à 0 s ; son lié au sujet (vent,
  sifflement, tic sur une étiquette). Export −14 LUFS, musique −18 dB sous la voix. Pack : `/mnt/project-files/son/pack_v1`.

## 6. Déroulé et validations (ne sauter aucune porte)

**Exigence de h (29/10 09:03Z)** : impactant, intelligent, facile à comprendre, **bien scénarisé** (plans, texte), workflow sans
faille, organisé comme une chaîne de production de cinéma. Correspondance :
- **Pré-production** = étapes 0-4 : sujet (§0, catalogue) → scénario (texte, « ok ép. N ») → découpage technique (fiche
  de plan, étape 2) → storyboard (planche en pleine résolution, étape 4). C'est là que se joue la qualité : rien n'est
  rendu tant que le storyboard n'est pas validé. **La porte « ok planche » ne se saute plus**, même pour gagner du
  temps (l'ép. 7 « choc » a été refusée après qu'on l'a sautée le 29/10).
- **Production** = étapes 5-6 : voix (la « prise de son »), rendu Mac (le « tournage »).
- **Post-production** = étapes 7-10 : son et mixage, vérification à 10 i/s (l'« étalonnage » de contrôle), export par
  plateforme, diffusion.
Le casting, les repérages et la gestion des rushes RAW du cinéma n'ont pas d'équivalent ici : ne pas les inventer.

| # | Étape | Où | Porte |
|---|---|---|---|
| 0 | Branche `claude/<fil>` depuis `origin/claude/project-thread-3l8wsd` (code v3 ; PR #21 pas encore fusionnée) | cloud | — |
| 1 | Relire le texte (§3, dont non-natifs : ≤ 80 mots, mots courants ; contrôle M de la phrase à partager), `check_script.py` | cloud | **« ok ép. N »** de h si pas encore donné |
| 2 | **Fiche de plan** : une ligne par plan : temps, phrase, verbe visible, point focal, cause → effet, indicateur, orange sur, phrase-clé, raccord, caméra, **lien (donc/mais), fil rouge (état), transformation (de → vers), échelle (vécu/mécanisme), tension 1-5 + planté/payé** (§4.4) | cloud | toutes les cases remplies, contrôles T1-T7 passés |
| 3 | `episode.json` (copie de `en_ep06_v3`), `node studio/build.mjs episodes/<id> build/<id>` sans erreur | cloud | — |
| 4 | **Planche de 6-8 images clés** (`node studio/holo3d/shoot.mjs build/<id> <dossier> t1,t2,… --scale 0.5`), passée à la grille §7, ≤ 2 tours de correction ; envoyée à h en pleine résolution dans `/mnt/project-files/videos/<id>/` | cloud | **ok planche de h** ; jamais de rendu avant |
| 5 | Voix Kore + calage (si pas fait), reconstruire avec le minutage réel, re-tirer les images qui bougent | cloud + Mac | — |
| 6 | Rendu muet sur le Mac par **Remote Control** (une seule tâche lourde) : `~/shorts-voix-test/repo`, worktree séparé de la branche, `export INTER_DIR=$HOME/shorts-voix-test/fonts/inter`, `caffeinate -i bash studio/render.sh episodes/<id> build/<id>/muet.mp4`, ffprobe 1080×1920 + durée ; si > 95 Mo, CRF 20 ; retour par branche `tmp/muet-<id>` | Mac | — |
| 7 | Cloud : installer `soundfile pyloudnorm` ; **build d'abord, copier le muet ensuite** (build vide `build/<id>`) ; `sound.py`, `tools/mix.py`, `tools/export.sh` (TikTok ≤ 9,8 Mo en 2 passes) | cloud | −14 LUFS ± 1 |
| 8 | **Vérification à 10 i/s** (planches de 4 s sur toute la vidéo) : roues, coupes, textes, zone sûre, impacts sur les mots | cloud | 0 défaut P0 |
| 9 | Envoi à h : exports + planche ; rien n'est publié | — | **« ok vidéo ép. N »** |
| 10 | Seulement après ce ok : publication (`youtube_uploadpost.py`, Instagram/Facebook par la ligne à coller par h, TikTok à la main), crédits (`credits.txt` + « 3D car model: Eric Chadwick / DGG, Khronos glTF Sample Assets, CC-BY 4.0 »), synthétique = Oui ; CHANGELOG, journal, fusion dans main | — | **jamais publier sans ce ok** |

## 7. Grille de contrôle de chaque image clé (P0 = corriger avant le rendu)
A. **Texte caché**, je décris l'image en une phrase : c'est le verbe de la voix (P0). B. Les images seules, dans
l'ordre, racontent l'histoire ; deux voisines ne se ressemblent pas (P0). C. En 0,5 s l'œil va au point focal (P0). J. Tout objet qui bouge vérifié en pleine résolution sur ses contacts : rien ne traverse un siège, un plancher, une carrosserie (P0).
D. Une seule chose orange, et c'est ce qui coûte (P1). E. L'indicateur est là, dans l'état que la voix vient de
dire (P0). L. Planche texte caché : le fil rouge se suit, au moins 2 transformations, une image montre l'échec, la dernière image rime avec la première (P1). K. Le plan de la fausse intuition montre le pari (état attendu) et le plan du chiffre le fait basculer (P1).
F. Rien d'affiché que la voix n'a pas dit (P0). G. Phrase-clé lisible sur une vignette **360 px** (P0).
H. Zone sûre respectée (P0). I. Aucun défaut « fait par IA » : voiture qui flotte, objet coupé au bord, titre qui
bouge après s'être posé, lueur partout, même cadrage répété (P1).

## 8. Pièges connus (tous déjà vécus)
Mot introuvable → vérifier `words.json` (et la ligne). Changer une ligne de texte → chercher les `at: {word}` de
l'ancien texte. Voiture grise ou laiteuse → baisser `key`. Blob blanc → `pulse: 0`, reculer. Étiquette hors image →
`dx` opposé. Rendu cloud = SwiftShader (4 s/image) : le cloud ne fait que les images clés. Le Mac ne peut pas
publier en mode auto : donner à h la ligne à coller. Vérifier écran vs description (mph/km/h) avant l'envoi.

## 9. Budget et compte rendu
Cible ≤ 300 k tokens pour le montage YouTube complet, ≤ 2 tours de planche. À la fin, noter dans le journal :
tokens et heures réels par étape, et ce qui a manqué au brief (une ligne par manque). C'est le résultat du test.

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
