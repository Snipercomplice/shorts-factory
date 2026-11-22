# Pitch v2 : le levier bloqué sur P (22/11, premier Reel aux deux filtres du 22/11 soir)

Reprend le pitch du 21/11 (`2026-11-21_levier_bloque.md`, resté sans réponse) et le passe aux deux filtres ajoutés par h le 22/11 au soir. h dit oui ou non ici, avant toute voix et tout film.

## Pourquoi ce sujet (les deux filtres)
1. **Geste visible.** Tout le sujet tient dans des mains et des objets : la main tire sur le levier qui ne part pas ; la pointe de la clé ouvre un petit cache à côté du P ; la clé enfoncée, le levier descend sur N. Aucun mécanisme caché à dessiner. Changement par rapport au 21/11 : l'étape 4 « on entre dans la console » (le verrou électrique en coupe) est SUPPRIMÉE ; la preuve est le geste lui-même.
2. **Compréhension à l'aveugle.** Les 3 images clés (`essais/levier_bloque/img/cle1_ouverture.png`, `cle2_cache.png`, `cle3_neutre.png`, source `essais/levier_bloque/cles.html`) ont été décrites par Gemini sans aucun contexte, réduites à la taille d'un téléphone (`tools/lisibilite_aveugle.py`), puis comparées à l'intention par un second appel qui ne voit pas l'image. Résultat final : ouverture comprise 4 fois sur 4 (« une femme en colère essaie de passer la vitesse, une dépanneuse attend, parking souterrain ») ; image 2 comprise 2 sur 2 (« une clé insérée dans une fente de déverrouillage près du levier ») ; image 3 comprise 2 sur 2 (« une main tient la clé pendant que l'autre passe le levier au neutre »). Verdict : `essais/levier_bloque/aveugle.json`.
   Ce qui a échoué en route (et a été refait) : la vue subjective avec les mains seules (« il met en P », jamais « bloqué ») → ouverture refaite sur son visage depuis le siège passager ; le parking lu comme une route → poutres basses, numéro de niveau, voitures garées ; ses mains lues « menottées » → mains séparées ; la clé lue comme un tournevis → tête à boutons visible.

## Étape 1, le sujet
**« Ta voiture a une fente cachée à côté du P : c'est elle qui débloque le levier quand la batterie est morte. »**
- Ce que fait la voiture : un verrou électrique tient le levier sur P tant que contact et pédale de frein ne le libèrent pas. Batterie à plat, il reste fermé : impossible de passer au point mort, donc de pousser ou de remorquer.
- Enjeu : panne sur place, dépanneuse qui attend.
- Sources lues le 21/11 : manuel Honda « Shift Lever Does Not Move » ; manuel Mazda MX-30 2023 (shift-lock). À relire en production avec deux autres marques (Toyota « shift lock override », Ford ou GM), et dire à l'image que l'emplacement varie.
- Limite : boîtes automatiques à levier ; sélecteurs rotatifs et à boutons exclus.
- Test « je montrerais mon téléphone pour ça ? » : oui à 55 % (Claude). Ce qui ferait baisser : h ou le public le connaissent déjà (commentaires « tout le monde sait ça »).

## Étape 2, le moment
Parking souterrain, batterie à plat, la dépanneuse est arrivée, le dépanneur tient son crochet. Vue du siège passager : elle tire sur le levier de tout son poids, dents serrées, il tremble et ne part pas.
Image d'ouverture : `/mnt/project-files/pitchs/levier_v2/ouverture.png`. Les trois images : `/mnt/project-files/pitchs/levier_v2/trois_images_cles.jpg`.

## Première phrase
« My battery died in a parking garage. The tow truck came. And my shifter wouldn't leave park. »

## Suite prévue si h dit oui (sans retour vers h avant le film)
3. Croyance : « I thought it was jammed. I pulled harder. »
4. Preuve par le geste : le dépanneur montre le petit cache à côté du P ; la pointe de la clé le fait sauter (gros plan, image 2).
5. Geste : clé enfoncée, pied sur le frein, le levier descend sur N (image 3) ; la voiture roule vers la dépanneuse. Coupe.
6. Peau : ce parking, le gyrophare comme seule lumière chaude, orange sur la fente seulement.
Série : WHAT YOUR CAR HIDES #1 (logo PR #572), voix Kore avec liaisons parlées, R01-R24 au verrou, comparaison à 2-3 gagnants avant montage.

## Pronostic calibré (mes pronostics étaient 3 à 4 fois trop hauts)
Vues IG à H+24 : médiane attendue ≈ 4 000 (la médiane du compte après la pince est 3 700) ; P(> 10 k) = 20 %. Le geste « ça débloque » est du même ressort que le volant v2 (77,7 k), mais le sujet est plus connu.
