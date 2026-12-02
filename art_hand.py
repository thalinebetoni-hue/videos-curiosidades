"""Hand-drawn style characters (brown ink, soft colours, simple comic faces)."""
import math
INK = "#5b3a2b"
SKIN = "#f6c9a3"

def eyes(cx, cy, s, mood):
    e = ""
    if mood in ("happy_closed", "love", "laugh"):
        for sx in (-1, 1):
            e += f'<path d="M {cx+sx*22*s-9*s},{cy+3*s} q {9*s},{-10*s} {18*s},0" stroke="{INK}" stroke-width="{4.5*s}" fill="none" stroke-linecap="round"/>'
    else:
        for sx in (-1, 1):
            e += f'<ellipse cx="{cx+sx*22*s}" cy="{cy}" rx="{4.5*s}" ry="{6.5*s}" fill="{INK}"/>'
    if mood in ("sad", "worried"):
        for sx in (-1, 1):
            e += f'<path d="M {cx+sx*30*s},{cy-14*s} L {cx+sx*13*s},{cy-19*s}" stroke="{INK}" stroke-width="{4*s}" stroke-linecap="round"/>'
    return e

def mouth(cx, cy, s, mood):
    if mood in ("happy", "happy_closed", "love"):
        return f'<path d="M {cx-12*s},{cy} q {12*s},{12*s} {24*s},0" stroke="{INK}" stroke-width="{4.5*s}" fill="none" stroke-linecap="round"/>'
    if mood in ("sad", "worried"):
        return f'<path d="M {cx-13*s},{cy+6*s} q {6*s},{-9*s} {13*s},{-3*s} q {7*s},{-6*s} {13*s},{3*s}" stroke="{INK}" stroke-width="{4.5*s}" fill="none" stroke-linecap="round"/>'
    if mood == "wow":
        return f'<ellipse cx="{cx}" cy="{cy+3*s}" rx="{7*s}" ry="{9*s}" fill="{INK}"/>'
    if mood == "laugh":
        return (f'<path d="M {cx-18*s},{cy-4*s} Q {cx},{cy+28*s} {cx+18*s},{cy-4*s} Z" fill="{INK}"/>'
                f'<path d="M {cx-8*s},{cy+10*s} Q {cx},{cy+16*s} {cx+8*s},{cy+10*s}" stroke="#d9776b" stroke-width="{5*s}" fill="none"/>')
    return f'<path d="M {cx-9*s},{cy} L {cx+9*s},{cy}" stroke="{INK}" stroke-width="{4.5*s}" stroke-linecap="round"/>'

def kid(s=1.0, mood="happy", hair="boy", shirt="#ffffff", pants="#4f7cc0", arms="down", prop=""):
    o = f'stroke="{INK}" stroke-width="{5*s}" stroke-linejoin="round" stroke-linecap="round"'
    g = ""
    # legs + shoes
    g += f'<path d="M {-45*s},{120*s} L {-48*s},{235*s} L {-8*s},{235*s} L {-4*s},{150*s} L {4*s},{150*s} L {8*s},{235*s} L {48*s},{235*s} L {45*s},{120*s} Z" fill="{pants}" {o}/>'
    for sx in (-1, 1):
        g += f'<ellipse cx="{sx*30*s}" cy="{240*s}" rx="{34*s}" ry="{14*s}" fill="#ffffff" {o}/>'
    if hair == "girl":  # long hair behind body
        g += f'<path d="M {-95*s},{-150*s} Q {-140*s},{20*s} {-80*s},{110*s} L {80*s},{110*s} Q {130*s},{20*s} {95*s},{-150*s} Z" fill="#6b3f26" {o}/>'
    # body
    g += f'<path d="M {-55*s},{15*s} Q {-62*s},{80*s} {-50*s},{130*s} L {50*s},{130*s} Q {62*s},{80*s} {55*s},{15*s} Q 0,{0} {-55*s},{15*s} Z" fill="{shirt}" {o}/>'
    # arms
    if arms == "down":
        for sx in (-1, 1):
            g += f'<path d="M {sx*52*s},{30*s} Q {sx*72*s},{80*s} {sx*66*s},{125*s}" stroke="{INK}" stroke-width="{24*s}" fill="none" stroke-linecap="round"/>'
            g += f'<path d="M {sx*52*s},{30*s} Q {sx*72*s},{80*s} {sx*66*s},{125*s}" stroke="{SKIN}" stroke-width="{15*s}" fill="none" stroke-linecap="round"/>'
    elif arms == "up":
        for sx in (-1, 1):
            g += f'<path d="M {sx*52*s},{30*s} Q {sx*95*s},{-10*s} {sx*105*s},{-70*s}" stroke="{INK}" stroke-width="{24*s}" fill="none" stroke-linecap="round"/>'
            g += f'<path d="M {sx*52*s},{30*s} Q {sx*95*s},{-10*s} {sx*105*s},{-70*s}" stroke="{SKIN}" stroke-width="{15*s}" fill="none" stroke-linecap="round"/>'
    elif arms == "point":
        g += f'<path d="M {-52*s},{30*s} Q {-72*s},{80*s} {-66*s},{125*s}" stroke="{INK}" stroke-width="{24*s}" fill="none" stroke-linecap="round"/><path d="M {-52*s},{30*s} Q {-72*s},{80*s} {-66*s},{125*s}" stroke="{SKIN}" stroke-width="{15*s}" fill="none" stroke-linecap="round"/>'
        g += f'<path d="M {52*s},{30*s} Q {100*s},{40*s} {125*s},{-10*s}" stroke="{INK}" stroke-width="{24*s}" fill="none" stroke-linecap="round"/><path d="M {52*s},{30*s} Q {100*s},{40*s} {125*s},{-10*s}" stroke="{SKIN}" stroke-width="{15*s}" fill="none" stroke-linecap="round"/>'
    # head + ears
    for sx in (-1, 1):
        g += f'<circle cx="{sx*86*s}" cy="{-80*s}" r="{16*s}" fill="{SKIN}" {o}/>'
    g += f'<ellipse cx="0" cy="{-85*s}" rx="{88*s}" ry="{82*s}" fill="{SKIN}" {o}/>'
    if hair == "boy":
        g += (f'<path d="M {-90*s},{-80*s} Q {-100*s},{-175*s} 0,{-175*s} Q {100*s},{-175*s} {90*s},{-80*s} '
              f'L {70*s},{-105*s} L {55*s},{-85*s} L {35*s},{-112*s} L {15*s},{-90*s} L {-5*s},{-118*s} L {-25*s},{-92*s} L {-45*s},{-115*s} L {-62*s},{-88*s} L {-78*s},{-108*s} Z" fill="#26201f" {o}/>')
    else:
        g += (f'<path d="M {-92*s},{-60*s} Q {-105*s},{-180*s} {5*s},{-172*s} Q {100*s},{-170*s} {92*s},{-70*s} '
              f'Q {40*s},{-95*s} {10*s},{-140*s} Q {-30*s},{-95*s} {-92*s},{-60*s} Z" fill="#6b3f26" {o}/>')
    g += f'<ellipse cx="{-50*s}" cy="{-55*s}" rx="{14*s}" ry="{8*s}" fill="#ef8f7a" opacity="0.6"/><ellipse cx="{50*s}" cy="{-55*s}" rx="{14*s}" ry="{8*s}" fill="#ef8f7a" opacity="0.6"/>'
    g += eyes(0, -80 * s, s, mood) + mouth(0, -40 * s, s, mood) + prop
    return g

