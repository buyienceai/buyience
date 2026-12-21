"""Infographics for 'B2B reordering is broken (and why that matters)'.

Hand-built scenes, one picture per idea (see CLAUDE.md "Blog guide images").
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)

BASE = """
.abs{position:absolute}
.tag{position:absolute;font-size:16px;font-weight:600;color:var(--ink);display:flex;gap:8px;align-items:center;white-space:nowrap}
.cap{position:absolute;left:0;width:1424px;text-align:center;font-size:20px;font-weight:600;color:var(--ink)}
.c{transform:translate(-50%,-50%)}
"""

BLUE, ORANGE, PURPLE = "#2f6fe0", "#e8833a", "#6d5df6"


def P(name, eyebrow, title, sub, stage, foot="Illustrative example", css=""):
    page(D, name, eyebrow, title, sub, stage, foot, BASE + css)


def person(x, y, shirt=PURPLE, skin="#f2c9a5", hair="#2c2350", s=1.0, arms="down", flip=False, lean=0):
    p = (f'<g transform="rotate({lean} {x} {y}) translate({x} {y}) scale({-s if flip else s} {s})">'
         f'<path d="M-14 0 L-10 -58 M14 0 L10 -58" stroke="#3b3466" stroke-width="10" stroke-linecap="round"/>'
         f'<rect x="-22" y="-120" width="44" height="66" rx="18" fill="{shirt}"/>'
         f'<circle cx="0" cy="-142" r="20" fill="{skin}"/>'
         f'<path d="M-20 -146 Q-18 -166 0 -164 Q18 -166 20 -146 Q10 -156 -20 -146Z" fill="{hair}"/>')
    if arms == "forward":
        p += f'<path d="M-18 -106 L30 -96 M18 -106 L48 -96" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/>'
    elif arms == "push":
        p += f'<path d="M-18 -108 L40 -118 M18 -104 L46 -110" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/>'
    else:
        p += f'<path d="M-18 -106 L-26 -66 M18 -106 L26 -66" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/>'
    return p + "</g>"


def svg(inner, h=520):
    return f'<svg class="abs" style="left:0;top:0" width="1424" height="{h}" viewBox="0 0 1424 {h}">{inner}</svg>'


MONO = "JetBrains Mono"

# ---------------------------------------------------------------- 0 hero: the regular handed the full menu
counter = ('<rect x="560" y="360" width="760" height="130" rx="8" fill="#c99a5b"/>'
           '<rect x="540" y="346" width="800" height="22" rx="6" fill="#a5814d"/>'
           + "".join(f'<line x1="{x}" y1="372" x2="{x}" y2="488" stroke="#b98a4f" stroke-width="3"/>' for x in range(640, 1320, 110)))
menu = ('<g transform="rotate(-6 800 250)"><rect x="690" y="130" width="230" height="250" rx="10" fill="#fff" stroke="#d6d2e6" stroke-width="4"/>'
        '<rect x="690" y="130" width="230" height="46" rx="10" fill="#3b3466"/>'
        + "".join(f'<rect x="712" y="{y}" width="{w}" height="9" rx="4" fill="#e3dff0"/>' for y, w in ((222, 170), (244, 140), (266, 180), (288, 120), (310, 160), (332, 150), (354, 100)))
        + '</g>')
cup = '<path d="M600 346 L606 316 H644 L650 346 Z" fill="#fff" stroke="#d6d2e6" stroke-width="3"/><path d="M646 322 q 14 2 10 14 q -2 6 -8 6" fill="none" stroke="#d6d2e6" stroke-width="3"/>'
P(
    "the-regular-and-the-menu",
    "B2B reordering is broken",
    "Your regulars shouldn't have to read the menu again",
    "Most B2B orders are repeat orders. Buyers know what they need, yet most systems make them start again.",
    svg('<line x1="40" y1="490" x2="1384" y2="490" stroke="#d9d4ec" stroke-width="4"/>'
        + person(1000, 420, shirt="#3b3466", arms="forward", flip=True, s=1.1)
        + counter + menu + cup
        + person(300, 490, shirt=ORANGE, s=1.15))
    + f"""
