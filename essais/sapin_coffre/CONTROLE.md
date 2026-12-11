# Contrôle · « le sapin et le coffre ouvert » (en_ep146_treetrunk) · v2 du 11/12/2026

Fil fabricant : Produire trois Reels faits main captivants

Fait main (h 10/12 19:04 : trois Reels faits main, un seul filtre : le récit, le dessin, la voix et les sons servent ensemble ce sujet ; les règles R01-R29 ne sont plus que des alertes). Film 1 sur 3, montré à h avant toute sortie. Aucun feu vert de sortie donné à ce jour.

Historique : v1 (`film.html`, dix plans) jugée par h le 10/12 19:52 « on comprend rien à l'image au début, et le schéma est pas clair, tu vois c'est brouillon ». Image clé refaite (`cle.html`) : v2 « c'est mieux, mais pas encore au niveau » (21:42), v3 « ok bien, on s'améliore, maintenant, le script » (22:19). Script v2 refusé (22:23 : groupes nominaux seuls = IA), script v3 « ok c'est bien! » (23:09).

- Film : `film.html` (32,3 s, 30 i/s, 1080×1920), **un seul décor** (l'arrière de la familiale rouge de profil, à l'heure bleue) et trois coupes seulement. La caméra : arrière et fumée qui rentre dès la première seconde → vitre du conducteur (patte à la tempe, notes de l'autoradio) → l'enfant qui chante puis se tait → le pot, la boucle de fumée, l'ouverture du coffre → la fumée s'efface sur « you can't smell » → notice Mazda posée sur le décor assombri, phrase surlignée → l'arrêt, la vitre descend, l'enfant se réveille → l'an prochain, le sapin sanglé sur le toit, hayon fermé. Luma moyenne 83, aucune image sous 40 (v1 : 61 et 17 images sombres sur 70).
- Script : v3, 85 mots, aucune phrase sans verbe (`tools/style_script.py` : 0 % de fragments, hors repère de longueur 65-80, alerte assumée : un récit parlé coûte plus de mots).
- Voix : Kore, prise A du 11/12 (35,5 s brute), remontée à 32,3 s par `voix/montage.py A`, sans accélération. Un silence doublé après « You know the one. » ramené de 1,28 à 0,65 s.
- Son : `son.py`, enregistrements Mixkit seulement (`episodes/en_ep146_treetrunk/sons.json`), aucun son de synthèse. La chanson de Noël de l'autoradio (Mixkit musique 93) court sous tout le trajet : alerte R12 (musique hors de l'ouverture) assumée, c'est un son de la scène et le sujet d'une phrase. -14,2 LUFS, crête vraie -2,9 dBTP. `tools/ecoute_mix.py` : 0 bloquant, 0 point à revoir ; fond à -15,7 dB sous la voix quand elle parle.
- Sources (lues le 10/12, Mazda3 le 11/12) : Mazda3 2023 (à l'image), Honda « Carbon Monoxide Gas », Kia K4 2026 (citations dans `script.json`). Les notices se contredisent sur les vitres (Honda : ouvertes, Kia/Hyundai : fermées) : le film n'en parle pas. Le geste commun (air extérieur, ventilation à fond) ira dans la légende.
- Aperçu : `/mnt/project-files/videos/sapin_coffre/Sapin_coffre_v2.mp4` (SHA-256 3665239b76f6…, multiplexage simple, pas `tools/export.sh`).

Procédés : geste du quotidien qui rate au « je » dès la première phrase ; ironie dramatique (l'image montre la fumée entrer pendant que le narrateur accuse la chanson) ; un seul décor, mécanisme montré dans la scène ; source à l'écran ; fin en retour d'image (le même trajet, le sapin sur le toit).

## Limites connues
- Aucun juge séparé n'a vu ce film (mode fait main) : le seul avis qui compte ici est celui de h.
- « Turns out a moving car pulls its own exhaust back into an open trunk » : conforme aux notices (Mazda3 : « An open liftgate/trunk lid in a moving vehicle will cause exhaust gas to be drawn into the cabin ») ; la forme exacte de la boucle de fumée à l'image est une illustration.
- Juge séparé (fil « Juger le texte et la planche des phares ternis », 11/12 13:07) : un défaut grave, la notice à l'image était celle de la MX-5, roadster à deux places, pour une familiale à hayon. Corrigé le 11/12 : notice Mazda3 2023, « Do not drive with the liftgate/trunk lid open », phrase vérifiée sur mazdausa.com. Cinq défauts mineurs laissés (fiche presque figée 3 s, « My dad » sans père annoncé, 1 s de silence après « never quiet », « Next year, » peu visible, l'intoxication racontée comme issue normale).
- Dans le film l'enfant se réveille à l'air froid, vitre baissée, voiture arrêtée : c'est le récit, pas une consigne (les notices divergent sur les vitres en roulant).
- Claude n'entend pas le mix ni la chanson choisie : l'oreille de h juge la voix et les sons.
