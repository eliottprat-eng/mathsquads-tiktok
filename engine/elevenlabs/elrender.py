import json, sys, os, runpy
sys.path.insert(0, '/home/claude/mathsquads-tiktok/engine')
from build import to_spec, check
from video import build
P = {p['name']: p for p in runpy.run_path('/home/claude/mathsquads-tiktok/posts/2026-12.py')['POSTS']}
S = json.load(open('/home/claude/el/segs.json'))
f = sys.argv[1]; name = f[11:-4]; date = f[:10]; post = P[name]; check(post)
src = [(max(0, a - 0.04), b + 0.10) for a, b in S[f]]
out = f'/home/claude/el/out/{name}'; os.makedirs(out, exist_ok=True)
spec = to_spec(post); sp = f'{out}/spec.json'; json.dump(spec, open(sp, 'w'), ensure_ascii=False)
build(sp, out, voice_durs=[b - a for a, b in src])
plan = json.load(open(f'{out}/plan.json')); plan['src'] = [[round(a, 3), round(b, 3)] for a, b in src]
json.dump(plan, open(f'{out}/plan.json', 'w'))
os.replace(f'{out}/{name}.mp4', f'/home/claude/el/out/{date}_{name}_bed.mp4'); print('ok', name, plan)
