"""Infographics for the /compare hub (content/compare/index.mdx).

Hand-built scenes, one picture per idea (see CLAUDE.md "Blog guide images").
Prices on "three-ledges" come from the table on the page: keep both in sync.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)

BLUE, ORANGE, PURPLE, GREEN, RED = "#2f6fe0", "#e8833a", "#6d5df6", "#12a27e", "#e5484d"
DARK, GREY, LINE, WOOD, WOOD2 = "#3b3466", "#8f89b0", "#d9d4ec", "#a5814d", "#e0b97a"
BASE = ".abs{position:absolute}.t{position:absolute;transform:translateX(-50%);text-align:center;color:var(--ink);line-height:1.25}.t span{display:block;color:var(--mute);font-weight:500}"


def P(name, eyebrow, title, sub, stage, foot="Illustrative example", css=""):
    page(D, name, eyebrow, title, sub, stage, foot, BASE + css)


def svg(inner):
    return f'<svg class="abs" style="left:0;top:0;overflow:visible" width="1424" height="520" viewBox="0 0 1424 520">{inner}</svg>'


def T(x, y, text, size=18, w=200, color="var(--ink)", weight=700):
    return f'<div class="t" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;color:{color};font-weight:{weight}">{text}</div>'


def rect(x, y, w, h, fill, r=0, stroke="none", sw=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def person(x, y, shirt=PURPLE, s=1.0, arms="down", flip=False, skin="#f2c9a5", hair="#2c2350"):
    p = (f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
         f'<path d="M-14 0 L-10 -58 M14 0 L10 -58" stroke="{DARK}" stroke-width="10" stroke-linecap="round"/>'
         f'<rect x="-22" y="-120" width="44" height="66" rx="18" fill="{shirt}"/>'
         f'<circle cx="0" cy="-142" r="20" fill="{skin}"/>'
         f'<path d="M-20 -146 Q-18 -166 0 -164 Q18 -166 20 -146 Q10 -156 -20 -146Z" fill="{hair}"/>')
    d = {"forward": "M-18 -106 L30 -96 M18 -106 L48 -96", "up": "M-18 -106 L-26 -66 M18 -106 L40 -152"}.get(arms, "M-18 -106 L-26 -66 M18 -106 L26 -66")
    return p + f'<path d="{d}" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/></g>'


def box(x, y, w, h, c=WOOD2, e=WOOD):
    return rect(x, y, w, h, c, 4, e, 3) + f'<path d="M{x + w / 2 - w * .1} {y} v{h * .24} h{w * .2} v{-h * .24}" fill="#f6e2b8"/>'


def windows(x, y, cols, rows, dx, dy, w, h, fill):
    return "".join(rect(x + c * dx, y + r * dy, w, h, fill, 3) for r in range(rows) for c in range(cols))


# ---------------------------------------------------------------- 0 hero: a street of six kinds of building
F = 440
awning = lambda x, y, w, n, a, b: "".join(f'<path d="M{x + i * w / n} {y} h{w / n} v26 a{w / n / 2} 12 0 0 1 {-w / n} 0z" fill="{a if i % 2 else b}"/>' for i in range(n))
tall = lambda inner: f'<g transform="translate(0 {F}) scale(1 1.36) translate(0 {-F})">{inner}</g>'
street = (
    tall(
    # 1 existing store with an extension bolted on
    rect(20, 270, 130, 170, "#ded8f5", 6) + awning(20, 270, 130, 5, "#fff", GREY) + rect(38, 330, 44, 110, DARK, 4) + rect(94, 330, 42, 50, "#fff", 4)
    + rect(150, 320, 74, 120, PURPLE, 4) + rect(166, 346, 42, 34, "#fff", 4) + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>' for x in (159, 215) for y in (330, 428))
    # 2 purpose built shop
    + rect(262, 220, 190, 220, "#efeaff", 6, PURPLE, 4) + awning(256, 262, 202, 7, "#fff", PURPLE) + rect(284, 330, 58, 110, PURPLE, 4) + f'<circle cx="332" cy="388" r="4" fill="#fff"/>' + rect(360, 326, 72, 62, "#fff", 4, PURPLE, 3)
    + box(368, 350, 28, 36) + box(400, 358, 24, 28)
    # 3 ERP: machine hall with a chimney and dials
    + rect(490, 250, 200, 190, "#d5e3f8", 4) + f'<path d="M490 250 l50 -44 v44 l50 -44 v44 l50 -44 v44 l50 -44 v44z" fill="{BLUE}"/>' + rect(512, 278, 70, 70, "#fff", 6, BLUE, 3)
    + "".join(rect(522, 290 + i * 18, 50, 10, BLUE if i != 1 else "#a9c5f3", 3) for i in range(3)) + rect(604, 330, 62, 110, DARK, 4) + rect(512, 366, 70, 40, "#fff", 4)
    # 4 warehouse
    + f'<path d="M722 290 L826 226 L930 290 V440 H722z" fill="#cfeadf"/><path d="M714 292 L826 222 L938 292" fill="none" stroke="{GREEN}" stroke-width="10" stroke-linejoin="round"/>'
    + rect(756, 320, 140, 120, "#fff", 4, GREEN, 4) + box(770, 388, 52, 50) + box(826, 388, 52, 50) + box(798, 336, 52, 50))
    # 5 enterprise tower with a crane
    + rect(976, 60, 150, 380, DARK, 6) + windows(994, 82, 4, 9, 30, 36, 20, 22, "#b39bf7") + rect(1026, 404, 50, 36, "#fff", 3)
    + f'<path d="M1150 440 V30 M1050 30 H1190 M1150 30 L1080 30" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round"/><path d="M1180 30 V96" stroke="{DARK}" stroke-width="3"/>' + box(1162, 96, 36, 34)
    # 6 India market: arcade with arches
    + tall(rect(1200, 250, 204, 190, "#fbe3cd", 4) + rect(1190, 238, 224, 18, ORANGE, 4)
    + "".join(f'<path d="M{x} 440 V346 a28 32 0 0 1 56 0 V440z" fill="#fff" stroke="{ORANGE}" stroke-width="4"/>' for x in (1206, 1274, 1342))
    + f'<path d="M1262 238 a40 44 0 0 1 80 0z" fill="{ORANGE}"/><path d="M1302 194 v-24" stroke="{ORANGE}" stroke-width="5" stroke-linecap="round"/>'
    + "".join(box(x, 412, 28, 26) for x in (1220, 1288, 1356)))
)
names = [(122, "Store add-on"), (357, "Built for small<br>and mid-sized B2B"), (590, "ERP-first"), (826, "Stock and<br>order systems"), (1052, "Enterprise<br>composable"), (1302, "India-market<br>platforms")]
P(
    "six-kinds-of-platform",
    "B2B commerce platforms compared",
    "Six kinds of platform on one street",
    "They all say “B2B commerce” on the sign. Find the kind that matches how you sell, then compare vendors inside it.",
    svg(f'<line x1="0" y1="{F}" x2="1424" y2="{F}" stroke="{LINE}" stroke-width="5"/>' + street)
    + "".join(T(x, 456, n, 19, 220) for x, n in names),
    foot="Six categories of B2B commerce platform",
)

# ---------------------------------------------------------------- 1 three ledges, no steps between
cliff = ('<path d="M0 520 V430 H450 V520z" fill="#ddd5fc"/><path d="M450 520 V300 H930 V520z" fill="#b39bf7"/><path d="M930 520 V160 H1424 V520z" fill="#6d5df6"/>'
         '<path d="M0 430 H450" stroke="#8662f2" stroke-width="8"/><path d="M450 300 H930" stroke="#6d5df6" stroke-width="8"/><path d="M930 160 H1424" stroke="#3b3466" stroke-width="8"/>')
ladder = lambda x, y, n: f'<path d="M{x} {y} v{-n * 24 - 12} M{x + 40} {y} v{-n * 24 - 12}" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/>' + "".join(f'<path d="M{x} {y - 20 - i * 24} h40" stroke="{WOOD}" stroke-width="6"/>' for i in range(n))
kiosk = rect(60, 340, 110, 86, "#fff", 4, PURPLE, 4) + awning(54, 330, 122, 5, "#ddd5fc", PURPLE) + rect(78, 376, 30, 50, PURPLE, 3)
shop = rect(560, 160, 200, 136, "#fff", 4, PURPLE, 4) + awning(550, 146, 220, 7, "#ddd5fc", PURPLE) + rect(584, 214, 48, 82, PURPLE, 3) + rect(656, 210, 80, 50, "#efeaff", 3, PURPLE, 3)
tower = rect(1100, 0, 156, 156, DARK, 4) + windows(1118, 16, 4, 4, 32, 34, 22, 20, "#b39bf7")
P(
    "three-price-ledges",
    "The pricing problem",
    "Three price levels, and no steps between them",
    "Published prices sit in three bands with large gaps, so work out which level you are on before you book a demo.",
    svg(cliff + kiosk + shop + tower + ladder(385, 426, 4) + person(300, 426, ORANGE, 1.0, "up") + ladder(850, 296, 3).replace(WOOD, "#8a6a3c"))
    + T(225, 446, "Entry B2B tools", 20, 400) + T(225, 474, "$39–$173 a month", 26, 420, "var(--p700)", 800)
    + T(690, 340, "Mid-market platforms", 22, 420) + T(690, 376, "$1,499–$2,500 a month", 34, 470, "var(--ink)", 800)
    + T(1177, 214, "Enterprise platforms", 24, 440, "#fff") + T(1177, 252, "$40,000+ a year", 42, 460, "#fff", 800) + T(1177, 312, "before implementation", 20, 440, "#e6e0ff", 600)
    + '<div class="bub" style="left:206px;top:144px">“Where do I go<br>from here?”</div>',
    foot="Published entry prices, late 2026. Heights are not to scale",
    css=".bub{position:absolute;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 18px;font-size:20px;font-weight:600;color:var(--ink);line-height:1.35;box-shadow:0 10px 26px rgba(27,19,64,.08)}",
)

# ---------------------------------------------------------------- 2 conveyor with four gates
B = 300
gx = [290, 570, 850, 1130]
belt = (rect(0, B, 1424, 26, DARK, 13) + "".join(f'<circle cx="{x}" cy="{B + 13}" r="8" fill="{GREY}"/>' for x in range(20, 1424, 46)))
for x in gx:  # belt legs, set away from the bins
    belt += f'<path d="M{x + 100} {B + 26} V500" stroke="{GREY}" stroke-width="8"/>'
cols = [WOOD2, "#c9b8fa", "#a9c5f3", "#8fd3b6"]


def stack(x, n):
    return "".join(box(x + i % 3 * 48, B - 46 - i // 3 * 48, 44, 44, cols[i % 4]) for i in range(n))


gates = ""
for i, x in enumerate(gx):
    gates += (f'<path d="M{x - 44} {B} V108 H{x + 44} V{B}" fill="none" stroke="{PURPLE}" stroke-width="14" stroke-linejoin="round"/>'
              + "".join(f'<path d="M{x - 30 + k * 15} 116 v{50 + (k % 2) * 14}" stroke="#c9b8fa" stroke-width="9" stroke-linecap="round"/>' for k in range(5))
              + f'<path d="M{x - 66} 420 L{x - 54} 500 H{x + 54} L{x + 66} 420z" fill="#fff" stroke="{GREY}" stroke-width="5" stroke-linejoin="round"/>'
              + f'<path d="M{x} {B + 40} v50 m-10 -12 l10 14 l10 -14" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    n = [3, 2, 2, 1][i]  # 9 > 6 > 4 > 2 > 1 on the belt
    gates += "".join(box(x - 44 + (k % 2) * 46, 456 - (k // 2) * 40, 40, 38, "#e4e1ef", GREY) if n > 1 else box(x - 20, 456, 40, 38, "#e4e1ef", GREY) for k in range(n))
qs = ["Catalogue<br>or quote?", "Does your ERP<br>set prices?", "Retail and<br>wholesale?", "What is the<br>monthly budget?"]
P(
    "four-gates-shortlist",
    "How to narrow the field fast",
    "Four questions clear most of the list",
    "Answer them before you book a demo. Each one drops the platforms that were never going to fit.",
    svg(belt + gates + stack(40, 9)
        + stack(360, 6) + "".join(box(642 + k * 48, B - 46, 44, 44, cols[k]) for k in range(3)) + "".join(box(666 + k * 48, B - 94, 44, 44, cols[k + 1]) for k in range(1))
        + "".join(box(944 + k * 50, B - 46, 44, 44, cols[k + 1]) for k in range(2)) + box(1256, B - 92, 92, 90, "#bfe8d8", GREEN)
        + f'<path d="M1282 {B - 46} l14 14 l28 -30" fill="none" stroke="{GREEN}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    + "".join(T(x, 34, q, 22, 230) for x, q in zip(gx, qs))
    + T(110, 100, "Every platform<br>on your list", 19, 200, "var(--mute)") + T(1310, 150, "Worth a demo", 21, 190, "var(--green)", 800),
)

# ---------------------------------------------------------------- 3 shelf with fixed tags vs marked-up quote
F = 500
shelf = rect(30, 20, 14, 480, WOOD) + rect(476, 20, 14, 480, WOOD)
for r, y in enumerate((150, 300, 450)):
    shelf += rect(30, y, 460, 16, WOOD, 3)
    for c in range(4):
        x = 62 + c * 104
        if (r, c) == (1, 3):
            shelf += f'<rect x="{x}" y="{y - 86}" width="78" height="84" rx="4" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="7 7"/>'
        else:
            shelf += box(x, y - 86, 78, 86, cols[(r + c) % 4], [WOOD, "#8662f2", BLUE, GREEN][(r + c) % 4])
        shelf += rect(x + 9, y + 1, 60, 24, "#fff", 4, DARK, 2)
prices = [["$4.20", "$1.10", "$8.75", "$2.60"], ["$3.35", "$6.90", "$0.85", "$5.40"], ["$7.15", "$2.05", "$9.30", "$1.75"]]
tags = "".join(f'<div class="pz" style="left:{71 + c * 104}px;top:{y + 2}px">{prices[r][c]}</div>' for r, y in enumerate((150, 300, 450)) for c in range(4))
table = rect(868, 404, 452, 18, WOOD, 4) + f'<path d="M900 422 V{F} M1288 422 V{F}" stroke="#8a6a3c" stroke-width="12"/>'
P(
    "shelf-or-table",
    "The shortlist by fit",
    "Is the price on the shelf, or agreed at the table?",
    "Catalogue-led platforms are built for the first kind of order. Quote-led platforms are built for the second.",
    svg(f'<line x1="0" y1="{F}" x2="1424" y2="{F}" stroke="{LINE}" stroke-width="5"/><line x1="712" y1="0" x2="712" y2="{F - 8}" stroke="{LINE}" stroke-width="4" stroke-dasharray="10 10"/>'
        + shelf + person(590, F, ORANGE, 1.45, "forward", flip=False) + box(612, F - 178, 64, 60, cols[(1 + 3) % 4], WOOD)
        + person(790, F, BLUE, 1.45, "forward") + table + person(1384, F, ORANGE, 1.45, "forward", flip=True))
    + tags
    + """<div class="qt"><b>Quote for 500 valves</b>
