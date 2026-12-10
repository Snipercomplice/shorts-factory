# Juge Claude, fil séparé : Gemini indisponible (2026-12-10 10:59Z)

Image à lire une seule fois : `script.json (texte seul, aucune image)`

Écrire le verdict JSON (format ci-dessous) dans `episodes/en_ep144_cloudylights/verdict_claude.json` puis lancer :
`python3 tools/critique_planche.py episodes/en_ep144_cloudylights --texte --verdict episodes/en_ep144_cloudylights/verdict_claude.json`

Ce verdict se rend dans un fil SÉPARÉ de celui qui fabrique (recette V2 : aucun juge n'est rendu par le fil qui fabrique). Rester aussi sévère que Gemini : juger texte caché, monde réel, physique ; un doute = P0.

## Consigne (identique à Gemini)

You are an ordinary English-speaking driver scrolling Instagram Reels, slightly distracted. You hear this
short animated car explainer ONCE, at speaking pace, no rewind. The narrator is a raccoon mechanic who tells, in "I",
a mistake it made itself. Then you are a strict script editor who applies the house recipe quoted below.

Title: 
Text shown on screen during the first 3 seconds (hook text): NEW BULBS. STILL DIM.
Opening image, as the author describes it: Night, drizzle, a driveway. Ground-level close-up of one headlight of a cream sedan: the yellowed plastic lens glows like a lantern and almost no light reaches the ground. In that glow, an open box of new bulbs and the old bulb. Nothing else lights the scene.
Spoken script, one numbered sentence per line:
1. I just put in brand-new bulbs, and my headlights are still this dim.
2. I always figured dim headlights meant worn-out bulbs, so I bought the good ones.
3. Then I found a Triple-A lab test: new bulbs behind old headlights, their plastic yellowed by the sun.
4. So how much light do you think still reached the road?
5. Only about a fifth.
6. The plastic ate the rest, so if the bulb looks blurry through it, replace the headlight, not the bulb, because
Line the author wants remembered (ligne_cle): The plastic ate the rest, so if the bulb looks blurry through it, replace the headlight, not the bulb
Next episode promised at the end (series): {"fin": "boucle"}
Measured by code, do not recount: 80 words (house target 65-80), 6 sentences (target 5 or 6), target length 27-30 s; banned formulas found by code: none; prediction question: sentence 4

Sources written by the author for every number and counter-intuitive fact (sources.md):
# Sources du film « les phares ternis » (`en_ep144_cloudylights`), lues le 9/12/2026

Chaque fait dit ou montré, avec sa source primaire. Un seul nombre est dit à la voix : « a fifth ». « So I bought the good ones » est le récit du raton, pas un fait à sourcer. Tableau aligné sur le script du 10/12 (troisième version, après le juge texte de 11:55).

| Ce que le film dit ou montre | Source, mot pour mot | Lien |
|---|---|---|
| Des ampoules neuves ne changent rien derrière une optique ternie (« I just put in brand-new bulbs, and my headlights are still this dim ») | « New bulbs were used for both high beam and low beam operation in each individual headlamp. » (méthode, section 2.3.1) ; optiques d'occasion vérifiées d'origine, Chevrolet Malibu 2007 et Nissan Altima 2007 | AAA, « Headlamp Lens Deterioration », décembre 2018 : https://www.aaa.com/AAA/common/AAR/files/Headlamp-Lens-Deterioration.pdf |
| « Then I found a Triple-A lab test: new bulbs behind old headlights » (« Triple-A » : AAA, écrit comme il se dit) | « Testing was performed by an ISO 17025 accredited testing laboratory » ; « two automobiles with high sales volumes in 2007 » ; âge moyen du parc cité : 11,6 ans | même rapport, sections 2.2 et 2.3.1 |
| « their plastic yellowed by the sun » ; « The plastic ate the rest » (« ate » est l'image du raton pour la part qui n'arrive plus sur la route : le plastique l'absorbe ou la disperse, la source décrit une lumière très diffuse ; le titre accepté par h disait « The plastic is eating the light ») | « Extended exposure to UV light causes the yellowing commonly observed in aged headlamp lenses. » ; « The light output from the used headlamps in the deteriorated state was extremely diffuse and showed almost no cutoff. » | même rapport, sections 1 et 3.3 |
| « So how much light do you think still reached the road? Only about a fifth. » (a fifth = 20 % ; la part se compte contre la même optique neuve, « OEM baseline » ; ce qui est mesuré est l'éclairage vers l'avant, celui de la route) | « When averaged, the forward lighting values from all four used headlamps (two Chevy Malibu and two Nissan Altima) resulted in light output of 22.43 percent in comparison to the OEM light output. » ; « The birds-eye plot shows how far and wide the headlamp beam pattern illuminates the roadway » (section 2.3.1.3) ; « low beam light output averaged 22.43 percent of the OEM baseline value » ; figure 5 : Altima 26,21 %, Malibu 18,65 % en feux de croisement ; le communiqué : « only 20 percent of the amount of light that new headlights do » | même rapport, section 3.3 ; communiqué : https://newsroom.aaa.com/2018/12/dangers-driving-cloudy-headlights |
| « if the bulb looks blurry through it, replace the headlight, not the bulb » (un premier test, pas une loi : voir plus bas pour les phares à lentille) | « if the bulb is difficult to see, it is time to have the lenses replaced or restored as soon as possible. AAA recommends replacement since this method offers the most improvement in the amount of light produced. » ; « Deteriorated headlamps – when the lens is opaque to the extent that the bulb is not clearly visible – are a safety hazard. » | communiqué AAA du 11/12/2018 ; rapport, résumé |
| Optique neuve : toute la lumière revient (payoff à l'image) | « Replacing headlights with original equipment manufacturer parts is the most effective method to restore light output back to 100 percent. » | communiqué AAA du 11/12/2018 |

## Ce que le film ne dit pas, et qui va en description
- Le test du regard vaut pour un phare à réflecteur, où l'ampoule se voit derrière une optique neuve (les deux voitures de l'essai : « This type of headlamp, halogen reflector »). Sur un phare à lentille ou à LED, on ne voit pas d'ampoule : on regarde si l'intérieur paraît net ou voilé. Remarque du juge texte du 10/12 à 11:55.
- Deux voitures seulement, de 2007, phares halogènes à réflecteur : le chiffre vaut pour elles.
- Polissage : 70,40 % en moyenne après remise en état (maison 69,2 %, professionnel 73,4 %), « None of the restored headlamps was fully compliant with FMVSS-108 evaluation criteria » (rapport AAA, section 3.3). En Allemagne : « Die Instandsetzung von Scheinwerfer-Abdeckscheiben durch Schleifen, Polieren und Versiegeln oder ähnliche Verfahren ist unzulässig. » (ministère fédéral des transports, cité par l'ADAC : https://www.adac.de/rund-ums-fahrzeug/ausstattung-technik-zubehoer/licht-und-beleuchtung/scheinwerfer-polieren/).
- Les ampoules faiblissent aussi : « All bulbs dim over time and should be replaced after a few years. » ; un an après le polissage, « many of the tested lenses had begun to haze over again » (Consumer Reports : https://www.consumerreports.org/car-repair-maintenance/old-headlights-can-be-dangerously-dim).
- Prix relevés par AAA en 2018 pour les deux optiques : pièces d'origine posées par le concessionnaire 427,29 $ (Malibu) et 466,54 $ (Altima) ; pièces adaptables certifiées posées soi-même 131,41 $ et 137,83 $ (rapport, figures 22 et 23). Non dits : prix de 2018, deux modèles.

Step 0, as the viewer, thumb on the screen: you get the hook text and the FIRST TWO sentences only. Answer four things:
do you know what this is about; do you have a reason to stay; has something you expected just been contradicted; is
the answer still hidden. Write the precise question now in your head (or "none").
Step 1, as the viewer: stop at the prediction question, before the sentence that answers it. Write YOUR bet: what do
you think happens or what the right move is. Then read on: was your bet right?
Step 2, as the viewer: after one listen, write what you remember in ONE sentence of 12 words max.
Step 3, as the editor, apply this grid. P0 = must be fixed before the voice is recorded. Quote the sentence each time.
T1 Opening (recipe step 2). P0 if, after two sentences, any of your four Step 0 answers is no: subject unknown, no
   reason to stay (a pain you recognise, a proof or number, a benefit, a surprise), nothing contradicted before about
   5 s, or the answer already given. P0 if the hook overstates the fact beyond what the sources allow.
T2 The belief is the viewer's bet (step 3). Sentence 2 says in "I" what the narrator did for years, and you would have
   done the same. P0 if it blames the viewer ("you're doing it wrong"), or if nobody holds that belief.
T3 The proof (step 4): ONE idea, two steps at most, one number at most. P0 for a second topic, a second key number,
   arithmetic to follow, or a sentence that gives the answer before the prediction question.
T4 The prediction question (relance 2). P0 if it is missing, if it is a quiz or a debate question instead of a
   question about what happens next, or if your Step 1 bet was right at once AND obvious (the viewer says "I know":
   cible "sujet" when the subject itself has no surprise, "texte" when the wording gives it away).
T5 The payoff (step 5): one gesture, its result stated at once, affirmative, no needless conditional, quotable as is.
   P0 if your Step 2 sentence does not match the ligne_cle in meaning, or if the ligne_cle is missing or not said.
T6 The ending. Only three endings are allowed: a series promise naming the next object by an image, a looping sentence
   that the first words of the script complete, or a prediction question the next Reel answers. P0 for an ending that
   announces the end, any generic call (follow, like, comment, share, send, subscribe), or a "Save this" without its
   reason in the same sentence. A series promise that does not match "Next episode promised" above = P0.
T7 Written for the ear. Put "so" or "but" in front of each sentence: where neither fits, the chain of causes breaks
   (P1, name the sentence). P0 for a sentence that only makes sense if the previous one was heard perfectly, a pronoun
   with an unclear referent, a verbless slogan, two words for the same thing. P1 for filler ("basically", "actually",
   "you know") and for a turn of phrase that sounds written rather than said.
T8 Facts (R06). Every number and every counter-intuitive fact that is SAID must be in the sources above, worded no
   stronger than the source. P0 for a number absent from the sources, a rule of thumb said as a law instead of a first
   test, or a claim with a well-known exception left unsaid. You cannot open the links: say so in "non_examine".
T9 Tone and ethics. Warm and competent, "I made this mistake too". P0 for contempt ("too lazy to"), a threat ("you'll
   regret it"), or fear alone with no gain and no "you can do it".
Use plan = the sentence number and cible = "texte" for every item; cible = "sujet" when the problem comes from the
subject itself (nothing surprising, no stake).

The house recipe these checks come from (French, quoted from editorial/recette.md; it wins over this summary):
- **Ton.** « I used to think… », « I made this mistake too », « Here's the trick I wish someone told me ». Jamais « You're doing it wrong », « Most people are too lazy to… », « If you don't do this, you'll regret it ».

| 2 | **Le moment, ouvert en trois fonctions.** **Contexte** : à 0 s, l'objet en cause en gros plan dans un vrai lieu, le problème déjà en cours, compris son coupé, texte du hook à l'écran. **Raison de rester** : la première phrase en donne une (douleur reconnue, preuve ou chiffre, bénéfice, surprise). **Contre-pied** : avant 5 s, l'image ou la phrase contredit ce que le spectateur attend, et la question s'ouvre | L'image d'ouverture et les deux premières phrases, lues seules : on sait de quoi il s'agit, on a une raison de rester, quelque chose vient d'être contredit, et la réponse reste cachée | on change de moment, de point de vue ou de famille, pas de sujet | lisibilité à l'aveugle (`tools/lisibilite_aveugle.py`), juge texte |
| 3 | **La croyance, qui est le pari du spectateur** : ce que le raton a fait pendant des années, dit en « je ». Le spectateur aurait fait pareil : il parie avec lui avant la preuve. Le pari est implicite, sans quiz ni compte à rebours, sauf si l'image le porte | Le spectateur se dit « moi aussi » ; personne ne lui prête une faute. Au pitch, la question est posée à h sans la réponse et h écrit son pari : s'il trouve du premier coup, on tourne l'angle | le spectateur dit « je sais » et rien ne bascule : retour à 1 | h, au pitch |
| 4 | **La preuve, lente** : on entre dans l'objet, il change d'état au moins deux fois (la fausse solution échoue, le vrai mécanisme apparaît). Aucune phrase ne donne la réponse avant le geste. **Relance 1** entre 9 et 11 s : une information neuve ou un changement de registre visuel. **Relance 2** entre 19 et 21 s : la question de prédiction, une pause de 0,5 à 1 s, le regard du raton vers le spectateur | Son coupé, chaque tranche de 5 s se décrit par un verbe (monte, gèle, serre, lâche), et l'enjeu à mi-film est plus haut qu'à 5 s | explication trop dense : on coupe une idée, on n'ajoute pas de texte | verrou (fenêtres de `timeline.json`), relecteur séparé |
| 5 | **Le geste et le payoff** : un seul geste, le résultat se voit tout de suite, puis coupe en moins de 1,5 s. La dernière phrase s'écrit en premier : affirmative, sans conditionnel inutile, citable telle quelle | La boucle principale se ferme entre 20 et 26 s, avec une démonstration visible : détail précis, émotion, action | boucle fermée avant 20 s : on retarde le payoff ou on ajoute une micro-boucle | verrou (événement `payoff`), relecteur séparé |
| 6 | **La peau et la fin** : la voix (repère 65-80 mots, 27-30 s), le décor (le lieu de l'étape 2), la lumière (la scène est éclairée par l'objet ou par sa source, le reste dans l'ombre), le montage (on change de cadre librement dans le même espace, sur un mouvement ; un changement de lieu au plus), le son (une ambiance, 2 ou 3 sons nets, musique de 0 à 3 s seulement), l'orange sur le seul objet clé, deux textes à l'écran au plus, texte du hook dès 0 s et disparu vers 4 s. **Fin** : promesse de série, boucle de phrase, ou question de prédiction pour la vidéo suivante | Planche côte à côte avec trois gagnants de formes différentes, choisis parce qu'ils ressemblent à CE Reel : il tient à côté d'eux, sans les copier. La fin n'annonce pas la fin | on redessine avant de montrer ; fin qui annonce la fin : on la réécrit | fil séparé (barre R29), verrou (liste noire de fin) |

Budget : 65 à 80 mots, soit 5 ou 6 phrases courtes. Une idée, deux étapes au plus, un seul chiffre. Si l'idée tient en moins de 27 s, une vidéo plus courte bien finie vaut mieux que 8 s de remplissage : elle se justifie par écrit et h la valide (R31).

## Écrire et monter pour l'oreille (h 6/12/2026, gardée)
Demande de h (6/12 16:17-16:19 Bruxelles) : « c'est les phrases, ça fait trop IA », « la manière de tourner l'histoire c'est tout un art », « comment ils ont orienté leur editing face au script ». Appui : `../recherche/2026-12-06_recit_phrases_montage.md`. Ces sept règles s'appliquent à toutes les étapes.

| # | Règle | Test avant la voix |
|---|---|---|
| 1 | Écrire comme on parle : phrases complètes, reliées par so, but, because, now | `python3 tools/style_script.py episodes/<id>` : repères ≤ 10 % de phrases de 3 mots ou moins, écart-type des longueurs ≥ 4 mots |
| 2 | Une chaîne de causes : chaque phrase est la conséquence ou le contre-coup de la précédente | « donc » ou « mais » se met devant chaque phrase sans changer le sens (relecture) |
| 3 | Aucun tic recopié d'un Reel à l'autre | `tools/style_script.py --strict` : 0 tic de la liste noire |
| 4 | Du concret : une source nommée (marque, manuel), un chiffre converti en objet de la maison, une analogie du quotidien | les trois sont dans le script |
| 5 | Le dispositif construit le récit : virages annoncés à voix haute, mécanisme raconté en événements, une phrase d'évaluation (ce que ça change pour quelqu'un) | le Reel se résume en « d'abord, mais, alors » et la réponse arrive dans le dernier tiers |
| 6 | Le montage se découpe sur le script : une phrase, une image de ce qu'elle nomme ; la source à l'écran quand la voix la cite | tableau phrase vers image écrit avant de dessiner ; aucune image ne tient plus de deux phrases |
| 7 | Durée : celle que l'histoire demande, dans la fenêtre 27-30 s, sauf justification écrite validée par h | nombre de mots et durée lus dans `en_vigueur.json` → `reperes.film` |

- **Trois fins permises.** La promesse de série (« Tomorrow: … », « Next: … »), la boucle de phrase (la dernière phrase s'arrête et les premiers mots du film la complètent), la question de prédiction que le Reel suivant résout.
- **La promesse nomme l'objet du prochain épisode** par une image (« next: the seat that decides if your airbag fires »). Seulement un sujet accepté par h et en production, source notée. « Tomorrow: » seulement si le film promis a son « ok vidéo » ; « Next: » s'il a son « ok ép. » ; sinon, boucle de phrase. L'épisode suivant est celui qui a été promis (R30). Écrit dans `publication.json` de l'épisode → `serie` → `suite`.
- **Interdits de fin** : « follow for more », « in conclusion », « thanks for watching », tout générique.
- **Aucun appel générique** à s'abonner, commenter, envoyer ou partager, à aucun moment. Après le payoff, un « Save this » est permis s'il porte sa raison dans la même phrase (« Save this — you'll want it the next time your car makes that noise »). La question du public part seule en premier commentaire.

**Éthique.** Aucun chiffre inventé : un coût ou un pourcentage sans source se dit en mots ou ne se dit pas. Une source citée à l'écran ou en description quand l'affirmation est chiffrée ou contre-intuitive ; sinon, une démonstration visible. La perte sert d'accroche, le gain et le « tu peux le faire » servent de moteur ; jamais la peur seule. Une erreur publiée se corrige en public dans le Reel suivant.

Earlier verdicts in this episode's log (read them; do not repeat a fixed issue):
(no earlier verdict in the episode log)
What our measured stats say works / does not work (shared by all reviewers):
(overview page unavailable)
Best current practice outside our channel for this step (weekly watch, compare against it):
(no external reference for this step yet)

Answer ONLY with JSON, in French, no markdown:
{"ok": true|false, "note_sur_10": n, "retenu": "your Step 2 sentence (English)",
  "deux_phrases": {"sujet": true|false, "raison_de_rester": true|false, "contre_pied": true|false, "reponse_cachee": true|false},
  "question_accroche": "your Step 0 question, or none",
  "pari": "your Step 1 bet (English)", "pari_juste": true|false,
  "non_examine": ["what you could NOT check with what you received (e.g. sound, motion between frames, facts)"],
  "ecart_reference": "the best current practice you know for THIS step (top viral Shorts, best creators) that this
     episode does not use, in one sentence; write \"none known\" only if you truly know nothing better",
  "prevision": {"pct_regarde": n, "partages_pm": n},
  "idees": ["each distinct idea or number the viewer must hold, one per item"],
  "p0": [{"plan": n, "probleme": "...", "correction": "rewrite proposal in English", "cible": "texte"}],
  "p1": [{"plan": n, "probleme": "...", "correction": "...", "cible": "texte"}],
  "manques": [], "points_forts": ["..."]}
"prevision" = your FORECAST for this episode on Instagram at H+24, as it stands now: pct_regarde = average
share of the video watched, in % (our median so far 46 %, best 72 %, worst 31 %); partages_pm = shares per 1,000 views
(our median 0.7, best 3.3; Reels that break out of the first batch sit at 10-30). Commit to numbers: they are compared
with the real stats to calibrate you. Do not hedge them to the median.
ok = true only if there is no P0 at all.
