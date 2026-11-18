# Ce qui sépare, dans une même chaîne, les Shorts voiture qui explosent des flops (18/11/2026)

Demande de h (18/11 01:44-01:45) : « on a un échantillon infini de reels qui fonctionnent, il y a bien des patterns » ;
« les plus importants, le sujet et son script ». Outil : `tools/corpus_shorts.py` ; analyse : `outils/`.

## Méthode
- 1 995 Shorts de 20 chaînes voiture (`config/corpus_chaines.txt`), vues lues le 18/11. Chaque Short est comparé à la
  médiane des 20 Shorts voisins de **sa propre chaîne** (ordre chronologique ; les 5 plus récents écartés) :
  **haut** = ≥ 2x (377), **bas** = ≤ 0,5x (296). Comparer dans la chaîne garde fixes le public, la voix et le style.
- Test : permutation des classes **à l'intérieur de chaque chaîne** (3 000-4 000 tirages) ; p = part des tirages
  aussi éloignés que l'écart observé. ~20 traits testés par passe : un ou deux p ≈ 0,05 peuvent venir du hasard.
- Codage des titres et des scripts par Gemini 3.5 Flash-Lite **à l'aveugle** (ni vues ni classe ; ordre mélangé) ;
  mesures de temps et de débit par le code sur les sous-titres horodatés.
- Sujets : 671 titres codés. Scripts : 281 sous-titres (lecture sur le Mac arrêtée à 305/673 au moment de l'analyse ;
  à relancer sur le reste : `python3 tools/corpus_shorts.py sous_titres …`, il reprend où il s'est arrêté).

## Sujets (671 titres)
| Trait | Explosent | Flops | p |
|---|---|---|---|
| Aucun enjeu | 33 % | 47 % | < 0,001 |
| Avis, actualité, achat | 28 % | 39 % | < 0,001 |
| Enjeu panne | 30 % | 19 % | 0,001 |
| « Comment faire » | 11 % | 5 % | 0,004 |
| Problème que tout conducteur rencontre chaque semaine | 42 % | 33 % | 0,006 |
| Réparation à faire soi-même | 28 % | 19 % | 0,015 |
| Geste du conducteur | 12 % | 8 % | 0,025 |
| Contre-intuitif (« bah oui » inversé) | 15 % | 10 % | 0,051 |
| Enjeu corps | 14 % | 10 % | 0,11 |
| Enjeu argent, question dans le titre, fonction cachée | = | = | > 0,2 |

## Scripts (281 sous-titres)
| Trait | Explosent | Flops | p |
|---|---|---|---|
| La voix commence avant 0,5 s | 87 % | 79 % | 0,012 |
| 1re phrase = question au spectateur sur sa situation | 19 % | 11 % | 0,024 |
| Plus de 90 mots | 81 % | 75 % | 0,09 |
| Liste (« top 5… ») | 2 % | 6 % | 0,10 |
| Démonstration / comment faire | 31 % | 23 % | 0,12 |
| ≥ 5 mots dits avant 2 s | 13 % | 9 % | 0,11 |
| Objet nommé dans les premiers mots, problème nommé, objet + problème | = | = | ≥ 0,7 |
| Réponse donnée tôt, pivot « but », chiffre, « je », appel à s'abonner, histoire | = | = | ≥ 0,4 |

## Ce que j'en tire (confiance)
1. **Le sujet pèse plus que le script.** Les écarts de sujet sont grands et nets (p < 0,01 sur 5 traits) ; ceux du
   script sont petits (2 traits à p ≈ 0,01-0,02). Confiance 75 %. Conséquence : portes « enjeu » et « pas d'avis ni
   d'actualité » ajoutées au moteur à sujets.
2. **Ouverture** : la voix dès la 1re image ; une vraie question au spectateur sur sa situation (« Do you notice your car
   keeps shuddering when you move off? ») marche plus souvent ; la question débat (« Should you…? ») reste interdite
   (nos 5 débats : balayage 34 % contre 30 %). Confiance 60 %.
3. **La règle « objet + problème nommés dans les premiers mots » n'a aucun appui ici** (ni dans nos 36 Reels). Elle
   reste une porte du moteur parce que c'est la règle de h et qu'elle ne nuit pas ; elle n'explique pas la réussite.
4. **Limites** : chaînes de démonstration filmée surtout (pas d'animation) ; codage par un petit modèle (des « 0 »
   manqués possibles) ; titres = sujet approché ; 281 scripts sur 673.

## Branché dans les moteurs
- `tools/moteur_sujets.py` : portes « enjeu à juger / sans enjeu » et « avis ou actualité ».
- `tools/moteur_scripts.py` : le générateur reçoit ces constats et 8 ouvertures de Shorts « haut » proches du pitch
  (problème-solution, démonstration, mythe ; questions au spectateur favorisées), comme modèle de ton, jamais à copier.
