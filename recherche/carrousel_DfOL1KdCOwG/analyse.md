# Carrousel « I gave my Instagram to Claude » (@liz.on.the.web)

Envoyé par h le 19/11/2026 10:38Z : « de pratique celui-ci aussi ». Fil « Décortiquer le Reel Instagram envoyé ».
Planche : `/mnt/project-files/recherche/carrousel_DfOL1KdCOwG/planche_5_diapos.jpg`. Méthode : embed public
`/p/<id>/embed/captioned/`, images des 5 diapositives lues en pleine résolution.

## 1. Faits (relevé 19/11 10:40Z)
- Compte @liz.on.the.web, 300 132 abonnés, niche « IA qui rapporte de l'argent ». Pas notre compte.
- **Carrousel de 5 images** (1080×1350), pas une vidéo, sans musique. Sorti le **02/11 02:00Z** (déduit de l'id).
- 1 161 j'aime (0,4 % des abonnés, faible), **1 733 commentaires** : plus de commentaires que de j'aime, parce que la
  diapositive 5 demande de commenter « PROMPT26 » pour recevoir les prompts en message privé. Vues non exposées.
- Diapo 1 : « I gave my Instagram to Claude. **1.4M views. $17,444 in one week.** Here are the exact prompts I used.
  Prompt #4 is the one nobody shows you… Swipe → ». Chiffres invérifiables, aucune preuve montrée.
- Diapos 2-5 : un prompt par diapositive, chacune finit par une relance vers la suivante (« Most people stop here.
  The real money is in the next one… », « But a perfect script still flops without the next one… », « Then I
  automated the entire thing. Keep swiping… »).

## 2. Les quatre prompts (texte exact des diapositives)
1. **Trouver ce qui devient viral** : « Analyze the highest-performing Instagram Reels, TikToks, and Reddit posts in the
   [niche] niche from the last 30 days. Identify repeating hooks, visual styles, emotional triggers, and content
   formats that consistently generate high engagement. Then summarize the 5 strongest content angles optimized for
   AI-generated content and short-form videos. »
2. **Scripts à forte rétention** : « Write a short-form Instagram Reel script about [topic] with an aggressive hook in
   the first 2 seconds. Create immediate curiosity, tension, or controversy to stop scrolling, then deliver a fast and
   satisfying payoff. Keep it under 30 seconds and optimize the structure for watch time, replays, comments, and
   shares. Finish with a subtle CTA. »
3. **Accroches** : « Study the top-performing Reels in [niche] and break down the hook structure, pacing, and emotional
   triggers used in the first 3 seconds. Then generate 5 new hook variations that are even more curiosity-driven,
   emotionally charged, and optimized to stop scrolling instantly. Focus on triggers like surprise, fear, ego,
   urgency, or desire. »
4. **Automatiser** : « Build a complete AI-powered content workflow for Instagram in the [niche] niche. The system
   should identify trending topics daily, generate high-retention scripts, create matching AI visuals, turn them into
   short-form videos, and generate optimized captions and hashtags. Structure everything as a repeatable workflow for
   consistent daily posting and growth. »

## 3. Ce que valent les prompts pour nous
On fait déjà chaque étape, avec des données réelles, et nos mesures contredisent deux de ces prompts.
- **Prompt 1** : un modèle sans accès aux données d'Instagram ne peut pas « analyser les Reels des 30 derniers jours » :
  il invente. Notre version mesurée existe : corpus de 20 chaînes téléchargé et transcrit
  (`recherche/corpus_shorts/RESULTATS.md`), moteur à sujets, analyses de Reels comme celle-ci.
- **Prompt 2** : « controversy » et « aggressive hook ». Notre corpus dit que les sujets d'avis perdent (p < 0,01), et
  la recette interdit l'accroche débat. « Under 30 seconds » et « payoff rapide » sont déjà dans le gabarit (28 s).
- **Prompt 3** : générer 5 accroches puis choisir, c'est ce que fait le moteur à scripts (`tools/moteur_scripts.py`,
  portes 2 s). Les ressorts listés (peur, urgence, surprise) sont ceux des deux Reels de @voiture.expliquee
  (`recherche/reel_Dfz2OJZICW1/`).
- **Prompt 4** : c'est notre chaîne entière (moteurs, Canvas, voix, tournée de publication), en plus fiable.

## 4. Ce qui est vraiment pratique : le format, pas les prompts
1. **Le carrousel « mot à commenter »** fait 1,5 commentaire par j'aime. Les commentaires comptent parmi les signaux
   d'engagement. Notre mini-guide « comment GUIDE » (en service via GitHub Actions) attend toujours l'essai de h :
   ce post montre que le mécanisme fait commenter massivement, sans dire s'il fait voir (vues non exposées).
   À vérifier avant de s'en servir plus : les règles d'Instagram sur l'« engagement bait » (demander un commentaire
   contre une récompense), lues le jour même à la page officielle (règle A5). Confiance faible sur le risque tant
   que ce n'est pas lu.
2. **Le carrousel comme format** : 5 images fixes, zéro voix, zéro rendu vidéo, donc presque gratuit pour nous (Canvas
   existant). Nos checklists sourcées (manuel d'hiver, légende en liste à emojis vue chez @voiture.expliquee) se
   transposent en carrousel « garde-le » : une diapo d'accroche avec l'enjeu, une diapo par geste, une relance en bas
   de chaque diapo vers la suivante.
3. **La relance en bas de chaque diapositive** (« The real money is in the next one… ») : c'est la boucle ouverte, en
   version écrite. Transposable à nos Reels comme sous-titre de transition, à tester plus tard.

## 5. Idées notées pour après les tests (aucune n'entre maintenant)
- Un carrousel « checklist » tiré d'un Reel déjà publié qui a marché (pince, second frein), avec « comment X » pour
  recevoir le guide, après vérification de la règle Instagram sur l'engagement bait. Comparer commentaires et abonnés
  gagnés à la médiane de nos Reels.
- Faire passer l'essai du mini-guide « comment GUIDE » (geste de h, déjà dans la liste).

## 6. Limites
- Carrousel : pas de vues ni de partages exposés ; « 1,4 M vues, 17 444 $ » est une affirmation du compte.
- Les 1 733 commentaires sont pour l'essentiel le mot-clé : ils mesurent la demande pour les prompts, pas l'intérêt
  pour le post.
