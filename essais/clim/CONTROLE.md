# Reel clim : fiche de contrôle (13/11)

Film : `Clim_voix.mp4`, 28,4 s, 1080×1920, 30 i/s, H.264 + AAC (fichiers du projet `videos/clim/`). Muet validé par h
(« NICKEL », GO 13/11 20:25) : `Clim_muet_v1.mp4`, 22,5 s. Source : `film.html` (table WK = calage sur la voix), `voix/`, `son.py`.

| # | Point | Statut | Observation |
|---|---|---|---|
| 1 | Premières secondes | Fait (images 0,5 / 1,5 s) | Raton en sueur au centre du pare-brise, carton du hook lisible dès 0,25 s. |
| 2 | Sans son | Fait (planche 1 i/s) | Brume vert-gris, désodorisants inutiles, bloc mouillé, moisissure, bouton A/C éteint, séchage : chaque étape a son image. Sous-titres en bas en plus. |
| 3 | Rythme | Fait (mesure) | Aucune image figée (freezedetect 0,6 s). P6 ralenti à 0,34× pour que l'appui tombe sur « turn the A/C off » (20,6 s) : geste lent mais continu. |
| 4 | Raccords | Fait sur le muet (`preprod/raccords.jpg`) | L'image est la même, seul le temps change. |
| 5 | Identité | Fait | Charte UH, même voiture et même raton que le compteur. |
| 6 | Récompense finale | Fait | Désodorisants qui tombent, carton centré « A/C off before you park. / Keep the fan on. ». |
| 7 | Son | Fait (mesure + écoute Gemini), oreille de h à venir | v2 (h 20:41 : clim pas assez audible) : vrai ventilateur enregistré (Mixkit 1833) au lieu de bruit synthétisé, ≈ 10 dB plus fort, sifflement d'air renforcé, baissé de 4 dB seulement sous la voix, arrêt et redémarrage non baissés. Clim par rapport à la voix (RMS par plan) : P2 +4, P3 −5, P4 −2, P5 −6, P6 −10, P7 −4, P8 −13 dB. −14,6 LUFS, crête −1,5 dBFS. Écoute Gemini (`tools/ecoute_mix.py`) : voix « parfaitement intelligible » à chaque passage ; reconnaissance de la clim contradictoire d'un passage à l'autre (avis non fiable). |
| 8 | Lecture continue | Non vérifié | À vérifier par h en lecture réelle. |

Voix : Kore, profil « conteur », 7 phrases, 55 mots (`voix/script.json`) ; prise brute 25,0 s, contrôle clic/bruit propre ;
pauses ramenées à 0,40 s et tempo +6 % (`voix/caler.py`), puis chaque phrase posée à son repère (`voix/poser.py`).
Limite connue : l'étiquette « Behind the dashboard » double le sous-titre « It's behind the dashboard » (utile en muet).
