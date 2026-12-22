"""Infographics for /compare/buyience-vs-bigcommerce-b2b-edition-a-side-by-side-comparison.

Hand-built scenes, one picture per idea (see CLAUDE.md "Blog guide images").
Plan prices on "b2b-on-the-top-floor" are BigCommerce's published ones: keep them in sync with the page.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon  # noqa: E402
from scene import *  # noqa: E402,F403

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = slides(D)
F = 500

# ---------------------------------------------------------------- 0 hero: container ship and harbour tug
SEA = 432
wave = lambda y, c, o: f'<path d="M-88 {y} ' + " ".join("q22 -16 44 0 t44 0" for _ in range(19)) + f' V512 H-88z" fill="{c}" opacity="{o}"/>'
cont, ct = "", ""
grid = [(182, 304, "ERP connectors", 2), (392, 304, "Purchase orders", 1), (602, 304, "Buyer portal", 3),
        (182, 238, "Retail and trade", 3), (392, 238, "Several storefronts", 0), (602, 238, "Trade accounts", 2),
        (392, 172, "Native quoting", 1), (602, 172, "12 languages", 0)]
for x, y, n, k in grid:
    c, e = PAIRS[k]
    cont += rect(x, y, 204, 62, c, 3, e, 3) + "".join(line(f"M{x + 12 + i * 20} {y + 6} v7 M{x + 12 + i * 20} {y + 49} v7", e, 2) for i in range(10))
    ct += T(x + 102, y + 18, n, 19, 204)
ship = (rect(48, 150, 110, 216, "#fff", 6, DARK, 4) + rect(36, 132, 134, 28, DARK, 4) + "".join(rect(64 + i * 30, 178 + r * 44, 20, 22, "#a9c5f3", 3) for i in range(3) for r in range(4)) + rect(82, 88, 40, 44, BLUE, 4)
        + f'<path d="M20 366 H884 L836 500 H64z" fill="{BLUE}"/><path d="M41 432 H860 L836 500 H64z" fill="#1d4fa8"/>')
tug = (rect(1156, 268, 120, 82, "#fff", 6, DARK, 4) + rect(1144, 252, 144, 22, PURPLE, 4) + "".join(rect(1170 + i * 34, 290, 24, 26, "#c9b8fa", 3) for i in range(3)) + rect(1292, 274, 36, 76, ORANGE, 4) + rect(1292, 288, 36, 12, "#fff")
       + f'<path d="M1040 350 H1390 L1360 490 H1090z" fill="{PURPLE}"/>' + "".join(f'<circle cx="{1086 + i * 62}" cy="376" r="15" fill="none" stroke="{DARK}" stroke-width="9"/>' for i in range(5))
       + line("M1216 252 V196", DARK, 6) + f'<path d="M1216 196 h66 l-14 17 l14 17 h-66z" fill="{ORANGE}"/>')
P(
    "container-ship-and-tug",
    "BigCommerce B2B Edition and Buyience",
    "A container ship and a harbour tug",
    "B2B Edition carries far more. Buyience is smaller and does one close-up job: quotes that get negotiated.",
    svg(cont + ship + line("M884 372 Q960 420 1040 362", GREY, 4, "2 9") + tug + wave(SEA, "#a9c5f3", .75) + wave(SEA + 34, "#7ea9ee", .8))
    + ct + T(500, 382, "BigCommerce B2B Edition", 25, 480, "#fff", 800) + T(500, 106, "Eight jobs on board, all of them real", 20, 400, MUTE, 600)
    + T(1216, 398, "Buyience", 22, 200, "#fff", 800)
    + T(1216, 60, "Live negotiation", 24, 340, "var(--p700)", 800) + T(1216, 94, "Margin floor on every line", 24, 360, "var(--p700)", 800) + T(1216, 132, "Easy to turn in tight water", 20, 340, MUTE, 500),
    foot="Drawn as a comparison of scope, not to scale",
)


# ---------------------------------------------------------------- 1 one trunk, four shops
def shop(x, y, c, e):
    return (rect(x - 74, y + 24, 148, 92, "#fff", 4, e, 4) + awning(x - 84, y, 168, 6, c, e, 20) + rect(x - 56, y + 56, 36, 60, e, 3) + rect(x + 2, y + 52, 54, 36, c, 3, e, 3))


shops = [(210, 168, 1, "Brand A store"), (540, 60, 0, "Consumer store"), (884, 60, 2, "Regional store"), (1214, 168, 3, "Trade portal")]
leaf = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}"/>' for x, y, a, b, c in
               [(712, 120, 330, 130, "#dff2ea"), (250, 210, 230, 130, "#dff2ea"), (1174, 210, 230, 130, "#dff2ea"), (470, 140, 200, 120, "#cfeadf"), (954, 140, 200, 120, "#cfeadf")])
trunk = (f'<path d="M640 {F} C672 440 676 380 668 300 H756 C748 380 752 440 784 {F}z" fill="{WOOD}"/>'
         + line("M690 330 C660 250 420 330 210 292 M700 330 C690 260 590 260 540 184 M724 330 C734 260 834 260 884 184 M734 330 C764 250 1004 330 1214 292", WOOD, 20)
         + line(f"M650 {F} C600 514 560 506 520 520 M774 {F} C824 514 864 506 904 520", WOOD, 12))
P(
    "one-trunk-four-shops",
    "Where B2B Edition is stronger",
    "Four shopfronts growing from one trunk",
    "B2B Edition can run several storefronts, retail and trade together, from one backend. Buyience doesn’t offer that.",
    svg(leaf + ground(F) + trunk + "".join(shop(x, y, *PAIRS[k]) for x, y, k, _ in shops))
    + "".join(T(x, y - 38, n, 21, 200) for x, y, _, n in shops)
    + '<div class="pl">One backend</div>' + T(330, 392, "One catalogue", 24, 320, GREEN, 800) + T(330, 426, "Products and prices are kept in one place", 20, 420, MUTE, 500)
    + T(1094, 392, "One stock count", 24, 320, GREEN, 800) + T(1094, 426, "Every shopfront sells from the same pool", 20, 420, MUTE, 500),
    css=".pl{position:absolute;left:712px;top:388px;transform:translateX(-50%);background:#fff;border:4px solid #8a6a3c;border-radius:8px;padding:10px 18px;font-size:22px;font-weight:800;color:var(--ink);white-space:nowrap}",
)

# ---------------------------------------------------------------- 2 lift that stops one floor short
FL = [(392, "Core", "$39 a month"), (284, "Growth", "$105 a month"), (176, "Scale", "$399 a month"), (46, "B2B Edition", "Price by quote")]
bx, bw = 400, 640
b = rect(bx, 46, bw, 454, "#fff", 4, DARK, 6) + rect(bx, 46, bw, 130, "#ddd5fc", 4, DARK, 6) + f'<path d="M{bx - 24} 46 H{bx + bw + 24} L{bx + bw} 8 H{bx}z" fill="{DARK}"/>'
for y, _, _ in FL[:3]:
    b += line(f"M{bx} {y} H{bx + bw}", DARK, 6)
SX = 470  # lift shaft
b += rect(SX, 176, 100, 324, "#ece9f6", 0, DARK, 4) + rect(SX, 46, 100, 130, "#c9b8fa", 0, DARK, 4) + line(f"M{SX + 50} 100 V186", GREY, 4)
b += rect(SX + 8, 186, 84, 94, "#fff", 4, ORANGE, 5) + person(SX + 50, 278, ORANGE, .5, "up")
b += f'<path d="M{SX + 34} 102 v-14 a16 16 0 0 1 32 0 v14" fill="none" stroke="{DARK}" stroke-width="7"/>' + rect(SX + 24, 100, 52, 42, "#f5c542", 6, DARK, 4)
crowd = person(80, F, GREEN, 1.15, "up") + person(160, F, PURPLE, 1.15) + person(240, F, ORANGE, 1.15, "up") + person(320, F, BLUE, 1.15)
furn = "".join(box(930 + i * 36, y - h, 32, h, *PAIRS[(i + j) % 4]) for j, (y, n) in enumerate([(497, 1), (389, 2), (281, 2)]) for i in range(n + 0) for h in (32,))
furn += person(890, 176, PURPLE, .62, "forward") + person(990, 176, BLUE, .62, "forward", flip=True) + rect(916, 130, 48, 8, WOOD, 2) + line("M922 138 V174 M958 138 V174", WOOD, 5)
P(
    "b2b-on-the-top-floor",
    "The cost question",
    "The B2B floor is above where the standard lift stops",
    "Core, Growth and Scale have a price on the door. B2B Edition starts with a sales conversation.",
    svg(ground(F) + b + furn + crowd + line("M1140 110 H1064 m16 -14 l-16 14 l16 14", PURPLE, 6) + line("M1140 338 H1064 m16 -14 l-16 14 l16 14", GREEN, 6))
    + "".join(T(726, y + (28 if i < 3 else 34), f'{n}<br><span style="font-size:20px;font-weight:600;color:var(--mute)">{p}</span>', 26, 280, INK, 800) for i, (y, n, p) in enumerate(FL))
    + T(1290, 66, "Ask sales", 26, 260, "var(--p700)", 800) + T(1290, 102, "Get the platform and B2B fees on two lines", 20, 260, MUTE, 500)
    + T(1290, 294, "Sign up today", 26, 260, GREEN, 800) + T(1290, 330, "Good for a store, but B2B Edition is not included", 20, 260, MUTE, 500)
    + T(200, 226, "“Which floor<br>is wholesale?”", 24, 300, INK, 700),
    foot="BigCommerce list prices, billed monthly, December 2026",
)


# ---------------------------------------------------------------- 3 chess by post, or across one board
def board(x, y, q, pcs, edge=DARK):
    s = rect(x - 8, y - 8, q * 6 + 16, q * 6 + 16, edge, 6)
    s += "".join(rect(x + c * q, y + r * q, q, q, "#fff" if (r + c) % 2 else "#c9b8fa") for r in range(6) for c in range(6))
    for c, r, f in pcs:
        cx, cy, k = x + (c + .5) * q, y + (r + .5) * q, q * .3
        s += f'<path d="M{cx - k} {cy + k} H{cx + k} L{cx + k * .45} {cy - k * .1} H{cx - k * .45}z" fill="{f}"/><circle cx="{cx}" cy="{cy - k * .45}" r="{k * .55}" fill="{f}"/>'
    return s


same = [(0, 5, BLUE), (2, 4, BLUE), (4, 5, BLUE), (1, 0, ORANGE), (3, 1, ORANGE), (5, 0, ORANGE)]
A, B = same + [(3, 3, RED)], same + [(4, 2, RED)]
C = same + [(3, 3, GREEN)]
mv = [("1", "Rep quotes", "$9.80"), ("2", "Buyer asks", "$8.90"), ("3", "Rep offers", "$9.35"), ("4", "Agreed", "$9.35")]
P(
    "chess-by-post",
    "Where the real difference lies",
    "Chess by post, or across one board",
    "Both platforms can send a quote. The difference shows once each side starts moving the price.",
    svg(ground(F) + line("M716 0 V480", LINE, 4, "10 10")
        + board(28, 100, 32, A) + board(450, 100, 32, B) + person(124, F, BLUE, 1.12, "up") + person(546, F, ORANGE, 1.12, "up", flip=True)
        + envelope(286, 128, 98, 64, BLUE) + line("M262 214 H408 m-12 -10 l12 10 l-12 10", BLUE, 5) + envelope(286, 236, 98, 64, ORANGE) + line("M408 322 H262 m12 -10 l-12 10 l12 10", ORANGE, 5)
        + person(806, F, BLUE, 1.3, "forward") + person(1140, F, ORANGE, 1.3, "forward", flip=True) + board(876, 130, 32, C) + line("M972 330 V498 M922 498 H1022", DARK, 12))
    + T(335, 0, "Quote sent, reply by email", 25, 560, INK, 800) + T(335, 38, "Two boards that can stop matching", 20, 560, MUTE, 500)
    + T(1064, 0, "One shared workspace", 25, 560, "var(--p700)", 800) + T(1064, 38, "One position, and every move written down", 20, 560, MUTE, 500)
    + T(335, 340, "“Is that v2 or v3?”", 21, 220, "var(--red)", 700)
    + '<div class="mv"><b>Moves</b>' + "".join(f'<div class="{"ok" if n == "4" else ""}"><i>{n}</i><span>{w}</span><u>{p}</u></div>' for n, w, p in mv) + "</div>",
    css="""
