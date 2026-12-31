# Procédure mensuelle (lue par la tâche programmée Claude, le 25 de chaque mois)

Objectif : que le mois suivant compte **exactement 20 vidéos TikTok programmées**, sans intervention humaine.

⚠️ L'offre gratuite de Metricool ne publie que **20 publications par mois civil** (au-delà, rien n'est publié). D'où la règle :
- Rythme : **du lundi au vendredi à 18 h 30**, hors jours fériés français et hors 24, 25 et 31 décembre. Si le mois compte plus de 20 jours ouvrés, on prend les 20 premiers. S'il en compte moins, on complète avec des samedis.
- Avant de générer quoi que ce soit : `getScheduledPosts` sur le mois cible. **N = 20 − nombre de posts TikTok déjà programmés.** Si N ≤ 0, s'arrêter sans rien faire. Sinon, ne produire que N vidéos, sur les jours ouvrés encore libres (des vidéos ont pu être avancées ou reportées d'un mois à l'autre, voir `posts/CALENDRIER.md`).

## 1. Préparer

- Cloner `eliottprat-eng/mathsquads-tiktok` (accès en écriture), puis `bash engine/setup.sh`.
- Lire `posts/HISTORY.md` et les fichiers `posts/*.py` existants. **Aucun sujet déjà traité ne doit revenir** (même notion, mêmes nombres).
- Vérifier avec `getBrandSettings` que la marque Metricool « Mathsquads » est là, avec TikTok connecté. Sinon, s'arrêter et prévenir l'utilisateur.

## 2. Écrire `posts/AAAA-MM.py`

Copier la structure de `posts/2026-12.py` : mêmes helpers, une entrée par vidéo, `date` = son jour de publication (jours ouvrés libres, voir plus haut).

Règles de contenu :
- **Mélange sur le mois** : environ 40 % de défis (avec `CD`, le compte à rebours), 25 % d'erreurs classiques, 20 % de méthodes ou astuces, 15 % de « vrai ou faux » ou « le savais-tu ».
- **Niveaux** : environ 40 % collège, 45 % lycée, 15 % terminale ou prépa. Indiquer le niveau dans la pastille du premier écran.
- **Coller au calendrier** : brevet blanc et bac blanc en décembre-janvier, conseils de révisions pendant les vacances, bac et brevet en mai-juin, rentrée en septembre.
- **Accroche** dans la 1re phrase, en moins de 3 secondes. Vidéo de 20 à 35 secondes, CTA compris.
- `say` : tout écrit en toutes lettres pour la voix (« moins trois au carré »). Écrire la marque « math squads point com » : `engine/audio.py` force la prononciation « math – squads (à l'anglaise) – point – com ». `sub` : la version avec symboles.
- Musique (3 boucles lo-fi originales qui tournent selon le jour), bruitages (whoosh, tic-tac, ding, carillon) et transitions sont ajoutés automatiquement par `engine/video.py` : rien à faire dans les posts.
- **Aucun emoji** dans les écrans ni dans `sub` (la police ne les a pas). Les emojis vont seulement dans `caption`.
- `checks` : au moins une expression sympy vraie par post qui contient un calcul. `build.py` refuse le fichier si une vérification échoue.
- `title` : titre court TikTok, 60 caractères max. **Obligatoire** : Metricool refuse un post TikTok sans titre.
- `cta` : alterner A, B et C.
- **Seules affirmations autorisées sur MathSquads** : 1re heure offerte, remboursé si pas satisfait, cours dès 20 €/h, profs issus des meilleures grandes écoles, collège, lycée et prépa. **Jamais** de chiffres (nombre de cours, % de satisfaction, notes), de promesses de résultats ou de comparaison avec des concurrents.

## 3. Générer et contrôler

```bash
cd engine
python3 build.py ../posts/AAAA-MM.py /tmp/out                 # maths vérifiées ?
python3 build.py ../posts/AAAA-MM.py /tmp/out --render        # environ 30 s par vidéo
```

- Regarder une planche d'écrans de 5 posts au hasard (lisibilité, débordements, symboles).
- Vérifier avec ffprobe que chaque mp4 dure entre 15 et 45 s et contient de l'audio.
- Copier les mp4 dans `media/AAAA-MM/` (si on regénère une vidéo déjà programmée, lui donner un nouveau nom, par exemple avec le suffixe `_v3`, pour éviter le cache de GitHub), ajouter les sujets à `posts/HISTORY.md`, commit puis push sur `main`.
- Après le push, noter le SHA complet du commit (`git rev-parse HEAD`) et utiliser des liens **figés sur ce commit** : `https://raw.githubusercontent.com/eliottprat-eng/mathsquads-tiktok/<SHA>/media/AAAA-MM/<fichier>.mp4`. Les liens en `main/` peuvent rester en 404 quelques minutes à cause du cache. Vérifier qu'un lien renvoie HTTP 200.

## 4. Programmer dans Metricool

Pour chaque post, appeler `createScheduledPost` avec :
- `blogId` = l'id de la marque Mathsquads (via `getBrandSettings`) ;
- `date` = jour de publication à 18:30 Europe/Paris ;
- `info` : `autoPublish: true`, `providers: [{"network":"tiktok"}]`, `text` = caption, `media` = [lien raw figé sur le SHA],
  `publicationDate: {"dateTime":"AAAA-MM-JJT18:30:00","timezone":"Europe/Paris"}`,
  `tiktokData: {"privacyOption":"PUBLIC_TO_EVERYONE","isAigc":true,"title":<title du post>,"disableComment":false,"disableDuet":false,"disableStitch":false,"commercialContentOwnBrand":false,"commercialContentThirdParty":false,"autoAddMusic":false}`.

Ensuite, `getScheduledPosts` sur le mois doit renvoyer exactement 20 posts TikTok, au plus 1 par jour. Corriger les manques ou les doublons, puis compléter `posts/CALENDRIER.md`.

## 5. Prévenir

Envoyer à l'utilisateur un récapitulatif court : nombre de posts programmés, liste « date : sujet », **date de la dernière vidéo programmée** (= date à laquelle on n'aurait plus de contenu), état des voix ElevenLabs (étape 6), et tout problème rencontré. Rappeler qu'il peut supprimer un post dans Metricool → Planification.

