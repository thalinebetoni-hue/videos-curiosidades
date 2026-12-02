"""Hand-drawn post-processing: wobbly lines, crayon grain, cream sticker border, paper bg."""
import numpy as np
from PIL import Image, ImageFilter

rng = np.random.default_rng(7)

def _smooth_noise(h, w, scale, seed):
    r = np.random.default_rng(seed)
    small = r.standard_normal((max(2, h // scale), max(2, w // scale))).astype(np.float32)
    im = Image.fromarray(((small - small.min()) / (np.ptp(small) + 1e-6) * 255).astype(np.uint8))
    return np.asarray(im.resize((w, h), Image.BICUBIC), np.float32) / 255 - 0.5

def wobble(img, amp=3.0, seed=1):
    a = np.asarray(img)
    h, w = a.shape[:2]
    dx = _smooth_noise(h, w, 18, seed) * 2 * amp
    dy = _smooth_noise(h, w, 18, seed + 1) * 2 * amp
    yy, xx = np.mgrid[0:h, 0:w]
    sx = np.clip(xx + dx, 0, w - 1).astype(int)
    sy = np.clip(yy + dy, 0, h - 1).astype(int)
    return Image.fromarray(a[sy, sx])

def grain(img, strength=0.13, seed=3):
    a = np.asarray(img).astype(np.float32)
    h, w = a.shape[:2]
    fine = rng.standard_normal((h, w)).astype(np.float32)
    streak = _smooth_noise(h, w, 3, seed)  # crayon streaks
    n = 1 - strength * (0.6 * np.clip(fine, -2, 2) / 2 + 0.8 * streak)
    a[..., :3] = np.clip(a[..., :3] * n[..., None], 0, 255)
    return Image.fromarray(a.astype(np.uint8))

def sticker(img, border=12, color=(244, 233, 214)):
    alpha = img.getchannel("A")
    pad = border + 4
    big = Image.new("RGBA", (img.width + 2 * pad, img.height + 2 * pad), (0, 0, 0, 0))
    al = Image.new("L", big.size, 0); al.paste(alpha, (pad, pad))
    dil = al.filter(ImageFilter.MaxFilter(border * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2))
    base = Image.new("RGBA", big.size, color + (0,)); base.putalpha(dil)
    big.alpha_composite(base)
    big.alpha_composite(img, (pad, pad))
    return big

def hand(img, border=True, seed=1):
    out = grain(wobble(img, 2.5, seed), 0.14, seed)
    return sticker(out) if border else out

def paper(img, seed=5):
    """Paper texture over a background."""
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    h, w = a.shape[:2]
    n = rng.standard_normal((h, w)).astype(np.float32) * 6 + _smooth_noise(h, w, 40, seed) * 22
    a = np.clip(a + n[..., None], 0, 255)
    return Image.fromarray(a.astype(np.uint8)).convert("RGBA")
