# Les quatre chantiers du 9/12 confrontés à main (10/12/2026)

Les quatre chantiers (calibration, pilote `en_ep142_reclined_v2`, moteur V2, couche production) ont été écrits dans un clone local au commit 059ba7a, avant la fusion de la refonte V2 (PR 690 à 693, main 913ac90 puis d71daab). Ce document les relit contre main à d71daab. Seuls trois livrables ont été lus : le PDF de calibration, `Recette de production V2.md` et la note du moteur V2. Les fichiers eux-mêmes (`moteur_scripts.py` réécrit, `scripts/moteur/pitchs/wheelshake.json`, dossier `en_ep142_reclined_v2/`) n'ont pas été transmis : rien d'eux n'entre dans cette branche.

Rien ne change ici dans les règles, les repères (`editorial/en_vigueur.json`), les outils de production ou la config. `python3 tools/coherence.py` : 0 contradiction.

## 1. Numéros d'épisodes : sourcés

| N° | Épisode | Source |
|---|---|---|
| 140 | `en_ep140_warmuptheft` (vapeur) | main, `episodes/` (dernier dossier sur main) ; PR 683 |
| 141 | `en_ep141_bottlelens` (bouteille loupe) | PR 685, branche `claude/reel-bouteille-loupe`, `episodes/en_ep141_bottlelens/script.json` |
| 142 | `en_ep142_deerswerve` (cerf) | PR 687, branche `claude/reel-cerf`, `episodes/en_ep142_deerswerve/script.json` |
| 143 | `en_ep143_wheelshake` (volant qui tremble) | **main**, `config/publication.json` → `verrou_sortie.chaine_fixe` et `editorial/en_vigueur.json` → `reperes.mesure.lot.pilotes`. Le dossier n'est sur aucune branche distante (branche locale du fil du volant, non poussée) |
| 144 | `en_ep144_cloudylights` (phares ternis) | PR 696, branche `claude/reel-phares-ternis` |

Vérifié par `gh api` sur les fichiers de toutes les PR ouvertes : aucune autre ne porte de numéro au-delà de 140. Le premier numéro libre est **145**.

Conséquences : le `en_ep141_wheelshake` du clone local est l'actuel `en_ep143_wheelshake` ; `en_ep142_reclined_v2` occupe le numéro du cerf.

## 2. Le verrou sauté par `studio/produce.sh` : faux sur main

La couche production affirme que `produce.sh` appelle l'export avec `SANS_VERROU` sur le chemin standard. C'était vrai à 059ba7a ; sur main, la ligne 35 n'est atteinte que dans la branche `HORS_REEL=1` (aperçu, ou épisode sans `voix.mp3`). Le chemin Reel passe par `tools/verrou_regles.py --chaine-fixe` (refus si l'épisode n'est pas nommé dans la config), puis `CHAINE_FIXE=1 tools/export.sh`.

Côté `tools/export.sh` : un Reel avec `SANS_VERROU` exige `ACCORD_H` daté (`verrou_regles.py --sans-verrou`), sinon rien n'est encodé. Côté publication : `instagram_publish.py`, `facebook_publish.py` et les deux outils YouTube appellent `verrou_regles.refus_sortie()`, qui exige un reçu d'export (`c_recu`), le rythme et les pronostics. Un export d'aperçu n'a pas de reçu : il est refusé à la sortie.

Trou résiduel, confiance moyenne : un épisode nommé dans `chaine_fixe` (seul `en_ep143_wheelshake`) sort sans reçu, donc rien ne vérifie que la vidéo envoyée vient d'un export en mode Reel plutôt que d'un aperçu. Il reste couvert par les feux verts datés de h et le verdict du fil séparé.

Le Reel de 48 s du 7/12 (`en_ep140_warmuptheft`) est sorti avant la fusion de la V2.

## 3. Calibration : ce qui tient, ce qui est corrigé

Script : `recherche/2026-12-10_calibration_ig_fb.py` (relit `mesures/` sur main). Il reproduit à l'unité les chiffres Instagram du PDF (15 percées sur 87, rétention à 3 s 73,5 contre 67,2 %, partages 2,48 contre 0,82 pour 1 000 vues), ce qui valide sa méthode de jalons.

**Corrigé : Facebook n'est pas vide.** Le PDF écrit que les lignes Facebook portent presque toutes l'erreur `read_insights`. Sur main, `stats_reels.csv` a 15 246 lignes Facebook sans erreur, pour 69 épisodes, depuis le 18/11. Facebook donne les vues seulement (portée, durée regardée et partages vides) : la rétention et les partages restent des mesures Instagram.

