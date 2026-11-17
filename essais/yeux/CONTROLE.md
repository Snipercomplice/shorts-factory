# Contrôle · expérience hors niche « In a mirror, your eyes never move » (en_hn02_eyes) · 16/11/2026

Demande de h (16/11 12:43 UTC, carte blanche, toute niche) : « prends le sujet dont tu es sûr qu'il va intriguer, faire parler, et fais-en une vidéo ; le point principal est le sujet et le storytelling ». Hors gel du règlement auto (ne compte pas dans les 10 Reels).
Film : `film.html` (34,8 s, 30 i/s) · voix `voix/voix_montee.wav` (Kore « conteur », 105 mots, pauses resserrées, **×1,12**, décalée de 0,3 s ; texte vérifié par transcription Gemini 3.6 flash : aucun mot manquant ni doublé) · son `son.py` (timeline.json) · exports `/mnt/project-files/videos/yeux/final/Yeux_{Instagram,YouTube_60fps,TikTok,Snapchat}.mp4`.

## Pourquoi ce sujet (contre 2 candidats)
- **Retenu** : « on ne voit jamais ses yeux bouger dans un miroir ». Défi vérifiable dans la seconde par n'importe qui (miroir, puis caméra frontale), donc commentaires « j'ai essayé » ; bizarrerie vécue par tous et jamais expliquée (la trotteuse qui semble figée) ; chute = un geste qu'on fait tout de suite puis qu'on montre à un ami.
- **Écarté** : la tache aveugle testée sur l'écran (déjà vue à l'école, récompense plus petite) ; les boutons de passage piéton et d'ascenseur « placebo » (débat garanti, mais la vérité change selon la ville et l'immeuble : risque de généraliser un cas, leçon A5).

