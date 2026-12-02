#!/usr/bin/env bash
# Instala tudo que o gerador precisa (rodar uma vez por ambiente novo).
set -e
cd "$(dirname "$0")"
pip install -q kokoro-onnx soundfile faster-whisper cairosvg fonttools brotli huggingface_hub numpy pillow
mkdir -p ~/.fonts && cp fonts/*.ttf ~/.fonts/ && fc-cache -f >/dev/null
export HF_HUB_DISABLE_XET=1
python3 -c "from huggingface_hub import hf_hub_download as d; [d('fastrtc/kokoro-onnx', f, local_dir='models') for f in ['kokoro-v1.0.onnx', 'voices-v1.0.bin']]"
echo "pronto"
