"""Infographics for /compare/buyience-vs-shopify-plus-for-b2b-which-fits-wholesale-distributors.

Hand-built scenes, one picture per idea (see CLAUDE.md "Blog guide images").
The 35-line order on "thirty-five-lines" is the worked example on the page: keep both in sync.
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


# ---------------------------------------------------------------- 0 hero: off the rack vs made to measure
def jacket(x, y, c, e, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-26 0 L-60 22 L-70 130 H-46 L-42 62 V160 H42 V62 L46 130 H70 L60 22 L26 0 L0 34z" fill="{c}" stroke="{e}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M0 34 V160 M-26 0 L0 60 L26 0" fill="none" stroke="{e}" stroke-width="4" stroke-linejoin="round"/><circle cx="8" cy="92" r="4" fill="{e}"/><circle cx="8" cy="120" r="4" fill="{e}"/></g>')


rack = line(f"M14 120 H566 M38 120 V{F} M542 120 V{F} M8 {F} H68 M512 {F} H572", DARK, 9)
tags = ""
for i, (x, pr) in enumerate([(122, "$42"), (270, "$58"), (418, "$36")]):
    c, e = PAIRS[i + 1]
    rack += line(f"M{x} 120 q0 -18 12 -14 M{x} 120 V146 L{x - 30} 172 M{x} 146 L{x + 30} 172", GREY, 4) + jacket(x, 170, c, e, 1.0)
    rack += line(f"M{x + 50} 296 V338", GREY, 2) + rect(x + 14, 338, 72, 38, "#fff", 6, DARK, 3)
    tags += T(x + 50, 344, pr, 21, 72)
podium = rect(930, 460, 190, 40, "#ddd5fc", 6)
cloth = rect(1216, 130, 14, 370, WOOD) + rect(1400, 130, 14, 370, WOOD)
for r, y in enumerate((230, 340, 450)):
    cloth += rect(1216, y, 198, 14, WOOD, 3)
    for k in range(3):
        c, e = PAIRS[(r + k) % 4]
        cloth += f'<circle cx="{1262 + k * 54}" cy="{y - 25}" r="23" fill="{c}" stroke="{e}" stroke-width="4"/><circle cx="{1262 + k * 54}" cy="{y - 25}" r="7" fill="#fff" stroke="{e}" stroke-width="3"/>'
tape = line("M874 366 H978", "#f5c542", 13) + "".join(line(f"M{x} 361 v7", DARK, 2) for x in range(884, 976, 11))
pins = [(1140, 252, "Tier"), (1140, 304, "Volume"), (1140, 356, "Contract")]
P(
    "off-the-rack-or-made-to-measure",
    "Shopify Plus and Buyience",
    "Off the rack, or made to measure?",
    "Both sell to trade buyers. One is built for prices that are already set, the other for prices worked out per order.",
    svg(ground(F) + line("M712 10 V480", LINE, 4, "10 10") + rack + person(654, F, ORANGE, 1.4, "forward", flip=True)
        + podium + person(1024, 460, ORANGE, 1.4, "down") + person(810, F, PURPLE, 1.4, "forward") + tape + cloth
        + "".join(line(f"M1070 {y + 17} H1090", PURPLE, 3, "2 7") for _, y, _ in pins))
    + tags + T(270, 0, "Shopify Plus", 28, 400, INK, 800) + T(270, 40, "Buyers pick a known item at an agreed price", 20, 480, MUTE, 500)
    + T(1068, 0, "Buyience", 28, 400, "var(--p700)", 800) + T(1068, 40, "Each line is priced for that customer and that quantity", 20, 600, MUTE, 500)
    + "".join(f'<div class="pin" style="left:{x}px;top:{y}px">{n}</div>' for x, y, n in pins),
    css=".pin{position:absolute;transform:translateX(-50%);background:#fff;border:2px solid #c9b8fa;border-radius:8px;width:92px;text-align:center;font-size:17px;font-weight:700;color:var(--p700);line-height:32px}",
)

# ---------------------------------------------------------------- 1 one stockroom, two counters
room = rect(470, 90, 484, 410, "#efeaff", 6) + f'<path d="M452 94 L712 6 L972 94z" fill="{PURPLE}"/>'
for r, y in enumerate((210, 330, 450)):
    room += rect(500, y, 424, 12, WOOD, 3) + "".join(box(516 + k * 80, y - 72, 66, 72, *PAIRS[(r + k) % 4]) for k in range(5))
left = awning(190, 176, 240, 8, "#fbe3cd", ORANGE) + line(f"M200 190 V{F} M420 190 V{F}", GREY, 7) + person(330, 470, ORANGE, 1.3) + rect(230, 392, 180, 108, "#fbe3cd", 6, ORANGE, 4)
shopper = person(110, F, GREEN, 1.3, "forward") + f'<path d="M150 384 v-14 a14 14 0 0 1 28 0 v14" fill="none" stroke="{GREEN}" stroke-width="4"/>' + rect(140, 384, 48, 56, "#cfeadf", 4, GREEN, 3)
right = awning(994, 176, 240, 8, "#d5e3f8", BLUE) + line(f"M1004 190 V{F} M1224 190 V{F}", GREY, 7) + person(1094, 470, BLUE, 1.3) + rect(1014, 392, 180, 108, "#d5e3f8", 6, BLUE, 4)
truck = person(1390, F, DARK, 1.3, "forward", flip=True) + line("M1346 368 L1330 490 H1250", DARK, 7) + f'<circle cx="1322" cy="492" r="12" fill="{DARK}"/>' + "".join(box(1262, 428 - k * 56, 62, 54, *PAIRS[k]) for k in range(3))
P(
    "one-stockroom-two-counters",
    "Where Shopify Plus is the better choice",
    "One stockroom behind two counters",
    "If you sell to shoppers and to trade accounts, one catalogue and one stock count serving both is a real advantage.",
    svg(ground(F) + room + left + right + shopper + truck)
    + T(712, 54, "Shared stock", 25, 260, "#fff", 800)
    + T(212, 74, "Retail counter", 26, 380, "#b85c14", 800) + T(212, 112, "Shoppers pay at checkout", 20, 380, MUTE, 500)
    + T(1212, 74, "Trade counter", 26, 380, BLUE, 800) + T(1212, 112, "Agreed prices, Net 30", 20, 380, MUTE, 500)
    + T(320, 430, "Order #2041", 19, 170, "#b85c14") + T(1104, 430, "Order #2042", 19, 170, BLUE),
)

# ---------------------------------------------------------------- 2 main line and side road
Y = 168
rails = line(f"M0 {Y} H1424 M0 {Y + 22} H1424", DARK, 6) + "".join(rect(x, Y - 7, 10, 36, WOOD, 2) for x in range(8, 1424, 30))
stops = [(480, "Catalogue"), (780, "Cart"), (1080, "Checkout"), (1340, "Order")]
sign = "".join(line(f"M{x} {Y - 12} V66", GREY, 7) + rect(x - 72, 22, 144, 48, "#fff", 8, DARK, 4) for x, _ in stops)
train = (rect(36, 88, 120, 62, "#c9b8fa", 8, PURPLE, 4) + rect(170, 88, 150, 62, PURPLE, 8) + rect(256, 54, 64, 40, PURPLE, 6) + rect(268, 64, 40, 26, "#fff", 4)
         + box(52, 58, 40, 34) + box(98, 58, 40, 34, *PAIRS[2]) + rect(186, 66, 22, 24, DARK, 3) + line("M156 134 H170", DARK, 7)
         + "".join(f'<circle cx="{x}" cy="154" r="13" fill="{DARK}"/><circle cx="{x}" cy="154" r="5" fill="#fff"/>' for x in (64, 128, 200, 246, 292)))
road_d = "M480 198 C480 330 380 392 520 392 H1120 C1300 392 1340 320 1340 198"
road = line(road_d, "#d9d4ec", 54).replace('cap="round"', 'cap="butt"') + line(road_d, "#fff", 5, "20 20")
st = [(560, "mail", "Price asked<br>by email", ORANGE), (830, "phone", "Counter-offer<br>on a call", ORANGE), (1100, "sheet", "Margin checked<br>in a spreadsheet", ORANGE)]
stn = "".join(f'<div class="ic" style="left:{x}px">{icon(n, 46, c)}</div>' + T(x, 448, t, 20, 220) for x, n, t, c in st)
P(
    "main-line-and-side-road",
    "Where the fit breaks down",
    "A quoted deal has to leave the main line",
    "Shopify runs smoothly from catalogue to checkout. When a price has to be discussed, the work goes round by road.",
    svg(rails + sign + train + road)
    + "".join(T(x, 33, n, 21, 144) for x, n in stops) + stn
    + T(180, 262, "Standard orders", 24, 320, "var(--p700)", 800) + T(180, 296, "stay on the rails", 20, 320, MUTE, 500)
    + T(180, 372, "Quoted orders", 24, 320, "#b85c14", 800) + T(180, 406, "happen off the platform,<br>then come back as an order", 20, 320, MUTE, 500),
    css=".ic{position:absolute;top:346px;width:92px;height:92px;transform:translateX(-50%);background:#fff;border:4px solid #e8833a;border-radius:50%;display:flex;align-items:center;justify-content:center}",
)

# ---------------------------------------------------------------- 3 balance
BY = 74
bal = (line(f"M712 {BY} V470", DARK, 16) + rect(572, 470, 280, 30, DARK, 10) + line(f"M300 {BY} H1124", DARK, 14) + f'<circle cx="712" cy="{BY}" r="24" fill="{PURPLE}" stroke="#fff" stroke-width="6"/>')
wt = ""
for cx, c, e, items in [(300, "#cfeadf", GREEN, ["Retail and wholesale", "Apps and partners", "Track record"]), (1124, "#ddd5fc", PURPLE, ["Built around quotes", "Live negotiation", "Margin floor per line"])]:
    bal += line(f"M{cx} {BY} L{cx - 200} 400 M{cx} {BY} L{cx + 200} 400", GREY, 4) + f'<path d="M{cx - 226} 400 H{cx + 226} Q{cx + 190} 462 {cx} 462 Q{cx - 190} 462 {cx - 226} 400z" fill="{e}"/>'
    for i, n in enumerate(items):
        w = [150, 220, 290][i]
        w = [226, 262, 298][i]
        y = 232 + i * 56
        bal += rect(cx - w / 2, y, w, 52, c, 8, e, 3)
        wt += T(cx, y + 13, n, 20, w)
    bal += line(f"M{cx - 16} 230 v-10 a16 16 0 0 1 32 0 v10", e, 6)
P(
    "what-each-side-weighs",
    "Side by side",
    "Each platform puts its weight in a different place",
    "The scale is level on purpose. What matters is which weights your business would use every week.",
    svg(ground(F) + bal)
    + wt + T(300, 416, "Shopify Plus", 23, 300, "#fff", 800) + T(1124, 416, "Buyience", 23, 300, "#fff", 800),
    foot="From the comparison table on this page",
)


# ---------------------------------------------------------------- 4 two piles of orders
def pile(cx, n, c, e):
    return "".join(rect(cx - 120 + (i * 7) % 11 - 5, 376 - i * 13, 240, 11, "#fff" if i % 3 else c, 2, e, 2) for i in range(n))


desk = rect(120, 388, 1184, 20, WOOD, 4) + line(f"M170 408 V{F} M1254 408 V{F}", "#8a6a3c", 14)
sheet = lambda x, y, r, e: f'<g transform="rotate({r} {x + 60} {y + 74})">' + rect(x, y, 120, 148, "#fff", 5, e, 4)
s_left = sheet(320, 24, -4, GREEN) + "".join(line(f"M336 {54 + k * 26} H384 M404 {54 + k * 26} H424", GREY, 6) for k in range(3)) + line("M364 142 l10 10 l20 -22", GREEN, 6) + "</g>"
s_right = sheet(984, 24, 4, PURPLE) + line("M1000 54 H1048 M1000 80 H1040 M1000 106 H1048", GREY, 6) + line("M1062 54 H1090 M1062 106 H1090", GREY, 6) + line("M1056 48 L1094 60", RED, 4) + line("M1060 80 H1088", PURPLE, 7) + line("M1000 146 q12 -18 22 0 t22 0 t22 0", ORANGE, 5) + "</g>"
P(
    "two-piles-of-orders",
    "The question that decides it",
    "Sort last quarter’s orders into two piles",
    "The taller pile tells you more than any feature list. Weigh the gross profit in each one as well as the count.",
    svg(ground(F) + person(712, F, BLUE, 1.75, "down") + desk + pile(380, 13, "#cfeadf", GREEN) + pile(1044, 13, "#ddd5fc", PURPLE) + s_left + s_right
        + envelope(676, 340, 72, 48, DARK))
    + T(130, 60, "Ordered at a<br>known price", 25, 240, GREEN, 800) + T(130, 134, "Mostly this pile?<br>Shopify’s model fits.", 20, 240, MUTE, 500)
    + T(1294, 60, "Quoted, then<br>discussed", 25, 240, "var(--p700)", 800) + T(1294, 134, "Mostly this pile?<br>Buyience’s model fits.", 20, 260, MUTE, 500),
)

# ---------------------------------------------------------------- 5 thirty-five lines
lanes = [(18, GREEN, "#cfeadf", 20, "20 regular items", "Agreed price, order straight away"), (188, BLUE, "#d5e3f8", 10, "10 with a volume break", "The right price band is applied"), (358, RED, "#fbdcdc", 5, "5 need a decision", "Check margin, ask for approval, reply")]
g, tx = "", ""
for i, (y, e, c, n, a, b) in enumerate(lanes):
    g += rect(300, y, 1124, 140, "#e9e6f4", 12) + line(f"M320 {y + 70} H930", "#fff", 5, "22 20")
    per = {20: 10, 10: 5, 5: 5}[n]
    for k in range(n):
        g += rect(340 + (k % per) * 42, y + (28 if n > 5 else 50) + (k // per) * 46, 36, 38, c, 4, e, 3)
    bx = 850
    g += rect(bx - 22, y + 58, 44, 72, DARK, 5) + rect(bx - 14, y + 68, 28, 22, "#fff", 3)
    g += (line(f"M{bx} {y + 62} L{bx + 48} {y + 14}", e, 11) if i < 2 else line(f"M{bx} {y + 62} H{bx + 104}", e, 11) + line(f"M{bx + 26} {y + 62} h16 M{bx + 66} {y + 62} h16", "#fff", 6))
    tx += f'<div class="ln" style="top:{y + 34}px"><b style="color:{e}">{a}</b>{b}</div>'
g += line("M236 260 H262 V88 H288 M262 258 H288 M262 260 V428 H288", PURPLE, 5)
paper = rect(0, 70, 230, 380, "#fff", 8, PURPLE, 4) + "".join(line(f"M24 {172 + k * 24} H{130 + (k * 37) % 40} M184 {172 + k * 24} H206", [GREEN, GREEN, GREEN, GREEN, GREEN, GREEN, BLUE, BLUE, BLUE, RED, RED][k], 6) for k in range(11))
P(
    "thirty-five-lines",
    "One order, followed through both",
    "35 lines arrive, and five of them decide the deal",
    "Shopify clears the top lane with less effort. The bottom lane is where a quoting tool earns its cost.",
    svg(g + paper) + tx + T(115, 90, "Parts list", 24, 200, INK, 800) + T(115, 122, "35 lines", 19, 200, MUTE, 600),
    css=".ln{position:absolute;left:984px;width:420px;font-size:20px;font-weight:500;color:var(--body);line-height:1.4}.ln b{display:block;font-size:26px;font-weight:800}",
)
