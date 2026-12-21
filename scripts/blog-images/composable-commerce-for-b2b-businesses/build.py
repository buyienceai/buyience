"""Infographics for 'Composable commerce for B2B'.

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


def carriage(x, y, w, c):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="120" rx="12" fill="{c}"/>'
            + "".join(f'<rect x="{x + 18 + i * ((w - 36) / 3)}" y="{y + 18}" width="{(w - 36) / 3 - 12:.0f}" height="34" rx="5" fill="#fff" opacity=".7"/>' for i in range(3))
            + f'<circle cx="{x + 48}" cy="{y + 128}" r="22" fill="#2c2350"/><circle cx="{x + w - 48}" cy="{y + 128}" r="22" fill="#2c2350"/>')


# ---------------------------------------------------------------- 0 hero: swap a carriage, keep the train
TY = 320
P(
    "swap-a-carriage-keep-the-train",
    "Composable commerce for B2B",
    "Swap a carriage. Keep the train running.",
    "Composable commerce lets you replace one capability when it no longer fits, without rebuilding the rest.",
    svg('<rect x="40" y="466" width="1344" height="10" fill="#a5814d"/><rect x="40" y="480" width="1344" height="6" fill="#8f89b0"/>'
        + carriage(70, TY, 230, "#8f89b0") + carriage(330, TY, 230, "#2f6fe0") + carriage(590, TY, 230, GREEN) + carriage(850, TY, 230, "#e8833a")
        + '<path d="M1110 320 H1290 Q 1350 320 1360 380 L1366 440 H1110 Z" fill="#3b3466"/><rect x="1130" y="250" width="100" height="70" rx="8" fill="#3b3466"/><rect x="1146" y="262" width="68" height="40" rx="4" fill="#efeaff"/>'
        + '<circle cx="1160" cy="448" r="26" fill="#2c2350"/><circle cx="1310" cy="448" r="26" fill="#2c2350"/><rect x="1260" y="220" width="30" height="40" rx="4" fill="#5a5287"/>'
        + "".join(f'<rect x="{x}" y="396" width="30" height="10" fill="#5a5287"/>' for x in (300, 560, 820, 1080))
        + '<line x1="465" y1="0" x2="465" y2="104" stroke="#3b3466" stroke-width="4"/><path d="M465 104 q -14 10 0 22 q 14 10 0 20" fill="none" stroke="#3b3466" stroke-width="5"/>'
        + carriage(350, 146, 230, "#b9b4cf").replace('fill="#b9b4cf"', 'fill="#b9b4cf" opacity=".95"'))
    + "".join(f'<div class="cl" style="left:{x}px;top:{y}px">{t}</div>' for x, y, t in ((185, 400, "Orders"), (445, 400, "Contract pricing"), (705, 400, "Quotes"), (965, 400, "Catalog"), (465, 226, "Old pricing")))
    + '<div class="ng">Your store<span>storefront and checkout</span></div>',
    css="""