<div class="ln"><s>$9.80 each</s><i>first offer</i></div>
<div class="ln"><s>$8.90 each</s><i>buyer asks</i></div>
<div class="ln ok"><span>$9.35 each</span><i>agreed, Net 45</i></div></div>"""
    + T(600, 90, "Catalogue-led", 24, 200) + T(600, 124, "Pick it at a<br>price already set", 18, 190, "var(--mute)", 500)
    + T(1094, 0, "Quote-led", 24, 300) + T(1094, 34, "Two or three rounds before there is an order", 18, 500, "var(--mute)", 500),
    css="""
.pz{position:absolute;width:60px;text-align:center;font-size:15px;font-weight:700;color:var(--ink);line-height:22px}
.qt{position:absolute;left:924px;top:88px;width:340px;height:310px;background:#fff;border:2px solid #d6d2e6;border-radius:6px;padding:26px 28px;transform:rotate(-1.5deg);box-shadow:0 14px 30px rgba(27,19,64,.12);font-size:20px;color:var(--ink)}
.qt b{display:block;font-size:22px;padding-bottom:14px;border-bottom:2px solid var(--line)}
.ln{display:flex;justify-content:space-between;align-items:baseline;padding:14px 0 0;font-size:26px;font-weight:700}
.ln s{color:var(--faint);text-decoration-color:#e5484d;text-decoration-thickness:4px}.ln i{font-size:17px;font-weight:600;color:var(--mute)}
.ln.ok{margin-top:16px;color:var(--green)}.ln.ok i{color:var(--green)}
""",
)


# ---------------------------------------------------------------- 4 master clock
def clock(cx, cy, r, hh, mm, rim, face="#fff"):
    a, b = math.radians((hh % 12 + mm / 60) * 30 - 90), math.radians(mm * 6 - 90)
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{face}" stroke="{rim}" stroke-width="{r * .13:.1f}"/>'
    for i in range(12):
        t = math.radians(i * 30)
        s += f'<line x1="{cx + math.cos(t) * r * .76:.1f}" y1="{cy + math.sin(t) * r * .76:.1f}" x2="{cx + math.cos(t) * r * .87:.1f}" y2="{cy + math.sin(t) * r * .87:.1f}" stroke="{DARK}" stroke-width="{r * .035:.1f}"/>'
    s += f'<line x1="{cx}" y1="{cy}" x2="{cx + math.cos(a) * r * .46:.1f}" y2="{cy + math.sin(a) * r * .46:.1f}" stroke="{DARK}" stroke-width="{r * .09:.1f}" stroke-linecap="round"/>'
    s += f'<line x1="{cx}" y1="{cy}" x2="{cx + math.cos(b) * r * .68:.1f}" y2="{cy + math.sin(b) * r * .68:.1f}" stroke="{DARK}" stroke-width="{r * .06:.1f}" stroke-linecap="round"/>'
    return s + f'<circle cx="{cx}" cy="{cy}" r="{r * .07:.1f}" fill="{rim}"/>'


F = 500
tower = (f'<path d="M80 {F} L104 190 H336 L360 {F}z" fill="#d5e3f8"/><path d="M84 190 L220 20 L356 190z" fill="{BLUE}"/><rect x="104" y="180" width="232" height="16" fill="{DARK}"/>'
         + clock(220, 300, 88, 10, 10, BLUE) + rect(186, 424, 68, 76, DARK, 6))
small = [(610, "Storefront"), (830, "Sales team"), (1050, "Buyer portal")]
wires = "".join(f'<path d="M320 300 H420 V70 H{x} V150" fill="none" stroke="{BLUE}" stroke-width="5"/>' for x, _ in small)
posts = "".join(f'<path d="M{x} 270 V{F}" stroke="{GREY}" stroke-width="12"/><rect x="{x - 36}" y="{F - 10}" width="72" height="12" rx="4" fill="{GREY}"/>' + clock(x, 210, 60, 10, 10, BLUE) for x, _ in small)
stray = f'<path d="M1310 270 V{F}" stroke="{GREY}" stroke-width="12"/><rect x="1274" y="{F - 10}" width="72" height="12" rx="4" fill="{GREY}"/>' + clock(1310, 210, 60, 1, 35, RED) + f'<path d="M1310 150 V96" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 11"/>'
P(
    "erp-master-clock",
    "ERP-governed distribution",
    "If the ERP sets the time, everything should follow it",
    "ERP-first platforms show the prices, credit and stock your ERP already holds. A second copy soon tells a different story.",
    svg(f'<line x1="0" y1="{F}" x2="1424" y2="{F}" stroke="{LINE}" stroke-width="5"/>' + wires + tower + posts + stray)
    + T(220, 118, "ERP", 34, 140, "#fff", 800)
    + "".join(f'<div class="sg" style="left:{x}px"><b>{n}</b>M8 bolt $0.42</div>' for x, n in small)
    + '<div class="sg bad" style="left:1310px"><b>Its own copy</b>M8 bolt $0.38</div>'
    + T(1310, 58, "Not connected", 19, 180, "var(--red)", 700)
    + T(735, 24, "Prices, credit limits and stock come from one place", 20, 560, "var(--ink)", 700),
    css="""
.sg{position:absolute;top:320px;transform:translateX(-50%);width:176px;padding:14px 10px;background:#fff;border:3px solid #2f6fe0;border-radius:8px;text-align:center;font-size:18px;font-weight:600;color:var(--body);line-height:1.45}
.sg b{display:block;font-size:20px;color:var(--ink)}.sg.bad{border-color:#e5484d;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 5 film strip of one deal
fx = [32 + i * 276 for i in range(5)]
Y, H, W = 118, 258, 256
strip = f'<rect x="0" y="70" width="1424" height="354" rx="10" fill="{DARK}"/>' + "".join(rect(14 + i * 44.4, y, 24, 18, "#fff", 4) for i in range(32) for y in (84, 392))
for i, x in enumerate(fx):
    strip += rect(x, Y, W, H, "#fff" if i == 4 else "#d9d4ec", 6)
g = Y + H - 14
scene = (
    # request
    person(fx[0] + 66, g, ORANGE, 1.0, "forward") + rect(fx[0] + 128, Y + 104, 100, 78, "#fff", 4, GREY, 3) + f'<path d="M{fx[0] + 128} {Y + 106} l50 40 l50 -40" fill="none" stroke="{GREY}" stroke-width="4"/>'
    # quote
    + person(fx[1] + 192, g, BLUE, 1.0, "forward", flip=True) + rect(fx[1] + 30, Y + 86, 94, 124, "#fff", 4, GREY, 3) + "".join(f'<path d="M{fx[1] + 44} {Y + 110 + k * 20} h{66 - (k == 3) * 26}" stroke="{PURPLE if k == 3 else "#b9b4d0"}" stroke-width="7" stroke-linecap="round"/>' for k in range(4))
    # counter
    + person(fx[2] + 44, g, ORANGE, 1.0, "forward") + person(fx[2] + 212, g, BLUE, 1.0, "forward", flip=True) + f'<path d="M{fx[2] + 112} {Y + 142} h32 m-8 -8 l8 8 l-8 8 M{fx[2] + 144} {Y + 168} h-32 m8 -8 l-8 8 l8 8" fill="none" stroke="{RED}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    # approval
    + person(fx[3] + 62, g, GREEN, 1.0, "forward") + rect(fx[3] + 118, Y + 96, 114, 114, "#fff", 4, GREY, 3) + f'<g transform="rotate(-10 {fx[3] + 174} {Y + 152})">' + rect(fx[3] + 130, Y + 134, 88, 36, "none", 6, GREEN, 4) + "</g>"
    # order
    + person(fx[4] + 62, g, ORANGE, 1.0, "forward") + box(fx[4] + 122, Y + 172, 60, 60) + box(fx[4] + 184, Y + 172, 60, 60) + box(fx[4] + 153, Y + 112, 60, 60) + rect(fx[4] + 116, Y + 232, 132, 10, WOOD, 2)
)
br = lambda x1, x2, y, up, c: f'<path d="M{x1} {y} v{-18 if up else 18} H{x2} v{18 if up else -18}" fill="none" stroke="{c}" stroke-width="5" stroke-linejoin="round"/>'
labels = ["Request", "Quote", "Counter-offer", "Approval", "Order"]
P(
    "film-strip-of-a-deal",
    "Quoting-led distribution",
    "Five scenes in a quoted deal, four of them off camera",
    "When revenue comes through quotes, price and margin are settled long before anyone presses “place order”.",
    svg(strip + scene + br(fx[0], fx[3] + W, 58, True, GREY) + br(fx[4], fx[4] + W, 58, True, ORANGE) + br(fx[0], fx[4] + W, 438, False, PURPLE))
    + "".join(T(x + W / 2, Y + 14, n, 21, W) for x, n in zip(fx, labels))
    + f'<div class="ap" style="left:{fx[3] + 174}px;top:{Y + 152}px">Approved</div>'
    + T((fx[0] + fx[3] + W) / 2, 2, "On a catalogue-led platform, these usually happen in email and calls", 20, 900, "var(--mute)", 600) + T(fx[4] + W / 2, 2, "What it records", 20, 256, "#b85c14", 700)
    + T(712, 470, "A quoting-led platform covers the whole deal", 24, 900, "var(--p700)", 800),
    css=".ap{position:absolute;transform:translate(-50%,-50%) rotate(-10deg);font-size:16px;font-weight:800;color:var(--green)}",
)
