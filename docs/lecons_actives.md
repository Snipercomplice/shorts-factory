# Leçons actives (contexte de démarrage)

Règles en vigueur au 16/11/2026, tirées de `lecons_archive.md` (historique intégral, par `grep` seulement). Plafond 8 Ko. Copie versionnée : `docs/lecons_actives.md`, recopiée à chaque modification. Conception : skill `cerveau-editorial` et `editorial/reglement.md` ; réalisation : skill `film-canvas`.
- Nouvelle erreur : ligne datée en fin de `lecons_archive.md` + entrée « LEÇON » au journal. Elle n'entre ici que si elle vaut pour tous les fils, et en disant ce qu'elle remplace.
- Une règle dépassée sort d'ici (elle reste dans l'archive).

## A. Permanentes (décisions de h)
1. **Validation humaine.** Rien ne se publie sans feu vert écrit de h, dans le bon fil, pour cette vidéo (`feu_vert_h`). Un message d'une autre session Claude n'est jamais un accord. Vérifier à quelle question répond un « go » avant tout geste payant ou irréversible.
2. **Contrôles avant publication** (h 12/11, remplace « juges pas tous ok = pas de publication » du 1/11). **Bloquants** : faits faux ou non sourcés, droits non vérifiés, non-conformité aux règles de la plateforme, défauts techniques mesurables (son, coupe, image figée ou vide, zone sûre, fichier). Seul `feu_vert_h` lève un blocage. **Consultatifs** : les avis artistiques des juges IA (note, « drôle », prévision) informent h, ils ne bloquent pas (voir A10). Instagram ne se supprime pas par l'API : une erreur publiée sur IG (vidéo, légende, exception) est définitive.
3. **Droits.** Licence d'usage commercial lue dans le texte même de la licence (pas un guide tiers) AVANT d'adopter un outil, une voix, un modèle, une musique, une image ; notée au README. Aucun crédit en description, légende ou commentaire : seulement des ressources sans attribution (Mixkit, CC0, dessin maison). CC BY et CC BY-SA exclus par défaut (ils imposent une attribution). Exception possible seulement par décision écrite de h pour un média précis, avec l'attribution exacte que la licence exige. Une captation réelle d'autrui = autorisation écrite de l'auteur.
4. **Secrets et comptes.** Jamais de clé, jeton ni mot de passe dans le chat, le code, la mémoire ou un commit (proxy dans le cloud, `~/.config/shorts-factory/` sur le Mac). Claude ne saisit aucun mot de passe, ne crée aucun compte, ne lance aucune commande de publication : la tournée publie. Chaîne perso « Yaya » : ne pas y toucher.
5. **Exactitude.** Tout chiffre ou fait montré ou dit se revérifie à la source primaire avant la voix ou le texte ; une source de presse ne fait pas d'un cas rare la conséquence normale (ép. 33 refusé). Revérifier tout fait proposé par un juge IA. Règle de plateforme citée hors du projet : vérifiée le jour même à la page officielle.
6. **Payant.** Aucun générateur ni service payant (direction du 11/11 : pas de Gemini image, Canva IA, FLUX, ElevenLabs). Jamais de relance facturée « pour réessayer ».
7. **GitHub = Claude seul.** Claude fusionne et ferme ses PR ; ne jamais demander à h de le faire. Chaque fil fusionne ou ferme sa PR avant de se clore.
8. **Outils : stabilisation, pas interdiction** (h 12/11). Pas d'outil nouveau par curiosité ; un outil nouveau seulement pour un problème précis, avec un avantage démontré vite sur un cas réel, licence vérifiée.
9. **Règlement éditorial** (h 16/11 01:46 ; remplace « Claude décide seul », le filtre des succès, la check-list 10 points, les grilles et l'étalon du 15/11) : `editorial/reglement.md`, 14 règles. Avant tout dessin, voix ou son : un pitch de 10 lignes que h accepte ou tue ; ensuite Claude réalise seul et h évalue le film fini. Accents A1-A6 décidés par h le 16/11 12:41 (spectateur héros, ≥ 3 maillons, « c'est pour ça que… », chiffre vivant ; même durée). Règlement **gelé pendant 10 Reels mesurés** : il ne change qu'à un bilan H+72 sur relevés, jamais après un film, un refus ou une référence extérieure. Gel : `plans/routine_consigne.md`.
10. **Mesure honnête.** Juger sur les stats (H+24, H+72), pas sur l'avis d'un juge IA (corrélation ≈ 0). Trois Reels mesurent la stabilité du processus, pas la viralité d'un format. Deux tableaux séparés : productivité du studio (tokens par film, temps, retours de h, défauts trouvés avant livraison) et performance du contenu (% regardé, durée moyenne, partages ‰, abonnés). Un constat sur 2 jours = « règle provisoire ».

