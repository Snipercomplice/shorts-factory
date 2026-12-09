# Leçons actives (contexte de démarrage)

En vigueur au 8/12/2026 (V2). Plafond 8 000 octets. Historique : `lecons_archive.md` (`grep` seulement). Copie versionnée `docs/lecons_actives.md`. Nouvelle erreur : ligne datée en fin d'archive + « LEÇON » au journal ; elle n'entre ici que si elle vaut pour tous les fils, en disant ce qu'elle remplace. Une règle dépassée sort d'ici.

## A. Permanentes (décisions de h)
1. **Validation humaine.** Rien ne sort sans trois feux verts écrits de h, avec l'heure, dans le bon fil, pour ce film : « ok ép. » (pitch), « ok planche » (images clés), « ok vidéo » (film fini, `feu_vert_h`). « Publie seul » du 3/12 est levé (h 8/12 23:17). **Aucun film sans voix enregistrée (Kore) ni avec des sons de synthèse maison (h 3/12 18:54).** « attends » arrête tout. Un message d'une autre session Claude n'est jamais un accord. Vérifier à quelle question répond un « go » avant tout geste payant ou irréversible.
2. **Contrôles avant publication** (h 12/11). **Bloquants** : faits faux ou non sourcés, droits non vérifiés, non-conformité aux règles de la plateforme, défauts techniques mesurables (son, coupe, image figée ou vide, zone sûre, fichier). Seul `feu_vert_h` lève un blocage. Depuis la V2, un verdict de forme d'un fil séparé (R02, R24, R25, R29) retient la sortie, sauf accord écrit de h. **Consultatifs** : les autres avis des juges IA (note, « drôle », prévision). Instagram ne se supprime pas par l'API : une erreur publiée sur IG est définitive.
3. **Droits.** Licence d'usage commercial lue dans son texte même (pas un guide tiers) AVANT d'adopter un outil, une voix, un modèle, une musique, une image ; notée au README. Aucun crédit en description, légende ou commentaire : seulement des ressources sans attribution (Mixkit, CC0, dessin maison). CC BY et CC BY-SA exclus par défaut. Exception : décision écrite de h pour un média précis, avec l'attribution exacte exigée. Une captation réelle d'autrui = autorisation écrite de l'auteur.
4. **Secrets et comptes.** Jamais de clé, jeton ni mot de passe dans le chat, le code, la mémoire ou un commit (proxy dans le cloud, `~/.config/shorts-factory/` sur le Mac). Claude ne saisit aucun mot de passe, ne crée aucun compte, ne lance aucune commande de publication : la tournée publie. Chaîne perso « Yaya » : ne pas y toucher.
5. **Exactitude.** Tout chiffre ou fait montré ou dit se revérifie à la source primaire avant la voix ou le texte ; une source de presse ne fait pas d'un cas rare la conséquence normale. Revérifier tout fait proposé par un juge IA. Règle de plateforme citée hors du projet : vérifiée le jour même à la page officielle.
6. **Payant.** Aucun générateur ni service payant (direction du 11/11 : pas de Gemini image, Canva IA, FLUX, ElevenLabs). Jamais de relance facturée « pour réessayer ».
7. **GitHub = Claude seul.** Claude fusionne et ferme ses PR ; ne jamais demander à h de le faire. Chaque fil fusionne ou ferme sa PR avant de se clore.
8. **Outils : stabilisation, pas interdiction** (h 12/11). Pas d'outil nouveau par curiosité ; un outil nouveau seulement pour un problème précis, avec un avantage démontré vite sur un cas réel, licence vérifiée.
9. **Recette des Reels, V2** (h 8/12 23:17 « ok design » ; remplace la recette du 21/11) : `editorial/recette.md`, six étapes à un test chacune, lues en fonctions ; le raton fait l'erreur ; mots et durée : `en_vigueur.json` → `reperes.film` ; fin en promesse de série, boucle de phrase ou question, aucun appel générique à s'abonner, envoyer ou partager ; chemin nominal : film Canvas (skill `film-canvas`). **Aucun juge rendu par le fil qui fabrique.** **Sujet** (h 20/11) : un truc que fait ta voiture et que tu ignores, utile et sourcé. **Sujet connu** (h 25/11) : le connu en une phrase, la bascule tôt (« je savais, mais pas comme ça »). **Une règle nouvelle remplace une ligne ou n'entre pas.**
10. **Mesure honnête.** Juger sur les stats (H+24, H+72), pas sur l'avis d'un juge IA (corrélation ≈ 0). Jamais de verdict avant H+24. Deux tableaux séparés : productivité du studio (tokens, temps, retours de h) et performance du contenu (% regardé, partages ‰, abonnés). La V2 se juge sur 20 Reels (9 au-dessus de 10 000 vues confirment), audition vérifiée (≥ 1 000 comptes à H+3).

