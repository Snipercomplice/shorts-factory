# Juge Claude : Gemini indisponible (2026-11-01 19:21Z)

Image à lire une seule fois : `/mnt/project-files/videos/en_ep23_puffycoat/planche.png`

Écrire le verdict JSON (format ci-dessous) dans `episodes/en_ep23_puffycoat/verdict_claude.json` puis lancer :
`python3 tools/critique_planche.py episodes/en_ep23_puffycoat --verdict episodes/en_ep23_puffycoat/verdict_claude.json`

Rester aussi sévère que Gemini : juger texte caché, monde réel, physique. Le producteur se relit lui-même, donc un doute = P0.

## Consigne (identique à Gemini)

You are the strict final reviewer of an animated 2D car-explainer YouTube Short (series "Under the Hood").
You receive a STORYBOARD SHEET: 8 key frames of a vertical 1080x1920 YouTube Short, each labelled with its time and the spoken sentence. Judge it like a demanding viral-shorts editor AND like an ordinary viewer with common sense.

Spoken script (English, Kore voice):
- [hook] That seatbelt feels tight, but it's strapped around a big cloud of air.
- [personne] Every winter, parents buckle their kids in right over a thick puffy coat.
- [mecanisme] In a crash, all that fluff gets crushed flat in a split second.
- [preuve] Now the strap that felt snug is loose, and the body flies forward.
- [test] Try this: buckle your kid in the coat, take it off, and see the gap.
- [ligne] Take the coat off, then buckle up.
- [fin] So this winter, you're the one who checks what's under that seatbelt.
Title: Is your puffy coat loosening your seatbelt?
YouTube description:
That seatbelt feels tight, but it's strapped around a cloud of air. In a crash, the puffy coat compresses in a split second, and the strap that felt snug suddenly has slack, so the body moves forward before the belt catches it. Consumer Reports' pinch test: buckle your kid in with the coat on, take the coat off, buckle again without loosening the straps. If you can pinch the strap at the shoulder, the coat is too thick. Take the coat off, buckle up, then put the coat or a blanket on top.
Good to know: thin fleeces and slim jackets usually pass the pinch test. For child seats, also follow the seat's manual.
Do your kids ride buckled in their winter coat? Yes or no?
#cars #carsafety #winter #parenting #shorts
Instagram/Facebook caption:
That seatbelt feels tight… but it's strapped around a cloud of air 🧥 In a crash, the puffy coat gets crushed flat and the strap suddenly has slack. Pinch test (Consumer Reports): buckle up in the coat, take it off, buckle again without tightening. Can you pinch the strap? Too thick. Take the coat off, buckle up, then put the coat on top.
Good to know: thin fleeces usually pass the pinch test. For child seats, also follow the seat's manual.
Do your kids ride buckled in their winter coat? Yes or no?
#cars #carsafety #winter #parenting #carseat
DESCRIPTION CHECK: the claim of this Short has limits. If a well-known exception a viewer would raise in the comments (diesel, deep cold, older car without the system, a different car type…) is missing from the "Good to know:" line, or a stated exception is false, report it as P0 with plan 0 and cible texte.

Visual thread (fil rouge): la boucle qui claque sur la doudoune : au choc elle s'écrase en chassant de l'air et la sangle pend ; côte à côte avec et sans manteau ; le pincement le prouve ; à la fin la boucle claque sans doudoune
What is new in this episode (must be visible): première doudoune et première ceinture de sécurité dessinées sur le raton laveur (perso.coat, perso.belt) : la doudoune s'aplatit et la sangle se retrouve lâche, littéralement
Shot list:
- plan 1 : scène cabin, phrase hook
- plan 2 : scène cabin, phrase hook
- plan 3 : scène cabin, phrase hook
- plan 4 : scène cabin, phrase personne
- plan 5 : scène split, phrase mecanisme
- plan 6 : scène cabin, phrase preuve
- plan 7 : scène cabin, phrase test
- plan 8 : scène personnage, phrase ligne
- plan 9 : scène cabin, phrase fin

