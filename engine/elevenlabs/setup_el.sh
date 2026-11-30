#!/usr/bin/env bash
# Dépendances de la chaîne voix ElevenLabs (en plus de ../setup.sh) : Whisper (contrôle), loudness.
set -euo pipefail
A="${MSQ_ASSETS:-$HOME/msq-assets}"; mkdir -p "$A/whisper"
pip install --break-system-packages -q sherpa-onnx num2words pyloudnorm soundfile scipy numpy
cd "$A/whisper"
if [ ! -s sherpa-onnx-whisper-small/small-encoder.int8.onnx ]; then
  curl -sSL --retry 3 -o w.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2
  tar xjf w.tar.bz2 && rm w.tar.bz2
fi
echo "OK : Whisper dans $A/whisper"