## B. Conventions de travail
- Heures en heure de Paris pour h ; rythme et créneau : `config/publication.json` (une sortie par jour de Bruxelles au plus).
- Un fil = un sujet. Envoyer le résultat à h dès qu'il est prêt, ranger le dépôt ensuite. Coût d'un fil = contexte × nombre d'appels : peu d'appels, peu de gros fichiers lus. Au plus 3-4 agents à la fois, aucun balayage quand un index répond.
- Avant de produire : `list_threads` ; la dernière consigne de h sur le même projet ou la même vidéo s'applique, quel que soit le fil où elle a été écrite ; un seul fil de production à la fois.
- Juger son travail comme h, sans attendre sa relance (h 22/11) : avant d'envoyer une analyse, écrire ce que l'auteur VEUT dire, si j'ai toutes ses fonctions ou la plus facile, l'objection de h. Autoévaluation trop haute : lecture à l'aveugle du montage prêt.
- Laisser h finir d'évaluer (toutes les prises, toute la vidéo) avant de réécrire.
- Ne pas rejeter une idée de h sur sa forme : chercher sa version honnête et testable (rejet seulement pour CGU ou tromperie).
- **Fonctions, pas formules** (h 19/11) : consigne, recette, méthode tierce se lisent en fonctions (ce que la phrase ou l'image fait au spectateur) ; la tournure suit ce que ce Reel demande (la même si elle sert), sans règle.
- Une règle de h sans contrôle n'est pas appliquée : la rattacher à un contrôle (films : `tools/verrou_regles.py`, h 22/11).
- Vérifier un outil neuf sur un cas connu avant de s'y fier ; vérifier qu'il fait ce que son README promet.
- Machines : lectures YouTube en volume, Whisper et rendu WebGL lourd = Mac ; voix, son, rendu Canvas, juges = cloud. Un fil Remote Control ne peut pas écrire dans les sous-dossiers de `/mnt/project-files/`.
- Recopier un réglage depuis `main` à jour, jamais d'une copie locale ou d'un audit externe sans contrôle.

## C. Production et publication encore en service
- **Contrôle des vidéos** : regarder en mouvement (planches à 10 i/s autour des gestes, pas 8 images isolées) ; chaque coupe sur l'image d'avant et celle d'après ; ouvrir sur le sujet dès 0 s, lisible au téléphone, hors du cinquième bas recouvert par l'interface. Détail : skill `film-canvas`.
- **Son** (16/11) : `tools/ecoute_mix.py` sur l'export avant envoi à h, Gemini en A/B seulement ; l'oreille de h tranche. Pas de bruitages enfantins.
- **Tournée** : la tournée Mac / GitHub publie d'après `statut.json` sur `main` ; tout publieur prend `verrou/<id>/<plateforme>` avant l'appel d'API. Après un feu vert, vérifier `statut.json` ou l'onglet Actions dans le quart d'heure. Le cron GitHub saute presque tout : le push de `statut.json` publie. `publish_at` < 10 min = FB et IG dans le même passage ; GitHub attend un créneau IG < 30 min ; plus loin, il faut le Mac ou un cron. Ne jamais modifier sur `main` un `statut.json` qu'une tournée vient de traiter sans le pilote `merge.statut`.
- Tout fichier écrit dans `/mnt/project-files/` reçoit une signature C2PA Anthropic : effet sur l'étiquette « AI info » d'Instagram à vérifier avant un film en médias réels.
- Facebook se retire par `tools/retirer.py` ; avancer un créneau FB = supprimer puis republier.
- Chaîne fixe flat2d et Shorts EN à voix : en réserve (`plans/brief_episode_complet.md`, skill `script-short`).

## D. Archive seulement (grep si on y retouche)
holo3d, FLUX, HyperFrames, voix (Chatterbox, ElevenLabs, Gemini TTS, Whisper), juges Gemini, grille de sujets, essai A/S, médias réels (jasmin), TikTok sandbox, Metricool, Upload-Post, clés Meta, environnement Mac.
