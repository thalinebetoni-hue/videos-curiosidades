"""Flat 2D cartoon art drawn as SVG. Every sprite is drawn centred on (0,0).

A scene = background SVG (1080x1920) + a list of Sprite objects that the
renderer animates (pop-in, bob, sway, slide, rise...).
"""
import math, random

W, H = 1080, 1920
OUT = "#2b2140"          # outline colour used everywhere (cartoon ink)
HAND = False             # hand-drawn comic style (set by use_hand_style())
CREAM = (246, 238, 226)
SW = 7                   # outline width


# layout stretch: art was laid out for y 200-1250; push it to fill y 200-1450
ZX, ZY, ZS, CY = 1.10, 1.25, 1.25, 520


def mapx(x):
    return 540 + (x - 540) * ZX


def mapy(y):
    return CY + (y - CY) * ZY


class Sprite:
    def __init__(self, svg, w, h, x, y, anims=("pop",), delay=0.0, scale=1.0, z=0, rot=0.0, raw=False):
        self.svg, self.w, self.h = svg, w, h
        self.auto = raw          # raw = spec scene: exact coords, auto-cropped bbox
        if raw:
            self.x, self.y = x, y
        else:
            self.x, self.y = mapx(x), mapy(y)
            scale *= ZS
        self.anims = list(anims)
        self.delay = delay      # seconds after scene start
        self.scale = scale
        self.z = z
        self.rot = rot

    def to_svg_doc(self):
        w, h = self.w, self.h
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
                f'viewBox="{-w/2} {-h/2} {w} {h}">{self.svg}</svg>')


# ---------------------------------------------------------------- helpers
def doc(body, w=W, h=H):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'


def stripes(color="#ffffff", op=0.07, gap=90, width=40):
    s = []
    for i in range(-H, W + H, gap):
        s.append(f'<polygon points="{i},0 {i+width},0 {i+width-H*0.6},{H} {i-H*0.6},{H}" fill="{color}" opacity="{op}"/>')
    return "".join(s)


def bokeh(seed=1, n=9, color="#ffffff", op=0.10):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(0,W)}" cy="{r.randint(0,1250)}" r="{r.randint(60,190)}" fill="{color}" opacity="{op}"/>' for _ in range(n))


def _pastel(hexc, k=0.62):
    c = tuple(int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % tuple(int(a * (1 - k) + b * k) for a, b in zip(c, CREAM))


def bg(top, bottom, seed=1, extra="", floor=None, floor_y=1230, stripes_on=True):
    """Gradient bg + diagonal stripes + soft circles (like the reference)."""
    if HAND:
        top, bottom = _pastel(top), _pastel(bottom, 0.5)
        floor = _pastel(floor, 0.45) if floor else None
        stripes_on = False
    g = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs>'
         f'<rect width="{W}" height="{H}" fill="url(#g)"/>')
    body = (g + ("" if HAND else bokeh(seed)) + (stripes() if stripes_on else "") +
            f'<g transform="translate(540,{CY}) scale({ZX},{ZY}) translate(-540,{-CY})">{extra}</g>')
    floor_y = mapy(floor_y)
    if floor:
        body += f'<rect x="0" y="{floor_y}" width="{W}" height="{H-floor_y}" fill="{floor}"/>'
        body += f'<rect x="0" y="{floor_y}" width="{W}" height="14" fill="#000" opacity="0.08"/>' if not HAND else \
            f'<path d="M -10,{floor_y} L {W+10},{floor_y}" stroke="{OUT}" stroke-width="6"/>'
    return doc(body)


def sea_band(y, c1="#2f9be8", c2="#1b6fc4", amp=22, foam=True):
    """Wavy sea from y down to bottom of canvas."""
    if HAND:
        c1, c2 = "#7db7e3", "#5f9fd4"
    pts = []
    for i in range(0, W + 61, 60):
        pts.append(f"Q {i+30},{y - amp if (i//60)%2==0 else y + amp} {i+60},{y}")
    p = f"M -60,{y} " + " ".join(pts) + f" L {W+60},{H} L -60,{H} Z"
    s = f'<path d="{p}" fill="{c1}"/>'
    s += f'<rect x="0" y="{y+120}" width="{W}" height="{H}" fill="{c2}" opacity="0.6"/>'
    if foam:
        for i in range(40, W, 160):
            s += f'<path d="M {i},{y+60} q 25,-18 50,0" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" opacity="0.7"/>'
    return s