**Corrigé : la percée lue sur Instagram à H+24 manque les deux plus grosses percées Facebook.** En prenant le pic de vues Instagram ou Facebook relevé avant 84 h :

| Épisode | IG H+24 | FB H+24 | Pic FB ≤ 84 h |
|---|---|---|---|
| `en_ep125_wheeldistance` (siège trop près du volant) | non lu (l'API IG ne le trouve plus depuis le 7/12) | 1 935 (H+24,4) | 214 789 (H+56) |
| `en_ep111_glare` (phares d'en face) | 2 050 | 24 615 | 87 595 |
| `en_ep29_thread` | 8 714 | — | IG 10 986 à H+72 |

18 percées sur 94 au lieu de 15 sur 87. Le siège est bien passé de 1 935 vues à H+24,4 à 24 782 à H+40,0 sur Facebook (chiffre du coordinateur confirmé), puis à 214 789 à H+56.

**Corrigé : « 0 percée sous 2 000 vues IG à H+3 » ne tient plus avec Facebook.** 36 épisodes sous 2 000 à H+3 ; 2 ont percé, tous deux sur Facebook (ep125, ep111). La lecture IG précoce prédit Instagram, pas Facebook.

**Corrigé : abonnés.** Depuis le 30/11 00:03 UTC, Facebook +1 787 et Instagram +53 (`mesures/abonnes.csv`, relevé du 10/12 00:01) : 97 % des nouveaux abonnés viennent de Facebook. Le chiffre « 1 013 sur 1 058 » correspondait au relevé du 7/12 18:32 (FB 1 904, IG 407, soit 1 013 sur 1 061). L'estimation du PDF (1 abonné pour 1 200 vues, Instagram seul) ignore la plateforme qui apporte les abonnés : abandonnée.

**Confirmé :**
- Rétention à 3 s : percées 73,5 % contre 67,2 % (même écart avec Facebook compté).
- Part regardée : 59,9 % contre 54,4 %.
- Partages pour 1 000 vues : 1,97 contre 0,74 avec Facebook compté (2,48 contre 0,82 en IG seul). Les enregistrements ne distinguent pas (0,99 contre 0,93) : ils ne doivent pas servir de porte.
- La durée ne distingue pas les percées (PDF, non recalculé ici ; le test de durée 5 contre 5 en cours le dira mieux).

**Seuils : rien à changer.** Main porte déjà des repères calés sur le compte (`reperes.mesure.retention` : abandon à 3 s au plus 28 %, soit une rétention d'au moins 72 % ; part regardée au moins 58 % ; `compte` au 8/12 : 55 %, 32 %, 1,0). Les seuils du PDF (73 %, 60 %, 2,0) en sont à un ou deux points, sous l'erreur des effectifs (17 percées avec rétention mesurée). Changer `en_vigueur.json` pour si peu demanderait l'accord de h sans gain démontré.

## 4. Moteur V2 : déjà en grande partie sur main, le reste à trancher par h

Main a déjà un `moteur_scripts.py` réécrit au bloc C (623 lignes) sur le gabarit validé par h le 8/12 : 65-80 mots lus dans `reperes.film`, 5 à 6 phrases, question de prédiction **obligatoire** entre la croyance et le payoff, rôles de phrase V2. La réécriture du clone (930 lignes, partie de 537) se superposerait à ce travail : elle n'est pas fusionnable telle quelle, et ses fichiers n'ont pas été transmis.

| Idée du moteur V2 | Sur main | Verdict |
|---|---|---|
| Question de prédiction comme force | déjà obligatoire | déjà fait, plus fort |
| Budget 65-80 mots | déjà (échec hors fenêtre) | déjà fait ; le passer en avertissement touche aux repères : chantier durée, accord de h |
| Porte « ton moralisateur » | `INTERDITS` « faute prêtée (your hand goes for) » | déjà couvert |
| CTA génériques | liste noire R07 | déjà couvert |
| Suite vérifiée (doublon de sujet) | porte P7 de `tools/sujets.py` et R30 au verrou | déjà couvert |
| « wait ten seconds » n'est plus un chiffre inventé | le script spray échoue encore sur « ten » | **abandonné** : une durée de geste est une affirmation de fait, elle doit être sourcée comme un chiffre (A5) |
| Cinq formes narratives, diversité au classement | moule unique du gabarit V2 | **adopté « pour voir » par h le 10/12 à 00:29**, porté sur le moteur de main (voir § 4 bis) |
| Retirer « But » obligatoire, « I » en phrase 2, interdiction du quiz en ouverture | portes en échec sur main | **retirées du moteur le 10/12** (même décision de h) ; R2 du verrou n'est pas touchée |

## 4 bis. Les cinq formes portées sur le moteur de main (10/12)

Le fichier réécrit de Muse n'ayant pas été transmis, ses idées ont été portées depuis sa note de livraison sur le moteur de main (`tools/moteur_scripts.py`), sans rien changer à ce que main exige déjà :

- `FORMES` (prediction, mythe, mystere, enjeu, demo), `formes_pour` (forme suggérée +10, signaux du pitch, ordre par défaut), `detecter_forme`, `classer` (tourniquet par forme : 4 mythes et 1 prédiction donnent mythe, prédiction, mythe…), `ecrire` par forme avec arrêt à deux formes qui passent, `noter --forme`.
- Retirées : « I » obligatoire en phrase 2, « But » en phrase 3, quiz en ouverture. La question de prédiction reste exigée de la forme prediction, avertissement pour les autres.
- Gardées sans changement, parce que ce sont des repères que h n'a pas changés : mots, phrases et durée (`reperes.film`). Muse les passait en avertissement : à décider par h.
- Repris en plus : « wait ten seconds » n'est plus compté comme un chiffre inventé (le script spray passe désormais) ; deux motifs du ton moralisateur (« you're doing it wrong », « most people are too ») rejoignent la faute prêtée.
- Non repris : la pause de prédiction à 1,0 s (friction avec R26, à h), la boucle ouverte obligatoire, `verifier_suite` (P7 et R30 couvrent déjà).
- `python3 tools/moteur_scripts.py --test` : 0 échec. `python3 tools/coherence.py` : 0 contradiction. La génération Gemini par forme n'a pas encore tourné.
- Non touché : `editorial/recette.md` décrit encore le gabarit unique (croyance en « je », « But »). Le réécrire change la recette : à h, après l'essai.

## 5. Couche production : sept affirmations dépassées par main

| Affirmation | Sur main |
|---|---|
| Verrou sauté par `produce.sh` | faux, voir § 2 |
| `config/publication.json` sans bloc `serie` | faux : `serie` existe (nom, repère à 4,5 s, retour final, format de `suite`), lu par le verrou (R22) |
| `check_script.py` borne la durée à 30-45 s | faux : `DUR` lit `reperes.film.duree_s` (27-30) |
| R26 interdit la pause de prédiction | faux : R26 admet une pause de prédiction de 0,5 à 1 s notée dans CONTROLE.md |
| Tension R15 contre « publie seul » | tranchée : R15 « renverse “publie seul” du 3/12 » (cahier de h du 8/12) |
| Le calage mot à mot exige la tournée du Mac | faux : `tools/align_voice.py` tourne dans le cloud (faster-whisper), fait pour l'ép. 143 le 8/12 |
| La voix doit précéder la planche | non prouvé ; la recette V2 met « ok planche » avant la voix pour ne pas brûler le quota de voix sur un dessin refusé. À trancher par h s'il le souhaite |

Tient : la voix Gemini reste le goulot (quota gratuit, environ 10 prises par jour, facturation refusée par h le 4/12).

## 6. Pilote `en_ep142_reclined_v2` : abandonné sous cette forme

Numéro pris par le cerf (PR 687). Sujet de l'ép. 69 refait : la porte P7 de `tools/sujets.py` l'écarte, et h a demandé le 6/12 d'innover à chaque Reel. Si h veut quand même le test ancienne recette contre nouvelle sur le même sujet, il prendra le numéro 145 avec une exception écrite de h. Le dossier n'a pas été transmis : rien n'est créé ici.

## Ce qui reste à h

1. Les cinq formes : adoptées « pour voir » le 10/12 (§ 4 bis). Reste à h : passer mots et phrases en avertissement, réécrire la recette si l'essai tient.
2. Le test ancienne recette contre nouvelle sur l'ép. 69, sous le numéro 145 : oui ou non (§ 6).
3. S'il veut intégrer des morceaux précis du moteur réécrit : envoyer `moteur_scripts.py` du clone local.