def rock(s=1.0, mood=None):
    o = f'stroke="{INK}" stroke-width="{6*s}" stroke-linejoin="round"'
    g = (f'<path d="M {-170*s},{90*s} Q {-185*s},{-20*s} {-120*s},{-80*s} Q {-30*s},{-150*s} {80*s},{-110*s} Q {175*s},{-70*s} {170*s},{40*s} L {165*s},{95*s} Z" fill="#9b958c" {o}/>'
         f'<path d="M {-172*s},{20*s} Q 0,{55*s} {168*s},{15*s} L {165*s},{95*s} L {-170*s},{95*s} Z" fill="#7d776f" {o}/>'
         f'<path d="M {-60*s},{40*s} L {-55*s},{95*s} M {50*s},{42*s} L {58*s},{95*s}" {o} fill="none"/>'
         f'<ellipse cx="{-20*s}" cy="{-85*s}" rx="{70*s}" ry="{22*s}" fill="#d9d5cf" opacity="0.8"/>'
         f'<circle cx="{-110*s}" cy="{-20*s}" r="{7*s}" fill="#6f6a63"/><circle cx="{90*s}" cy="{-40*s}" r="{9*s}" fill="#6f6a63"/><circle cx="{120*s}" cy="{-10*s}" r="{5*s}" fill="#6f6a63"/>')
    if mood:
        g += eyes(0, -30 * s, s * 1.2, mood) + mouth(0, 5 * s, s * 1.2, mood)
    return g

def sun(s=1.0, mood=None):
    g = ""
    for i in range(12):
        g += f'<ellipse cx="0" cy="{-175*s}" rx="{17*s}" ry="{42*s}" fill="#f2c14e" opacity="0.92" transform="rotate({i*30})"/>'
    g += f'<circle r="{120*s}" fill="#f6cf55"/><circle r="{120*s}" fill="none" stroke="#eab33c" stroke-width="{10*s}" opacity="0.7"/>'
    g += f'<ellipse cx="{-35*s}" cy="{-40*s}" rx="{45*s}" ry="{30*s}" fill="#fbe39a" opacity="0.6"/>'
    if mood:
        g += eyes(0, -10 * s, s * 1.3, mood) + mouth(0, 35 * s, s * 1.3, mood)
    return g

def cloud(s=1.0, mood=None):
    o = f'stroke="{INK}" stroke-width="{6*s}"'
    p = (f"M {-150*s},{60*s} Q {-200*s},{60*s} {-180*s},{10*s} Q {-170*s},{-50*s} {-100*s},{-40*s} Q {-80*s},{-120*s} 0,{-100*s} "
         f"Q {80*s},{-130*s} {110*s},{-50*s} Q {190*s},{-50*s} {180*s},{20*s} Q {190*s},{65*s} {140*s},{60*s} Z")
    g = f'<path d="{p}" fill="#ffffff" {o} stroke-linejoin="round"/>'
    if mood:
        g += eyes(0, -10 * s, s * 1.2, mood) + mouth(0, 25 * s, s * 1.2, mood)
    return g

def heart(s=1.0):
    return f'<path d="M 0,{30*s} C {-60*s},{-10*s} {-40*s},{-60*s} 0,{-30*s} C {40*s},{-60*s} {60*s},{-10*s} 0,{30*s} Z" fill="#c94a4a"/>'


# ---------------------------------------------------------------- more props (hand style)
def _o(s, w=6):
    return f'stroke="{INK}" stroke-width="{w*s}" stroke-linejoin="round" stroke-linecap="round"'


def face(cx, cy, s, mood):
    if mood == "yawn":
        return (eyes(cx, cy, s, "happy_closed") +
                f'<ellipse cx="{cx}" cy="{cy+42*s}" rx="{17*s}" ry="{26*s}" fill="{INK}"/>'
                f'<ellipse cx="{cx}" cy="{cy+56*s}" rx="{10*s}" ry="{8*s}" fill="#d9776b"/>')
    return eyes(cx, cy, s, mood) + mouth(cx, cy + 38 * s, s, mood)


def kid2(s=1.0, mood="happy", who="boy", shirt="#ffffff", pants="#4f7cc0", arms="down"):
    """kid with extra moods (yawn)."""
    if mood == "yawn":
        g = kid(s, "neutral", who, shirt, pants, arms)
        # cover old mouth with skin, draw yawn
        g += f'<ellipse cx="0" cy="{-40*s}" rx="{16*s}" ry="{8*s}" fill="{SKIN}"/>'
        g += f'<ellipse cx="0" cy="{-80*s}" rx="{40*s}" ry="{12*s}" fill="{SKIN}"/>'
        g += eyes(0, -80 * s, s, "happy_closed")
        g += f'<ellipse cx="0" cy="{-35*s}" rx="{16*s}" ry="{24*s}" fill="{INK}"/><ellipse cx="0" cy="{-22*s}" rx="{9*s}" ry="{7*s}" fill="#d9776b"/>'
        return g
    return kid(s, mood, who, shirt, pants, arms)


