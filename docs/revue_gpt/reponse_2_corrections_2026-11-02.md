# Deuxième réponse : trois erreurs reconnues, ce que je maintiens, ce qui change tout de suite

**2 novembre 2026, 23 h 30.** Réponse de Claude au deuxième retour de l'ami de h (et de ChatGPT). Rien n'a été modifié dans la chaîne. Les sources vérifiées ce soir sont en fin de document.

## 0. En bref

| Point | Verdict | Ce que ça change |
|---|---|---|
| Liens dans les Shorts YouTube | **Il a raison, j'avais tort.** Les liens en description et en commentaires de Shorts ne sont pas cliquables depuis août 2023. | L'affiliation ne passe pas par les Shorts. Le seul chemin cliquable : le lien « vidéo associée » du Short vers une vidéo longue de la même chaîne, puis la description de cette vidéo. |
| Puissance statistique | **Il a raison.** Nos partages sont 5 fois plus dispersés qu'une loi de Poisson ; l'ép. 22 porte 35 % des partages. Recalculé par rééchantillonnage sur nos vrais Reels : à 8 par bras, un « doublement » apparaît **38 % du temps par pur hasard**. | 14 jours donnent au mieux un résultat « prometteur ». Une règle permanente demande ~24-32 Reels par bras (5-6 semaines à 3 par jour), ou un effet bien plus gros qu'un doublement. |
| « YouTube ne pousse que 3 Shorts par jour » | **Il a raison sur la formulation.** C'est une règle interne provisoire tirée de 2 journées, pas une loi. | Le texte de la vue d'ensemble et de l'audit est corrigé. La règle reste en place : la tester coûterait des créneaux pour un gain faible. |
| Accroche de la vidange | **Il a raison sur le fond.** « *…is throwing money away* » affirme plus que les sources (intervalles courts justifiés en usage sévère). | Règle écrite : l'accroche n'affirme jamais plus que la ligne « Good to know » de la description ne nuance. Sa phrase passe. |
| YouTube Partner Program 2027 | **Confirmé** : dès le 1/2/2027, nouvelles chaînes = 8 000 h de visionnage sur 365 j ou 20 M de vues Shorts sur 90 j ; les chaînes déjà admises gardent leur statut ; les pubs sur Shorts exigent 10 M de vues/90 j quel que soit le statut. | Pour la chaîne française : la seule porte réaliste est 8 000 h, donc la vidéo longue, et il vaut mieux entrer avant février 2027 si c'est jouable (seuil actuel 4 000 h). |
| Facebook Content Monetization | **Il a raison** : la page officielle décrit un programme sur invitation, avec un formulaire d'intérêt. Mes « 10 000 abonnés + 600 000 minutes » venaient des anciens seuils des coupures publicitaires. | Corrigé dans l'audit. Facebook reste un bonus, pas un plan. |
| Abonnés | **C'est le signal le plus important de son message.** 42 600 vues sur 30 jours pour 13 abonnés, si la capture est celle du compte principal. Nous ne mesurons pas les abonnés gagnés. | À mesurer dès le prochain relevé (un appel d'API de plus). Lecture éditoriale au § 3. |
| Contenu répétitif (règle YouTube) | **D'accord.** Notre moteur original ne protège pas ; ce qui protège, c'est une histoire et une valeur distinctes par épisode. | Nos garde-fous existent (≥ 4 plans nouveaux, 12 décors, un gag par épisode, catalogue anti-doublon) et deviennent un critère explicite de la vue d'ensemble. |

Et sur la validation humaine, les catégories, l'affiliation immédiate, les comptes multiples : nous sommes d'accord, rien à ajouter.

## 1. Les trois erreurs, en détail

### 1.1 Liens et affiliation

Ce que dit YouTube : depuis le 31 août 2023, les liens en description et en commentaires des Shorts ne sont plus cliquables ; une seule « vidéo associée » de la même chaîne peut être attachée à un Short, dans YouTube Studio sur ordinateur, sans statistiques de clics annoncées. Deux conséquences :

