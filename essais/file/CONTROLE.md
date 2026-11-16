# Contrôle · « The other lane isn't faster » (en_ep56_nextlane) · 16/11/2026

Demande de h (16/11 14:19 UTC) : « fais un sujet qui touche à la voiture mais sans se renfermer dans les astuces/dangers, les très bonnes idées sont infinies ». Hors gel du règlement auto.
Film : `film.html` (40,7 s, 30 i/s) + `sim.js` (la simulation qui produit les chiffres) · voix `voix/voix_montee.wav` (Kore « conteur », 117 mots, pauses resserrées, **×1,12**, décalée de 0,3 s ; texte vérifié par transcription Gemini 3.6 flash : aucun mot manquant ni doublé) · son `son.py` (timeline.json) · exports `/mnt/project-files/videos/file/final/File_{Instagram,YouTube_60fps,TikTok,Snapchat}.mp4`.

## Pourquoi ce sujet (contre 2 candidats)
- **Retenu** : la file d'à côté semble toujours plus rapide. Vécu par tout conducteur, chaque semaine ; ni astuce ni danger ; la réponse contredit l'intuition, donc elle fait débattre ; source primaire chiffrée (*Nature*).
- **Écartés** : l'embouteillage fantôme (déjà très vu) ; la vraie raison des voitures grises (aucun mécanisme à montrer).

## Déroulé (temps du film)
| Temps | Image | Question ouverte |
|---|---|---|
| 0-3,5 s | gros plan sur ta voiture (« YOU ») arrêtée, feux stop ; les voitures de droite te doublent à 0,35, 1,4 et 2,3 s ; dézoom ; bandeau WHY ALWAYS THAT LANE? dès la 1re image | c'est vrai ? |
| 3,5-11,8 s | **coupe** : écran REAL TRAFFIC (la même route filmée de plus haut) + 120 conducteurs ; 70 % deviennent orange, compteur 0 → 70 % ; AVERAGE SPEED : NEXT LANE plus courte, tampon SLOWER | alors pourquoi ça semble plus rapide ? |
| 11,8-26,1 s | **coupe** : la route, panneau PASSED YOU / YOU PASSED (temps, voitures) ; bouchon : ta file tassée (BUNCHED UP), 3 voitures de droite te doublent une par une (15,0 / 16,0 / 16,9 s), chacune entourée au croisement ; fluide : ta file s'espace (SPREAD OUT), tu doubles le paquet tassé en 0,8 s (20,8 / 21,2 / 21,7 s) ; « Same number » : 3 = 3 (cadre vert) ; « way more time » : 5,5 s contre 2,7 s (cadre orange) | pourquoi on ne le remarque pas ? |
| 26,1-31,7 s | **coupe** : plan large, cône de vision orange depuis ta voiture, l'arrière assombri (BEHIND YOU: OUT OF SIGHT) ; les 3 voitures que tu doubles passent dans l'ombre (GONE) ; celles qui te doublent sortent de l'ombre et restent devant (STILL IN VIEW) | — |
| 31,7-35,8 s | **coupe** : clignotant, tu changes de file à 32,75 s (dans le trou), ta nouvelle file ralentit, celle que tu quittes démarre (flèches, THE LANE YOU LEFT, voitures entourées qui te doublent à 34,8 et 35,8 s) | — |
| 35,8-40,7 s | carton : The other lane isn't faster. / You just watch it longer. + barres relevées (3 cars · 5,5 s / 3 cars · 2,7 s) | — |

## La simulation (sim.js)
Deux files **identiques** (même champ de vitesse, même moyenne 345 px/s), décalées d'une demi-onde, comme la simulation de l'article (« two lanes of traffic with identical characteristics »). L'onde de bouchon recule (−300 px/s) ; chaque voiture suit dX/dt = v(X, t), ralentit et se tasse dans la zone lente (espacement ∝ v − C, débit conservé), accélère et s'espace dans la zone rapide. Les compteurs, chronos, croisements entourés, sons de passage et barres du carton sont **relevés** sur cette simulation (aucun chiffre tapé à la main). Sur 30 s simulées : 16 voitures te doublent, 13-14 sont doublées, l'autre file roule plus vite que toi 19,8 s contre 10,2 s (rapport ≈ 1,9). Le seul réglage : un décalage de temps par plan pour caler les phases sur la voix. Le changement de file entre dans un trou (une voiture retirée de la file de droite depuis le début), sans chevauchement (distance minimale 198 px pour une voiture de 190 px).