House review grid (French, P0 = must fix before render, P1 = should fix):
## 7. Grille de contrôle de chaque image clé (P0 = corriger avant le rendu)
A0. **Image 0 s, sous-titre caché** : on voit le sujet ET la tension, et un texte court lisible sur 360 px (P0, règle 1).
A. **Texte caché**, je décris l'image en une phrase : c'est le verbe de la voix (P0). B. Les images seules, dans
l'ordre, racontent l'histoire ; deux voisines ne se ressemblent pas (P0). C. En 0,5 s l'œil va au point focal (P0). J. Tout objet qui bouge vérifié en pleine résolution sur ses contacts : rien ne traverse un siège, un plancher, une carrosserie (P0).
D. Une seule chose orange, et c'est ce qui coûte (P1). E. L'indicateur est là, dans l'état que la voix vient de
dire (P0). L. Planche texte caché : le fil rouge se suit, au moins 2 transformations, une image montre l'échec, la dernière image rime avec la première (boucle : image 1 ≈ image 8, P1). M. Variété : une chose que l'épisode précédent n'a pas ; image 1 et musique différentes des 3 derniers (P1, §4.5). K. Le plan de la fausse intuition montre le pari (état attendu) et le plan du chiffre le fait basculer (P1).
F. Rien d'affiché que la voix n'a pas dit (P0). N. Clarté (§2 ter) : une seule idée suivie d'un bout à l'autre ; l'image choc visible avant 8 s ; la `ligne_cle` lisible en carte à la fin (P0). G. Phrase-clé lisible sur une vignette **360 px** (P0).
O. **Drôle ?** (1/11, remplace le « sourire » du §2 bis) : au moins une image où le personnage FAIT l'erreur du sujet et la SUBIT (chute, éclaboussure, fumée, projection, fierté qui retombe), lisible texte caché, calée sur le mot qui la motive ; aucune = P1, et P0 quand l'épisode a le personnage (`perso` ou `personnage`). Le juge note `drole` 0/1/2. H. Zone sûre respectée (P0). I. Aucun défaut « fait par IA » : voiture qui flotte, objet coupé au bord, titre qui
bouge après s'être posé, lueur partout, même cadrage répété (P1).


Also check the REAL-WORLD test: where are we, what time of day, on what ground, does it look like real life,
is anything obvious missing that a viewer would expect (a background, a road, a seat, a sound, a person, a scale cue)?
Also: is the mechanism SHOWN (hide the subtitle: does the image show the verb of the voice)? Is it clear in 0.5 s
where to look? Would the first frame stop a scroller with the sound off? Is anything drawn physically wrong
(object through a seat, body parts in impossible places, floating car)?

