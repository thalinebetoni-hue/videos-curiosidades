#!/usr/bin/env python3
"""Story video generator: script JSON -> narration (Kokoro, free) -> word timings
(faster-whisper) -> animated flat-2D scenes + karaoke captions -> MP4 (1080x1920).

usage: python3 make_video.py stories/mar_salgado.json [out.mp4]
"""
import io, json, math, os, re, subprocess, sys, unicodedata, difflib
import numpy as np
import soundfile as sf
import cairosvg
from PIL import Image, ImageDraw, ImageFont

import art

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
SR = 24000
GAP = 0.22                         # silence between scenes (s)
CAP_Y = 1530                       # caption centre
FONT_CAP = os.path.join(ROOT, "fonts/Anton.ttf")
FONT_FUN = os.path.join(ROOT, "fonts/LuckiestGuy.ttf")
YELLOW = (255, 214, 0)
INK = (43, 33, 64)
HAND = False
PILL_COLORS = ["#ff4d6d", "#7e57c2", "#26a69a", "#ff9800", "#1e88e5", "#43a047"]


# ------------------------------------------------------------------ audio
def tts(scenes, voice, speed):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(ROOT, "models/kokoro-v1.0.onnx"), os.path.join(ROOT, "models/voices-v1.0.bin"))
    chunks, spans, t = [], [], 0.35
    chunks.append(np.zeros(int(0.35 * SR), np.float32))
    for sc in scenes:
        a, sr = k.create(sc["text"], voice=voice, speed=speed, lang="pt-br")
        assert sr == SR
        a = trim(a)
        spans.append((t, t + len(a) / SR))
        chunks.append(a.astype(np.float32))
        chunks.append(np.zeros(int(GAP * SR), np.float32))
        t += len(a) / SR + GAP
    chunks.append(np.zeros(int(0.6 * SR), np.float32))
    return np.concatenate(chunks), spans


def trim(a, thr=0.01):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    return a[max(0, idx[0] - 600): idx[-1] + 1800]


def norm(w):
    w = unicodedata.normalize("NFKD", w.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in w if not unicodedata.combining(c)))


def word_times(audio, spans, scenes):
    """Per scene: list of (word, start, end) in absolute seconds."""
    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8")
    out = []
    for (s0, s1), sc in zip(spans, scenes):
        words = sc["text"].split()
        seg = audio[int(s0 * SR): int(s1 * SR)]
        res, _ = model.transcribe(seg, language="pt", word_timestamps=True, beam_size=1,
                                  initial_prompt=sc["text"])
        ww = [(w.word.strip(), w.start, w.end) for r in res for w in (r.words or [])]
        times = [None] * len(words)
        a = [norm(w) for w in words]
        b = [norm(w[0]) for w in ww]
        for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
            for i in range(blk.size):
                times[blk.a + i] = (ww[blk.b + i][1], ww[blk.b + i][2])
        dur = s1 - s0
        # interpolate gaps by character length
        known = [(-1, 0.0)] + [(i, times[i][0]) for i in range(len(words)) if times[i]] + [(len(words), dur)]
        for (ia, ta), (ib, tb) in zip(known, known[1:]):
            gap = list(range(ia + 1, ib))
            if not gap:
                continue
            start = times[ia][1] if ia >= 0 and times[ia] else ta
            L = sum(len(words[i]) + 1 for i in gap)
            c = start
            for i in gap:
                d = (tb - start) * (len(words[i]) + 1) / max(L, 1)
                times[i] = (c, c + d)
                c += d
        out.append([(w, s0 + t[0], s0 + t[1]) for w, t in zip(words, times)])
        print(f"  aligned scene: {sum(1 for x in a if x in b)}/{len(a)} words matched")
    return out


def sfx(kind, sr=SR):
    t = np.arange(int(sr * (0.12 if kind == "pop" else 0.28))) / sr
    if kind == "pop":
        f = 900 * np.exp(-t * 18) + 300
        y = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 30)
        return (y * 0.18).astype(np.float32)
    # whoosh: filtered noise swell
    n = np.random.default_rng(1).standard_normal(len(t))
    n = np.convolve(n, np.ones(30) / 30, mode="same")
    env = np.sin(np.pi * t / t[-1]) ** 2
    return (n * env * 0.25).astype(np.float32)


