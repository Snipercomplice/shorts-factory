# Contrôle qualité — Reel « la pédale coincée » (Pedale_voix_v1_Instagram.mp4, 29,8 s)

Faits (vérifié) :
- Voix : transcription Whisper small.en du corps (26,1 s) et de la phrase de partage identiques au script ; repères des sous-titres pris sur ces
  horodatages + silencedetect ; prise d'envoi en deux phrases, 2e gardée.
- Hook : à 0,00 s texte « STUCK PEDAL. NOW WHAT? » (4 mots, y 120-350, hors zone d'interface), compteur de vitesse ≈ 60 % de la largeur, aiguille qui
  monte 62 → 78 mph ; moteur réel (1553) à l'échantillon 0 (ambiance −9,9 dB de la voix sur 0-0,3 s).
- Relances : écart maximal entre deux événements visuels ≈ 2,0 s (23,85 « SPEED ▼ » → 25,9 coupe, l'aiguille de vitesse descend pendant tout l'écart).
- Solution à 20,30 s (« Shift into neutral ») sur 29,8 s = 68 % (cible 70 %, ✘ léger) ; partage « Now send this… » à 26,10 s, 0,22 s après la fin
  de la réponse (25,88 s).
- Compréhension sans son (planches 2,5-5 i/s du fichier exporté) : pied qui se lève et pédale qui reste au fond + « STUCK » ; patte qui tape le
  bouton, « STILL RUNNING » ; anneau de maintien, image froide « IF YOU HOLD IT… », témoins, volant « HEAVY » ; jauge BRAKE ASSIST qui perd un cran
  par coup de pédale, « EMPTY » ; camion qui se rapproche ; raton crispé ; levier D → N, « NEUTRAL » ; compte-tours dans le rouge puis vitesse ▼ ;
  berline qui décroche, bande d'arrêt, feux de détresse, carton.
- Raccords : A, C, D, E, I = la même carte de tableau de bord, même lumière (balayage de lampadaire calculé sur la distance parcourue) ; G2 → H par la
  manche à carreaux qui sort en bas à droite et entre par le haut à gauche ; B et F = même pédalier.
- Conséquence imaginée (moteur coupé, 10,55-13,9 s) marquée par une teinte froide désaturée + « IF YOU HOLD IT… » : sans cela, le moteur qui « meurt »
  puis hurle au point mort serait une contradiction visible.
- Défauts trouvés et corrigés avant livraison : bouton coupé au bord du cadre (recadré) ; pédalier de profil illisible (refait vu d'en haut, depuis le
  siège) ; repli du tapis invisible (éclairci) ; lettres P R N D cachées par le pommeau (décalées) ; berline coupée sur la bande d'arrêt (caméra qui suit) ;
  volant trop sombre ; voix v1 avec la solution à 64 % (réécrite).
- Image figée : freezedetect (n = 0,001, 1,2 s) : aucune.
- Sous-titres en bas (y 1500), carton au centre vertical (700-1100).
- Son : −13,8 LUFS, crête −2,4 dBFS (Instagram). Bruitages vs voix : tap −18, freins −21, N + rupteur −20 (ambiance −7), détresse −23 ;
  ambiance + musique −10 à −17.
Non vérifié :
- L'écoute (Claude n'entend pas) : en particulier si le moteur rééchantillonné (Mixkit 1553) sonne comme une voiture et si le rupteur (2723, moto
  étouffée) ne sonne pas « moto » ; lecture continue à vitesse réelle ; lecture à l'aveugle Gemini non lancée (quota).
Limites observées : la voix est générée par gemini-2.5-flash-preview-tts (même voix Kore, timbre possiblement un peu différent des autres Reels) ;
la basket vue de dessus est simple ; le volant et le visage sont sombres sur téléphone ; « BRAKE STEADY » n'est pas dit par la voix (carton et légende).
