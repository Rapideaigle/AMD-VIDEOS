# Outils vidéos AMD Parfum

Moteur d'animation 2D (Python + PIL + ffmpeg) utilisé pour les vidéos TikTok / Reels d'AMD Parfum.

- `v3/render.py` : moteur (personnages, sous-titres, logo, rendu ffmpeg)
- `v4/sfx.py` : bruitages + beat générés (aucun droit d'auteur)
- `v7/style2.py` : style actuel des personnages (peau, cheveux, bouche qui parle)
- `v6/bise.py` : caméra dynamique (zoom, travelling) + transitions glissées + textes après caméra (`dp`)
- `v9/serie.py` : dernières scènes (entretien, maman, jour de paie, Bianco Latte 24h) + exemples de config `E.json`, `B.json`
- Rendu : `python3 v9/serie.py config.json sortie.mp4 0 DUREE`, puis mixer voix (ElevenLabs, atempo 1.25) + sfx, puis `ffmpeg -map 0:v -map 1:a`.
- Vidéos publiées : dossier `videos/`, lien `https://raw.githubusercontent.com/Rapideaigle/AMD-VIDEOS/main/videos/<nom>.mp4`
