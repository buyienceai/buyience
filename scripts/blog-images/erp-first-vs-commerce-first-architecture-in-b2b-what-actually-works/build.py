"""Infographics for 'ERP-first vs commerce-first architecture in B2B: what actually works'.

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


# ---------------------------------------------------------------- 0 hero: tug-of-war over the workflows crate
G = 470
crate = (
    f'<rect x="562" y="250" width="300" height="{G - 250}" rx="8" fill="#f1dcb8" stroke="#c99a5b" stroke-width="4"/>'
    + "".join(f'<line x1="566" y1="{y}" x2="858" y2="{y}" stroke="#d8b27c" stroke-width="3"/>' for y in (305, 360, 415))
    + f'<path d="M712 250 L698 286 L724 318 L696 352 L722 384 L700 420 L714 {G}" fill="none" stroke="#9c6b2c" stroke-width="5" stroke-linejoin="round"/>'
)
team = ""
for x in (150, 290):
    team += person(x, G, shirt=BLUE, arms="forward", lean=-14, s=1.3)
for x in (1274, 1134):
    team += person(x, G, shirt=ORANGE, arms="forward", flip=True, lean=14, s=1.3)
rope = ('<path d="M110 334 L562 346" stroke="#a5814d" stroke-width="9" stroke-linecap="round"/>'
        '<path d="M862 346 L1314 334" stroke="#a5814d" stroke-width="9" stroke-linecap="round"/>')
dust = "".join(f'<path d="M{x} {G - 4} q 10 -14 22 -6" fill="none" stroke="#cfc8e6" stroke-width="3" stroke-linecap="round"/>' for x in (92, 232, 1296, 1156))
P(
    "tug-of-war-over-workflows",
    "ERP-first vs commerce-first architecture",
    "Both sides pull, and the workflows tear",
    "ERP-first and commerce-first fail the same way: one system tries to own work it wasn't built for.",
    svg(f'<line x1="40" y1="{G}" x2="1384" y2="{G}" stroke="#d9d4ec" stroke-width="4"/>{rope}{crate}{team}{dust}')
    + f"""
<div class="crl">Workflows<span>Pricing logic</span><span>Quote approvals</span><span>Reordering</span></div>
<div class="tm" style="left:110px;color:{BLUE}">ERP-first<em>“ERP should own it”</em></div>
<div class="tm" style="right:110px;text-align:right;color:{ORANGE}">Commerce-first<em>“The storefront should own it”</em></div>
""",
    css="""
.crl{position:absolute;left:562px;top:110px;width:300px;text-align:center;font-size:22px;font-weight:800;color:var(--ink)}
.crl span{display:block;font-size:15px;font-weight:600;color:var(--body);margin-top:4px}
.tm{position:absolute;top:40px;font-size:22px;font-weight:800}.tm em{display:block;font-style:normal;font-size:16px;font-weight:500;color:var(--body);margin-top:4px}
""",
)

# ---------------------------------------------------------------- 1 Swiss army knife: one system, every blade
L = 250
blades, labels = "", ""
groups = [((548, 360), [(-168, "Inventory", True), (-138, "Orders", True), (-110, "Financial records", True)]),
          ((876, 360), [(-70, "Pricing rules", False), (-42, "Storefront UI", False), (-12, "Approvals", False)])]
for (px, py), bl in groups:
    for ang, t, ok in bl:
        blades += (f'<g transform="translate({px} {py}) rotate({ang})">'
                   f'<path d="M0 -16 L{L - 40} -16 Q{L} -16 {L} 0 Q{L - 10} 16 {L - 40} 16 L0 16 Z" fill="#e6e3f0" stroke="#aaa5c2" stroke-width="3"/>'
                   f'<line x1="30" y1="-4" x2="{L - 50}" y2="-4" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>')
        r = math.radians(ang)
        tx, ty = px + (L + 26) * math.cos(r), py + (L + 26) * math.sin(r)
        col = "var(--green)" if ok else "var(--red)"
        ic = icon("check", 16, col, 3) if ok else icon("x", 16, col, 3)
        anchor = "translate(-100%,-50%)" if math.cos(r) < -0.3 else ("translate(0,-50%)" if math.cos(r) > 0.3 else "translate(-50%,-100%)")
        labels += f'<div class="tag" style="left:{tx:.0f}px;top:{ty:.0f}px;transform:{anchor}">{ic}{t}</div>'
body = ('<rect x="510" y="326" width="404" height="70" rx="35" fill="#3b3466"/>'
        '<circle cx="548" cy="360" r="9" fill="#8f89b0"/><circle cx="876" cy="360" r="9" fill="#8f89b0"/>')
P(
    "one-tool-every-blade",
    "The real issue",
    "One system can't be every tool",
    "ERP wasn't built for customer-facing workflows. Ecommerce wasn't built for operational complexity.",
    svg(blades + body)
    + labels
    + f"""