# ------------------------------------------------------------------ drawing
def svg_img(svg):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGBA")


def ease_out_back(x):
    x = min(max(x, 0), 1)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def ease_out(x):
    x = min(max(x, 0), 1)
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = min(max(x, 0), 1)
    return 3 * x * x - 2 * x * x * x


RIVER_RAW = [(820, 520), (720, 640), (770, 760), (600, 850), (430, 930), (480, 1040), (320, 1140), (260, 1260)]
RIVER = [(art.mapx(x), art.mapy(y)) for x, y in RIVER_RAW]


def along(path, u):
    seg = [math.dist(a, b) for a, b in zip(path, path[1:])]
    d = u * sum(seg)
    for (a, b), L in zip(zip(path, path[1:]), seg):
        if d <= L:
            r = d / L
            return a[0] + (b[0] - a[0]) * r, a[1] + (b[1] - a[1]) * r
        d -= L
    return path[-1]


def sprite_state(sp, t):
    """t = seconds since scene start. Returns dict or None (hidden)."""
    lt = t - sp.delay
    if lt < 0:
        return None
    x, y, s, rot, alpha, sx, sy, reveal = sp.x, sp.y, sp.scale, sp.rot, 1.0, 1.0, 1.0, 1.0
    for a in sp.anims:
        if a == "pop":
            s *= ease_out_back(lt / 0.35)
        elif a == "fade":
            alpha *= min(1, lt / 0.3)
        elif a == "bob":
            y += math.sin(2 * math.pi * lt / 1.6) * 10
        elif a == "sway":
            rot += math.sin(2 * math.pi * lt / 2.0) * 6
        elif a == "rain":
            y += (lt * 420) % 70 - 35
        elif a == "squash":
            k = math.sin(2 * math.pi * lt / 0.9) * 0.04
            sx *= 1 + k; sy *= 1 - k
        elif a == "stamp":
            p = ease_out(lt / 0.22)
            s *= 2.2 - 1.2 * p
            alpha *= p
            rot += -6
        elif a == "slide_l":
            x -= (1 - ease_out(lt / 0.45)) * 800
        elif a == "slide_r":
            x += (1 - ease_out(lt / 0.45)) * 800
        elif a == "pulse":
            s *= 1 + 0.06 * math.sin(2 * math.pi * lt / 0.8)
        elif a == "move_to":
            p = ease_in_out((lt - 0.3) / 1.2)
            x += sp.dx * p; y += sp.dy * p
        elif a == "shake":
            x += math.sin(lt * 45) * 5
        elif a == "fall":
            y += lt * 90
            alpha *= max(0, 1 - lt / 3)
        elif a == "pop_from_rock":
            p = ease_out(lt / 0.55)
            x = 540 + (sp.x - 540) * p
            y = art.mapy(1080) + (sp.y - art.mapy(1080)) * p
            s *= 0.3 + 0.7 * ease_out_back(lt / 0.55)
        elif a == "path_river":
            x, y = along(RIVER, (lt / 3.2) % 1.0)
            s *= ease_out_back(lt / 0.3)
        elif a == "spin_slow":
            rot += lt * 18
        elif a == "spin_tiny":
            rot += math.sin(lt * 1.5) * 5
        elif a == "rise_loop":
            u = (lt % 1.8) / 1.8
            y -= u * 380
            alpha *= math.sin(math.pi * u)
        elif a == "flip":
            rot += 180 * ease_in_out((lt - 1.0) / 0.5)
        elif a == "grow":
            reveal = ease_out(lt / 1.4)
    return dict(x=x, y=y, s=s, rot=rot, alpha=alpha, sx=sx, sy=sy, reveal=reveal)


