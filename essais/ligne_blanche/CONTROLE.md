# Contrôle · « How long is one of these white lines? » (en_ep159_whiteline) · 25/12/2026

Demande de h (25/12 23:24 Bruxelles) : « Tu peux faire un réel à ta manière mais comme les derniers réels publiés stp? Ils ont tous fait mieux qu'avant ». Film à montrer fini ; aucun ordre de sortie.

- Ressort repris des quatre derniers : une question à laquelle le spectateur répond faux, puis le même objet remontré. Image propre à ce film : la ligne se décolle de la route et se dresse, puis toutes les autres, en travelling compensé devant le soleil.
- Technique : three.js (vraie perspective, ombres), habitacle et étiquettes en Canvas 2D. Compiler : `npm i three esbuild` hors du dépôt, puis `NODE_PATH=…/node_modules npx esbuild film.js --bundle --minify --format=iife --outfile=film.bundle.js`. Rendu : `node tools/rendu_html.mjs essais/ligne_blanche/film.html muet.mp4 --gl` (environ 3 minutes en quatre tranches).
- Voix : dialogue, elle Kore, lui Puck, une prise chacun, phrases entières posées par `monter_voix.py`. 27 s.
- Son : enregistrements Mixkit seulement (`episodes/en_ep159_whiteline/sons.json`), musique « Staring at the Night Sky ».
- Sources et calculs : `sources.md`.

Procédés : défi à la première phrase ; même objet remontré autrement ; geste à compter soi-même ; fin ouverte qui boucle sur la première question.

## V2 (26/12/2026)
h sur la v1 : « Mmm presque , regarde les résultats du dernier reel » (Turn It Down : 138 917 vues Instagram à H+12,8). V2 : un couple parie un dîner sur la longueur de la ligne ; elle perd, puis le coince sur la distance au camion. Personnages dessinés dans `persos.js` (aucune image importée), lèvres calées sur le niveau de la voix.

## Limites connues
- Spectateur automatique (Gemini) : décrochage possible vers 16 s, quand on passe au camion.
- Claude n'entend pas le mix : niveaux et transcription mesurés seulement.
- Verrou d'export et juges séparés non passés à ce stade.