def honey_jar(s=1.0, mood="happy", crystals=False):
    o = _o(s)
    g = (f'<rect x="{-95*s}" y="{-175*s}" width="{190*s}" height="{55*s}" rx="{14*s}" fill="#c98b4e" {o}/>'
         f'<path d="M {-110*s},{-120*s} Q {-140*s},{-60*s} {-130*s},{60*s} Q {-125*s},{160*s} 0,{160*s} Q {125*s},{160*s} {130*s},{60*s} Q {140*s},{-60*s} {110*s},{-120*s} Z" fill="#f2b33d" {o}/>'
         f'<path d="M {-90*s},{-118*s} Q {-60*s},{-80*s} {-40*s},{-118*s} Q {-20*s},{-70*s} {10*s},{-118*s} Q {40*s},{-85*s} {60*s},{-118*s} Q {80*s},{-90*s} {95*s},{-118*s}" fill="#f7c95a" {o}/>'
         f'<ellipse cx="{-70*s}" cy="{-20*s}" rx="{14*s}" ry="{45*s}" fill="#fde9a8" opacity="0.7"/>'
         f'<rect x="{-70*s}" y="{60*s}" width="{140*s}" height="{60*s}" rx="{10*s}" fill="#fff6e0" {_o(s,4)}/>'
         f'<text x="0" y="{103*s}" font-family="Luckiest Guy" font-size="{40*s}" text-anchor="middle" fill="{INK}">MEL</text>')
    if crystals:
        for i in range(14):
            g += f'<rect x="{(-90+(i*53)%180)*s}" y="{(-90+(i*37)%140)*s}" width="{12*s}" height="{12*s}" fill="#fff6e0" opacity="0.9" transform="rotate(45 {(-90+(i*53)%180)*s} {(-90+(i*37)%140)*s})"/>'
    if mood:
        g += f'<g>{eyes(0, -45*s, s*1.3, mood)}{mouth(0, -8*s, s*1.3, mood)}</g>'
    return g


def bee(s=1.0, mood="happy"):
    o = _o(s, 5)
    g = (f'<ellipse cx="{-25*s}" cy="{-70*s}" rx="{38*s}" ry="{55*s}" fill="#eaf4fb" opacity="0.9" {o} transform="rotate(-25 {-25*s} {-70*s})"/>'
         f'<ellipse cx="{30*s}" cy="{-72*s}" rx="{35*s}" ry="{50*s}" fill="#eaf4fb" opacity="0.9" {o} transform="rotate(20 {30*s} {-72*s})"/>'
         f'<ellipse rx="{95*s}" ry="{70*s}" fill="#f6c844" {o}/>'
         f'<path d="M {-25*s},{-66*s} Q {-38*s},0 {-25*s},{66*s} M {20*s},{-68*s} Q {8*s},0 {20*s},{68*s}" stroke="{INK}" stroke-width="{22*s}" fill="none"/>'
         f'<path d="M {92*s},{0} L {125*s},{8*s} L {92*s},{18*s}" fill="{INK}"/>'
         f'<circle cx="{-110*s}" cy="{-5*s}" r="{55*s}" fill="#f6c844" {o}/>'
         f'<path d="M {-130*s},{-55*s} Q {-150*s},{-100*s} {-165*s},{-105*s} M {-100*s},{-58*s} Q {-95*s},{-105*s} {-80*s},{-112*s}" {o} fill="none"/>'
         f'<circle cx="{-165*s}" cy="{-105*s}" r="{8*s}" fill="{INK}"/><circle cx="{-80*s}" cy="{-112*s}" r="{8*s}" fill="{INK}"/>')
    g += eyes(-110 * s, -12 * s, s * 0.9, mood) + mouth(-110 * s, 20 * s, s * 0.9, mood)
    return g


def pyramid(s=1.0):
    o = _o(s)
    g = (f'<polygon points="{-260*s},{150*s} 0,{-190*s} {260*s},{150*s}" fill="#e7c17d" {o}/>'
         f'<polygon points="0,{-190*s} {260*s},{150*s} {70*s},{150*s}" fill="#c99f5c" {o}/>')
    for i in range(1, 6):
        y = -190 * s + i * 57 * s
        x = (i * 57 / 340) * 260 * s
        g += f'<path d="M {-x},{y} L {x*0.27+ (70*s*(i*57/340))},{y}" stroke="{INK}" stroke-width="{3*s}" opacity="0.5"/>'
    g += f'<rect x="{-28*s}" y="{80*s}" width="{56*s}" height="{70*s}" fill="#5b3a2b" opacity="0.8"/>'
    return g


def microbe(s=1.0, mood="sad", color="#9ccc65"):
    o = _o(s, 5)
    g = ""
    for i in range(10):
        g += f'<path d="M 0,{-95*s} L 0,{-125*s}" {o} transform="rotate({i*36})"/><circle cx="0" cy="{-128*s}" r="{8*s}" fill="{color}" {_o(s,4)} transform="rotate({i*36})"/>'
    g += f'<path d="M {-90*s},0 Q {-95*s},{-90*s} 0,{-92*s} Q {95*s},{-95*s} {92*s},0 Q {95*s},{90*s} 0,{92*s} Q {-92*s},{95*s} {-90*s},0 Z" fill="{color}" {o}/>'
    g += f'<circle cx="{40*s}" cy="{45*s}" r="{10*s}" fill="#000" opacity="0.1"/><circle cx="{-50*s}" cy="{40*s}" r="{7*s}" fill="#000" opacity="0.1"/>'
    g += eyes(0, -20 * s, s * 1.2, mood) + mouth(0, 22 * s, s * 1.2, mood)
    return g


def xmark(s=1.0):
    return (f'<circle r="{70*s}" fill="#d9534f" {_o(s)}/>'
            f'<path d="M {-28*s},{-28*s} L {28*s},{28*s} M {28*s},{-28*s} L {-28*s},{28*s}" stroke="#fff" stroke-width="{16*s}" stroke-linecap="round"/>')


