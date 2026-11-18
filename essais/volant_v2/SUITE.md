# Volant v2 : ce qui reste à faire (passage de relais, 18/11/2026 22:50 Paris)

Fil d'origine « Produire le Reel volant v2 ». Branche `volant-v2`, PR brouillon #418. Pitch accepté par h le 18/11 (« vasy ») ;
peaufinage des textes demandé et fait (« ya des écritures superposées, fais un peaufinage et go »). h a choisi de finir
dans un fil neuf sur l'environnement cloud « Default » (clé Gemini, réseau ouvert).

Fait : `episodes/en_ep76_wheellock2/script.json` (66 mots, 6 phrases, ton + direction Kore) ; `essais/volant_v2/film.html`
(film complet, temps PROVISOIRES dans l'objet `R` en tête du script ; `window.VOIX` et `window.SEGS` les remplacent si
`reperes.js` existe). Animatic sans son : `/mnt/project-files/videos/volant_v2/VolantV2_animatic_sans_son_v2.mp4`.

À faire, dans l'ordre :
1. `python3 tools/voix_gemini.py episodes/en_ep76_wheellock2` (1 prise ; relancer seulement si mauvaise), puis mots
   faster-whisper (small.en) → `essais/volant_v2/voix/mots_bruts.json`, montage (`essais/tapis/voix/montage.py` comme modèle)
   → `voix_montee.wav` + `reperes.json`.
2. Écrire `essais/volant_v2/reperes.js` : `window.VOIX = {turn, wheel, budge, car, steal, hookEnd, pinA, steel, pulled, out,
   pinEnd, jamA, shifted, hair, jammed, jamEnd, forceA, cant, back, forcing, harder, forceEnd, gesteA, pressure, wiggle,
   turnKey, gesteEnd, pinout, keyturns, engine, fin}` (instants des mots) et `window.SEGS` (même format que dans le film).
   Vérifier T4 : résultat (« Pin out ») à 82-88 % de la durée, fin ≤ 1,5 s après « Engine on ».
3. Son (`son.py` sur le modèle de `essais/frein_secours/son.py`) : ambiance nuit + Vastness ≈ −20 dB ; sons nets sur 2-3
   moments seulement : clac de la clé à 0,06 s, claquement du pêne (`drop`), démarreur + moteur (`start`). Sons Mixkit
   via `tools/sons_mixkit.py` (la bibliothèque /mnt/project-files/son n'existe pas dans ce projet).
4. Export `tools/export.sh`, puis film-canvas phase 4 : planche 10 i/s autour des gestes (règles 1-3 du § 3 de la recette
   narrative : un seul objet ; un changement d'état par fenêtre ≤ 5 s, son coupé ; révélation après 85 %, < 2 s après),
   `ecoute_mix.py`, `contraste_pic.py` (pic = phares), `spectateur.py`, `CONTROLE.md`.
5. Livrer à h ; fiche d'expérience avec le pronostic (> 60 % regardé, confiance 55 %) ; rien publié sans feu vert écrit de h.
Écarts assumés et acceptés au pitch : pas de croyance en « je » (R3) ni de « But » (T3) ; ne pas toucher au test É/N.