def face(cx=0, cy=0, s=1.0, mood="happy", look=(0, 0)):
    """Cute face. mood: happy | wow | worried | smug | sleepy | guilty"""
    ex, ey, r = 34 * s, -6 * s, 15 * s
    lx, ly = look[0] * 5 * s, look[1] * 5 * s
    f = ""
    if mood == "sleepy":
        for sx in (-1, 1):
            f += f'<path d="M {cx+sx*ex-14*s},{cy+ey} q {14*s},{12*s} {28*s},0" stroke="{OUT}" stroke-width="{6*s}" fill="none" stroke-linecap="round"/>'
    else:
        for sx in (-1, 1):
            f += f'<ellipse cx="{cx+sx*ex}" cy="{cy+ey}" rx="{r}" ry="{r*1.25}" fill="#fff" stroke="{OUT}" stroke-width="{4*s}"/>'
            f += f'<circle cx="{cx+sx*ex+lx}" cy="{cy+ey+ly+2*s}" r="{r*0.62}" fill="{OUT}"/>'
            f += f'<circle cx="{cx+sx*ex+lx+4*s}" cy="{cy+ey+ly-3*s}" r="{r*0.22}" fill="#fff"/>'
        if mood in ("worried", "guilty"):
            for sx in (-1, 1):
                f += f'<path d="M {cx+sx*(ex+18*s)},{cy+ey-30*s} L {cx+sx*(ex-14*s)},{cy+ey-24*s if mood=="guilty" else cy+ey-38*s}" stroke="{OUT}" stroke-width="{5*s}" stroke-linecap="round"/>'
    # blush
    for sx in (-1, 1):
        f += f'<ellipse cx="{cx+sx*(ex+16*s)}" cy="{cy+20*s}" rx="{13*s}" ry="{7*s}" fill="#ff7b9c" opacity="0.55"/>'
    # mouth
    if mood == "wow":
        f += f'<ellipse cx="{cx}" cy="{cy+28*s}" rx="{11*s}" ry="{15*s}" fill="{OUT}"/>'
    elif mood == "worried":
        f += f'<path d="M {cx-16*s},{cy+34*s} q {16*s},{-14*s} {32*s},0" stroke="{OUT}" stroke-width="{5*s}" fill="none" stroke-linecap="round"/>'
    elif mood == "guilty":
        f += f'<path d="M {cx-18*s},{cy+28*s} q {9*s},{-7*s} {18*s},0 q {9*s},{7*s} {18*s},0" stroke="{OUT}" stroke-width="{5*s}" fill="none" stroke-linecap="round"/>'
    elif mood == "smug":
        f += f'<path d="M {cx-16*s},{cy+24*s} q {22*s},{14*s} {34*s},{-6*s}" stroke="{OUT}" stroke-width="{5*s}" fill="none" stroke-linecap="round"/>'
    else:
        f += (f'<path d="M {cx-20*s},{cy+20*s} q {20*s},{26*s} {40*s},0 z" fill="{OUT}"/>'
              f'<path d="M {cx-9*s},{cy+33*s} q {9*s},{6*s} {18*s},0" fill="#ff6f8e"/>')
    return f


# ---------------------------------------------------------------- characters / props
def drop(s=1.0, mood="happy", color="#4fc3f7", face_on=True):
    p = f"M 0,{-120*s} C {60*s},{-40*s} {95*s},{10*s} {95*s},{50*s} A {95*s},{95*s} 0 0 1 {-95*s},{50*s} C {-95*s},{10*s} {-60*s},{-40*s} 0,{-120*s} Z"
    g = f'<path d="{p}" fill="{color}" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>'
    g += f'<ellipse cx="{-45*s}" cy="{-5*s}" rx="{14*s}" ry="{30*s}" fill="#fff" opacity="0.6" transform="rotate(25 {-45*s} {-5*s})"/>'
    if face_on:
        g += face(0, 55 * s, 0.85 * s, mood)
    return g


def cloud(s=1.0, mood="happy", color="#ffffff", face_on=True):
    g = ""
    circles = [(-110, 20, 70), (-40, -30, 95), (55, -20, 85), (120, 30, 60), (0, 40, 80)]
    for x, y, r in circles:
        g += f'<circle cx="{x*s}" cy="{y*s}" r="{r*s}" fill="{OUT}"/>'
    for x, y, r in circles:
        g += f'<circle cx="{x*s}" cy="{y*s}" r="{(r-SW)*s}" fill="{color}"/>'
    g += f'<rect x="{-165*s}" y="{40*s}" width="{330*s}" height="{40*s}" fill="{color}"/>'
    g += f'<path d="M {-170*s},{75*s} L {175*s},{75*s}" stroke="{OUT}" stroke-width="{SW*s}" stroke-linecap="round"/>'
    if face_on:
        g += face(0, 10 * s, 0.9 * s, mood)
    return g


def rain(s=1.0, n=7, color="#4fc3f7", seed=3):
    r = random.Random(seed)
    g = ""
    for i in range(n):
        x = (i - n / 2) * 45 * s + r.randint(-8, 8)
        y = r.randint(0, 120) * s
        g += f'<path d="M {x},{y} l {-10*s},{40*s}" stroke="{color}" stroke-width="{10*s}" stroke-linecap="round"/>'
    return g


