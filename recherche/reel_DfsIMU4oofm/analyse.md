# Reel « 1 000 nouvelles abonnées en une journée » (@shirley.contenu) : ce que dit sa légende

Envoyé par h le 19/11/2026 11:54Z (« ce réel a l'air capital!! »), puis 11:55Z : « il faut pas analyser le réel mais
son contenant ». Lecture retenue : on laisse la forme de la vidéo, on lit la méthode que la légende enseigne et on la
confronte à notre chaîne. Fil « Décortiquer le Reel jugé capital ».

## Faits (embed public, 19/11 11:55Z)
@shirley.contenu, 3 594 abonnés, coaching de créatrices (FR). Reel du 13/11 17:06Z, 12,5 s, musique tendance
(« MONTAGEM ALQUIMIA (SLOWED) »), **460 commentaires**. Vues et j'aime masqués par l'embed ; vidéo non téléchargée
(Instagram demande une connexion), et inutile ici. Ses commentaires sont presque tous le mot « OUTIL » demandé en légende.

## La méthode de la légende, point par point
| Piste | Ce qu'elle dit | Chez nous | Verdict |
|---|---|---|---|
| 1. Partage ton chemin | Montre ce que tu essaies, ce qui bloque, ce que tu apprends | Under the Hood est un compte d'astuces voiture sans personne (public US 18-34) : personne ne suit un compte voiture pour son parcours | **Écarté** pour Under the Hood. Ne vaudrait que pour un compte à part sur la fabrication de la chaîne : décision de h, hors sujet ici |
| 2. Inspire-toi des formats qui marchent | Début, maintien, fin d'une vidéo ; adapter la structure | Fait : corpus 1 995 Shorts / 20 chaînes (`recherche/corpus_shorts/RESULTATS.md`), 6 Reels tiers décortiqués, `tools/spectateur.py` | Déjà en place |
| 3. Étudie les petits comptes qui progressent | 5 comptes de ta niche, leurs vidéos qui ont surperformé, ce qui a plu : sujet, accroche, exemple ; en faire ta version | **À moitié.** `tools/outliers.py`, `tools/radar.py`, `tools/moteur_sujets.py` comparent chaque vidéo à la médiane de **sa** chaîne, mais : 100 % YouTube, grosses chaînes (ChrisFix, Scotty Kilmer…), seuil ≥ 200 000 vues. **Aucun compte Instagram, aucun petit compte** | **Le trou réel** |
| « L'outil » | analyser les contenus performants et les adapter ; « commente OUTIL pour être prévenue de sa sortie » | Il n'existe pas encore : c'est une capture de contacts. Nos moteurs font déjà ce qu'il promet, sur des chiffres réels | Rien à attendre |

## Pourquoi la piste 3 compte pour nous
- Nous publions sur Instagram, mais nos sujets viennent de YouTube. Les deux meilleures références de la semaine sont
  venues d'Instagram, apportées à la main par h : @voiture.expliquee (36 k abonnés, « Une voiture te suit » 222 k,
  soit 6× ses abonnés ; « Plus de freins » 95 k à H+8) et les comptes du « speeding » (1,29 M).
- Un petit compte qui perce prouve le **sujet** : il n'a ni audience ni marque pour porter la vidéo. Un gros compte
  YouTube perce aussi avec un sujet moyen. Le seuil de 200 k élimine justement ces petits comptes.
- Mesure utile : vues ÷ médiane du compte (comme aujourd'hui) **et** vues ÷ abonnés (≥ 3× = le sujet a porté seul).

## Ce que ça donnerait (proposition, rien n'est construit)
`tools/outliers_ig.py` : liste `config/ig_comptes.txt` (10-15 comptes voiture Instagram de 5 k à 100 k abonnés,
dont @voiture.expliquee), lecture de la grille Reels par le Chrome du Mac en lecture seule (méthode de
`regarder-reel-instagram` : l'embed ne donne que 6 posts), sortie au même format que la récolte de
`moteur_sujets.py` pour passer par les mêmes portes. Contrôle sur un cas connu : il doit sortir « Une voiture te suit »
et « Plus de freins » chez @voiture.expliquee. Coût : un script, une liste de comptes, une lecture par semaine.
Limites : vues de la grille ≠ vues de l'embed (785 k contre 307 k relevé le 14/11) ; partages invisibles ; la grille
lit la session Instagram du Chrome de h.

## Confiance
- Pistes 1 et 2 : jugement sûr (élevée) : la 2 est faite, la 1 ne colle pas au compte.
- Piste 3 : que des petits comptes Instagram donnent de **meilleurs** sujets que nos chaînes YouTube : moyenne
  (≈ 55 %), sur n = 2 comptes vus. Ce qui la ferait monter : sur un mois, les sujets issus de petits comptes IG
  passent nos portes plus souvent ou font mieux à H+24 que ceux de YouTube. Ce qui la ferait tomber : leurs outliers
  sont surtout des sujets d'actualité ou d'avis (notre corpus les classe en perdants).

Aucune règle changée.