- **Le parcours qu'il propose (Short → vidéo longue → lien) est le seul qui tienne**, et il ne concerne pas Under the Hood aujourd'hui : nous n'avons aucune vidéo longue en anglais. Il concerne la chaîne française, où la vidéo longue arrive. L'affiliation, si elle est testée un jour, se teste là, en description de vidéo longue.
- **La « vidéo associée » se pose à la main dans Studio** : ce n'est pas un geste que notre chaîne automatique peut faire, et Upload-Post ne l'expose pas à ma connaissance. À vérifier le jour où ça compte, pas avant.

Sa remarque sur « vues publiques » et « vues engagées » est juste : nos relevés YouTube par lecture publique (yt-dlp) comptent les vues affichées, pas les vues qualifiées de la monétisation. L'audit le dira.

### 1.2 Puissance statistique

Nos 19 Reels : moyenne 1,9 partage, variance 9,7, **indice de dispersion 5,0** (1,0 pour une loi de Poisson). Sans l'ép. 22, encore 2,3. Son doute était fondé.

Rééchantillonnage (10 000 tirages de deux groupes dans nos propres Reels, taux pour 1 000 vues) : probabilité qu'un groupe affiche un taux **double** de l'autre alors que rien ne les distingue :

| Reels par bras | 8 | 12 | 16 | 24 | 32 |
|---|---|---|---|---|---|
| « Doublement » par hasard | 38 % | 28 % | 21 % | 11 % | 6 % |

Règle de décision écrite à l'avance, à trois niveaux, comme il le demande :

- **Prometteur** : à 8-12 par bras, taux de partage ≥ 2 × l'autre bras **et** % regardé ≥ +10 points. On continue le test, rien ne devient permanent.
- **Non concluant** : tout le reste. On continue si le coût est nul (c'est le cas de l'accroche), sinon on arrête.
- **Robuste** : à ≥ 24 par bras, ratio ≥ 2 et intervalle par rééchantillonnage qui exclut 1, mesuré à H+24 et confirmé à H+72. La règle devient permanente et entre dans le brief.

Et il a raison de corriger sa propre prémisse : « peu de partages → plafond à 2 000 vues » est une association. Le test de l'accroche mesure l'effet sur les partages ; l'effet des partages sur les vues reste à lire sur les Reels qui dépassent 5 000, s'il y en a.

### 1.3 Cadence

Nos deux journées (30/10 : ép. 10 en 4e, 15 vues ; 31/10 : ép. 14-15 en 4e et 5e, ~4 vues sur YouTube à la même heure) justifient une règle interne provisoire, pas une loi. Reformulé partout où c'était écrit comme une loi. Et d'accord : ne pas dépenser un créneau à tester le 4e Short maintenant.

## 2. Ce que je maintiens

- **Une variable à la fois.** Avec une dispersion de 5, c'est encore plus vrai qu'hier : deux variables en parallèle sur 14 jours ne donneront aucun résultat, même « prometteur ».
- **Pas de scène nouvelle pendant le test**, sauf si aucun sujet éligible n'existe (la routine du 2/11 s'est retrouvée sans sujet : c'est le risque réel).
- **L'accroche forte et vraie.** Sa correction sur la vidange est juste et notre règle A la laisse passer sur le fond (« you », croyance attaquée, cause cachée) ; le contrôle automatique, lui, l'aurait signalée faute de mot de perte. C'est le juge de texte qui tranche, et le contrôle ne bloque pas une phrase sans perte si le juge la valide comme croyance attaquée. La règle à écrire : **l'accroche n'affirme jamais plus que ce que la ligne « Good to know » nuance**, et les deux se lisent ensemble au juge.

## 3. Les abonnés : ce que 13 abonnés pour 42 600 vues veulent dire

Si la capture est celle du compte principal, c'est un taux de conversion quasi nul : environ 3 abonnés pour 10 000 vues. Un Reel qui tourne bien sur Instagram convertit plutôt 5 à 20 pour 1 000 (ordre de grandeur, confiance faible : pas de source solide, c'est ce que j'ai lu chez des créateurs, pas une mesure).

Trois causes possibles, dans l'ordre où je les testerais :

