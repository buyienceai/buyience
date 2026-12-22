"""Infographics for 'How MACH architecture enables modern B2B commerce'.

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


def arms_up(x, y, s=1.0, shirt=PURPLE):
    return f'<path d="M{x - 18 * s} {y - 108 * s} L{x - 50 * s} {y - 160 * s} M{x + 18 * s} {y - 108 * s} L{x + 52 * s} {y - 150 * s}" stroke="{shirt}" stroke-width="{11 * s}" stroke-linecap="round"/>'


# ---------------------------------------------------------------- 0 hero: the cracking monolith
F = 490
etched = ["Storefront", "Pricing logic", "Orders", "Approvals", "ERP integration", "Catalog"]
slab = ('<path d="M540 40 L880 26 L900 490 L520 490 Z" fill="#b7b2cc"/><path d="M880 26 L900 490 L930 490 L906 40 Z" fill="#8f89b0"/>'
        '<path d="M916 340 L874 326 L852 352 M874 326 L864 292 M852 352 L860 384" fill="none" stroke="#3b3466" stroke-width="4" stroke-linejoin="round"/>')
P(
    "the-cracking-monolith",
    "MACH architecture for modern B2B commerce",
    "B2B commerce has outgrown the monolith",
    "When storefront, pricing, orders and integrations share one codebase, every new channel or rule cracks something else.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + slab
        + person(1010, F, shirt=ORANGE, arms="forward", flip=True, s=1.35)
        + '<rect x="905" y="349" width="52" height="22" rx="6" fill="#3b3466"/><rect x="893" y="355" width="16" height="10" fill="#8f89b0"/>'
        + person(330, F, shirt=PURPLE, s=1.35)
        + '<rect x="130" y="380" width="96" height="110" rx="6" fill="#fff" stroke="#d6d2e6" stroke-width="3"/><rect x="130" y="380" width="96" height="26" rx="6" fill="#e5484d"/>')
    + "".join(f'<div class="et" style="top:{80 + i * 62}px">{t}</div>' for i, t in enumerate(etched))
    + '<div class="bubble" style="left:1050px;top:170px">“Just adding a<br>mobile channel…”</div>'
    + '<div class="bubble" style="left:130px;top:170px">“Can we add contract<br>pricing for Apex?”</div>'
    + '<div class="cal"><span>Next release</span><b>Q3</b></div>',
    css=BUB + """
