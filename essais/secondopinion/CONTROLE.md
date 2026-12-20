# Contrôle · « le pneu usé du côté qu'on ne voit pas » (en_ep157_secondopinion) · 20/12/2026

Fil fabricant : Créer un reel carte blanche (ce fil n'a fabriqué que la voix ; le film vient de h)

Film apporté par h le 20/12/2026 à 18:10 Bruxelles (`Second_Opinion (1).mp4`, 23,0 s, 1080×1920, 30 i/s, voix déjà mixée), fait hors de ce dépôt : il n'y a ici ni `film.html`, ni timeline, ni sources de l'image et du son. h : « change la voix stp », puis à 19:16 « pourquoi la voix est bizarre » sur la première version, puis à 19:41 « parfais publie mtn stp » sur la deuxième.

- Ce que ce dépôt a fait : la voix. L'ancienne voix a été séparée du fond (htdemucs_ft ; faster-whisper n'entend plus aucun mot dans le fond). Texte = sous-titres incrustés mot pour mot (71 mots), une prise Kore (gemini-3.8-flash-tts, 22,5 s), chaque phrase entière posée au début de son sous-titre, sans étirement ni coupe à l'intérieur des phrases (écart ≤ 0,2 s, vérifié par faster-whisper sur le mix). Scripts : `/mnt/project-files/outils_fil/changer_voix/` (sep.py, mots.py, poser.py).
- Première version (prise coupée en 13 morceaux étirés de 0,94 à 1,22, voix limitée fort) refusée par h (« pourquoi la voix est bizarre ») : refaite sans étirement.
- Mix : mesures de l'export dans `statut.json` → `export` ; fond d'origine (musique et bruitages) gardé tel quel.
- Sources du fait : `sources.md`.

Procédés : défi lancé au spectateur dès la première phrase (« Would you pay to replace this tire? », KEEP / REPLACE) ; preuve qui donne d'abord raison au spectateur (8 mm) ; révélation par un changement de point de vue sur le même objet, repéré par la croix jaune ; fin qui renvoie la question à un ami et boucle sur la première phrase.

## Limites connues
- **Droits non vérifiés par ce dépôt** : image, musique et bruitages viennent du fichier de h ; origine et licence inconnues ici (question posée à h les 18 et 19/12, sans réponse).
- Verrou d'export passé outre en entier (aucun pitch, aucune planche, aucun juge images ni voix, pas de reçu de film Canvas).
- Le film ne porte pas le repère de série dessiné. Claude n'entend pas le mix.
