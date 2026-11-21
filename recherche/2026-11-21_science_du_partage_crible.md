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

---

## 5. Relecture constructive (h 20/11 23:54Z : « lis concrètement sans réfuter »)

Remarque de h : les mécanismes se déclenchent sans qu'on en parle ; la tournure du Reel fait naître la pensée et le spectateur croit l'avoir eue seul. Les § 1-3 jugeaient les citations ; ils classaient trop vite quatre leviers « hors terrain ». La recherche donne raison à h sur le fond :

- **Une conclusion que le spectateur tire lui-même pèse plus qu'une conclusion dite** (Kardes, *Journal of Consumer Research* 1988 : conclusion omise, public impliqué → attitude plus forte et plus disponible).
- **Une histoire vécue de l'intérieur désarme la contre-argumentation** (Green & Brock 2000, transport narratif ; Escalas 2007).
- **Faire penser à soi et à quelqu'un fait partager, et c'est causal** (Cosme, Scholz, Falk et al., *JEP: General* 2023, six études : quand on amène les gens à voir en quoi un contenu les concerne ou concerne un proche, l'intention de partager monte).
- **Envoyer à UNE personne tourne l'attention vers elle** : on choisit ce qui lui est utile (Barasch & Berger, *JMR* 2014) ; **à un proche on envoie surtout ce qui le protège** (Dubois, Bonezzi, De Angelis, *JMR* 2016). C'est le DM, et c'est ce que montrent nos trois meilleurs ‰.
- Les « devises » ont une base publiée : Berger 2014 (*Journal of Consumer Psychology*) recense cinq fonctions du bouche-à-oreille, dont l'image de soi, le lien et l'aide.

Confiance ≈ 85 % sur ces attributions. Restent écartés : le chiffre « 80 % » et toute consigne dite.

### La pensée qu'il doit avoir seul, et la tournure qui la fait naître

| Mécanisme | Ce qu'il pense « tout seul » | Tournure (rien n'est dit) | Chez nous |
|---|---|---|---|
| Mentalisation | « C'est Karim, ça » | Une situation à deux, précise et vécue, dans les 3 premières secondes, vue de sa place ; l'autre est dans la scène, jamais décrit comme « ton ami » | Clé morte : la personne bloquée sur un parking |
| Envoi protecteur à un proche | « Faut qu'il le sache avant que ça lui arrive » | La perte tombe sur quelqu'un d'ordinaire, dans un moment banal ; le spectateur voit venir la suite avant le personnage | Garage, pince |
| Conclusion non dite | « Donc si elle repart avec ma clé… » | La voix s'arrête sur le résultat ; la morale n'est pas prononcée, l'image la contient | Fin sèche, T4 |
| Transport | (aucune objection ne lui vient) | Narratrice en « je », au présent de la scène, 5 s dans le moment | R3 |
| Face (Brown & Levinson) | « Je peux lui envoyer sans le vexer » | La narratrice avoue SA faute : l'expéditeur envoie un aveu, pas un reproche | R3, déjà là sans le savoir |
| Savoir d'initié | « Je vais passer pour celui qui sait » | Un fait que chacun peut vérifier en 10 s sur sa propre voiture | Clé morte, flocon |
| Réalité partagée | « On a tous cru ça » | La croyance est celle de tout le monde et la narratrice la partage | « I thought… » |
| Activation | « Non, fais pas ça ! » | Le spectateur sait une seconde avant le personnage ; un repère visuel qui se tend (chrono, distance) | Pince : l'étincelle |
| Déclencheur récurrent | (il y repense trois jours après) | Le Reel est accroché à un geste de la semaine | Buée, dépose-minute |
| Détail hyperprécis | un prénom lui vient | Le bip qu'on ignore, la portière qui claque, le sac sur l'épaule | 5 s dans le moment |
| Réactance | (il ne se sent pas poussé) | Tout ce qui précède reste implicite | Règle de h du 17/11 |

### L'essence, et ce qui nous manque (h 20/11 23:55Z)
**Essence** : on envoie ce qui permet de dire quelque chose à quelqu'un de précis. Le film doit donc fournir, sans les dire, trois choses : **la personne** (une situation à deux), **l'urgence** (le spectateur voit venir avant le personnage) et **la phrase** (une réplique de la narratrice qu'il peut retaper telle quelle).

| | Déjà chez nous | Manque |
|---|---|---|
| La personne | Clé morte et garage laissent deviner quelqu'un en difficulté | Depuis la pince, nos ouvertures montrent un objet et une main seule : personne d'autre dans la scène à 0-3 s (jauge, buée, flocon, compteur ; boîte noire : un policier, pas un proche) |
| L'urgence | Le pic contrasté (`contraste_pic.py`) | Nous expliquons, nous ne laissons presque jamais le spectateur deviner la suite une seconde avant le personnage |
| La phrase | T6 « réplique citable » est dans la recette | Rarement atteinte ; et le carton final répète la morale, alors qu'une conclusion tirée seul pèse plus |
| Sans le dire | Aucune consigne, narratrice en « je », 5 s dans le moment | Rien |
| Vérifiable sur sa voiture | Clé morte, flocon | Pas systématique |

### Conséquence pour le test de pitch (§ 4)
À la phrase sous l'envoi s'ajoute une ligne : **`pensees`**, les trois pensées que le film doit faire naître sans les dire (à 3 s une personne, au pic « non ! », à la fin « il faut qu'il voie ça »), chacune avec l'image qui la provoque. Au contrôle, le point « questions en chaîne » note aussi, par phrase, si la pensée visée peut venir de l'image seule.

Sources : [Cosme et al. 2023](https://www.asc.upenn.edu/sites/default/files/2022-09/Message%20self%20and%20social%20relevance%20increases%20intentions%20to%20share%20content_2.pdf) · [Barasch & Berger 2014](https://faculty.wharton.upenn.edu/wp-content/uploads/2014/05/Barasch-Berger-2014,-JMR_1.pdf) · [Dubois, Bonezzi, De Angelis 2016](https://stern.nyu.edu/experience-stern/faculty-research/word-mouth-marketing-best-among-friends-or-strangers) · [Kardes 1988](https://ideas.repec.org/a/oup/jconrs/v15y1988i2p225-33.html) · [transport narratif](https://en.wikipedia.org/wiki/Transportation_theory_(psychology))