def draw_sprite(frame, img, st):
    if st["alpha"] <= 0.01 or st["s"] <= 0.02:
        return
    im = img
    if st["reveal"] < 1:
        h = max(1, int(im.height * st["reveal"]))
        canvas = Image.new("RGBA", im.size, (0, 0, 0, 0))
        canvas.paste(im.crop((0, im.height - h, im.width, im.height)), (0, im.height - h))
        im = canvas
    w = max(1, int(im.width * st["s"] * st["sx"]))
    h = max(1, int(im.height * st["s"] * st["sy"]))
    if (w, h) != im.size:
        im = im.resize((w, h), Image.BILINEAR)
    if abs(st["rot"]) > 0.3:
        im = im.rotate(-st["rot"], resample=Image.BILINEAR, expand=True)
    if st["alpha"] < 1:
        a = im.getchannel("A").point(lambda v: int(v * st["alpha"]))
        im.putalpha(a)
    frame.alpha_composite(im, (int(st["x"] - im.width / 2), int(st["y"] - im.height / 2))) if (
        0 <= int(st["x"] - im.width / 2) and 0 <= int(st["y"] - im.height / 2)) else safe_paste(frame, im, st)


def safe_paste(frame, im, st):
    frame.paste(im, (int(st["x"] - im.width / 2), int(st["y"] - im.height / 2)), im)


_fonts = {}


def font(path, size):
    k = (path, size)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(path, size)
    return _fonts[k]


def caption_groups(words, max_chars=13, max_words=3):
    groups, cur = [], []
    for w in words:
        test = " ".join(x[0] for x in cur + [w])
        if cur and (len(test) > max_chars or len(cur) >= max_words or cur[-1][0][-1] in ",.?!"):
            groups.append(cur); cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    return groups