<div class="kn">One system</div>
<div class="cap" style="top:438px">{icon("check", 18, "var(--green)", 3)} built for it<span style="width:28px"></span>{icon("x", 18, "var(--red)", 3)} forced into it</div>
""",
    css=".kn{position:absolute;left:510px;top:326px;width:404px;height:70px;display:flex;align-items:center;justify-content:center;color:#fff;font-size:22px;font-weight:800}"
    ".cap{display:flex;justify-content:center;align-items:center;gap:8px}",
)

# ---------------------------------------------------------------- 2 ERP-first: drive-through with one window
road_y = 400
cars = ""
reqs = ["Mobile app", "Reorder", "Quote", "Stock lookup", "Price check"]
for i, t in enumerate(reqs):
    x = 60 + i * 192
    col = ["#c9c2e0", "#b39bf7", "#8fb3f0", "#f0b27a", BLUE][i]
    cars += (f'<path d="M{x + 30} {road_y - 22} L{x + 52} {road_y - 58} H{x + 122} L{x + 146} {road_y - 22} Z" fill="{col}" opacity=".75"/>'
             f'<rect x="{x}" y="{road_y - 24}" width="172" height="46" rx="14" fill="{col}"/>'
             f'<circle cx="{x + 38}" cy="{road_y + 24}" r="15" fill="#3b3466"/><circle cx="{x + 134}" cy="{road_y + 24}" r="15" fill="#3b3466"/>'
             f'<rect x="{x + 21}" y="{road_y - 92}" width="130" height="32" rx="6" fill="#fff" stroke="#d6d2e6" stroke-width="2"/>')
booth = (f'<rect x="1070" y="110" width="290" height="{road_y + 40 - 110}" rx="10" fill="#fff" stroke="#d6d2e6" stroke-width="4"/>'
         '<rect x="1050" y="88" width="330" height="40" rx="8" fill="#3b3466"/>'
         f'<rect x="1070" y="220" width="70" height="110" rx="6" fill="#dcecf8" stroke="#9cc3e6" stroke-width="3"/>')
P(
    "one-window-drive-through",
    "Why ERP-first breaks at scale",
    "Every request queues at one ERP window",
    "When ERP owns pricing and logic, every page load and price check waits on ERP's response time.",
    svg(f'<rect x="0" y="{road_y + 8}" width="1424" height="{520 - road_y - 8}" fill="#ece9f5"/>'
        + "".join(f'<rect x="{x}" y="{road_y + 54}" width="60" height="6" rx="3" fill="#fff"/>' for x in range(20, 1040, 120))
        + cars + booth)
    + "".join(f'<div class="rf" style="left:{60 + i * 192 + 88}px;top:{road_y - 85}px">{t}</div>' for i, t in enumerate(reqs))
    + f"""
<div class="bs">ERP</div>
<div class="tk">{icon("clock", 18, "var(--amber)")}<span>Now serving<b>Price check · 8 s</b></span></div>
<div class="bn">Also running: month-end close, stock sync, invoices</div>
""",
    css="""
