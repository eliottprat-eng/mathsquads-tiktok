"""Alignement guidé par la transcription : chaque bloc de parole est transcrit (Whisper),
puis on répartit les blocs entre les scènes pour que le texte de chaque scène colle au mieux."""
import json, sys, subprocess, numpy as np, difflib
sys.path.insert(0, '/home/claude'); sys.path.insert(0, '/home/claude/el')
import asrcheck as A
from align import scene_texts
import runpy
SR = 16000
def run(key):
    P = {p['name']: p for p in runpy.run_path('/home/claude/mathsquads-tiktok/posts/2026-12.py')['POSTS']}
    texts = [A.norm(t) for t in scene_texts(P[key[11:]])]
    raw = subprocess.run(['ffmpeg','-v','error','-i',f'/home/claude/el/voices/{key}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    x = np.frombuffer(raw, np.float32); hop = 160; k = len(x)//hop
    db = 20*np.log10(np.sqrt((x[:k*hop].reshape(k,hop)**2).mean(1)+1e-12)); act = db > max(db.max()-38, -55)
    sp, i = [], 0
    while i < k:
        if act[i]:
            j = i
            while j < k and act[j]: j += 1
            if sp and i - sp[-1][1] < 12: sp[-1][1] = j
            else: sp.append([i, j])
            i = j
        else: i += 1
    sp = [[a/100, b/100] for a, b in sp if b - a >= 4]
    words = [A.norm(A.transcribe(x[int(a*SR):int(b*SR)], SR)) for a, b in sp]
    N, K = len(sp), len(texts)
    def sc(i, j, t):  # blocs i..j-1 pour la scène t
        h = sum(words[i:j], []); return difflib.SequenceMatcher(None, h, texts[t]).ratio() * max(len(texts[t]), 1)
    NEG = -1e9; dp = [[NEG]*(N+1) for _ in range(K+1)]; bk = [[0]*(N+1) for _ in range(K+1)]; dp[0][0] = 0
    for t in range(1, K+1):
        for j in range(t, N+1):
            for i in range(t-1, j):
                if dp[t-1][i] > NEG:
                    s = dp[t-1][i] + sc(i, j, t-1)
                    if s > dp[t][j]: dp[t][j], bk[t][j] = s, i
    cuts, j = [], N
    for t in range(K, 0, -1): i = bk[t][j]; cuts.append((i, j)); j = i
    cuts = cuts[::-1]
    segs = [(sp[i][0], sp[j-1][1]) for i, j in cuts]
    for (i, j), t in zip(cuts, texts):
        r = difflib.SequenceMatcher(None, sum(words[i:j], []), t).ratio()
        print(f'  {r:.2f}  {" ".join(sum(words[i:j], []))[:90]}')
    return segs
if __name__ == '__main__':
    S = json.load(open('/home/claude/el/segs.json'))
    for key in sys.argv[1:]:
        print(key); segs = run(key); print('  avant', [tuple(s) for s in S[key+'.mp3']]); print('  après', segs)
        S[key+'.mp3'] = segs
    json.dump(S, open('/home/claude/el/segs.json', 'w'))
