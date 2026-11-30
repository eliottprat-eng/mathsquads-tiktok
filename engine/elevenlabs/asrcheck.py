"""Vérifie la prononciation : transcrit l'audio avec Whisper et compare au texte attendu."""
import sys, re, difflib, unicodedata
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
import sherpa_onnx as s
from num2words import num2words

import os
W = os.path.join(os.environ.get("MSQ_ASSETS", os.path.expanduser("~/msq-assets")), "whisper", "sherpa-onnx-whisper-small")
_R = None


def rec():
    global _R
    if _R is None:
        _R = s.OfflineRecognizer.from_whisper(encoder=f"{W}/small-encoder.int8.onnx", decoder=f"{W}/small-decoder.int8.onnx",
                                              tokens=f"{W}/small-tokens.txt", language="fr", task="transcribe", num_threads=os.cpu_count() or 2)
    return _R


def norm(t):
    t = t.lower().replace("’", "'")
    t = re.sub(r"(\d+),(\d+)", lambda m: num2words(float(m.group(1) + "." + m.group(2)), lang="fr"), t)
    t = re.sub(r"\d+", lambda m: num2words(int(m.group()), lang="fr"), t)
    t = t.replace("%", " pour cent").replace("€", " euros").replace("-", " ")
    t = unicodedata.normalize("NFC", t)
    return re.findall(r"[a-zàâäéèêëïîôöùûüç']+", t)


def transcribe(x, sr):
    if sr != 16000: x = resample_poly(x, 16000, sr)
    st = rec().create_stream()
    if st.has_option('max_tokens_per_second'): st.set_option('max_tokens_per_second', '30')
    st.accept_waveform(16000, x.astype(np.float32)); rec().decode_stream(st)
    return st.result.text.strip()


def check(expected, x, sr):
    heard = transcribe(x, sr)
    a, b = norm(expected), norm(heard)
    bad = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b).get_opcodes():
        if op != "equal": bad.append((" ".join(a[i1:i2]), " ".join(b[j1:j2])))
    return heard, bad


if __name__ == "__main__":
    x, sr = sf.read(sys.argv[1]); heard, bad = check(sys.argv[2], x, sr)
    print("ENTENDU :", heard); print("ÉCARTS :", bad)