<div class="mt">Full catalogue<span>2,400 products · browse by category</span></div>
<div class="bubble" style="left:190px;top:140px">“The usual, please.<br>Same as last month.”</div>
<div class="bubble" style="left:1030px;top:120px">“Sure! Start by<br>browsing the catalogue.”</div>
""",
    css=".mt{position:absolute;left:690px;top:138px;width:230px;text-align:center;color:#fff;font-size:15px;font-weight:800;transform:rotate(-6deg);transform-origin:110px 112px}"
    ".mt span{display:block;margin-top:22px;color:var(--mute);font-size:12px;font-weight:600}"
    ".bubble{position:absolute;background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px 16px;font-size:19px;font-weight:600;color:var(--ink);line-height:1.35;box-shadow:0 10px 26px rgba(27,19,64,.08)}",
)

# ---------------------------------------------------------------- 1 two paths: wandering vs straight
stops = [(110, 420, "search", "Browse"), (250, 230, "scale", "Compare"), (470, 380, "shopping-cart", "Add to cart"), (600, 140, "credit-card", "Checkout")]
path = '<path d="M110 420 C 160 300, 200 240, 250 230 S 420 280, 470 380 S 560 160, 600 140" fill="none" stroke="#c9c2e0" stroke-width="6" stroke-dasharray="2 14" stroke-linecap="round"/>'
dots = "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="#fff" stroke="#c9c2e0" stroke-width="4"/>' for x, y, *_ in stops)
line = (f'<line x1="880" y1="290" x2="1300" y2="290" stroke="{PURPLE}" stroke-width="8" stroke-linecap="round"/>'
        f'<circle cx="880" cy="290" r="34" fill="#fff" stroke="{PURPLE}" stroke-width="5"/>'
        f'<circle cx="1300" cy="290" r="34" fill="{PURPLE}"/>')
html = "".join(f'<div class="st" style="left:{x}px;top:{y}px">{icon(ic, 24, "#8f89b0")}</div><div class="sl" style="left:{x}px;top:{y + 40}px">{t}</div>' for x, y, ic, t in stops)
P(
    "wandering-vs-straight",
    "B2B buying is not about discovery",
    "B2C wanders. B2B should go straight.",
    "Ecommerce is built for browsing. A repeat buyer just wants last month's order, with the right prices, again.",
    svg(path + dots + line + '<line x1="740" y1="40" x2="740" y2="480" stroke="#e3dff0" stroke-width="3"/>')
    + html
    + f"""
<div class="st" style="left:880px;top:290px">{icon("history", 26, PURPLE)}</div>
<div class="st" style="left:1300px;top:290px">{icon("repeat", 26, "#fff")}</div>
<div class="sl" style="left:880px;top:336px">Last order</div>
<div class="sl" style="left:1300px;top:336px;color:{PURPLE}">Reorder</div>
<div class="sl" style="left:1090px;top:240px;color:{PURPLE}">{icon("clock", 16, PURPLE)} about 30 seconds</div>
<div class="hd" style="left:60px">B2C: discovery</div>
<div class="hd" style="left:800px;color:{PURPLE}">B2B: repeat buying</div>
""",
    css="""