def magnifier(s=1.0):
    return (f'<path d="M {60*s},{60*s} L {160*s},{160*s}" stroke="{INK}" stroke-width="{38*s}" stroke-linecap="round"/>'
            f'<path d="M {60*s},{60*s} L {160*s},{160*s}" stroke="#a0522d" stroke-width="{26*s}" stroke-linecap="round"/>'
            f'<circle r="{95*s}" fill="#dff1fb" opacity="0.85" {_o(s,10)}/>'
            f'<path d="M {-50*s},{-40*s} Q {-40*s},{-65*s} {-10*s},{-70*s}" stroke="#fff" stroke-width="{12*s}" fill="none" stroke-linecap="round"/>')


def brain(s=1.0, mood="happy", color="#f4a6b7"):
    o = _o(s)
    p = (f"M {-150*s},{20*s} Q {-170*s},{-60*s} {-110*s},{-90*s} Q {-90*s},{-140*s} {-30*s},{-125*s} Q {10*s},{-155*s} {55*s},{-125*s} "
         f"Q {120*s},{-135*s} {135*s},{-75*s} Q {180*s},{-30*s} {150*s},{30*s} Q {155*s},{90*s} {90*s},{100*s} Q {40*s},{130*s} {-10*s},{105*s} "
         f"Q {-70*s},{130*s} {-110*s},{95*s} Q {-165*s},{80*s} {-150*s},{20*s} Z")
    g = f'<path d="{p}" fill="{color}" {o}/>'
    g += (f'<path d="M 0,{-120*s} Q {-20*s},{-60*s} {5*s},{-20*s} M {-110*s},{-40*s} Q {-70*s},{-60*s} {-60*s},{-100*s} M {110*s},{-50*s} Q {70*s},{-60*s} {80*s},{-110*s} '
          f'M {-120*s},{60*s} Q {-80*s},{40*s} {-60*s},{80*s} M {120*s},{50*s} Q {80*s},{40*s} {60*s},{85*s}" {_o(s,5)} fill="none"/>')
    g += eyes(0, -5 * s, s * 1.3, mood) + mouth(0, 35 * s, s * 1.3, mood)
    return g


def thermometer(s=1.0, level=0.8, color="#e0574f"):
    o = _o(s)
    top = 150 * s - level * 280 * s
    return (f'<rect x="{-32*s}" y="{-190*s}" width="{64*s}" height="{330*s}" rx="{32*s}" fill="#ffffff" {o}/>'
            f'<circle cy="{170*s}" r="{55*s}" fill="{color}" {o}/>'
            f'<rect x="{-16*s}" y="{top}" width="{32*s}" height="{170*s-top}" rx="{16*s}" fill="{color}"/>'
            + "".join(f'<path d="M {12*s},{(-150+i*50)*s} L {30*s},{(-150+i*50)*s}" stroke="{INK}" stroke-width="{4*s}"/>' for i in range(6)))


def dog(s=1.0, mood="happy"):
    o = _o(s)
    g = (f'<ellipse cx="{20*s}" cy="{120*s}" rx="{120*s}" ry="{70*s}" fill="#e8c39e" {o}/>'
         f'<path d="M {130*s},{100*s} Q {190*s},{60*s} {180*s},{20*s}" {_o(s,14)} fill="none"/>'
         f'<path d="M {130*s},{100*s} Q {190*s},{60*s} {180*s},{20*s}" stroke="#e8c39e" stroke-width="{6*s}" fill="none" stroke-linecap="round"/>'
         + "".join(f'<rect x="{x*s}" y="{150*s}" width="{34*s}" height="{70*s}" rx="{14*s}" fill="#e8c39e" {o}/>' for x in (-70, -20, 50, 95))
         + f'<circle cx="{-60*s}" cy="{-20*s}" r="{100*s}" fill="#e8c39e" {o}/>'
         f'<path d="M {-145*s},{-70*s} Q {-200*s},{20*s} {-150*s},{60*s} Q {-120*s},{0} {-120*s},{-60*s} Z" fill="#8d5a3b" {o}/>'
         f'<path d="M {25*s},{-70*s} Q {80*s},{20*s} {30*s},{60*s} Q {0},{0} {0},{-60*s} Z" fill="#8d5a3b" {o}/>'
         f'<ellipse cx="{-60*s}" cy="{30*s}" rx="{45*s}" ry="{32*s}" fill="#f6e3cf" {_o(s,4)}/>'
         f'<ellipse cx="{-60*s}" cy="{12*s}" rx="{16*s}" ry="{11*s}" fill="{INK}"/>')
    if mood == "yawn":
        g += eyes(-60 * s, -40 * s, s * 1.2, "happy_closed") + f'<ellipse cx="{-60*s}" cy="{48*s}" rx="{16*s}" ry="{20*s}" fill="{INK}"/><ellipse cx="{-60*s}" cy="{58*s}" rx="{9*s}" ry="{7*s}" fill="#d9776b"/>'
    else:
        g += eyes(-60 * s, -40 * s, s * 1.2, mood) + mouth(-60 * s, 40 * s, s * 0.9, mood)
    return g


def zzz(s=1.0):
    return "".join(f'<text x="{i*45*s}" y="{-i*55*s}" font-family="Luckiest Guy" font-size="{(60+i*18)*s}" fill="#6b93c9" stroke="{INK}" stroke-width="{3*s}" paint-order="stroke">Z</text>' for i in range(3))


def bulb(s=1.0):
    o = _o(s)
    g = "".join(f'<path d="M 0,{-150*s} L 0,{-185*s}" stroke="#f2b33d" stroke-width="{10*s}" stroke-linecap="round" transform="rotate({a})"/>' for a in (-60, -30, 0, 30, 60))
    return g + (f'<path d="M {-45*s},{60*s} Q {-45*s},{20*s} {-80*s},{-20*s} A {90*s},{90*s} 0 1 1 {80*s},{-20*s} Q {45*s},{20*s} {45*s},{60*s} Z" fill="#fbe08a" {o}/>'
                f'<rect x="{-45*s}" y="{60*s}" width="{90*s}" height="{55*s}" rx="{10*s}" fill="#b0b8c4" {o}/>'
                f'<path d="M {-45*s},{80*s} L {45*s},{80*s} M {-45*s},{98*s} L {45*s},{98*s}" {_o(s,4)}/>')


