"""Affiche le texte à envoyer à ElevenLabs pour des posts donnés (une scène par ligne) et son coût.
Usage : python3 prompts.py 2027-01-04 2027-01-05 ...   (dates du calendrier réel, ou date_nom)"""
import sys, json
import cfg
from align import scene_texts
P = cfg.posts()
out = []
C = cfg.calendar()
for arg in sys.argv[1:]:
    d = arg[:10]; name = arg[11:] or C[d]; p = P[name]
    t = '\n'.join(scene_texts(p)).replace('math squads', 'Math Squads')
    out.append({'key': f"{d}_{name}", 'chars': len(t), 'prompt': t})
print(json.dumps(out, ensure_ascii=False, indent=1))
print('TOTAL crédits ≈', sum(o['chars'] for o in out), file=sys.stderr)
