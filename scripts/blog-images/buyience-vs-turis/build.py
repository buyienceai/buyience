"""Infographics for /compare/buyience-vs-turis-wholesale-ordering-or-industrial-quoting.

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


def shirt(x, y, c, e, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-18 0 L-50 16 L-40 46 L-28 40 V92 H28 V40 L40 46 L50 16 L18 0 Q0 16 -18 0z" fill="{c}" stroke="{e}" stroke-width="4" stroke-linejoin="round"/></g>'


def bolt(x, y, c=GREY, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-16 0 L-9 -12 H9 L16 0 L9 12 H-9z" fill="{c}"/><path d="M-7 12 H7 V50 H-7z" fill="{c}"/><path d="M-7 20 L7 25 M-7 29 L7 34 M-7 38 L7 43" stroke="#fff" stroke-width="2.5"/></g>'


# ---------------------------------------------------------------- 0 hero: lookbook or parts list
book = (f'<path d="M330 70 Q200 30 60 62 V438 Q200 406 330 446 Q460 406 600 438 V62 Q460 30 330 70z" fill="#fff" stroke="{DARK}" stroke-width="6" stroke-linejoin="round"/>' + line("M330 70 V446", DARK, 5)
        + shirt(150, 112, *PAIRS[1], 1.15) + shirt(252, 116, *PAIRS[2], .9) + shirt(150, 268, *PAIRS[3], 1.15) + shirt(252, 270, "#fbe3cd", ORANGE, .9)
        + rect(366, 96, 200, 170, "#efeaff", 6) + shirt(466, 112, PURPLE, DARK, 1.45))
clip = (f'<g transform="rotate(3 1010 260)">' + rect(820, 20, 390, 476, WOOD2, 14, WOOD, 5) + rect(842, 56, 346, 418, "#fff", 4) + rect(944, 4, 142, 46, GREY, 10)
        + f'<ellipse cx="1130" cy="418" rx="42" ry="28" fill="{WOOD}" opacity=".22"/><ellipse cx="1100" cy="438" rx="20" ry="12" fill="{WOOD}" opacity=".22"/>' + "</g>")
P(
    "lookbook-or-parts-list",
    "Buyience vs Turis",
    "One buyer has a lookbook, the other has a parts list",
    "Turis grew up with shop owners choosing a range. Buyience is built for buyers who send a list and want a price.",
    svg(book + clip + line("M712 0 V496", LINE, 4, "10 10") + bolt(1290, 330, DARK, 1.5) + bolt(1352, 330, GREY, 1.5))
    + T(466, 284, "Spring range", 25, 220, "var(--p700)", 800) + T(466, 322, "Styles, sizes, colours<br>and delivery windows", 18, 220, MUTE, 500) + T(330, 462, "Turis: order from a range", 25, 500, INK, 800)
    + '<div class="pl"><b>Need by 3pm please</b><p>500 × M8 bolts</p><p>500 × nyloc nuts</p><p>2 × drums cutting fluid</p><p>1 × bearing, 6204 on the old one</p><i>Best price on the first two?</i></div>'
    + T(1322, 92, "Buyience: price this list", 25, 180, "var(--p700)", 800) + T(1322, 200, "Contract rate, volume break, one call to a supplier", 18, 180, MUTE, 500),
    css=".pl{position:absolute;left:868px;top:78px;width:308px;transform:rotate(3deg);color:var(--ink);font-size:20px;font-weight:600}.pl b{font-size:23px;font-weight:800;display:block;padding-bottom:12px}.pl p{margin:0;height:52px;line-height:50px;border-bottom:2px solid #ddd5fc;white-space:nowrap}.pl i{display:block;padding-top:18px;color:#b85c14;font-weight:700}",
)

# ---------------------------------------------------------------- 1 size grid or bolt drawers
grid, sizes = "", ["S", "M", "L", "XL"]
for r, (c, e) in enumerate([PAIRS[1], PAIRS[2], PAIRS[3], ("#fbe3cd", ORANGE)]):
    for k in range(4):
        grid += shirt(180 + k * 118, 104 + r * 100, c, e, .84)
grid += line("M110 90 H604 M110 190 H604 M110 290 H604 M110 390 H604 M110 490 H604", LINE, 3)
cab = rect(770, 6, 654, 494, DARK, 10)
for r in range(8):
    for k in range(9):
        x, y = 784 + k * 70, 20 + r * 59
        cab += rect(x, y, 64, 53, "#fff" if (r, k) != (4, 5) else "#fff1c9", 4) + rect(x + 20, y + 38, 24, 7, GREY, 3)
        cab += f'<g transform="translate({x + 32} {y + 14}) scale(.42)"><path d="M-16 0 L-9 -12 H9 L16 0 L9 12 H-9z M-7 12 H7 V{30 + (r * 5 + k * 7) % 22} H-7z" fill="{[GREY, DARK, WOOD, BLUE][(r + k * 2) % 4]}"/></g>'
cab += rect(1130, 252, 72, 61, "none", 6, ORANGE, 6)
P(
    "size-grid-or-bolt-drawers",
    "Catalogue shape matters",
    "Sixteen shirts, or a wall of almost identical parts",
    "A range needs pictures and size grids. A parts catalogue needs search by number and pasted lists.",
    svg(grid + cab)
    + "".join(T(180 + k * 118, 50, s, 25, 90, INK, 800) for k, s in enumerate(sizes)) + "".join(T(56, 128 + r * 100, n, 20, 110, MUTE, 700) for r, n in enumerate(["Lilac", "Blue", "Green", "Peach"]))
    + T(356, 4, "One style, sixteen variants", 25, 520, INK, 800)
    + '<div class="fi">M8 × 40, zinc</div>',
    foot="Buyience includes 1,000 products on Grow and 2,500 on Pro",
    css=".fi{position:absolute;left:1166px;top:326px;transform:translateX(-50%);background:#e8833a;color:#fff;font-size:22px;font-weight:800;border-radius:8px;padding:9px 16px;white-space:nowrap;box-shadow:0 6px 18px rgba(27,19,64,.35)}",
)


# ---------------------------------------------------------------- 2 the losing line
def apple(x, y, c, e, bad=False):
    s = f'<path d="M{x} {y - 24} C{x - 14} {y - 40} {x - 44} {y - 32} {x - 42} {y} C{x - 40} {y + 30} {x - 18} {y + 42} {x} {y + 34} C{x + 18} {y + 42} {x + 40} {y + 30} {x + 42} {y} C{x + 44} {y - 32} {x + 14} {y - 40} {x} {y - 24}z" fill="{c}" stroke="{e}" stroke-width="4"/>' + line(f"M{x} {y - 24} q2 -14 10 -20", WOOD, 5)
    return s + (f'<circle cx="{x - 14}" cy="{y + 4}" r="9" fill="{e}"/><circle cx="{x + 14}" cy="{y + 14}" r="6" fill="{e}"/><circle cx="{x + 12}" cy="{y - 10}" r="5" fill="{e}"/>' if bad else f'<path d="M{x - 26} {y - 6} q2 -14 12 -18" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>')


crate = rect(330, 48, 764, 446, WOOD2, 10, WOOD, 7) + rect(352, 70, 720, 402, "#f6e8cc", 6)
for i in range(20):
    x, y = 424 + (i % 5) * 144, 122 + (i // 5) * 98
    crate += apple(x, y, "#9b7a52", "#5d4426", True) if i == 13 else apple(x, y, "#8fd3b6", GREEN)
crate += f'<circle cx="856" cy="320" r="62" fill="none" stroke="{RED}" stroke-width="8"/>' + line("M902 364 L934 394", RED, 14)
P(
    "one-bad-apple",
    "Quoting and margin control compared",
    "Twenty lines look healthy until you pick up line 14",
    "Discount one line below cost in each demo while the total still looks fine. See which product catches it.",
    svg(crate + line("M1150 264 H904 m15 -11 l-15 11 l15 11", RED, 6))
    + T(150, 120, "The whole crate", 25, 280, GREEN, 800) + T(150, 158, "24%", 60, 280, GREEN, 800) + T(150, 240, "margin on the total, so nobody looks closer", 20, 240, MUTE, 500)
    + T(1290, 216, "Line 14", 25, 260, "var(--red)", 800) + T(1290, 254, "−6%", 60, 260, "var(--red)", 800) + T(1290, 336, "sold below cost to win the order", 20, 230, MUTE, 500),
)

# ---------------------------------------------------------------- 3 taxi meter or day pass
taxi = (f'<path d="M40 430 V342 Q42 320 66 316 L130 308 L190 230 Q200 218 218 218 H400 Q416 218 426 230 L484 308 L562 320 Q588 326 588 350 V430z" fill="#f5c542"/><path d="M160 308 L208 242 H298 V308z M318 242 H396 L446 308 H318z" fill="#fff"/>'
        + rect(262, 186, 94, 32, DARK, 6) + "".join(rect(60 + i * 26, 362 + (i % 2) * 13, 26, 13, DARK) + rect(60 + i * 26, 362 + ((i + 1) % 2) * 13, 26, 13, "#fff") for i in range(20)) + wheel(160, 436, 44) + wheel(474, 436, 44))
meter = rect(330, 6, 330, 146, DARK, 14) + rect(350, 24, 290, 70, "#120d2b", 6) + line("M486 152 L470 214", DARK, 5)
bus = (rect(790, 176, 600, 258, PURPLE, 22) + "".join(rect(816 + i * 92, 204, 78, 76, "#fff", 8) for i in range(5)) + rect(1286, 204, 78, 190, "#efeaff", 8) + line("M1325 208 V390", PURPLE, 4) + wheel(900, 436, 44) + wheel(1200, 436, 44) + rect(1378, 366, 14, 26, "#f5c542", 3))
P(
    "taxi-meter-or-travel-pass",
    "Pricing worked through",
    "A meter that follows order value, or a flat travel pass",
    "Same trip for both: $120,000 of orders a month and three reps who quote.",
    svg(ground(480) + taxi + meter + bus)
    + '<div class="mt">$1,010</div>' + T(495, 104, "a month, and it moves up a band past $160,000", 17, 310, "#fff", 600) + T(309, 191, "TAXI", 18, 90, "#fff", 800) + T(150, 60, "Turis", 30, 260, INK, 800) + T(150, 102, "Platform plus<br>three Orbit seats", 20, 260, MUTE, 500)
    + T(1040, 308, "$179 a month", 38, 440, "#fff", 800) + T(1040, 358, "whatever the orders are worth", 20, 440, "#fff", 600) + T(1090, 60, "Buyience Pro", 30, 500, "var(--p700)", 800) + T(1090, 102, "Limits are orders, products and users, not value", 20, 540, MUTE, 500),
    foot="Turis converted from euro list prices, 21 December 2026. Buyience at the founder price",
    css=".mt{position:absolute;left:350px;top:24px;width:290px;text-align:center;font-size:48px;line-height:70px;font-weight:800;color:#f5c542;font-family:var(--mono)}",
)

# ---------------------------------------------------------------- 4 busiest or best paid
def coins(x, y, n):
    return "".join(f'<ellipse cx="{x}" cy="{y - i * 15}" rx="52" ry="15" fill="#f5c542" stroke="#b8860b" stroke-width="3"/>' for i in range(n))


def slips(x, y, n, c, e):
    return "".join(rect(x - 56 + (i * 5) % 9 - 4, y - 9 - i * 10, 112, 9, "#fff" if i % 2 else c, 2, e, 2) for i in range(n))


tb = rect(20, 400, 1384, 18, WOOD, 4) + line(f"M70 418 V{F} M1354 418 V{F}", "#8a6a3c", 14)
cs = [(240, "Reorders", 26, 6, 3), (712, "Range orders", 13, 9, 1), (1184, "Parts orders", 8, 21, 0)]
P(
    "the-busiest-pile-isnt-the-best-paid",
    "How to decide with your own orders",
    "The busiest pile isn’t always the one that pays",
    "Label last month’s orders, then add up the gross profit. The tallest coins show which process deserves the better tool.",
    svg(ground(F) + tb + "".join(slips(x - 78, 398, a, *PAIRS[k]) + coins(x + 70, 384, b) for x, _, a, b, k in cs) + f'<path d="M1254 44 m-46 0 l12 -34 l20 20 l14 -26 l14 26 l20 -20 l12 34z" fill="{ORANGE}"/>')
    + "".join(T(x, 430, n, 26, 300, INK, 800) for x, n, *_ in cs) + T(240, 464, "Consider simpler tools too", 20, 380, MUTE, 500) + T(712, 464, "If these lead, shortlist Turis", 20, 380, MUTE, 500) + T(1184, 464, "If these lead, shortlist Buyience", 20, 380, MUTE, 500)
    + T(162, 90, "Orders", 20, 140, GREEN, 700) + T(310, 254, "Profit", 20, 140, "#8a6500", 700),
)