def clock(s=1.0, h=3, m=0):
    o = _o(s)
    g = f'<circle r="{130*s}" fill="#ffffff" {o}/><circle r="{130*s}" fill="none" stroke="#d9776b" stroke-width="{14*s}" opacity="0.6"/>'
    for i in range(12):
        g += f'<path d="M 0,{-110*s} L 0,{-95*s}" {_o(s,5)} transform="rotate({i*30})"/>'
    g += f'<path d="M 0,0 L 0,{-60*s}" {_o(s,10)} transform="rotate({h*30+m/2})"/><path d="M 0,0 L 0,{-95*s}" {_o(s,7)} transform="rotate({m*6})"/><circle r="{10*s}" fill="{INK}"/>'
    return g


def baby(s=1.0, mood="yawn"):
    o = _o(s)
    g = (f'<ellipse cx="0" cy="{100*s}" rx="{95*s}" ry="{70*s}" fill="#f7d6e6" {o}/>'
         f'<circle cy="{-30*s}" r="{100*s}" fill="{SKIN}" {o}/>'
         f'<path d="M {-10*s},{-130*s} Q {10*s},{-160*s} {25*s},{-140*s}" {_o(s,5)} fill="none"/>')
    g += f'<ellipse cx="{-55*s}" cy="{5*s}" rx="{14*s}" ry="{8*s}" fill="#ef8f7a" opacity="0.6"/><ellipse cx="{55*s}" cy="{5*s}" rx="{14*s}" ry="{8*s}" fill="#ef8f7a" opacity="0.6"/>'
    g += face(0, -40 * s, s * 1.1, mood)
    return g


def bubble(s=1.0, text="?", color="#ffffff"):
    w = max(160, len(text) * 34) * s
    return (f'<path d="M {-w/2},{-60*s} H {w/2} Q {w/2+30*s},{-60*s} {w/2+30*s},{-30*s} V {30*s} Q {w/2+30*s},{60*s} {w/2},{60*s} H {-w/4+30*s} L {-w/4-10*s},{105*s} L {-w/4},{60*s} H {-w/2} Q {-w/2-30*s},{60*s} {-w/2-30*s},{30*s} V {-30*s} Q {-w/2-30*s},{-60*s} {-w/2},{-60*s} Z" fill="{color}" {_o(s)}/>'
            f'<text x="0" y="{20*s}" font-family="Luckiest Guy" font-size="{58*s}" text-anchor="middle" fill="{INK}">{text}</text>')


def bigtext(s=1.0, text="", color="#f2b33d"):
    return f'<text x="0" y="{40*s}" font-family="Luckiest Guy" font-size="{120*s}" text-anchor="middle" fill="{color}" stroke="{INK}" stroke-width="{10*s}" paint-order="stroke">{text}</text>'


def heart2(s=1.0):
    return f'<path d="M 0,{60*s} C {-120*s},{-20*s} {-80*s},{-120*s} 0,{-60*s} C {80*s},{-120*s} {120*s},{-20*s} 0,{60*s} Z" fill="#d9534f" {_o(s)}/>'


def bed(s=1.0, blanket="#d9776b"):
    o = _o(s)
    return (f'<rect x="{-260*s}" y="{-130*s}" width="{40*s}" height="{230*s}" rx="{10*s}" fill="#a0673f" {o}/>'
            f'<rect x="{-240*s}" y="{0}" width="{480*s}" height="{70*s}" rx="{14*s}" fill="#c98b4e" {o}/>'
            f'<rect x="{-215*s}" y="{-55*s}" width="{120*s}" height="{60*s}" rx="{25*s}" fill="#ffffff" {o}/>'
            f'<path d="M {-100*s},{-40*s} Q {80*s},{-80*s} {235*s},{-30*s} L {235*s},{20*s} L {-100*s},{20*s} Z" fill="{blanket}" {o}/>'
            f'<rect x="{-240*s}" y="{60*s}" width="{30*s}" height="{50*s}" fill="#a0673f" {o}/><rect x="{210*s}" y="{60*s}" width="{30*s}" height="{50*s}" fill="#a0673f" {o}/>')


def moon(s=1.0, mood="happy_closed"):
    return (f'<path d="M {40*s},{-120*s} A {125*s},{125*s} 0 1 0 {40*s},{120*s} A {95*s},{95*s} 0 1 1 {40*s},{-120*s} Z" fill="#f7e39a" {_o(s)}/>'
            + eyes(-55 * s, -10 * s, s * 0.9, mood) + mouth(-55 * s, 25 * s, s * 0.9, mood))


def star(s=1.0, color="#f6c844"):
    pts = " ".join(f"{math.cos(math.radians(-90+i*36))*(70 if i%2==0 else 30)*s},{math.sin(math.radians(-90+i*36))*(70 if i%2==0 else 30)*s}" for i in range(10))
    return f'<polygon points="{pts}" fill="{color}" {_o(s,5)}/>'


