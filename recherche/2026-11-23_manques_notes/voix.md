# Voix TTS qui sonne humaine dans un Reel de 20-35 s (Gemini Kore), et ce que coûte une « voix robot »

Notes du 23/11/2026. Légende : **PROUVÉ** = étude publiée, test mesuré ou doc officielle ; **OPINION** = créateur, vendeur, forum. Les vendeurs (ElevenLabs, Resemble, sites de comparatifs TTS) sont signalés comme tels.

Constat sur notre dépôt (lu dans `tools/voix_gemini.py`, 23/11) : le modèle par défaut est `gemini-3.8-flash-tts`, et chaque profil (« conteur », « confidence », etc.) est un long bloc `# AUDIO PROFILE / ## THE SCENE / ### DIRECTOR'S NOTES / #### TRANSCRIPT` collé devant le texte, avec des méta-consignes du type « Never robotic, never announcer-like ». La doc officielle actuelle de ce modèle désigne précisément cette forme de prompt comme une cause de dérive de la voix (voir Q2). C'est la piste la plus forte et la moins chère de ces notes.

## Q1. Qu'est-ce qui fait « robot » à l'oreille ?

### Takeaway
La littérature mesurée porte surtout sur les hésitations et les pauses. Les « um » bien placés passent pour naturels, mais trop d'hésitations font perdre en compétence perçue, ce qui pèse pour un format explicatif. Les auditeurs sont peu sensibles à la longueur exacte des pauses entre phrases, sauf écart énorme. Pour Gemini, les causes de « robot » documentées sont la dérive de voix (timbre métallique, débit qui accélère) sur les longues prises et les prompts trop chargés, plus qu'un défaut de prosodie propre au modèle.

