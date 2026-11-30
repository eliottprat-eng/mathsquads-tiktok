"""Alignement glouton guidé par la transcription : pour chaque scène, on essaie les pauses candidates
comme fin de scène et on garde celle dont la transcription colle le mieux au texte de la scène."""
import json, sys, subprocess, numpy as np, difflib, runpy
sys.path.insert(0, '/home/claude'); sys.path.insert(0, '/home/claude/el')
import asrcheck as A
from align import scene_texts
SR = 16000
P = {p['name']: p for p in runpy.run_path('/home/claude/mathsquads-tiktok/posts/2026-12.py')['POSTS']}
def speech(x):
    hop = 160; n = len(x)//hop
    db = 20*np.log10(np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1)+1e-12)); act = db > max(db.max()-38, -55)
    sp, i = [], 0
    while i < n:
        if act[i]:
            j = i
            while j < n and act[j]: j += 1
            if sp and i - sp[-1][1] < 12: sp[-1][1] = j
            else: sp.append([i, j])
            i = j
        else: i += 1
    return [[a/100, b/100] for a, b in sp if b - a >= 4]
def run(key):
    texts = [A.norm(t) for t in scene_texts(P[key[11:]])]
    raw = subprocess.run(['ffmpeg','-v','error','-i',f'/home/claude/el/voices/{key}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    x = np.frombuffer(raw, np.float32); sp = speech(x); N = len(sp)
    cache = {}
    def score(i, j, t):
        if (i, j) not in cache: cache[(i, j)] = A.norm(A.transcribe(x[int(sp[i][0]*SR):int(sp[j-1][1]*SR)], SR))
        return difflib.SequenceMatcher(None, cache[(i, j)], texts[t]).ratio()
    L = sum(len(t) for t in texts); tot = sp[-1][1] - sp[0][0]
    segs, i = [], 0
    for t in range(len(texts) - 1):
        exp_end = sp[i][0] + tot * len(texts[t]) / L
        rest = len(texts) - 1 - t
        cands = [j for j in range(i+1, N - rest + 1) if abs(sp[j-1][1] - exp_end) < 4.0] or [i+1]
        best = max(cands, key=lambda j: score(i, j, t))
        segs.append((sp[i][0], sp[best-1][1])); print(f'  {score(i,best,t):.2f} {" ".join(cache[(i,best)])[:80]}'); i = best
    segs.append((sp[i][0], sp[-1][1])); print(f'  {score(i,N,len(texts)-1):.2f} {" ".join(cache[(i,N)])[:80]}')
    return segs
if __name__ == '__main__':
    S = json.load(open('/home/claude/el/segs.json'))
    for key in sys.argv[1:]:
        print(key); S[key+'.mp3'] = run(key)
    json.dump(S, open('/home/claude/el/segs.json', 'w'))
