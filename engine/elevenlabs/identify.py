"""Range des MP3 ElevenLabs reçus (noms quelconques) sous WORK/voices/<date_nom>.mp3,
en reconnaissant chaque fichier à son texte (début transcrit). Usage : python3 identify.py <keys...> -- <fichiers.mp3...>"""
import sys, subprocess, shutil, difflib, numpy as np
import cfg, asrcheck as A
from align import scene_texts
i = sys.argv.index('--'); keys, files = sys.argv[1:i], sys.argv[i+1:]
P = cfg.posts(); refs = {k: A.norm(scene_texts(P[k[11:]])[0]) for k in keys}
for f in files:
    raw = subprocess.run(['ffmpeg','-v','error','-i',f,'-t','6','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
    h = A.norm(A.transcribe(np.frombuffer(raw, np.float32), 16000))
    best = max(refs, key=lambda k: difflib.SequenceMatcher(None, h, refs[k]).ratio())
    r = difflib.SequenceMatcher(None, h, refs[best]).ratio()
    print(f'{f} -> {best} ({r:.2f})' + ('  ⚠ À VÉRIFIER' if r < 0.45 else ''))
    shutil.copy(f, f'{cfg.WORK}/voices/{best}.mp3')
