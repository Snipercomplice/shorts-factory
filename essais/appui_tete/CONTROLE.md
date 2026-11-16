# Contrôle qualité · Reel appui-tête (en_ep60_headrest), v1 · 16/11/2026

Film : `essais/appui_tete/film.html` (32,9 s, 30 i/s) · voix `voix/voix_montee.wav` (Kore conteur ×1,12, décalée de 0,45 s)
· son `son.py` · exports `/mnt/project-files/videos/appui_tete/final/AppuiTete_*.mp4`.
Décision de h (16/11, relayée) : style pince = base fixe, une variable (l'accroche) ; ni métronome ni carton GUIDE ; repères
sonores nets gardés ; publication dès son feu vert.

| # | Point | Observation | Statut |
|---|---|---|---|
| 1 | Premières secondes | 0,25 s : les deux tiges de l'appui-tête frappent la vitre vers l'objectif, étoile de fissure sur ≈ 70 % de la largeur, la vitre tient ; 1,25 s 2e coup ; voix A7 « Could you break out of your own car? » dès 0,45 s. Pas de coupe avant 7,9 s. | fait (planches 0,5-7,5 s) |
| 2 | Sans son | Lecture à l'aveugle (Gemini 3.5 Flash, planche 33 images SANS textes) : comprend « vitres latérales qui se fissurent et éclatent », la coupe en couches, le pare-brise fissuré, les codes de certification ; ne lit pas l'appui-tête comme l'outil, ni les 3 voitures, ni l'oreiller de la fin ; lisibilité 5/10. Ces trois moments sont portés par la voix et les sous-titres (règle : contexte par la voix). Avis de lecture, pas un oracle. | fait (`lecture_aveugle.json`) |
| 3 | Rythme | Info neuve toutes les 1-2,5 s (frappes sur la grille de 0,5 s). Plus long passage sans événement à l'image : 1,7 s (28,75-30,4 s, l'appui-tête écrasé pendant « It always was. »), voulu pour laisser A8 se poser ; ailleurs ≤ 1,5 s. | fait (timeline.json) |
| 4 | Raccords | 7 coupes, chacune sur une phrase de la voix ; changement de lieu franc et motivé (vitre → coupe → pare-brise → outils → voitures → étiquette → siège → A9). Le 1er plan tient de 0 à 7,9 s (recul puis retour dans le plan). | fait (planche des raccords v1) |
| 5 | Identité | Même portière crème, même palette ciel orange/marine, mêmes tiges chromées du début à la fin. | fait |
| 6 | Récompense | A8 « Your headrest is a pillow » (l'appui-tête retombe et s'écrase sur le dossier) puis A9 « What does your window say? » avec TEMPERED / LAMINATED : le geste (lire l'étiquette) est sur le vrai sujet. | fait |
| 7 | Son | −14,1 LUFS, crête vraie −1,2 dBTP, 0 écrêtage. Musique « Vastness » seule (métronome retiré) : −19,8 dB sous la voix, −17,3 dans les respirations (son.py, musique seule). Ruptures avant R1 et R2 : musique à −66 dB. ecoute_mix : 0 bloquant, 19 À REVOIR (détail ci-dessous). | fait |
| 8 | Lecture continue | Pas de lecteur continu ici : séquences 10 i/s autour des frappes et des coupes (v1), planches 1 i/s. **Fluidité à vérifier par h.** | non vérifié en continu |
| 9 | Accents | « your » dès 0,45 s (« your own car ») ; 5 maillons (tu peux sortir ? → pourquoi celle-ci tient ? → qu'y a-t-il dedans ? → et les outils ? → et ta voiture ?) ; « c'est pour ça que » : le pare-brise fissuré ne tombe pas sur tes genoux (AAA Club Alliance) ; chiffre vivant : compteur ESCAPE TOOLS 6 cases qui s'allument, « 0 GOT THROUGH », « 1 IN 3 » qui se remplit. | fait |

## À REVOIR d'ecoute_mix : corrigé ou gardé
- **Fond à −10,8 dB sous la voix ; à 4, 5, 7, 18, 31 s fond à moins de 6 dB** : le « fond » de l'outil compte les bruitages ; ces secondes sont celles des chocs voulus (éclat R1, 3e coup, compteur à 0, cloches de fin après « say? »). Musique seule mesurée à −19,8 dB. Gardé.
- **Silences 4,35-4,65 et 15,40-15,70 « pas assez silencieux »** : la musique y est à −66 dB ; la voix parle dans la fenêtre (« Same hit. » / « AAA hit this glass »). Gardé : le silence est celui de la musique.
- **Attaques « molles » (hit1 280 ms, tool1 240 ms, crackB 140 ms, zero 300 ms)** : l'outil mesure le début du souffle d'approche (whoosh 0,26-0,45 s avant le choc) ; le « tink » lui-même attaque en 10-30 ms (hit2, hit3, tool6). Gardé.
- **stone, zero : énergie sous 300 Hz** : voulu pour le zéro (choc sourd = échec) ; le caillou a son « tink » 1-12 kHz, le grave vient du coup. Gardé.
- **hit2, boom, tool6 contraste < 8 dB** : hit2 et tool6 suivent un choc à 0,5 s (grille) ; le boom suit le pré-souffle. Gardé (règle des deux essais : on n'itère plus sur la mesure).
- Corrigé dans cette version : métronome retiré ; cloches de fin déplacées après « say? » (elles tombaient sur la voix) ; carton GUIDE et sa cloche retirés.

## Corrections d'image de cette version
Étiquette LAMINATED au-dessus de la vitre A (elle chevauchait la poignée et les sous-titres) ; les outils entrent par la droite
au-dessus des sous-titres ; plan E : trois voitures grises dès la 1re image (plus de 0,5 s vide) ; plan F : TEMPERED /
LAMINATED sur une plaque sombre (contraste) ; plan G : tiges chromées et douilles sur le dossier (l'objet se lit appui-tête).

## Faits
Faits vérifiés (AAA 2019, AAA Club Alliance, Snopes) et exceptions : `episodes/en_ep60_headrest/publication.json`. La voiture qui
coule n'est ni dite ni montrée ; l'appui-tête « casse » le trempé à l'image seulement (démonstration), la voix ne dit jamais « toujours ».

## Coût
Tokens : voir le journal (fil « Trouver un sujet fort pour le prochain Reel »). Non automatisé : GO du pitch, feu vert, écoute de h.