## Déroulé (temps du film)
| Temps | Image | Question ouverte |
|---|---|---|
| 0-2,4 s | le reflet de face dans le miroir (l'écran = le miroir), horloge au mur dès 0 s ; bandeau CAN YOU SEE THEM MOVE? ; les iris sautent à gauche (0,55 s), à droite (1,15 s), au centre (1,7 s) sans aucune image entre deux | ils bougent ou pas ? |
| 2,4-7,3 s | « left eye » / « right » : anneau orange sur l'œil visé, saut instantané ; « nothing in between » : positions fantômes en pointillé, « ? » ; poussée de caméra sur les yeux | pourquoi je ne vois rien entre deux ? |
| 7,3-9,8 s | **coupe** : deux bandeaux des mêmes yeux, THEY SEE · slow-mo (l'iris glisse, traînée) / YOU SEE (saut) ; NO MOVE sur « You can't » | pourquoi ? |
| 9,8-13,4 s | **coupe** : bande de film, les images partent des yeux (droite), passent la porte BRAIN, arrivent à YOU SEE (gauche) ; sur « deletes the blur », la porte s'allume et chaque image floue devient un trou | combien de fois ? |
| 13,4-15,6 s | compteur EYE JUMPS A DAY 0 → 100,000+ ; la bande accélère, les trous défilent | alors pourquoi je ne vois pas de trous ? |
| 15,6-21,1 s | arrêt sur un trou « ? » ; l'image suivante s'allume (NEXT), recule dans le trou et s'étire sur les deux cases (BACK IN TIME) | — |
| 21,1-25,0 s | **coupe** : retour au miroir en plan moyen ; le regard saute sur l'horloge, poussée ; la trotteuse reste figée 1,35 s, barres 1 (orange, plus longue) / 2 / 3 ; « feels longer · Nature, 2001 » | — |
| 25,0-32,4 s | **coupe** : vue subjective, le téléphone en main, caméra frontale ; les yeux glissent (traînée) ; ◀ PAST ; « Look left / Then right » : ◀ LEFT, RIGHT ▶ ; CAUGHT ✓, sourire | — |
| 32,4-34,8 s | carton TRY IT NOW / MIRROR · your eyes never move / FRONT CAMERA · you catch them ✓ | — |

## Mesures
| Point | Résultat |
|---|---|
| Sonie / crête (Instagram) | −14,6 LUFS, crête −3,3 dBFS, 34,77 s |
| Bruitages vs voix (dB, `son.py`) | tic-tac au miroir −32 ; sauts des yeux −31 ; projecteur −40 ; ciseaux −25 ; CAUGHT −25 ; ambiance (air + musique) −28 à −30 ; dans le plan horloge, le tic suivant le coup d'œil arrive 1,35 s après (silence voulu), musique abaissée à −56 pendant ce silence |
| Images figées > 0,5 s (freezedetect 0,003) | 5 tenues de 0,53 à 0,70 s (8,1 bandeaux entre deux balayages ; 16,7 arrêt sur le trou ; 19,0 et 20,2 image étirée ; 25,6 téléphone) : voulues, sous-titres et voix continuent |
| Coupes (export) | 7,33 (gros plan des yeux au miroir → bandeaux des mêmes yeux, même échelle) ; 9,77 (bandeau YOU SEE → bande de film d'images des mêmes yeux) ; 21,08 (bande → miroir en plan moyen, changement franc, horloge déjà vue à 0 s) ; 25,04 (horloge → téléphone en main, motivé par « your front camera ») ; 32,37 carton |
| Lecture aveugle (Gemini 3.6 flash, 35 images à 1 i/s, **sans texte ni son**) | histoire, fait et geste compris seuls (« the brain temporarily disables visual perception during rapid eye movements… thanks to camera latency, he finally catches his own eyes moving ») ; lisibilité 5/10 sur planche réduite (étiquettes de la bande trop petites) ; 1re image : « ne révèle pas tout de suite le sujet » sans texte |

## Fiche 9 points (skill film-canvas)
1. **Premières secondes** — fait : à 0,3 s le visage de face occupe ≈ 62 % de la largeur, les deux yeux ≈ 49 % ; bandeau-question dès 0,15 s ; premier saut des yeux à 0,55 s (mouvement dans la 1re seconde). Sans texte, la 1re image n'annonce pas le sujet (lecture aveugle) : l'accroche repose sur le bandeau et la voix.
2. **Sans son** — fait : lecture aveugle ci-dessus, histoire comprise ; avis de lecture, pas oracle.
3. **Rythme** — fait : une information neuve toutes les 1-3 s ; passages les plus calmes : 21,1-22,1 s (« That's why, when you glance », visage immobile avant le coup d'œil) et la tenue sur l'image étirée (19-21 s).
4. **Raccords** — fait sur l'export : les deux premières coupes gardent le même sujet à la même échelle (les yeux) ; les deux suivantes sont franches et motivées (horloge plantée depuis 0 s ; « front camera »).
5. **Identité** — un langage : aplats cartoon, carrelage marine #0E1621, orange #FF6B1A, crème ; même personnage dans le miroir, les bandeaux, la bande, le téléphone. Personnage humain neuf (pas le raton de la série : hors niche, le reflet doit pouvoir être le spectateur).
6. **Récompense** — fait : la fin répond au hook (oui, on peut voir ses yeux bouger : caméra frontale), plus d'action et d'émotion (sourire, CAUGHT ✓) que l'ouverture, centrée sur le sujet (les yeux).
7. **Son** — mesuré ci-dessus ; **non vérifié à l'oreille** (Claude n'entend pas) : h tranche sur le tic-tac synthétique, les « tk » des sauts et le cliquetis du projecteur.
8. **Lecture continue** — séquences à 10 i/s autour de l'ouverture, des coupes 1-2, du coup d'œil sur l'horloge, du téléphone et du geste ; détecteur d'image figée ; fluidité **à vérifier par h**.
9. **Accents (h 16/11)** — A1 : « your » dès 0,3 s (« your eyes never move ») puis « Your friend », « your brain », « your front camera » ; A2 : 5 maillons (bougent-ils ? → non ; pourquoi ? → le cerveau efface le flou ; combien ? → 100 000+/jour ; pourquoi pas de trous ? → l'image suivante antidatée ; peut-on les voir ? → caméra frontale) ; A3 : « That's why, when you glance at a clock, the first second lasts too long » (Yarrow 2001) ; A4 : compteur 0 → 100,000+ ; A5 : accroche paradoxe « In a mirror, your eyes never move ».

## Exactitude (sources relues le 16/11)
- Yarrow, Haggard, Heal, Brown & Rothwell, *Nature* 414:302-305 (2001) : « observers sometimes think that the second hand takes longer than normal to move » ; « subjects thought they had seen the initial digit for 1 s when their gaze had been on the target for only 880 ms » ; l'image d'après le saut est antidatée (jusqu'à ≈ 50 ms avant le début du mouvement). → « stretched back in time », « the first second lasts too long ».
- Binda & Morrone, *Annual Review of Vision Science* 4:193-213 (2018) : « saccadic eye movements that actively reposition our gaze two to three times a second » ; « the fast motion of the retinal image generated by the movement of the eyes completely escapes notice ». → « your brain deletes the blur », compteur.
- Mathôt (chercheur en sciences cognitives), cogsci.nl « Can you see while your eyes move? » : miroir à 20 cm, « You don't see your eyes moving! » ; caméra frontale « shows things with a slight delay », on voit les saccades. → miroir, caméra frontale, « a split second late ».
- Calcul affiché : 2-3 sauts/s × 16 h éveillé = 115 000-173 000 par jour → « over a hundred thousand » (borne basse ; 100 000 tient même à 2/s sur 14 h).
- **Simplifications dites ici** : « deletes the blur » résume la suppression saccadique (baisse de sensibilité + masquage), pas une coupure totale ; les sauts sont ralentis et exagérés à l'image (un vrai saut dure 20-140 ms) ; la barre « 1 » est plus longue que l'écart réel (≈ 12 %) et ne porte aucun chiffre ; « slow-mo » est écrit sur la vue de l'ami.

## Limites connues
- Plan horloge : le coup d'œil arrive à 22,1 s, la phrase « the first second lasts too long » finit à 24,8 s ; les barres se remplissent pendant « at a clock ».
- Personnage humain dessiné pour ce film (visage de face, mains simples au téléphone) : pas de recul du public sur ce style.
- Bande de film : étiquettes à 44 px, lisibles en plein écran, petites sur une vignette.
