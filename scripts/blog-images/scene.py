"""Shared pieces for hand-built scenes: people, boxes, shops, text labels on the 1424×520 stage."""
from lib import page

BLUE, ORANGE, PURPLE, GREEN, RED = "#2f6fe0", "#e8833a", "#6d5df6", "#12a27e", "#e5484d"
DARK, GREY, LINE, WOOD, WOOD2 = "#3b3466", "#8f89b0", "#d9d4ec", "#a5814d", "#e0b97a"
MUTE, INK = "var(--mute)", "var(--ink)"
BASE = ".abs{position:absolute}.t{position:absolute;transform:translateX(-50%);text-align:center;line-height:1.25}"


def slides(out_dir):
    def P(name, eyebrow, title, sub, stage, foot="Illustrative example", css=""):
        page(out_dir, name, eyebrow, title, sub, stage, foot, BASE + css)
    return P


def svg(inner):
    return f'<svg class="abs" style="left:0;top:0;overflow:visible" width="1424" height="520" viewBox="0 0 1424 520">{inner}</svg>'


def T(x, y, text, size=18, w=200, color=INK, weight=700):
    return f'<div class="t" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;color:{color};font-weight:{weight}">{text}</div>'


def rect(x, y, w, h, fill, r=0, stroke="none", sw=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def line(d, color=GREY, sw=5, dash=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{dash}"/>'


def ground(y, x1=0, x2=1424):
    return line(f"M{x1} {y} H{x2}", LINE)


def person(x, y, shirt=PURPLE, s=1.0, arms="down", flip=False, skin="#f2c9a5", hair="#2c2350"):
    d = {"forward": "M-18 -106 L30 -96 M18 -106 L48 -96", "up": "M-18 -106 L-26 -66 M18 -106 L40 -152"}.get(arms, "M-18 -106 L-26 -66 M18 -106 L26 -66")
    return (f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
            f'<path d="M-14 0 L-10 -58 M14 0 L10 -58" stroke="{DARK}" stroke-width="10" stroke-linecap="round"/>'
            f'<rect x="-22" y="-120" width="44" height="66" rx="18" fill="{shirt}"/><circle cx="0" cy="-142" r="20" fill="{skin}"/>'
            f'<path d="M-20 -146 Q-18 -166 0 -164 Q18 -166 20 -146 Q10 -156 -20 -146Z" fill="{hair}"/>'
            f'<path d="{d}" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/></g>')


def box(x, y, w, h, c=WOOD2, e=WOOD):
    return rect(x, y, w, h, c, 4, e, 3) + f'<path d="M{x + w / 2 - w * .1} {y} v{h * .24} h{w * .2} v{-h * .24}" fill="#f6e2b8"/>'


def awning(x, y, w, n, a, b, h=26):
    return "".join(f'<path d="M{x + i * w / n} {y} h{w / n} v{h} a{w / n / 2} 12 0 0 1 {-w / n} 0z" fill="{a if i % 2 else b}"/>' for i in range(n))


def envelope(x, y, w, h, stroke=GREY):
    return rect(x, y, w, h, "#fff", 4, stroke, 3) + f'<path d="M{x} {y + 2} l{w / 2} {h * .52} l{w / 2} {-h * .52}" fill="none" stroke="{stroke}" stroke-width="3"/>'


PAIRS = [(WOOD2, WOOD), ("#c9b8fa", "#8662f2"), ("#a9c5f3", BLUE), ("#8fd3b6", GREEN)]


def wheel(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{DARK}"/><circle cx="{x}" cy="{y}" r="{r * .45:.1f}" fill="#fff"/>'


def bubble(x, y, w, h, tail, stroke=GREY):
    """Speech bubble; tail is the (x, y) point it speaks from, below the bubble."""
    tx, ty = tail
    b = min(max(tx, x + 34), x + w - 34)
    return (rect(x, y, w, h, "#fff", 16, stroke, 3) + f'<path d="M{b - 13} {y + h - 2} L{tx} {ty} L{b + 13} {y + h - 2}" fill="#fff" stroke="{stroke}" stroke-width="3" stroke-linejoin="round"/>' + rect(b - 11, y + h - 5, 22, 5, "#fff"))


def tick(x, y, c=GREEN, s=1.0, sw=6):
    return line(f"M{x} {y} l{9 * s} {10 * s} l{19 * s} {-21 * s}", c, sw)


def cross(x, y, c=RED, s=1.0, sw=6):
    return line(f"M{x} {y} l{20 * s} {20 * s} M{x + 20 * s} {y} l{-20 * s} {20 * s}", c, sw)
