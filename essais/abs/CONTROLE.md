# Contrôle · la pédale de frein qui grogne (ABS) (en_ep90_abspedal) · 20/11/2026

Export contrôlé : `/mnt/project-files/videos/abs/ABS_Instagram.mp4` (1080×1920, 30 i/s, 30,1 s). Forme de la buée
(en_ep87) avec DEUX changements : deux relances (idée de h 20/11 17:25Z, carte « Oui, sur l'ABS » 17:27Z) et une personne
(h 17:32Z, lu par Claude comme « un personnage » : celui qui freine est le petit frère de la narratrice). **État au 20/11
19:05 Bruxelles : h doute du personnage (17:58Z) puis du sujet (18:01Z « les gens connaissent aussi l'ABS ») ; carte posée
(garder pour tester les relances / mettre de côté / refaire l'ouverture). Rien n'est programmé.**
Chaîne : `episodes/en_ep90_abspedal/script.json` → voix (2 requêtes Gemini TTS, Kore ; la 1re, à la première personne,
est gardée hors dépôt) → `voix/montage.py` (Gemini a lu les notes à voix haute à partir de la réplique 5 : répliques 1-4
au début du fichier, 5-8 dans la reprise ; 1re phrase à tempo 1,10, le reste 1,03) → `reperes.js` → `film.html`
(rendu_html.mjs, timeline.json) → `son.py` → `tools/export.sh`.
Couverture : `episodes/en_ep90_abspedal/images/couverture.jpg` (« BRAKE PEDAL / GROWLS? », image muette à 3,3 s).

## Voix
- 81 mots (buée 75), voix 29,0 s (buée 28,8), film 30,1 s (buée 29,8).
- Kore a lu le script mot pour mot dans les segments retenus (faster-whisper small.en, vérifié par `montage.py`).
- **Porte des 2 s (moteur à scripts) : ÉCHEC sur le texte** (« compris à ~2,17 s », minutage estimé) : les trois mots
  « My little brother » repoussent « on ice ». Sur l'audio monté, « braked hard on ice » finit à 1,9 s (spectateur.py).
  À 0,3 s l'image montre déjà le pied qui écrase la pédale et les feux devant.
- Relance 1 : « And the car stopped slowing down » à 5,5 s. Relance 2 : « That growl was the car itself » à 7,3 s.
- Fins mesurées : « slides. », « firmly down. », « working. » montent ou restent plates. Mesure seulement.

## Contrôle d'assemblage (h 20/11 13:31Z, 3e Reel de la série de 8 s'il sort)
1. **À 0,3 s, à la place du spectateur** : vue du siège, le pied en basket écrase la pédale qui tremble (traits de
   tremblement), le compteur chiffré descend, les feux de détresse de la voiture arrêtée grossissent dans le pare-brise.
   Pied dans le geste, problème en cours, décision ouverte (lâcher ou tenir). **Limite** : le pédalier est vu à travers le
   volant (vue comprimée, pas une vraie perspective) et le sous-titre passe sur la chaussure dans le plan large.
2. **Une scène, pas des couches** : 2 décors (habitacle ; vue de dessus de la voiture, roues et bloc ABS en écorché).
   Au plus 2 éléments de texte à la fois, sous-titre compris : sous-titre + « ABS » sur le bloc ; sous-titre + étiquette
   du manuel ; sous-titre + carton. Le compteur (« 72 km/h ») est l'objet, pas un calque. Aucun plan hors de la situation
   avant 5 s (la vue de dessus arrive à 7,1 s).
3. **Balayage H+1 ≤ 24 %** et **audition ≥ 1 000 comptes à H+3** : à lire après une sortie.

## Six questions (film-canvas, point 10)
1. **Sans le son, à 2 s** : un pied sur une pédale qui tremble, une voiture arrêtée devant, un compteur qui descend.
2. **Destinataire, sans consigne** : aucun envoi dit. h (18:01Z) juge le sujet connu : rien dans le film ne fait dire
   « regarde ça, c'est fou ». Point faible assumé, voir « Non vérifié ».
3. **Questions en chaîne** :
   | s | phrase | question ouverte | à l'image |
   |---|---|---|---|
   | 0-1,9 | My little brother braked hard on ice. | il s'arrête à temps ? | pied qui écrase, feux devant, 72 km/h qui descend |
   | 2,4-4,0 | The pedal growled like it broke. | qu'est-ce qui a cassé ? | gros plan du pédalier, la pédale tremble |
   | 4,5-6,9 | So he let go. And the car stopped slowing down. | pourquoi ? (relance 1) | le pied se lève ; le compteur se fige à 49, les feux grossissent |
   | 7,3-10,9 | That growl was the car itself, rapidly pumping the brakes for him. | pourquoi ferait-elle ça ? (relance 2) | plongée blanche, vue de dessus : le bloc ABS envoie des à-coups, les plaquettes mordent et relâchent |
   | 11,2-11,9 | Why would it do that? | (dite) | anneau en pointillés : étrier, pneu, glace |
   | 12,3-17,1 | Because a locked wheel just slides. A turning wheel can still steer. | et le pied, alors ? | roues bloquées : trajectoire orange droit dans la voiture arrêtée ; roues qui tournent : trajectoire blanche qui contourne |
   | 18,0-21,9 | Honda's manual says don't pump the pedal. Hold it firmly down. | ça suffit ? | pédalier, étiquette ; deux petits coups, puis le pied tient, la pédale tremble |
   | 22,3-24,9 | Press hard, keep pressing, and steer around. | il passe ? | la main tourne le volant, la voiture arrêtée file à droite, le compteur tombe |
   | 25,5-28,9 | The pedal wasn't broken. It was working. Nobody had told him. | (résolue) | route libre, 0 km/h ; carton |
   Plus long passage sans question nouvelle : moins de 5 s. Réponse dite à 12,3 s, après la question.
4. **Couleur** : orange seulement sur les mots clés, les plaquettes qui mordent, les roues bloquées et leur trajectoire.
5. **Changement d'état** (fenêtres de 5 s) : 0-5 le pied **écrase**, la pédale **tremble**, le pied **lâche** ; 5-10 le
   compteur **se fige**, la vue **blanchit**, les plaquettes **mordent** ; 10-15 l'anneau **hésite**, les roues **se
   bloquent**, la voiture **glisse** ; 15-20 la trajectoire **contourne**, deux **petits coups** ; 20-25 le pied **tient**,
   le volant **tourne**, la voiture **passe** ; 25-30 **arrêt**, le carton **tombe**.
6. **Ce qui arrête le pouce entre 0 et 1,5 s** : des feux rouges qui clignotent devant et une basket qui écrase une
   pédale. **Faiblesse mesurée** : image sombre à 0 s (luminance 30, buée 61), objet à 14 % de l'image (buée 38 %).

## Image et raccords
- Planches (`spectateur/planche_0-3s.jpg`, `planche_film.jpg`) relues : 2 coupes franches (7,1 et 17,8 s).
- Pic (`contraste_pic.py` à C, la plongée) : luminance ×5,75, mouvement ×16,6 sur la médiane : 0 point.
- La vue de dessus est un **schéma de principe** : emplacement du bloc ABS, taille des roues, distances.
- Le compteur est en km/h, sans conversion.

## Son (`ecoute_mix.py` sur l'export)
- 0 bloquant, 3 à revoir : le coup de frein à 0,05 s est grave (57 % sous 300 Hz, faible au téléphone, contraste
  +6,2 dB) ; à 4 s le fond est à 2 dB de la voix (voulu : le grognement seul dans la respiration avant « So he let go »).
- Fond sous la voix : −12,3 dB (le grognement compte dans le fond ; la musique seule est à −20,2 dB).
- **Le grognement de l'ABS n'est pas un enregistrement d'ABS** : la banque n'en a pas. Il est reconstruit à partir de
  vrais enregistrements Mixkit (choc de bois 2182 + verrou 2857 répétés 14 fois par seconde sur un roulement grave 1621).

## Faits et droits (bloquants)
- Relus à la source le 20/11 : Honda (« the system rapidly pumps the brakes to prevent wheel lockup and help you
  maintain steering control », « Do not pump the brake pedal, rather continue to hold it firmly down », vibrations
  normales) ; Ram 2022 (« Pumping makes the stopping distance longer ») ; Mazda USA (« a rapid pulsing through the brake
  pedal, as though the pedal is pushing back », « a grinding, buzzing, or groaning noise »,
  https://www.mazdausa.com/resource-center/what-is-abs) ; Bosch (« up to 40 times a second ABS reduces brake pressure
  then increases it again », https://bosch-mobility.com/en/solutions/driving-safety/antilock-braking-system/ ; chiffre
  vérifié, non utilisé dans le film).
- Sons Mixkit (licence Sound Effects Free, sans attribution) ; voix Gemini TTS ; dessin maison.

## Non vérifié
- Fluidité perçue, justesse de la voix, vraisemblance du grognement : à l'oreille de h.
- Le partage : h (17:58Z-18:01Z) tient que l'envoi vient du « regarde ça, c'est fou » et que l'ABS est connu. Le film ne
  peut donc servir qu'à tester les relances (critère écrit avant : temps moyen regardé ≥ 19 s ; buée 16,1 s).
- Légende : format habituel (résumé du Reel). Le nouveau format (question, source, mots de recherche) attend h.
