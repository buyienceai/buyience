"""Infographics for 'How B2B teams manage customer-specific pricing at scale'.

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
BUB = ".bubble{position:absolute;background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 14px;font-size:17px;font-weight:600;color:var(--ink);line-height:1.35;box-shadow:0 10px 26px rgba(27,19,64,.08);text-align:center;transform:translateX(-50%);white-space:nowrap}"

# ---------------------------------------------------------------- 0 hero: ask four places, get four prices
F = 480
rack = (f'<rect x="70" y="290" width="120" height="{F - 290}" rx="8" fill="#3b3466"/>'
        + "".join(f'<rect x="84" y="{y}" width="92" height="26" rx="4" fill="#4a4373"/><circle cx="162" cy="{y + 13}" r="4" fill="#5ee0a8"/>' for y in (306, 344, 382, 420)))
easel = ('<path d="M372 470 L392 300 M428 300 L448 470" stroke="#a5814d" stroke-width="8" stroke-linecap="round"/>'
         '<rect x="320" y="290" width="180" height="150" rx="6" fill="#fff" stroke="#d6d2e6" stroke-width="3"/>'
         '<rect x="320" y="290" width="180" height="22" rx="6" fill="#12a27e" opacity=".8"/>'
         + "".join(f'<line x1="320" y1="{y}" x2="500" y2="{y}" stroke="#e3dff0" stroke-width="2"/>' for y in range(334, 440, 22))
         + "".join(f'<line x1="{x}" y1="312" x2="{x}" y2="440" stroke="#e3dff0" stroke-width="2"/>' for x in (380, 440)))
desk = ('<rect x="1214" y="400" width="170" height="14" rx="4" fill="#a5814d"/><line x1="1232" y1="414" x2="1232" y2="480" stroke="#a5814d" stroke-width="8"/><line x1="1366" y1="414" x2="1366" y2="480" stroke="#a5814d" stroke-width="8"/>'
        '<rect x="1234" y="300" width="130" height="90" rx="6" fill="#3b3466"/><rect x="1242" y="308" width="114" height="74" rx="3" fill="#efeaff"/>'
        '<path d="M1224 390 H1374 L1364 400 H1234 Z" fill="#8f89b0"/>'
        '<rect x="1252" y="320" width="60" height="8" rx="4" fill="#c9c2e0"/><rect x="1252" y="340" width="90" height="12" rx="4" fill="#e8833a"/>')
src = [(130, "₹1,240", "ERP base price"), (410, "₹1,265", "Spreadsheet v7"), (1024, "₹1,150", "Rep's last email"), (1299, "₹1,190", "Storefront")]
P(
    "one-buyer-four-prices",
    "Customer-specific pricing at scale",
    "Ask four places, get four prices",
    "Most B2B teams don't struggle because pricing is complex. They struggle because it lives in the wrong places.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + rack + easel + desk
        + person(1024, F, shirt=ORANGE, s=1.05) + person(712, F, shirt=PURPLE, s=1.15))
    + "".join(f'<div class="bubble" style="left:{x}px;top:186px"><b class="pr">{p}</b><span class="sr">{t}</span></div>' for x, p, t in src)
    + '<div class="bubble" style="left:712px;top:90px">“What’s my price for<br>500 M8 hex bolts?”</div>',
    css=BUB + ".pr{display:block;font-family:'JetBrains Mono';font-size:24px;color:var(--ink)}.sr{display:block;font-size:13px;color:var(--mute);font-weight:600;margin-top:2px}",
)

# ---------------------------------------------------------------- 1 clothesline of price versions
def line_y(x):
    t = (x - 80) / 1264
    return 120 + 200 * t * (1 - t)


tags = [(260, "ERP base price", "₹1,240", "set in January", "var(--ink)"), (560, "Rep override", "₹1,150", "agreed by email", "var(--ink)"),
        (860, "Storefront shows", "₹1,240", "never updated", "var(--ink)"), (1160, "Finance audit", "−₹90/unit", "found 6 weeks later", "var(--red)")]
th = ""
pegs = ""
for i, (x, lab, price, note, col) in enumerate(tags):
    y = line_y(x)
    rot = [-3, 2, -2, 3][i]
    pegs += f'<rect x="{x - 7}" y="{y - 16}" width="14" height="36" rx="3" fill="#c99a5b" transform="rotate({rot} {x} {y})"/>'
    th += (f'<div class="pt" style="left:{x}px;top:{y + 12:.0f}px;transform:translateX(-50%) rotate({rot}deg)"><i></i>'
           f'<span class="pl">{lab}</span><b style="color:{col}">{price}</b><span class="pn">{note}</span></div>')
P(
    "four-versions-on-the-line",
    "Why customer-specific pricing gets out of control",
    "Same customer, same bolt, four versions",
    "ERP holds the base, sales overrides by hand, the storefront shows something else and finance finds out later.",
    svg('<line x1="80" y1="60" x2="80" y2="500" stroke="#8f89b0" stroke-width="10" stroke-linecap="round"/>'
        '<line x1="1344" y1="60" x2="1344" y2="500" stroke="#8f89b0" stroke-width="10" stroke-linecap="round"/>'
        '<path d="M80 120 Q712 220 1344 120" fill="none" stroke="#6b6890" stroke-width="3"/>'
        '<line x1="40" y1="500" x2="1384" y2="500" stroke="#d9d4ec" stroke-width="4"/>')
    + th + svg(pegs),
    css="""
