# Ce que nos Reels qui percent ont en commun, et que les flops n'ont pas (17/11/2026)

Demande de h (17/11 21:20) : « analyse les reels qui ont percé et ressors les patterns, car les designs se ressemblent, l'ambiance, le sujet ».
Aucune règle n'est changée ici : h décide.

**Matériel.** Les 29 Reels Canvas publiés du 13/11 au 17/11 (ép. 35 à 69). Vues Instagram du relevé du 17/11 19:56Z
(`mesures/stats_reels.csv`), abandon à 3 s (`mesures/accroche_ig.csv`), textes (`script.json`). Images à 0,1 / 1,5 / 3 / 7 / 14 / 21 s
et fin de chaque film, mesures de luminance et de mouvement à 10 i/s. Le frein a été re-rendu en v2 (version publiée) depuis
`essais/frein_secours/film.html`. Planche : `analyses/planche_patterns_17-11.jpg`, une ligne par Reel avec ses chiffres.

**Groupes.** Gagnants ≥ 10 k (n = 7) : pince 155 k, garage 91 k, clé morte 45 k, frein de secours 23,6 k à H+6, pédale dure 15,3 k,
essuie-glaces 11,6 k, pare-brise 11,1 k. Flops < 5 k (n = 20). Écartés : lavage (6,9 k, entre les deux), siège couché (H+2, trop tôt) et Reel 4 « second radiateur »
(publié à 19:50Z, aucune donnée : il sert de test, § 5). Cinq flops n'ont pas encore 24 h (pneu, radiateur, texto, quiz, papa) : la clé morte faisait 2,7 k à H+6 et a fini à 45 k,
donc l'un d'eux peut encore monter (le pneu gagne ≈ 100 vues/h à H+19).

## 1. Tableau trait par trait, gagnants contre flops

Codage à l'œil sur les images, fait par moi **en connaissant les résultats** (biais possible, voir § 4).
p = test exact de Fisher bilatéral, sans correction pour les 12 tests (avec correction, seul un p < 0,004 tiendrait).

| Trait | Gagnants (7) | Flops (20) | p | Lecture |
|---|---|---|---|---|
| **Coupe de l'objet** (on voit dedans : cellules de batterie, puce de la clé, étrier, réservoir du servofrein, couches du verre) | **7/7** | 8/20 | 0,008 | présent chez tous les gagnants ; la moitié des flops l'ont aussi |
| **Énigme sur l'objet en main** (« Where does this go? », « Why does it sink? », « Why did it crack today? ») | 4/7 | 3/20 | 0,05 | aide peut-être ; ni garage ni clé n'en ont |
| Gros plan d'objet à 0 s | 6/7 | 9/20 | 0,09 | idem |
| **Visage de mascotte dans les 3 premières s** | **0/7** | 7/20 | 0,14 | aucun gagnant ; le raton du garage fait 2 % de l'image |
| **Décor de jour** (ciel, arbres, montagne, station au soleil) | **0/7** | 6/20 | 0,16 | aucun gagnant |
| **Nuit, lumière qui vient de l'objet** (étincelle, garage éclairé, bouton START, aiguille rouge) | 5/7 | 8/20 | 0,21 | seul, ça ne sépare pas : rétro, quiz, clés porte l'ont et ont fait ≈ 2-4 k |
| Plus de 31 s | 0/7 | 5/20 | 0,28 | déjà dans la recette |
| Ouverture débat oui/non (« Should you… », « Do you… ») | 0/7 | 3/20 | 0,55 | déjà interdite |
| Menace pour le corps dans les 3 premières s | 1/7 | 5/20 | 1,0 | **ne sépare rien** |
| « Dad's trick / rule » | 3/7 | 8/20 | 1,0 | ne sépare rien |
| « send this to someone… » | 5/7 | 11/20 | 0,66 | ne sépare rien |
| « …right? » puis « But » | 2/7 | 6/20 | 1,0 | ne sépare rien |
| **Les trois ensemble** : nuit-lumière de l'objet + coupe + aucun visage de mascotte à 0-3 s | **5/7** | **0/20** | 0,0002* | pince, garage, clé, frein, pédale |