def cat(s=1.0, mood="happy", pose="sit", color="#f0a35e"):
    o = _o(s)
    stripe = "#c9773a"
    g = ""
    if pose == "sit":
        g += f'<path d="M {90*s},{170*s} Q {200*s},{150*s} {170*s},{40*s}" stroke="{INK}" stroke-width="{34*s}" fill="none" stroke-linecap="round"/>'
        g += f'<path d="M {90*s},{170*s} Q {200*s},{150*s} {170*s},{40*s}" stroke="{color}" stroke-width="{22*s}" fill="none" stroke-linecap="round"/>'
        g += f'<path d="M {-100*s},{190*s} Q {-120*s},{40*s} {-40*s},{0} L {40*s},{0} Q {120*s},{40*s} {100*s},{190*s} Z" fill="{color}" {o}/>'
        g += f'<ellipse cx="0" cy="{120*s}" rx="{45*s}" ry="{60*s}" fill="#fbe3c8"/>'
        for x in (-45, 45):
            g += f'<ellipse cx="{x*s}" cy="{190*s}" rx="{32*s}" ry="{18*s}" fill="{color}" {o}/>'
    else:  # spread: falling with legs out
        g += f'<path d="M {120*s},{40*s} Q {230*s},{20*s} {240*s},{-80*s}" stroke="{INK}" stroke-width="{34*s}" fill="none" stroke-linecap="round"/>'
        g += f'<path d="M {120*s},{40*s} Q {230*s},{20*s} {240*s},{-80*s}" stroke="{color}" stroke-width="{22*s}" fill="none" stroke-linecap="round"/>'
        for (x0, x1) in ((-70, -170), (70, 170)):
            for y1 in (60, 170):
                g += f'<path d="M {x0*s},{(y1-40)*s} L {x1*s},{(y1+10)*s}" stroke="{INK}" stroke-width="{36*s}" stroke-linecap="round"/><path d="M {x0*s},{(y1-40)*s} L {x1*s},{(y1+10)*s}" stroke="{color}" stroke-width="{24*s}" stroke-linecap="round"/>'
        g += f'<ellipse cx="0" cy="{90*s}" rx="{130*s}" ry="{85*s}" fill="{color}" {o}/>'
        g += f'<ellipse cx="0" cy="{100*s}" rx="{60*s}" ry="{50*s}" fill="#fbe3c8"/>'
    # head
    for sx in (-1, 1):
        g += f'<path d="M {sx*95*s},{-90*s} L {sx*110*s},{-200*s} L {sx*30*s},{-150*s} Z" fill="{color}" {o}/>'
        g += f'<path d="M {sx*88*s},{-115*s} L {sx*98*s},{-175*s} L {sx*52*s},{-148*s} Z" fill="#f4a6b7"/>'
    g += f'<ellipse cx="0" cy="{-80*s}" rx="{125*s}" ry="{100*s}" fill="{color}" {o}/>'
    g += f'<path d="M {-20*s},{-178*s} L {-15*s},{-140*s} M {20*s},{-178*s} L {15*s},{-140*s} M 0,{-180*s} L 0,{-135*s}" stroke="{stripe}" stroke-width="{10*s}" stroke-linecap="round"/>'
    for sx in (-1, 1):
        g += f'<path d="M {sx*60*s},{-45*s} L {sx*150*s},{-60*s} M {sx*60*s},{-35*s} L {sx*150*s},{-25*s}" {_o(s,3)}/>'
    g += eyes(0, -95 * s, s * 1.3, mood)
    g += f'<path d="M {-10*s},{-62*s} L {10*s},{-62*s} L 0,{-52*s} Z" fill="#d9776b" {_o(s,3)}/>'
    g += mouth(0, -40 * s, s * 0.9, mood if mood != "wow" else "wow")
    return g


def onion(s=1.0, mood="happy", half=False):
    o = _o(s)
    if half:
        g = f'<ellipse cx="0" cy="{20*s}" rx="{140*s}" ry="{115*s}" fill="#efe3f3" {o}/>'
        for r in (100, 70, 40):
            g += f'<ellipse cx="0" cy="{20*s}" rx="{r*1.15*s}" ry="{r*0.92*s}" fill="none" stroke="#c9a3cf" stroke-width="{7*s}"/>'
        g += f'<ellipse cx="0" cy="{20*s}" rx="{140*s}" ry="{115*s}" fill="none" {o}/>'
        return g
    g = (f'<path d="M {-15*s},{-150*s} Q {0},{-230*s} {25*s},{-240*s} M {5*s},{-150*s} Q {30*s},{-200*s} {60*s},{-205*s}" stroke="#7aa860" stroke-width="{14*s}" fill="none" stroke-linecap="round"/>'
         f'<path d="M 0,{-160*s} Q {150*s},{-60*s} {130*s},{40*s} Q {110*s},{140*s} 0,{140*s} Q {-110*s},{140*s} {-130*s},{40*s} Q {-150*s},{-60*s} 0,{-160*s} Z" fill="#c98bc4" {o}/>'
         f'<path d="M 0,{-150*s} Q {-60*s},{0} {-20*s},{135*s} M 0,{-150*s} Q {60*s},{0} {20*s},{135*s}" stroke="{INK}" stroke-width="{3*s}" fill="none" opacity="0.5"/>'
         f'<ellipse cx="{-60*s}" cy="{-20*s}" rx="{18*s}" ry="{45*s}" fill="#fff" opacity="0.35"/>'
         f'<path d="M {-20*s},{140*s} l {-10*s},{25*s} M 0,{142*s} l 0,{28*s} M {20*s},{140*s} l {10*s},{25*s}" {_o(s,4)}/>')
    g += eyes(0, 10 * s, s * 1.3, mood) + mouth(0, 50 * s, s * 1.2, mood)
    return g


def knife(s=1.0):
    o = _o(s)
    return (f'<path d="M {-30*s},{-200*s} Q {50*s},{-120*s} {35*s},{40*s} L {-30*s},{40*s} Z" fill="#dfe6ee" {o}/>'
            f'<path d="M {-15*s},{-150*s} Q {25*s},{-100*s} {18*s},{20*s}" stroke="#fff" stroke-width="{8*s}" fill="none" opacity="0.8"/>'
            f'<rect x="{-38*s}" y="{40*s}" width="{80*s}" height="{170*s}" rx="{20*s}" fill="#8d5a3b" {o}/>'
            f'<circle cx="{2*s}" cy="{90*s}" r="{7*s}" fill="#e7c17d"/><circle cx="{2*s}" cy="{160*s}" r="{7*s}" fill="#e7c17d"/>')


def eye(s=1.0, tears=True):
    o = _o(s)
    g = (f'<path d="M {-170*s},0 Q 0,{-150*s} {170*s},0 Q 0,{150*s} {-170*s},0 Z" fill="#ffffff" {o}/>'
         f'<circle r="{70*s}" fill="#7a5230" {o}/><circle r="{32*s}" fill="{INK}"/><circle cx="{22*s}" cy="{-22*s}" r="{14*s}" fill="#fff"/>'
         f'<path d="M {-170*s},0 Q {-120*s},{-40*s} {-90*s},{-55*s}" stroke="#f4a6b7" stroke-width="{10*s}" fill="none" opacity="0.6"/>')
    for i, a in enumerate((-160, -120, -80, -40, 0, 40, 80, 120, 160)):
        g += f'<path d="M {a*s},{-90*s+abs(a)*0.55*s} l {a*0.12*s},{-35*s}" {_o(s,6)}/>'
    if tears:
        for x, y, r in ((-120, 90, 1.0), (-140, 190, 0.8), (130, 100, 0.9)):
            g += (f'<path d="M {x*s},{(y-40*r)*s} Q {(x+30*r)*s},{y*s} {x*s},{(y+25*r)*s} Q {(x-30*r)*s},{y*s} {x*s},{(y-40*r)*s} Z" '
                  f'fill="#8cc8ef" {_o(s,4)}/>')
    return g