.mv{position:absolute;left:1204px;top:122px;width:220px;background:#fff;border:2px solid #c9b8fa;border-radius:10px;padding:14px 16px;color:var(--ink);font-size:17px}
.mv b{display:block;font-size:20px;padding-bottom:6px}.mv div{display:flex;gap:8px;padding:9px 0;border-top:2px solid var(--line);font-weight:600}
.mv i{font-style:normal;color:var(--mute);width:12px}.mv span{flex:1;white-space:nowrap}.mv u{text-decoration:none;font-weight:800}.mv .ok{color:var(--green)}.mv .ok i{color:var(--green)}
""",
)

# ---------------------------------------------------------------- 4 scanner before the quote leaves
BY = 372
belt = lambda x, w, y: rect(x, y, w, 24, DARK, 12) + "".join(f'<circle cx="{i}" cy="{y + 12}" r="7" fill="{GREY}"/>' for i in range(x + 16, x + w - 8, 40))


def case(x, y, w, h, c, e):
    return line(f"M{x + w / 2 - 20} {y} v-14 h40 v14", e, 7) + rect(x, y, w, h, c, 8, e, 4) + line(f"M{x + 22} {y} V{y + h} M{x + w - 22} {y} V{y + h}", e, 3)


scan = rect(400, 196, 300, 176, "#efeaff", 14, PURPLE, 6) + "".join(line(f"M{x} 214 v{120 + (i % 2) * 14}", "#c9b8fa", 12) for i, x in enumerate((420, 442, 658, 680))) + line("M430 396 V498 M670 396 V498 M60 396 V498", GREY, 9)
mon = rect(330, 20, 440, 126, DARK, 12) + line("M550 146 V196", DARK, 14)
up = line("M718 340 H790 V226 H842 m-12 -10 l12 10 l-12 10", GREEN, 7)
dn = line("M718 340 H790 V432 H842 m-12 -10 l12 10 l-12 10", RED, 7)
P(
    "scanner-before-the-quote-leaves",
    "Margin checked before sending",
    "Scan every line before the quote leaves",
    "A line above its floor goes straight to the buyer. A line below it goes to an approver first.",
    svg(ground(F) + belt(0, 716, BY) + case(56, 282, 150, 90, *PAIRS[2]) + case(236, 282, 130, 90, *PAIRS[0]) + scan + case(478, 268, 144, 104, "#fbdcdc", RED)
        + mon + up + dn + belt(860, 330, 262) + case(890, 172, 150, 90, *PAIRS[3]) + envelope(1064, 196, 96, 64, GREEN)
        + rect(1000, 420, 200, 14, WOOD, 3) + line(f"M1018 434 V{F} M1182 434 V{F}", "#8a6a3c", 9) + case(866, 410, 110, 88, "#fbdcdc", RED) + person(1240, F, ORANGE, 1.0, "forward", flip=True) + rect(1070, 344, 64, 76, "#fff", 4, GREY, 3) + line("M1084 364 H1120 M1084 382 H1120", GREY, 5) + line("M1084 402 H1108", RED, 5))
    + '<div class="mn"><b>40 valves, 8% off</b><div><span>Offered</span><u>$46.00</u></div><div><span>Floor</span><u>$47.00</u></div><em>$1.00 below floor</em></div>'
    + T(131, 316, "Hoses", 20, 110) + T(301, 316, "Gauges", 20, 110) + T(550, 308, "Valves", 22, 130, "#a3262b") + T(965, 206, "Fittings", 20, 120)
    + T(1025, 120, "Above floor", 24, 330, GREEN, 800) + T(1290, 212, "Sent to<br>the buyer", 22, 180, INK, 700)
    + T(1025, 304, "Below floor", 24, 330, "var(--red)", 800) + T(1346, 396, "Approver<br>decides first", 22, 170, INK, 700)
    + T(180, 206, "Quote lines waiting", 20, 300, MUTE, 600),
    css="""
.mn{position:absolute;left:350px;top:36px;width:400px;color:#fff;font-size:20px;font-weight:600}
.mn b{display:block;font-size:21px;font-weight:800;padding-bottom:4px}.mn div{display:flex;justify-content:space-between;width:200px;line-height:30px;color:#d9d4ec}.mn u{text-decoration:none;color:#fff;font-weight:800}
.mn em{position:absolute;right:0;top:50px;font-style:normal;background:#e5484d;border-radius:8px;padding:8px 12px;font-size:18px;font-weight:800;white-space:nowrap}
""",
)


# ---------------------------------------------------------------- 5 thermometers
def thermo(x, v, c, y0=30, h=330):
    top = y0 + h * (1 - v / 20)
    return (rect(x - 26, y0 - 16, 52, h + 50, "#fff", 26, DARK, 5) + f'<circle cx="{x}" cy="{y0 + h + 44}" r="44" fill="#fff" stroke="{DARK}" stroke-width="5"/><rect x="{x - 21}" y="{y0 + h - 10}" width="42" height="40" fill="#fff"/>'
            + f'<circle cx="{x}" cy="{y0 + h + 44}" r="32" fill="{c}"/>' + rect(x - 11, top, 22, y0 + h + 44 - top, c, 11)
            + "".join(line(f"M{x + 34} {y0 + h * (1 - k / 20):.0f} h{18 if k % 10 == 0 else 10}", GREY, 3) for k in range(0, 21, 5)))


tick = lambda x: "".join(T(x + 72, 30 + 330 * (1 - k / 20) - 11, str(k), 17, 40, MUTE, 600) for k in (0, 10, 20))
rd = [(90, 3, BLUE, "Revised more<br>than once"), (300, 2, BLUE, "Closed below<br>target margin"), (814, 14, RED, "Revised more<br>than once"), (1024, 11, RED, "Closed below<br>target margin")]
P(
    "quote-check-up",
    "How to decide",
    "Take the temperature of last quarter’s quotes",
    "Pull 20 quotes and count two things. The readings tell you whether negotiation is where the money goes.",
    svg(line("M712 0 V500", LINE, 4, "10 10") + "".join(thermo(x, v, c) for x, v, c, _ in rd))
    + "".join(tick(x) + T(x, 458, t, 20, 200) + T(x, 392, str(v), 24, 60, "#fff", 800) for x, v, c, t in rd)
    + T(556, 110, "Both low", 30, 240, BLUE, 800) + T(556, 156, "Your quoting is structured. B2B Edition is likely enough, so decide on budget and ecosystem.", 20, 230, "var(--body)", 500)
    + T(1296, 110, "Both high", 30, 240, "var(--red)", 800) + T(1296, 156, "Deals are decided in the back-and-forth. Look hard at negotiation and margin control.", 20, 240, "var(--body)", 500),
    foot="Illustrative readings out of 20 quotes",
)
