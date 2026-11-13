# Reel pression des pneus : contrôle de la version voix (13/11, v1)

GO image de h le 13/11 à 22:37 (« nice go! »). Film voix : 24,2 s, `videos/pneus/Pneus_voix_v1.mp4` (hors dépôt).

## Ce qui a été fait
- **Voix** : Kore, profil « conteur », 6 phrases (`voix/script.json`), prise unique contrôlée propre (`qa_voice`) ; `voix/caler.py` (pauses ≤ 0,40 s, tempo ×1,06) puis `voix/poser.py` (chaque phrase à son repère).
- **Image calée sur la voix** sans retoucher le dessin validé : P2 ralenti à 0,83 ; P3 allongé par l'amont (le trou arrive plus tard, la roue saute sur « bump ») ; P4-P6 inchangés ; carton final après la voix (k 2,1 au lieu de 1,5). `?muet` dans l'URL redonne le film muet de 21,6 s.
- **Sous-titres** en bas (y 1500 ≈ 78 %, bandeau sombre léger, 56 px), calés sur les phrases ; aucun sur le hook, déjà écrit en carton.
- **Son** (`son.py`) : que des enregistrements Mixkit réels (MANIFEST `/mnt/project-files/son/pneus/`), « Possible Dreams » (Mixkit 599) qui s'ouvre sur le carton.

## Contrôles (fait / non vérifié)
| Contrôle | Résultat |
|---|---|
| Niveau | fait : −14,8 LUFS intégré, crête −2,5 dBFS |
| Bruitages par rapport à la voix (RMS) | fait : gonflage −12,8 dB ; chocs habitacle −16,7 dB ; saut P3 −8,2 dB ; dégonflage −10,5 dB ; pneu qui avale −23,9 dB (voulu à peine audible) |
| Écoute Gemini (consultatif) | fait : voix « toujours intelligible », chaque son reconnu (air de borne, chocs de suspension, loquet, dégonflage), « réels, pas cartoon » ; saut de 9,7 s « agressif mais voulu » |
| Raccords | fait sur le fichier exporté (`preprod/raccords_voix.jpg`) : identiques au muet validé |
| Image figée | fait : freezedetect (0,6 s) ne trouve rien |
| **Écoute humaine** | **non vérifié : l'oreille de h tranche** (Claude n'entend pas) |

## Points à juger à l'écoute
1. Le gonflage (0,3-2,6 s) : air d'une porte pneumatique de bus, filtré ; passe-t-il pour une borne ?
2. Le choc de 9,7 s : assez fort pour « sentir » le saut, pas trop ?
3. La musique sur le carton (−25 dB) : trop présente, ou pas assez ?
