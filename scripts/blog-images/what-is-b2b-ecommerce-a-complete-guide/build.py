"""Infographics for 'What is B2B ecommerce'.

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


def arms_up(x, y, s=1.0, shirt=PURPLE):
    return f'<path d="M{x - 18 * s} {y - 108 * s} L{x - 30 * s} {y - 170 * s} M{x + 18 * s} {y - 108 * s} L{x + 30 * s} {y - 170 * s}" stroke="{shirt}" stroke-width="{11 * s}" stroke-linecap="round"/>'


def box(x, y, w, h, c="#e0b97a", e="#a5814d"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}" stroke="{e}" stroke-width="3"/><path d="M{x + w / 2 - 12} {y} V{y + 24} H{x + w / 2 + 12} V{y}" fill="#f6e2b8"/>'


# ---------------------------------------------------------------- 0 hero: a pallet vs a shopping cart
F = 500
cart = ('<path d="M520 330 H500 M520 330 L560 450 H740 L770 350 H540" fill="none" stroke="#5a5287" stroke-width="8" stroke-linejoin="round"/>'
        + "".join(f'<line x1="{x}" y1="352" x2="{x + 18}" y2="448" stroke="#8f89b0" stroke-width="3"/>' for x in range(570, 740, 34))
        + '<circle cx="580" cy="478" r="20" fill="#2c2350"/><circle cx="720" cy="478" r="20" fill="#2c2350"/>')
pallet = '<rect x="850" y="470" width="420" height="30" fill="#a5814d"/>' + "".join(box(856 + c * 136, 350 - r * 118, 132, 116) for r in range(3) for c in range(3))
P(
    "b2b-doesnt-fit-in-a-cart",
    "What is B2B ecommerce",
    "B2B buying doesn't fit in a shopping cart",
    "Contract prices, approvals, payment terms and split deliveries need more than a storefront with a checkout.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + cart + pallet
        + person(420, F, shirt=ORANGE, s=1.5, arms="push"))
    + "".join(f'<div class="tg" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{t}</div>' for x, y, r, t in (
        (880, 46, -4, "Contract price"), (1080, 40, 3, "Needs approval"), (900, 262, 2, "Net 60 terms"), (1100, 380, -3, "Ships in 3 lots")))
    + '<div class="bubble" style="left:120px;top:110px">“Where do the<br>approvals go?”</div>',
    css=BUB + ".tg{position:absolute;padding:8px 14px;background:#fff;border:2px solid #6d5df6;border-radius:8px;font-size:18px;font-weight:800;color:var(--acc);box-shadow:0 6px 14px rgba(27,19,64,.1)}",
)

# ---------------------------------------------------------------- 1 vending machine vs relationship
F = 500
vend = ('<rect x="120" y="60" width="300" height="440" rx="14" fill="#e8833a"/><rect x="146" y="88" width="180" height="300" rx="6" fill="#fff6ec"/>'
        + "".join(f'<rect x="{160 + c * 56}" y="{104 + r * 70}" width="40" height="40" rx="6" fill="{["#a9cfea", "#b39bf7", "#8fd3b6"][(r + c) % 3]}"/>' for r in range(4) for c in range(3))
        + '<rect x="344" y="120" width="56" height="80" rx="6" fill="#3b3466"/><rect x="160" y="410" width="160" height="50" rx="6" fill="#3b3466"/>')
table = ('<rect x="860" y="380" width="460" height="18" rx="4" fill="#a5814d"/><path d="M890 398 V500 M1290 398 V500" stroke="#8a6a3c" stroke-width="10"/>'
         '<rect x="1020" y="360" width="120" height="20" rx="2" fill="#fff" stroke="#d6d2e6" stroke-width="2"/>')
P(
    "vending-machine-vs-relationship",
    "What makes B2B ecommerce different",
    "B2C is a vending machine. B2B is a relationship.",
    "Business buyers purchase for an organisation, on negotiated terms, with approvals, and keep ordering for years.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + vend + person(520, F, shirt=PURPLE, s=1.4, flip=True, arms="forward")
        + '<line x1="700" y1="60" x2="700" y2="500" stroke="#d9d4ec" stroke-width="3" stroke-dasharray="8 8"/>'
        + table + person(930, F, shirt=BLUE, s=1.4) + person(1090, F - 10, shirt=ORANGE, s=1.3) + person(1250, F, shirt="#8f89b0", s=1.4, flip=True))
    + "".join(f'<div class="pr" style="left:{160 + c * 56}px;top:{148 + r * 70}px">₹200</div>' for r in range(4) for c in range(3))
    + '<div class="lb" style="left:460px;top:120px"><b>B2C</b>one price<br>buy in seconds<br>may never return</div>'
    + '<div class="bubble" style="left:860px;top:40px;width:460px;font-size:17px">Apex contract rate · net 60 · 3 deliveries · approved by finance · reorders every month since 2021</div>'
    + "".join(f'<div class="rl" style="left:{x}px">{t}</div>' for x, t in ((930, "Sales rep"), (1090, "Buyer"), (1250, "Approver")))
    + '<div class="lb" style="left:726px;top:120px;width:130px"><b>B2B</b>agreed terms<br>approvals<br>years of orders</div>',
    css=BUB + """