## Mesures
| Point | Résultat |
|---|---|
| Sonie / crête (Instagram) | −14,0 LUFS, crête −2,5 dBFS, 40,73 s |
| Bruitages vs voix (dB, `son.py`) | passage de voiture à 0 s −26 ; compteur −23 ; clignotant −26 ; tampon SLOWER −25 ; ambiance (rumeur + moteur + musique) −28 à −34 |
| Images figées > 0,5 s (freezedetect 0,003) | 4,6 s (0,67 s, l'écran de l'étude roule au pas) ; 10,5 et 11,1 s (tableau SLOWER) ; 36,2 s (carton avant « You just ») ; 37,7 s → fin (carton) : voulues, la voix continue |
| Lecture aveugle (Gemini 3 flash preview, 41 images à 1 i/s, sans sous-titres ni son ; le carton final reste lisible) | « Drivers suffer from a bias where they believe the adjacent lane is faster because the act of being passed takes longer than the act of passing » ; lisibilité 7/10 ; peu clair : la grille de conducteurs (sans texte) ; 1re image « claire mais sans accroche forte » sans le bandeau |

## Fiche 9 points (skill film-canvas)
1. **Premières secondes** — fait : à 0 s, gros plan (zoom 1,75) sur ta voiture et la voiture qui te double ; bandeau-question dès la 1re image ; premier dépassement à 0,35 s.
2. **Sans son** — lecture aveugle ci-dessus : mécanisme compris ; avis de lecture, pas oracle.
3. **Rythme** — une information neuve toutes les 1-3 s ; plus calme : l'étude avant « 70 % » (4,2-6,9 s, la grille s'allume).
4. **Raccords** — coupes motivées par la voix (« study », « so why », « you look ahead », « that's why ») ; la route et les voitures restent les mêmes d'un plan à l'autre (même simulation).
5. **Identité** — palette de la série (marine, orange, crème), berline crème « YOU », sous-titres de la série. Pas de raton en médaillon (annoncé dans le pitch, retiré : il aurait masqué la file de droite).
6. **Récompense** — la fin répond au hook (non, l'autre file n'est pas plus rapide) avec le chiffre relevé, et le « that's why » vécu (la file qu'on quitte démarre).
7. **Son** — mesuré ; **non vérifié à l'oreille** (Claude n'entend pas) : h tranche sur le moteur synthétique et le clignotant.
8. **Lecture continue** — séquences à 5-6 i/s autour de l'ouverture et du changement de file (aucun chevauchement de voitures) ; fluidité **à vérifier par h**.
9. **Accents** — A1 : « you » protagoniste (« pass you », « you look ahead », « you switch ») ; A2 : 5 maillons ; A3 : « That's why, the second you switch, the lane you left seems to take off » ; A4 : compteurs et chronos vivants ; A5 : accroche paradoxe (« always moves faster » démentie).

## Exactitude (source relue le 16/11)
- Redelmeier & Tibshirani, « Why cars in the next lane seem to go faster », *Nature* 401:35 (1999) : « a section of videotape showing a slightly slower average speed in the next lane was screened to driving students (n=120) » ; « 70% stated that the next lane was moving faster » ; « more time is generally spent being overtaken (passed) by other vehicles than is spent in overtaking them » ; « because drivers look forwards rather than backwards ». Vidéo tournée dans le vrai trafic de Toronto (U of T Magazine, ScienceDaily 30/08/1999).
- **Simplifications dites ici** : la barre NEXT LANE (−7 %) illustre « slightly slower », l'article ne donne pas l'écart ; les chronos sont ceux de la simulation (temps du film), pas de l'étude ; « they pass you slowly » décrit un dépassement étalé dans le temps (les voitures passent une par une pendant tout le bouchon) ; « the lane you left seems to take off » est la conséquence du mécanisme, pas une mesure de l'article.

## Limites connues
- 40,7 s, sans geste final (verdict au lieu d'une action).
- La grille de 120 conducteurs n'est lisible qu'avec le texte (lecture aveugle).
- Gemini en quota (429) pendant la production : découpage de la voix vérifié clip par clip en partie, le reste par nombre de mots et durée.
- 2e rendu : les voitures suivent le zoom de la caméra (gros plan à 0 s, petites dans le plan du regard) ; le 1er les dessinait à taille fixe.