.rf{position:absolute;transform:translateX(-50%);font-size:15px;font-weight:700;color:var(--ink);white-space:nowrap}
.bs{position:absolute;left:1050px;top:88px;width:330px;height:40px;display:flex;align-items:center;justify-content:center;color:#fff;font-size:22px;font-weight:800;letter-spacing:.08em}
.tk{position:absolute;left:1160px;top:200px;display:flex;gap:8px;align-items:flex-start;font-size:15px;color:var(--body)}.tk b{display:block;font-size:18px;color:var(--ink)}
.bn{position:absolute;left:1160px;top:262px;width:180px;font-size:14px;color:var(--mute);line-height:1.4}
""",
)

# ---------------------------------------------------------------- 3 commerce-first: the shop runs the back office
F = 460
boxes = [("Pricing code", 0, 0), ("Approval code", 6, -2), ("Customer rules", -8, 2), ("Copy of ERP prices", 10, -3), ("Product logic", -4, 4)]
bx = ""
by = F
for t, dx, rot in boxes:
    w, h = 230, 56
    x = 860 + dx
    by -= h
    bx += (f'<g transform="rotate({rot} {x + w / 2} {by + h})"><rect x="{x}" y="{by}" width="{w}" height="{h}" rx="4" fill="#f1dcb8" stroke="#c99a5b" stroke-width="3"/>'
           f'<text x="{x + w / 2}" y="{by + 35}" text-anchor="middle" font-family="Inter" font-size="17" font-weight="700" fill="#5b3d12">{t}</text></g>')
shelf = "".join(f'<rect x="{x}" y="{y}" width="46" height="40" rx="5" fill="{c}"/>' for x, y, c in
                ((290, 244, "#b39bf7"), (346, 244, "#8fb3f0"), (402, 244, "#f0b27a"), (458, 244, "#9fdcc6"),
                 (290, 324, "#f0b27a"), (346, 324, "#b39bf7"), (402, 324, "#9fdcc6"), (458, 324, "#8fb3f0")))
shop = (
    f'<rect x="230" y="110" width="960" height="{F - 110}" fill="#fff" stroke="#d6d2e6" stroke-width="4"/>'
    + "".join(f'<path d="M{230 + i * 80} 70 h80 v40 q-40 22 -80 0z" fill="{ORANGE if i % 2 == 0 else "#fff"}" stroke="{ORANGE}" stroke-width="3"/>' for i in range(12))
    + '<rect x="270" y="190" width="300" height="220" rx="6" fill="#f3f1fd" stroke="#c9c2e0" stroke-width="3"/>'
    + '<line x1="282" y1="286" x2="558" y2="286" stroke="#c9c2e0" stroke-width="4"/><line x1="282" y1="366" x2="558" y2="366" stroke="#c9c2e0" stroke-width="4"/>'
    + shelf
    + f'<rect x="620" y="230" width="120" height="{F - 230}" rx="4" fill="#efeaff" stroke="#c9c2e0" stroke-width="3"/><circle cx="722" cy="350" r="6" fill="#8f89b0"/>'
    + f'<line x1="800" y1="110" x2="800" y2="{F}" stroke="#d6d2e6" stroke-width="4" stroke-dasharray="10 8"/>'
    + f'<line x1="120" y1="{F}" x2="1304" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>'
)
P(
    "the-shop-that-runs-the-back-office",
    "Why commerce-first also fails",
    "The storefront ends up running the back office",
    "Pricing, approvals and rules get hardcoded into ecommerce, and its copy of the data drifts from ERP.",
    svg(shop + bx + '<path d="M1104 262 L1206 214" stroke="#e5484d" stroke-width="2" stroke-dasharray="5 4"/><circle cx="1104" cy="262" r="5" fill="#e5484d"/>' + person(1136, F, shirt="#3b3466", arms="push", flip=True, lean=-6))
    + f"""
<div class="sg">Commerce platform</div>
<div class="lb" style="left:270px">Storefront</div>
<div class="lb" style="left:860px">Back room</div>
<div class="nt">{icon("triangle-alert", 16, "var(--red)")} ERP says tier B is 10%. This copy says 8%.</div>
""",
    css="""
.sg{position:absolute;left:230px;top:20px;width:960px;text-align:center;font-size:24px;font-weight:800;color:var(--ink)}
.lb{position:absolute;top:128px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}
.nt{position:absolute;left:1212px;top:200px;width:200px;display:flex;gap:8px;align-items:flex-start;font-size:15px;font-weight:600;color:var(--red);line-height:1.35}.nt svg{flex:none;margin-top:2px}
""",
)

# ---------------------------------------------------------------- 4 parcels with no door to go to
F = 450
door = ""
for x, col in ((300, BLUE), (904, ORANGE)):
    door += (f'<rect x="{x}" y="110" width="220" height="{F - 110}" rx="6" fill="{col}" opacity=".16"/>'
             f'<rect x="{x}" y="110" width="220" height="{F - 110}" rx="6" fill="none" stroke="{col}" stroke-width="4"/>'
             f'<circle cx="{x + 190}" cy="{F - 150}" r="8" fill="{col}"/>'
             f'<rect x="{x + 30}" y="180" width="160" height="92" rx="4" fill="#fffbe8" stroke="#e8d89a" stroke-width="2" transform="rotate({-3 if x < 700 else 3} {x + 110} 226)"/>'
             f'<rect x="{x + 90}" y="172" width="40" height="14" rx="2" fill="#e9e4c8" opacity=".9" transform="rotate({-3 if x < 700 else 3} {x + 110} 226)"/>')
parcels = ""
stack = [("Customer rules", 280, 64), ("Reordering", 250, 62), ("Quote approvals", 230, 60), ("Pricing logic", 200, 58)]
py = F
for t, w, h in stack:
    x = 712 - w / 2
    py -= h
    parcels += (f'<rect x="{x}" y="{py}" width="{w}" height="{h}" rx="4" fill="#f1dcb8" stroke="#c99a5b" stroke-width="3"/>'
                f'<line x1="712" y1="{py}" x2="712" y2="{py + h}" stroke="#d8b27c" stroke-width="10" opacity=".7"/>'
                f'<rect x="{712 - 80}" y="{py + h / 2 - 15}" width="160" height="30" rx="4" fill="#fff"/>'
                f'<text x="712" y="{py + h / 2 + 6}" text-anchor="middle" font-family="Inter" font-size="16" font-weight="700" fill="var(--ink)">{t}</text>')
P(
    "parcels-with-no-door",
    "The core problem",
    "So where do the workflows go?",
    "ERP can't run dynamic workflows, and ecommerce shouldn't own operational logic.",
    svg(f'<rect x="200" y="40" width="1024" height="{F - 40}" fill="#f6f4fc"/>'
        f'<rect x="160" y="{F}" width="1104" height="18" rx="4" fill="#e3dff0"/>' + door + parcels
)
    + f"""
<div class="dl" style="left:300px;color:{BLUE}">ERP</div>
<div class="dl" style="left:904px;color:{ORANGE}">Ecommerce</div>
<div class="dn" style="left:330px;transform:rotate(-3deg)">Not built for dynamic workflows</div>
<div class="dn" style="left:934px;transform:rotate(3deg)">Shouldn't own operational logic</div>
<div class="dt" style="left:712px;top:{py - 44}px;transform:translateX(-50%)">{icon("circle-help", 18, PURPLE)} Deliver to: ?</div>
""",
    css="""
.dl{position:absolute;top:70px;width:220px;text-align:center;font-size:22px;font-weight:800}
.dn{position:absolute;top:196px;width:160px;height:64px;display:flex;align-items:center;justify-content:center;text-align:center;font-family:'Caveat','Comic Sans MS',cursive;font-size:19px;font-weight:600;color:#5b4a12;line-height:1.2}
.dt{position:absolute;display:flex;gap:6px;align-items:center;font-size:17px;font-weight:700;color:var(--ink);white-space:nowrap}
""",
)

# ---------------------------------------------------------------- 5 three-legged stool
F = 420
big = (
    f'<path d="M640 168 L596 {F}" stroke="{BLUE}" stroke-width="30" stroke-linecap="round"/>'
    f'<path d="M1080 168 L1124 {F}" stroke="{ORANGE}" stroke-width="30" stroke-linecap="round"/>'
    f'<path d="M860 178 L860 {F}" stroke="{PURPLE}" stroke-width="30" stroke-linecap="round"/>'
    '<path d="M560 140 v26 a300 40 0 0 0 600 0 v-26" fill="#c99a5b"/>'
    '<ellipse cx="860" cy="140" rx="300" ry="40" fill="#f1dcb8" stroke="#c99a5b" stroke-width="4"/>'
)
small = (
    f'<g transform="rotate(-66 360 {F + 3})">'
    f'<path d="M360 {F + 3} L360 {F - 207}" stroke="#a5a0bf" stroke-width="26" stroke-linecap="round"/>'
    f'<path d="M240 {F - 225} v20 a120 22 0 0 0 240 0 v-20" fill="#a99f8c"/>'
    f'<ellipse cx="360" cy="{F - 225}" rx="120" ry="22" fill="#e6dccb" stroke="#a99f8c" stroke-width="4"/></g>'
    + "".join(f'<path d="M{x} {y} q 12 -6 18 4" fill="none" stroke="#cfc8e6" stroke-width="3" stroke-linecap="round"/>' for x, y in ((200, 240), (232, 214), (268, 196)))
)
P(
    "three-legs-hold-the-weight",
    "What actually works",
    "Three legs hold the weight. One can't.",
    "A distributed architecture gives each system one job, so no single system becomes the bottleneck.",
    svg(f'<line x1="40" y1="{F + 16}" x2="1384" y2="{F + 16}" stroke="#d9d4ec" stroke-width="4"/>' + small + big)
    + f"""
<div class="seat">Your B2B operations</div>
<div class="lg" style="left:596px;color:{BLUE}">ERP<span>Master data, inventory, orders, financials</span></div>
<div class="lg" style="left:860px;color:{PURPLE}">Workflow layer<span>Pricing, approvals, reordering, rules</span></div>
<div class="lg" style="left:1124px;color:{ORANGE}">Ecommerce<span>Buyer experience and order capture</span></div>
<div class="lg" style="left:250px;color:var(--mute)">One system owns it all<span>tips over the moment it's loaded</span></div>
""",
    css="""
.seat{position:absolute;left:560px;top:120px;width:600px;text-align:center;font-size:20px;font-weight:800;color:#5b3d12}
.lg{position:absolute;top:448px;width:250px;transform:translateX(-50%);text-align:center;font-size:19px;font-weight:800}
.lg span{display:block;font-size:14px;font-weight:500;color:var(--body);margin-top:3px}
""",
)

# ---------------------------------------------------------------- 6 dashboard warning lights
def dial(cx, cy, ang, label):
    ticks = ""
    for i in range(11):
        a = math.radians(150 + i * 24)
        c = "#e5484d" if i >= 8 else "#8f89b0"
        ticks += f'<line x1="{cx + 118 * math.cos(a):.1f}" y1="{cy + 118 * math.sin(a):.1f}" x2="{cx + 136 * math.cos(a):.1f}" y2="{cy + 136 * math.sin(a):.1f}" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
    a = math.radians(ang)
    arc = f'<path d="M{cx + 150 * math.cos(math.radians(342)):.1f} {cy + 150 * math.sin(math.radians(342)):.1f} A150 150 0 0 1 {cx + 150 * math.cos(math.radians(30)):.1f} {cy + 150 * math.sin(math.radians(30)):.1f}" fill="none" stroke="#e5484d" stroke-width="6" opacity=".6"/>'
    return (f'<circle cx="{cx}" cy="{cy}" r="160" fill="#25204a" stroke="#4a4373" stroke-width="6"/>{arc}{ticks}'
            f'<line x1="{cx}" y1="{cy}" x2="{cx + 112 * math.cos(a):.1f}" y2="{cy + 112 * math.sin(a):.1f}" stroke="#ff8a5c" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="14" fill="#4a4373"/>'
            f'<text x="{cx}" y="{cy + 70}" text-anchor="middle" font-family="Inter" font-size="18" font-weight="700" fill="#cfc9ee">{label}</text>')


lamps = [("gauge", "ERP slows the storefront"), ("code", "Logic lives in ecommerce"), ("tag", "Prices differ by system"),
         ("unplug", "Integrations keep failing"), ("users", "Scaling needs more developers")]
lamp_html = ""
for i, (ic, t) in enumerate(lamps):
    row, col = (0, i) if i < 3 else (1, i - 3)
    x = 572 + col * 140 if row == 0 else 642 + col * 140
    y = 120 if row == 0 else 290
    c = "#ffb547" if i % 2 == 0 else "#ff6b6b"
    lamp_html += f'<div class="lp" style="left:{x}px;top:{y}px"><i style="color:{c};box-shadow:0 0 26px {c}88">{icon(ic, 30, c, 2.2)}</i><span>{t}</span></div>'
P(
    "five-warning-lights",
    "When to rethink your architecture",
    "Five warning lights it's time to rethink",
    "If more than one of these is lit, the architecture, not the team, is slowing you down.",
    svg('<rect x="92" y="20" width="1240" height="470" rx="70" fill="#1b1638"/>'
        '<rect x="112" y="40" width="1200" height="430" rx="56" fill="none" stroke="#2f2959" stroke-width="3"/>'
        + dial(320, 270, 18, "ERP load") + dial(1104, 270, 24, "Dev hours"))
    + lamp_html,
    css="""
.lp{position:absolute;width:130px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px}
.lp i{width:64px;height:64px;border-radius:50%;background:#2a2450;display:flex;align-items:center;justify-content:center}
.lp span{font-size:14px;font-weight:600;color:#e4e0f7;line-height:1.3}
""",
)

# ---------------------------------------------------------------- 7 orrery: orbit the workflows, not a system
def orrery(cx, cy, sun, sun_col, planets):
    s = ""
    for rx, ry, a, name, col in planets:
        s += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#cfc8e6" stroke-width="2" stroke-dasharray="6 6"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="70" fill="{sun_col}" opacity=".18"/><circle cx="{cx}" cy="{cy}" r="56" fill="{sun_col}"/>'
    html = f'<div class="sun" style="left:{cx}px;top:{cy}px">{sun}</div>'
    for rx, ry, a, name, col in planets:
        r = math.radians(a)
        px, py = cx + rx * math.cos(r), cy + ry * math.sin(r)
        s += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="15" fill="{col}"/>'
        html += f'<div class="pl" style="left:{px:.0f}px;top:{py + 20:.0f}px">{name}</div>'
    return s, html


s1, h1 = orrery(370, 250, "ERP", BLUE, [(140, 72, 200, "Pricing", "#b39bf7"), (190, 100, -30, "Storefront", ORANGE), (260, 140, 120, "Approvals", "#b39bf7"), (260, 140, 22, "Mobile app", "#8fb3f0")])
s2, h2 = orrery(1054, 250, "Workflows", PURPLE, [(140, 72, 205, "ERP", BLUE), (200, 104, -25, "Ecommerce", ORANGE), (270, 140, 110, "CRM", "#9fdcc6"), (270, 140, 28, "Sales team", "#f0b27a")])
P(
    "orbit-the-workflows",
    "The bigger shift",
    "Stop orbiting a system. Orbit the workflows.",
    "The old model puts ERP or ecommerce at the centre. The new model puts workflows there and lets systems serve them.",
    svg(s1 + s2 + '<line x1="712" y1="60" x2="712" y2="460" stroke="#e3dff0" stroke-width="3"/>')
    + h1 + h2
    + f"""
<div class="om" style="left:370px">Old: system-centric</div>
<div class="om" style="left:1054px;color:{PURPLE}">New: workflow-centric</div>
""",
    css="""
.sun{position:absolute;transform:translate(-50%,-50%);color:#fff;font-size:16px;font-weight:800;white-space:nowrap}
.pl{position:absolute;transform:translateX(-50%);font-size:15px;font-weight:600;color:var(--ink);white-space:nowrap}
.om{position:absolute;top:440px;transform:translateX(-50%);font-size:20px;font-weight:800;color:var(--mute);white-space:nowrap}
""",
)