def rock(s=1.0, mood="happy", color="#a7b0c2", face_on=True, cracks=0):
    p = (f"M {-150*s},{80*s} C {-170*s},{-10*s} {-110*s},{-110*s} {-20*s},{-115*s} "
         f"C {80*s},{-125*s} {160*s},{-60*s} {155*s},{40*s} C {150*s},{95*s} {100*s},{110*s} 0,{110*s} "
         f"C {-90*s},{112*s} {-140*s},{105*s} {-150*s},{80*s} Z")
    g = f'<path d="{p}" fill="{color}" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>'
    g += f'<path d="M {-100*s},{-60*s} q {30*s},{-30*s} {80*s},{-38*s}" stroke="#fff" stroke-width="{10*s}" fill="none" opacity="0.5" stroke-linecap="round"/>'
    g += f'<ellipse cx="{80*s}" cy="{60*s}" rx="{22*s}" ry="{12*s}" fill="#000" opacity="0.08"/>'
    for i in range(cracks):
        x0 = [-110, 100, 40, -60][i % 4] * s
        y0 = [-20, -40, 80, 70][i % 4] * s
        g += f'<path d="M {x0},{y0} l {18*s},{20*s} l {-10*s},{18*s} l {16*s},{16*s}" stroke="{OUT}" stroke-width="{5*s}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    if face_on:
        g += face(0, 5 * s, 1.0 * s, mood)
    return g


def sun(s=1.0, mood="smug", face_on=True):
    g = ""
    for i in range(12):
        a = i * 30
        g += (f'<rect x="{-14*s}" y="{-200*s}" width="{28*s}" height="{55*s}" rx="{14*s}" fill="#ffb300" '
              f'stroke="{OUT}" stroke-width="{5*s}" transform="rotate({a})"/>')
    g += f'<circle r="{130*s}" fill="#ffd54f" stroke="{OUT}" stroke-width="{SW*s}"/>'
    g += f'<circle cx="{-45*s}" cy="{-55*s}" r="{22*s}" fill="#fff" opacity="0.5"/>'
    if face_on:
        g += face(0, 10 * s, 1.15 * s, mood)
    # sunglasses for smug
    if mood == "smug":
        g += (f'<path d="M {-80*s},{-20*s} h {70*s} v {22*s} q {-35*s},{30*s} {-70*s},0 z" fill="{OUT}"/>'
              f'<path d="M {10*s},{-20*s} h {70*s} v {22*s} q {-35*s},{30*s} {-70*s},0 z" fill="{OUT}"/>'
              f'<rect x="{-12*s}" y="{-18*s}" width="{24*s}" height="{7*s}" fill="{OUT}"/>')
    return g


def salt(s=1.0, mood="happy", face_on=True):
    """Salt crystal cube with face."""
    a = 80 * s
    g = (f'<polygon points="{-a},{-a*0.55} 0,{-a*1.05} {a},{-a*0.55} 0,{-a*0.05}" fill="#ffffff" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>'
         f'<polygon points="{-a},{-a*0.55} 0,{-a*0.05} 0,{a*1.05} {-a},{a*0.55}" fill="#e3ecf7" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>'
         f'<polygon points="{a},{-a*0.55} 0,{-a*0.05} 0,{a*1.05} {a},{a*0.55}" fill="#c9d7ea" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>')
    if face_on:
        g += face(-a * 0.5, a * 0.35, 0.55 * s, mood)
    return g


def atom(label, color, s=1.0, mood="happy"):
    g = f'<circle r="{95*s}" fill="{color}" stroke="{OUT}" stroke-width="{SW*s}"/>'
    g += f'<circle cx="{-35*s}" cy="{-40*s}" r="{18*s}" fill="#fff" opacity="0.45"/>'
    g += face(0, -18 * s, 0.75 * s, mood)
    g += (f'<text x="0" y="{70*s}" font-family="Luckiest Guy" font-size="{52*s}" text-anchor="middle" '
          f'fill="#fff" stroke="{OUT}" stroke-width="{4*s}" paint-order="stroke">{label}</text>')
    return g


def mountain(s=1.0, color="#8d97ab", snow=True):
    g = f'<polygon points="{-260*s},{150*s} {-20*s},{-230*s} {250*s},{150*s}" fill="{color}" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>'
    g += f'<polygon points="{-20*s},{-230*s} {250*s},{150*s} {60*s},{150*s}" fill="#000" opacity="0.10"/>'
    if snow:
        g += f'<polygon points="{-20*s},{-230*s} {-85*s},{-128*s} {-50*s},{-110*s} {-20*s},{-140*s} {15*s},{-105*s} {45*s},{-130*s}" fill="#fff" stroke="{OUT}" stroke-width="{5*s}" stroke-linejoin="round"/>'
    return g


def tree(s=1.0):
    return (f'<rect x="{-12*s}" y="{20*s}" width="{24*s}" height="{70*s}" fill="#8d5a3b" stroke="{OUT}" stroke-width="{5*s}"/>'
            f'<circle cy="{-10*s}" r="{55*s}" fill="#4caf50" stroke="{OUT}" stroke-width="{6*s}"/>'
            f'<circle cx="{-18*s}" cy="{-28*s}" r="{14*s}" fill="#fff" opacity="0.3"/>')


def glass(s=1.0, water="#bfe9ff"):
    g = f'<path d="M {-85*s},{-140*s} L {-65*s},{140*s} L {65*s},{140*s} L {85*s},{-140*s} Z" fill="#ffffff" opacity="0.55" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>'
    g += f'<path d="M {-78*s},{-50*s} L {-65*s},{135*s} L {65*s},{135*s} L {78*s},{-50*s} Z" fill="{water}"/>'
    g += f'<path d="M {-55*s},{-120*s} L {-42*s},{110*s}" stroke="#fff" stroke-width="{12*s}" opacity="0.8" stroke-linecap="round"/>'
    g += f'<path d="M {-85*s},{-140*s} L {-65*s},{140*s} L {65*s},{140*s} L {85*s},{-140*s}" fill="none" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>'
    return g


