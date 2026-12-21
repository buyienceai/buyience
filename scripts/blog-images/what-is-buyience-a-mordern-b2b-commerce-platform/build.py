"""Infographics for 'What is Buyience'.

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


BUB = ".bubble{position:absolute;background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 16px;font-size:18px;font-weight:600;color:var(--ink);line-height:1.35;box-shadow:0 10px 26px rgba(27,19,64,.08)}"
GREEN = "#12a27e"


def hexp(cx, cy, r):
    pts = " ".join(f"{cx + r * math.cos(math.radians(60 * i - 90)):.1f},{cy + r * math.sin(math.radians(60 * i - 90)):.1f}" for i in range(6))
    return pts


def bee(x, y):
    return (f'<ellipse cx="{x}" cy="{y}" rx="18" ry="12" fill="#f3c947"/><path d="M{x - 6} {y - 11} V{y + 11} M{x + 4} {y - 11} V{y + 11}" stroke="#2c2350" stroke-width="4"/>'
            f'<ellipse cx="{x - 4}" cy="{y - 16}" rx="10" ry="7" fill="#fff" opacity=".85"/><ellipse cx="{x + 8}" cy="{y - 16}" rx="10" ry="7" fill="#fff" opacity=".85"/>')


# ---------------------------------------------------------------- 0 hero: honeycomb of modules
R = 90
W = R * math.sqrt(3)
cells = []
for row, (y, n, names) in enumerate(((122, 4, ["AI quote engine", "Customer pricing", "Orders", "Inventory"]),
                                      (257, 5, ["Storefront", "Payments", "SHARED", "Suppliers", "Analytics"]),
                                      (392, 4, ["Integrations", "Customer portals", "Nova Core", "Digital sales room"]))):
    for i, nm in enumerate(names):
        x = 712 + (i - (n - 1) / 2) * (W + 6)
        cells.append((x, y, nm))
pal = ["#efe7ff", "#e4f5ee", "#fdeedd", "#e7f0fb"]
hx = "".join(f'<polygon points="{hexp(x, y, R)}" fill="{"#6d5df6" if nm == "SHARED" else pal[k % 4]}" stroke="#f3c947" stroke-width="5"/>' for k, (x, y, nm) in enumerate(cells))
P(
    "one-hive-many-modules",
    "What is Buyience",
    "One hive, many modules, one shared structure",
    "Buyience offers orders, inventory, pricing, payments, suppliers and more as modules that share one data model.",
    svg(hx + bee(200, 130) + bee(1230, 360) + bee(1180, 120) + '<path d="M222 140 q 60 40 120 10" fill="none" stroke="#c9c3e6" stroke-width="2" stroke-dasharray="4 6"/>')
    + "".join(f'<div class="hl{" sh" if nm == "SHARED" else ""}" style="left:{x:.0f}px;top:{y:.0f}px">{"Shared data model" if nm == "SHARED" else nm}</div>' for x, y, nm in cells),
    css="""
