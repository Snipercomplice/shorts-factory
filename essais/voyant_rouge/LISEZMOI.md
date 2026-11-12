# Le voyant rouge — état au 12/11/2026

Reel automobile test (« la preuve par l'animation »), 34 s, 1080×1920, 30 i/s. Fabriqué hors du projet, dans une session Claude Code sur le Mac, puis poussé sur la branche `essai/voyant-rouge`. Rien n'est publié.

`film_muet.mp4`, `animatic_muet.mp4` et `son/fil_sonore.wav` ne sont pas versionnés (règle des gros fichiers) : les régénérer avec les commandes plus bas.

## Où on en est

| Étape | État |
| --- | --- |
| Pitch, script, découpage | Validés par h (`PREPRODUCTION.md`) |
| Animatic muet | GO de h (`scene.html`, `animatic_muet.mp4`) |
| Image finale | Rendue : `film_muet.mp4` (source `film.html`) |
| Fil sonore | Validé à l'écoute par h : `son/fil_sonore.wav` (source `son.mjs`, tout synthétisé) |
| **Voix définitive** | **À faire dans le projet** : pas de clé Gemini sur le Mac |
| Mixage et fichier final | Prêt à lancer : `mixer.mjs` (testé avec une voix témoin) |
| Contrôle qualité, publication | À faire, publication sur validation de h |

## Ce qu'il reste à faire, dans l'ordre

1. **Voix** avec `tools/voix_gemini.py` (voix Kore) sur `script.json`. Le profil par défaut de l'outil est vif et souriant ; ce film demande un ton sobre. Profil proposé, à ajouter sous la clé `"sobre"` de `PROFILES` (modification du dépôt, donc à valider) :

   > A calm, serious American narrator for a short animated car explainer. Talking quietly to one driver, at night. Style: plain, measured, no hype, no smile, no announcer voice ; let the facts carry the weight. Pace: steady, about 170 words per minute, a clear pause between sentences.

   `ligne_cle` vaut « Then it seizes. » : l'outil la fait dire plus lentement, comme un verdict.
2. **Calage** : `tools/align_voice.py` pour obtenir `words.json`, puis `node mixer.mjs --voix voix.mp3 --words words.json`. Autre voie : une prise par phrase dans `son/voix/`, puis `node mixer.mjs --voix-dir son/voix`.
3. `mixer.mjs` place chaque phrase à son repère, refuse une phrase qui déborde de son plan, baisse le fond sous la voix, règle à −14 LUFS et −1,5 dBTP, et copie l'image sans la recalculer.
4. **Écoute de h** sur téléphone, puis contrôle (`tools/qa_video.py` ou équivalent film) et fiche de mesure du brief.
5. Avant publication : une seconde source constructeur (Honda ou Toyota), la ligne « Good to know » en légende, l'étiquette IA pour la voix de synthèse sur Instagram et Facebook.

## Marges de la voix (mesurées avec une voix témoin à environ 170 mots par minute)

| Phrase | Début | Fin mesurée | Limite |
| --- | --- | --- | --- |
| hook | 0,15 | 2,96 | 3,4 |
| film | 3,30 | 9,89 | 10,15 |
| rupture | 10,20 | 16,56 | 17,3 |
| essuie | 17,50 | 18,49 | 21,3 |
| grippe | 21,50 | 22,38 | 23,0 |
| geste | 26,00 | 31,25 | 33,6 |

La phrase « film » n'a que 0,25 s de marge. Si la voix définitive est plus lente : refaire la prise, ou allonger le plan 2 dans `film.html` et rendre seulement ce passage (`node rendre.mjs film.html passage.mp4 --from 3 --to 10`).

## Commandes

- Image : `node rendre.mjs film.html film_muet.mp4 --fps 30` (82 s ; Chrome installé + ffmpeg, aucune dépendance).
- Son : `node son.mjs`.
- Les fichiers `TEMOIN_*` et `son/temoin*` utilisent une voix du système macOS : minutage seulement, jamais publiables.

## Non vérifié

- Le film n'a pas été visionné en temps réel ni écouté par l'agent : contrôles sur images clés et mesures.
- `film.html` respecte le contrat du skill `film-canvas`, mais n'a pas été rendu avec `tools/rendu_html.mjs`.
- Zones de sécurité : voyant et point de contact placés au-dessus de 65 % de la hauteur, à vérifier sur un téléphone réel.