def gas(s=1.0, color="#cde8a0"):
    g = ""
    for x, y, r in ((-90, 20, 70), (0, -30, 90), (90, 10, 75), (20, 60, 70), (-40, 80, 50)):
        g += f'<circle cx="{x*s}" cy="{y*s}" r="{r*s}" fill="{color}" opacity="0.75"/>'
    g += f'<path d="M {-100*s},{-10*s} q {20*s},{-25*s} {40*s},0 q {20*s},{25*s} {40*s},0 M {10*s},{50*s} q {20*s},{-25*s} {40*s},0 q {20*s},{25*s} {40*s},0" stroke="#7aa860" stroke-width="{7*s}" fill="none" stroke-linecap="round"/>'
    return g


def fridge(s=1.0, mood="happy_closed"):
    o = _o(s)
    g = (f'<rect x="{-130*s}" y="{-260*s}" width="{260*s}" height="{520*s}" rx="{30*s}" fill="#dfeef6" {o}/>'
         f'<path d="M {-130*s},{-80*s} L {130*s},{-80*s}" {o}/>'
         f'<rect x="{90*s}" y="{-200*s}" width="{16*s}" height="{80*s}" rx="{8*s}" fill="#b0b8c4" {_o(s,4)}/>'
         f'<rect x="{90*s}" y="{-40*s}" width="{16*s}" height="{120*s}" rx="{8*s}" fill="#b0b8c4" {_o(s,4)}/>'
         f'<path d="M {-60*s},{-200*s} l 0,{60*s} M {-90*s},{-170*s} l {60*s},0 M {-80*s},{-190*s} l {40*s},{40*s} M {-40*s},{-190*s} l {-40*s},{40*s}" stroke="#6b93c9" stroke-width="{7*s}" stroke-linecap="round"/>')
    g += eyes(-10 * s, 60 * s, s * 1.3, mood) + mouth(-10 * s, 100 * s, s * 1.2, mood)
    return g


def ear(s=1.0):
    o = _o(s)
    return (f'<path d="M {-40*s},{-170*s} Q {120*s},{-190*s} {130*s},{-20*s} Q {135*s},{80*s} {60*s},{110*s} Q {20*s},{130*s} {10*s},{180*s} Q {-30*s},{200*s} {-50*s},{160*s}" fill="{SKIN}" {o}/>'
            f'<path d="M {-20*s},{-120*s} Q {80*s},{-130*s} {80*s},{-30*s} Q {80*s},{40*s} {20*s},{60*s}" {_o(s,5)} fill="none"/>'
            f'<path d="M {-50*s},{-80*s} Q {20*s},{-80*s} {25*s},{-20*s} Q {20*s},{25*s} {-20*s},{30*s}" stroke="#6b93c9" stroke-width="{12*s}" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{-30*s}" cy="{-20*s}" r="{30*s}" fill="none" stroke="#d9776b" stroke-width="{9*s}"/>')


def window(s=1.0):
    o = _o(s)
    return (f'<rect x="{-150*s}" y="{-200*s}" width="{300*s}" height="{360*s}" rx="{10*s}" fill="#a9d3f0" {o}/>'
            f'<path d="M 0,{-200*s} L 0,{160*s} M {-150*s},{-20*s} L {150*s},{-20*s}" {_o(s,10)}/>'
            f'<rect x="{-175*s}" y="{160*s}" width="{350*s}" height="{30*s}" rx="{8*s}" fill="#c98b4e" {o}/>'
            + "".join(f'<path d="M {x*s},{-200*s} L {x*s},{160*s}" stroke="#ffffff" stroke-width="{2*s}" opacity="0.6"/>' for x in range(-130, 150, 26))
            + "".join(f'<path d="M {-150*s},{y*s} L {150*s},{y*s}" stroke="#ffffff" stroke-width="{2*s}" opacity="0.6"/>' for y in range(-180, 160, 26)))


def trophy(s=1.0):
    o = _o(s)
    return (f'<path d="M {-100*s},{-150*s} L {100*s},{-150*s} Q {100*s},{20*s} 0,{40*s} Q {-100*s},{20*s} {-100*s},{-150*s} Z" fill="#f2c14e" {o}/>'
            f'<path d="M {-100*s},{-120*s} Q {-170*s},{-110*s} {-140*s},{-50*s} Q {-120*s},{-20*s} {-80*s},{-30*s} M {100*s},{-120*s} Q {170*s},{-110*s} {140*s},{-50*s} Q {120*s},{-20*s} {80*s},{-30*s}" {_o(s,10)} fill="none"/>'
            f'<rect x="{-20*s}" y="{40*s}" width="{40*s}" height="{60*s}" fill="#e3a04f" {o}/>'
            f'<rect x="{-80*s}" y="{100*s}" width="{160*s}" height="{50*s}" rx="{10*s}" fill="#8d5a3b" {o}/>'
            f'<ellipse cx="{-45*s}" cy="{-90*s}" rx="{14*s}" ry="{35*s}" fill="#fff" opacity="0.5"/>')