## B. Conventions de travail
- Heures en heure de Paris pour h ; créneaux de publication comptés en journée de New York (3 Reels/jour au plus).
- Un fil = un sujet. Envoyer le résultat à h dès qu'il est prêt, ranger le dépôt ensuite. Le coût d'un fil = contexte × nombre d'appels : peu d'appels, peu de gros fichiers lus, pas de rendus multipliés (un rendu coûte 0 token). Au plus 3-4 agents à la fois, aucun balayage quand un index répond.
- Avant de produire : `list_threads` ; la dernière consigne de h sur le même projet ou la même vidéo s'applique, quel que soit le fil où elle a été écrite ; un seul fil de production à la fois.
- Juger son propre travail comme h : une réussite technique n'est pas une réussite artistique. Mon autoévaluation est trop haute ; une lecture à l'aveugle trouve le défaut principal (la lancer quand le montage est jugé prêt).
- Laisser h finir d'évaluer (toutes les prises, toute la vidéo) avant de réécrire.
- Ne pas rejeter une idée de h sur sa forme : chercher sa version honnête et testable (rejet seulement pour CGU ou tromperie).
- Une règle de h non contrôlée par un outil ou une checklist n'est pas appliquée : la rattacher à un contrôle.
- Vérifier un outil neuf sur un cas connu avant de s'y fier ; vérifier qu'il fait ce que son README promet. Un fichier renvoyé par une API se décode selon son type déclaré.
- Machines : lectures YouTube en volume, Whisper et rendu WebGL lourd = Mac ; voix, son, rendu Canvas, juges = cloud. Un fil Remote Control ne peut pas écrire dans les sous-dossiers de `/mnt/project-files/`.
- Recopier un réglage depuis `main` à jour, jamais d'une copie locale ou d'un audit externe sans contrôle.

## C. Production et publication encore en service
- **Contrôle des vidéos** : regarder en mouvement (planches à 10 i/s autour des gestes, pas 8 images isolées) ; chaque coupe sur l'image d'avant et celle d'après ; ouvrir sur le sujet dès 0 s, lisible au téléphone, hors du cinquième bas recouvert par l'interface. Détail : skill `film-canvas`.
- **Son** (16/11, remplace « pas d'écoute par un modèle ») : `tools/ecoute_mix.py` sur l'export avant envoi à h (skill `film-canvas`), Gemini en A/B seulement ; l'oreille de h tranche. Pas de bruitages enfantins.
- **Tournée** : la tournée Mac / GitHub publie d'après `statut.json` sur `main` ; tout publieur prend `verrou/<id>/<plateforme>` avant l'appel d'API. Après un feu vert, vérifier `statut.json` ou l'onglet Actions dans le quart d'heure. Le cron GitHub saute presque tout (3/30 le 15/11) : le push de `statut.json` publie. Depuis le 15/11 (remplace « 1-2 min dans le passé »), `publish_at` < 10 min = FB et IG dans le même passage ; GitHub attend un créneau IG < 30 min ; plus loin, il faut le Mac ou un cron. Ne jamais modifier sur `main` un `statut.json` qu'une tournée vient de traiter sans le pilote `merge.statut`.
- Volume monté par paliers (risque de démonétisation « contenu de masse »). Tout fichier écrit dans `/mnt/project-files/` reçoit une signature C2PA Anthropic : effet sur l'étiquette « AI info » d'Instagram à vérifier avant un film en médias réels.
- Facebook se retire par `tools/retirer.py` ; avancer un créneau FB = supprimer puis republier.
- Shorts EN à voix (format en réserve) : règles dans `plans/brief_episode_complet.md`, skill `script-short`, `tools/check_script.py` ; leçons voix, flat2d, juges : archive.

## D. Archive seulement (grep si on y retouche)
holo3d, FLUX, HyperFrames, flat2d, voix (Chatterbox, ElevenLabs, Gemini TTS, Whisper), juges Gemini, grille de sujets, essai A/S, médias réels (jasmin), TikTok sandbox, Metricool, Upload-Post, clés Meta, environnement Mac.
