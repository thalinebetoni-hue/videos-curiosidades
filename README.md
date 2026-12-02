# Vídeos de curiosidades (TikTok)

Gerador automático de vídeos narrados de "fato curioso" em português, no estilo tirinha desenhada à mão.
Tudo grátis e local: roteiro (escrito pelo Claude), narração (Kokoro), legendas sincronizadas (faster-whisper),
desenhos 2D feitos por código e montagem (ffmpeg).

## Como usar
```bash
./setup.sh
HF_HUB_DISABLE_XET=1 python3 make_video.py stories/mel.json out/mel.mp4
```

- `stories/*.json` — um roteiro por vídeo (texto de cada cena + descrição visual).
- `art_hand.py` / `art.py` — biblioteca de personagens e objetos.
- `style_hand.py` — efeito de traço à mão, textura de lápis, borda de adesivo e papel.
- `.claude/skills/story-video/SKILL.md` — manual do agente (como escolher tema, escrever e montar cenas).
- `videos/` — vídeos já gerados.

Fontes: Anton e Luckiest Guy (SIL Open Font License, via Google Fonts).
