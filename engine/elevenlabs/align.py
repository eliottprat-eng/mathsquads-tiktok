"""Découpe une voix ElevenLabs (texte des scènes joint par \\n) en segments par scène.
Choisit K-1 pauses parmi les pauses détectées : proches de la position attendue (proportion de caractères)
et de préférence longues / après ponctuation forte."""
import json, sys, runpy
sys.path.insert(0, '/home/claude/mathsquads-tiktok/engine')
from build import CTA

def scene_texts(post):
    t = [s['say'] for s in post['scenes'] if 'say' in s]
    return t + [CTA[post.get('cta', 'A')][1]]

def align(texts, sp):
    K = len(texts); gaps = [(sp[i][1], sp[i+1][0]) for i in range(len(sp)-1)]
    s0, s1 = sp[0][0], sp[-1][1]; L = sum(len(t) for t in texts)
    exp, acc = [], 0
    for t in texts[:-1]:
        acc += len(t); exp.append(s0 + (s1 - s0) * acc / L)
    G = len(gaps); INF = 1e9
    # dp[k][g] : coût min en plaçant la k-ième coupure sur la pause g
    def cost(k, g):
        a, b = gaps[g]; mid = (a + b) / 2
        return abs(mid - exp[k]) / 1.2 - 2.0 * min(b - a, 0.8)
    dp = [[INF]*G for _ in range(K-1)]; bk = [[-1]*G for _ in range(K-1)]
    for g in range(G): dp[0][g] = cost(0, g)
    for k in range(1, K-1):
        best, bi = INF, -1
        for g in range(G):
            if g-1 >= 0 and dp[k-1][g-1] < best: best, bi = dp[k-1][g-1], g-1
            if bi >= 0: dp[k][g] = best + cost(k, g); bk[k][g] = bi
    g = min(range(G), key=lambda x: dp[K-2][x]); cuts = []
    for k in range(K-2, -1, -1):
        cuts.append(g); g = bk[k][g]
    cuts = cuts[::-1]
    segs, start = [], 0
    for c in cuts + [len(sp)-1]:
        segs.append((sp[start][0], sp[c][1])); start = c + 1
    return segs, exp, [gaps[c] for c in cuts]

if __name__ == '__main__':
    P = {p['name']: p for p in runpy.run_path('/home/claude/mathsquads-tiktok/posts/2026-12.py')['POSTS']}
    D = json.load(open('/home/claude/el/sp.json')); res = {}
    for f, d in D.items():
        name = f[11:-4]; texts = scene_texts(P[name])
        segs, exp, gp = align(texts, d['sp'])
        res[f] = segs
        print(f, [f"{a:.2f}-{b:.2f}" for a, b in segs])
        print('   attendu', [round(x,1) for x in exp], 'pauses', [(round(a,2), round(b,2)) for a,b in gp])
        for t,(a,b) in zip(texts, segs): print(f'   {b-a:5.2f}s {len(t):4d}c  {t[:50]}')
    json.dump(res, open('/home/claude/el/segs.json', 'w'))
