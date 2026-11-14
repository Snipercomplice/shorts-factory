# Reel auto A « clé mains-libres à plat » (en_ep41_deadfob) — 14/11/2026

Fil « Produire le Reel auto A de la série » (h 14/11 15:46 : « crée en 3 autres, et publie les à 1h d'intervalle »). Sujet choisi seul.

## 1. Brief (3 phrases)
La pile de la télécommande est morte dans un parking souterrain, la voiture refuse de démarrer : le raton panique.
Papa sait : on pose la clé contre le bouton START, la puce de la clé n'a pas besoin de pile et se lit de tout près.
Le spectateur repart avec un geste de secours à essayer dans sa voiture et à envoyer à quelqu'un.

## 2. Faits et sources (primaires)
- Honda, manuel « If the Keyless Remote Battery is Weak » (techinfo.honda.com, 2025) : appuyer sur ENGINE START/STOP (il clignote),
  toucher le centre du bouton avec le logo H de la télécommande, puis appuyer pied sur le frein → le moteur démarre.
- Toyota, manuel Camry « If the electronic key does not operate properly » : toucher le bouton avec le côté emblème de la clé.
- Microchip, documentation du bloc immobiliseur : la liaison basse fréquence « exchange[s] the power supply and digital data between the
  vehicle and the passive transponder » ; l'immobiliseur « must always work, even if the fob battery is dead ». → « a tiny chip that
  doesn't need the battery ».
- Variable selon les marques (fente, zone marquée) : la voix dit « On many cars », la légende renvoie au manuel. Non dit : marques
  précises, procédure Honda complète (appui préalable) — dans la légende sous forme générale.

## 3. Plans (univers commun tools/univers_canvas.js, plans neufs)
| Plan | Temps | Lieu / angle | Action |
|---|---|---|---|
| P1 | 0-3,33 | tableau de bord vu du siège (jamais vu), parking souterrain P2 par le pare-brise | deux appuis sur START sans effet, « KEY NOT DETECTED » orange clignote, trousseau secoué |
| P2 | 3,33-5,48 | dehors, parking souterrain de face (lieu jamais vu), pénombre | raton crispé, papa sourit et se tourne vers lui |
| P3 | 5,48-9,40 | tableau de bord | la patte pose la clé contre le bouton : anneau vert, « KEY OK », onde ; « HOLD THE KEY TO START » |
| P4 | 9,40-15,23 | coupe sur fond marine | pile « DEAD », puce + bobine « NO BATTERY NEEDED », la clé descend, les ondes de l'antenne l'atteignent, la puce répond, « THE CAR READS IT ✓ » |
| P5 | 15,23-19,35 | tableau de bord | 1 BRAKE / 2 KEY ON BUTTON / 3 PRESS, appui, READY, aiguilles, phares sur le mur, horloge |
| P6 | 19,35-27,4 | dehors, phares allumés, caisse qui vibre au ralenti | raton soulagé, papa content ; carton centré « Dead key? / Touch it to START. » ; phrase de partage |

Faisabilité : objets de face et gros plans (bouton, combiné, clé), voiture de face avec têtes derrière le pare-brise (mise en scène validée
par h) ; aucun corps en perspective.

## 4. Voix et son
Voix Kore « conteur » d'abord (voix/script.json, 22,6 s) + prise séparée « Now send this to someone whose key battery is always dying. »
posée à 22,9 s. Repères au silencedetect (pas de Whisper dans le conteneur). Son : son.py (Mixkit réel : clics, tons d'alerte, trousseau,
bip de confirmation, démarreur + ralenti, circulation lointaine filtrée), musique d'ambiance « Vastness » 292 tout du long.