def check(s=1.0, color="#43c463"):
    return (f'<circle r="{70*s}" fill="{color}" stroke="{OUT}" stroke-width="{SW*s}"/>'
            f'<path d="M {-32*s},{2*s} L {-8*s},{28*s} L {36*s},{-24*s}" stroke="#fff" stroke-width="{16*s}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def badge(text, color="#ff4d6d", s=1.0, font=64):
    w = max(160, len(text) * font * 0.62) * s
    return (f'<rect x="{-w/2}" y="{-55*s}" width="{w}" height="{110*s}" rx="{30*s}" fill="{color}" stroke="{OUT}" stroke-width="{SW*s}"/>'
            f'<text x="0" y="{24*s}" font-family="Luckiest Guy" font-size="{font*s}" text-anchor="middle" fill="#fff">{text}</text>')


def question(s=1.0):
    return (f'<circle r="{60*s}" fill="#ffd54f" stroke="{OUT}" stroke-width="{SW*s}"/>'
            f'<text x="0" y="{30*s}" font-family="Luckiest Guy" font-size="{90*s}" text-anchor="middle" fill="{OUT}">?</text>')


def exclaim(s=1.0):
    return (f'<polygon points="0,{-75*s} {75*s},{60*s} {-75*s},{60*s}" fill="#ffd54f" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>'
            f'<text x="0" y="{48*s}" font-family="Luckiest Guy" font-size="{80*s}" text-anchor="middle" fill="{OUT}">!</text>')


def arrow_up(s=1.0, color="#ffffff"):
    return f'<path d="M 0,{70*s} L 0,{-50*s} M {-30*s},{-20*s} L 0,{-60*s} L {30*s},{-20*s}" stroke="{color}" stroke-width="{14*s}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="0.9"/>'


def steam(s=1.0):
    return f'<path d="M 0,{80*s} q {-30*s},{-30*s} 0,{-60*s} q {30*s},{-30*s} 0,{-60*s}" stroke="#ffffff" stroke-width="{14*s}" fill="none" stroke-linecap="round" opacity="0.85"/>'


def particles(s=1.0, color="#c9d7ea", seed=5, n=10):
    r = random.Random(seed)
    g = ""
    for _ in range(n):
        x, y, a = r.randint(-120, 120) * s, r.randint(-60, 60) * s, r.randint(10, 22) * s
        g += f'<rect x="{x}" y="{y}" width="{a}" height="{a}" fill="{color}" stroke="{OUT}" stroke-width="{3*s}" transform="rotate({r.randint(0,90)} {x} {y})"/>'
    return g


def hourglass(s=1.0):
    return (f'<rect x="{-110*s}" y="{-185*s}" width="{220*s}" height="{30*s}" rx="{12*s}" fill="#8d5a3b" stroke="{OUT}" stroke-width="{SW*s}"/>'
            f'<rect x="{-110*s}" y="{155*s}" width="{220*s}" height="{30*s}" rx="{12*s}" fill="#8d5a3b" stroke="{OUT}" stroke-width="{SW*s}"/>'
            f'<path d="M {-85*s},{-155*s} L {85*s},{-155*s} L {10*s},0 L {85*s},{155*s} L {-85*s},{155*s} L {-10*s},0 Z" fill="#e8f6ff" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>'
            f'<path d="M {-50*s},{-100*s} L {50*s},{-100*s} L {6*s},{-10*s} L {-6*s},{-10*s} Z" fill="#ffd54f"/>'
            f'<path d="M {-70*s},{150*s} Q 0,{70*s} {70*s},{150*s} Z" fill="#ffd54f"/>'
            f'<path d="M 0,0 L 0,{120*s}" stroke="#ffd54f" stroke-width="{6*s}"/>')


def bottle(s=1.0):
    g = (f'<rect x="{-30*s}" y="{-250*s}" width="{60*s}" height="{40*s}" rx="{8*s}" fill="#4285f4" stroke="{OUT}" stroke-width="{SW*s}"/>'
         f'<path d="M {-28*s},{-210*s} L {-28*s},{-170*s} Q {-110*s},{-140*s} {-110*s},{-60*s} L {-110*s},{220*s} Q {-110*s},{250*s} {-80*s},{250*s} '
         f'L {80*s},{250*s} Q {110*s},{250*s} {110*s},{220*s} L {110*s},{-60*s} Q {110*s},{-140*s} {28*s},{-170*s} L {28*s},{-210*s} Z" '
         f'fill="#bfe9ff" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>'
         f'<path d="M {-108*s},{-20*s} L {108*s},{-20*s} L {108*s},{220*s} Q {108*s},{248*s} {80*s},{248*s} L {-80*s},{248*s} Q {-108*s},{248*s} {-108*s},{220*s} Z" fill="#4fc3f7" opacity="0.8"/>'
         f'<rect x="{-110*s}" y="{40*s}" width="{220*s}" height="{110*s}" fill="#fff" stroke="{OUT}" stroke-width="{5*s}"/>'
         f'<text x="0" y="{120*s}" font-family="Luckiest Guy" font-size="{72*s}" text-anchor="middle" fill="#1b6fc4">1 LITRO</text>'
         f'<path d="M {-80*s},{-100*s} L {-80*s},{200*s}" stroke="#fff" stroke-width="{14*s}" opacity="0.6" stroke-linecap="round"/>')
    return g


def salt_pile(s=1.0, label="35g"):
    g = f'<path d="M {-170*s},{90*s} Q {-120*s},{-60*s} 0,{-110*s} Q {120*s},{-60*s} {170*s},{90*s} Z" fill="#ffffff" stroke="{OUT}" stroke-width="{SW*s}" stroke-linejoin="round"/>'
    r = random.Random(9)
    for _ in range(18):
        x, y = r.randint(-120, 120) * s, r.randint(-40, 70) * s
        g += f'<rect x="{x}" y="{y}" width="{10*s}" height="{10*s}" fill="#c9d7ea"/>'
    g += f'<g transform="translate(0,{150*s})">{badge(label, "#ff4d6d", s*0.9, 70)}</g>'
    return g


def earth(s=1.0, salt_layer=False):
    g = f'<circle r="{230*s}" fill="#2f9be8" stroke="{OUT}" stroke-width="{SW*s}"/>'
    land = [
        f"M {-150*s},{-110*s} q {60*s},{-60*s} {120*s},{-20*s} q {30*s},{50*s} {-10*s},{90*s} q {-50*s},{20*s} {-60*s},{80*s} q {-40*s},{-10*s} {-60*s},{-60*s} q {-20*s},{-50*s} {10*s},{-90*s} z",
        f"M {40*s},{-160*s} q {90*s},{0} {130*s},{70*s} q {20*s},{60*s} {-30*s},{70*s} q {-40*s},{60*s} {-90*s},{40*s} q {10*s},{-60*s} {-30*s},{-80*s} q {-10*s},{-60*s} {20*s},{-100*s} z",
        f"M {-40*s},{90*s} q {50*s},{-20*s} {90*s},{20*s} q {10*s},{60*s} {-40*s},{80*s} q {-60*s},{-10*s} {-50*s},{-100*s} z",
    ]
    for p in land:
        g += f'<path d="{p}" fill="{"#f5f5f5" if salt_layer else "#6ccb5f"}" stroke="{OUT}" stroke-width="{5*s}" stroke-linejoin="round"/>'
    g += f'<circle cx="{-90*s}" cy="{-120*s}" r="{40*s}" fill="#fff" opacity="0.25"/>'
    g += face(0, 0, 1.2 * s, "wow") if salt_layer else ""
    return g


def building(s=1.0, floors=12):
    fh = 34 * s
    h = floors * fh
    g = f'<rect x="{-110*s}" y="{-h}" width="{220*s}" height="{h}" fill="#7e57c2" stroke="{OUT}" stroke-width="{SW*s}"/>'
    for i in range(floors):
        for j in range(4):
            g += f'<rect x="{(-90+j*48)*s}" y="{-h+i*fh+9*s}" width="{30*s}" height="{18*s}" fill="{"#ffe082" if (i*7+j*3)%5==0 else "#b39ddb"}"/>'
    g += f'<rect x="{-110*s}" y="{-h-20*s}" width="{220*s}" height="{20*s}" fill="#5e35b1" stroke="{OUT}" stroke-width="{SW*s}"/>'
    return g


def person(s=1.0, color="#ff7043", mood="wow"):
    if HAND:
        import art_hand
        m = {"happy": "happy", "wow": "wow"}.get(mood, mood)
        return f'<g transform="translate(0,{-35*s})">' + art_hand.kid(0.66 * s, m, "girl" if color == "#26a69a" else "boy", pants="#4f7cc0") + '</g>'
    return (f'<rect x="{-35*s}" y="{20*s}" width="{70*s}" height="{110*s}" rx="{30*s}" fill="{color}" stroke="{OUT}" stroke-width="{6*s}"/>'
            f'<circle cy="{-40*s}" r="{60*s}" fill="#f4c39a" stroke="{OUT}" stroke-width="{6*s}"/>'
            f'<path d="M {-60*s},{-50*s} q {10*s},{-70*s} {60*s},{-70*s} q {55*s},0 {60*s},{70*s} q {-30*s},{-40*s} {-120*s},0 z" fill="{OUT}"/>'
            + face(0, -32 * s, 0.75 * s, mood))


def phone(s=1.0):
    return (f'<rect x="{-130*s}" y="{-240*s}" width="{260*s}" height="{480*s}" rx="{40*s}" fill="#263238" stroke="{OUT}" stroke-width="{SW*s}"/>'
            f'<rect x="{-110*s}" y="{-200*s}" width="{220*s}" height="{400*s}" rx="{14*s}" fill="#ede7f6"/>'
            f'<rect x="{-90*s}" y="{-170*s}" width="{140*s}" height="{60*s}" rx="{30*s}" fill="#7e57c2"/>'
            f'<rect x="{-40*s}" y="{-90*s}" width="{130*s}" height="{60*s}" rx="{30*s}" fill="#43c463"/>'
            f'<rect x="{-90*s}" y="{-10*s}" width="{150*s}" height="{60*s}" rx="{30*s}" fill="#7e57c2"/>'
            f'<g transform="translate({60*s},{120*s})">{share_icon(0.8*s)}</g>')


def share_icon(s=1.0):
    return (f'<circle r="{60*s}" fill="#ff4d6d" stroke="{OUT}" stroke-width="{6*s}"/>'
            f'<path d="M {-25*s},{20*s} q {5*s},{-45*s} {45*s},{-45*s} M {5*s},{-45*s} L {25*s},{-25*s} L {5*s},{-5*s}" stroke="#fff" stroke-width="{12*s}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def river_path():
    return ('<path d="M 820,520 C 640,640 820,760 560,860 C 320,950 520,1060 260,1150 L 120,1240 L 470,1240 '
            'C 640,1120 520,1040 690,960 C 900,860 760,720 900,560 Z" fill="#4fc3f7" stroke="#2b2140" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M 800,600 C 700,680 760,740 640,810" stroke="#fff" stroke-width="10" fill="none" opacity="0.7" stroke-linecap="round"/>'
            '<path d="M 520,950 C 460,1000 470,1050 390,1110" stroke="#fff" stroke-width="10" fill="none" opacity="0.7" stroke-linecap="round"/>')


# ---------------------------------------------------------------- scenes
def S(svg, w, h, x, y, **kw):
    return Sprite(svg, w, h, x, y, **kw)


def registry():
    import art_hand as ah
    g = globals()
    names = ["cloud", "sun", "rock", "drop", "salt", "atom", "mountain", "tree", "glass", "check", "badge",
             "question", "exclaim", "hourglass", "bottle", "earth", "building", "phone", "share_icon", "rain",
             "steam", "particles", "arrow_up", "salt_pile"]
    r = {n: g[n] for n in names}
    r.update(kid=ah.kid2, honey=ah.honey_jar, bee=ah.bee, pyramid=ah.pyramid, microbe=ah.microbe,
             xmark=ah.xmark, magnifier=ah.magnifier, brain=ah.brain, thermometer=ah.thermometer, dog=ah.dog,
             zzz=ah.zzz, bulb=ah.bulb, clock=ah.clock, baby=ah.baby, bubble=ah.bubble, bigtext=ah.bigtext,
             heart=ah.heart2, bed=ah.bed, moon=ah.moon, star=ah.star, cat=ah.cat, onion=ah.onion, knife=ah.knife,
             eye=ah.eye, gas=ah.gas, fridge=ah.fridge, ear=ah.ear, window=ah.window, trophy=ah.trophy,
             lungs=ah.lungs, feather=ah.feather, kernel=ah.kernel, popcorn=ah.popcorn, pot=ah.pot, mouse=ah.mouse)
    return r


BG_COLORS = {"azul": ("#7fd6ff", "#c8f0ff"), "rosa": ("#ff9a8b", "#ffd3a5"), "roxo": ("#6a5acd", "#9fa8da"),
             "verde": ("#8bc34a", "#c5e1a5"), "laranja": ("#ffb74d", "#ffe0b2"), "amarelo": ("#ffd54f", "#fff3c4"),
             "noite": ("#1a237e", "#3949ab"), "agua": ("#26c6da", "#b2ebf2"), "lilas": ("#ce93d8", "#f3e5f5"),
             "areia": ("#e7c17d", "#fbe9c6")}


def spec_scene(sp):
    top, bottom = BG_COLORS.get(sp.get("bg", "azul"), (sp.get("bg", "#7fd6ff"),) * 2)
    gy = sp.get("ground_y", 1330)
    gr = sp.get("ground", "floor")
    extra = ""
    if sp.get("bg") == "noite" or sp.get("stars"):
        extra += "".join(f'<circle cx="{(i*137)%W}" cy="{(i*251)%1250}" r="{3+i%4}" fill="#fff" opacity="0.8"/>' for i in range(50))
    floor = None
    if gr == "sea":
        extra += sea_band(gy)
    elif gr == "grass":
        floor = "#8bc34a"
    elif gr == "floor":
        floor = sp.get("floor", "#d7b98e")
    # spec coordinates are absolute: undo the layout stretch for bg extras
    global ZX, ZY
    zx, zy = ZX, ZY
    ZX = ZY = 1.0
    b = bg(top, bottom, seed=hash(str(sp)) % 99, extra=extra, floor=floor, floor_y=gy)
    ZX, ZY = zx, zy
    reg = registry()
    sprites = []
    for i, e in enumerate(sp.get("els", [])):
        svg = reg[e["p"]](**e.get("a", {}))
        sprites.append(Sprite(svg, 1600, 1600, e.get("x", 540), e.get("y", 900), anims=e.get("anim", ["pop", "bob"]),
                              delay=e.get("d", 0.15 * i), z=e.get("z", 0), rot=e.get("rot", 0.0), raw=True))
        sprites[-1].dx, sprites[-1].dy = e.get("to", (0, 0))
    return b, sprites


def scene(visual):
    """Return (background_svg, [sprites])."""
    if isinstance(visual, dict):
        return spec_scene(visual)
    sky = ("#7fd6ff", "#c8f0ff")
    if visual == "hook_sea":
        b = bg(*sky, seed=2, extra=sea_band(1000))
        sp = [S(cloud(1.2, "happy"), 480, 300, 330, 640, anims=["pop", "bob"]),
              S(rain(1.2, color="#4fc3f7"), 420, 260, 330, 860, anims=["fade", "rain"], delay=0.2),
              S(drop(0.8, "wow"), 200, 230, 560, 1090, anims=["pop", "bob"], delay=0.5),
              S(question(1.1), 160, 160, 890, 640, anims=["pop", "sway"], delay=0.9),
              S(person(1.3, "#ff7043", "wow"), 300, 460, 830, 900, anims=["pop", "bob"], delay=0.3)]
        return b, sp
    if visual == "rock_guilty":
        b = bg("#ff9a8b", "#ffd3a5", seed=3, floor="#e0a47a", floor_y=1150)
        sp = [S(rock(1.6, "guilty", cracks=1), 560, 420, 540, 990, anims=["pop", "squash"]),
              S(badge("CULPADA!", "#ff4d6d", 1.1, 80), 640, 160, 540, 640, anims=["stamp"], delay=0.5),
              S(exclaim(1.0), 180, 180, 850, 820, anims=["pop", "sway"], delay=0.7)]
        return b, sp
    if visual == "acid_rain":
        b = bg("#6a5acd", "#9fa8da", seed=4, floor="#8d97ab", floor_y=1150)
        sp = [S(cloud(1.3, "smug", color="#e8eaf6"), 520, 320, 540, 520, anims=["pop", "bob"]),
              S(rain(1.4, n=8, color="#b2ff59"), 520, 300, 540, 780, anims=["fade", "rain"], delay=0.2),
              S(drop(0.9, "smug", color="#b2ff59"), 230, 260, 800, 1000, anims=["pop", "bob"], delay=0.5),
              S(badge("pH 5,6", "#7cb342", 1.0, 64), 340, 140, 300, 1020, anims=["pop"], delay=0.8)]
        return b, sp
    if visual == "rock_erode":
        b = bg("#5c6bc0", "#9fa8da", seed=5, floor="#7986cb", floor_y=1180)
        sp = [S(rain(1.6, n=9, color="#b2ff59", seed=7), 640, 320, 540, 560, anims=["fade", "rain"]),
              S(rock(1.5, "worried", cracks=3), 520, 400, 540, 1000, anims=["pop", "shake"]),
              S(particles(1.2, seed=8), 340, 200, 540, 1180, anims=["fade", "fall"], delay=0.6)]
        return b, sp
    if visual == "minerals":
        b = bg("#26c6da", "#b2ebf2", seed=6, floor="#4dd0e1", floor_y=1180)
        sp = [S(rock(1.0, "sleepy", cracks=2), 380, 300, 540, 1080, anims=["pop"]),
              S(atom("Na", "#ab47bc", 1.2), 260, 260, 300, 740, anims=["pop_from_rock", "bob"], delay=0.4),
              S(atom("Cl", "#43a047", 1.2), 260, 260, 780, 740, anims=["pop_from_rock", "bob"], delay=0.9)]
        return b, sp
    if visual == "river":
        b = bg("#8bc34a", "#c5e1a5", seed=7, stripes_on=True,
               extra=sea_band(1180, foam=False) + river_path())
        sp = [S(mountain(1.0), 560, 420, 860, 430, anims=["pop"]),
              S(tree(1.1), 160, 220, 200, 640, anims=["pop", "sway"], delay=0.2),
              S(tree(0.9), 140, 200, 330, 900, anims=["pop", "sway"], delay=0.3),
              S(atom("Na", "#ab47bc", 0.55), 130, 130, 0, 0, anims=["path_river"], delay=0.2),
              S(atom("Cl", "#43a047", 0.55), 130, 130, 0, 0, anims=["path_river"], delay=0.9),
              S(drop(0.55, "happy"), 130, 150, 0, 0, anims=["path_river"], delay=1.5)]
        return b, sp
    if visual == "glass_ok":
        b = bg("#ffb74d", "#ffe0b2", seed=8, floor="#ffcc80", floor_y=1150)
        sp = [S(glass(1.5), 320, 470, 480, 920, anims=["pop"]),
              S(person(1.1, "#26a69a", "happy"), 220, 330, 820, 1000, anims=["pop", "bob"], delay=0.3),
              S(check(1.0), 170, 170, 300, 600, anims=["stamp"], delay=0.9)]
        return b, sp
    if visual == "sun":
        b = bg("#ff8a65", "#ffd180", seed=9, extra=sea_band(1120))
        sp = [S(sun(1.5, "smug"), 640, 640, 540, 700, anims=["pop", "spin_slow"])]
        return b, sp
    if visual == "evaporate":
        b = bg("#ffab91", "#ffe0b2", seed=10, extra=sea_band(1080))
        sp = [S(sun(0.75, "happy"), 340, 340, 860, 560, anims=["pop", "spin_slow"]),
              S(steam(1.2), 120, 220, 300, 860, anims=["rise_loop"], delay=0.0),
              S(steam(1.2), 120, 220, 540, 880, anims=["rise_loop"], delay=0.35),
              S(drop(0.5, "happy"), 120, 140, 420, 780, anims=["rise_loop"], delay=0.6),
              S(salt(1.0, "worried"), 200, 210, 760, 1080, anims=["pop", "bob"], delay=1.0),
              S(badge("NÃO SOBE!", "#ff4d6d", 0.8, 60), 380, 130, 760, 1260 - 80, anims=["stamp"], delay=1.6)]
        return b, sp
    if visual == "salt_left":
        b = bg("#4fc3f7", "#b3e5fc", seed=11, extra=sea_band(1000))
        sp = [S(salt(1.3, "sleepy"), 260, 270, 340, 1000, anims=["pop", "bob"]),
              S(salt(1.0, "happy"), 210, 220, 560, 1060, anims=["pop", "bob"], delay=0.2),
              S(salt(1.15, "smug"), 240, 250, 780, 990, anims=["pop", "bob"], delay=0.4)]
        return b, sp
    if visual == "years":
        b = bg("#3949ab", "#7986cb", seed=12)
        sp = [S(hourglass(1.4), 340, 560, 540, 820, anims=["pop", "flip"]),
              S(badge("BILHÕES", "#ffb300", 1.1, 80), 560, 150, 540, 1150, anims=["stamp"], delay=0.6)]
        return b, sp
    if visual == "bottle":
        b = bg("#26a69a", "#b2dfdb", seed=13, floor="#80cbc4", floor_y=1200)
        sp = [S(bottle(1.25), 320, 660, 330, 900, anims=["pop"]),
              S(badge("=", "#ffb300", 0.7, 70), 140, 100, 560, 900, anims=["pop"], delay=0.5),
              S(salt_pile(1.0, "35g"), 380, 360, 810, 940, anims=["pop", "bob"], delay=0.8)]
        return b, sp
    if visual == "earth":
        b = bg("#1a237e", "#3949ab", seed=14, extra="".join(
            f'<circle cx="{(i*137)%W}" cy="{(i*251)%1250}" r="{3+i%4}" fill="#fff" opacity="0.8"/>' for i in range(60)))
        sp = [S(earth(1.6, False), 780, 780, 540, 820, anims=["pop", "spin_tiny"]),
              S(salt(0.8, "smug"), 170, 180, 860, 470, anims=["pop", "bob"], delay=0.6)]
        return b, sp
    if visual == "building":
        b = bg("#7fd6ff", "#e1f5fe", seed=15, floor="#90a4ae", floor_y=1200)
        sp = [S(f'<g transform="translate(0,385)">{building(1.0, 22)}</g>', 260, 790, 640, 1210 - 395, anims=["grow"]),
              S(person(0.45, "#ff7043", "wow"), 110, 160, 380, 1150, anims=["pop", "bob"], delay=0.8),
              S(badge("+150 m", "#ff4d6d", 0.9, 70), 360, 130, 300, 600, anims=["stamp"], delay=1.2)]
        return b, sp
    if visual == "outro":
        b = bg("#ec407a", "#f8bbd0", seed=16)
        sp = [S(phone(1.2), 360, 620, 560, 760, anims=["pop", "sway"]),
              S(person(1.2, "#26a69a", "happy"), 280, 420, 300, 980, anims=["pop", "bob"], delay=0.2),
              S(salt(0.9, "happy"), 190, 200, 250, 1080, anims=["pop", "bob"], delay=0.4),
              S(drop(0.6, "happy"), 150, 170, 840, 1080, anims=["pop", "bob"], delay=0.6)]
        return b, sp
    raise KeyError(visual)


def use_hand_style():
    """Switch the whole library to the hand-drawn comic look."""
    global HAND, OUT, face, sun, cloud, rock
    import art_hand
    HAND = True
    OUT = art_hand.INK
    moods = {"smug": "happy_closed", "sleepy": "happy_closed", "guilty": "sad"}

    def hface(cx=0, cy=0, s=1.0, mood="happy", look=(0, 0)):
        m = moods.get(mood, mood)
        return (f'<ellipse cx="{cx-40*s}" cy="{cy+18*s}" rx="{14*s}" ry="{8*s}" fill="#ef8f7a" opacity="0.6"/>'
                f'<ellipse cx="{cx+40*s}" cy="{cy+18*s}" rx="{14*s}" ry="{8*s}" fill="#ef8f7a" opacity="0.6"/>'
                + art_hand.eyes(cx, cy - 6 * s, s * 1.45, m) + art_hand.mouth(cx, cy + 22 * s, s * 1.45, m))
    face = hface
    _sun, _cloud, _rock = art_hand.sun, art_hand.cloud, art_hand.rock
    sun = lambda s=1.0, mood="happy", face_on=True: _sun(s, moods.get(mood, mood) if face_on else None)
    cloud = lambda s=1.0, mood="happy", color="#fff", face_on=True: _cloud(s * 0.9, moods.get(mood, mood) if face_on else None)
    rock = lambda s=1.0, mood="happy", color=None, face_on=True, cracks=0: _rock(s * 0.9, moods.get(mood, mood) if face_on else None)
