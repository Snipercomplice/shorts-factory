# Pourquoi elles explosent : virales contre ratées d'un même compte (4/12/2026)

Demande de h (4/12 21:13 Bruxelles) : « faut pas se calquer pour le faire, faut comprendre pourquoi il a explosé et créer la
recette, c'est ça le but ». Copier la forme (macro, titre en haut) traite le symptôme ; on cherche la cause.

## Méthode
- Données : 119 Reels de 8 comptes du créneau codés le 28/11 par Gemini à l'aveugle (grille
  `/mnt/project-files/recherche_virales_auto_2026-11-28/grille.txt`, codes dans `codes/`), classés V (au moins 5 fois la
  médiane du compte) ou F (sous la moitié), `classes.json` : 82 V, 37 F.
- Comparaison **dans chaque compte** (même audience, même style, même voix) : part du trait chez ses V moins chez ses F,
  puis moyenne sur les 8 comptes, avec le nombre de comptes où le sens tient. Le style ne varie presque pas dans un compte :
  ce qui reste, c'est le sujet et l'angle.
- Limites : codage par un modèle, petits effectifs par compte (1 à 6 ratées), aucune causalité prouvée. Confiance 55 %.

## Ce qui sépare les virales des ratées du même compte
| trait | V | F | comptes où V > F |
|---|---|---|---|
| on voit l'intérieur du mécanisme (coupe, vue cachée) | 53 % | 27 % | 6 sur 8 |
| enjeu pour le corps (sécurité) | 49 % | 31 % | 7 sur 8 |
| un chiffre ou une mesure | 93 % | 76 % | 5 sur 8, jamais l'inverse |
| fin nette sur la réponse | 47 % | 27 % | 4 sur 8 |
| l'accroche met en cause ce que fait le spectateur | 27 % | 16 % | 5 sur 8 |
| croyance puis vérité | 40 % | 29 % | 5 sur 8 |
| enjeu panne ou casse | 34 % | 21 % | 5 sur 8 |
| **accroche « pourquoi X ? » (mystère)** | 15 % | **42 %** | **V < F dans 7 comptes sur 8** |
| **curiosité seule, aucun enjeu** | 32 % | **50 %** | V < F dans 5 sur 8 |
| enjeu « temps » | 16 % | 34 % | V < F dans 4, jamais l'inverse |

Débit de voix, nombre de plans, durée : pas de différence dans un même compte (2,65 contre 2,6 mots/s ; 12 plans contre 12).

## Les trois plus grosses, lues avec ce filtre
- **Frein à main sans appuyer sur le bouton (mrr_scroller, 1 223 fois la médiane)** : un geste que tout conducteur fait
  chaque jour ; une croyance de famille (« papa dit que ça le casse ») ; 40 s à l'intérieur (câble, crémaillère, cliquet) ;
  verdict net et rassurant (« Your handbrake really doesn't care »). On l'envoie à celui qui répète la croyance.
- **Park d'abord ou frein à main d'abord ? (pergelexplains, ×469)** : un choix que l'on fait à chaque stationnement en
  pente ; l'intérieur de la boîte (le cliquet de parking qui se bloque) ; la règle du manuel.
- **Le rétroviseur qui montre sa propre voiture (pergelexplains, ×189)** : un réglage que presque tout le monde fait
  « mal » ; l'angle mort montré en vue de dessus ; on corrige le sien dans la minute.
Les ratées des mêmes comptes : des phénomènes que l'on regarde sans les faire (bouchons fantômes, bouilloire, balles de
golf, Google Maps), ou des comparaisons de style de conduite que tout le monde connaît (rouler vite contre respecter la limite).

## Le mécanisme (raisonnement, à tester)
1. **C'est moi** : le sujet est un geste que le spectateur fait de ses mains, souvent, et sur lequel il a un avis. Il
   s'arrête parce qu'on parle de lui.
2. **J'ai peut-être tort** : la vidéo met ce geste en doute (croyance contre vérité, A ou B). Il reste pour savoir s'il a
   raison ; un « pourquoi X ? » sans enjeu ne le concerne pas.
3. **Je vois ce que je ne pouvais pas voir** : la preuve est l'intérieur du mécanisme. C'est la récompense, et ce qui rend
   le verdict crédible sans jargon.
4. **Je peux le montrer à quelqu'un** : le verdict tranche une dispute réelle (papa, le conjoint, le collègue). C'est le
   partage, donc la portée sur Instagram.
La forme (macro, titre, rythme) sert ces quatre temps ; elle ne les remplace pas.

## Ce que ça dit de nos films
- **Phares d'en face** : on le subit, on ne le fait pas ; aucune dispute à trancher ; rien de caché montré. Facebook
  (24 615) a pris l'enjeu de sécurité ; Instagram, où la portée vient du partage, n'a rien eu à faire circuler. Lecture
  probable, pas prouvée.
- **Câbles et pince** (nos gagnants) : un geste que l'on fait soi-même, une croyance (« attendre ne sert à rien »), et la
  vue dans le compartiment moteur. Ils cochent les quatre temps.
- **L'usine « vue conducteur »** : le plan unique depuis le siège ne peut pas montrer l'intérieur d'un mécanisme, et trois
  des quatre menaces sont des situations subies (brouillard, aquaplaning, phares), pas des gestes disputés. Le gabarit vise
  la mauvaise cible : le mieux qu'il puisse produire est un bon film de sécurité, pas un film qu'on partage.

## Recette proposée (à valider par h avant d'entrer dans `editorial/recette.md`)
Un sujet n'entre que s'il passe les quatre tests, dans cet ordre :
1. un geste fait par le spectateur au moins chaque semaine (pas un phénomène, pas une situation subie) ;
2. une croyance ou un choix A/B sur ce geste, que des gens défendent ;
3. un intérieur à montrer qui tranche (pièce, mécanisme, champ de vision) ;
4. une personne réelle à qui l'envoyer pour clore une dispute.
Interdits : l'accroche « pourquoi X ? » sans enjeu, la curiosité seule. Forme : la porte mesurée des 3 premières secondes
(`tools/porte_trois_secondes.py`) reste un minimum, pas une recette.
Pour l'usine : remplacer la « vue conducteur » par un gabarit « geste + coupe » (la main fait le geste, puis l'intérieur
du mécanisme), avec des sujets comme le frein à main, le levier en P avant le frein, le rétroviseur, le starter, le plein
après le déclic.
