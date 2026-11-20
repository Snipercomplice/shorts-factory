# « Rétention forte, partage faible » : le texte de Gemini passé au crible (21/11)

Demande de h (20/11 23:46Z) : un texte généré par Gemini sur la « science du partage », à vérifier et à confronter à nos Reels.
Statut : **proposition, attend h**. Aucune règle changée.

## 1. Les références : solide, exagéré, inventé

Vérifié de mémoire des publications (confiance ≈ 85 % sur les attributions) et par recherche web pour le chiffre « 80 % ».

| Affirmation du texte | Verdict | Ce que dit la source |
|---|---|---|
| Berger & Milkman, activation > valence | **Solide, exagéré** | *Journal of Marketing Research* 2012, ≈ 7 000 articles du New York Times, liste « les plus envoyés par e-mail ». L'activation forte (émerveillement, colère, anxiété) augmente l'envoi, la tristesse le baisse. Mais le contenu positif y est AUSSI plus envoyé que le négatif, et **l'utilité pratique, l'intérêt et la surprise** sont des prédicteurs du même ordre. « L'utile calme ne se partage pas » ne sort pas de cette étude. Terrain : articles par e-mail en 2008, pas des Reels. |
| Falk, IRMf, « valeur + mentalisation » | **Solide, sur-interprété** | Scholz, Baek, Falk et al., *PNAS* 2017 ; Baek et al., *Psychological Science* 2017 : l'activité des zones de valeur, de soi et de pensée d'autrui devant des titres d'articles santé prédit leur partage réel. Corrélation, 40-80 personnes, texte et non vidéo. « Calcul en une fraction de seconde », « TPJ inactive = jamais d'envoi », « le bouton devient invisible » : ajouts de Gemini. |
| Loewenstein (trou d'information), Goffman (scène/coulisses), Dunbar, Brown & Levinson (face), Tajfel, Brewer, Homans, Hardin & Higgins, Brehm (réactance), Kahneman & Tversky (perte ≈ 2 × gain), règle pic-fin, Forer/Barnum, Lieberman (étiquetage affectif), Zahavi | **Auteurs et théories réels, application inventée** | Aucun de ces travaux ne porte sur l'envoi de vidéos. « Bouclier diplomatique », « inversion de l'effet Barnum », « boucle sociale ouverte », « devises sociales » sont des étiquettes de Gemini posées sur des théories générales. Le « signalement coûteux » est attribué à Goffman : il vient de Zahavi et Spence. La règle pic-fin décrit le souvenir d'une expérience, pas une « impulsion motrice » du pouce. L'étiquetage affectif mesure une baisse d'activité de l'amygdale, rien sur le partage. |
| « Plus de 80 % des partages se font en dark social sur Reels, TikTok, Shorts » | **Chiffre déplacé** | Le 84 % (puis 77 %, 82 % sur mobile) vient de rapports RadiumOne de 2014-2016 : liens de sites web copiés-collés dans des messageries, mesurés par un vendeur de publicité qui vendait l'outil. Aucune mesure publique ne donne ce chiffre pour les Reels. Le sens est juste : Mosseri répète depuis 2023 que l'envoi en message privé dépasse les stories, et que les « envois par portée » comptent parmi les premiers signaux de classement. |
| « Les appels au partage échouent (réactance) » | **Non établi** | La réactance existe ; son effet sur un « envoie ça » de fin de Reel n'est pas mesuré. Notre règle (aucune consigne) repose sur le jugement de h, pas sur cette preuve. |
| Matrice de diagnostic, protocole « C.O.D.E. », fenêtres 0-4 s / 60-80 % | **Inventé** | Aucune source. Heuristiques plausibles, à tester comme telles. |

## 2. Confrontation à nos chiffres

63 Reels Instagram, dernier relevé ≥ H+24, ≥ 1 000 vues (`mesures/stats_reels.csv`, calcul du 21/11).

- Partages pour 1 000 vues : médiane **0,85**, troisième quartile 1,8, maximum 16,6 (clé morte). Garage 7,9 ; pince 3,3 ; second frein 2,8 ; volant v2 1,5.
- **Le temps regardé ne dit rien du partage** : corrélation de rang entre partages ‰ et % regardé = 0,06 (n = 41). Reels regardés à ≥ 55 % : médiane 0,97 ‰ ; les autres : 1,28 ‰. La prémisse du texte (deux décisions distinctes) tient chez nous.
- **Nous ne sommes pas dans le profil « beaucoup d'enregistrements, peu de partages »** : enregistrements ≈ partages (rapport médian 0,9), les deux autour de 1 ‰. Notre ligne dans la matrice est « tout le reste faible ».
- **Les trois Reels les plus envoyés portent tous une perte évitée pour quelqu'un** (rester bloqué clé morte, mourir en chauffant au garage, pince sur la mauvaise borne), avec inversion de la croyance. C'est l'« anxiété utile » de Berger & Milkman, déjà notée DS dans le moteur à sujets.
- Tension avec la règle de h du 20/11 (« le partage vient du "c'est fou", pas de l'utilité ») : nos données disent **surprise ET conséquence pour une personne**. Boîte noire (étonnant, sans conséquence pour un proche) : 0 partage à H+3, meilleur temps regardé du jour (verdict à H+24). Buée (utile, connu, de saison) : 2,2 ‰. Confiance ≈ 60 % ; n = 3 gagnants ; huit Reels triés sur ce critère la feraient changer.
- Bruit : sous 3 000 vues, un partage vaut 0,3 à 1 ‰. Un Reel seul ne se juge pas en ‰.

## 3. Chaque levier face à nos règles

| Levier | Verdict | Raison |
|---|---|---|
| Phrase tapée sous l'envoi (test WhatsApp) | **À prendre** | Falsifiable, vaut pour toute niche (exosquelette), rien n'est dit à l'écran. |
| Destinataire froid (compris sans son en 2 s) | **Déjà couvert** | Règle des 2 secondes et assemblage. Y ajouter le point de vue de celui qui reçoit. |
| Pic d'activation, fin sèche | **Déjà couvert** | `contraste_pic.py`, porte NS (« bah oui » bloque). |
| Perte évitée pour un proche | **Déjà couvert, à ne pas perdre** | Note DS ; nos trois meilleurs ‰. |
| Déclencheur récurrent (Berger) | **À prendre, gratuit** | Buée, flocon, givre : le quotidien rappelle le Reel. Un champ au pitch. |
| Hyperspécificité du moment | Compatible | « 5 s dans le moment ». |
| « Envoie-lui les 15 dernières secondes », « à envoyer à quelqu'un qui… », « ne laisse pas tes amis… » | **Contredit h (17/11)** | Consigne d'envoi et destinataire nommé. |
| Nommer un proche à 0-4 s | **Contredit h (17/11)** | Sauf le Reel d'exception accepté le 17/11 (« your best friend… »), jamais produit. |
| Bouclier diplomatique, étiquetage affectif, tribu, dilemme équipe A / équipe B | **Hors terrain voiture** | Leviers de niches relationnelles (couple, travail). La tribu heurte la porte UNIVERSEL. À garder pour la preuve hors voiture de l'exosquelette. |

## 4. Test de pitch proposé : « la phrase sous l'envoi »

Il **remplace la note DS** (jugement libre 0-2) par trois lignes écrites au pitch, avant tout script. Rien n'en sort à l'écran ni en légende.

1. **`phrase_envoi`** : les mots (≤ 6) que le spectateur tape sous le Reel en l'envoyant. Fonction : prouver qu'un destinataire et une raison existent. Elle doit être impossible à poser sous un autre de nos Reels. « Intéressant », « bon à savoir » = pas de phrase.
2. **`famille`** : ce que la phrase fait à celui qui reçoit. `gaffe` (« fais pas ça ce soir »), `fou` (« regarde ça »), `toi` (« c'est toi ça »). Sert à mesurer, pas à noter.
3. **`recu_a_froid`** : ce que comprend celui qui ouvre le message sans le son ni le contexte, à 2 s. Fonction : l'expéditeur n'envoie que s'il sait que l'autre comprendra pourquoi.

Note : 2 = phrase propre à ce sujet et compréhensible à froid ; 1 = phrase générique ; 0 = aucune. **0 bloque.** Champ libre en plus : `rappel` (le moment de la vie qui fera repenser au Reel), non noté.

### Mesure

- **Avant de l'adopter (0 publication)** : écrire la phrase pour les 63 Reels passés, à l'aveugle des chiffres (une session qui n'a pas lu les stats), puis comparer. Le test entre si les Reels notés 2 ont une médiane de partages ‰ au moins double des autres. Sinon il n'entre pas.
- **Ensuite, sur 8 Reels** (règle A10) : partages / 1 000 vues à H+24, Reels ≥ 3 000 vues seulement, deux nombres : médiane du lot et taux groupé (somme des partages / somme des vues). Base : médiane 0,85 ‰, groupé hors les trois percées 1,4 ‰ (4,3 ‰ avec elles). Réussi : médiane ≥ 2 ‰ et au moins 3 Reels sur 8 ≥ 3 ‰. Tenir aussi le ‰ par `famille` : c'est ce qui tranche entre « c'est fou » et « fais gaffe ».
- Pronostic de ‰ écrit avant publication à côté de celui des vues.

Sources : [Berger & Milkman 2012](https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf) · [RadiumOne, 84 %](https://www.slideshare.net/slideshow/radium-one-darksocial/44253266) · [RadiumOne 2016, 77 %](https://www.thedrum.com/news/2016/06/09/77-content-being-shared-dark-social-finds-new-research) · [Mosseri, envois par portée](https://www.socialmediatoday.com/news/instagram-chief-reiterates-that-sends-are-now-a-key-focus/720531/)