.st{position:absolute;transform:translate(-50%,-50%)}
.sl{position:absolute;transform:translateX(-50%);font-size:17px;font-weight:700;color:var(--ink);white-space:nowrap;display:flex;gap:6px;align-items:center}
.hd{position:absolute;top:20px;font-size:20px;font-weight:800;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 2 calendar pages: the same order, rebuilt monthly
lines = [("M8 hex bolt", "500"), ("Nylon washer", "1,000"), ("Cable tie 300 mm", "200"), ("Anchor bolt M10", "150"), ("Hose clamp 25 mm", "80")]
sheets = ""
for i, m in enumerate(["January", "February", "March", "April"]):
    x, rot = 110 + i * 310, [-4, 2, -2, 3][i]
    rows = "".join(f'<div class="ln"><span>{a}</span><b>{q}</b></div>' for a, q in lines)
    sheets += (f'<div class="sh" style="left:{x}px;transform:rotate({rot}deg)"><div class="rings">{"<i></i>" * 6}</div>'
               f'<div class="mo">{m}</div>{rows}<div class="more">+ 37 more lines</div><div class="stamp">Typed again</div></div>')
P(
    "the-same-order-every-month",
    "Why most B2B reordering fails",
    "The same order, rebuilt every month",
    "No saved history, no templates and manual SKU entry turn a repeat order into a fresh order, every time.",
    sheets,
    css="""
.sh{position:absolute;top:30px;width:280px;height:440px;background:#fff;border:1px solid var(--line);border-radius:10px;box-shadow:0 14px 30px rgba(27,19,64,.1);padding:44px 20px 20px}
.rings{position:absolute;left:20px;right:20px;top:-10px;display:flex;justify-content:space-between}.rings i{width:12px;height:26px;border-radius:6px;background:#8f89b0;border:3px solid #f9f8fe}
.mo{font-size:24px;font-weight:800;color:var(--ink);margin-bottom:14px}
.ln{display:flex;justify-content:space-between;font-family:'Caveat','Comic Sans MS',cursive;font-size:21px;color:#2f4fa8;padding:7px 0;border-bottom:1px solid #e8e5f6}
.more{margin-top:12px;font-size:14px;color:var(--mute)}
.stamp{position:absolute;right:16px;bottom:22px;transform:rotate(-10deg);border:3px solid var(--red);color:var(--red);border-radius:8px;padding:4px 12px;font-size:17px;font-weight:800;text-transform:uppercase;letter-spacing:.06em;opacity:.85}
""",
)

# ---------------------------------------------------------------- 3 iceberg: the button is the tip
W = 150
berg_top = '<path d="M590 150 L660 56 L700 80 L752 0 L824 66 L890 150 Z" fill="#f4fbff" stroke="#b9d9f0" stroke-width="3"/>'
berg_low = '<path d="M590 150 L890 150 L1010 230 L1090 360 L1000 470 L760 505 L470 470 L340 350 L420 220 Z" fill="#d7ecfa" stroke="#a9cfea" stroke-width="3"/>'
water = f'<rect x="0" y="{W}" width="1424" height="{520 - W}" fill="#eaf4fb"/>' + "".join(f'<path d="M{x} {W} q 20 -8 40 0 t 40 0" fill="none" stroke="#a9cfea" stroke-width="3"/>' for x in (80, 260, 1120, 1280))
under = [("history", "Order history", 470, 250), ("tag", "Customer-specific pricing", 760, 230), ("layout-list", "Saved templates", 420, 340),
         ("upload", "Bulk upload", 840, 320), ("package", "Live stock", 560, 420), ("refresh-cw", "ERP sync in the background", 800, 410)]
P(
    "the-button-is-the-tip",
    "Reordering is treated like a feature",
    "The button is the tip. The system is underwater.",
    "An “Order again” button only works when history, pricing, templates and ERP sync sit underneath it.",
    svg(water + berg_low + berg_top)
    + f'<div class="btn">{icon("repeat", 16, "#fff")} Order again</div>'
    + "".join(f'<div class="ul" style="left:{x}px;top:{y}px">{icon(ic, 18, "#3a7cc0")}{t}</div>' for ic, t, x, y in under)
    + '<div class="wl" style="left:1120px;top:60px">What buyers see</div><div class="wl" style="left:1120px;top:200px">What makes it work</div>',
    css="""
.btn{position:absolute;left:742px;top:92px;transform:translateX(-50%);display:flex;gap:6px;align-items:center;background:#6d5df6;color:#fff;font-size:15px;font-weight:700;padding:7px 14px;border-radius:10px;white-space:nowrap;box-shadow:0 6px 14px rgba(109,93,246,.3)}
.ul{position:absolute;display:flex;gap:8px;align-items:center;font-size:17px;font-weight:700;color:#1d4f80;white-space:nowrap}
.wl{position:absolute;font-size:15px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#5b8fbf}
""",
)

# ---------------------------------------------------------------- 4 shrinking crates on a conveyor
B = 420
belt = (f'<rect x="60" y="{B}" width="1120" height="26" rx="13" fill="#3b3466"/>'
        + "".join(f'<circle cx="{x}" cy="{B + 13}" r="8" fill="#8f89b0"/>' for x in range(90, 1170, 90))
        + f'<line x1="120" y1="{B + 26}" x2="120" y2="{B + 80}" stroke="#3b3466" stroke-width="8"/><line x1="1120" y1="{B + 26}" x2="1120" y2="{B + 80}" stroke="#3b3466" stroke-width="8"/>')
crates, chtml = "", ""
data = [("Jan", 150, "₹4.2L"), ("Feb", 130, "₹3.6L"), ("Mar", 112, "₹3.1L"), ("Apr", 88, "₹2.4L"), ("May", 64, "₹1.6L")]
for i, (m, sz, v) in enumerate(data):
    cx = 150 + i * 200
    crates += (f'<rect x="{cx - sz / 2}" y="{B - sz}" width="{sz}" height="{sz}" rx="6" fill="#f1dcb8" stroke="#c99a5b" stroke-width="4"/>'
               f'<line x1="{cx - sz / 2 + 6}" y1="{B - sz / 2}" x2="{cx + sz / 2 - 6}" y2="{B - sz / 2}" stroke="#d8b27c" stroke-width="3"/>')
    chtml += f'<div class="cv" style="left:{cx}px;top:{B - sz - 34}px">{v}</div><div class="cm" style="left:{cx}px;top:{B + 34}px">{m}</div>'
door = ('<rect x="1210" y="150" width="150" height="296" rx="6" fill="#efeaff"/>'
        '<path d="M1210 150 L1290 172 L1290 470 L1210 446 Z" fill="#c9c2e0" stroke="#a5a0bf" stroke-width="3"/>'
        '<rect x="1206" y="146" width="158" height="300" rx="6" fill="none" stroke="#a5a0bf" stroke-width="4"/>'
        '<circle cx="1276" cy="320" r="6" fill="#8f89b0"/>')
P(
    "buyers-order-less",
    "The hidden cost of broken reordering",
    "Buyers don't complain. They just order less.",
    "Friction doesn't show up as tickets. It shows up as delayed orders, smaller orders and buyers who drift to a competitor.",
    svg(belt + crates + door + f'<line x1="40" y1="{B + 80}" x2="1384" y2="{B + 80}" stroke="#d9d4ec" stroke-width="4"/>')
    + chtml
    + '<div class="dr">Competitor</div>',
    css="""
.cv{position:absolute;transform:translateX(-50%);font-family:'JetBrains Mono';font-size:17px;font-weight:700;color:var(--ink)}
.cm{position:absolute;transform:translateX(-50%);font-size:16px;font-weight:600;color:var(--mute)}
.dr{position:absolute;left:1206px;top:112px;width:158px;text-align:center;font-size:18px;font-weight:800;color:var(--ink)}
.dn{position:absolute;left:60px;top:40px;display:flex;gap:8px;align-items:center;font-size:18px;font-weight:700;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 5 two receipts: before and after
before = [("Search for each SKU", "12 min"), ("Check last price", "4 min"), ("Email rep to confirm", "1 day"), ("Re-enter quantities", "8 min"),
          ("Fix a wrong SKU", "5 min"), ("Rep keys it into ERP", "1 day"), ("Confirm by email", "3 hr")]
after = [("Open last order", "10 s"), ("Adjust quantities", "1 min"), ("Reorder", "1 click")]


def receipt(x, top, w, title, rows, total, col):
    r = "".join(f'<div class="rr"><span>{a}</span><b>{b}</b></div>' for a, b in rows)
    return (f'<div class="rc" style="left:{x}px;top:{top}px;width:{w}px"><div class="rh">{title}</div>{r}'
            f'<div class="rt" style="color:{col}"><span>Total</span><b>{total}</b></div><i class="zz"></i></div>')


P(
    "two-receipts",
    "What changes when reordering works",
    "Same order, two very different receipts",
    "Saved history, templates and consistent pricing turn a two-day chase into a two-minute task.",
    receipt(250, 0, 400, "Repeat order · before", before, "about 2 days", "var(--red)")
    + receipt(820, 120, 400, "Repeat order · after", after, "about 2 minutes", "var(--green)"),
    css="""
.rc{position:absolute;background:#fff;padding:22px 26px 34px;box-shadow:0 14px 30px rgba(27,19,64,.1);font-family:'JetBrains Mono';color:var(--body)}
.rh{font-size:15px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--ink);text-align:center;padding-bottom:12px;border-bottom:2px dashed #d6d2e6;margin-bottom:6px}
.rr{display:flex;justify-content:space-between;font-size:16px;padding:7px 0}.rr b{color:var(--ink)}
.rt{display:flex;justify-content:space-between;font-size:19px;font-weight:800;border-top:2px dashed #d6d2e6;margin-top:8px;padding-top:12px}
.zz{position:absolute;left:0;right:0;bottom:-12px;height:14px;background:linear-gradient(-45deg,transparent 9px,#fff 0) 0 0/18px 14px,linear-gradient(45deg,transparent 9px,#fff 0) 0 0/18px 14px}
""",
)

# ---------------------------------------------------------------- 6 price mismatch under a magnifier
rows = [("M8 hex bolt", "500", "₹1,240", "₹1,240", False), ("Nylon washer", "1,000", "₹310", "₹310", False),
        ("Cable tie 300 mm", "200", "₹1,180", "₹1,310", True), ("Anchor bolt M10", "150", "₹2,050", "₹2,050", False)]
tr = "".join(f'<div class="tr{" bad" if bad else ""}"><span>{a}</span><span>{q}</span><span>{l}</span><span>{n}</span></div>' for a, q, l, n, bad in rows)
P(
    "the-price-that-moved",
    "Reordering and pricing are connected",
    "One changed price and buyers check every line",
    "When a repeat order shows a different price, buyers stop trusting the reorder flow and verify everything by hand.",
    f"""
<div class="win"><div class="bar"><i></i><i></i><i></i><span>Reorder · PO 4417</span></div>
<div class="tr th"><span>Item</span><span>Qty</span><span>Last time</span><span>Today</span></div>{tr}</div>
"""
    + svg('<circle cx="868" cy="351" r="46" fill="#ffffff" fill-opacity=".2" stroke="#3b3466" stroke-width="8"/>'
          '<line x1="902" y1="385" x2="970" y2="453" stroke="#3b3466" stroke-width="26" stroke-linecap="round"/>')
    + f'<div class="bubble" style="left:1090px;top:110px">“Why is this<br>₹1,310 now?<br>I’d better check<br>every line.”</div>',
    css="""
.win{position:absolute;left:220px;top:60px;width:820px;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 14px 30px rgba(27,19,64,.08);overflow:hidden}
.bar{display:flex;gap:7px;align-items:center;padding:12px 16px;background:#f3f1fd;border-bottom:1px solid var(--line)}.bar i{width:11px;height:11px;border-radius:50%;background:#d6d2e6}.bar span{margin-left:10px;font-size:15px;font-weight:600;color:var(--mute)}
.tr{display:grid;grid-template-columns:1.6fr .7fr 1fr 1fr;padding:22px 24px;font-size:18px;color:var(--ink);border-bottom:1px solid var(--line)}
.tr span:nth-child(n+3){font-family:'JetBrains Mono'}
.th{font-size:14px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--mute)}
.bad{background:var(--red-bg)}.bad span:nth-child(4){color:var(--red);font-weight:800}
.bubble{position:absolute;background:#fff;border:1px solid var(--line);border-radius:18px;padding:14px 18px;font-size:19px;font-weight:600;color:var(--ink);line-height:1.4;box-shadow:0 10px 26px rgba(27,19,64,.08)}
""",
)

# ---------------------------------------------------------------- 7 clipboard checklist
signs = ["Customers reorder the same products often", "Your sales team keys in repeat orders by hand", "Buyers complain about how hard ordering is",
         "Orders have many SKUs on every PO", "ERP slows down order placement"]
items = "".join(f'<div class="ck"><i>{icon("check", 26, PURPLE, 3.4)}</i><span>{t}</span></div>' for t in signs)
P(
    "five-signs-on-a-clipboard",
    "When you need a B2B reorder portal",
    "Five signs it's time for a reorder portal",
    "Tick two or more and your reorder workflow is already costing you orders and staff time.",
    f'<div class="cb"><div class="clip"></div><div class="ph">Reorder check</div>{items}</div>'
    + svg('<g transform="rotate(28 1110 300)"><rect x="1090" y="120" width="34" height="300" rx="10" fill="#6d5df6"/>'
          '<path d="M1090 420 L1107 470 L1124 420 Z" fill="#f1dcb8"/><path d="M1101 452 L1107 470 L1113 452 Z" fill="#3b3466"/>'
          '<rect x="1090" y="150" width="34" height="16" fill="#8662f2"/></g>'),
    css="""
.cb{position:absolute;left:400px;top:20px;width:600px;height:490px;background:#fff;border:12px solid #c99a5b;border-radius:18px;padding:52px 36px 20px;box-shadow:0 14px 30px rgba(27,19,64,.1)}
.clip{position:absolute;left:50%;top:-30px;width:150px;height:46px;margin-left:-75px;background:#8f89b0;border-radius:10px;border:4px solid #6b6890}
.ph{font-family:'Caveat','Comic Sans MS',cursive;font-size:30px;font-weight:700;color:var(--ink);margin-bottom:10px}
.ck{display:flex;gap:16px;align-items:center;padding:13px 0;border-bottom:1px solid #e8e5f6;font-size:20px;font-weight:600;color:var(--ink)}
.ck i{flex:none;width:34px;height:34px;border:3px solid #c9c2e0;border-radius:7px;display:flex;align-items:center;justify-content:center}
""",
)
