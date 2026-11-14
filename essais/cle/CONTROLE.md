# Contrôle qualité — Reel clé mains-libres à plat (Cle_voix_v1.mp4, 27,4 s)

Faits (vérifié) :
- Premières secondes : 0 s = tableau de bord, la patte appuie sur START à 0,55 s, « KEY NOT DETECTED » orange dès 0,6 s.
- Compréhension sans son : planches 10 i/s P1, P3, P5 (appui sans effet → clé contre le bouton → anneau vert « KEY OK » → appui → READY, phares).
- Raccords : image avant/après chaque coupe (3,33 / 5,48 / 9,40 / 15,23 / 19,35) : même parking, même état du tableau (alerte → KEY OK → READY).
- Image figée : freezedetect (n = 0,001, 1,2 s) propre après correction (la fin était immobile 23,3-26,5 s : caisse qui vibre au ralenti + lente poussée).
- Sous-titres en bas (y 1500, 3 lignes à 1436 pour la phrase de partage), carton au centre vertical.
- Son : −13,9 LUFS intégré, crête −1,8 dBFS (avant AAC des exports, normalisés −14 / −1,5 par export.sh). Bruitages vs voix : clics −17 dB
  (fenêtre 0,5 s sur un clic de 0,1 s), trousseau −10, démarreur −4, ralenti −5 puis −10, musique + ambiance −15 à −19.
Non vérifié :
- L'écoute (Claude n'entend pas) ; lecture continue à vitesse réelle ; repères voix au silencedetect (pas de Whisper), décalage possible ≤ 0,2 s.
Observations : P3 (7,6-9,4 s) et P5 (15,2-17,3 s) plus statiques (seuls l'anneau et les étiquettes bougent).
