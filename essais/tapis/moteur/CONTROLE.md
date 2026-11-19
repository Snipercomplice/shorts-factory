# Contrôle · tapis d'hiver remonté par le moteur réalisateur (18/11/2026)

Même script (`episodes/en_ep74_floormat/script.json`), même prise de voix (`essais/tapis/voix/voix.mp3`), mêmes dessins
d'objet que le Reel publié (`essais/tapis/film.html`) ; montage de la voix, découpage, caméra, lumière, inserts, sous-titres
et bande-son décidés par `tools/moteur_realisateur.py`. Export : `/mnt/project-files/videos/tapis/moteur/Tapis_moteur_Instagram.mp4`.

| Point | Moteur | Publié (Claude seul) |
|---|---|---|
| Règles du découpage | 7/7 (coupe à 9,65 s, crans à chaque fenêtre de 5 s, creux 4,4 s, résultat à 85 %, fin 1,5 s après) ; durée 23,4 s (< 24, écart de la recette, comme le publié) | rédigées à la main dans CONTROLE.md |
| Contraste du pic (`contraste_pic.py`) | luminance ×2,34, mouvement ×145, son +6,3 dB : 0 à revoir | ×4,55, ×205, +7,5 dB : 0 à revoir |
| Écoute (`ecoute_mix.py`) | 0 bloquant ; à revoir : contraste téléphone du pic +6,6 dB et du résultat +7,2 dB (< 8 provisoire), fond à 18-19 s sur « pedal » (le pic, voulu), fond −11,8 dB sous la voix | 0 bloquant ; pic +6,3 dB, verrou sourd (68 % sous 300 Hz), fond −15 dB sous la voix |
| Sous-titres | texte du script (« brake ») | à la main |
| Ce qui diffère à l'image | jauge de menace visible de 0,1 s au résultat (le publié ne la montre que dans la coupe) ; objet, jauge et caméra bougent sur chaque mot appuyé ; nuit plus marquée autour de la lumière du tableau de bord ; creux qui assombrit ; insert du compte-tours et loupe du verrou placés par le moteur | « WINTER MAT » à l'ouverture, cote en scène, compte-tours, loupe |
| Beau, juste à l'oreille | non vérifiable par Claude | idem |
