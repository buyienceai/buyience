"""Infographics for /compare/buyience-vs-cloudfy-which-b2b-ecommerce-platform-fits-your-company-size.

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


def store(x, y, c, e, w=190, h=170):
    return rect(x, y, w, h, "#fff", 4, e, 5) + awning(x - 12, y - 18, w + 24, 7, c, e, 24) + rect(x + 20, y + 62, 48, h - 62, e, 4) + rect(x + 88, y + 56, 80, 56, c, 4, e, 4)


# ---------------------------------------------------------------- 0 hero: mains or generator
def pylon(x, y, h):
    return line(f"M{x - 44} {y} L{x - 12} {y - h} H{x + 12} L{x + 44} {y} M{x - 34} {y - h * .24:.0f} L{x + 24} {y - h * .55:.0f} M{x + 34} {y - h * .24:.0f} L{x - 24} {y - h * .55:.0f} M{x - 62} {y - h * .74:.0f} H{x + 62} M{x - 48} {y - h * .92:.0f} H{x + 48}", DARK, 7)


plant = rect(20, 330, 190, 170, "#d5e3f8", 4, BLUE, 5) + f'<path d="M40 330 L52 200 H92 L104 330z M122 330 L134 230 H170 L182 330z" fill="{BLUE}"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d9d4ec"/>' for x, y, r in ((78, 176, 18), (100, 154, 24), (156, 208, 15), (174, 190, 19)))
wires = line("M150 330 Q222 332 258 300 M382 300 Q440 330 486 352", BLUE, 6)
gen = (rect(1160, 392, 200, 84, PURPLE, 12) + rect(1180, 372, 160, 24, DARK, 6) + rect(1186, 412, 70, 44, "#fff", 6) + "".join(line(f"M{1282 + i * 18} 414 V454", "#c9b8fa", 6) for i in range(4)) + wheel(1196, 482, 18) + wheel(1326, 482, 18)
       + line("M1160 434 H1090 Q1060 434 1048 414", PURPLE, 7))
bolt = lambda x, y, c: f'<path d="M{x} {y} l-22 34 h16 l-8 28 l26 -38 h-16 l10 -24z" fill="{c}"/>'
P(
    "mains-or-generator",
    "Buyience vs Cloudfy",
    "Plug into the ERP you have, or bring your own power",
    "Cloudfy draws prices and stock from your ERP. Buyience makes its own pricing rules when there is no ERP to plug into.",
    svg(ground(F) + line("M712 0 V486", LINE, 4, "10 10") + plant + pylon(320, F, 270) + wires + store(480, 330, "#a9c5f3", BLUE) + store(850, 330, "#c9b8fa", PURPLE) + gen + bolt(576, 240, "#f5c542") + bolt(948, 240, "#f5c542"))
    + T(115, 396, "Your ERP", 24, 180, BLUE, 800) + T(115, 430, "prices, stock, credit", 17, 180, MUTE, 600) + T(1221, 422, "Rules", 19, 70, "var(--p700)", 800)
    + T(350, 14, "Cloudfy", 30, 500, INK, 800) + T(350, 58, "Needs a strong supply line, and follows it closely", 20, 560, MUTE, 500)
    + T(1070, 14, "Buyience", 30, 500, "var(--p700)", 800) + T(1070, 58, "Works where there is no grid, or only accounting software", 20, 620, MUTE, 500) + T(1260, 320, "Tiers, floors, contracts", 20, 300, INK, 700),
)

# ---------------------------------------------------------------- 1 three people, one price
pp = [(190, ORANGE, "Sales", "“$4.20. I agreed<br>it last month.”"), (560, BLUE, "Accounts", "“$4.35. That’s what<br>we invoiced.”"), (930, GREEN, "Warehouse", "“Ask Priya.”")]
P(
    "ask-three-people",
    "Start with who owns the price",
    "Ask three people for one customer’s price",
    "If they all name the ERP, connect to it. If they don’t agree, you need a home for the rules before any integration.",
    svg(ground(F) + "".join(person(x, F, c, 1.55) + bubble(x - 150, 60, 300, 118, (x + 6, 224), c) for x, c, _, _ in pp) + person(1300, F, PURPLE, 1.55, "up")
        + f'<circle cx="1262" cy="120" r="52" fill="#fff" stroke="{PURPLE}" stroke-width="4"/><circle cx="1284" cy="196" r="12" fill="#fff" stroke="{PURPLE}" stroke-width="4"/><circle cx="1292" cy="222" r="6" fill="#fff" stroke="{PURPLE}" stroke-width="3"/>')
    + "".join(T(x, 88 if "<br>" in q else 102, q, 25, 290, INK, 700) for x, _, _, q in pp) + "".join(T(x + 132, 400, n, 23, 160, MUTE, 700) for x, _, n, _ in pp)
    + T(1262, 92, "?", 44, 80, "var(--p700)", 800) + T(1384, 400, "Priya", 23, 100, "var(--p700)", 800),
)

# ---------------------------------------------------------------- 2 building site or flat-pack
G = 416
site = (rect(150, 190, 250, G - 190, "#d5e3f8", 0, BLUE, 5) + line("M150 266 H400 M150 342 H400 M232 190 V416 M318 190 V416", BLUE, 5) + line(f"M500 {G} V34 M410 60 H650 M500 34 L430 60 M500 34 L640 60", ORANGE, 9) + line("M610 60 V150", DARK, 4) + rect(560, 150, 100, 26, BLUE, 3)
        + person(70, G, ORANGE, 1.05, "up") + person(576, G, GREEN, 1.05, "forward", flip=True) + f'<path d="M48 {G - 160} a24 22 0 0 1 48 0z" fill="#f5c542"/><path d="M552 {G - 160} a24 22 0 0 1 48 0z" fill="#f5c542"/>')
pack = (line(f"M960 {G} V130 M1190 {G} V130 M960 134 H1190 M960 226 H1190 M960 318 H1190", PURPLE, 13) + box(986, 164, 54, 56) + box(1056, 172, 46, 48, *PAIRS[1]) + box(1000, 262, 60, 50, *PAIRS[3])
        + f'<g transform="rotate(16 1160 250)">' + rect(1100, 390, 0, 0, PURPLE) + "</g>" + person(850, G, PURPLE, 1.2, "forward") + rect(1246, G - 128, 128, 128, WOOD2, 4, WOOD, 4) + rect(1262, 214, 100, 64, "#fff", 4, GREY, 3) + line("M1276 232 H1346 M1276 248 H1330 M1276 264 H1340", GREY, 4) + line("M1312 278 V288", GREY, 4))
P(
    "building-site-or-flat-pack",
    "What an implementation involves",
    "A building site or a flat-pack, on the same foundation",
    "The effort is very different. The hard part underneath is the same for both.",
    svg(rect(0, G, 1424, 84, "#d9d4ec", 0) + rect(0, G, 1424, 10, GREY) + site + pack + line("M712 0 V396", LINE, 4, "10 10"))
    + T(712, G + 32, "Clean prices and clean product data", 27, 900, INK, 800)
    + T(220, 20, "Cloudfy", 28, 340, INK, 800) + T(220, 60, "A vendor-led project, from 16 weeks", 20, 400, MUTE, 500) + T(1070, 20, "Buyience", 28, 440, "var(--p700)", 800) + T(1070, 60, "You set it up, with a few weeks to agree the rules", 20, 560, MUTE, 500)
    + T(1310, G - 78, "Self-serve", 19, 120, INK, 700),
    foot="Cloudfy project length from its website, December 2026",
)

# ---------------------------------------------------------------- 3 a quote with blanks
form = (f'<g transform="rotate(-1.5 400 260)">' + rect(60, 6, 700, 492, "#fff", 8, DARK, 4) + "".join(line(f"M540 {158 + i * 70} H716", ORANGE, 4, "3 10") + line(f"M96 {180 + i * 70} H724", LINE, 3) for i in range(5)) + "</g>"
        + f'<g transform="rotate(38 800 250)">' + rect(786, 110, 30, 170, ORANGE, 4) + f'<path d="M786 280 H816 L801 318z" fill="{WOOD2}"/><path d="M796 305 H806 L801 318z" fill="{DARK}"/>' + rect(786, 92, 30, 22, "#fbdcdc", 4, RED, 3) + "</g>")
tg = lambda x, y, c, e, r: f'<g transform="rotate({r} {x} {y})"><path d="M{x} {y} l44 -48 H{x + 330} V{y + 48} H{x + 44}z" fill="{c}" stroke="{e}" stroke-width="5" stroke-linejoin="round"/><circle cx="{x + 42}" cy="{y}" r="10" fill="#fff" stroke="{e}" stroke-width="5"/></g>' + line(f"M{x + 34} {y} Q{x - 10} {y - 30} {x - 14} {y - 70}", GREY, 4)
P(
    "a-quote-with-blanks",
    "Pricing, including what isn’t published",
    "Ask Cloudfy to fill in five blanks",
    "Its prices aren’t published and we won’t guess them. Ask for each part on its own line, so totals can be compared.",
    svg(form + tg(1040, 180, "#efeaff", PURPLE, 0) + tg(1040, 306, "#ddd5fc", PURPLE, 0) + tg(1040, 432, "#efeaff", PURPLE, 0))
    + '<div class="fm"><b>Quote request: Cloudfy</b><p>Licence, now and at twice the orders</p><p>Implementation, and what’s excluded</p><p>ERP connector, and later changes</p><p>Custom design or development</p><p>Cost and notice period to leave</p></div>'
    + T(1220, 10, "Buyience: on the label", 27, 400, "var(--p700)", 800) + T(1220, 50, "No setup fee and no per-order fee", 20, 400, MUTE, 500)
    + "".join(T(1236, y, f'{p}<br><span style="font-size:18px;font-weight:600;color:var(--mute)">{n}</span>', 32, 250, INK, 800) for y, p, n in ((144, "$99 a month", "Grow, founder price"), (270, "$179 a month", "Pro, founder price"), (396, "$249 a month", "Grow, standard price"))),
    foot="Buyience prices from the pricing page, December 2026",
    css=".fm{position:absolute;left:96px;top:44px;width:640px;transform:rotate(-1.5deg);color:var(--ink);font-size:21px;font-weight:600}.fm b{display:block;font-size:27px;font-weight:800;height:62px}.fm p{margin:0;height:70px;line-height:64px}",
)

# ---------------------------------------------------------------- 4 broken bridge
R = 270
br = (f'<path d="M0 {R} H500 V{F} H0z" fill="#cfeadf"/><path d="M924 {R} H1424 V{F} H924z" fill="#d5e3f8"/>' + f'<path d="M500 {F} V470 Q560 452 620 470 T740 470 T860 470 T924 470 V{F}z" fill="#a9c5f3"/>'
      + rect(380, R - 12, 270, 24, WOOD, 3) + rect(790, R - 12, 260, 24, WOOD, 3) + f'<path d="M650 {R - 12} l16 6 l-10 6 l14 6 l-20 6z M790 {R - 12} l-16 8 l10 5 l-12 5 l18 6z" fill="{WOOD}"/>'
      + line(f"M560 {R + 12} V{F} M860 {R + 12} V{F}", "#8a6a3c", 14) + "".join(line(f"M{x} {R - 12} V{R - 62}", "#8a6a3c", 7) for x in (400, 480, 560, 630, 810, 880, 960, 1040)) + line(f"M400 {R - 58} H636 M804 {R - 58} H1040", "#8a6a3c", 6)
      + f'<g transform="rotate(24 712 400)">' + rect(672, 372, 90, 20, WOOD, 3) + "</g>")
truck = f'<g transform="translate(424 {R - 12})">' + rect(0, -100, 120, 78, "#fff", 5, PURPLE, 5) + f'<path d="M120 -78 H158 L182 -46 V-22 H120z" fill="{PURPLE}"/>' + wheel(36, -18, 18) + wheel(148, -18, 18) + "</g>"
erp = rect(1130, 90, 210, 168, "#fff", 4, BLUE, 6) + f'<path d="M1114 94 L1235 28 L1356 94z" fill="{BLUE}"/>' + "".join(rect(1156 + i * 58, 172, 40, 86, "#a9c5f3", 3) for i in range(3))
P(
    "when-the-bridge-breaks",
    "A test that settles it",
    "Ask what happens when the bridge breaks",
    "Orders cross from the storefront to the system that raises the invoice. Have each vendor cut the link halfway.",
    svg(br + store(90, 118, "#8fd3b6", GREEN, 190, 140) + erp + truck + line("M700 160 l12 34 l-20 4 l14 36", RED, 7) + line("M738 150 l-6 30 l22 0 l-10 40", RED, 7))
    + T(484, R - 92, "Order", 21, 110, "var(--p700)", 800) + T(1235, 118, "ERP or accounts", 21, 200, BLUE, 800) + T(185, 54, "Storefront", 24, 240, GREEN, 800)
    + T(712, 20, "Link down", 26, 240, "var(--red)", 800) + T(712, 60, "one order stranded", 20, 240, MUTE, 500)
    + T(250, 340, "Who gets told?", 27, 420, INK, 800) + T(250, 380, "Ask how you would find out,<br>and how soon", 20, 380, MUTE, 500)
    + T(1174, 340, "Is it entered twice?", 27, 420, INK, 800) + T(1174, 380, "Ask how the order is retried<br>once the link is back", 20, 380, MUTE, 500),
)
