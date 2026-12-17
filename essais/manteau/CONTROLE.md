# Contrôle · « le manteau dans le siège auto » (en_ep153_puffycoat) · v1 du 17/12/2026

Fil fabricant : Produire le film 8 : manteau en siège auto

Fait main, film 8. Origine : h 17/12 16:22 rejette le film 7 (« pas au niveau des reels qui transcendent les gens et qui font réagir ») ; sujet choisi par h sur carte à 16:24 parmi trois ; h 16:24 « non mais tu les trouves ou les sujets? » : désormais, preuve que le sujet a déjà fait réagir avant d'écrire.

- Preuve de réaction : TikTok @kuuipodawn (déc. 2022, ≈ 13 M de vues) : une inconnue fait la leçon à une mère qui porte sa fille sans manteau dans la neige ; commentaires divisés (mère indigne / elle a raison). Détail dans `sources.md`.
- Angle : la narratrice s'apprête à faire la leçon, la mère attache sa fille et pose le manteau par-dessus les sangles ; la narratrice comprend qu'elle se trompe depuis des années avec son fils. Retournement du juge, enjeu : la sécurité de l'enfant, la fierté du parent.
- Test du lecteur (fil du juge, `/mnt/project-files/relectures/en_ep153/lecteur_v1.json`, 15:28Z, lecteur non neuf) : 70 % deviné, envie de commenter forte ; corrigé en v2 : le test se fait manteau mis puis enlevé (AAP), « over the straps », « in just a sweater ».
- Script : 80 mots (repère tenu), 7 répliques + envoi dit sans sous-titre (« Send this to a parent. »).
- Voix : Kore, prise B du 17/12 (29,1 s brute, dit aussi l'envoi), montée à 28,21 s par `voix/montage.py` ; récit fini à 25,82 s. Prise A (sans l'envoi) gardée.
- Film : `film.html` (28,21 s, 30 i/s). Idée d'image : un matin blanc devant une crèche (le moteur en perspective du film 7, passé en lumière de jour) ; puis le siège auto, toujours cadré pareil par la portière ouverte : la même place sert au petit de la mère, au souvenir du fils, au choc, au test du soir. Au choc, le temps se fige, la doudoune devient transparente, l'air sort en buée, les sangles restent là où était le manteau.
- Plans : 1 la mère vient vers nous, son petit en pull jaune sur la hanche, le manteau menthe sur l'autre bras ; à « just a sweater », on va sur le petit, la neige se pose sur le pull ; 2 moi (le raton de la série) qui avance, sourcils froncés, la buée de mes mots ; 3 le siège : clic, sangle serrée sur le pull, le manteau tombe par-dessus ; 4 le souvenir (lumière dorée) : mon fils dans sa doudoune rouge, je tire la sangle ; 5 la doudoune en transparence, pleine d'air ; le choc (secousse, image figée) ; l'air sort, la doudoune s'aplatit, les sangles flottent, l'écart s'allume ; 6 le soir au garage : serré sur la doudoune, doudoune enlevée, rebouclé, ma main entre toute entière sous la sangle ; 7 ma voiture : j'enlève la doudoune de mon fils, je reboucle, je la pose par-dessus ; à « me », il lève les yeux vers moi ; carton de fin.
- Son : `son.py`, Mixkit seulement (`episodes/en_ep153_puffycoat/sons.json`, 16 fichiers), aucun son de synthèse, pas de musique.
- Sources : `sources.md` (AAP, NPR, Consumer Reports, CDOT).

Procédés : geste de la semaine où le réflexe est le mauvais geste ; enjeu qu'on sent (le corps de l'enfant) ; jugement retourné contre celui qui juge (moteur de la vidéo à 13 M de vues) ; même cadre répété (le siège) pour que la différence se voie.

## Limites connues
- Un parent qui connaît la règle peut partir à « laid the coat over the straps » (≈ 7 s) ; estimation du lecteur : 30 à 50 % des parents de jeunes enfants la connaissent.
- Le choc est montré sans blessure ; le petit glisse un peu vers le haut quand les sangles lâchent.
- Claude n'entend pas le mix : l'oreille de h juge la voix et les sons.

## Export v1
- `/mnt/project-files/videos/manteau/Manteau_v1.mp4` (28,2 s), SHA-256 commence par 1de6115ab86f0b54 ; mix −14,4 LUFS, 0 bloquant (ecoute_mix : fond bas dans les pauses, voulu : pas de musique).
- Plan 7 refait avant l'export : la voiture de la mère qui part ne se lisait pas ; la fin montre ma voiture, mon fils : j'enlève sa doudoune, je reboucle, je serre, je la pose par-dessus (le geste de la mère, repris).

## v2 (17/12, après le juge v1)
- Juge v1 (`/mnt/project-files/relectures/en_ep153/juge_film_v1.json`, 15:54Z) : 2 graves : niveau de production sous la farine et la tirette (20 s dans le même cadre frontal du siège, caméra quasi fixe) ; « In a crash » sans choc. Mineurs : fils en pull jaune comme la fillette, boucle qui ne s'ouvre pas au test.
- v2 : le choc est filmé de profil (`c2_profil` dans film.html) : la route défile par la vitre, le choc l'arrête net, le petit part en avant, la doudoune s'écrase en soufflant son air, il revient, et l'écart entre la sangle et lui s'allume ; cadres variés dans le siège (plan 3 serré sur la boucle puis recul quand le manteau tombe, plan 4 du visage du fils vers la sangle qu'on tire, plan 5 du visage vers le torse en transparence, plan 6 jusqu'au gros plan de la main) ; le fils en pull bleu partout ; la boucle s'ouvre au test.
- Export : `/mnt/project-files/videos/manteau/Manteau_v2.mp4` (28,2 s), SHA-256 commence par 2f10467f11aee96b ; mix −14,4 LUFS, 0 bloquant.
- Juge v2 (`juge_film_v2.json`, 16:01Z) : 0 grave ; mineur corrigé en v2b : de profil, le bonnet cachait l'œil (le petit semblait inanimé après le choc). Export `Manteau_v2b.mp4`.
