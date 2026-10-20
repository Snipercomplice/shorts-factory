---
name: script-short
description: Écrire ou relire le script d'un short (FR ou EN) pour qu'il accroche dans les 2 premières secondes, sonne humain à l'oral et reste exact. À utiliser pour tout nouveau script.json ou toute réécriture d'accroche.
---

# script-short

Règles tirées de trois dépôts MIT, lus le 20/10/2026 et adaptés au projet :
[vyralcontent/content-skills](https://github.com/vyralcontent/content-skills) (accroches, rétention),
[Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) (structure de script),
[blader/humanizer](https://github.com/blader/humanizer) (tics d'écriture IA).

## 1. L'exactitude passe avant l'accroche

- Chaque chiffre dit à voix haute figure dans `facts` de `script.json`, avec son calcul ou sa source.
- Une accroche qui promet plus que ce que la vidéo démontre est refusée (exemple vécu : « 40 % de carburant en plus » alors que c'est la résistance de l'air qui augmente de 40 %).
- On n'invente aucun chiffre pour rendre une phrase plus forte. S'il en manque un, on écrit la phrase sans.

## 2. L'accroche (écrite avant le reste du script)

Écrire au moins 3 accroches, chacune d'un type différent :
- **Conséquence chiffrée** : le coût ou le gain concret pour le spectateur (« un quart de carburant en plus pour gagner huit minutes »).
- **Contre-pied** : une croyance réelle du public, puis ce qui se passe vraiment. Seulement si la vidéo le démontre.
- **Enquête** : « la vraie raison pour laquelle… », en nommant la catégorie de la réponse sans la donner.
- **Devinette courte** : une question à laquelle le spectateur répond dans sa tête en une seconde.

Chaque accroche doit passer ce contrôle :
- elle tient en moins de 2 secondes à voix haute (environ 6 à 9 mots en anglais) ;
- elle contient un nombre, un objet concret ou un enjeu nommé dès sa première moitié ;
- elle ouvre une question que la vidéo referme explicitement ;
- les trois couches disent la même chose : l'image du premier plan, la voix et le texte à l'écran (3 à 7 mots, qui précisent la voix sans la répéter).

Interdits en ouverture : présentation de la chaîne, « today we're going to talk about », teaser vague (« you won't believe… »), appel à s'abonner, ordre du type « stop scrolling », mise en place de plus d'une phrase avant l'enjeu.

## 3. La structure

1. **Accroche** (0 à 2 s).
2. **Rétention** : une idée par phrase, chaque phrase associée à un plan qui montre quelque chose (`episode.json`). Une relance toutes les 8 à 10 s (un chiffre, une question, un changement de plan).
3. **Récompense** : la réponse promise par l'accroche, dite clairement.
4. **Une seule demande à la fin** : une question d'avis à laquelle on répond en un mot (« 110 or 130? Tell me in the comments. »), puis l'annonce de l'épisode suivant. Jamais d'appel à s'abonner avant la récompense.

Durée visée : 45 à 60 s. Avec la voix posée actuelle, compter environ 2,2 mots par seconde en anglais, soit 100 à 130 mots.

## 4. Sonner humain à l'oral

Relire le script à voix haute et supprimer :
- les contrastes artificiels « ce n'est pas X, c'est Y » (garder seulement si X est une croyance que le public a vraiment) ;
- les phrases de conclusion qui répètent la phrase d'avant (« That's the real reason. ») ;
- les listes de trois par réflexe ;
- les mots gonflés (« crucial », « game-changer », « incredible »).

Préférer les phrases courtes, à la deuxième personne, avec des mots de tous les jours, en variant leur longueur. Les nombres s'écrivent en toutes lettres (« a hundred and thirty ») pour que la voix les lise correctement.

Voix Chatterbox Turbo : au plus une balise d'émotion par vidéo, parmi celles confirmées sur la fiche du modèle (`[chuckle]`, `[laugh]`, `[cough]`), et seulement sur une phrase légère.

## 5. Ce qu'on rend

- Les accroches candidates, avec leur type, et celle qu'on recommande.
- Le `script.json` complet (clés de phrases inchangées si un `episode.json` existe déjà), le nombre de mots et la durée estimée.
- La liste des ancres de `episode.json` à mettre à jour si des mots ont changé.
