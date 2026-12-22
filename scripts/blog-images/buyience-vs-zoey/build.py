"""Infographics for /compare/buyience-vs-zoey-for-b2b-distributors-pricing-field-sales-and-quoting-compared.

Hand-built scenes, one picture per idea (see CLAUDE.md "Blog guide images").
Prices and limits come from the page: keep both in sync.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear  # noqa: E402
from scene import *  # noqa: E402,F403

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = slides(D)
F = 500


# ---------------------------------------------------------------- 0 hero: field or desk
def bars(x, y, on, c, h=14):
    return "".join(rect(x + i * 15, y - (i + 1) * h, 10, (i + 1) * h, c if i < on else "#d9d4ec", 2) for i in range(4))


hills = f'<path d="M0 {F} V330 Q120 230 260 320 Q400 220 540 310 Q630 270 690 320 V{F}z" fill="#cfeadf"/><path d="M0 {F} V410 Q180 350 360 412 Q540 360 690 410 V{F}z" fill="#8fd3b6"/>'
van = (f'<path d="M66 470 V346 Q66 330 82 330 H262 Q274 330 280 340 L312 392 L334 400 Q344 404 344 416 V470z" fill="#fff" stroke="{DARK}" stroke-width="5"/><path d="M258 350 L292 394 H258z" fill="#a9c5f3"/>' + wheel(124, 472, 28) + wheel(290, 472, 28))
phone = rect(516, 178, 96, 162, DARK, 14) + rect(525, 194, 78, 126, "#fff", 4)
desk = rect(944, 392, 420, 18, WOOD, 4) + line(f"M972 410 V{F} M1336 410 V{F}", "#8a6a3c", 13) + rect(1080, 208, 250, 158, DARK, 12) + rect(1092, 220, 226, 134, "#fff", 4) + rect(1188, 366, 34, 26, DARK)
scr = "".join(line(f"M1110 {246 + i * 24} H{1206 + (i * 23) % 40} M1262 {246 + i * 24} H1298", GREY if i != 2 else ORANGE, 7) for i in range(4))
P(
    "field-or-desk",
    "Buyience vs Zoey",
    "Where is your rep standing when the order comes in?",
    "In a yard with no signal, Zoey’s offline app settles it. At a desk with a quote to win, the choice opens up.",
    svg(hills + ground(F) + line("M712 0 V486", LINE, 4, "10 10") + van + person(440, F, ORANGE, 1.4, "up") + phone + cross(554, 208, RED, 1.0, 6) + person(880, F, PURPLE, 1.4, "forward") + desk + scr)
    + T(564, 244, "No signal", 16, 80, "var(--red)", 700) + T(564, 270, "Order<br>saved", 18, 80, GREEN, 800)
    + T(300, 10, "Zoey", 28, 400, INK, 800) + T(300, 52, "Takes orders offline and syncs later", 20, 460, MUTE, 500)
    + T(1080, 10, "Buyience", 28, 400, "var(--p700)", 800) + T(1080, 52, "Quotes, approvals and margin, in the browser", 20, 500, MUTE, 500),
)

# ---------------------------------------------------------------- 1 route map with dead zones
road = "M60 420 C160 300 230 460 330 360 S470 150 590 220 S700 420 820 340 S930 120 1010 90"
pins = [(100, 380, 1), (232, 398, 1), (330, 360, 1), (406, 262, 0), (500, 206, 0), (600, 226, 0), (690, 330, 1), (800, 352, 1), (884, 250, 0), (980, 108, 1)]
mp = rect(0, 0, 1050, 504, "#eef8f3", 10, GREEN, 4) + "".join(line(f"M{x} 4 V500", "#cfeadf", 4) for x in (262, 525, 788)) + line("M4 252 H1046", "#cfeadf", 4)
mp += '<ellipse cx="502" cy="196" rx="156" ry="112" fill="#3b3466" opacity=".88"/><ellipse cx="892" cy="236" rx="70" ry="62" fill="#3b3466" opacity=".88"/>'
mp += line(road, "#fff", 24) + line(road, WOOD2, 14) + line(road, "#fff", 3, "12 12")
pin = lambda x, y, on: f'<path d="M{x} {y} C{x - 30} {y - 34} {x - 24} {y - 66} {x} {y - 66} C{x + 24} {y - 66} {x + 30} {y - 34} {x} {y}z" fill="{GREEN if on else RED}" stroke="#fff" stroke-width="3"/><circle cx="{x}" cy="{y - 42}" r="9" fill="#fff"/>'
P(
    "count-the-dead-spots",
    "Field sales usually decides it",
    "Count last week’s orders that had no signal",
    "Ask each rep to mark the stops. The number settles more than any feature list.",
    svg(mp + "".join(pin(*p) for p in pins) + pin(1120, 92, 0) + pin(1120, 292, 1))
    + T(480, 100, "No signal", 20, 200, "#fff", 800) + T(160, 40, "Last week’s route", 22, 260, GREEN, 800)
    + '<div class="lg" style="top:22px"><b>4 with no signal</b>If most of your stops look like this, buy Zoey.</div><div class="lg" style="top:222px"><b>6 with a connection</b>If the van gets signal back within ten minutes, you have a choice.</div>'
    + '<div class="lg" style="left:1090px;top:404px;width:330px"><b>Then check the wait</b>An order held a day for a price approval was stuck in the office.</div>',
    css=".lg{position:absolute;left:1164px;width:256px;font-size:20px;line-height:1.4;color:var(--body)}.lg b{display:block;font-size:23px;color:var(--ink);padding-bottom:4px}",
)

# ---------------------------------------------------------------- 2 check the person or the price
gate = line("M236 196 V500 M476 196 V500", DARK, 14) + rect(216, 150, 280, 52, DARK, 8) + line("M236 380 H470", RED, 12) + line("M282 380 h24 M350 380 h24 M418 380 h24", "#fff", 8)
badge = rect(20, 170, 170, 200, "#fff", 10, BLUE, 5) + rect(80, 154, 50, 30, GREY, 6) + "".join(line(f"M44 {y} H132", GREY, 7) for y in (236, 280, 324)) + tick(146, 236) + tick(146, 280) + cross(148, 314, RED, .9)
ruler = rect(1000, 60, 64, 440, "#fff", 6, PURPLE, 5) + "".join(line(f"M1000 {100 + i * 40} h{34 if i % 2 else 20}", PURPLE, 4) for i in range(10)) + line("M860 268 H1290", RED, 7, "18 12")
tagc = lambda x, y, c, e: f'<path d="M{x} {y} l34 -34 H{x + 150} V{y + 34} H{x + 34}z" fill="{c}" stroke="{e}" stroke-width="5" stroke-linejoin="round"/><circle cx="{x + 32}" cy="{y}" r="7" fill="#fff" stroke="{e}" stroke-width="4"/>'
P(
    "check-the-person-or-the-price",
    "Quoting and approvals compared",
    "Check who is typing, or check the price they typed",
    "Permissions decide which people you trust. A floor decides which prices are safe, whoever types them.",
    svg(ground(F) + line("M712 0 V486", LINE, 4, "10 10") + gate + badge + person(356, F, ORANGE, 1.25) + person(590, F, BLUE, 1.25, "forward", flip=True) + ruler
        + tagc(1106, 176, "#cfeadf", GREEN) + tagc(1106, 372, "#fbdcdc", RED) + person(850, F, PURPLE, 1.25, "forward"))
    + T(356, 162, "Staff only", 22, 260, "#fff", 800) + T(105, 194, "May edit prices", 17, 160, INK, 800)
    + T(1200, 164, "$52", 24, 100, GREEN, 800) + T(1200, 360, "$44", 24, 100, "#a3262b", 800) + T(1364, 252, "Floor $47", 21, 130, "var(--red)", 800)
    + T(1346, 162, "Send it", 21, 130, GREEN, 800) + T(1346, 344, "Ask an<br>approver", 21, 130, "var(--red)", 800)
    + T(330, 10, "Zoey: permissions", 27, 500, INK, 800) + T(330, 50, "A trusted rep can still have a busy Friday", 20, 500, MUTE, 500)
    + T(1080, 0, "Buyience: a floor on each line", 27, 560, "var(--p700)", 800),
)

# ---------------------------------------------------------------- 3 steps to quoting, drawn to price
sc = .17
steps, st = "", ""
for i, (n, pr) in enumerate([("Starter", 600), ("Plus", 1400), ("Pro", 2200)]):
    h, x = pr * sc, 60 + i * 230
    steps += rect(x, F - h, 230, h, ["#ddd5fc", "#c9b8fa", "#b39bf7"][i], 0, PURPLE, 4)
    st += T(x + 115, F - h + 18, n, 23, 220, INK, 800) + T(x + 115, F - h + 50, f"${pr:,} a month", 20, 220, INK, 600)
flag = lambda x, y, c: line(f"M{x} {y} V{y - 108}", DARK, 6) + f'<path d="M{x} {y - 108} h136 l-16 21 l16 21 h-136z" fill="{c}"/>'
bx = 950
steps += rect(bx, F - 99 * sc, 200, 99 * sc, "#cfeadf", 0, GREEN, 4) + rect(bx + 200, F - 179 * sc, 200, 179 * sc, "#8fd3b6", 0, GREEN, 4)
P(
    "steps-up-to-quoting",
    "Pricing worked through",
    "How far do you climb before you can send a quote?",
    "The steps are drawn to price. If you would use Zoey’s app, CRM and ERP links as well, the climb can be worth it.",
    svg(ground(F) + steps + flag(600, F - 2200 * sc, ORANGE) + flag(bx + 100, F - 99 * sc, GREEN) + person(24, F, ORANGE, .95, "up") + person(bx + 36, F - 99 * sc, GREEN, .95, "up"))
    + st + T(672, F - 2200 * sc - 100, "Quotes", 21, 130, "#fff", 800) + T(bx + 172, F - 99 * sc - 100, "Quotes", 21, 130, "#fff", 800)
    + T(1150, 160, "Buyience", 28, 440, GREEN, 800) + T(1150, 202, "Grow $99 and Pro $179 a month,<br>quotes on both plans", 21, 440, INK, 600) + T(250, 60, "Zoey", 28, 300, "var(--p700)", 800) + T(250, 102, "Quotes start on the Pro plan", 21, 360, INK, 600),
    foot="Published monthly prices, December 2026. Buyience at the founder price",
)

# ---------------------------------------------------------------- 4 moving day
mv = (rect(560, 120, 600, 330, "#fff", 10, DARK, 6) + f'<path d="M1160 200 H1262 Q1276 200 1284 212 L1336 310 L1372 322 Q1384 328 1384 342 V450 H1160z" fill="{PURPLE}"/><path d="M1240 226 L1290 312 H1240z" fill="#fff"/>' + wheel(680, 456, 42) + wheel(1276, 456, 42) + rect(540, 440, 640, 16, DARK, 4))
bxl = lambda x, y, w, h, k: box(x, y, w, h, *PAIRS[k])
P(
    "moving-day",
    "What a switch would look like",
    "Moving day: check what won’t fit in the van",
    "Prices, customers and quotes move across. Offline orders and the CRM have no place to go in Buyience.",
    svg(ground(F) + mv + bxl(590, 330, 170, 106, 1) + bxl(776, 330, 170, 106, 2) + bxl(962, 330, 170, 106, 3) + bxl(680, 214, 170, 106, 0) + bxl(866, 214, 170, 106, 1)
        + bxl(28, 392, 190, 106, 0) + bxl(28, 276, 190, 106, 0) + person(300, F, ORANGE, 1.35, "forward", flip=True) + line("M540 446 L440 498", WOOD, 12))
    + T(675, 372, "Customers", 21, 170) + T(861, 372, "Products", 21, 170) + T(1047, 372, "Price tiers", 21, 170) + T(765, 256, "Contracts", 21, 170) + T(951, 256, "Open quotes", 21, 170)
    + T(123, 434, "CRM records", 21, 190) + T(123, 318, "Offline orders", 21, 190)
    + T(210, 100, "Left on the pavement", 26, 400, "var(--red)", 800) + T(210, 140, "If you use offline orders every week, stop here and stay with Zoey", 20, 380, MUTE, 500) + T(860, 144, "Ready to move", 25, 400, GREEN, 800) + T(1290, 372, "Buyience", 22, 160, "#fff", 800),
)
