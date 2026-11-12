# Jasmin explicatif : fiche de contrôle (12/11)

Film : `Jasmin_explicatif.mp4`, 22,0 s, 1080×1920, 30 i/s, H.264 + AAC (fichiers du projet `videos/jasmin/explicatif/`).
Source : `film.html` + `commun.js` (dessin du Reel narratif) + `son.py`. Histoire et timing = animatic validé par h (GO 12/11 14:00).

| # | Point | Statut | Observation |
|---|---|---|---|
| 1 | Premières secondes | Fait (images à 0,5 et 1,3 s) | À 0,5 s le bouton occupe ≈ 25 % de la largeur au centre-gauche, l'abeille arrive à sa droite, horloge « 2 PM » et « Closed all afternoon. » lisibles ; à 1,3 s elle pousse le bouton, qui plie. La question naît (« pourquoi fermé ? ») sans réponse. |
| 2 | Sans son | Fait (planche 1 i/s) | Chaque carton suit l'image qui le prouve : 7 PM après l'éclosion, « white stays visible » pendant que les fleurs de couleur s'éteignent, « releases its scent » quand le ruban naît. P5 n'a aucun texte : le ruban qui touche les antennes et le réveil se lisent seuls. Lecture à l'aveugle non lancée. |
| 3 | Rythme | Fait (mesure) | Aucune image figée. Secondes 8-10 mesurées « presque immobiles » : extinction lente des couleurs pendant la lecture du carton, voulue ; à juger par h. P4 n'est plus statique (la caméra suit le ruban). |
| 4 | Raccords | Fait (fichier exporté, `Jasmin_explicatif_coupes_avant_apres.png`) | 13,2 s : le ruban sort à droite → il entre à gauche, sens du vent conservé. 17,4 s : le papillon vole vers la gauche → il entre par la droite sur la fleur (ellipse du trajet restant). Sauts ×31 et ×34 = coupes franches voulues. Sauts ×8 à 15,7 et 16,4 s = battements d'ailes à 7 Hz, pas la caméra (vérifié sur une séquence à 30 i/s). |
| 5 | Identité | Fait | Même jasmin (`hero()`), même papillon, même ciel `nuit.js`, même grain que le Reel narratif ; schémas en trait ivoire unique (horloge, jauge, trace du vol). L'abeille est nouvelle, dessinée dans le même langage (dégradés, contour brun, ombre portée). |
| 6 | Récompense finale | Fait (mesure à 21 s) | Le papillon boit, la trompe dans la gorge de la fleur ; quatre boutons du buisson s'ouvrent. Zone du jasmin 223/255 contre 176 pour la lune : le jasmin est le point le plus clair. La mesure ne prouve pas où va le regard. |
| 7 | Son | Fait (mesure), oreille de h à venir | Ambiance du Reel narratif (vent, brise qui « porte » le parfum à 10,6 et 13,9 s, grillons à la tombée de la nuit), abeille en bourdon doux synthétisé, ailes du papillon, souffles d'éclosion, musique « Possible Dreams » (Mixkit 599, déjà retenue par h) sous l'ambiance, ouverture calée sur l'éclosion (5 s). −13,9 LUFS intégrés, crête −2,4 dBFS après AAC. Aucun bruitage de dessin animé. |
| 8 | Lecture continue | Non vérifié | Contrôlé par planches, séquences à 30 i/s autour de P5 et mesures ; la fluidité en lecture réelle reste à vérifier par h. |

## Faits à l'écran (voir PREPRODUCTION.md § 2)
« Opens at 7 PM », « Each flower opens for one night only » : Yu 2017, Sanchez 2010. « Then it releases its scent » : Bera 2017.
« In the dark, white stays visible » : Borges 2018 (général). Le papillon qui boit : hypothèse plausible, jamais nommé pollinisateur.

## Limites connues
- Le papillon est le personnage « mignon » du Reel narratif (joues roses, sourire) : cohérent avec l'univers, moins sérieux qu'un explicatif sobre.
- Mi-éclosion (≈ 5,4 s), deux grands pétales s'étalent à l'horizontale : c'est le modèle validé du narratif, vu de plus près.
- Le lit de fleurs de couleur est dessiné simplement (rose, marguerite, cosmos) : il sert à disparaître.

## Mesures studio
Production ≈ 120-160 k tokens (estimé, pas de compteur), 2 rendus complets (12 min chacun), 0 aller-retour avec h depuis le GO.
Défauts trouvés et corrigés avant livraison : contact abeille-bouton, horloge peu lisible sur ciel clair, lit de fleurs trop petit en plan large, ruban d'abord brûlé puis trop discret, papillon sans perchoir, trompe hors de la fleur (repère écran au lieu du monde), P4 statique, caméra saccadée en P5, ruban devant le papillon.

## Version parlée (12/11, demande de h 18:28)
Film : `Jasmin_explicatif_voix.mp4`, 26,8 s, même image et même histoire, temps recalé sur la voix (table WARP de `film.html`).
- Voix : Kore, profil « nature », 7 phrases (53 mots, `voix/script.json`) ; prise brute 29,2 s, pauses ramenées à 0,45 s et tempo +8 % (`voix/caler.py`) → 25,5 s, contrôle `reparer_voix.py` propre. Mêmes faits que les cartons ; « moth » jamais dit pollinisateur.
- Calage : chaque temps démarre sur sa phrase (éclosion sur « it opens » à 7,25 s, coupes à 17,85 et 22,15 s entre deux phrases). Les cartons suivent la voix. Avant l'abeille, 1,2 s de bouton seul pendant « All afternoon… ».
- Mesures : −14,7 LUFS, crête −2,1 dBFS ; ambiance et musique baissées de 9 dB pendant que la voix parle. Coupes ×25 et ×33 (voulues), aucun saut hors coupes, aucune image figée. Secondes presque immobiles 0-1 s (bouton seul) et 12-14 s (couleurs qui s'éteignent, caméra qui s'approche lentement, ajoutée pour cette version).
- Non vérifié : naturel de la voix, équilibre voix / musique (oreille de h). Les battements d'ailes sont 1 à 1,2 × plus lents qu'en muet (temps étiré), non visibles à la mesure.