### Cited Findings
- PROUVÉ. TTS entraînée sur 9 h de podcast spontané (Tacotron), 40 auditeurs natifs : les « um » ont été préférés aux « uh » 62 % plus souvent (p < 0,001) ; laisser le système choisir le type d'hésitation (on fixe seulement l'endroit) a donné les hésitations les plus naturelles en milieu de phrase (p = 0,02 et 0,04) ; « les deux plausibles » a été choisi dans 43-47 % des cas, « aucune » dans 7 %. Le débit baisse quand il y a une hésitation (4,89 → 4,50 syllabes/s en synthèse). — [Székely et al. 2019, KTH](https://people.kth.se/%7Eghe/pubs/pdf/szekely2019how.pdf)
- PROUVÉ. Interspeech 2023, extraits de 30-40 s de parole spontanée synthétique sur des sujets d'explication : le nombre d'hésitations et le type de répétition ont fait baisser la compétence et l'assurance perçues ; la parole hésitante a aussi été jugée moins sincère. L'effet négatif s'atténue quand l'auditeur attribue l'hésitation au trac. Le naturel n'a pas été mesuré, et le nombre d'auditeurs n'est pas donné sur la page. — [Kirkland, Gustafson, Székely 2023](https://www.speech.kth.se/tts-demos/disfluency2023)
- PROUVÉ (Google Research, résumé seul). Dans les protocoles d'évaluation courants, les auditeurs « ne sont pas sensibles aux variations de longueur des pauses, sauf si elles s'écartent énormément » des normes du contexte. Pas de chiffres en ms dans le résumé. — [A Study of Raters' Sensitivity to Inter-sentence Pause Durations](https://research.google/pubs/a-study-of-raters-sensitivity-to-inter-sentence-pause-durations-in-american-english-speech/)
- OPINION (forum développeurs Google, utilisateurs) : sur Gemini TTS, la voix devient « métallique ou robotique » au fil d'une prise de 4-5 min, change en cours de route, et le débit accélère sans consigne ; un utilisateur situe le seuil vers 500 mots ; baisser la température à 0,5 n'a rien réglé ; découper en morceaux règle la dérive mais crée des écarts de timbre entre morceaux. Pas de réponse de Google. — [Google AI Developers Forum](https://discuss.ai.google.dev/t/issues-with-gemini-tts-2-5-pro-in-ai-studio-blank-audio-voice-drift-pacing-changes/133199)
- PROUVÉ (doc officielle) : les longs paragraphes « Audio Profile » et les « Director's Notes » à plusieurs puces repris des anciens modèles sont une cause fréquente de dérive de voix ; les méta-consignes comme « maintain identical timbre » augmentent la dérive. — [Gemini API, Speech generation](https://ai.google.dev/gemini-api/docs/speech-generation)
- PROUVÉ (doc Cloud) : un texte neutre lu avec un style émotionnel donne un résultat peu fiable ; le texte doit déjà porter l'émotion voulue, et style, texte et balises doivent aller dans le même sens. — [Google Cloud, Gemini-TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts)

### Inferences
- Le « robot » perçu par h vient probablement de deux sources : (1) notre prompt long qui fige une lecture « annonceur » et favorise la dérive ; (2) un texte trop écrit (phrases complètes, zéro hésitation, même contour en fin de phrase). La longueur des pauses vient loin derrière.
- Pour un Reel explicatif, une hésitation par Reel au plus, jamais dans une phrase qui donne un chiffre ou un fait (sinon la compétence perçue baisse). Préférer « um » à « uh ».
- Action testable : sur le prochain Reel, générer deux versions du même texte, (A) prompt actuel, (B) style vide puis style d'une ligne (Q2). Test : h écoute à l'aveugle A/B ; réussite si B est choisi comme « moins robot ».

### Gaps
- Je n'ai trouvé aucune étude mesurant précisément « l'uncanny valley » de la voix sur des formats courts ni l'effet d'une prosodie « annonceur » contre « conversationnelle » sur la rétention.
- Aucune donnée mesurée sur les artefacts d'`atempo` : aucune source ne donne de seuil au-delà duquel l'accélération ffmpeg s'entend. Le seuil reste à fixer à l'oreille chez nous.
- L'article Frontiers 2022 sur la durée des pauses (PMC8874014) était bloqué par un captcha : pas de chiffres en ms récupérés.

## Q2. Gemini TTS : ce que dit Google, les astuces, les voix

### Takeaway
La doc de `gemini-3.8-flash-tts` a changé de doctrine : style dans un champ `speech_metadata.style` court ou vide, balises entre chevrons dans le texte (`<breath>`, `<short pause>`, `<chuckle>`…), texte écrit comme une vraie transcription orale avec hésitations, MAJUSCULES pour l'accent tonique, et une voix sur mesure (Voice design) plutôt qu'un long profil. Notre script fait l'inverse.

### Cited Findings
- PROUVÉ (doc officielle Gemini API) : le style durable (émotion, débit, volume, ton) va dans le champ `style` de `speech_metadata`, par ex. « whispered urgently » ou « warm and enthusiastic » ; le champ `text` est « a verbatim transcript », les indications de jeu n'y vont pas. — [Speech generation](https://ai.google.dev/gemini-api/docs/speech-generation)
- PROUVÉ : « Test plain TTS first » : synthétiser d'abord avec un `style` vide, « most requests need no `style` instruction at all ». — [Speech generation](https://ai.google.dev/gemini-api/docs/speech-generation)
- PROUVÉ : balises entre chevrons recommandées : souffle et soupirs `<breath>`, `<heavy breath>`, `<exhales>`, `<sigh>` ; rires `<laugh>`, `<chuckle>`, `<giggle>` ; `<gasp>`, `<tsk>`, `<throat-clearing>` ; `<whispers>` ; pauses `<short pause>`, `<long pause>`. Garder des vocalisations humaines, pas des bruitages. Balises en anglais même pour un texte non anglais. — [Speech generation](https://ai.google.dev/gemini-api/docs/speech-generation)
- PROUVÉ : écrire le texte comme une vraie transcription orale, « including natural conversational disfluencies and hesitations », exemple « Oh uh yeah I think... hm, so that's interesting » ; mettre en majuscules les mots à appuyer (« This is a VERY important point! »). — [Speech generation](https://ai.google.dev/gemini-api/docs/speech-generation)
- PROUVÉ : pas de paramètre de vitesse dédié ; le débit se règle dans `style` (« speaking rapidly », « speaking slowly ») et les pauses par `<short pause>` / `<long pause>`. — [Speech generation](https://ai.google.dev/gemini-api/docs/speech-generation)
- PROUVÉ : Voice design crée une voix persistante (`voice_...`) depuis une description en langage naturel (AI Studio ou `POST /v1beta/voices`, `type="prompted"`), conservée 1 an après le dernier usage, 200 voix par projet. Coût et conditions d'usage commercial de la sortie : non indiqués sur la page. — [Speech generation](https://ai.google.dev/gemini-api/docs/speech-generation)
- PROUVÉ : 30 voix prédéfinies avec leur qualificatif officiel : Kore « Firm », Sulafat « Warm », Achird « Friendly », Zubenelgenubi « Casual », Callirrhoe et Umbriel « Easy-going », Aoede « Breezy », Enceladus « Breathy », Puck et Laomedeia « Upbeat », Leda « Youthful », Algenib « Gravelly », Charon « Informative », etc. Multi-locuteur : 2 voix prédéfinies par requête au plus. — [Speech generation](https://ai.google.dev/gemini-api/docs/speech-generation)
- PROUVÉ (doc Cloud, ancienne syntaxe entre crochets pour 3.1) : les balises comme `[sigh]`, `[laughs]`, `[uhm]`, `[extremely fast]` servent à une action locale, pas au ton global ; le prompt de style est « the primary driver of the overall emotional tone ». — [Google Cloud, Gemini-TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts)
- OPINION (forum) : la dérive apparaît surtout sur les prises longues ; le découpage règle la dérive mais crée des écarts entre morceaux. — [Google AI Developers Forum](https://discuss.ai.google.dev/t/issues-with-gemini-tts-2-5-pro-in-ai-studio-blank-audio-voice-drift-pacing-changes/133199)

### Inferences
- Kore est qualifiée « Firm » par Google : c'est une voix ferme, un choix qui pousse vers la lecture d'annonce. Des voix qualifiées « Casual », « Friendly », « Easy-going » ou « Warm » collent mieux à « un ami qui raconte ».
- Actions testables, une à la fois :
  1. **Prompt minimal.** Remplacer le bloc PROFILE par `speech_metadata.style` vide, puis d'une ligne (« relaxed, amused, talking to a friend »). Test : h choisit à l'aveugle entre A (actuel) et B ; et `tools/qa_voice.py` passe (Whisper ≥ 95 % des mots). Réussite : B choisi.
  2. **Balises dans le texte.** Ajouter au plus 2 balises par Reel (`<breath>` avant la révélation, `<chuckle>` sur la chute). Test : Whisper ne transcrit pas la balise comme un mot (pas de « breath » dans la transcription) et h ne relève rien d'artificiel.
  3. **Voix.** Même texte avec Kore, Zubenelgenubi, Achird, Sulafat (le seul critère Bai et al. ci-dessous plaide pour une voix plus grave). Test : classement à l'aveugle par h ; on garde la première si elle bat Kore.
  4. **Voice design.** Créer une voix « warm, slightly amused American woman, late 20s, talks to a friend about cars » et la figer par son `voice_...`. Test : 3 Reels de suite gardent le même timbre (écoute h) ; vérifier d'abord les conditions commerciales de la voix créée (non trouvées).
  5. **MAJUSCULES.** Un mot en capitales par phrase-clé au plus. Test : à l'écoute, l'accent tombe sur ce mot.

### Gaps
- Aucun classement public sérieux (MOS, arène) des 30 voix Gemini entre elles : je n'ai trouvé que les qualificatifs de Google. Le choix de voix doit passer par notre propre écoute à l'aveugle.
- Les fils Reddit (r/LocalLLaMA, r/singularity) n'ont pas été lus en détail faute de temps ; les astuces de forum ci-dessus viennent du forum Google.
- Conditions d'usage commercial et quota gratuit propres à Voice design : non trouvés sur la page.

## Q3. Côté texte : écrire pour l'oreille

### Takeaway
La doc Google et la recherche convergent : le texte doit déjà être de l'oral (contractions, fragments, une hésitation placée), et l'émotion doit être dans les mots, pas seulement dans le prompt. Mais un explicatif perd en crédibilité si les hésitations s'accumulent.

### Cited Findings
- PROUVÉ (doc Gemini) : texte = transcription orale avec hésitations ; points de suspension et majuscules changent la prosodie. — [Speech generation](https://ai.google.dev/gemini-api/docs/speech-generation)
- PROUVÉ (doc Cloud) : un texte émotionnellement cohérent avec le style donne « much more reliable results than neutral text ». — [Google Cloud, Gemini-TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts)
- PROUVÉ : « um » mieux reçu que « uh » ; laisser au modèle le choix du type d'hésitation. — [Székely et al. 2019](https://people.kth.se/%7Eghe/pubs/pdf/szekely2019how.pdf)
- PROUVÉ : trop d'hésitations et de répétitions font baisser la compétence et l'assurance perçues. — [Kirkland et al. 2023](https://www.speech.kth.se/tts-demos/disfluency2023)
- Constat interne (dépôt, 1/11) : en français, des morceaux d'un paragraphe ont donné 2,7-2,8 mots/s et 97 % de mots reconnus par Whisper, contre 3,0 mots/s et 95 % pour une prise de 99 s. — `bibliotheque/voix.md` du dépôt.

### Inferences
- Règle à tester : une marque d'oral par phrase (contraction, « okay so », aparté entre tirets), une seule hésitation par Reel, aucune dans les phrases à chiffre.
- Pour un Reel de 20-35 s (≈ 60-100 mots), une seule prise est sous le seuil de dérive signalé (~500 mots) : pas besoin de générer phrase par phrase, ce qui casse l'intonation. Générer la prise entière 3 fois et garder la meilleure (Gemini n'a pas de graine).
- Action : réécrire le script avec ces règles. Test : relecture à voix haute par h en 1 passe sans buter ; Whisper ≥ 95 % ; h préfère la version orale à l'aveugle.

### Gaps
- Aucune mesure trouvée des effets des tirets, virgules ou points de suspension sur la prosodie de Gemini 3.8 en particulier (seulement la mention générique de la doc).

## Q4. Post-production : souffles, ambiance, traitement, débit

### Takeaway
Peu de preuves publiées. Ce qui est établi : la longueur fine des pauses compte peu pour l'auditeur ; Gemini sait produire des souffles lui-même (`<breath>`), ce qui évite d'en coller à la main.

### Cited Findings
- PROUVÉ : auditeurs insensibles aux variations de pause sauf écart extrême. — [Google Research](https://research.google/pubs/a-study-of-raters-sensitivity-to-inter-sentence-pause-durations-in-american-english-speech/)
- PROUVÉ : balises `<breath>`, `<exhales>`, `<short pause>` disponibles dans Gemini 3.8. — [Speech generation](https://ai.google.dev/gemini-api/docs/speech-generation)
- PROUVÉ (étude publicitaire TikTok, ci-dessous) : une hauteur plus grave réduit l'écart d'engagement entre voix IA et voix humaine. — [Bai et al. 2025, IJIM](https://www.sciencedirect.com/science/article/abs/pii/S0268401225000945)

### Inferences
- Plutôt que d'accélérer avec `atempo`, demander le débit dans le style (« speaking briskly ») et couper les silences internes trop longs ; garder `atempo` entre 0,95 et 1,05 tant qu'aucun test d'écoute n'a montré l'inverse (prudence, pas de seuil publié).
- Un léger abaissement de hauteur (−1 à −2 demi-tons, `rubberband` ou `asetrate`) est une piste testable tirée de Bai et al., à valider à l'oreille (risque de timbre artificiel).
- Action : version A (atempo actuel), version B (débit demandé dans le style, atempo 1,0). Test : débit final mesuré par Whisper entre 2,7 et 3,1 mots/s et h choisit B à l'aveugle.

### Gaps
- Aucune donnée mesurée trouvée sur l'effet d'un bruit de pièce, d'une compression ou d'un fond musical sur la perception « robot ». Aucune donnée sur le seuil d'audibilité d'`atempo`.

## Q5. Une voix IA fait-elle perdre de la rétention ou de la distribution ?

### Takeaway
Une étude évaluée par des pairs, sur des publicités TikTok, trouve moins d'engagement avec une voix IA qu'avec une voix humaine, écart réduit par une voix plus grave. Une étude d'un vendeur (TechSmith) ne trouve aucune perte de compréhension avec une bonne voix IA. Aucune plateforme ne dit pénaliser la voix IA en soi : YouTube vise le contenu « inauthentique » ou répétitif, pas la voix.

### Cited Findings
- PROUVÉ (revue à comité de lecture) : Bai, Xue, Zhang, Tan, Li, International Journal of Information Management, vol. 85, 2025. Trois études : données réelles de pubs TikTok (nombre de vidéos non indiqué dans le résumé) et deux expériences (dont 300 participants). Les pubs à voix IA génèrent moins d'engagement que celles à voix humaine ; une hauteur plus grave pour la voix IA réduit l'écart ; une voix IA de célébrité égale la voix humaine. — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0268401225000945)
- PROUVÉ mais VENDEUR (TechSmith vend des outils vidéo à voix IA) : 768 adultes (US, UK, CA, AU), même vidéo de formation avec 4 voix. Quiz : voix IA de qualité 71 %, IA médiocre 69 %, humaine médiocre 65 %, humaine de qualité 61 % ; 92 % jugent la voix IA de qualité « professionnelle ». Pas de taux de complétion, pas de significativité. — [TechSmith](https://www.techsmith.com/blog/ai-voices-avatars-in-training-videos/)
- PROUVÉ (presse sur la politique YouTube) : à partir de juillet, YouTube ne monétise plus le contenu « inauthentique » (produit en masse, répétitif) ; la clarification de juillet 2026 parle des « AI personas » sur sujets sensibles, pas de la voix IA ni de la distribution. — [TechCrunch, 20/07/2026](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)
- OPINION / non vérifié : plusieurs pages de vendeurs ou de sites SEO (reelbase.io, virvid.ai, milx.app, story-video.com) annoncent des « A/B tests » voix IA contre voix humaine ; non lues ou sans méthode, à ne pas citer comme preuve. — [résultats de recherche](https://reelbase.io/blog/ai-voiceovers-vs-real-voice-engagement)

### Inferences
- L'écart mesuré concerne des pubs ; pour un explicatif animé, l'effet existe probablement mais sa taille est inconnue. Le levier documenté (voix plus grave) est gratuit à tester.
- Notre propre mesure vaut mieux que les chiffres de créateurs : comparer la rétention à 3 s et le taux de visionnage complet de 2 Reels de même gabarit, l'un en voix actuelle, l'autre en voix B (Q2), en sachant que 2 Reels ne suffisent pas à conclure.

### Gaps
- Aucune déclaration d'Instagram, TikTok ou YouTube sur une pénalité de distribution liée à la voix IA trouvée.
- Je n'ai pas vérifié quelle voix utilisent Zack D. Films ou les chaînes auto/faits faceless : à ne pas affirmer sans source.
- L'étude Elsevier « human vs AI voice-over in short video ads » (Journal of Retailing and Consumer Services, S0969698924003011) n'a pas pu être lue (erreur du site).

## Q6. Alternatives gratuites à licence commerciale (et ElevenLabs comme point de comparaison)

### Takeaway
Utilisables commercialement d'après les licences relevées : Chatterbox (MIT, avec balises `[laugh]` en Turbo et curseur `exaggeration`), Kokoro (Apache 2.0, sans contrôle expressif), Dia (Apache 2.0, balises `(laughs)`), Orpheus (Apache 2.0 mais base Llama 3.2, conditions Meta à lire), Zonos (Apache 2.0, curseurs d'émotion). Non commerciales : poids de F5-TTS (CC BY-NC), Higgs Audio v3, Fish Audio S2, IndexTTS-2.5. ElevenLabs gratuit est exclu : pas d'usage commercial.

### Cited Findings
- PROUVÉ (page d'aide officielle ElevenLabs) : « The free plan does not include a commercial license and cannot be used for any commercial purpose » ; le contenu gratuit publié doit porter « elevenlabs.io » ou « 11.ai » dans le titre ; tous les forfaits payants incluent la licence commerciale, sauf services Beta. — [ElevenLabs Help Center](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform.md)
- PROUVÉ (dépôt officiel) : Higgs Audio : code Apache 2.0, mais poids v3 sous « Boson Higgs Audio v3 Research and Non-Commercial License » ; « Production / hosted / revenue-generating use requires a separate commercial license ». Contrôle inline émotion/style/prosodie, clonage. — [GitHub boson-ai/higgs-audio](https://github.com/boson-ai/higgs-audio)
- Source secondaire (comparatif Yaps, 10/10/2026, dit avoir lu les licences ; à recouper sur chaque dépôt) :
  - Chatterbox / Turbo / Multilingual : MIT (citation de Resemble) ; balises `[laugh]`, `[cough]`, `[chuckle]` (Turbo), `exaggeration` et `cfg_weight` (original) ; clonage ; filigrane PerTh ajouté par le paquet ; TTS Arena n° 28 (1481), meilleur modèle ouvert du classement. Test de préférence de Resemble (63,75 %) = vendeur. — [Yaps](https://www.yaps.ai/blog/best-local-tts-models)
  - Kokoro : Apache 2.0 ; pas de balises ni de clonage ; TTS Arena n° 29 (1478), au niveau de Chatterbox. — [Yaps](https://www.yaps.ai/blog/best-local-tts-models)
  - Dia / Dia2 : Apache 2.0 ; `[S1]`/`[S2]`, `(laughs)`, `(sighs)` ; clonage par extrait. — [Yaps](https://www.yaps.ai/blog/best-local-tts-models)
  - Orpheus : Apache 2.0 sur la fiche, modèle bâti sur Llama-3.2-3B (conditions Meta) ; balises `<laugh>`, `<sigh>`, `<yawn>`. — [Yaps](https://www.yaps.ai/blog/best-local-tts-models)
  - Sesame CSM-1B : Apache 2.0 ; meilleur avec du contexte conversationnel ; pas de balises. — [Yaps](https://www.yaps.ai/blog/best-local-tts-models)
  - F5-TTS : code MIT, poids CC BY-NC (données Emilia) → pas d'usage commercial. — [Yaps](https://www.yaps.ai/blog/best-local-tts-models)
  - Fish Audio S2 Pro : licence de recherche, usage commercial sur licence séparée ; OpenAudio S2 n° 16 (1520). IndexTTS-2.5 : licence bilibili, usage commercial sur accord. Zonos v0.1 : Apache 2.0, curseurs joie/colère/tristesse/peur. VibeVoice : code long-format retiré par Microsoft le 5/9/2025. — [Yaps](https://www.yaps.ai/blog/best-local-tts-models)

### Inferences
- Aucune alternative libre commerciale n'est montrée nettement « plus naturelle » que Gemini : TTS Arena place les meilleurs modèles ouverts (Chatterbox, Kokoro) vers la 28e-29e place ; je n'ai pas trouvé le rang de Gemini 3.8 sur ce classement. Changer de moteur n'est donc pas la première action ; corriger le prompt Gemini l'est.
- Chatterbox est déjà notre repli (`tools/voix_chatterbox.py`, MIT) ; son curseur `exaggeration` et les balises Turbo sont le seul contrôle expressif libre et commercial déjà intégrable par script.
- Action de comparaison : même texte en Gemini (prompt minimal), Chatterbox Turbo (`exaggeration` 0,6, une balise `[chuckle]`), et à titre de repère une prise ElevenLabs payante (crédits, accord de h nécessaire) jamais publiée. Test : classement à l'aveugle par h ; si Gemini corrigé arrive premier ou deuxième derrière ElevenLabs, on garde Gemini.

### Gaps
- Licences de Kokoro, Dia, Orpheus, Chatterbox, CSM et Zonos lues dans un comparatif secondaire, pas sur chaque dépôt : à vérifier sur la fiche du modèle avant tout ajout (règle du dépôt).
- Rang de Gemini 3.8 Flash TTS et d'ElevenLabs sur TTS Arena non relevé.
