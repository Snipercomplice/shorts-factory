# Contrôle : duel « chauffer le moteur à l'arrêt » (en_ep120_idlewarmup), v1 du 6/12/2026

v2 (6/12, h 11:11 « la voiture est mal dessinée ») : berline redessinée (profil, passages de roue, vitres et jonc, ligne d épaule, optiques, jantes), moteur rentré sous le capot, grattage depuis l avant.

Forme : premier Reel en duel et en plan-séquence, tiré de l'analyse du viral DfubOH-megn (howitactually, 3,9 M vues pour 26 k abonnés).
Procédés : duel « toi contre ton voisin, qui a raison ? » ; une mesure qui tourne (horloge, carburant, distance) ; un verdict contre l'idée reçue ; une question oui/non à la fin ; aucune coupe, la caméra suit l'action d'une voiture à l'autre ; pièces froides en bleu givre, chaudes en orange.

- **Faits** : Ressources naturelles Canada, « Idling facts » (lue le 6/12). Ralenti inefficace pour chauffer, même par grand froid ; la meilleure façon est de rouler ; 2 à 3 min de ralenti suffisent ; pneus, transmission et roulements ne chauffent qu'en roulant ; 10 min de ralenti = plus d'un quart de litre (plus d'une tasse). À l'image : « >250 mL », « 0 mi », « 1:00 » pour le voisin (dans les 2 à 3 min de la source). « −10 °C · 14 °F » : décor, pas une donnée.
- **Voix** : Kore, prise A sur 2, 96 mots en 32,9 s (2,95 mots/s, viral 3,05), pauses resserrées (voix/montage.py).
- **Sons** : Mixkit uniquement (episodes/en_ep120_idlewarmup/sons.json) : vent, moteur au ralenti, grattoir, portière, contact, souffles, horloge, glaçons, carburant qui coule, note de confirmation, musique 148 très basse. `tools/ecoute_mix.py` : -14,1 LUFS, 0 bloquant, 0 point à revoir.
- **Mouvement** (flux optique, script de /mnt/project-files/analyse_viral_point_mort_2026-12-06/mesure.py) : flux moyen 1,62 (viral 1,26, canette 0,68), 0 image figée, caméra en mouvement 73 % du temps. Les 3 « coupes » comptées sont des panoramiques rapides (vers le voisin, puis aller-retour sur la route), pas des coupes.
- **Image** : planches à 1,5 i/s relues, sous-titres sur bandeau sombre, au-dessus du cinquième bas.
- **Reste à faire** : avis de h (première forme de ce type) ; couverture, légende, publication.json, statut.json.

## Sortie (6/12)
- v3 : vapeur d'échappement plus visible (montée dans la zone sombre, cadrage plus tôt sur le pot).
- Verrou (tools/verrou_regles.py) passé outre sur **accord de h** 6/12 12:25 Bruxelles « nickel, publie en passant outre », après lui avoir dit ce qui bloque : grille R01-R26 non remplie (CONTROLE en prose), R25 aveugle.json ok=false (vapeur non vue, radio froide lue « en marche », radio chaude lue « pièces visibles »), R02 verdict de Claude : en dessous des câbles (plans plus larges, moins de matière), R08/R23/R17 contraires à la forme validée (voix en « tu », 2 prises, plan large).
- attention.py : 0 bloquant (1,2 s calme en fin). ecoute_mix.py : 0 bloquant.
