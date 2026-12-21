"""Infographics for 'What is MACH architecture'.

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


def container(x, y, c, w=160, h=80):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}"/>' + "".join(f'<line x1="{x + i}" y1="{y + 6}" x2="{x + i}" y2="{y + h - 6}" stroke="#000" stroke-opacity=".15" stroke-width="3"/>' for i in range(14, w, 16))


# ---------------------------------------------------------------- 0 hero: container ship
row1 = [(200, "#2f6fe0", "Catalog"), (370, GREEN, "Pricing"), (540, "#e8833a", "Inventory"), (710, "#c847e9", "Orders"), (880, "#3a7cc0", "Customers")]
row2 = [(285, "#e8833a", "Payments"), (455, "#2f6fe0", "Search"), (795, GREEN, "Tax")]
P(
    "a-ship-of-containers",
    "What is MACH architecture",
    "Commerce built like a container ship",
    "MACH splits commerce into independent services. Add or replace one container without rebuilding the ship.",
    svg('<rect x="0" y="420" width="1424" height="100" fill="#cfe5f6"/><path d="M0 420 q 40 -10 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0" fill="none" stroke="#a9cfea" stroke-width="4"/>'
        + '<path d="M150 350 H1210 L1160 450 H220 Z" fill="#3b3466"/><rect x="1060" y="190" width="110" height="160" rx="6" fill="#5a5287"/>' + "".join(f'<rect x="{1074 + i * 30}" y="210" width="20" height="16" rx="3" fill="#efeaff"/>' for i in range(3))
        + "".join(container(x, 270, c) for x, c, _ in row1) + "".join(container(x, 190, c) for x, c, _ in row2)
        + '<path d="M630 60 L630 104 M710 60 L710 104" stroke="#3b3466" stroke-width="3"/>' + container(590, 104, PURPLE)
        + '<rect x="610" y="30" width="120" height="30" rx="10" fill="#3b3466"/><path d="M580 24 H650 M690 24 H760" stroke="#8f89b0" stroke-width="6" stroke-linecap="round"/><path d="M615 30 V24 M725 30 V24" stroke="#3b3466" stroke-width="4"/>')
    + "".join(f'<div class="cl" style="left:{x + 80}px;top:{y + 26}px">{t}</div>' for x, y, t in [(x, 270, t) for x, _, t in row1] + [(x, 190, t) for x, _, t in row2] + [(590, 104, "AI quoting")])
    + '<div class="nw">New service<span>lowered in, nothing else moves</span></div>',
    css="""
