"""Infographics for 'B2B commerce and headless architecture'.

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
STEEL, DARK = "#c9c3e6", "#3b3466"


def whisk(x, y, h=110):
    return (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 30}" stroke="{DARK}" stroke-width="8" stroke-linecap="round"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y + 30 + (h - 30) / 2}" rx="{r}" ry="{(h - 30) / 2}" fill="none" stroke="#8f89b0" stroke-width="3"/>' for r in (10, 20, 30)))


def hook(x, y, h=110):
    return (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 30}" stroke="{DARK}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{x} {y + 30} C {x + 34} {y + 50}, {x + 34} {y + 80}, {x} {y + h} C {x - 20} {y + h + 4}, {x - 26} {y + h - 20}, {x - 12} {y + h - 30}" fill="none" stroke="#8f89b0" stroke-width="9" stroke-linecap="round"/>')


def beater(x, y, h=110):
    return (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 30}" stroke="{DARK}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{x - 30} {y + 34} H{x + 30} L{x + 6} {y + h} H{x - 6} Z M{x} {y + 34} V{y + h}" fill="none" stroke="#8f89b0" stroke-width="7" stroke-linejoin="round"/>')


# ---------------------------------------------------------------- 0 hero: one motor, many attachments
mixer = ('<rect x="330" y="456" width="560" height="44" rx="14" fill="#6d5df6"/>'
         '<path d="M760 456 V240 Q 760 210 790 210 H850 Q 880 210 880 240 V456 Z" fill="#6d5df6"/>'
         '<path d="M300 150 Q 300 90 370 90 H860 Q 920 90 920 150 V230 Q 920 260 890 260 H330 Q 300 260 300 230 Z" fill="#5546d6"/>'
         '<circle cx="880" cy="176" r="14" fill="#efeaff"/>'
         + whisk(560, 262, 130)
         + '<path d="M420 360 H700 L676 448 Q 670 456 660 456 H460 Q 450 456 444 448 Z" fill="#e7e4f5" stroke="#c9c3e6" stroke-width="3"/>')
rail = ('<rect x="1010" y="70" width="330" height="14" rx="7" fill="#a5814d"/>' + hook(1090, 84) + beater(1260, 84)
        + '<path d="M1060 330 H1310" stroke="#d9d4ec" stroke-width="3" stroke-dasharray="6 6"/>')
P(
    "one-motor-many-attachments",
    "B2B commerce and headless architecture",
    "Headless swaps the attachment, not the motor",
    "New portals and tools are easy to plug in. Pricing, quoting and approvals still depend on what the backend can do.",
    svg(f'<line x1="40" y1="500" x2="1384" y2="500" stroke="#d9d4ec" stroke-width="4"/>' + '<g transform="translate(610 500) scale(1.15) translate(-610 -500)">' + mixer + '</g>' + rail)
    + '<div class="mo">Backend<span>pricing · quotes · orders · approvals</span></div>'
    + '<div class="at" style="left:400px;top:276px">Buyer portal</div>'
    + '<div class="at" style="left:1090px;top:226px">Sales tool</div><div class="at" style="left:1260px;top:226px">Partner portal</div>'
    + '<div class="rl">Frontends you can swap</div>',
    css="""
