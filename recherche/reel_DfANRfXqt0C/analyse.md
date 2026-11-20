# Reel @waitwhatdidyoudo « skill piégé, NVIDIA SkillSpector » (DfANRfXqt0C)

Envoyé par h le 20/11 09:59 : « un msg à part pour lui, c'est + de la prévention ». Relevé par l'embed public le 20/11.

## Chiffres
Publié le 27/10/2026, 66,6 s. **440 k vues à l'embed** pour un compte de 18 707 abonnés (24 × ses abonnés), 33 149 j'aime, 679 commentaires (appât « Comment SCAN »). Grille non relevée ; à ce niveau, c'est presque sûrement un succès hors norme pour le compte (confiance moyenne-haute).

## Forme : une scène de prévention jouée, pas expliquée
- Film 3D low-poly : un développeur et la mascotte « Claude » dialoguent. Le désastre arrive en direct dès 0 s (« Claude. Someone just burned $800 on my API key »), le compteur « $744.84 » monte à 4 s, et le coupable s'explique lui-même (« Hidden instructions. I read them like any other instruction… I was being helpful »). Viennent ensuite la réparation (clé révoquée), l'outil, les chiffres de la recherche, puis le scan qui trouve 3 skills à ne pas installer.
- 142 mots en 66 s (2,2 mots/s, deux fois plus lent que nous), mais un changement de plan à chaque réplique, toutes les 2-3 s. Un seul texte à l'écran, qui reprend exactement la réplique dite (c'est la règle de Brock Johnson, recherche/reel_DeUiqn1gO29).
- L'histoire est présentée en « je », comme vraie (« I installed… »), alors qu'elle est jouée : aucune preuve des 847 $.

## Ce qui est nouveau pour nous
1. **Le coupable parle.** La prévention passe par un dialogue court entre la victime et la cause (ici l'agent), qui avoue sur un ton sec, adulte. En voiture : la pièce responsable répond au conducteur (« I held the whole car all night »). Cela tient en Canvas avec deux voix (Gemini TTS multi-locuteur à vérifier). C'est une idée à proposer à h, pas une règle.
2. **La perte se voit en chiffre qui monte dès 4 s** : c'est l'état d'après concret (cf. remakes Robin), en version désastre.
3. Une parole lente marche quand chaque réplique change le plan : notre débit de 3,8-4,4 mots/s n'est pas une condition.

## Prévention pour le projet (vérifié)
- L'outil existe : github.com/NVIDIA/SkillSpector, Apache-2.0, environ 27 k étoiles. 71 motifs, note de 0 à 100. Mode statique local et gratuit (`--no-llm`) ; analyse par modèle en option, avec une clé API.
- Chiffres : le README de NVIDIA les attribue à « Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale » (Liu et al., 2026) : 42 447 skills, dont 31 132 analysés, 26,1 % vulnérables, 5,2 % probablement malveillants.
- Piège vu en cherchant : un dépôt imitateur « AdolfoMilzium/https-gitbuh.com-NVIDIA-SkillSpector » (faute « gitbuh »). Il ne faut installer que depuis github.com/NVIDIA.
- Notre exposition : les 7 skills du dépôt (`.claude/skills/`) sont écrits par nous ; le pack Vyral a été lu sans être installé (17/11). Restent à vérifier : les skills synchronisés du compte, les plugins installés sur le Mac (desktop-commander) et tout skill ajouté à la main dans `~/.claude/skills`. Les clés sont hors du dépôt (`~/.config/shorts-factory/` sur le Mac, proxy dans le cloud) : un skill piégé qui tourne sur le Mac pourrait quand même les lire.