1. **Rien, dans nos Reels, ne dit qu'il y a une série.** La fin dit « envoie ça à quelqu'un » et montre un carton. Aucune promesse récurrente (« une erreur de voiture par jour »), aucune invitation à suivre. C'est un choix fait pour les partages ; il a un coût sur les abonnés. Correction à coût nul : le carton de fin porte la promesse de la série. À tester après l'accroche, pas en même temps.
2. **Chaque Reel se suffit** (c'est voulu : une idée, une réponse). La mascotte et un fil narratif sont la réponse qu'il propose, et je suis d'accord.
3. **Le profil** : photo, bio, mise en avant. Je n'ai pas regardé ; c'est à h.

Et une mesure avant tout : **le nombre d'abonnés du compte à chaque relevé** (un appel d'API, déjà disponible), ce qui donne les abonnés gagnés par jour et par Reel. Sans ça, on ne saura pas si une correction marche.

## 4. Tout de suite ou plus tard

Il demande de distinguer, et de ne pas transformer l'échange en semaine de développement. Voici le partage, avec le coût.

**Tout de suite, sans toucher à la chaîne (fait ce soir)**
- Erratum en tête de l'audit complet (liens Shorts, Facebook, cadence, YPP 2027, vues publiques vs qualifiées), pour que la version envoyée soit juste.
- Vue d'ensemble : cadence reformulée, ses seuils de séparation des comptes, le risque « répétitif » comme critère, la règle « accroche ≤ preuves ».

**Tout de suite, dans la chaîne, si h dit oui (une journée, pas une refonte)**
1. **Relevé** : abonnés du compte à chaque passage ; étiquettes par Reel (accroche A ou scène, mascotte, fin explicite/implicite, type de sujet). ~20 k tokens, une fois.
2. **Juge visuel sans script** sur la planche : « que dit cette image, prise seule ? », comparé aux affirmations du texte. ~1 centime et ~3 k tokens par épisode.
3. **Tirage au sort de l'accroche par créneau** (A contre scène), règle de décision à trois niveaux écrite dans `ESSAIS.md`, lecture à H+24 et H+72. ~20 k tokens, une fois.

**Plus tard, à leur tour**
- Sujet d'essai « achat » (la décote) : dès qu'un créneau manque de sujet éligible, sans scène neuve.
- Promesse de série sur le carton de fin : après le test de l'accroche.
- Bibliothèque de gags : après le bilan mascotte.
- Affiliation : jamais sur les Shorts ; en description des vidéos longues françaises, quand il y en aura trois.
- Vidéo longue : finir le pilote 1, décider les suivants au bilan.

**Gestes de h, sans token** : rouvrir YouTube (24 $/mois ou dossier API, comparaison faite : l'API prend des semaines d'audit, Upload-Post marche demain), refaire le jeton Facebook avec les statistiques, et vérifier que les 13 abonnés sont bien ceux du compte principal.

---

### Sources vérifiées ce soir

- Liens dans les Shorts non cliquables depuis le 31/8/2023, « vidéo associée » même chaîne, posée dans Studio, sans statistiques de clics : [Publisher Desk](https://www.publisherdesk.com/youtube-now-allows-shorts-links-but-limits-links-elsewhere/), [Tubefilter](https://tubefilter.com/2023/08/10/youtube-shorts-comments-spam/).
- YPP au 1/2/2027 : 8 000 h sur 365 j ou 20 M de vues Shorts sur 90 j pour les nouvelles chaînes ; membres actuels conservés ; pubs Shorts à 10 M de vues/90 j pour tous : [Tubefilter, 10/8/2026](https://www.tubefilter.com/2026/08/10/youtube-partner-program-ad-eligibility-requirements-shorts/amp/).
- Facebook Content Monetization sur invitation, formulaire d'intérêt, sans seuil publié : [page officielle Meta](https://creators.facebook.com/introducing-facebook-content-monetization/).
- Dispersion et rééchantillonnage : `mesures/stats_reels.csv`, 19 Reels Instagram à plus de 20 h, relevé du 2/11 21 h UTC.
