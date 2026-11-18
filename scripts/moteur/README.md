# Moteur à scripts : mode d'emploi

Demande de h (18/11/2026 01:16-01:18) : « il faut qu'il comprenne en deux secondes ou que ce soit assez accrocheur pour
qu'il suive », « il faut un moteur script », « il faut aussi l'intonation, l'émotion ». Outil : `tools/moteur_scripts.py`
(usage en tête du fichier). Calage sur nos données : `CALAGE.md`. Test contre Claude : `test_2026-11-18/`.

1. Écrire le pitch en JSON (`pitchs/<id>.json`) : `objet`, `probleme`, `reponse` (mots à cacher jusqu'à ~20 s),
   `enjeu_type` (corps, argent, panne, confort), `croyance`, `mecanisme`, `geste`, `source`, `scene`, `scene_en`.
   Les listes `objet`, `probleme`, `reponse` sont ce que le code cherche : y mettre les mots qu'on dira.
2. `python3 tools/moteur_scripts.py ouvertures pitchs/<id>.json` : 14 ouvertures, gardées seulement si l'objet et le
   problème s'entendent avant 2 s (débit de Kore mesuré), sans réponse, sans chiffre absent du pitch, sans forme interdite.
3. `python3 tools/moteur_scripts.py ecrire pitchs/<id>.json` : 4 scripts par tour, jusqu'à 3 tours (les échecs sont
   renvoyés au générateur), → `<id>/script.json` avec `ton` par phrase, `direction` (lue par `tools/voix_gemini.py`)
   et `cibles_voix`.
4. Un script écrit à la main (par Claude ou h) passe par les mêmes portes :
   `python3 tools/moteur_scripts.py noter --script s.json --pitch pitchs/<id>.json`, qui sort aussi ses consignes de voix.
5. Voix : copier `script.json` dans `episodes/<id>/`, `python3 tools/voix_gemini.py episodes/<id>` ; mesurer les prises
   (étendue de hauteur 0-2 s ≥ 10 demi-tons visée) ; l'oreille de h tranche.

Limites : le code ne voit ni la maladresse ni le faux (une phrase vraie dans le pitch peut être mal dite) ; la voie
« assez accrocheur » de h ne se code pas (`noter --accroche` la laisse à h) ; le calage voix est grossier (CALAGE.md).