.pt{position:absolute;width:260px;padding:34px 18px 24px;background:#fff;border:2px solid #e3dff0;border-radius:12px 12px 16px 16px;box-shadow:0 12px 24px rgba(27,19,64,.1);text-align:center;transform-origin:50% 0}
.pt i{position:absolute;left:50%;top:9px;width:12px;height:12px;margin-left:-6px;border-radius:50%;border:2px solid #c9c2e0;background:var(--bg)}
.pl{display:block;font-size:14px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.pt b{display:block;font-family:'JetBrains Mono';font-size:40px;margin:12px 0 8px}
.pn{display:block;font-size:17px;color:var(--body)}
""",
)

# ---------------------------------------------------------------- 2 the price machine
def gear(cx, cy, r, teeth, col):
    pts = []
    for i in range(teeth * 2):
        a = math.pi * i / teeth
        rr = r if i % 2 == 0 else r * 0.8
        for da in (-0.18, 0.18):
            pts.append(f"{cx + rr * math.cos(a + da * math.pi / teeth * 2):.1f},{cy + rr * math.sin(a + da * math.pi / teeth * 2):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{col}"/><circle cx="{cx}" cy="{cy}" r="{r * .3:.0f}" fill="#efeaff"/>'


machine = (
    '<path d="M480 20 H940 L790 170 H630 Z" fill="#efeaff" stroke="#c9c2e0" stroke-width="4" stroke-linejoin="round"/>'
    '<rect x="560" y="170" width="300" height="270" rx="16" fill="#3b3466"/>'
    '<rect x="590" y="200" width="240" height="150" rx="10" fill="#25204a"/>'
    + gear(665, 275, 50, 10, "#8662f2") + gear(752, 262, 36, 8, "#b39bf7")
    + '<rect x="860" y="380" width="40" height="40" rx="4" fill="#3b3466"/>'
    + '<rect x="600" y="440" width="30" height="40" fill="#3b3466"/><rect x="790" y="440" width="30" height="40" fill="#3b3466"/>'
    + '<line x1="400" y1="480" x2="1300" y2="480" stroke="#d9d4ec" stroke-width="4"/>'
)
marbles = [(600, 55, "#2f6fe0"), (650, 95, "#e8833a"), (702, 128, "#12a27e"), (760, 150, "#c847e9")]
mb = "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{c}"/>' for x, y, c in marbles)
ins = [("Customer", "Delta Fab", 40, "#2f6fe0"), ("Volume", "500 units", 100, "#e8833a"), ("Contract", "C-114, tier B", 160, "#12a27e"), ("Product", "M8 hex bolt", 220, "#c847e9")]
P(
    "the-price-machine",
    "Pricing is not a display problem",
    "Pricing isn't a label. It's a calculation.",
    "The right price depends on who's buying, how much, which product and what contract they're on, every time.",
    svg(machine + mb + "".join(f'<line x1="300" y1="{y + 18}" x2="{x - 26}" y2="{my}" stroke="{c}" stroke-width="2" stroke-dasharray="4 5"/>' for (k, v, y, c), (x, my, _) in zip(ins, marbles)))
    + "".join(f'<div class="in" style="top:{y}px"><span style="color:{c}">{k}</span>{v}</div>' for k, v, y, c in ins)
    + '<div class="tk"><span>Price for Delta Fab</span><b>₹1,182</b><em>500 × M8 hex bolt · contract C-114</em></div>'
    + '<div class="ml">Pricing engine</div>',
    css="""
.in{position:absolute;left:90px;width:210px;text-align:right;font-size:18px;font-weight:700;color:var(--ink)}.in span{display:block;font-size:13px;letter-spacing:.1em;text-transform:uppercase}
.tk{position:absolute;left:900px;top:350px;width:300px;padding:14px 18px;background:#fff;border:1px solid var(--line);border-left:none;border-radius:0 12px 12px 0;box-shadow:0 12px 24px rgba(27,19,64,.1)}
.tk span{display:block;font-size:14px;font-weight:600;color:var(--mute)}.tk b{display:block;font-family:'JetBrains Mono';font-size:34px;color:var(--ink);margin:2px 0}.tk em{font-style:normal;font-size:14px;color:var(--body)}
.ml{position:absolute;left:560px;top:366px;width:300px;text-align:center;color:#cfc9ee;font-size:17px;font-weight:800;letter-spacing:.06em}
""",
)

# ---------------------------------------------------------------- 3 broadcast tower
G = 440
tower = (f'<path d="M712 130 L652 {G} M712 130 L772 {G}" stroke="#3b3466" stroke-width="8" stroke-linecap="round"/>'
         + "".join(f'<line x1="{712 - 60 * (y - 130) / (G - 130):.0f}" y1="{y}" x2="{712 + 60 * (y - 130) / (G - 130):.0f}" y2="{y}" stroke="#3b3466" stroke-width="5"/>' for y in (210, 290, 370))
         + "".join(f'<line x1="{712 - 60 * (a - 130) / (G - 130):.0f}" y1="{a}" x2="{712 + 60 * (b - 130) / (G - 130):.0f}" y2="{b}" stroke="#3b3466" stroke-width="3"/>' for a, b in ((210, 290), (290, 370), (370, G)))
         + f'<circle cx="712" cy="118" r="18" fill="{PURPLE}"/>'
         + "".join(f'<path d="M{712 - r} {118 - r * .7:.0f} A{r} {r} 0 0 0 {712 - r} {118 + r * .7:.0f}" fill="none" stroke="{PURPLE}" stroke-width="5" stroke-linecap="round" opacity="{o}"/>'
                   f'<path d="M{712 + r} {118 - r * .7:.0f} A{r} {r} 0 0 1 {712 + r} {118 + r * .7:.0f}" fill="none" stroke="{PURPLE}" stroke-width="5" stroke-linecap="round" opacity="{o}"/>' for r, o in ((44, .9), (76, .6), (108, .35))))
recv = (
    # laptop
    f'<rect x="130" y="{G - 120}" width="170" height="110" rx="8" fill="#3b3466"/><rect x="140" y="{G - 110}" width="150" height="90" rx="4" fill="#efeaff"/><path d="M118 {G - 10} H312 L300 {G} H130 Z" fill="#8f89b0"/>'
    # quote paper
    f'<rect x="390" y="{G - 170}" width="150" height="170" rx="6" fill="#fff" stroke="#d6d2e6" stroke-width="3"/>'
    + "".join(f'<rect x="408" y="{G - 150 + i * 22}" width="{[90, 110, 70][i]}" height="8" rx="4" fill="#e3dff0"/>' for i in range(3))
    # api terminal
    + f'<rect x="884" y="{G - 130}" width="190" height="130" rx="10" fill="#1b1638"/><circle cx="902" cy="{G - 114}" r="5" fill="#e5484d"/><circle cx="918" cy="{G - 114}" r="5" fill="#ffb547"/><circle cx="934" cy="{G - 114}" r="5" fill="#5ee0a8"/>'
    # phone
    + f'<rect x="1170" y="{G - 170}" width="96" height="170" rx="16" fill="#3b3466"/><rect x="1178" y="{G - 156}" width="80" height="138" rx="6" fill="#efeaff"/>'
    + f'<line x1="40" y1="{G}" x2="1384" y2="{G}" stroke="#d9d4ec" stroke-width="4"/>'
)
P(
    "one-price-broadcast-everywhere",
    "What scalable B2B pricing requires",
    "One price, sent to every channel",
    "Keep every rule in one engine. The storefront, quotes, APIs and apps fetch the price, they never calculate it.",
    svg(recv + tower)
    + f'<div class="sp" style="left:215px;top:{G - 82}px">₹1,182</div>'
    + f'<div class="sp" style="left:465px;top:{G - 70}px;font-size:22px">₹1,182</div>'
    + f'<div class="sp" style="left:979px;top:{G - 82}px;color:#5ee0a8;font-size:16px">{{ "price": 1182 }}</div>'
    + f'<div class="sp" style="left:1218px;top:{G - 100}px;font-size:16px">₹1,182</div>'
    + "".join(f'<div class="rl" style="left:{x}px">{t}</div>' for x, t in ((215, "Storefront"), (465, "Sales quote"), (712, "Pricing engine"), (979, "API"), (1218, "Mobile app")))
    + "",
    css="""
.sp{position:absolute;transform:translate(-50%,-50%);font-family:'JetBrains Mono';font-size:26px;font-weight:700;color:var(--ink);white-space:nowrap}
.rl{position:absolute;top:452px;transform:translateX(-50%);font-size:18px;font-weight:700;color:var(--ink);white-space:nowrap}
""",
)

# ---------------------------------------------------------------- 4 fridge of sticky notes vs a rulebook
notes = [("Delta Fab −8%<br>(ask Ravi)", 184, 36, -5, "#fff3a8"), ("Never below<br>₹1,100!!", 338, 34, 4, "#ffd6e0"), ("Tier B 10%<br>from March?", 186, 196, 4, "#c9f0e0"),
         ("Apex: old price<br>till Q2", 340, 190, -4, "#fff3a8"), ("Free freight<br>over ₹50k?", 186, 336, -3, "#d6e6ff"), ("Kiran Tools:<br>match rival", 340, 330, 5, "#ffd6e0")]
nh = "".join(f'<div class="sn" style="left:{x}px;top:{y}px;background:{c};transform:rotate({r}deg)">{t}</div>' for t, x, y, r, c in notes)
rules = [("customer.tier = B", "−10%"), ("qty ≥ 500", "−4%"), ("contract C-114", "₹1,182 list"), ("margin floor", "≥ 18%")]
rh = "".join(f'<div class="rr"><span>IF {a}</span><b>{b}</b></div>' for a, b in rules)
P(
    "sticky-notes-to-rules",
    "Before vs after",
    "From sticky-note pricing to rules you can audit",
    "Manual overrides live in people's heads and inboxes. A pricing engine keeps every rule in one place, with a history.",
    svg('<rect x="160" y="20" width="360" height="470" rx="26" fill="#f3f1fd" stroke="#c9c2e0" stroke-width="4"/>'
        '<line x1="160" y1="170" x2="520" y2="170" stroke="#c9c2e0" stroke-width="4"/>'
        '<rect x="488" y="60" width="12" height="80" rx="6" fill="#c9c2e0"/><rect x="488" y="200" width="12" height="120" rx="6" fill="#c9c2e0"/>'
        '<rect x="190" y="490" width="30" height="16" rx="4" fill="#c9c2e0"/><rect x="460" y="490" width="30" height="16" rx="4" fill="#c9c2e0"/>'
        f'<path d="M600 260 H760" stroke="{PURPLE}" stroke-width="6" stroke-linecap="round"/><path d="M742 244 L762 260 L742 276" fill="none" stroke="{PURPLE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    + nh
    + f'<div class="rb"><div class="rbh">{icon("book-open", 18, PURPLE)} Pricing rules · Delta Fab</div>{rh}<div class="au">{icon("history", 14, "#8f89b0")} Tier B changed by Asha · 3 Mar</div></div>'
    + '<div class="ba" style="left:160px">Before</div><div class="ba" style="left:840px;color:var(--acc)">After</div>',
    css="""
.sn{position:absolute;width:142px;height:104px;padding:12px 8px;font-family:'Caveat','Comic Sans MS',cursive;font-size:20px;font-weight:700;color:#3b2f12;line-height:1.15;text-align:center;box-shadow:0 6px 12px rgba(60,40,10,.16);display:flex;align-items:center;justify-content:center}
.rb{position:absolute;left:840px;top:90px;width:460px;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 14px 30px rgba(27,19,64,.1);padding:18px 22px}
.rbh{display:flex;gap:8px;align-items:center;font-size:18px;font-weight:800;color:var(--ink);padding-bottom:12px;border-bottom:1px solid var(--line)}
.rr{display:flex;justify-content:space-between;font-family:'JetBrains Mono';font-size:17px;padding:11px 0;border-bottom:1px dashed #e3dff0;color:var(--body)}.rr b{color:var(--acc)}
.au{display:flex;gap:6px;align-items:center;margin-top:12px;font-size:14px;color:var(--mute)}
.ba{position:absolute;top:-6px;font-size:15px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 5 printed price list vs split-flap board
def flap(txt, w):
    return "".join(f'<i>{c if c != " " else "&nbsp;"}</i>' for c in txt.ljust(w))


board_rows = [("DELTA FAB", "M8 HEX BOLT", "1,182"), ("KIRAN TOOLS", "M8 HEX BOLT", "1,205"), ("APEX INFRA", "M8 HEX BOLT", "1,160"), ("NOVA PUMPS", "M8 HEX BOLT", "1,228")]
bh = "".join(f'<div class="fr"><span class="f">{flap(a, 11)}</span><span class="f">{flap(b, 11)}</span><span class="f pr">{flap(c, 5)}</span></div>' for a, b, c in board_rows)
P(
    "price-list-to-live-board",
    "The bigger shift",
    "From a printed price list to live prices per customer",
    "Static tables and manual overrides give way to a pricing system that decides each customer's price in real time.",
    f"""
<div class="bk"><div class="bt">Price list 2024<br>v7 FINAL (2)</div><div class="bl"></div><div class="bl" style="width:60%"></div><div class="bl" style="width:75%"></div><div class="cs"></div><div class="dg"></div></div>
<div class="bd"><div class="bdh"><span>Customer</span><span>Product</span><span>₹ / unit</span></div>{bh}<div class="lv"><b></b>Live</div></div>
"""
    + svg(f'<path d="M430 270 H530" stroke="{PURPLE}" stroke-width="6" stroke-linecap="round"/><path d="M512 254 L532 270 L512 286" fill="none" stroke="{PURPLE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'),
    css="""
.bk{position:absolute;left:110px;top:70px;width:280px;height:380px;background:#fffdf6;border:1px solid #e8e0c8;border-radius:6px;box-shadow:0 14px 26px rgba(60,40,10,.14);transform:rotate(-4deg);padding:34px 26px}
.bt{font-size:24px;font-weight:800;color:#5b4a12;line-height:1.25;margin-bottom:26px}
.bl{height:10px;border-radius:5px;background:#ece3c8;margin:16px 0;width:90%}
.cs{position:absolute;left:150px;top:240px;width:90px;height:90px;border-radius:50%;border:8px solid rgba(150,100,40,.18)}
.dg{position:absolute;right:0;top:0;width:0;height:0;border-style:solid;border-width:0 40px 40px 0;border-color:transparent #f9f8fe #e8e0c8 transparent}
.bd{position:absolute;left:580px;top:40px;width:760px;background:#1b1638;border-radius:18px;padding:22px 26px 18px;box-shadow:0 16px 30px rgba(27,19,64,.25)}
.bdh{display:grid;grid-template-columns:11fr 11fr 5fr;gap:16px;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#8f89b0;margin-bottom:10px}
.fr{display:grid;grid-template-columns:11fr 11fr 5fr;gap:16px;margin:10px 0}
.f{display:flex;gap:3px}.f i{flex:1;height:42px;display:flex;align-items:center;justify-content:center;background:#2a2450;border-radius:4px;font-style:normal;font-family:'JetBrains Mono';font-size:19px;font-weight:700;color:#f0edff;position:relative}
.f i:after{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:#1b1638}
.pr i{color:#ffb547}
.lv{display:flex;gap:8px;align-items:center;justify-content:flex-end;margin-top:10px;font-size:14px;font-weight:700;color:#5ee0a8}.lv b{width:10px;height:10px;border-radius:50%;background:#5ee0a8;box-shadow:0 0 10px #5ee0a8}
""",
)
