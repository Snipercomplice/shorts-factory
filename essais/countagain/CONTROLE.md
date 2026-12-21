# Contrôle · « les enfants devant le capot » (en_ep156_countagain) · 20/12/2026

Fil fabricant : Poser la voix sur Count Again (ce fil n'a fabriqué que la voix ; le film vient de h)

Film apporté par h le 20/12/2026 à 11:49 Bruxelles (`Count_Again_No_VO.mp4`, 29,0 s, 1080×1920, 30 i/s, sans voix), fait hors de ce dépôt : il n'y a ici ni `film.html`, ni timeline, ni sources de l'image et du son. h : « la voix s'il te plait », puis le 20/12 à 12:44 « publie ».

- Ce que ce dépôt a fait : la voix. Texte = sous-titres incrustés mot pour mot (14 phrases, 80 mots), une prise Kore (gemini-3.8-flash-tts, 26,3 s), chaque phrase posée au début de son sous-titre (écart ≤ 0,3 s, vérifié par faster-whisper sur le mix). Scripts : `/mnt/project-files/videos/count_again/` (pose.py, req.py).
- Mix : −14,2 LUFS, crête vraie −2,7 dBTP à l'export ; fond d'origine (−24,7 LUFS) gardé, comprimé sous la voix. Premier export (47a5dfde…) refusé par le juge séparé : +2,8 dBTP après loudnorm et AAC ; réexporté avec un limiteur de crête vraie (1cad702c…).
- Sources du fait : `sources.md`.

Procédés : défi lancé au spectateur dès la première phrase (« How many kids ») ; révélation par un changement de point de vue (vue du dessus, six enfants) ; preuve par la ligne des yeux ; fin qui renvoie la question au spectateur et revient au plan du début.

## Limites connues
- **Droits non vérifiés par ce dépôt** : image, musique et bruitages viennent du fichier de h ; origine et licence inconnues ici.
- Verrou d'export passé outre en entier (aucun pitch, aucune planche, aucun juge images ni voix, pas de reçu de film Canvas).
- La voix finit sur « Now ask whoever drives your kids... to count again. » alors que le sous-titre s'arrête aux points de suspension : ajout accepté par h le 20/12 à 13:26 (« vasy »), prise séparée accélérée de 15 % pour tenir avant 29,0 s.
- Le film ne porte pas le repère de série dessiné. Claude n'entend pas le mix.