.et{position:absolute;left:560px;width:320px;text-align:center;font-size:22px;font-weight:800;color:#6b6890;text-shadow:0 1px 0 rgba(255,255,255,.5),0 -1px 0 rgba(0,0,0,.15);letter-spacing:.02em}
.cal{position:absolute;left:130px;top:384px;width:96px;text-align:center;font-size:12px;font-weight:700;color:#fff}.cal b{display:block;margin-top:22px;font-size:34px;color:var(--ink)}
""",
)

# ---------------------------------------------------------------- 1 a shelf of four tools
SH = 380
drawers = "".join(f'<rect x="110" y="{100 + i * 70}" width="270" height="64" rx="6" fill="#f1dcb8" stroke="#c99a5b" stroke-width="3"/><rect x="290" y="{128 + i * 70}" width="50" height="9" rx="4" fill="#a5814d"/>' for i in range(4))
board = '<rect x="450" y="90" width="320" height="284" rx="8" fill="#2e3b33" stroke="#a5814d" stroke-width="8"/>'
balloon = ('<path d="M940 372 C 920 330, 970 310, 950 262" fill="none" stroke="#8f89b0" stroke-width="2"/>'
           '<ellipse cx="950" cy="176" rx="72" ry="84" fill="#b39bf7"/><path d="M942 262 L958 262 L950 248 Z" fill="#8662f2"/>'
           '<ellipse cx="950" cy="176" rx="110" ry="124" fill="none" stroke="#b39bf7" stroke-width="3" stroke-dasharray="8 8"/>'
           '<rect x="926" y="364" width="32" height="16" rx="3" fill="#8f89b0"/>')
frames = ('<rect x="1100" y="150" width="200" height="226" rx="14" fill="#3b3466"/><rect x="1112" y="162" width="176" height="202" rx="6" fill="#f3f1fd"/>'
          '<rect x="1310" y="226" width="64" height="150" rx="12" fill="#3b3466"/><rect x="1317" y="238" width="50" height="124" rx="5" fill="#f3f1fd"/>')
tools = [(245, "Microservices", "pricing, orders and stock change on their own"), (610, "API-first", "every capability callable, not just clickable"),
         (950, "Cloud-native", "scales with demand, no hardware to plan"), (1237, "Headless", "same commerce, any screen")]
P(
    "a-shelf-of-four-tools",
    "What MACH really means",
    "Four tools, each solving a real B2B problem",
    "Microservices, API-first, cloud-native and headless matter because of what they let a B2B team change, not as buzzwords.",
    svg(drawers + board + balloon + frames
        + f'<rect x="70" y="{SH}" width="1320" height="20" rx="4" fill="#a5814d"/>'
        + "".join(f'<path d="M{x} {SH + 20} V{SH + 50} H{x + 40}" fill="none" stroke="#8a6a3c" stroke-width="8"/>' for x in (110, 1330)))
    + "".join(f'<div class="dl" style="top:{120 + i * 70}px">{t}</div>' for i, t in enumerate(["Pricing", "Orders", "Inventory", "Customers"]))
    + '<div class="chalk">GET /prices<br>POST /quotes<br>POST /orders<br>GET /stock</div>'
    + '<div class="scr" style="left:1112px;top:226px;width:176px">M8 hex bolt<b>₹1,182</b></div><div class="scr" style="left:1317px;top:280px;width:50px"><b style="font-size:12px">₹1,182</b></div>'
    + "".join(f'<div class="tl" style="left:{x}px"><b>{t}</b>{d}</div>' for x, t, d in tools),
    css="""
.dl{position:absolute;left:128px;width:150px;font-size:19px;font-weight:700;color:#5b3d12}
.chalk{position:absolute;left:490px;top:128px;font-family:'JetBrains Mono';font-size:25px;line-height:1.9;color:#eef7ee}
.scr{position:absolute;text-align:center;font-size:15px;font-weight:600;color:var(--mute)}.scr b{display:block;font-family:'JetBrains Mono';font-size:30px;color:var(--ink)}
.tl{position:absolute;top:416px;transform:translateX(-50%);width:270px;text-align:center;font-size:15px;color:var(--body)}.tl b{display:block;font-size:20px;color:var(--ink);margin-bottom:2px}
""",
)

# ---------------------------------------------------------------- 2 the ERP translator
F = 500
P(
    "a-translator-for-the-erp",
    "Complex ERP integration",
    "Give the ERP its own translator",
    "In MACH, the ERP adapter is one small service with one job: translate. When the ERP changes, only the translator changes.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>'
        + person(240, F, shirt=BLUE, s=1.7) + person(1184, F, shirt=ORANGE, s=1.7, flip=True) + person(712, F, shirt=PURPLE, s=1.7)
        + '<path d="M674 258 a 38 38 0 0 1 76 0" fill="none" stroke="#3b3466" stroke-width="7"/><rect x="668" y="250" width="14" height="28" rx="5" fill="#3b3466"/><rect x="742" y="250" width="14" height="28" rx="5" fill="#3b3466"/>'
        + '<path d="M370 120 H540 M540 120 l-14 -10 M540 120 l-14 10 M370 150 H540 M370 150 l14 -10 M370 150 l14 10" stroke="#8f89b0" stroke-width="3" fill="none"/>'
        + '<path d="M1054 120 H884 M884 120 l14 -10 M884 120 l14 10 M1054 150 H884 M1054 150 l-14 -10 M1054 150 l-14 10" stroke="#8f89b0" stroke-width="3" fill="none"/>')
    + '<div class="bubble cd" style="left:100px;top:40px"><span>ERP says</span>MATNR 000123<br>KUNNR 4471<br>NETPR 1182.00</div>'
    + '<div class="bubble cd" style="left:1070px;top:40px"><span>Commerce says</span>M8 hex bolt<br>Delta Fab<br>₹1,182</div>'
    + '<div class="tr"><b>ERP adapter service</b>one job: translate both ways</div>',
    css=BUB + """
.cd{font-family:'JetBrains Mono';font-size:20px;line-height:1.5;width:254px}.cd span{display:block;font-family:Inter;font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin-bottom:4px}
.tr{position:absolute;left:552px;top:100px;width:320px;text-align:center;font-size:17px;color:var(--body)}.tr b{display:block;font-size:24px;color:var(--acc)}
""",
)

# ---------------------------------------------------------------- 3 one projector, four screens
lens = (420, 260)
screens = [(760, 10, 270, 160, "Self-service portal"), (1110, 10, 270, 160, "Sales quoting app"), (760, 270, 270, 160, "Procurement system"), (1110, 270, 270, 160, "Distributor storefront")]
beams = "".join(f'<path d="M{lens[0]} {lens[1] - 12} L{x} {y} L{x} {y + h} L{lens[0]} {lens[1] + 12} Z" fill="#b39bf7" opacity=".13"/>' for x, y, w, h, _ in screens)
scr = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#3b3466"/><rect x="{x + 9}" y="{y + 9}" width="{w - 18}" height="{h - 18}" rx="4" fill="#f3f1fd"/>' for x, y, w, h, _ in screens)
proj = ('<rect x="150" y="200" width="250" height="120" rx="16" fill="#3b3466"/><rect x="180" y="222" width="90" height="12" rx="6" fill="#5a5287"/><circle cx="410" cy="260" r="34" fill="#6d5df6"/><circle cx="410" cy="260" r="15" fill="#efeaff"/>'
        '<path d="M210 320 L180 490 M340 320 L370 490" stroke="#8f89b0" stroke-width="9" stroke-linecap="round"/>')
P(
    "one-projector-many-screens",
    "Multi-channel buyer experiences",
    "One commerce layer, every screen your buyers use",
    "Headless lets each channel get its own experience while every one of them runs on the same prices, rules and orders.",
    svg(beams + scr + proj)
    + "".join(f'<div class="sp" style="left:{x + w / 2:.0f}px;top:{y + h / 2:.0f}px">M8 hex bolt<b>₹1,182</b></div><div class="sl" style="left:{x + w / 2:.0f}px;top:{y + h + 12}px">{t}</div>' for x, y, w, h, t in screens)
    + '<div class="pl">Commerce layer<span>one set of prices, rules and orders</span></div>',
    css="""
.sp{position:absolute;transform:translate(-50%,-50%);text-align:center;font-size:16px;color:var(--mute);font-weight:600}.sp b{display:block;font-family:'JetBrains Mono';font-size:30px;color:var(--ink)}
.sl{position:absolute;transform:translateX(-50%);font-size:18px;font-weight:700;color:var(--ink);white-space:nowrap}
.pl{position:absolute;left:150px;top:120px;font-size:24px;font-weight:800;color:var(--acc)}.pl span{display:block;font-size:16px;font-weight:500;color:var(--body)}
""",
)

# ---------------------------------------------------------------- 4 ship in a bottle
bottle = ('<path d="M230 90 Q 230 50 280 50 L1040 50 Q 1090 50 1110 120 L1120 170 L1270 172 L1270 248 L1120 250 L1110 300 Q 1090 370 1040 370 L280 370 Q 230 370 230 330 Z" fill="#eaf4fb" stroke="#a9cfea" stroke-width="5"/>'
          '<rect x="1270" y="162" width="44" height="96" rx="6" fill="#c99a5b"/>'
          '<rect x="250" y="370" width="840" height="16" rx="6" fill="#a5814d"/><path d="M340 386 L300 490 M1000 386 L1040 490" stroke="#a5814d" stroke-width="12" stroke-linecap="round"/>')
ship = ('<path d="M340 300 H1000 L940 348 H400 Z" fill="#8a6a3c"/>'
        + "".join(f'<line x1="{m}" y1="300" x2="{m}" y2="{t}" stroke="#5b3d12" stroke-width="6"/><path d="M{m + 6} {t + 10} Q {m + 190} {(t + 290) / 2 + 5:.0f} {m + 6} 290 Z" fill="#fff" stroke="#d6d2e6" stroke-width="2"/>' for m, t in ((470, 110), (650, 90), (830, 120))))
P(
    "trapped-in-the-bottle",
    "Why monolithic platforms struggle",
    "Customisations trap you on an old version",
    "Every plugin, config table and special case grows inside the platform until nothing fits through the upgrade.",
    svg(bottle + ship)
    + "".join(f'<div class="sl" style="left:{x}px;top:{y}px">{t}</div>' for x, y, t in ((488, 186, "Plugins"), (668, 166, "Config<br>tables"), (848, 186, "Special<br>cases")))
    + '<div class="lb">Platform v4.2</div><div class="up">Upgrade to v6?<span>nothing fits back through the neck</span></div>',
    css="""
.sl{position:absolute;font-size:18px;font-weight:700;color:var(--ink);line-height:1.2}
.lb{position:absolute;left:280px;top:76px;font-family:'JetBrains Mono';font-size:20px;font-weight:700;color:#3a7cc0}
.up{position:absolute;left:1130px;top:300px;width:270px;font-size:21px;font-weight:800;color:var(--red)}.up span{display:block;font-size:16px;font-weight:500;color:var(--body)}
""",
)

# ---------------------------------------------------------------- 5 catalog inside the buyer's procurement system
rows = [("M8 hex bolt", "Box of 500", "₹1,182"), ("Nylon washer M8", "Box of 1,000", "₹310"), ("Anchor bolt M10", "Box of 100", "₹2,050")]
rh = "".join(f'<div class="rw"><span>{a}</span><em>{b}</em><b>{c}</b><i>Add to requisition</i></div>' for a, b, c in rows)
P(
    "commerce-inside-their-system",
    "Headless as the B2B experience layer",
    "Your catalog lives inside the buyer's system",
    "Headless APIs put your live catalog and prices inside the procurement tools buyers already use.",
    f"""
<div class="win"><div class="bar"><i></i><i></i><i></i><span>Apex Infra · Purchasing portal</span></div>
<div class="side"><b>Requisitions</b><span>Suppliers</span><span>Approvals</span><span>Invoices</span></div>
<div class="main"><div class="hd">New requisition · Site 4 maintenance</div>
<div class="sup">Supplier A · catalog PDF, last updated March</div>
<div class="emb"><div class="eh"><b>Your catalog</b><span>live prices for Apex Infra</span></div>{rh}</div>
<div class="sup">Supplier C · email for a quote</div></div></div>
""",
    css="""
.win{position:absolute;left:150px;top:0;width:1124px;height:510px;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 14px 30px rgba(27,19,64,.08);overflow:hidden}
.bar{display:flex;gap:7px;align-items:center;padding:12px 16px;background:#f3f1fd;border-bottom:1px solid var(--line)}.bar i{width:11px;height:11px;border-radius:50%;background:#d6d2e6}.bar span{margin-left:10px;font-size:15px;font-weight:600;color:var(--mute)}
.side{position:absolute;left:0;top:44px;bottom:0;width:200px;background:#faf9fe;border-right:1px solid var(--line);padding:20px;display:flex;flex-direction:column;gap:16px;font-size:16px;color:var(--mute)}.side b{color:var(--ink)}
.main{position:absolute;left:224px;top:64px;right:24px}
.hd{font-size:20px;font-weight:800;color:var(--ink);margin-bottom:14px}
.sup{padding:12px 16px;border:1px dashed #d6d2e6;border-radius:10px;font-size:16px;color:var(--faint);margin:10px 0}
.emb{border:2px solid #6d5df6;border-radius:12px;padding:12px 16px;background:#faf8ff;box-shadow:0 10px 24px rgba(109,93,246,.14)}
.eh{display:flex;gap:12px;align-items:baseline;margin-bottom:6px}.eh b{font-size:18px;color:var(--acc)}.eh span{font-size:14px;color:var(--green);font-weight:600}
.rw{display:grid;grid-template-columns:1.4fr 1fr .8fr 1fr;align-items:center;padding:10px 0;border-top:1px solid var(--line);font-size:17px;color:var(--ink)}
.rw em{font-style:normal;color:var(--mute);font-size:15px}.rw b{font-family:'JetBrains Mono'}.rw i{font-style:normal;justify-self:end;background:#6d5df6;color:#fff;font-size:13px;font-weight:700;padding:6px 10px;border-radius:8px}
""",
)

# ---------------------------------------------------------------- 6 the conductor
F = 500
sections = [(150, BLUE, "ERP", "inventory, fulfilment"), (410, "#12a27e", "PIM", "product data"), (1014, "#e8833a", "CMS", "content"), (1274, "#c847e9", "Payments", "cards, terms, invoices")]
mus = ""
for x, c, _, _ in sections:
    flip = x > 712
    sx = x - 62 if flip else x + 62
    mus += person(x, F, shirt=c, s=1.25, flip=flip)
    mus += f'<line x1="{sx}" y1="{F}" x2="{sx}" y2="{F - 120}" stroke="#8f89b0" stroke-width="5"/><path d="M{sx - 26} {F - 150} L{sx + 26} {F - 150} L{sx + 20} {F - 118} L{sx - 20} {F - 118} Z" fill="#fff" stroke="#d6d2e6" stroke-width="2"/>'
P(
    "the-conductor-layer",
    "Where Buyience fits in a MACH stack",
    "Buyience conducts. Specialist systems play their part.",
    "Buyience doesn't replace your ERP, PIM, CMS or payments. It orchestrates the B2B commerce logic between them.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + mus
        + f'<rect x="622" y="{F - 56}" width="180" height="56" rx="6" fill="#3b3466"/>'
        + person(712, F - 56, shirt=PURPLE, s=1.4) + arms_up(712, F - 56, 1.4) + '<line x1="785" y1="234" x2="836" y2="176" stroke="#3b3466" stroke-width="4" stroke-linecap="round"/>')
    + "".join(f'<div class="sc" style="left:{x}px;color:{c}"><b>{t}</b>{d}</div>' for x, c, t, d in sections)
    + '<div class="cd"><b>Buyience</b>contract pricing, approvals, quotes, orders</div>',
    css="""
.sc{position:absolute;top:210px;transform:translateX(-50%);width:220px;text-align:center;font-size:15px;color:var(--body)}.sc b{display:block;font-size:24px}
.cd{position:absolute;left:472px;top:70px;width:480px;text-align:center;font-size:17px;color:var(--body)}.cd b{display:block;font-size:26px;color:var(--acc)}
""",
)

# ---------------------------------------------------------------- 7 tanker vs speedboat
tank = ('<path d="M110 90 H560 Q 620 90 640 125 Q 620 160 560 160 H110 Q 90 160 90 125 Q 90 90 110 90 Z" fill="#3b3466"/>'
        '<rect x="130" y="58" width="80" height="40" rx="4" fill="#8f89b0"/><rect x="150" y="68" width="40" height="10" rx="3" fill="#eaf4fb"/>'
        + "".join(f'<rect x="{x}" y="104" width="50" height="40" rx="3" fill="#5a5287"/>' for x in (250, 320, 390, 460)))
turn_t = '<path d="M650 125 C 1340 125, 1340 330, 880 330 L 720 330" fill="none" stroke="#8f89b0" stroke-width="4" stroke-dasharray="12 10"/><path d="M720 330 l 16 -10 M720 330 l 16 10" stroke="#8f89b0" stroke-width="4" fill="none"/>'
boat = ('<path d="M110 400 H280 Q 320 400 340 420 Q 320 440 280 440 H110 Z" fill="#6d5df6"/><path d="M160 400 L190 378 H230 L240 400 Z" fill="#b39bf7"/>'
        '<path d="M40 410 H96 M56 430 H96" stroke="#a9cfea" stroke-width="4" stroke-linecap="round"/>')
turn_b = '<path d="M350 420 C 470 420, 470 490, 350 490 L 300 490" fill="none" stroke="#6d5df6" stroke-width="4" stroke-dasharray="10 8"/><path d="M300 490 l 14 -9 M300 490 l 14 9" stroke="#6d5df6" stroke-width="4" fill="none"/>'
P(
    "tanker-vs-speedboat",
    "Architecture as a competitive advantage",
    "Monoliths turn like tankers, MACH like speedboats",
    "The winners ship a new capability fastest when a customer asks, not the ones with the most features.",
    svg('<rect x="0" y="0" width="1424" height="520" rx="18" fill="#eaf4fb"/>' + turn_t + tank + turn_b + boat)
    + '<div class="tg" style="left:760px;top:186px;color:var(--ink)">Monolith<span>about 6 months to ship a new pricing capability</span></div>'
    + '<div class="tg" style="left:520px;top:410px;color:var(--acc)">MACH<span>about 3 weeks: one service changes</span></div>',
    css=".tg{position:absolute;width:380px;font-size:26px;font-weight:800}.tg span{display:block;font-size:18px;font-weight:500;color:var(--body);margin-top:4px}",
)