.cl{position:absolute;transform:translateX(-50%);width:150px;text-align:center;font-size:19px;font-weight:800;color:#fff}
.nw{position:absolute;left:790px;top:60px;width:300px;font-size:22px;font-weight:800;color:var(--acc)}.nw span{display:block;font-size:16px;font-weight:500;color:var(--body)}
""",
)

# ---------------------------------------------------------------- 1 four keys on a ring
CX, CY, L = 712, 60, 330
keys = [(-54, "M", "Microservices", "change one part safely"), (-18, "A", "API-first", "connect any system"), (18, "C", "Cloud-native", "scale with demand"), (54, "H", "Headless", "any screen, same logic")]
cols = ["#2f6fe0", GREEN, "#e8833a", "#c847e9"]
ks = f'<circle cx="{CX}" cy="{CY}" r="46" fill="none" stroke="#8f89b0" stroke-width="10"/>'
lbl = ""
for (a, letter, name, desc), c in zip(keys, cols):
    ks += (f'<g transform="rotate({-a} {CX} {CY})"><circle cx="{CX}" cy="{CY + 92}" r="44" fill="{c}"/><circle cx="{CX}" cy="{CY + 68}" r="9" fill="#f6f5fb"/>'
           f'<rect x="{CX - 10}" y="{CY + 132}" width="20" height="{L - 122}" rx="4" fill="{c}"/>'
           f'<path d="M{CX + 10} {CY + L - 50} h26 v14 h-12 v12 h14 v14 h-28 Z" fill="{c}"/></g>')
    rad = math.radians(a)
    bx, by = CX + math.sin(rad) * 100, CY + math.cos(rad) * 100
    ex, ey = CX + math.sin(rad) * (L + 30), CY + math.cos(rad) * (L + 30)
    lbl += f'<div class="lt" style="left:{bx:.0f}px;top:{by:.0f}px">{letter}</div>'
    lbl += f'<div class="kd" style="left:{ex:.0f}px;top:{ey:.0f}px"><b style="color:{c}">{name}</b>{desc}</div>'
P(
    "four-keys-on-one-ring",
    "What does MACH stand for",
    "Four keys, one ring",
    "Microservices, API-first, cloud-native and headless each unlock something different, and they work best together.",
    svg(ks) + lbl,
    css="""
.lt{position:absolute;transform:translate(-50%,-50%);font-size:30px;font-weight:800;color:#fff}
.kd{position:absolute;transform:translateX(-50%);width:230px;text-align:center;font-size:16px;color:var(--body)}.kd b{display:block;font-size:22px}
""",
)

# ---------------------------------------------------------------- 2 the switchboard
F = 500
svcs = [("Product data", "item details"), ("Inventory", "available stock"), ("Customer rules", "Apex account terms"), ("Contract pricing", "Apex rate for 500+")]
board = '<rect x="840" y="30" width="500" height="430" rx="16" fill="#a5814d"/><rect x="860" y="50" width="460" height="390" rx="8" fill="#5b3d12"/>'
cables = ""
for i, _ in enumerate(svcs):
    y = 100 + i * 90
    board += f'<circle cx="900" cy="{y}" r="16" fill="#2c2350" stroke="#e0b97a" stroke-width="4"/>'
    cables += f'<path d="M380 290 C 600 290, 660 {y}, 884 {y}" fill="none" stroke="{["#2f6fe0", GREEN, "#e8833a", "#c847e9"][i]}" stroke-width="7"/>'
P(
    "the-commerce-switchboard",
    "How MACH works in B2B commerce",
    "One price request, four services answer",
    "When a buyer asks for a price, the storefront calls product, stock, customer and pricing services and assembles the answer.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + board + cables
        + '<rect x="120" y="230" width="260" height="170" rx="12" fill="#3b3466"/><rect x="132" y="242" width="236" height="146" rx="6" fill="#f3f1fd"/><rect x="232" y="400" width="36" height="40" fill="#5a5287"/><rect x="190" y="440" width="120" height="12" rx="4" fill="#5a5287"/>'
        + '<circle cx="380" cy="290" r="12" fill="#2c2350"/>')
    + '<div class="rq"><span>Storefront</span>500 × M8 hex bolt<br>for Apex Infra?</div>'
    + "".join(f'<div class="sv" style="top:{86 + i * 90}px"><b>{n}</b>{d}</div>' for i, (n, d) in enumerate(svcs))
    + '<div class="bubble" style="left:110px;top:50px;width:300px">₹1,090 a box · 620 in stock · net 60 terms</div>',
    css=BUB + """
.rq{position:absolute;left:146px;top:262px;width:210px;font-size:19px;font-weight:700;color:var(--ink);line-height:1.35}.rq span{display:block;font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin-bottom:4px}
.sv{position:absolute;left:930px;width:380px;font-size:15px;color:#f1dcb8}.sv b{display:block;font-size:21px;color:#fff}
""",
)


# ---------------------------------------------------------------- 3 robots: scale everything vs scale the busy part
def robot(x, base, s, c, op=1.0):
    return (f'<g opacity="{op}" transform="translate({x} {base}) scale({s})">'
            f'<rect x="-40" y="-60" width="22" height="60" rx="6" fill="#3b3466"/><rect x="18" y="-60" width="22" height="60" rx="6" fill="#3b3466"/>'
            f'<rect x="-56" y="-170" width="112" height="116" rx="16" fill="{c}"/><rect x="-40" y="-246" width="80" height="66" rx="14" fill="{c}"/>'
            f'<circle cx="-16" cy="-214" r="8" fill="#fff"/><circle cx="16" cy="-214" r="8" fill="#fff"/><line x1="0" y1="-246" x2="0" y2="-272" stroke="{c}" stroke-width="5"/><circle cx="0" cy="-276" r="7" fill="{c}"/>'
            f'<rect x="-78" y="-160" width="18" height="80" rx="8" fill="{c}"/><rect x="60" y="-160" width="18" height="80" rx="8" fill="{c}"/></g>')


F = 480
small = [(790, "Catalog", "#2f6fe0"), (910, "Pricing", GREEN), (1090, "Orders ×3", "#e8833a"), (1270, "Customers", "#c847e9")]
P(
    "scale-the-busy-part",
    "MACH vs monolithic architecture",
    "Monoliths scale it all. MACH scales the busy part.",
    "At peak, a monolith copies the whole application. With MACH, only the service under load gets more capacity.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/><line x1="712" y1="20" x2="712" y2="{F}" stroke="#d9d4ec" stroke-width="3" stroke-dasharray="8 8"/>'
        + robot(250, F, 1.4, "#9b97b5", .35) + robot(560, F, 1.4, "#9b97b5", .35) + robot(405, F, 1.4, "#9b97b5")
        + robot(1140, F, 0.7, "#e8833a", .45) + robot(1040, F, 0.7, "#e8833a", .45)
        + "".join(robot(x, F, 0.7, c) for x, _, c in small))
    + '<div class="hd" style="left:376px">Monolith<span>three full copies for one busy feature</span></div>'
    + '<div class="hd" style="left:1030px">MACH<span>two extra order services, nothing else</span></div>'
    + "".join(f'<div class="rl" style="left:{x}px">{t}</div>' for x, t, _ in small)
    + '<div class="rl" style="left:405px">Whole platform</div>',
    css="""
.hd{position:absolute;top:10px;transform:translateX(-50%);width:440px;text-align:center;font-size:26px;font-weight:800;color:var(--ink)}.hd span{display:block;font-size:16px;font-weight:500;color:var(--mute)}
.rl{position:absolute;top:490px;transform:translateX(-50%);font-size:16px;font-weight:700;color:var(--ink);white-space:nowrap}
""",
)

# ---------------------------------------------------------------- 4 hermit crab
F = 480
crab = ('<path d="M470 400 Q 520 300 640 320 Q 760 300 800 400 Z" fill="#e8833a"/>'
        + "".join(f'<path d="M{x} 396 L{x + d} 460 L{x + d * 1.6:.0f} 480" fill="none" stroke="#e8833a" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>' for x, d in ((520, -30), (580, -14), (700, 14), (760, 30)))
        + '<path d="M760 340 Q 840 280 880 300" fill="none" stroke="#e8833a" stroke-width="14" stroke-linecap="round"/><path d="M870 270 q 50 -10 60 30 q -10 30 -50 26 q 20 -20 -10 -56 Z" fill="#e8833a"/>'
        + '<path d="M690 320 L700 250 M730 322 L744 254" stroke="#e8833a" stroke-width="6"/><circle cx="700" cy="244" r="12" fill="#2c2350"/><circle cx="744" cy="248" r="12" fill="#2c2350"/>')
shell = ('<circle cx="420" cy="380" r="100" fill="#d9c3e8"/><path d="M420 380 m -10 0 a 10 10 0 1 1 20 0 a 30 30 0 1 1 -50 -10 a 60 60 0 1 1 110 30" fill="none" stroke="#a58bc4" stroke-width="6"/>'
         '<path d="M486 300 L470 330 L490 350 L476 380" fill="none" stroke="#5b3d12" stroke-width="4"/>')
new_shell = "".join(f'<rect x="{1020 + c * 92}" y="{F - 92 - r * 92}" width="86" height="86" rx="18" fill="{col}"/>' for r, c, col in ((0, 0, "#2f6fe0"), (0, 1, GREEN), (0, 2, "#c847e9"), (1, 0, "#e8833a"), (1, 1, "#3a7cc0"), (2, 0, "#6d5df6")))
P(
    "outgrowing-the-shell",
    "When to consider MACH architecture",
    "When the business outgrows the platform's shell",
    "MACH makes sense once growth, integrations or tech debt start to pinch. If the current platform still fits, it can wait.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + shell + crab + new_shell)
    + "".join(f'<div class="sg" style="left:{x}px;top:{y}px">{t}</div>' for x, y, t in ((60, 70, "Integrations take months"), (60, 160, "Releases wait for big deploys"), (520, 110, "Tech debt slows every change"), (60, 250, "New business models don’t fit")))
    + '<div class="nw">Room to grow<span>add a service when you need it</span></div>',
    css="""
.sg{position:absolute;padding:8px 14px;background:#fff;border:2px solid #f08a8a;border-radius:10px;font-size:18px;font-weight:700;color:#b4373a;box-shadow:0 6px 14px rgba(27,19,64,.08)}
.nw{position:absolute;left:1020px;top:150px;width:300px;font-size:24px;font-weight:800;color:var(--acc)}.nw span{display:block;font-size:16px;font-weight:500;color:var(--body)}
""",
)
