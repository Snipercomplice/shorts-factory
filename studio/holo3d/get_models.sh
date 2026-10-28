#!/usr/bin/env bash
# Télécharge le modèle 3D de la voiture (hors git, dossier models/ ignoré).
#   bash studio/holo3d/get_models.sh
# Khronos CarConcept : CC-BY 4.0, Eric Chadwick / Darmstadt Graphics Group GmbH (crédit obligatoire en description :
# « 3D car model: Eric Chadwick / DGG, Khronos glTF Sample Assets, CC-BY 4.0 »).
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)/models"
mkdir -p "$D"
[ -s "$D/CarConcept.glb" ] || curl -fsSL -o "$D/CarConcept.glb" https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/CarConcept/glTF-Binary/CarConcept.glb
[ -s "$D/CarConcept.LICENSE.md" ] || curl -fsSL -o "$D/CarConcept.LICENSE.md" https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/CarConcept/README.md
ls -la "$D"
