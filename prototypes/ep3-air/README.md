# Prototype épisode 3 : « l'air freine »

Une scène de 9 s, rendue avec deux moteurs à partir du même fichier `scene_air.json`, pour choisir le moteur de la bibliothèque de scènes.
Décision du 19/10/2026 : **HyperFrames**, préféré pour le contraste de lumière.

Mesures (1080×1920, 60 i/s, 2 cœurs chacun) : pycairo 157 s, HyperFrames 174 s.

## Rendre

HyperFrames (Node 22+, ffmpeg, police Inter Display) :

```
cd hyperframes
npm install
HYPERFRAMES_NO_TELEMETRY=1 npm run render      # → ../air_hyperframes.mp4
```

pycairo (référence, même recette que les `engine.py`) :

```
python3 pycairo/air.py scene_air.json air_pycairo.mp4
```

## Faits affichés

- Résistance de l'air ∝ v² : (130 ÷ 110)² = 1,397, soit +40 %.
- 100 km : 54 min 33 s à 110 km/h, 46 min 09 s à 130 km/h, soit 8 min 24 s gagnées.
- La consommation totale augmente moins que la résistance de l'air (frottement des pneus) : ne pas écrire « +40 % de carburant ».
