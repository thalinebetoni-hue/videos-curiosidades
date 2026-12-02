---
name: story-video
description: Make a narrated TikTok "fato curioso" video (PT-BR) in the approved hand-drawn comic style. Use when the user asks for new story/curiosity videos.
---

# Story video agent

One agent does everything: pick topic -> write script -> describe scenes -> render.

## Setup (fresh container)
```
pip install kokoro-onnx soundfile faster-whisper cairosvg fonttools brotli huggingface_hub numpy pillow
mkdir -p ~/.fonts && cp fonts/*.ttf ~/.fonts/ && fc-cache -f
HF_HUB_DISABLE_XET=1 python3 -c "from huggingface_hub import hf_hub_download as d; [d('fastrtc/kokoro-onnx',f,local_dir='models') for f in ['kokoro-v1.0.onnx','voices-v1.0.bin']]"
```
Render: `HF_HUB_DISABLE_XET=1 python3 make_video.py stories/<nome>.json out/<nome>.mp4` (~2-3 min).

## Approved style (user said "assim ficou bom")
`"style": "hand"` — brown wobbly ink, crayon grain, cream sticker border, paper bg, pastel colours,
Peanuts-like kids. Voice `pm_alex`, speed 1.08. Target 60-70 s (~200-230 words, 14-17 scenes).

## Script rules
- Scene 1: hook question + `headline` (2 short lines, 2nd line shown yellow).
- One idea per scene, 1 sentence, new visual every 2-5 s. `label` = short key phrase pill (optional).
- Facts must be true; hedge theories ("uma das teorias"). Add safety notes when relevant.
- Last scene: CTA ("Manda pra...", "Comenta aí...").
- Topics already done: mar salgado, mel, bocejo, cebola, gato, soluço, cócegas, pipoca.

## Scene spec (`visual` object)
`{"bg": azul|rosa|roxo|verde|laranja|amarelo|noite|agua|lilas|areia|#hex, "ground": floor|grass|sea|none,
  "floor": "#hex", "els": [ {"p": prop, "a": {args}, "x":, "y":, "anim": [...], "d": delay_s, "to": [dx,dy], "z":} ]}`
Canvas 1080x1920. Pill at y≈300, headline y 250-375, art zone y 420-1320, ground line y=1330,
caption y=1530. (x,y) = drawing origin. Kid feet: y ≈ 1330 - 255*s (s=1.3 -> y 1000).

Props (`a` args, all take `s` scale) — also: cat(mood,pose=sit|spread,color), onion(mood,half), knife, eye(tears), gas(color), fridge, ear, window, trophy, lungs(mood), feather, kernel(mood), popcorn(mood), pot, mouse(mood). Extra mood: laugh.
kid(mood, who=boy|girl, arms=down|up|point, shirt, pants) · honey(mood, crystals) · bee · pyramid ·
microbe(mood,color) · xmark · check · magnifier · brain(mood,color) · thermometer(level 0-1,color) ·
dog(mood) · zzz · bulb · clock(h,m) · baby(mood) · bubble(text) · bigtext(text,color) · heart · bed ·
moon · star · cloud(mood) · sun(mood) · rock(mood) · drop(mood,color) · salt(mood) · atom(label,color) ·
mountain · tree · glass · badge(text,color,font) · question · exclaim · hourglass · bottle · earth ·
building(floors) · phone · share_icon · rain · steam · particles · arrow_up · salt_pile(label)
Moods: happy, happy_closed, love, sad, worried, wow, neutral, yawn (kid/dog/baby).
Anims: pop, fade, bob, sway, squash, stamp, shake, fall, slide_l, slide_r, pulse, move_to (uses "to"),
spin_slow, spin_tiny, rise_loop, flip, grow, rain.

New prop needed? Add a function to art_hand.py (hand style, INK outline, drawn around (0,0)) and register
it in art.registry(). Always preview scenes (contact sheet) before the full render and check for clipping/overlap.
