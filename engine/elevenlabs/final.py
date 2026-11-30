"""Pose la voix ElevenLabs sur le fond (vidéo + musique + bruitages) et vérifie chaque scène par reconnaissance vocale."""
import json, sys, subprocess, os, numpy as np, soundfile as sf, pyloudnorm as pyln, difflib
sys.path.insert(0, '/home/claude'); import asrcheck as A
SR = 48000
def dec(f):
    raw = subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)
key = sys.argv[1]; date, name = key[:10], key[11:]
P = json.load(open(f'out/{name}/plan.json')); spec = json.load(open(f'out/{name}/spec.json'))
v = dec(f'voices/{key}.mp3'); g = pyln.Meter(SR).integrated_loudness(v); v *= 10 ** ((-19.4 - g) / 20)
bed_mp4 = f'out/{key}_bed.mp4'; out = dec(bed_mp4)
says = [s['say'] for s in spec['scenes'] if 'say' in s]; worst = 1
for st, (a, b), txt in zip(P['starts'], P['src'], says):
    seg = v[int(a*SR):int(b*SR)].copy(); f = int(0.01*SR); seg[:f] *= np.linspace(0,1,f); seg[-f:] *= np.linspace(1,0,f)
    i = int(st*SR); out[i:i+len(seg)] += seg[:len(out)-i]
    hyp = A.norm(A.transcribe(seg.astype(np.float32), SR)); ref = A.norm(txt)
    r = difflib.SequenceMatcher(None, hyp, ref).ratio(); worst = min(worst, r)
    if r < 0.8: print(f'  ⚠ {r:.2f} | {ref} | {hyp}')
pk = np.max(np.abs(out)); out = out/pk*0.95 if pk > 0.95 else out
sf.write(f'out/{name}/final.wav', out.astype(np.float32), SR)
fin = f'/home/claude/el/final/{key}_el.mp4'; os.makedirs('/home/claude/el/final', exist_ok=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',bed_mp4,'-i',f'out/{name}/final.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',fin+'.part.mp4'],check=True)
os.replace(fin+'.part.mp4', fin); print(key, 'ok, accord texte min', round(worst,2))