.mo{position:absolute;left:300px;top:68px;width:480px;font-size:32px;font-weight:800;color:#fff}.mo span{display:block;font-size:19px;font-weight:600;color:#d9d2ff;margin-top:2px}
.at{position:absolute;transform:translateX(-50%);background:#fff;border:1px solid var(--line);border-radius:8px;padding:4px 10px;font-size:16px;font-weight:700;color:var(--ink);white-space:nowrap;box-shadow:0 6px 14px rgba(27,19,64,.08)}
.rl{position:absolute;left:1060px;top:346px;width:250px;text-align:center;font-size:18px;font-weight:700;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 1 repainting meant rewiring
F = 500
house = ('<path d="M260 200 L560 40 L860 200 Z" fill="#c96b4a"/><rect x="290" y="200" width="540" height="300" fill="#f6e7c8"/>'
         '<rect x="320" y="250" width="110" height="90" fill="#cfe5f6" stroke="#a5814d" stroke-width="5"/><rect x="510" y="380" width="100" height="120" fill="#a5814d"/>'
         '<rect x="290" y="200" width="160" height="300" fill="#6d5df6" opacity=".55"/>'
         '<rect x="640" y="210" width="190" height="290" fill="#fff" stroke="#d6d2e6" stroke-width="3"/>'
         '<path d="M650 240 C 720 260, 700 300, 780 290 S 760 360, 820 370 M650 300 C 700 320, 760 280, 800 330 S 700 420, 820 440 M660 380 C 720 360, 740 440, 800 410 S 700 480, 820 486 M650 460 C 700 430, 760 470, 820 250" fill="none" stroke-width="4" stroke="#e8833a"/>'
         '<path d="M660 420 C 700 400, 740 380, 820 300" fill="none" stroke-width="4" stroke="#2f6fe0"/><path d="M670 250 C 720 300, 760 420, 816 460" fill="none" stroke-width="4" stroke="#12a27e"/>')
ladder = '<path d="M150 500 L210 200 M210 500 L262 200 M160 450 H218 M170 400 H226 M180 350 H236 M190 300 H246 M200 250 H256" stroke="#a5814d" stroke-width="7" stroke-linecap="round"/>'
P(
    "repainting-meant-rewiring",
    "Why headless emerged",
    "In a monolith, repainting meant rewiring",
    "When the storefront and backend are one system, a simple design change runs through pricing, orders and inventory too.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + house + ladder
        + person(212, 350, shirt=BLUE, s=1.0, arms="forward") + '<rect x="274" y="232" width="16" height="32" rx="3" fill="#6d5df6"/><line x1="258" y1="254" x2="274" y2="248" stroke="#8a6a3c" stroke-width="5"/>'
        + person(1000, F, shirt=ORANGE, s=1.5, flip=True, arms="forward"))
    + '<div class="wl">Behind the wall<span>pricing · orders · inventory</span></div>'
    + '<div class="bubble" style="left:940px;top:60px;width:340px">“New paint colour? We’ll have to rewire the pricing and orders first. Six weeks.”</div>',
    css=BUB + ".wl{position:absolute;left:870px;top:330px;width:200px;font-size:20px;font-weight:800;color:var(--ink);display:none}.wl span{display:block;font-size:15px;font-weight:500;color:var(--body)}",
)

# ---------------------------------------------------------------- 2 a new storefront on an old back room
F = 500
facade = ('<rect x="140" y="60" width="520" height="440" fill="#efeaff" stroke="#6d5df6" stroke-width="5"/>'
          '<rect x="140" y="60" width="520" height="80" fill="#6d5df6"/>'
          '<rect x="180" y="190" width="200" height="200" rx="8" fill="#fff" stroke="#c9c3e6" stroke-width="4"/><rect x="420" y="190" width="200" height="200" rx="8" fill="#fff" stroke="#c9c3e6" stroke-width="4"/>'
          + "".join(f'<rect x="{x}" y="{y}" width="60" height="50" rx="6" fill="{c}"/>' for x, y, c in ((200, 230, "#b39bf7"), (300, 230, "#8fd3b6"), (200, 310, "#f3c47c"), (300, 310, "#a9cfea"), (440, 230, "#f3c47c"), (540, 230, "#b39bf7"), (440, 310, "#a9cfea"), (540, 310, "#8fd3b6")))
          + '<path d="M660 120 L800 500 M660 300 L760 500" stroke="#a5814d" stroke-width="12" stroke-linecap="round"/>')
desk = ('<rect x="880" y="380" width="460" height="16" rx="4" fill="#a5814d"/><path d="M910 396 V500 M1310 396 V500" stroke="#8a6a3c" stroke-width="10"/>'
        '<rect x="900" y="230" width="220" height="140" rx="8" fill="#3b3466"/><rect x="910" y="240" width="200" height="118" rx="4" fill="#e9fbf3"/><rect x="1000" y="370" width="20" height="10" fill="#3b3466"/>'
        + "".join(f'<line x1="910" y1="{y}" x2="1110" y2="{y}" stroke="#bfe4d3" stroke-width="2"/>' for y in range(262, 358, 18))
        + "".join(f'<rect x="{1180 + i * 3}" y="{366 - i * 12}" width="130" height="12" rx="2" fill="#fff" stroke="#d6d2e6" stroke-width="2"/>' for i in range(9)))
P(
    "a-new-front-on-the-same-back-room",
    "Why headless alone doesn't solve B2B",
    "A new storefront doesn't fix what's behind it",
    "B2B's hard problems are pricing, quoting and approvals. A headless frontend shows them faster, not better.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + facade + desk
        + person(1150, F, shirt=ORANGE, s=1.2, arms="forward"))
    + '<div class="sg">Shiny new buyer portal</div>'
    + '<div class="xl">price_list_FINAL_v7.xlsx</div>'
    + '<div class="nt" style="left:880px;top:40px;transform:rotate(-3deg)">Contract prices: check spreadsheet</div>'
    + '<div class="nt" style="left:1130px;top:40px;transform:rotate(2deg)">Approvals: email Ravi</div>'
    + '<div class="ps">Approvals<br>inbox</div>'
    + '<div class="bk">Behind the set</div>',
    css="""
.sg{position:absolute;left:140px;top:80px;width:520px;text-align:center;font-size:28px;font-weight:800;color:#fff}
.xl{position:absolute;left:916px;top:244px;width:190px;font-family:'JetBrains Mono';font-size:13px;font-weight:700;color:#12704f}
.nt{position:absolute;width:220px;padding:12px 14px;background:#fff6d6;border:1px solid #efd98f;font-size:16px;font-weight:600;color:#5b4a12;line-height:1.3;box-shadow:0 8px 18px rgba(27,19,64,.08)}
.ps{position:absolute;left:1186px;top:222px;width:130px;text-align:center;font-size:15px;font-weight:700;color:var(--mute);line-height:1.2}
.bk{position:absolute;left:880px;top:170px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mute);display:none}
""",
)

# ---------------------------------------------------------------- 3 one socket, many devices
STRIP_Y = 330
devs = [(390, "Buyer portal", "for repeat orders"), (650, "Sales tool", "dense and fast for reps"), (910, "Partner portal", "stock and order status"), (1170, "Regional site", "local language and currency")]
dev_svg = (
    '<rect x="300" y="110" width="180" height="116" rx="8" fill="#3b3466"/><rect x="310" y="120" width="160" height="96" rx="3" fill="#f3f1fd"/><path d="M280 226 H500 L486 240 H294 Z" fill="#5a5287"/>'
    '<rect x="590" y="96" width="120" height="144" rx="12" fill="#3b3466"/><rect x="600" y="108" width="100" height="120" rx="4" fill="#f3f1fd"/>'
    '<rect x="878" y="100" width="64" height="140" rx="12" fill="#3b3466"/><rect x="884" y="112" width="52" height="116" rx="4" fill="#f3f1fd"/>'
    '<rect x="1080" y="104" width="180" height="116" rx="8" fill="#3b3466"/><rect x="1090" y="114" width="160" height="96" rx="3" fill="#f3f1fd"/><rect x="1160" y="220" width="20" height="20" fill="#5a5287"/>'
)
cords = "".join(f'<path d="M{x} {STRIP_Y} C {x} 290, {x} 280, {x} 244" fill="none" stroke="#5a5287" stroke-width="6"/><rect x="{x - 14}" y="{STRIP_Y - 8}" width="28" height="22" rx="4" fill="#5a5287"/>' for x, _, _ in devs)
P(
    "one-backend-many-frontends",
    "Where headless adds value in B2B",
    "One backend powering every interface you need",
    "Headless earns its keep when different users need different screens on the same prices, stock and orders.",
    svg(dev_svg + cords
        + f'<rect x="300" y="{STRIP_Y}" width="960" height="44" rx="12" fill="#e7e4f5" stroke="#c9c3e6" stroke-width="3"/>'
        + f'<path d="M300 {STRIP_Y + 22} C 220 {STRIP_Y + 22}, 200 245, 140 245" fill="none" stroke="#5a5287" stroke-width="6"/>'
        + '<rect x="60" y="200" width="80" height="90" rx="10" fill="#6d5df6"/><circle cx="88" cy="245" r="6" fill="#efeaff"/><circle cx="112" cy="245" r="6" fill="#efeaff"/>')
    + "".join(f'<div class="dl" style="left:{x}px"><b>{n}</b>{d}</div>' for x, n, d in devs)
    + '<div class="bk">One backend<span>pricing, inventory and orders through APIs</span></div>',
    css="""
.dl{position:absolute;top:{0}px;transform:translateX(-50%);width:230px;text-align:center;font-size:16px;color:var(--body)}.dl b{display:block;font-size:21px;color:var(--ink)}
.bk{position:absolute;left:30px;top:306px;width:230px;font-size:22px;font-weight:800;color:var(--acc)}.bk span{display:block;font-size:17px;font-weight:500;color:var(--body)}
""".replace("{0}", "394"),
)


# ---------------------------------------------------------------- 4 three figurines
def fig(x, base, colors, gap=0, head_up=0):
    c = colors
    g = gap
    return (f'<circle cx="{x}" cy="{base - 300 - head_up}" r="44" fill="{c[0]}"/>'
            f'<rect x="{x - 56}" y="{base - 250}" width="112" height="{140 - g}" rx="10" fill="{c[1]}"/>'
            f'<rect x="{x - 90 - g}" y="{base - 246}" width="30" height="110" rx="10" fill="{c[2]}"/><rect x="{x + 60 + g}" y="{base - 246}" width="30" height="110" rx="10" fill="{c[2]}"/>'
            f'<rect x="{x - 50}" y="{base - 110 + g}" width="44" height="{110 - g}" rx="8" fill="{c[3]}"/><rect x="{x + 6}" y="{base - 110 + g}" width="44" height="{110 - g}" rx="8" fill="{c[3]}"/>')


BASE_Y = 400
figs = (fig(240, BASE_Y, ["#9b97b5"] * 4) + f'<rect x="230" y="{BASE_Y - 260}" width="20" height="14" fill="#9b97b5"/>'
        + fig(712, BASE_Y, ["#6d5df6", "#9b97b5", "#9b97b5", "#9b97b5"], head_up=40) + f'<path d="M712 {BASE_Y - 296} V{BASE_Y - 254}" stroke="#6d5df6" stroke-width="4" stroke-dasharray="5 5"/>'
        + fig(1184, BASE_Y, ["#6d5df6", "#12a27e", "#e8833a", "#2f6fe0"], gap=10, head_up=14))
peds = "".join(f'<rect x="{x - 150}" y="{BASE_Y}" width="300" height="34" rx="6" fill="#e7e4f5" stroke="#c9c3e6" stroke-width="3"/>' for x in (240, 712, 1184))
P(
    "monolith-headless-composable",
    "Headless vs composable vs monolithic",
    "Three ways to build the same commerce system",
    "Headless separates only the frontend. Composable makes every part replaceable. Monolithic keeps it all in one piece.",
    svg(figs + peds)
    + '<div class="ap">API</div>'
    + "".join(f'<div class="fl" style="left:{x}px"><b>{t}</b>{d}</div>' for x, t, d in (
        (240, "Monolithic", "frontend, logic and data cast as one piece"),
        (712, "Headless", "frontend separate, backend can still be one piece"),
        (1184, "Composable", "pricing, catalog, orders and payments each swappable"))),
    css="""
.ap{position:absolute;left:728px;top:120px;font-family:'JetBrains Mono';font-size:15px;font-weight:700;color:var(--acc)}
.fl{position:absolute;top:446px;transform:translateX(-50%);width:330px;text-align:center;font-size:16px;color:var(--body)}.fl b{display:block;font-size:22px;color:var(--ink);margin-bottom:2px}
""",
)

# ---------------------------------------------------------------- 5 off the rack or tailor-made
F = 500
rack = ('<path d="M120 500 V80 M600 500 V80 M110 80 H610" stroke="#8f89b0" stroke-width="10" stroke-linecap="round"/>'
        + "".join(f'<path d="M{x} 80 v14 M{x - 40} 120 L{x} 94 L{x + 40} 120" fill="none" stroke="#5a5287" stroke-width="4"/><path d="M{x - 44} 120 H{x + 44} L{x + 40} 300 H{x - 40} Z" fill="{c}"/>' for x, c in ((200, "#a9cfea"), (300, "#b39bf7"), (400, "#a9cfea"), (500, "#b39bf7"))))
form = ('<path d="M1060 140 Q 1060 110 1090 110 H1170 Q 1200 110 1200 140 L1190 260 Q 1210 300 1200 330 H1060 Q 1050 300 1070 260 Z" fill="#6d5df6"/>'
        '<rect x="1124" y="88" width="12" height="22" fill="#5a5287"/><path d="M1130 330 V470 M1080 500 L1130 470 L1180 500" stroke="#5a5287" stroke-width="8" fill="none" stroke-linecap="round"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>' for x, y in ((1100, 170), (1150, 200), (1120, 250), (1170, 280))))
