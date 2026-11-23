# Prompt de production : un Reel avec les leviers de la recherche du 23/11

Demande de h (23/11 14:43 Bruxelles) : « fais un prompt avec les 4, voir si tout colle, sauf le 4e où tu peux le faire si tu en ressens le besoin ».
Source : `recherche/2026-11-23_manques_voix_humour_recit.md`. Ce prompt s'ajoute à la recette (`editorial/recette.md`, six étapes) et au skill `film-canvas` ; il ne remplace aucune étape ni aucune obligation (R01-R25, verrou, relecteur séparé, pitch accepté par h).

## Le prompt (à coller au fil qui produit le prochain Reel)

> Produis le prochain Reel avec la recette en six étapes et le skill film-canvas, plus quatre leviers. Chacun a son test ; un levier qui rate son test se retire, il ne se force pas.
>
> **1. Pari, puis correction immédiate (étapes 3 et 4).** Le film pose au spectateur une question fermée par l'image : trouver un objet, choisir A ou B, ou deviner ce qui va se passer. La réponse évidente doit être fausse. Fenêtre de 2 à 3 s (compte à rebours visible ou silence tenu), l'élément utile reste à l'écran pendant ce temps, puis la réponse arrive dans la seconde qui suit, montrée par l'objet (pas dite d'abord). La voix peut demander de juger (« Find it. », « Which one? », « Would you spot it? ») ; jamais d'ordre au spectateur (« you need », « you should ») ni de demande d'action (comment, tag, send, share, pause), jamais de pourcentage non sourcé.
> *Test au pitch :* 3 personnes sur 5 au moins (relecteurs neufs, h compris) parient faux sur l'image seule. Sinon, changer de question.
>
> **2. Voix : style court (étape 6).** Dans `script.json`, mettre `"style": ""` (ou une ligne courte, ex. `"casual, amused"`) et ne plus écrire de `"direction"` ni de bloc AUDIO PROFILE : `tools/voix_gemini.py` passe alors par l'API Interactions. L'émotion s'écrit dans les mots : contractions, phrases parlées, au plus une hésitation (jamais dans la phrase d'un chiffre), au plus deux balises en chevrons (`<short pause>` avant la chute, `<breath>`), un mot en MAJUSCULES pour l'accent. Pas d'`atempo` hors 0,95-1,05 : le débit se demande dans le style (« speaking rapidly »).
> Voix : **`"style": ""`, Kore ou Callirrhoe** (test à l'aveugle du 23/11, h 15:10 « la E je pense… ou la A » : ses deux choix sont les deux prises en style vide, Kore (E) et Callirrhoe (A) ; écartés : le prompt actuel, le style d'une ligne et Sulafat ; `/mnt/project-files/voix/test_prompt_2026-11-23/`). Sur le script du prochain Reel, générer une prise de chaque (`VOIX_NOM=Callirrhoe` pour la seconde) et h départage ; une ligne de style seulement si une prise le demande.
> *Test :* Whisper ≥ 97 % des mots (`tools/qa_voice.py` + transcription), débit 2,7-3,2 mots/s, aucune balise lue comme un mot ; l'oreille de h tranche.
>
> **3. L'orange suit la cause (étapes 4 et 6).** Pendant le pari, l'orange ne désigne PAS la réponse (il la donnerait) : il marque au plus la zone où chercher. Après la révélation, l'orange avance le long de la chaîne cause → effet en au moins deux étapes (ex. bouton → fil → rétroviseur → glace qui fond du centre). Un seul mouvement principal pendant chaque phrase clé ; le reste immobile.
> *Test muet :* sur le plan du mécanisme sans son ni texte, 2 relecteurs sur 3 disent « A fait bouger B ».
>
> **4. Humour, seulement s'il est déjà dans l'histoire (étapes 2 et 6).** Une seule fois, après le fait étonnant : l'image contredit calmement ce que dit la narratrice (elle dit « fine », l'image montre le contraire), `<short pause>` avant, puis 0,6 à 1 s de plan muet de réaction. La source et le fait restent dits sérieusement. Ni second personnage, ni papa, ni chiffre exagéré.
> *Test :* si on retire la blague, une information disparaît. Sinon, on la retire.
>
> Dans CONTROLE.md, une ligne par levier : tenu / retiré, avec le résultat de son test. Hypothèse écrite avant publication : partages ‰ ≥ 1,5 × la médiane du compte (1,03 ‰ au 23/11 sur 71 Reels relevés à H+24), soit ≥ 1,5 ‰.

## Est-ce que tout colle ? (vérification du 23/11)

| Couple | Risque | Réglage dans le prompt |
|---|---|---|
| Pari × orange | l'orange posé sur l'objet clé donne la réponse pendant le compte à rebours | orange interdit sur la réponse pendant le pari ; il circule seulement après |
| Pari × humour | une blague avant la réponse tue la tension, une blague à la place du fait remplace la surprise | blague placée après la révélation, une seule fois, et elle porte une information |
| Pari × voix | sans Director's Notes, plus de consigne « temps avant Find it » | `<short pause>` écrit dans le texte et silence du compte à rebours posé au montage (comme `montage.py` du rétro) |
| Humour × voix | une voix de synthèse rate le timing comique | la chute est dans l'image ; la voix n'a qu'à rester neutre, `<short pause>` avant |
| Orange × humour | deux choses bougent en même temps | le plan de réaction est muet et immobile, l'orange s'arrête pendant ce temps |
| Recette × leviers | ajouter des couches (le défaut du 20/11) | chaque levier vit dans une étape existante (3-4, 4-6, 2-6) et se retire s'il rate son test |

**Ce qui ne colle pas et qu'on accepte** : mettre trois ou quatre changements dans le même Reel empêche de dire lequel a joué. La voix se juge à part, à l'oreille de h, avant le film ; le pari était déjà dans le passager et le rétro. La seule mesure confondue est donc orange + humour.

**Pourquoi le 4e est gardé, en version légère** : la recherche ne récompense que l'humour qui porte le fait, et « Dad says » (humour à côté du fait) a fait 0 partage. Gardé parce qu'il ne coûte rien quand l'histoire le contient déjà ; retiré au premier doute.

## Vérification sur un Reel connu : le rétro dégivrage (en_ep101)
- Pari : « My car had a button for this the whole time. Find it. » + 2,4 s de silence : tenu. Test « 3 sur 5 parient faux » : jamais fait (on aurait pu vérifier que la plupart cherchent le bouton des rétros).
- Orange : il aurait dû voyager bouton → fil dans la portière → résistance derrière le miroir → glace qui fond du centre, au lieu de rester sur le bouton.
- Humour : l'histoire le contient déjà, la carte de crédit qui gratte par −10 °C ; il manquait la contradiction calme (« Totally fine. » sur la main qui gèle), après le fait.
- Voix : prise B du test (prompt actuel) contre style vide, à juger par h.
Les quatre leviers trouvent leur place dans 34 s sans rien retirer à la recette.
