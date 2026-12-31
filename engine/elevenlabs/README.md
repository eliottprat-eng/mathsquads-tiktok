# Voix ElevenLabs (offre gratuite)

- Voix : « Hugo – Punchy French Creator » (voice_id 3Tp5mYhT9wrfnry9pzvV), modèle eleven_v4, 1 prise par vidéo.
- Texte envoyé = les `say` des scènes + phrase de fin (CTA), une scène par ligne ; « Math Squads point com ».
- Crédits : 10 000 / mois (≈ 1 crédit par caractère, ~450 par vidéo). Recharge mensuelle : la date exacte est donnée par `account_get_usage` (`next_character_count_reset_unix`).
- Offre gratuite : max ~3 voix lancées à la fois (sinon échec, non facturé) → lancer par groupes de 3, attendre ~1 min.
- Le serveur de travail ne peut PAS télécharger les MP3 (ElevenLabs bloqué) : l'utilisateur télécharge les MP3
  et les envoie dans le chat. On les identifie par leur durée / leur texte.
- Mention obligatoire dans la légende : « 🎙️ Voix : elevenlabs.io ».

## Chaîne de montage
1. `align.py` : découpe la voix en scènes (pauses + proportion de caractères) → segs.json ; `align2.py` corrige avec Whisper.
2. `elrender.py <date_nom>.mp3` : rend la vidéo + musique + bruitages calés sur les durées de la voix (bed).
3. `final.py <date_nom>` : pose la voix sur le bed (volume -19,4 LUFS), contrôle chaque scène par transcription.

## Flow ElevenLabs wtW2nY0ABzNrYWNdg2aJ — générations de décembre
2026-12-01 9E2yku3QSBItbAl7l74F · 12-02 P6gPaXVIMvVXBQQjLQsG · 12-03 CaGy3VZSjdRU9PnHhmnR · 12-04 DCDMoZLo15aCZjLPf5iA
12-07 gWce3mLl4TL9QKeXKr1Y · 12-08 jWu1CnFjqmbenhdMgdrR · 12-09 Ezb037KhufC58zHOQ8HN · 12-10 tREIHLqFw8uMKAD9BSde
12-11 0lnoBelslfIzmtm5dTKj · 12-14 1Bdb1AHTxxjLe8Zm93PN · 12-15 rxtSZHl07JJTZshZwes7 · 12-16 mcbMusdroR3haKc6O4Og
12-17 FxHI2gdcc88WiDb8JhhE · 12-18 DoJUXZUheUHxejoZseSy · 12-21 seNCZIeTmzyBDV2syMF4 · 12-22 QMPg8N3hpVcSo5RH23KI
12-23 CwRwEEsUPMBXs99U0n6Y · 12-28 ZGK7f8i1Yh5pxfO18aIG · 12-29 1epDxZtuqaiIaicN4utt · 12-30 GrBc2kTwIlxPlrKmAKgr

Décembre complet : les 20 vidéos ont la voix ElevenLabs dans Metricool (30/11/2026).

## Flow ElevenLabs L2UZ11UbYZVstWawFN51 (« MathSquads 2027-01 ») — générations de janvier
2027-01-04 fnyurgu5KG7Spc5VFhgY · 01-05 YwkG3Fd6U65U7rXwTtd4 · 01-06 im8RZt8LSguMWyyACSeF · 01-07 74Fz5W7py9j2S2EVZwhu
01-08 Rm6nWG6GD2Z6PNeUpwbk · 01-11 dkr9rxdBiewlLGmz6FZn · 01-12 UXEa7dvHIcCTJfrnXHBW · 01-13 RKYX3Wu5npYKHm0GXFto
01-14 ic7aMCJw9OZHfhItxRGx · 01-15 oWZnUZFb6NHIaHwYGYA0 · 01-18 6FYT21k2vEIUuZUKTP6N · 01-19 y4Ak0Uzn3ltdLVW8AKXu
01-20 a8riyDEnCLKp8ERbeZfl · 01-21 wyLYqfDppeV0ajp6OX21 · 01-22 nlPTSYhG4iNon8Juw6QS · 01-25 i9OtjlL3lrtypOjmp2Sd
01-26 cGfJzpCbWmO5QSLSotTv · 01-27 349xJV9Daiq6iFdHoRxM · 01-28 SQ7Dz9uMqNRmrTjOpmaj · 01-29 ahjgTOwlM0T0ljvWwgC1

Janvier : 20 voix générées le 31/12/2026 (9 657 crédits), MP3 téléchargés automatiquement, vidéos dans media/2027-01-el/. Coupures corrigées à la main : 01-11, 01-12, 01-27.
Janvier complet : les 20 vidéos ont la voix ElevenLabs dans Metricool (31/12/2026).