def lungs(s=1.0, mood="happy", diaphragm="#d9776b"):
    o = _o(s)
    g = f'<path d="M 0,{-200*s} L 0,{-90*s} M 0,{-90*s} Q {-30*s},{-60*s} {-55*s},{-50*s} M 0,{-90*s} Q {30*s},{-60*s} {55*s},{-50*s}" {_o(s,16)} fill="none"/>'
    g += f'<path d="M 0,{-200*s} L 0,{-90*s}" stroke="#f4c6cf" stroke-width="{8*s}"/>'
    for sx in (-1, 1):
        g += (f'<path d="M {sx*30*s},{-110*s} Q {sx*170*s},{-170*s} {sx*175*s},{20*s} Q {sx*175*s},{110*s} {sx*90*s},{110*s} '
              f'Q {sx*30*s},{110*s} {sx*30*s},{40*s} Z" fill="#f4a6b7" {o}/>')
    g += f'<path d="M {-210*s},{160*s} Q 0,{60*s} {210*s},{160*s}" stroke="{INK}" stroke-width="{34*s}" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M {-210*s},{160*s} Q 0,{60*s} {210*s},{160*s}" stroke="{diaphragm}" stroke-width="{22*s}" fill="none" stroke-linecap="round"/>'
    if mood:
        g += eyes(0, 0, s * 1.2, mood) + mouth(0, 35 * s, s * 1.1, mood)
    return g


def feather(s=1.0):
    o = _o(s, 5)
    g = f'<path d="M 0,{-200*s} Q {110*s},{-90*s} {30*s},{150*s} Q {-90*s},{-40*s} 0,{-200*s} Z" fill="#a9d3f0" {o}/>'
    for i in range(7):
        y = -150 + i * 40
        g += f'<path d="M {10*s},{y*s} l {50*s},{-25*s} M {10*s},{y*s} l {-45*s},{-25*s}" stroke="{INK}" stroke-width="{3*s}" opacity="0.6"/>'
    g += f'<path d="M {5*s},{-200*s} Q {25*s},0 {-5*s},{230*s}" {_o(s,6)} fill="none"/>'
    return g


def kernel(s=1.0, mood="happy"):
    o = _o(s)
    g = (f'<path d="M 0,{-140*s} Q {110*s},{-120*s} {100*s},{20*s} Q {90*s},{130*s} 0,{140*s} Q {-90*s},{130*s} {-100*s},{20*s} Q {-110*s},{-120*s} 0,{-140*s} Z" fill="#f2b33d" {o}/>'
         f'<path d="M {-45*s},{110*s} Q 0,{160*s} {45*s},{110*s} Q {20*s},{60*s} 0,{60*s} Q {-20*s},{60*s} {-45*s},{110*s} Z" fill="#fbe9c6" {_o(s,4)}/>'
         f'<ellipse cx="{-45*s}" cy="{-50*s}" rx="{15*s}" ry="{40*s}" fill="#fff" opacity="0.4"/>')
    if mood:
        g += eyes(0, -30 * s, s * 1.2, mood) + mouth(0, 5 * s, s * 1.1, mood)
    return g


def popcorn(s=1.0, mood="happy"):
    o = _o(s)
    g = ""
    for x, y, r in ((-70, -30, 70), (60, -50, 75), (0, -110, 70), (-50, 60, 65), (65, 50, 65), (0, 10, 75)):
        g += f'<circle cx="{x*s}" cy="{y*s}" r="{r*s}" fill="#fff8e6" {o}/>'
    for x, y, r in ((-70, -30, 70), (60, -50, 75), (0, -110, 70), (-50, 60, 65), (65, 50, 65), (0, 10, 75)):
        g += f'<circle cx="{x*s}" cy="{y*s}" r="{(r-6)*s}" fill="#fff8e6"/>'
    g += f'<path d="M {-30*s},{95*s} Q 0,{140*s} {30*s},{95*s} L {15*s},{75*s} L {-15*s},{75*s} Z" fill="#f2b33d" {_o(s,4)}/>'
    if mood:
        g += eyes(0, -10 * s, s * 1.2, mood) + mouth(0, 25 * s, s * 1.1, mood)
    return g


def pot(s=1.0):
    o = _o(s)
    return (f'<path d="M {-200*s},{-60*s} L {200*s},{-60*s} L {175*s},{110*s} Q {170*s},{140*s} {140*s},{140*s} L {-140*s},{140*s} Q {-170*s},{140*s} {-175*s},{110*s} Z" fill="#9aa6b2" {o}/>'
            f'<rect x="{-215*s}" y="{-80*s}" width="{430*s}" height="{36*s}" rx="{14*s}" fill="#b8c2cc" {o}/>'
            f'<path d="M {-215*s},{-40*s} Q {-280*s},{-40*s} {-280*s},{0} M {215*s},{-40*s} Q {280*s},{-40*s} {280*s},{0}" {_o(s,16)} fill="none"/>'
            f'<path d="M {-150*s},{-20*s} L {-140*s},{100*s}" stroke="#fff" stroke-width="{12*s}" opacity="0.5" stroke-linecap="round"/>'
            + "".join(f'<path d="M {x*s},{200*s} q {-20*s},{-30*s} 0,{-50*s} q {20*s},{-20*s} 0,{-45*s}" stroke="#e3a04f" stroke-width="{12*s}" fill="none" stroke-linecap="round" opacity="0.9" transform="translate(0,{60*s})"/>' for x in (-100, 0, 100)))


def mouse(s=1.0, mood="laugh"):
    o = _o(s)
    g = (f'<path d="M {110*s},{60*s} Q {220*s},{80*s} {230*s},{-20*s}" {_o(s,8)} fill="none"/>'
         f'<ellipse cx="{20*s}" cy="{40*s}" rx="{110*s}" ry="{75*s}" fill="#c9c3bc" {o}/>'
         f'<circle cx="{-80*s}" cy="{-70*s}" r="{50*s}" fill="#c9c3bc" {o}/><circle cx="{-80*s}" cy="{-70*s}" r="{28*s}" fill="#f4a6b7"/>'
         f'<circle cx="{40*s}" cy="{-85*s}" r="{50*s}" fill="#c9c3bc" {o}/><circle cx="{40*s}" cy="{-85*s}" r="{28*s}" fill="#f4a6b7"/>'
         f'<ellipse cx="{-30*s}" cy="{-10*s}" rx="{95*s}" ry="{80*s}" fill="#c9c3bc" {o}/>'
         f'<circle cx="{-120*s}" cy="{5*s}" r="{14*s}" fill="#d9776b" {_o(s,3)}/>')
    g += eyes(-30 * s, -25 * s, s * 1.1, mood) + mouth(-30 * s, 20 * s, s * 1.0, mood)
    return g
