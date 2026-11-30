"""Chaîne complète pour des voix déjà rangées dans WORK/voices : découpage par scène (transcription),
fond vidéo + musique + bruitages calés, pose de la voix, contrôle. Usage : python3 make_videos.py <date_nom...>
Sortie : WORK/final/<date_nom>_el.mp4. Relire les lignes ⚠ : un écart de transcription sur les maths est normal,
un bout de phrase de la scène suivante (ou manquant) = découpage à corriger dans segs.json puis relancer."""
import sys, os, subprocess, json
import cfg
H = cfg.HERE; keys = sys.argv[1:]
if not os.path.exists(cfg.SEGS): json.dump({}, open(cfg.SEGS, 'w'))
subprocess.run([sys.executable, f'{H}/align2.py', *keys], check=True)
for k in keys:
    subprocess.run([sys.executable, f'{H}/elrender.py', f'{k}.mp3'], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, f'{H}/final.py', k], check=True)