\* Combinaison trouvée après coup parmi beaucoup de combinaisons possibles : ce p ne vaut pas preuve. Il en fait une hypothèse
forte à tester sur les prochains Reels, pas une règle.

Mesures automatiques (luminance, saturation, contraste du pic détecté au maximum du film) : aucune ne sépare. Le garage est clair
à la mesure (21 % de pixels sombres) parce que l'intérieur éclairé et la neige remplissent l'image, alors que c'est une scène de nuit.
Le « pic » automatique est même plus fort chez les flops (coupes nombreuses, essence ×504). Le contraste du pic se juge donc à la
seconde du temps fort (`tools/contraste_pic.py`), pas au maximum du film.

## 2. Les 4 patterns qui séparent vraiment

**P1. On voit à l'intérieur de l'objet (7/7 gagnants, 8/20 flops).** Chaque gagnant ouvre l'objet du geste vers 7-14 s et montre le
mécanisme caché : l'hydrogène au-dessus des cellules, le CO qui passe la porte de la maison, la puce de la clé, l'étrier qui serre, le
réservoir sous vide derrière la pédale. Dans nos données, c'est **nécessaire, mais ça ne suffit pas** : 0 gagnant sans coupe, mais 8 flops
avec. Confiance 60 % que c'est un vrai facteur et pas un hasard de petit nombre.

**P2. Pas de visage de raton dans les 3 premières secondes, ni de décor de jour (0/7 gagnants).** C'est la critique de h du
17/11 (« enfantin ») vue dans les chiffres : 7 flops ouvrent sur un raton (statique, essence, rétro, clim, descente, volant, papa)
et 6 sur un paysage ensoleillé façon livre illustré. Aucun gagnant. La pince montre papa à 21 s, pas avant. Confiance 55 %.

**P3. La nuit éclairée par l'objet ou par le danger, avec P1 et P2 (5/7 gagnants, 0/20 flops).** Seule, la nuit ne sépare pas
(rétro, quiz, clés porte, neige toit sont sombres et ont raté). Avec la coupe et sans mascotte, elle décrit 5 des 7 gagnants
(pince, garage, clé, frein, pédale) et aucun flop. C'est ce que h voit quand il dit que « les designs se ressemblent ». Ce n'est pas un effet de période :
pendant la bonne période (ép. 41-54, 14/11 16:00 au 16/11 12:00), les 4 Reels qui avaient les trois traits ont tous dépassé 10 k,
contre 2 sur 8 sans eux ; après, le frein (trois traits) a percé, et les 13 autres sans les trois traits ont tous raté.
Confiance 50 %, car la combinaison a été trouvée après coup.

**P4. Le sujet : un geste de tous les jours où l'adulte se trompe, plus une conséquence grave (sépare le niveau 100 k du niveau 10 k).**
Il y a deux niveaux de gagnants. Pince, garage et clé ont 5 à 12,5 ‰ de partages : tout le monde fait ce geste (brancher des câbles,
chauffer la voiture, une clé à plat) et se trompait. Pédale, essuie-glaces et pare-brise ont moins de 1 ‰ de partages. Ils ont percé
parce qu'on les regarde jusqu'au bout (le pare-brise perd 20 % de son public à 3 s), pas parce qu'on les envoie. Leur situation est
plus rare (moteur qui cale) ou l'enjeu est faible (un balai, une vitre). Le frein est entre les deux (1,9 ‰ : urgence rare).
n = 3 contre 3, confiance 40 %.

## 3. Les 5 hypothèses du jour

