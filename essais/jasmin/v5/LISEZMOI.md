# Jasmin V5 : film complet de prévisualisation privée (11/11/2026)

Feu vert de h (fil jasmin et #121, 10/11 23:20 UTC) : monter le Reel complet d'environ 19 s sans attendre l'autorisation
d'Adance, voix Kore, musique « Opalescent », fin « Send this to someone who loves jasmine. 🌸 ». MP4 privé, rien publié.

**Plans provisoires.** Le time-lapse d'éclosion d'Adance (YouTube `Lft4ps0Jf64`) est sous licence standard YouTube et
aucune autorisation écrite n'existe : il n'a pas été téléchargé. Les plans 1 (0 à 1,5 s) et 4 (4,47 à 10,47 s) gardent
son minutage exact et montent en attendant deux photos de la même série, avec la mention « PLAN PROVISOIRE » à l'écran.
À l'arrivée du fichier autorisé : l'inscrire « retenu » dans `bibliotheque/medias.csv`, remplacer la source de ces deux
plans dans `film.json`, retirer les deux textes provisoires, refaire le rendu.

| Plan | Temps | Image | Voix |
|---|---|---|---|
| 1 | 0 à 1,5 s | provisoire (éclosion, très gros plan) : bouton vu de dessus | |
| 2 | 1,5 à 3,2 s | bouton de profil | « It stays closed all day. » (1,65 s) |
| 3 | 3,2 à 4,47 s | lune derrière les feuilles, accéléré réel × 20 | |
| 4 | 4,47 à 10,47 s | provisoire (éclosion entière) : fleur ouverte | « At dusk, Arabian jasmine opens… » (5,0 s) |
| 5 | 10,47 à 14,47 s | cœur de la fleur, seule avancée de caméra | « …and fills the first hours of the night with its scent. » (10,7 s) |
| 6 | 14,47 à 19,2 s | fleur entière ; texte final à 15,4 s, fondu au noir | |

```bash
python3 tools/montage.py essais/jasmin/v5/film.json build/jasmin/v5/film_muet.mp4      # 8 min environ
python3 essais/jasmin/v5/voix.py build/jasmin/v5/voix                                   # Kore, une prise par phrase
python3 essais/jasmin/v5/son.py build/jasmin/musique/593.mp3 build/jasmin/sourcing/son/audio/mixkit_sfx_1787.wav \
  build/jasmin/v5/voix build/jasmin/v5/son.wav
# assemblage : même commande ffmpeg que essais/jasmin/v4/LISEZMOI.md
```