.cl{position:absolute;transform:translateX(-50%);width:210px;text-align:center;font-size:20px;font-weight:800;color:#fff}
.ng{position:absolute;left:1120px;top:120px;width:260px;font-size:22px;font-weight:800;color:var(--ink)}.ng span{display:block;font-size:16px;font-weight:500;color:var(--body)}
""",
)

# ---------------------------------------------------------------- 1 pull one thread
sweater = ('<path d="M560 60 Q 712 110 864 60 L1010 110 L1120 330 L1020 370 L960 250 L960 480 H464 L464 250 L404 370 L304 330 L414 110 Z" fill="#6d5df6"/>'
           + "".join(f'<path d="M{x} 130 V470" stroke="#5546d6" stroke-width="3" stroke-dasharray="10 8"/>' for x in range(490, 950, 30))
           + '<path d="M604 72 Q 712 140 820 72" fill="none" stroke="#5546d6" stroke-width="10"/>')
patches = [(520, 180, 140, 90, "#e8b04a"), (760, 300, 150, 90, "#8fd3b6"), (540, 340, 130, 80, "#f08a8a")]
unravel = '<path d="M1080 352 C 1110 380, 1100 410, 1130 400 S 1170 360, 1200 380 S 1220 420, 1238 372" fill="none" stroke="#6d5df6" stroke-width="5"/><path d="M1020 370 L1050 362 L1070 380" fill="none" stroke="#6d5df6" stroke-width="5"/>'
P(
    "pull-one-thread",
    "What composable commerce is not",
    "Customising a monolith: pull one thread, it all moves",
    "Every patch sewn into one platform is tied to the rest. Change pricing and checkout or orders come apart.",
    svg(sweater + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c}" stroke="#fff" stroke-width="3" stroke-dasharray="6 5"/>' for x, y, w, h, c in patches)
        + unravel + person(1300, 500, shirt=ORANGE, s=1.3, flip=True, arms="forward"))
    + "".join(f'<div class="pl" style="left:{x}px;top:{y + h / 2 - 22:.0f}px;width:{w}px">{t}</div>' for (x, y, w, h, _), t in zip(patches, ("Custom quote plugin", "Approval workaround", "Freight rule #12")))
    + '<div class="bubble" style="left:1120px;top:100px;width:250px">“Just changing the pricing logic…”</div>'
    + '<div class="br">checkout and orders unravel</div>',
    css=BUB + """
.pl{position:absolute;text-align:center;font-size:16px;font-weight:800;color:var(--ink);line-height:1.2}
.br{position:absolute;left:1040px;top:420px;width:200px;font-size:17px;font-weight:700;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 2 locked gate
F = 500
gate = ('<rect x="500" y="80" width="26" height="420" fill="#3b3466"/><rect x="898" y="80" width="26" height="420" fill="#3b3466"/>'
        + "".join(f'<line x1="{x}" y1="140" x2="{x}" y2="500" stroke="#5a5287" stroke-width="6"/>' for x in list(range(546, 712, 28)) + list(range(726, 896, 28)))
        + '<path d="M526 150 H898 M526 470 H898" stroke="#5a5287" stroke-width="8"/><path d="M526 150 Q 612 100 712 150 Q 812 100 898 150" fill="none" stroke="#5a5287" stroke-width="8"/>'
        + '<rect x="690" y="300" width="44" height="40" rx="6" fill="#e8b04a"/><path d="M698 300 V284 a 14 14 0 0 1 28 0 V300" fill="none" stroke="#e8b04a" stroke-width="6"/>'
        )
P(
    "waiting-at-the-vendors-gate",
    "Why composable commerce emerged",
    "Locked to one vendor's roadmap",
    "Every new B2B need waits for the vendor, and replacing the platform means replacing everything.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>' + gate
        + person(300, F, shirt=BLUE, s=1.5) + person(170, F, shirt=ORANGE, s=1.4))
    + '<div class="sg">Vendor roadmap<span>Contract pricing: maybe next year</span></div>'
    + '<div class="bubble" style="left:120px;top:60px;width:300px">“Our buyers need contract pricing this quarter.”</div>'
    + '<div class="nt" style="left:1080px;top:140px;transform:rotate(3deg)">Upgrade postponed again: 40 customisations to retest</div>',
    css=BUB + """
.sg{position:absolute;left:560px;top:196px;width:304px;padding:12px;background:#fff;border:3px solid #3b3466;border-radius:8px;text-align:center;font-size:20px;font-weight:800;color:var(--ink)}.sg span{display:block;font-size:16px;font-weight:600;color:var(--red)}
.nt{position:absolute;width:240px;padding:12px 14px;background:#fff6d6;border:1px solid #efd98f;font-size:16px;font-weight:600;color:#5b4a12;line-height:1.3;box-shadow:0 8px 18px rgba(27,19,64,.08)}
""",
)

# ---------------------------------------------------------------- 3 the duck
WL = 220
duck = ('<ellipse cx="712" cy="200" rx="170" ry="64" fill="#f3c947"/><path d="M842 190 Q 900 120 860 90" fill="none" stroke="#f3c947" stroke-width="60" stroke-linecap="round"/>'
        '<circle cx="870" cy="80" r="44" fill="#f3c947"/><circle cx="884" cy="70" r="6" fill="#2c2350"/><path d="M910 84 L960 92 L910 102 Z" fill="#e8833a"/><path d="M600 186 Q 680 150 760 190" fill="none" stroke="#e0b030" stroke-width="6"/>')
legs = ('<path d="M660 250 L620 340 M760 250 L800 330" stroke="#e8833a" stroke-width="10" stroke-linecap="round"/>'
        '<path d="M620 340 l-40 20 l50 -4 Z M800 330 l30 34 l10 -44 Z" fill="#e8833a"/>'
        '<path d="M560 330 q -20 10 0 20 M530 320 q -30 16 0 32 M870 320 q 20 10 0 20 M900 310 q 30 16 0 32" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>')
P(
    "calm-on-top-paddling-below",
    "Why composable commerce is different in B2B",
    "Calm on the surface, paddling hard below",
    "B2B complexity isn't visual. A new storefront doesn't help if pricing, approvals and account structures can't keep up.",
    svg(f'<rect x="0" y="{WL}" width="1424" height="{520 - WL}" rx="0" fill="#cfe5f6"/><path d="M0 {WL} q 40 -12 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0" fill="none" stroke="#a9cfea" stroke-width="4"/>'
        + legs + duck)
    + '<div class="ab">Buyer portal<span>looks calm and modern</span></div>'
    + "".join(f'<div class="uw" style="left:{x}px;top:{y}px">{t}</div>' for x, y, t in ((150, 300, "Customer-specific pricing"), (150, 400, "Quotes and approvals"), (1000, 300, "Account hierarchies"), (1000, 400, "Stock visibility by warehouse")))
    ,
    css="""
.ab{position:absolute;left:150px;top:60px;width:300px;font-size:24px;font-weight:800;color:var(--ink)}.ab span{display:block;font-size:17px;font-weight:500;color:var(--body)}
.uw{position:absolute;width:280px;padding:10px 14px;border-radius:10px;background:#fff;border:2px solid #a9cfea;font-size:18px;font-weight:700;color:#1d4f7a}
""",
)

# ---------------------------------------------------------------- 4 garden beds
beds = [(120, "Pricing", "replanted every month", "seed"), (522, "Product catalog", "stable for years", "bush"), (924, "Orders", "pruned each quarter", "mid")]
g = ""
for x, _, _, kind in beds:
    g += f'<rect x="{x}" y="330" width="380" height="110" rx="6" fill="#a5814d"/><rect x="{x + 10}" y="320" width="360" height="22" rx="4" fill="#5b3d12"/>'
    if kind == "bush":
        g += "".join(f'<circle cx="{x + cx}" cy="{cy}" r="{r}" fill="#3f9b6e"/>' for cx, cy, r in ((90, 250, 76), (190, 220, 96), (290, 250, 76)))
    elif kind == "mid":
        g += "".join(f'<line x1="{x + cx}" y1="322" x2="{x + cx}" y2="220" stroke="#3f9b6e" stroke-width="6"/><ellipse cx="{x + cx}" cy="210" rx="34" ry="44" fill="#5bb98c"/>' for cx in (80, 190, 300))
    else:
        g += "".join(f'<line x1="{x + cx}" y1="322" x2="{x + cx}" y2="296" stroke="#3f9b6e" stroke-width="4"/><path d="M{x + cx} 298 q -16 -14 -22 -4 q 10 10 22 4 q 16 -14 22 -4 q -10 10 -22 4" fill="#5bb98c"/>' for cx in (70, 150, 230, 310))
can = '<path d="M300 200 h90 v80 h-90 Z" fill="#8f89b0"/><path d="M390 216 L450 176" stroke="#8f89b0" stroke-width="10" stroke-linecap="round"/><path d="M300 220 q -30 0 -30 30 q 0 20 30 20" fill="none" stroke="#8f89b0" stroke-width="8"/>' + "".join(f'<line x1="{456 + i * 6}" y1="{180 + i * 4}" x2="{448 + i * 6}" y2="{240 + i * 8}" stroke="#a9cfea" stroke-width="3" stroke-linecap="round"/>' for i in range(4))
P(
    "beds-that-grow-at-their-own-pace",
    "Operational benefits for B2B teams",
    "Each capability grows at its own pace",
    "Pricing changes monthly, the catalog barely moves. Work on one bed without digging up the garden.",
    svg('<line x1="40" y1="440" x2="1384" y2="440" stroke="#d9d4ec" stroke-width="4"/>' + g + can.replace('<path d="M300 200', '<path d="M300 200'))
    + "".join(f'<div class="bl" style="left:{x + 190}px"><b>{t}</b>{d}</div>' for x, t, d, _ in beds),
    css=".bl{position:absolute;top:452px;transform:translateX(-50%);width:360px;text-align:center;font-size:17px;color:var(--body)}.bl b{display:block;font-size:22px;color:var(--ink)}",
)

# ---------------------------------------------------------------- 5 the sidecar
bike = ('<circle cx="250" cy="420" r="74" fill="none" stroke="#2c2350" stroke-width="20"/><circle cx="640" cy="420" r="74" fill="none" stroke="#2c2350" stroke-width="20"/>'
        '<path d="M250 420 L360 300 H560 L640 420 M360 300 L430 420 H560 L560 300" fill="none" stroke="#3b3466" stroke-width="12" stroke-linejoin="round"/>'
        '<path d="M330 290 Q 450 230 560 270 L560 320 H350 Z" fill="#e8833a"/><path d="M560 270 L610 210 H650" fill="none" stroke="#3b3466" stroke-width="10" stroke-linecap="round"/>'
        '<path d="M440 248 L470 180 L540 210" fill="none" stroke="#2f6fe0" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/><circle cx="478" cy="146" r="32" fill="#f2c9a5"/><path d="M446 140 a 32 32 0 0 1 64 0 Z" fill="#3b3466"/>'
        '<path d="M450 270 L520 330 L500 400" fill="none" stroke="#3b3466" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>')
side = ('<path d="M780 260 H1260 Q 1320 260 1320 320 Q 1320 400 1240 400 H800 Q 780 400 780 380 Z" fill="#6d5df6"/>'
        '<circle cx="1180" cy="440" r="56" fill="none" stroke="#2c2350" stroke-width="18"/>'
        + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#e0b97a" stroke="#a5814d" stroke-width="3"/>' for x, y, w, h in ((800, 150, 120, 110), (930, 130, 130, 130), (1070, 160, 120, 100), (1200, 180, 100, 80))))
P(
    "a-b2b-trailer",
    "How Buyience approaches composable commerce",
    "Hitch a B2B trailer. Keep the bike you ride.",
    "Buyience extends Shopify, BigCommerce or WooCommerce with the B2B workflows they lack, instead of replacing them.",
    svg('<line x1="40" y1="494" x2="1384" y2="494" stroke="#d9d4ec" stroke-width="4"/>' + '<g transform="translate(620 0)">' + bike + '</g><g transform="translate(-700 0)">' + side + '</g>' + '<path d="M612 340 H866" stroke="#5a5287" stroke-width="10" stroke-linecap="round"/>')
    + "".join(f'<div class="cr" style="left:{x + w / 2:.0f}px;top:{y + h / 2 - 12:.0f}px">{t}</div>' for (x, y, w, h), t in zip(((100, 150, 120, 110), (230, 130, 130, 130), (370, 160, 120, 100), (500, 180, 100, 80)), ("Quotes", "Customer pricing", "CPQ", "Sales rooms")))
    + '<div class="lb" style="left:1010px;top:10px;width:380px">Your platform<span>Shopify, BigCommerce or WooCommerce: storefront and checkout</span></div>'
    + '<div class="lb" style="left:150px;top:310px;color:#fff">Buyience B2B layer</div>',
    css="""
.cr{position:absolute;transform:translateX(-50%);width:110px;text-align:center;font-size:15px;font-weight:800;color:#5b3d12;line-height:1.15}
.lb{position:absolute;width:300px;font-size:22px;font-weight:800;color:var(--ink)}.lb span{display:block;font-size:16px;font-weight:500;color:var(--body)}
""",
)

# ---------------------------------------------------------------- 6 the trail up
trail = '<path d="M180 470 C 400 470, 360 380, 480 370 S 640 300, 720 250 S 860 170, 900 110" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="14 10"/>'
camps = [(480, 370, "1", "Start where friction is highest", "often quoting or pricing"), (720, 250, "2", "Make that workflow modular", "connect it through APIs"), (900, 110, "3", "Evolve as you grow", "add capabilities one at a time")]
P(
    "a-trail-not-a-leap",
    "When composable commerce is the right choice",
    "Composable is a trail, not a leap",
    "Few teams go fully modular at once. Start where it hurts most and add capabilities as the business grows.",
    svg('<path d="M60 500 L560 160 L700 240 L920 60 L1364 500 Z" fill="#b9b4cf"/><path d="M920 60 L860 110 L900 120 L960 96 Z" fill="#fff"/>' + trail
        + "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="#6d5df6" stroke="#fff" stroke-width="4"/>' for x, y, _, _, _ in camps)
        + person(180, 470, shirt=ORANGE, s=0.9))
    + "".join(f'<div class="cn" style="left:{x}px;top:{y}px">{n}</div>' for x, y, n, _, _ in camps)
    + '<div class="cp" style="left:540px;top:410px">1 · Start where friction is highest<span>often quoting or pricing</span></div>'
    + '<div class="cp" style="left:1000px;top:230px">2 · Make that workflow modular<span>connect it through APIs</span></div>'
    + '<div class="cp" style="left:1000px;top:60px">3 · Evolve as you grow<span>add capabilities one at a time</span></div>',
    css="""
.cn{position:absolute;transform:translate(-50%,-50%);font-size:16px;font-weight:800;color:#fff}
.cp{position:absolute;width:330px;padding:10px 14px;background:#fff;border:1px solid var(--line);border-radius:10px;font-size:19px;font-weight:800;color:var(--ink);box-shadow:0 8px 18px rgba(27,19,64,.08)}.cp span{display:block;font-size:15px;font-weight:500;color:var(--body)}
""",
)
