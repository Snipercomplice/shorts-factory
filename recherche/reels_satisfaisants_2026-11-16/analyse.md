# Deux Reels « satisfaisants » à 4 M vues : d'où vient l'effet, ce qui se transpose (16/11/2026)

Envoyés par h le 16/11 : R1 instagram.com/reel/Dfi3l3tSty7 (« c'est tellement satisfaisant que les gens like ») ; R2 instagram.com/reel/DeYpphuAjxY (« le fait que quelque chose est satisfaisant à entendre et voir, ça accroche » ; « quand c'est différent de tout le reste, innovant, subtil »).
Moyen : page publique `/embed/captioned/` (méthode de la mémoire `regarder-reel-instagram`), MP4 téléchargé, planches d'images, son mesuré (ffmpeg `ebur128`, attaques et spectre en numpy). Vidéos non conservées (droits) ; planches dans la copie projet `/mnt/project-files/recherche/reels_satisfaisants_2026-11-16/` (`r1_*`, `r2_*`).

## Faits (métadonnées lues ou mesures)
| | R1 « 24 beads » (polyrythme) | R2 « Nuclear Fission, Atom to Bomb 🎧 » |
|---|---|---|
| Compte | @whiskerzzz75, 4 235 abonnés | @bit_wonder, 142 381 abonnés, 185 publications |
| Publié (tiré de l'identifiant) | 10/11/2026 03:47 Bruxelles (6,6 j au relevé) | 12/10/2026 09:02 Bruxelles (35 j) |
| Vues (embed) | **4 349 895** | **4 254 913** |
| J'aime / vues | 787 450 = **181 ‰** | 497 584 = **117 ‰** |
| Commentaires / vues | 2 677 = 0,6 ‰ | 1 551 = 0,4 ‰ |
| Durée | 214 s | 44 s |
| Voix | aucune | aucune |
| Son | « every sound is a bead hitting a marimba bar, made entirely in code » | son original (🎧 dans le titre) |
| Reste du compte (6 derniers Reels, même style) | 109 à 1 433 vues, j'aime 23-85 ‰ | 2 282 à 17 375 vues (< 2 jours), j'aime 25-107 ‰ |

Nos Reels IG à H+24 et plus (n = 37, `mesures/stats_reels.csv`) : médiane **10 ‰** de j'aime par vue ; corrélation de rang j'aime/vue ↔ vues **0,01** ; partages/vue ↔ vues **0,40**.
Réserves : `video_view_count` de l'embed n'est pas le compteur « lectures » de l'appli (écart × 2,5 constaté le 14/11) ; envois, enregistrements et durée regardée invisibles de l'extérieur.

## R1 seconde par seconde
| Temps | Image | Son |
|---|---|---|
| 0-1 s | 24 perles alignées sur un sol réfléchissant ; les anneaux se lèvent en vague | premières notes |
| 0,5-3 s | « 24 rings. Each one loops a little slower. They all line up again at 3:16. » | une note par perle qui touche le sol |
| 3 s → 3:10 | Les perles tournent sur 24 demi-cercles néon, se désalignent puis se regroupent en 2, 3, 4 grappes ; caméra 3D qui tourne ; en bas à droite **« realign in 3:05 » qui décompte** | ≈ 3 attaques/s, sans silence |
| 3:16 | Les 24 retombent ensemble au départ ; « All 24, back where they started. » | accord final |
| 3:17-3:34 | extinction lente jusqu'au noir | résonance |

Son : −14,1 LUFS, plage **3,4 LU** (quasi constant), crête −4,0 dBTP. Notes présentes : C D E F G A B♭ et **aucune autre** (fa majeur, la 440) ; au-dessus de 1 kHz ≈ −30 dB (timbre doux).

## R2 seconde par seconde
| Temps | Image (pixel art) | Son (mesuré par tranches de 2 s) |
|---|---|---|
| 0-2,6 s | « NUCLEAR FISSION », un noyau vert U-235 seul au centre, un neutron arrive par la gauche et le touche à 2 s | calme, aucune attaque |
| 2,6-7 s | « URANIUM-235 CATCHES A NEUTRON », le noyau se fend en BA + KR ; « 0.1% OF MASS → ENERGY » ; d'autres noyaux apparaissent | 1-4 attaques / 2 s |
| 8-16 s | **Compteur de générations** : 4, 8, 16, 64, 512, 8 192, 524 288, 6,9×10¹⁰, 1,8×10¹⁹ splits ; « ×2 EVERY GENERATION » ; l'écran se remplit | attaques qui accélèrent 6 → 11 / 2 s, son qui s'éclaircit (centre spectral 1 100 → 2 100 Hz) |
| 17-19 s | « 80 GENERATIONS IN ABOUT 1 MICROSECOND », 6,0×10²³ ; rouge, orange puis blanc total | **quasi-silence à 18-20 s (−24 dB)** |
| 20-32 s | Désert : boule de feu, onde au sol, champignon ; « TRINITY TEST, 1945 », « 20,000+ TONS OF TNT », « THE CLOUD ROSE 12 KM » | **coup à 20 s (−13 dB)**, puis grondement grave qui décroît |
| 36-41 s | « ABOUT 1 GRAM OF MASS BECAME ENERGY » | grave |
| 42-44 s | zoom dans le nuage, puis **le noyau U-235 de la première image** | retour au calme : la fin raccorde au début (boucle) |

Son : −14,1 LUFS, plage **7,9 LU** (contraste fort), crête −0,5 dBTP.

## Ce que les deux ont en commun (décomposition)
1. **Une seule règle posée à 0 s, en image et en 3-8 mots.** R1 : « each one loops a little slower ». R2 : un neutron touche un noyau. Tout le reste en découle sous les yeux, sans voix ni explication.
2. **Un compteur visible qui promet une issue.** R1 : décompte jusqu'au réalignement (issue certaine, chemin inconnu). R2 : compteur de générations qui double (on sait que ça finit en bombe ; on regarde comment). Les autres Reels de ces comptes, même style, n'ont pas ce compteur aussi lisible ou ce sujet aussi universel.
3. **Le son est produit par l'image.** Chaque contact ou chaque fission = un son ; jamais de son sans cause visible. L'œil prédit, l'oreille confirme.
4. **Le son raconte la courbe.** R1 : consonance garantie (une seule gamme, timbre doux, niveau constant) = satisfaisant sans saturer. R2 : densité et brillance qui montent avec le compteur, **silence juste avant le coup**, grave après = tension puis libération.
5. **Retour à l'image de départ.** R1 : les 24 perles reviennent à leur place. R2 : la dernière image est le noyau de la première. La fin ferme la boucle et invite au revisionnage.
6. **Étiquettes courtes, chiffres énormes mais exacts.** R2 : 2-6 mots par carton, un chiffre par carton, sources classiques (Trinity, ≈ 1 g de masse convertie).

## Les remarques de h, vérifiées sur les chiffres
- **« Satisfaisant à voir et à entendre, ça accroche » : vrai pour les j'aime, prouvé.** Les Reels de ces deux comptes qui ne décollent pas font déjà 23-107 ‰ de j'aime, 2 à 10 fois notre médiane (10 ‰). Le satisfaisant déclenche le j'aime, qu'il y ait diffusion ou non.
- **« Différent de tout le reste, innovant, subtil » : nécessaire, pas suffisant.** Sur chaque compte, le même style « différent » (pixel art, néon en code) fait 100 à 17 000 vues sur les autres Reels. L'écart × 250 à × 3 000 vient d'ailleurs : un sujet que tout le monde connaît (la bombe, « tout revient en place ») et une promesse chiffrée affichée. Confiance moyenne : deux succès seulement.
- **Les j'aime ne suffisent pas à expliquer la diffusion.** R1 : 4 235 abonnés pour 4,35 M vues, donc presque tout le public est non abonné ; pour les non-abonnés les envois pèsent plus que les j'aime (Mosseri 01/2025, `recherche/algorithme_instagram_2026-11-16.md`). Chez nous, j'aime/vue ne prédit rien (ρ = 0,01), partages/vue un peu (ρ = 0,40) ; > 30 k vues = partages ≥ 4,8 ‰. Moteur le plus probable : le temps regardé, porté par le compteur. Envois inconnus. Ce qui changerait l'avis : connaître leurs envois ou leur durée regardée.
- **Lien avec nos courbes de rétention** (fil algorithme, 5 courbes) : nous perdons 15 à 36 points entre 3 et 12 s, surtout quand la voix commence l'explication technique ; une tension ou un fait surprenant tient à 0,8-2 points/s. R2 fait exactement l'inverse sur 3-12 s : aucune explication parlée, un compteur qui monte et un son qui accélère.
- Conclusion : ajouter du satisfaisant devrait monter nos j'aime ; rien ne prouve qu'il montera nos envois. Les envois viennent du « je ne savais pas » qu'on veut transmettre (règle 1 du règlement). Le satisfaisant est une couche de réalisation, et il peut remplacer la partie la plus coûteuse de nos Reels : l'explication parlée de 3-12 s.

## Transposable à nos Reels Canvas 2D, sans coût (propositions, aucune règle changée pendant le gel)
| # | Élément | Version chez nous | Coût | Compatible avec le règlement ? |
|---|---|---|---|---|
| T1 | Compteur visible qui promet une issue | Un compteur ou décompte à l'écran quand le mécanisme le permet (« syncs in 0:12 », « 4 000 explosions/min ») ; il porte 3-12 s à la place de la voix technique | quelques lignes Canvas | Oui : question ouverte à 0 s, info neuve toutes les 2-3 s ; à tester comme LA variable d'un Reel (style pince = base fixe, 1 variable) |
| T2 | Notes accordées au lieu de bruitages | Sons de repère (clic, contact, goutte) synthétisés en code : note courte type marimba dans la gamme de la musique (Vastness), une note par évènement visible | numpy, aucune licence | Oui ; répond à la consigne de h du 16/11 17:22. Mesure : chaque note −13 à −27 dB sous la voix, crête ≤ −1 dBTP |
| T3 | Son qui suit la courbe | Densité et brillance qui montent avec la tension, **200-500 ms de silence avant la révélation**, puis le son de la révélation | 0 | Oui |
| T4 | Son = cause visible | Aucun son sans geste à l'image, vérifié au contrôle film-canvas | 0 | Proche de « sons quand ils racontent », déjà appliqué |
| T5 | Retour à l'image de départ | Dernière image = image de 0 s, résolue ; la vidéo boucle | 0 | Oui, la fin n'est plus imposée (règlement 16/11) |
| T6 | Lueur néon | `globalCompositeOperation = 'lighter'` + `shadowBlur` sur ce qui bouge, sur fond #0E1621 | 0 | Variable de style : 1 par Reel |

Ce qui ne se transpose pas : un Reel purement satisfaisant sans info (hors niche ; l'originalité est jugée au niveau du compte) ; 214 s de durée ; la 3D de R1 (le code du dépôt dessine bien à plat, pas en perspective).

## Deux idées de sujet qui portent ces éléments (à pitcher, rien produit)
1. **Les explosions de ton moteur, comptées.** Un 4-temps 4 cylindres allume rpm × cylindres ÷ 2 fois par minute : 2 000 tr/min = 4 000 combustions/min, ≈ 67/s ; un trajet de 20 min ≈ 80 000. À 0 s : un cylindre, une étincelle, « your engine just exploded » ; compteur qui accélère avec le régime (une note par combustion, puis un bourdonnement), silence au feu rouge (start-stop ?), retour au cylindre. Calcul vérifiable dans tout manuel de moteur ; chiffres à revérifier avant le pitch (règle 5). Proche de R2 (compteur + son qui accélère), vécu par tous.
2. **Les clignotants au feu rouge qui se synchronisent puis se désynchronisent.** Chaque voiture clignote à sa propre cadence dans une fourchette réglementaire (60-120 éclairs/min selon FMVSS 108 / SAE J590, **à vérifier à la source primaire**) ; deux clignotants proches s'alignent à intervalle fixe (80 et 85 éclairs/min : toutes les 12 s). À 0 s : deux clignotants décalés + « they'll sync in 0:12 » ; chaque éclair = une note ; fin = ils s'alignent. Proche de R1. Faiblesse : peu de danger, il faut une raison d'envoyer (« now you'll notice it every time »).
Aucun des deux n'existe chez nous (recherche dans `episodes/` et `editorial/`). À mettre en concurrence au prochain pitch, selon la décision de h.
