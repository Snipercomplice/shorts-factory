# Routine quotidienne (étape 8) : ce qui se planifie, et où

Plan rédigé le 22/10/2026. **Pas encore activé** : il faut d'abord fusionner les PR #2 à #4 et produire l'épisode 4 de bout en bout une fois à la main. La planification se crée ensuite (tâche planifiée Claude dans le cloud), sur accord de l'utilisateur.

## Contrainte qui décide de tout
- Le cloud ne peut ni télécharger depuis Hugging Face (Chatterbox, Whisper) ni joindre YouTube. La **voix** et l'**alignement Whisper** tournent donc sur le Mac.
- Le Mac (MacBook Air sans ventilateur) se met en veille et coupe les longues tâches : toute génération de voix se lance avec `caffeinate -i`, sans jeu ouvert à côté.

## Découpage

| Quand | Où | Quoi | Sortie |
|---|---|---|---|
| Chaque matin, planifié | Cloud | Prendre le sujet suivant de `liste_30_sujets.md` ; écrire le script avec le skill `script-short` (exemple validé à l'appui) ; `check_script.py` ; brouillon vidéo **sans voix** avec la voix estimée | `script.json`, `episode.json`, aperçu muet, rapport de contrôle |
| Quand l'utilisateur valide le texte | Mac | Voix Chatterbox phrase par phrase + contrôle Whisper (`caffeinate -i`) | `voix.mp3`, `words.json` |
| Ensuite | Mac ou cloud | Rendu HyperFrames final + `tools/export.sh` | 4 exports |
| Ensuite | Cloud | Skill `metadonnees-short` | `publication.md` |
| Après validation des exports | Utilisateur | Publication (YouTube par API une fois l'étape 4 faite ; TikTok, Instagram, Snapchat à la main) | — |

Deux validations humaines restent obligatoires : le texte avant la voix, la vidéo avant la publication.

## Effort et modèle par tâche
Effort élevé pour ce qui engage l'exactitude : script, vérification des `facts`, accroches. Effort bas pour le répétitif : métadonnées, renommage, rapports. Un modèle plus cher seulement si le résultat d'un niveau inférieur a été refusé.

## Extension Chrome de Claude
Utilisable pour préparer un envoi TikTok/Snapchat (remplir la légende, joindre le fichier) ou relever les indicateurs de YouTube Studio pour le bilan. Jamais de clic sur « Publier » sans accord explicite de l'utilisateur pour cette vidéo. La veille concurrente reste faite par `tools/outliers.py`.
