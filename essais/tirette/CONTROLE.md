# Contrôle · « la tirette » (en_ep150_zippermerge) · v2 du 15/12/2026

Fil fabricant : Produire trois Reels faits main captivants

Fait main, film 5 (h 10/12 19:04 : un seul filtre, le récit, le dessin, la voix et les sons servent ensemble ce sujet ; les règles R01-R31 ne sont que des alertes ; h 13/12 12:00 : pas de guide de forme, une idée d'image propre à chaque film). Origine : h 14/12 23:41 « next reel , au top » et « on est la pour les millions de vues pas pour de la gnognotte », après les roues droites (h 22:31 : « je pense que les gens devinent juste », « et qu'ils skippent »).

- Sujet : la fusion tardive (« zipper merge »), choisi par Claude, jamais traité chez nous. Geste de conducteur que tout le monde croit connaître ; la croyance du spectateur (se rabattre tôt, c'est être poli) est fausse ; la fausse solution est jouée d'abord (bloquer les deux voies).
- Test du lecteur avant de dessiner (promis à h le 14/12) : script v1 lu par le fil du juge, `/mnt/project-files/relectures/en_ep150/lecteur_neuf_v1.json` : suite devinée à 70 % (lecteur non neuf, il connaît le sujet). Réécrit : la v2 fait croire à une vengeance réussie jusqu'au panneau, retire « like a decent person », met le chiffre avant la morale. La v2 n'a pas été relue par un lecteur neuf.
- Film : `film.html` (34,09 s dont 30,7 s de récit, 30 i/s, 1080×1920). Une autoroute en chantier, en plein jour. Plans : la voiture rouge remonte la voie vide le long de la file (caméra emportée avec elle) ; elle se rabat devant la première voiture (appel de phares, klaxon) ; le raton agacé à sa vitre ; la nuit passe en une seconde, le lendemain matin il se met à cheval sur les deux voies, les autres s'entassent derrière ; le raton content dans son pare-brise ; les deux panneaux orange vus du volant ; la grue : son visage, puis la voie vide qui s'éclaire jusqu'au chantier, puis sa voiture rayée comme une barrière, des balises devant elle ; vu du dessus, les deux files passent à tour de rôle et deviennent les dents d'une fermeture éclair, le curseur avale 40 % de la longueur ; vu de la voiture rouge, le raton fait signe de passer ; vue de derrière, la rouge se rabat et dit merci des feux de détresse ; carton de fin.
- Idée d'image : les deux files d'un rétrécissement sont les deux rangées de dents d'une fermeture éclair, et fermer la fermeture raccourcit le bouchon.
- Script : 104 mots, 8 répliques (`episodes/en_ep150_zippermerge/script.json`). Hors repère de longueur (65 à 80 mots) et de durée (27 à 30 s) : alertes assumées, comme les roues droites (97 mots, 34,2 s).
- Voix : Kore, prise C du 14/12 (33,0 s brute, style « fast, lively »), remontée à 34,09 s avec ses silences voulus par `voix/montage.py`, sans accélération. Trois prises (A et B trop lentes, 39,5 et 38,4 s). La phrase de fin (« Send this to someone who merges a mile early. ») est dite dans la même prise, posée 0,85 s après « right. », sans sous-titre (demande de h du 14/12 00:50).
- Son : `son.py`, enregistrements Mixkit seulement (`episodes/en_ep150_zippermerge/sons.json`, 18 fichiers), aucun son de synthèse, pas de musique. Mixkit n'a pas de fermeture éclair : elle est faite d'un clic enregistré (id 1061) répété de plus en plus vite sur un tissu qui glisse (id 1898).
- Carton de fin : celui que h a demandé le 14/12 à 00:50 (fond noir, tête du raton qui cligne dans un rond, « Follow for more! »).
- Sources : `sources.md` (Minnesota DOT, Missouri DOT, Indiana DOT, ASCE, relus le 14/12).

Procédés : geste du quotidien qui rate, au « je », dès la première phrase ; la fausse solution d'abord ; un seul sujet éclairé par image ; un objet du décor (le panneau) porte la révélation ; l'explication est une métaphore dessinée (la fermeture éclair) ; fin en retour (le raton à sa vitre, la voiture rouge).

## Limites connues
- La fusion tardive vaut en circulation dense et lente ; à vitesse d'autoroute sans bouchon, MnDOT dit de se rabattre tôt. À écrire en description.
- « Up to forty percent » est le maximum annoncé par MnDOT.
- Le sujet est connu d'une partie du public américain (estimation du lecteur : 30 à 50 %, sans mesure) : ceux-là devinent dès la première phrase. Le pari est qu'ils restent pour voir le narrateur se faire moucher, et qu'ils envoient le film.
- Aucun juge séparé des images ni de la voix (mode fait main). Le film est jugé par un fil séparé avant la sortie.
- Le film ne porte pas le repère de série dessiné.
- Claude n'entend pas le mix : l'oreille de h juge la voix et les sons.
- v2 (15/12 00:21 Bruxelles), montrée à h : `/mnt/project-files/videos/tirette/Tirette_v2.mp4`, 34,09 s, SHA-256 0f4fb15c1dec6c8a…. Mesure du mix (`tools/ecoute_mix.py`) : −14,1 LUFS, crête vraie −2,8 dBTP, fond à −15,8 dB sous la voix, 0 bloquant, 1 point à revoir (le klaxon de la voiture de tête à 2 s, posé dans la respiration entre « front. » et « And »).
- Défauts connus de la v2 : dans la vue du dessus (21 à 23 s) les voitures qui se rabattent tournent encore un peu trop ; la ligne « Minnesota's highway department says » s'affiche en petit.
