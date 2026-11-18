# Test à l'aveugle : moteur à scripts contre Claude (écrit le 18/11/2026 01:45 Paris, avant la réponse de h)

- **Bras Claude** : `bras_claude.json`, écrit et commité à 00:27Z, avant tout passage du moteur sur ces pitchs.
- **Bras moteur** : `python3 tools/moteur_scripts.py ouvertures` puis `ecrire` sur les mêmes pitchs (`scripts/moteur/pitchs/`),
  générateur Gemini 3.5 Flash-Lite (les modèles Flash complets ne répondaient pas cette nuit), portes codées, jusqu'à
  3 tours de réparation ; le script retenu est celui qui passe toutes les portes avec le moins d'avertissements.
- **Sujets** : vitres à la télécommande, spray anti-givre, ceinture sur le cou (n° 2, 4 et 5 du lot du moteur à sujets ;
  le n° 1, lecteur de carte, est produit dans son propre fil ; le n° 3 dépend d'une règle britannique).
- **Ce que h fait** : lire `feuille.md` (A/B mélangés, graine 18), dire pour chaque sujet lequel il garderait. La clé est
  dans `cle.json`.
- **Verdict écrit d'avance** : le moteur « bat Claude » s'il est préféré sur au moins 2 sujets sur 3. Sinon, le moteur
  sert de contrôle (portes) et de directeur de voix sur des scripts écrits par Claude, et son générateur reste en secours.
- **Mon pronostic** : Claude préféré sur 2 ou 3 sujets (confiance 65 %). Raison : le générateur disponible est un petit
  modèle ; ses phrases passent les portes mais gardent des maladresses que le code ne voit pas (« every time we hit a
  bump », « protect us », phrase 3 qui répète le problème). Ce qui me ferait changer : h préfère le moteur sur 2 sujets.
- **Voix (étape suivante, 2 prises Kore)** : un même script dit avec `direction` (consignes par phrase du moteur) et
  avec le profil « confidence » ; h écoute à l'aveugle, l'outil du fil « Voir et entendre » mesure l'étendue 0-2 s.
  Pas lancé cette nuit pour ne pas manger le quota de 10 voix/jour du Reel 6.