.hl{position:absolute;transform:translate(-50%,-50%);width:118px;text-align:center;font-size:17px;font-weight:800;color:var(--ink);line-height:1.2}
.hl.sh{color:#fff;font-size:18px}
""",
)

# ---------------------------------------------------------------- 1 islands and paper planes
isl = [(220, 150, "ERP", "finance"), (600, 110, "CRM", "customers"), (1010, 150, "Spreadsheets", "pricing rules"), (1220, 380, "Email", "orders"), (420, 390, "Storefront", "catalog"), (820, 400, "Portal", "some orders")]
land = "".join(f'<ellipse cx="{x}" cy="{y + 30}" rx="130" ry="40" fill="#f1dcb8"/><ellipse cx="{x}" cy="{y + 22}" rx="104" ry="30" fill="#bfe4a8"/>' for x, y, _, _ in isl)
plane = lambda x, y, r: f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0 L40 14 L0 28 L8 14 Z" fill="#fff" stroke="#8f89b0" stroke-width="2"/></g>'
trails = ('<path d="M330 150 Q 450 80 500 120" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 8"/>'
          '<path d="M900 150 Q 760 220 700 150" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 8"/>'
          '<path d="M1110 200 Q 1190 260 1200 320" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 8"/>'
          '<path d="M520 400 Q 620 330 700 400" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 8"/>')
P(
    "islands-and-paper-planes",
    "Why B2B commerce infrastructure is failing",
    "Data lives on islands. Paper planes carry it across.",
    "Inventory, customers, prices and orders sit in separate systems, connected by email, exports and people re-typing.",
    svg('<rect x="0" y="0" width="1424" height="520" rx="18" fill="#cfe5f6"/>' + trails + land
        + plane(500, 104, 20) + plane(690, 140, 200) + plane(1186, 300, 70) + plane(690, 384, 30))
    + "".join(f'<div class="il" style="left:{x}px;top:{y + 6}px"><b>{t}</b>{d}</div>' for x, y, t, d in isl),
    css=".il{position:absolute;transform:translateX(-50%);width:200px;text-align:center;font-size:15px;color:#3c5a2a}.il b{display:block;font-size:21px;color:var(--ink)}",
)

# ---------------------------------------------------------------- 2 backpack with clip-on pouches
pack = ('<path d="M640 60 Q 640 30 712 30 Q 784 30 784 60" fill="none" stroke="#3b3466" stroke-width="12"/>'
        '<rect x="560" y="60" width="304" height="420" rx="60" fill="#6d5df6"/><rect x="600" y="250" width="224" height="180" rx="26" fill="#5546d6"/>'
        '<rect x="470" y="200" width="96" height="170" rx="20" fill="#e8833a"/><rect x="858" y="200" width="96" height="170" rx="20" fill="#2f6fe0"/>'
        '<rect x="546" y="230" width="30" height="16" rx="4" fill="#2c2350"/><rect x="848" y="230" width="30" height="16" rx="4" fill="#2c2350"/>'
        '<rect x="1060" y="330" width="120" height="150" rx="22" fill="#12a27e"/><rect x="1210" y="330" width="120" height="150" rx="22" fill="#c847e9"/>'
        '<rect x="1070" y="480" width="250" height="0"/><line x1="1020" y1="480" x2="1384" y2="480" stroke="#d9d4ec" stroke-width="4"/>')
P(
    "clip-on-what-you-need",
    "The Buyience philosophy",
    "Start with the core. Clip on what you need.",
    "Begin with orders and inventory, then add portals, pricing, analytics or supplier workflows as you grow.",
    svg('<line x1="40" y1="480" x2="1000" y2="480" stroke="#d9d4ec" stroke-width="4"/>' + pack)
    + '<div class="pk" style="left:712px;top:300px;width:200px">Core<span>orders and inventory</span></div>'
    + '<div class="pv" style="left:518px;top:258px">Customer portal</div><div class="pv" style="left:906px;top:258px">Advanced pricing</div>'
    + '<div class="pv" style="left:1120px;top:378px">Analytics</div><div class="pv" style="left:1270px;top:378px">Supplier workflows</div>'
    + '<div class="ad">Add when ready</div>'
    + '<div class="lt"><b>Composable</b>adopt modules one at a time<br><b>Scales with you</b>no replatforming as you grow<br><b>No lock-in</b>API-first, your data stays yours</div>',
    css="""
.pk{position:absolute;transform:translateX(-50%);text-align:center;font-size:26px;font-weight:800;color:#fff}.pk span{display:block;font-size:16px;font-weight:600;color:#d9d2ff}
.pv{position:absolute;transform:translateX(-50%);width:90px;text-align:center;font-size:15px;font-weight:800;color:#fff;line-height:1.2}
.ad{position:absolute;left:1060px;top:290px;width:270px;text-align:center;font-size:18px;font-weight:700;color:var(--mute)}
.lt{position:absolute;left:60px;top:60px;width:380px;font-size:16px;color:var(--body);line-height:1.4}.lt b{display:block;font-size:21px;color:var(--ink);margin-top:14px}
""",
)

# ---------------------------------------------------------------- 3 communicating vessels
LV = 210
tubes = [(130, "Customer portal"), (430, "Sales tool"), (730, "Warehouse"), (1030, "Reports")]
v = "".join(f'<rect x="{x}" y="{LV}" width="130" height="{470 - LV}" fill="#b39bf7"/>' for x, _ in tubes)
v += '<rect x="130" y="420" width="1030" height="50" fill="#b39bf7"/>'
v += '<path d="M130 80 V470 H1160 V80" fill="none" stroke="#8f89b0" stroke-width="6" stroke-linejoin="round"/>'
v += "".join(f'<path d="M{x + 130} 80 V420 H{nx} V80" fill="none" stroke="#8f89b0" stroke-width="6" stroke-linejoin="round"/>' for (x, _), (nx, _) in zip(tubes, tubes[1:]))
v += f'<line x1="130" y1="{LV}" x2="1180" y2="{LV}" stroke="#6d5df6" stroke-width="2" stroke-dasharray="8 8"/>'
v += '<path d="M465 10 H525 L505 50 V80 H485 V50 Z" fill="#e8833a"/>'
P(
    "one-level-in-every-tube",
    "One source of truth for B2B commerce",
    "Stock changes once. Every screen shows it.",
    "One data model, so an update reaches portals, sales tools and reports at the same time.",
    svg(v)
    + "".join(f'<div class="tl" style="left:{x + 65}px">{t}</div>' for x, t in tubes)
    + f'<div class="lvl" style="top:{LV - 34}px">620 in stock</div>'
    + '<div class="up">Order shipped<span>stock updated once</span></div>',
    css="""
.tl{position:absolute;top:484px;transform:translateX(-50%);font-size:20px;font-weight:800;color:var(--ink);white-space:nowrap}
.lvl{position:absolute;left:1194px;font-family:'JetBrains Mono';font-size:20px;font-weight:700;color:var(--acc)}
.up{position:absolute;left:550px;top:8px;width:220px;font-size:18px;font-weight:800;color:#e8833a}.up span{display:block;font-size:15px;font-weight:500;color:var(--body)}
""",
)

# ---------------------------------------------------------------- 4 trapeze and net
NET = 430
net = (f'<path d="M150 {NET} Q 712 {NET + 60} 1274 {NET}" fill="none" stroke="#12a27e" stroke-width="5"/>'
       + "".join(f'<line x1="{x}" y1="{NET + 60 * (1 - ((x - 712) / 562) ** 2) * 0.5:.0f}" x2="{x + 30}" y2="{NET - 40}" stroke="#8fd3b6" stroke-width="2"/>' for x in range(170, 1250, 40))
       + f'<line x1="150" y1="{NET - 40}" x2="1274" y2="{NET - 40}" stroke="#12a27e" stroke-width="4"/><path d="M150 {NET - 40} V500 M1274 {NET - 40} V500" stroke="#3b3466" stroke-width="8"/>')
trap = ('<line x1="640" y1="0" x2="650" y2="150" stroke="#8f89b0" stroke-width="4"/><line x1="790" y1="0" x2="780" y2="150" stroke="#8f89b0" stroke-width="4"/>'
        '<rect x="640" y="146" width="150" height="10" rx="5" fill="#a5814d"/>')
P(
    "the-margin-net",
    "Automation and intelligence with Nova Core",
    "Nova Core advises. You decide. The floor holds.",
    "Win probability and margin guidance while you price, with a warning before any line drops below your margin floor.",
    svg(net + trap + person(715, 330, shirt=BLUE, s=1.0) + '<path d="M697 222 L670 156 M733 222 L760 156" stroke="#2f6fe0" stroke-width="11" stroke-linecap="round"/>'
        + '<rect x="1060" y="230" width="230" height="16" fill="#a5814d"/><path d="M1080 246 V{0} M1270 246 V{0}" stroke="#8a6a3c" stroke-width="8"/>'.format(NET - 40)
        + person(1175, 230, shirt=PURPLE, s=1.0, flip=True, arms="forward"))
    + '<div class="bubble" style="left:820px;top:40px;width:280px">Win probability <b style="color:var(--acc)">72%</b> at ₹1,140 · margin 21%</div>'
    + '<div class="tg">₹1,140</div>'
    + f'<div class="nl" style="top:{NET + 40}px">Margin floor 18%<span>warns before a line goes below</span></div>'
    + '<div class="yl">You set the price<span>Nova Core never sets it for you</span></div>',
    css=BUB + f"""
.tg{{position:absolute;left:744px;top:250px;padding:6px 12px;background:#fff;border:2px solid #2f6fe0;border-radius:8px;font-family:'JetBrains Mono';font-size:20px;font-weight:700;color:var(--ink)}}
.nl{{position:absolute;left:180px;font-size:20px;font-weight:800;color:var(--green)}}.nl span{{display:block;font-size:15px;font-weight:500;color:var(--body)}}
.yl{{position:absolute;left:150px;top:120px;width:320px;font-size:24px;font-weight:800;color:var(--ink)}}.yl span{{display:block;font-size:16px;font-weight:500;color:var(--body)}}
""",
)

# ---------------------------------------------------------------- 5 three shoes
F = 470
sneaker = '<path d="M180 470 H420 Q 430 440 400 430 L330 410 L300 370 H220 Q 200 370 196 400 Z" fill="#a9cfea"/><rect x="176" y="460" width="250" height="14" rx="6" fill="#fff" stroke="#c9c3e6" stroke-width="2"/>'
boot = ('<path d="M560 470 H900 Q 910 420 860 410 L760 390 L740 200 H600 Q 580 200 580 230 Z" fill="#6d5df6"/><rect x="552" y="460" width="360" height="22" rx="8" fill="#3b3466"/>'
        + "".join(f'<line x1="700" y1="{y}" x2="752" y2="{y - 6}" stroke="#efeaff" stroke-width="4"/>' for y in range(240, 390, 34)))
last = ('<path d="M1060 470 L1080 300 Q 1090 270 1130 270 H1170 Q 1200 270 1210 300 L1300 430 Q 1320 470 1290 470 Z" fill="#c99a5b"/>'
        '<path d="M1060 470 L1072 380 H1210 L1300 440 Q 1310 470 1290 470 Z" fill="#8f89b0"/><rect x="1120" y="200" width="30" height="70" fill="#a5814d"/>'
        '<path d="M1300 300 L1360 250" stroke="#8a6a3c" stroke-width="10" stroke-linecap="round"/><rect x="1340" y="226" width="44" height="26" rx="4" fill="#3b3466" transform="rotate(-40 1362 239)"/>')
P(
    "the-right-fit",
    "Who Buyience is built for",
    "Built for growing B2B merchants",
    "More than very small catalogs need, without the cost and rigidity of a fully bespoke enterprise build.",
    svg(f'<line x1="40" y1="{F + 12}" x2="1384" y2="{F + 12}" stroke="#d9d4ec" stroke-width="4"/>' + sneaker + boot + last)
    + "".join(f'<div class="sl" style="left:{x}px"><b style="color:{c}">{t}</b>{d}</div>' for x, c, t, d in (
        (300, "var(--ink)", "Very small catalogs", "basic tools usually fit"),
        (730, "var(--acc)", "Growing B2B merchants", "manufacturers, distributors, brands"),
        (1200, "var(--ink)", "Fully bespoke builds", "large in-house dev teams")))
    + '<div class="ft">Buyience fits here</div>',
    css="""
.sl{position:absolute;top:30px;transform:translateX(-50%);width:330px;text-align:center;font-size:16px;color:var(--body)}.sl b{display:block;font-size:23px;margin-bottom:2px}
.ft{position:absolute;left:730px;top:110px;transform:translateX(-50%);padding:4px 12px;border-radius:999px;background:#efeaff;color:var(--acc);font-size:15px;font-weight:800}
""",
)