def draw_caption(frame, group, t, g_start):
    words = [w[0].upper() for w in group]
    p = ease_out_back((t - g_start) / 0.18)
    size = int(118 * (0.75 + 0.25 * p))
    f = font(FONT_CAP, size)
    d = ImageDraw.Draw(frame)
    space = size * 0.25
    widths = [d.textlength(w, font=f) for w in words]
    total = sum(widths) + space * (len(words) - 1)
    if total > W - 120:  # shrink long captions to fit
        size = int(size * (W - 120) / total)
        f = font(FONT_CAP, size)
        space = size * 0.25
        widths = [d.textlength(w, font=f) for w in words]
        total = sum(widths) + space * (len(words) - 1)
    x = W / 2 - total / 2
    cur = max([k for k, w in enumerate(group) if w[1] <= t + 0.03] or [0])
    for k, ((w, ws, we), txt, wd) in enumerate(zip(group, words, widths)):
        col = YELLOW if k == cur else (255, 255, 255)
        d.text((x, CAP_Y), txt, font=f, fill=col, anchor="lm", stroke_width=max(6, size // 13), stroke_fill=INK)
        x += wd + space


def draw_pill(frame, text, color, t):
    p = ease_out_back(t / 0.3)
    if p <= 0:
        return
    f = font(FONT_FUN, 54)
    d = ImageDraw.Draw(frame)
    tw = d.textlength(text, font=f)
    w, h = tw + 70, 96
    layer = Image.new("RGBA", (int(w) + 20, h + 20), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((10, 10, 10 + w, 10 + h), radius=h // 2, fill=color, outline=INK, width=6)
    ld.text((10 + w / 2, 10 + h / 2 + 4), text, font=f, fill="white", anchor="mm")
    if p != 1:
        layer = layer.resize((max(1, int(layer.width * p)), max(1, int(layer.height * p))), Image.BILINEAR)
    frame.alpha_composite(layer, (int(W / 2 - layer.width / 2), int(300 - layer.height / 2)))


def draw_headline(frame, text, t):
    p = ease_out_back(t / 0.35)
    if p <= 0:
        return
    f = font(FONT_FUN, int(112 * p) or 1)
    d = ImageDraw.Draw(frame)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        d.text((W / 2, 250 + i * 125), ln, font=f, fill=YELLOW if i == len(lines) - 1 else "white",
               anchor="mm", stroke_width=12, stroke_fill=INK)


# ------------------------------------------------------------------ main
def main(story_path, out_path):
    global INK, PILL_COLORS, HAND
    story = json.load(open(story_path))
    if story.get("style") == "hand":
        import style_hand
        art.use_hand_style()
        HAND = True
        INK = (91, 58, 43)
        PILL_COLORS = ["#d9776b", "#8a7bc0", "#5fa79b", "#e3a04f", "#6b93c9", "#7aa860"]
    scenes = story["scenes"]
    work = os.path.join(ROOT, "work")
    os.makedirs(work, exist_ok=True)

    print("1/4 narração...")
    audio, spans = tts(scenes, story.get("voice", "pm_alex"), story.get("speed", 1.1))
    total = len(audio) / SR
    print(f"   duração: {total:.1f}s")

    print("2/4 alinhando legendas...")
    wt = word_times(audio, spans, scenes)

    # scene boundaries: each scene visible from its narration start until next starts
    starts = [0.0] + [spans[i][0] - 0.05 for i in range(1, len(spans))]
    ends = starts[1:] + [total]

    # SFX mix
    mix = audio.copy()
    def add(sig, at):
        i = int(at * SR)
        j = min(len(mix), i + len(sig))
        if i < len(mix):
            mix[i:j] += sig[: j - i]
    for i, st in enumerate(starts):
        if i:
            add(sfx("whoosh") * 0.8, st - 0.12)

    print("3/4 desenhando cenas...")
    built = []
    for i, sc in enumerate(scenes):
        b, sprites = art.scene(sc["visual"])
        bimg = svg_img(b)
        simgs = []
        for sp in sprites:
            im = svg_img(sp.to_svg_doc())
            if sp.auto:
                bb = im.getchannel("A").getbbox()
                if bb:
                    im = im.crop(bb)
                    # keep the drawing's origin at (x,y): shift by bbox centre offset
                    sp.x += (bb[0] + bb[2]) / 2 - sp.w / 2
                    sp.y += (bb[1] + bb[3]) / 2 - sp.h / 2
            simgs.append((sp, im))
        if HAND:
            import style_hand
            bimg = style_hand.paper(style_hand.grain(bimg, 0.05, i))
            nob = ("rain", "rise_loop", "fall", "fade")
            simgs = [(sp, style_hand.hand(im, border=not any(a in nob for a in sp.anims), seed=i * 10 + k))
                     for k, (sp, im) in enumerate(simgs)]
        for sp in sprites:
            if any(a in ("pop", "stamp", "pop_from_rock") for a in sp.anims):
                add(sfx("pop") * 0.6, starts[i] + sp.delay)
        built.append((bimg, simgs))

    mix = np.clip(mix, -1, 1)
    wav = os.path.join(work, "mix.wav")
    sf.write(wav, mix, SR)

    print("4/4 renderizando vídeo...")
    nfr = int(math.ceil(total * FPS))
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out_path],
        stdin=subprocess.PIPE)
    groups = [caption_groups(w) for w in wt]
    for n in range(nfr):
        t = n / FPS
        i = max(k for k in range(len(starts)) if starts[k] <= t)
        lt = t - starts[i]
        bimg, simgs = built[i]
        frame = bimg.copy()
        for sp, im in sorted(simgs, key=lambda x: x[0].z):
            st = sprite_state(sp, lt)
            if st:
                draw_sprite(frame, im, st)
        # camera: punch-in at cut + slow push
        dur = ends[i] - starts[i]
        z = 1.0 + 0.04 * (lt / max(dur, 0.1)) + 0.07 * (1 - ease_out(lt / 0.25))
        if z > 1.001:
            cw, ch = W / z, H / z
            frame = frame.crop((int((W - cw) / 2), int((H - ch) / 2 * 0.8), int((W + cw) / 2),
                                int((H - ch) / 2 * 0.8 + ch))).resize((W, H), Image.BILINEAR)
        sc = scenes[i]
        if sc.get("headline"):
            draw_headline(frame, sc["headline"], lt)
        elif sc.get("label"):
            draw_pill(frame, sc["label"], PILL_COLORS[i % len(PILL_COLORS)], lt - 0.15)
        # caption
        cur = None
        for g in groups[i]:
            if g[0][1] - 0.05 <= t:
                cur = g
        if cur and t <= cur[-1][2] + 0.6:
            draw_caption(frame, cur, t, cur[0][1] - 0.05)
        ff.stdin.write(frame.convert("RGB").tobytes())
        if n % 150 == 0:
            print(f"   {n}/{nfr}")
    ff.stdin.close()
    ff.wait()
    print("pronto:", out_path)


if __name__ == "__main__":
    sp = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "out", os.path.splitext(os.path.basename(sp))[0] + ".mp4")
    main(sp, out)