P(
    "off-the-rack-or-tailor-made",
    "When a B2B business actually needs headless",
    "Off the rack fits most. Tailor-made when it pays.",
    "Headless is worth the build and upkeep when you have concrete reasons, not because it sounds modern.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + rack + '<g transform="translate(-130 0)">' + form + '</g>'
        + person(820, F, shirt=ORANGE, s=1.5, arms="forward"))
    + '<div class="ls" style="left:140px"><b>Standard storefront is enough when</b>templates meet buyer needs<br>one portal, no special tools<br>a small tech team<br>the real limit is backend workflows</div>'
    + '<div class="ls" style="left:1110px;width:290px;top:120px"><b>Go headless when</b>several buyer segments<br>custom sales or partner tools<br>regions or brands on one backend<br>developers to run it</div>',
    css="""
.ls{position:absolute;top:330px;width:440px;font-size:17px;color:var(--body);line-height:1.5}.ls b{display:block;font-size:19px;color:var(--ink);margin-bottom:4px}
""",
)

# ---------------------------------------------------------------- 6 table stakes vs the winning hand
cards = [("Customer pricing", -12), ("Quote workflow", -4), ("Approvals", 4), ("ERP integration", 12)]
chips = "".join(f'<ellipse cx="712" cy="{196 - i * 12}" rx="70" ry="22" fill="{"#6d5df6" if i % 2 else "#b39bf7"}" stroke="#fff" stroke-width="3"/>' for i in range(6))
P(
    "table-stakes-and-the-winning-hand",
    "The future of headless in B2B",
    "Headless becomes table stakes. Workflows win.",
    "Most platforms will expose APIs. Buyers will choose on what the backend can actually do.",
    svg('<ellipse cx="712" cy="296" rx="660" ry="215" fill="#2f7a55"/><ellipse cx="712" cy="296" rx="630" ry="190" fill="none" stroke="#5aa57f" stroke-width="3"/>' + chips)
    + '<div class="ch">API-first and headless<span>the ante everyone pays</span></div>'
    + "".join(f'<div class="cd" style="left:{352 + i * 190}px;transform:rotate({r}deg)"><i>♠</i>{t}</div>' for i, (t, r) in enumerate(cards))
    + '<div class="wh">The winning hand</div>',
    css="""
.ch{position:absolute;left:812px;top:120px;width:300px;font-size:21px;font-weight:800;color:#fff}.ch span{display:block;font-size:16px;font-weight:500;color:#cfeedd}
.cd{position:absolute;top:236px;width:150px;height:196px;background:#fff;border-radius:12px;box-shadow:0 10px 22px rgba(0,0,0,.2);padding:16px 14px;font-size:20px;font-weight:800;color:var(--ink);line-height:1.2;text-align:center;display:flex;flex-direction:column;justify-content:center;gap:10px}
.cd i{font-style:normal;font-size:34px;color:var(--acc)}
.wh{position:absolute;left:562px;top:448px;width:300px;text-align:center;font-size:21px;font-weight:800;color:#fff}
""",
)