.pr{position:absolute;width:40px;text-align:center;font-size:11px;font-weight:700;color:var(--ink)}
.lb{position:absolute;width:220px;font-size:18px;color:var(--body);line-height:1.4}.lb b{display:block;font-size:28px;color:var(--ink)}
.rl{position:absolute;top:186px;transform:translateX(-50%);font-size:17px;font-weight:700;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 2 layers of history
layers = [(406, "#e8d3b0", "Before online", "rep visits and paper order books"), (312, "#d9c3e8", "Early 2000s", "online catalogs with “call for price”"),
          (218, "#c9d7ea", "ERP B2B modules", "handled pricing, but clunky for buyers"), (124, "#cfeadf", "Modern B2B platforms", "quotes, approvals and sales collaboration")]
strata = "".join(f'<rect x="100" y="{y}" width="1224" height="94" fill="{c}"/><path d="M100 {y} H1324" stroke="#fff" stroke-width="3" opacity=".7"/>' for y, c, _, _ in layers)
objs = ('<rect x="980" y="424" width="90" height="62" rx="4" fill="#fff" stroke="#a5814d" stroke-width="3"/><path d="M990 440 H1060 M990 454 H1060 M990 468 H1040" stroke="#c9a" stroke-width="2"/><rect x="1110" y="430" width="60" height="50" rx="3" fill="#f6e7c8" stroke="#a5814d" stroke-width="3" transform="rotate(8 1140 455)"/>'
        '<rect x="990" y="322" width="110" height="74" rx="6" fill="#9b97b5"/><rect x="1000" y="330" width="90" height="54" rx="3" fill="#eaf4fb"/><rect x="1030" y="396" width="30" height="8" fill="#9b97b5"/>'
        '<rect x="990" y="228" width="160" height="74" rx="4" fill="#8f89b0"/>' + "".join(f'<rect x="{1000 + c * 24}" y="{238 + r * 20}" width="16" height="12" rx="2" fill="#d9d4ec"/>' for r in range(3) for c in range(6))
        + '<rect x="990" y="136" width="130" height="78" rx="10" fill="#3b3466"/><rect x="998" y="144" width="114" height="62" rx="4" fill="#efeaff"/><rect x="1008" y="182" width="50" height="16" rx="4" fill="#6d5df6"/>')
P(
    "layers-of-b2b-selling",
    "How B2B ecommerce has evolved",
    "Each layer fixed what the last one couldn't",
    "From paper order books to catalogs, ERP modules and today's platforms built for quotes, approvals and sales help.",
    svg(strata + objs + '<path d="M100 124 H1324" stroke="#5aa57f" stroke-width="6"/>' + person(1240, 124, shirt=PURPLE, s=0.75)
        + '<line x1="1280" y1="124" x2="1280" y2="34" stroke="#3b3466" stroke-width="4"/><path d="M1280 34 L1330 48 L1280 62 Z" fill="#6d5df6"/>')
    + "".join(f'<div class="ly" style="top:{y + 18}px"><b>{t}</b>{d}</div>' for y, _, t, d in layers)
    + '<div class="td">Today</div>',
    css="""
.ly{position:absolute;left:140px;width:760px;font-size:18px;color:var(--body)}.ly b{display:inline-block;width:280px;font-size:22px;color:var(--ink)}
.td{position:absolute;left:1120px;top:40px;font-size:20px;font-weight:800;color:var(--acc)}
""",
)


# ---------------------------------------------------------------- 3 gears
def gear(cx, cy, r, color, off=0):
    t = "".join(f'<rect x="{cx - 9}" y="{cy - r - 13}" width="18" height="20" rx="3" fill="{color}" transform="rotate({off + i * 30} {cx} {cy})"/>' for i in range(12))
    return t + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/><circle cx="{cx}" cy="{cy}" r="{r - 12}" fill="none" stroke="#fff" stroke-width="2" opacity=".35"/>'


R = 108
gears = [(272, 170, "#2f6fe0", "Product catalog"), (447, 330, "#12a27e", "Customer-specific pricing"), (622, 170, "#6d5df6", "Quote to order"),
         (797, 330, "#e8833a", "Orders and invoicing"), (972, 170, "#c847e9", "Self-service and sales help"), (1147, 330, "#3b3466", "Roles and approvals")]
P(
    "six-gears-of-b2b-commerce",
    "Core components of a B2B ecommerce platform",
    "Six parts that have to turn together",
    "Not every business needs all of them on day one, but each one moves the others.",
    svg("".join(gear(x, y, R, c, 15 * (i % 2)) for i, (x, y, c, _) in enumerate(gears)))
    + "".join(f'<div class="gl" style="left:{x}px;top:{y}px">{t}</div>' for x, y, _, t in gears),
    css=".gl{position:absolute;transform:translate(-50%,-50%);width:150px;text-align:center;font-size:19px;font-weight:800;color:#fff;line-height:1.2}",
)

# ---------------------------------------------------------------- 4 co-editing the same quote
F = 500
P(
    "buyer-and-rep-on-one-quote",
    "Self-service and sales-assisted buying",
    "Buyer and rep work on the same quote",
    "Repeat buyers order on their own. When it gets complex, the rep joins in the same place, not a separate email thread.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>'
        + '<rect x="360" y="20" width="704" height="400" rx="14" fill="#3b3466"/><rect x="372" y="32" width="680" height="376" rx="6" fill="#fff"/><path d="M682 420 L662 480 H762 L742 420 Z" fill="#5a5287"/><rect x="622" y="480" width="180" height="16" rx="6" fill="#5a5287"/>'
        + person(220, F, shirt=ORANGE, s=1.5, arms="forward") + person(1204, F, shirt=BLUE, s=1.5, flip=True, arms="forward")
        + '<path d="M560 330 l0 26 l7 -7 l6 13 l5 -2 l-6 -13 l10 0 Z" fill="#e8833a"/><path d="M906 330 l0 26 l7 -7 l6 13 l5 -2 l-6 -13 l10 0 Z" fill="#2f6fe0"/>')
    + """<div class="q"><div class="qh">Quote Q-1042 · Apex Infra</div>
<div class="qr"><span>M8 hex bolt · box of 500</span><em>× 40</em><b>₹1,182</b></div>
<div class="qr hl"><span>Anchor bolt M10 · box of 100</span><em>× 12</em><b>₹2,050</b></div>
<div class="qr"><span>Nylon washer M8 · box of 1,000</span><em>× 20</em><b>₹310</b></div>
<div class="qn">Bulk tier applied on M8 from 40 boxes</div></div>"""
    + '<div class="fl" style="left:582px;top:362px;background:#e8833a">Buyer adding items</div><div class="fl" style="left:928px;top:362px;background:#2f6fe0">Rep suggesting a tier</div>'
    + '<div class="nm" style="left:220px">Buyer<span>self-service</span></div><div class="nm" style="left:1204px">Sales rep<span>joins when needed</span></div>',
    css="""
.q{position:absolute;left:400px;top:56px;width:624px}.qh{font-size:22px;font-weight:800;color:var(--ink);margin-bottom:12px}
.qr{display:grid;grid-template-columns:1fr 70px 100px;padding:12px 10px;border-top:1px solid var(--line);font-size:18px;color:var(--ink)}.qr em{font-style:normal;color:var(--mute)}.qr b{font-family:'JetBrains Mono';text-align:right}
.qr.hl{background:#fff4ea}
.qn{margin-top:14px;padding:10px 12px;border-radius:8px;background:#eef4ff;color:#2f6fe0;font-size:16px;font-weight:700}
.fl{position:absolute;padding:3px 9px;border-radius:6px;color:#fff;font-size:13px;font-weight:700;white-space:nowrap}
.nm{position:absolute;top:110px;transform:translateX(-50%);text-align:center;font-size:22px;font-weight:800;color:var(--ink)}.nm span{display:block;font-size:15px;font-weight:500;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 5 same price every time
F = 500
reps = [(160, "₹1,140", False), (360, "₹1,210", False), (560, "₹1,182", False), (864, "₹1,182", True), (1064, "₹1,182", True), (1264, "₹1,182", True)]
signs = ""
for x, _, ok in reps:
    signs += person(x, F, shirt=BLUE if ok else "#8f89b0", s=1.3) + arms_up(x, F, 1.3, BLUE if ok else "#8f89b0")
    signs += f'<line x1="{x}" y1="{F - 222}" x2="{x}" y2="{F - 300}" stroke="#a5814d" stroke-width="6"/><rect x="{x - 78}" y="{F - 372}" width="156" height="76" rx="8" fill="#fff" stroke="{GREEN if ok else "#e5484d"}" stroke-width="4"/>'
P(
    "same-price-every-time",
    "Advantages of B2B ecommerce",
    "Same customer, same item, same price every time",
    "When reps work prices out by hand, the same order gets three answers. A pricing engine gives one.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + signs
        + '<line x1="712" y1="20" x2="712" y2="500" stroke="#d9d4ec" stroke-width="3" stroke-dasharray="8 8"/>')
    + "".join(f'<div class="pz" style="left:{x}px;color:{"var(--green)" if ok else "var(--red)"}">{p}</div>' for x, p, ok in reps)
    + '<div class="hd" style="left:360px">Worked out by hand<span>Apex · M8 hex bolt · box of 500</span></div>'
    + '<div class="hd" style="left:1064px">From the pricing engine<span>Apex · M8 hex bolt · box of 500</span></div>',
    css="""
.pz{position:absolute;top:150px;transform:translateX(-50%);font-family:'JetBrains Mono';font-size:30px;font-weight:700}
.hd{position:absolute;top:24px;transform:translateX(-50%);width:420px;text-align:center;font-size:24px;font-weight:800;color:var(--ink)}.hd span{display:block;font-size:16px;font-weight:500;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 6 one product, many prices
tags = [(200, 300, "List price", "₹1,250"), (400, 150, "Apex contract", "₹1,140"), (540, 380, "500+ boxes", "₹1,090"),
        (1224, 300, "North region", "₹1,205"), (1024, 150, "Promo till 31 Mar", "₹1,120"), (884, 380, "Distributor tier", "₹980")]
strings = "".join(f'<line x1="{x}" y1="40" x2="{x}" y2="{y}" stroke="#8f89b0" stroke-width="2"/>' for x, y, _, _ in tags)
P(
    "one-product-many-prices",
    "Why B2B ecommerce is harder than it looks",
    "One product, six right prices",
    "Contract, volume, region, promotions and customer tier can all apply at once. A B2C cart assumes one.",
    svg('<rect x="120" y="30" width="1184" height="12" rx="6" fill="#a5814d"/><line x1="712" y1="0" x2="712" y2="30" stroke="#8f89b0" stroke-width="3"/>' + strings
        + '<line x1="712" y1="40" x2="712" y2="230" stroke="#8f89b0" stroke-width="2"/>' + box(632, 230, 160, 140))
    + '<div class="pd">M8 hex bolt<span>box of 500</span></div>'
    + "".join(f'<div class="pt" style="left:{x}px;top:{y}px"><span>{t}</span><b>{p}</b></div>' for x, y, t, p in tags),
    css="""
.pd{position:absolute;left:632px;top:290px;width:160px;text-align:center;font-size:20px;font-weight:800;color:#5b3d12}.pd span{display:block;font-size:15px;font-weight:600}
.pt{position:absolute;transform:translateX(-50%);width:170px;padding:10px 12px;background:#fff;border:2px solid #c9c3e6;border-radius:10px;text-align:center;box-shadow:0 8px 18px rgba(27,19,64,.08)}
.pt span{display:block;font-size:14px;font-weight:600;color:var(--mute)}.pt b{font-family:'JetBrains Mono';font-size:24px;color:var(--ink)}
.pt::before{content:"";position:absolute;left:50%;top:-6px;width:10px;height:10px;margin-left:-5px;border-radius:50%;background:#fff;border:2px solid #c9c3e6}
""",
)