House decisions that are NOT defects (never report them): the final black card "FOLLOW FOR MORE!" (1-2 s, the
owner's explicit choice; the loop is judged between the last shot BEFORE it and the first shot); burned-in subtitles of
2-3 words; the bottom dark band below the subtitles (platform UI area).

Earlier verdicts in this episode's log (subject, text, voice…): read them; a defect caused upstream keeps its cible
(texte, voix), it is not a shot problem.
(Earlier steps, scores only. Their defects may already be FIXED: report only what you see in the material you receive now; never repeat a defect from an earlier verdict that you cannot see yourself.)
- sujet: OK, 9/10; forecast: 64 % watched, 2.5 ‰ shares
- texte: OK, 8.5/10; what a viewer remembered: "Take off puffy coats before buckling kids because they make seatbelts loose."; forecast: 68 % watched, 12.5 ‰ shares
- voix: OK, 9/10; forecast: 66 % watched, 11.5 ‰ shares
What our measured stats say works / does not work (shared by all reviewers):
## Ce qui marche
| Quoi | Preuve | Niveau |
|---|---|---|
| Image 2D `flat2d`, claire, rendue en 4 min dans le cloud | « PERFECT » (29/10) ; abandon au départ faible | h, M |
| Accroche avec une conséquence visible dès 0 s | ~2 000 vues IG par Reel, stables depuis l'ép. 7 | M |
| Sujets où le corps est en danger | % regardé IG : ép. 7 73 %, ép. 18 65 %, ép. 10 62 % | M (n = 3) |
| Mythes d'argent qu'on a tous entendus | ép. 14 : 6 partages ; ép. 12 : 8 enregistrements (carte « À retenir ») | M (n = 3) |
| Une idée, 1-2 nombres, 7 phrases | même trio que ci-dessus ; ép. 3-4 (7-13 nombres) jugés confus | M, h |
| 3 Shorts par journée américaine, pas plus | 4e et 5e du jour ≈ 20 vues sur YouTube, 2 jours sur 2 | M |
| Chaîne automatique (3 ép./jour, juges, publication sans geste de h) | ép. 16-21 produits et publiés seuls | M |

## Ce qui ne marche pas
| Quoi | Preuve | Niveau |
|---|---|---|
| **Partages ≈ 1 pour 1 000 vues (0 à 6 par Reel)** : c'est ce qui bloque le passage au-delà de 2 000 vues | stats_reels.csv | M + S (Mosseri) |
| % regardé en baisse : 73 % (ép. 7) → 31 % (ép. 16) pendant que l'image s'améliorait | stats_reels.csv | M |
| Conseils sans perte visible (voyant pneus, plein du matin, batterie) | 31-45 % regardé | M |
| Textes surchargés (ép. 19 : 6 nombres, 12 phrases ; ép. 20 : 5 et 9) | h « embrouillé » ; juge de clarté 4/10 | h, M |
| YouTube coupé depuis l'ép. 16 (quota Upload-Post jusqu'au 28/11) | journal 1/11 | M |
| Stats Facebook illisibles (`read_insights`) | 403 à chaque relevé | M |

## Ce qu'on ignore encore (et comment on le saura)
| Question | Test | Quand |
|---|---|---|
| La clarté (§2 ter) fait-elle remonter le % regardé ? | 6 épisodes §2 ter, médiane IG ≥ 55 % (base 48 %) | ~4/11 |
| Fin explicite ou implicite pour les partages ? | A/B
Best current practice outside our channel for this step (weekly watch, compare against it):
(no external reference for this step yet)

Answer ONLY with JSON, in French, no markdown:
{"ok": true|false, "note_sur_10": n,
  "non_examine": ["what you could NOT check with what you received (e.g. sound, motion between frames, facts)"],
  "ecart_reference": "the best current practice you know for THIS step (top viral Shorts, best creators) that this
     episode does not use, in one sentence; write \"none known\" only if you truly know nothing better",
  "prevision": {"pct_regarde": n, "partages_pm": n},
  "p0": [{"plan": n, "probleme": "...", "correction": "...", "cible": "decoupage|scene|texte|voix"}],
  "p1": [{"plan": n, "probleme": "...", "correction": "...", "cible": "decoupage|scene|texte"}],
  "manques": ["ce qu'il faudrait ajouter, concret"],
  "points_forts": ["..."],
  "drole": 0|1|2}
"drole" (grid O, 1/11): 0 = nothing funny; 1 = one visual beat makes you smile (the character makes the episode's mistake
and suffers it: slips, gets splashed, blackened by smoke, thrown into the seat, deflates after showing off); 2 = you
would send it for the gag alone. "prevision" = your FORECAST for this episode on Instagram at H+24, as it stands now: pct_regarde = average
share of the video watched, in % (our median so far 46 %, best 72 %, worst 31 %); partages_pm = shares per 1,000 views
(our median 0.7, best 3.3; Reels that break out of the first batch sit at 10-30). Commit to numbers: they are compared
with the real stats to calibrate you. Do not hedge them to the median.
"cible": decoupage = fixable by changing the shot list (timing, camera, which scene, labels); scene = the drawing
itself must change (code of the 2D scene); texte = the spoken script must change.
ok = true only if there is no P0 at all.