## 6. Voix ElevenLabs (voix « naturelle »)

Les vidéos sont d'abord programmées avec la voix intégrée (Kokoro, étapes 3-4) : **le mois n'est jamais vide**. On remplace ensuite la voix par ElevenLabs (offre gratuite, 10 000 crédits/mois ≈ 20 vidéos) dès que les crédits le permettent. Détails techniques : `engine/elevenlabs/README.md`.

### 6a. Qui fait quoi, et quand
- La tâche mensuelle du 25 (étapes 1 à 5) **ne touche pas aux voix ElevenLabs** (elle n'a pas le connecteur). Elle programme tout en voix intégrée.
- Une **tâche ponctuelle « Voix ElevenLabs »** se déclenche à chaque recharge des crédits (+30 min) et fait 6b, **reprogramme elle-même la suivante** (6d), puis 6c — sans aucune action de l'utilisateur. C'est une chaîne : il y en a toujours exactement une d'active.
- Vidéos à traiter : `getScheduledPosts` (marque 8353687, Europe/Paris) de demain à J+45 ; garder les posts TikTok dont la légende ne contient pas « elevenlabs.io », par date croissante ; retrouver leur sujet via `posts/CALENDRIER.md` (clé `date_nom`).
- Crédits : `account_get_usage` → restants = `character_limit − character_count` ; coût = `MSQ_EL_WORK=~/el python3 engine/elevenlabs/prompts.py <date_nom ...>`. Traiter les vidéos dans l'ordre des dates tant que les crédits suffisent (garder ~50 crédits de marge).

### 6b. Générer les voix
- `bash engine/setup.sh && bash engine/elevenlabs/setup_el.sh`.
- Créer un flow (`creative_create_flow`, nom « MathSquads AAAA-MM ») et, pour chaque vidéo du mois (de la plus proche à la plus lointaine, tant qu'il reste des crédits) : `creative_generate_speech` avec `prompt` = le texte donné par prompts.py, `model_id` = `eleven_v4`, `voice_id` = `3Tp5mYhT9wrfnry9pzvV` (Hugo), `generations_count` = 1, ce `flow_id`.
- **Par groupes de 3 maximum**, puis attendre ~70 s (`sleep 70`) avant le groupe suivant : au-delà, l'offre gratuite fait échouer les générations (non facturées). Ne jamais relancer une génération réussie.
- Après le dernier groupe, `creative_get_generations` (4 ids max par appel) : vérifier `completed` (relancer une seule fois celles en `failed`) et récupérer les liens `full_res_url`.
- Noter les generation_id dans `engine/elevenlabs/README.md` (section du mois), commit + push.

### 6c. Télécharger les MP3, puis monter (100 % automatique)
- Depuis le 31/12/2026, l'utilisateur a autorisé `elevenlabsusercontent.com` dans le réseau de Claude : **la tâche télécharge elle-même les MP3**, sans rien demander à l'utilisateur.
  ```bash
  mkdir -p ~/el/dl && curl -sS -f --max-time 60 -o ~/el/dl/<date_nom>.mp3 '<full_res_url>'   # pour chaque vidéo
  export MSQ_EL_WORK=~/el; cd engine/elevenlabs
  python3 identify.py <date_nom ...> -- ~/el/dl/*.mp3   # contrôle : chaque MP3 doit retomber sur sa propre clé ; range sous ~/el/voices/
  python3 make_videos.py <date_nom ...>                 # découpage, fond, voix, contrôle → ~/el/final/
  ```
  Relire les lignes ⚠ : une transcription approximative des maths (« cinqx », « matsquads ») est normale ; un bout de phrase de la scène suivante ou manquant = corriger la coupure dans `~/el/segs.json` (pauses données par la transcription par bloc) puis relancer `elrender.py` + `final.py` pour cette vidéo.
- **Seulement si le téléchargement est refusé par le réseau** (curl : « CONNECT tunnel failed, response 403 ») : ne pas contourner (ni GitHub Actions ni autre). Prévenir l'utilisateur (notification) qu'il doit réautoriser `elevenlabsusercontent.com` dans claude.ai → Settings → Capabilities, et lui envoyer en secours la liste « date — sujet : [lien] » pour qu'il renvoie les MP3 dans la conversation (les liens expirent à minuit UTC ; s'il revient plus tard, refaire `creative_get_generations`).
- Copier `~/el/final/*.mp4` dans `media/AAAA-MM-el/`, commit + push, liens figés sur le SHA (vérifier HTTP 200).
- `getScheduledPosts` sur le mois, puis `updateScheduledPost` pour chaque vidéo (id + uuid, même date, même titre, `tiktokData` complet repris) avec le nouveau lien et la légende augmentée de « 🎙️ Voix : elevenlabs.io » avant les hashtags (**obligatoire** avec l'offre gratuite).
- Récap à l'utilisateur (notification) : nombre de vidéos passées en voix ElevenLabs, celles restées en voix intégrée, prochaine date de recharge des crédits. Aucune action ne lui est demandée.

### 6d. Reprogrammer la prochaine tâche « Voix ElevenLabs »
À faire **dès la fin de 6b** (avant d'attendre les MP3 : l'utilisateur peut ne répondre que plus tard) :
- `account_get_usage` → `next_character_count_reset_unix` → date de recharge, convertie en Europe/Paris, + 30 min.
- `list_triggers` : s'il existe déjà une tâche active nommée « Voix ElevenLabs — MathSquads » avec une date future, ne rien créer. Sinon `create_trigger` avec `name` = « Voix ElevenLabs — MathSquads », `run_once_at` = cette date (format `AAAA-MM-JJTHH:MM:00[Europe/Paris]`), `initiation` = `human_schedule`, notifications push, et pour `prompt` le texte ci-dessous, mot pour mot.

Prompt de la tâche « Voix ElevenLabs — MathSquads » :

> Tu gères le compte TikTok @mathsquads.fr de MathSquads. Tout doit se faire sans aucune action de l'utilisateur. Attache le dépôt GitHub eliottprat-eng/mathsquads-tiktok avec un accès en écriture (push), clone-le, lis RUNBOOK.md et fais l'étape 6 en entier, dans l'ordre : 6a (choisir les vidéos programmées pas encore en voix ElevenLabs et vérifier les crédits), 6b (générer les voix), 6d (reprogrammer la prochaine tâche « Voix ElevenLabs — MathSquads », sans doublon), puis 6c (télécharger toi-même les MP3 depuis elevenlabsusercontent.com, monter les vidéos, les pousser sur le dépôt et mettre à jour Metricool), et termine par un récapitulatif court envoyé en notification. S'il n'y a aucune vidéo à traiter ou pas assez de crédits, fais quand même 6d et préviens l'utilisateur en une phrase. Si le connecteur ElevenLabs ou Metricool manque, préviens l'utilisateur de ce qu'il doit reconnecter. Si le téléchargement des MP3 est refusé par le réseau, ne le contourne jamais : préviens l'utilisateur qu'il doit réautoriser elevenlabsusercontent.com dans claude.ai → Settings → Capabilities, et envoie-lui en secours les liens des MP3 comme décrit dans RUNBOOK.md (6c).
