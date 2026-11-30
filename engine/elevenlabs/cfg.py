"""Chemins communs de la chaîne voix ElevenLabs (portable d'une session à l'autre)."""
import os, sys, glob, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
ENGINE = os.path.join(REPO, 'engine')
WORK = os.environ.get('MSQ_EL_WORK', os.path.expanduser('~/el'))   # voices/, out/, final/, segs.json
ASSETS = os.environ.get('MSQ_ASSETS', os.path.expanduser('~/msq-assets'))
for d in ('voices', 'out', 'final'): os.makedirs(os.path.join(WORK, d), exist_ok=True)
sys.path[:0] = [ENGINE, HERE]
def posts():
    """Tous les posts de tous les fichiers posts/*.py, indexés par nom."""
    P = {}
    for f in sorted(glob.glob(os.path.join(REPO, 'posts', '20*.py'))):
        for p in runpy.run_path(f)['POSTS']: P[p['name']] = p
    return P
SEGS = os.path.join(WORK, 'segs.json')
def calendar():
    """Calendrier RÉEL de publication (posts/CALENDRIER.md) : {date: nom}. Les champs 'date' des fichiers
    posts/*.py ne font pas foi (certains posts ont été décalés)."""
    C = {}
    for l in open(os.path.join(REPO, 'posts', 'CALENDRIER.md')):
        if l.startswith('- 20') and ' : ' in l:
            d, n = l[2:].strip().split(' : ', 1); C[d] = n.strip()
    return C
