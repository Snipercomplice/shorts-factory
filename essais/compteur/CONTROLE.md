# Contrôle qualité : Reel auto compteur, version muette (13/11)

Fichier : `videos/compteur/Compteur_muet.mp4` (fichiers du projet), 20,0 s, 1080×1920, 30 i/s, 600 images. Source `film.html`.
Rendu : 129 s. Statuts : **fait** (comment) ou **non vérifié** (pourquoi).

1. **Premières secondes** : fait. À 0,4 s, la voiture couvre toute la largeur et la tête du raton environ 22 % de la largeur ; il sourit ; l'accroche est en haut, hors du cinquième bas (`preprod/images_finales.jpg`).
2. **Sans son** : fait par lecture de la planche à 1 i/s (`videos/compteur/planche_1ips.jpg`). Chaîne lisible : essai content → 48,000 → pied sur une pédale au métal nu → arrêt, bouche ronde, yeux en haut à droite → autocollant 151,000 → les deux nombres → oreilles basses + conseil. Lecture à l'aveugle Gemini non lancée (service payant exclu depuis le 11/11).
3. **Rythme** : fait (séquences à 5 i/s de P3 et P4). P3 : le pied descend (5,8-6,2 s), appuie (6,2-6,8), se retire (7,0-7,5), la pédale reste lisible seule 0,5 s. P4 : plongée du nez et secousse de la tête (8,0-8,7), regard en l'air à 9,2. Point faible possible : P2 (compteur) et P5 (autocollant) sont des plans d'objet presque fixes de 2,2-2,4 s (reflet qui glisse, vibration, rapprochement lent) ; la voix les remplira.
4. **Raccords** : fait sur le fichier exporté, image avant / image après chaque coupe (`videos/compteur/coupes_avant_apres.png`). 3,4 (il baisse les yeux → compteur) ; 5,6 (compteur → pédale) ; 8,0 (pédale → la voiture plonge) ; 10,4 (il regarde en haut à droite → l'autocollant vu de sa place) ; 12,8 (écran partagé : il partait du noir, une image noire sur la coupe, **corrigé** : les moitiés partent à moitié ouvertes, luminosité moyenne de la 1re image 59/255) ; 16,6 (retour à la voiture arrêtée).
5. **Identité** : fait. Même voiture, même raton, même autocollant et même compteur dans tous les plans (une fonction chacun), palette Under the Hood.
6. **Récompense finale** : fait. P6 répond au hook (le détail = autocollant contre compteur) ; P7 est centré sur le raton et porte le conseil (« Check the stickers before you sign. », au centre vertical).
7. **Son** : sans objet pour cette version (muette). Voix Kore, sous-titres et son viennent ensuite.
8. **Lecture continue** : non vérifié par moi (pas de lecteur en continu ici). Détecteur d'image figée (0,6 s, seuil 0,001) : aucune. Fluidité **à vérifier par h**.

**P3 refait (h 19:51 « les plans de pédale ne peuvent pas être mieux faits ? »)** : pédalier vu bas de trois quarts (frein large + accélérateur, tapis, paroi, lumière de la vitre), usure réaliste (nervures intactes sur les bords, métal poli et rayé au centre), patte de profil avec coussinets, rapprochement sur la zone usée après l'appui ; raccords 5,6 et 8,0 revérifiés ; rendu 143 s ; aucune image figée.

**Défauts connus** : le dos de l'autocollant, vu de dehors, reste petit (indice discret, voulu).