| Hypothèse | Verdict | Chiffres |
|---|---|---|
| Menace pour le corps dès 0 s | **Réfutée** | 1/7 gagnants contre 5/20 flops. La statique ouvre sur des flammes, le pneu sur un éclatement, le radiateur sur de la vapeur : tous < 5 k. La pince, le garage et la clé ne parlent pas de danger avant 3 s (confiance 75 %). |
| Nuit avec la lumière qui vient de l'objet | **Soutenue, mais pas seule** | 5/7 contre 8/20 seule, 5/7 contre 0/20 avec la coupe et sans mascotte (P3). |
| Reflets de lumière sur l'écran | **Non mesurable ici** | Visibles sur la clé et le frein (reflets du pare-brise), sur la pince (rayons de l'étincelle), mais le rétro (flop, 2,3 k) est fait entièrement de reflets et d'éblouissement. Aucun signe que ça sépare ; il faudrait les images pleine taille d'un comparatif voulu. |
| Une vraie coupe d'objet | **Soutenue : nécessaire, pas suffisante** | 7/7 contre 8/20 (P1). |
| L'énigme concrète | **Faible** | 4/7 contre 3/20. Le garage et la clé n'en ont pas (question d'habitude, puis promesse d'un gain). Les énigmes ratées sont des quiz (« A ou B ? ») ou de la psychologie (la file). |

## 4. Limites (à lire avant d'y croire)

- **n = 7 gagnants.** Deux gagnants sur sept (essuie-glaces, pare-brise) n'ont pas la combinaison : elle ne décrit pas tout ce qui perce.
- **Codage non aveugle.** J'ai codé les images en connaissant les vues. Le seul trait mesuré par une machine (la part de pixels
  sombres) ne sépare pas. Contre-mesure possible : refaire le codage des trois traits par une lecture à l'aveugle des planches sans chiffres.
- **Volume de publication.** Du 16/11 12:54 au 17/11 18:02 : 14 Reels en 29 h (règle de h : 3 par jour au plus), et 13 flops d'affilée.
  Le volume a pu diluer l'audition de chaque Reel. Les données ne permettent pas de séparer cet effet de celui du contenu (ces Reels ont aussi
  le moins souvent la combinaison).
- **Siège couché** (1,9 k à H+2, +115 vues/h) : coupe ✓, sans mascotte ✓, nuit ✓, mais lumière qui vient de la fenêtre, pas de l'objet.
  Le frein faisait 6,3 k à H+2 ; la clé morte 1,8 k à H+2,4 et 45 k ensuite. Rien à conclure avant H+24 (18/11 19:02).

## 5. Ce qu'il faudrait pour le prochain Reel

Le **Reel 4 « le second radiateur »** (publié sur Instagram le 17/11 à 20:50, heure de Paris) a les trois traits : cabine sombre éclairée par l'aiguille rouge, coupe du
radiateur à 14 s, aucun visage. C'est le premier vrai test de P3 hors de l'échantillon : verdict à H+24, le 18/11 à 20:50. Pour les Reels suivants, à cocher au pitch :

1. **0 s : scène sombre où la seule lumière vient de l'objet du geste ou du danger** (aiguille, bouton, étincelle, feux qui approchent), en gros plan.
2. **Avant 15 s : une coupe de cet objet qui montre le mécanisme caché**, en matières (métal, verre, liquide), pas un schéma au trait ni une chambre rose.
3. **Aucun visage de mascotte avant 3 s, aucun décor de jour.** Papa, s'il vient, après 15 s.
4. **Pour viser 100 k et pas 10 k :** un geste que tout adulte fait cette semaine et fait mal (P4), pas une urgence rare.

**Comment savoir si c'est vrai.** Pronostic écrit avant publication : parmi les 4 prochains Reels qui ont les trois traits, au moins 2 > 10 k
à H+24. Taux de base : 7 sur 27 (26 %) au total, 1 sur 14 depuis le 16/11 midi. Si 0 sur 4, P3 est réfutée. Si le siège (trois traits
sur quatre) dépasse 10 k, c'est un indice pour P1 et P2 sans P3.
