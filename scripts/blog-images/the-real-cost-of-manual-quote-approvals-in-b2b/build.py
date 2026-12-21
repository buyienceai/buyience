"""Infographics for 'The real cost of manual quote approvals in B2B'.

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
BUB = ".bubble{position:absolute;background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 16px;font-size:18px;font-weight:600;color:var(--ink);line-height:1.35;box-shadow:0 10px 26px rgba(27,19,64,.08)}"


def paper(x, y, w, h, rot=0, fill="#fff"):
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="#d6d2e6" stroke-width="2"/></g>')


# ---------------------------------------------------------------- 0 hero: the manager buried in approvals
F = 500
desk = ('<rect x="400" y="330" width="640" height="20" rx="4" fill="#a5814d"/>'
        '<rect x="420" y="350" width="600" height="150" fill="#c99a5b"/>'
        '<line x1="720" y1="360" x2="720" y2="490" stroke="#b98a4f" stroke-width="3"/>')
stack = ""
y = 330
for i in range(16):
    y -= 16
    stack += paper(470 + (i * 7) % 18 - 9, y, 180, 14, [-2, 1, 3, -1, 2, -3, 0, 2][i % 8])
tags = "".join(f'<rect x="{x}" y="{yy}" width="44" height="14" rx="2" fill="#ffe27a" transform="rotate({r} {x} {yy})"/>' for x, yy, r in ((640, 300, 8), (450, 254, -10), (646, 206, 6), (452, 158, -8), (642, 110, 10)))
P(
    "buried-in-approvals",
    "The real cost of manual quote approvals",
    "Approval delays are a workflow problem",
    "It's rarely a people problem. When every quote needs a sign-off, the manager's inbox becomes the slowest stage of the sale.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>'
        + person(860, 400, shirt="#3b3466", arms="forward", flip=True, s=1.2)
        + desk + stack + tags
        + person(200, F, shirt=PURPLE, s=1.15) + person(1250, F, shirt=ORANGE, s=1.15, flip=True)
        + '<circle cx="1000" cy="110" r="52" fill="#fff" stroke="#d6d2e6" stroke-width="5"/><line x1="1000" y1="110" x2="1000" y2="76" stroke="#3b3466" stroke-width="5" stroke-linecap="round"/><line x1="1000" y1="110" x2="1026" y2="122" stroke="#3b3466" stroke-width="5" stroke-linecap="round"/>')
    + '<div class="bubble" style="left:90px;top:200px">“Can you approve<br>Delta Fab at 12%?”</div>'
    + '<div class="bubble" style="left:1150px;top:200px">“Any update<br>on my quote?”</div>'
    + '<div class="cnt">47 waiting</div>',
    css=BUB + ".cnt{position:absolute;left:470px;top:16px;width:180px;text-align:center;font-family:'JetBrains Mono';font-size:18px;font-weight:700;color:var(--red)}",
)

# ---------------------------------------------------------------- 1 Approval Drag Index: a boat dragging three weights
W = 220
boat = ('<path d="M130 210 L560 210 L510 270 L180 270 Z" fill="#6d5df6"/>'
        '<line x1="330" y1="210" x2="330" y2="60" stroke="#3b3466" stroke-width="6"/>'
        '<path d="M336 66 L456 130 L336 194 Z" fill="#fff" stroke="#d6d2e6" stroke-width="3"/>')
wts = [(720, "2.9 days", "average wait for approval"), (960, "78%", "of quotes sent for review"), (1200, "23%", "sent back at least once")]
chain = '<path d="M540 236 C 600 330, 640 420, 680 440 L 1200 440" fill="none" stroke="#6b6890" stroke-width="5" stroke-dasharray="14 6"/>'
weights = "".join(f'<path d="M{x - 70} 470 L{x - 52} 400 H{x + 52} L{x + 70} 470 Z" fill="#3b3466"/><circle cx="{x}" cy="398" r="20" fill="none" stroke="#3b3466" stroke-width="8"/>' for x, _, _ in wts)
P(
    "the-approval-drag-index",
    "The Approval Drag Index",
    "Every deal drags three weights behind it",
    "Approval drag = average approval time × share of quotes reviewed × how often quotes are sent back.",
    svg(f'<rect x="0" y="{W}" width="1424" height="{520 - W}" fill="#eaf4fb"/><rect x="0" y="470" width="1424" height="50" fill="#d7c9a8"/>'
        + "".join(f'<path d="M{x} {W} q 20 -8 40 0 t 40 0" fill="none" stroke="#a9cfea" stroke-width="3"/>' for x in (640, 860, 1080, 1280))
        + chain + weights + boat)
    + "".join(f'<div class="wl" style="left:{x}px"><b>{a}</b>{b}</div>' for x, a, b in wts)
    + '<div class="fl">Deal · ₹8.4L</div>'
    + '<div class="ex">Example: a 42-rep distribution team</div>',
    css="""
.wl{position:absolute;top:290px;transform:translateX(-50%);width:220px;text-align:center;font-size:16px;font-weight:600;color:#1d4f80;line-height:1.3}.wl b{display:block;font-family:'JetBrains Mono';font-size:26px;color:var(--ink);margin-bottom:2px}
.fl{position:absolute;left:180px;top:226px;width:330px;text-align:center;color:#fff;font-size:18px;font-weight:800}
.ex{position:absolute;left:640px;top:90px;font-size:20px;font-weight:700;color:var(--ink)}
""",
)

# ---------------------------------------------------------------- 2 momentum: coffee cooling day by day
T = 400
cups, ch = "", ""
days = [("Day 0", "Buyer asks for a price", "#e8833a", 3), ("Day 1", "Waiting for approval", "#d99a6a", 2), ("Day 2", "Sent back, resubmitted", "#b9a8a0", 1), ("Day 3", "A competitor already quoted", "#9fb3c8", 0)]
for i, (d, t, c, st) in enumerate(days):
    cx = 220 + i * 330
    cups += (f'<path d="M{cx - 80} {T - 170} H{cx + 80} L{cx + 66} {T} H{cx - 66} Z" fill="#fff" stroke="#d6d2e6" stroke-width="4"/>'
             f'<rect x="{cx - 74}" y="{T - 158}" width="148" height="14" rx="4" fill="{c}"/>'
             f'<path d="M{cx + 76} {T - 140} q 50 10 34 56 q -8 22 -38 26" fill="none" stroke="#d6d2e6" stroke-width="8"/>'
             f'<ellipse cx="{cx}" cy="{T + 6}" rx="110" ry="10" fill="#e3dff0"/>'
             + "".join(f'<path d="M{cx - 30 + k * 30} {T - 190} q -16 -24 0 -48 q 16 -24 0 -48" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" opacity=".7"/>' for k in range(st)))
    ch += f'<div class="dy" style="left:{cx}px"><b style="color:{c}">{d}</b>{t}</div>'
P(
    "buyer-interest-cools",
    "Cost #1: momentum loss",
    "Buyer interest cools while the quote waits",
    "Interest peaks the moment a buyer asks for a price. Every day of waiting hands the deal to someone faster.",
    svg(f'<line x1="40" y1="{T + 16}" x2="1384" y2="{T + 16}" stroke="#d9d4ec" stroke-width="4"/>' + cups) + ch,
    css=".dy{position:absolute;top:434px;transform:translateX(-50%);width:260px;text-align:center;font-size:17px;color:var(--body);font-weight:600}.dy b{display:block;font-size:20px;margin-bottom:2px}",
)

# ---------------------------------------------------------------- 3 discount padding in a measuring jug
B, H = 480, 440  # jug bottom y, 0..20% over H px
pp = H / 20
jx, jw = 470, 300
lvl = lambda p: B - p * pp
jug = (f'<path d="M{jx} {B - H} L{jx} {B - 20} Q{jx} {B} {jx + 20} {B} L{jx + jw - 20} {B} Q{jx + jw} {B} {jx + jw} {B - 20} L{jx + jw} {B - H}" fill="#f4fbff" stroke="#a9cfea" stroke-width="5"/>'
       f'<rect x="{jx + 3}" y="{lvl(8)}" width="{jw - 6}" height="{lvl(0) - lvl(8) - 3}" fill="#8fc3ea"/>'
       f'<rect x="{jx + 3}" y="{lvl(14)}" width="{jw - 6}" height="{lvl(8) - lvl(14)}" fill="#f6a7a9"/>'
       + "".join(f'<line x1="{jx}" y1="{lvl(p)}" x2="{jx + (34 if p % 5 == 0 else 18)}" y2="{lvl(p)}" stroke="#5b8fbf" stroke-width="3"/>' for p in range(1, 20))
       + "".join(f'<text x="{jx + 42}" y="{lvl(p) + 6}" font-family="JetBrains Mono" font-size="16" fill="#5b8fbf">{p}%</text>' for p in (5, 10, 15)))
marks = (f'<line x1="{jx + jw}" y1="{lvl(8)}" x2="{jx + jw + 60}" y2="{lvl(8)}" stroke="#2f6fe0" stroke-width="3"/>'
         f'<line x1="{jx + jw}" y1="{lvl(14)}" x2="{jx + jw + 60}" y2="{lvl(14)}" stroke="var(--red)" stroke-width="3"/>')
P(
    "padding-the-discount",
    "Cost #2: discount behaviour distortion",
    "Reps ask for more so they only ask once",
    "Slow approvals teach reps to pad discounts up front. The extra points are margin the buyer never needed.",
    svg(jug + marks + person(250, 500, shirt=PURPLE, s=1.15))
    + f'<div class="mk" style="top:{lvl(14) - 22:.0f}px;color:var(--red)"><b>14%</b>what the rep asked for</div>'
    + f'<div class="mk" style="top:{lvl(8) - 22:.0f}px;color:#2f6fe0"><b>8%</b>what the buyer needed</div>'
    + f'<div class="gv" style="top:{lvl(8) + 56:.0f}px">{icon("triangle-alert", 18, "var(--red)")}6 points of margin given away to avoid a second approval round</div>'
    + '<div class="bubble" style="left:110px;top:150px">“I’ll ask for 14%<br>so I don’t get<br>sent back.”</div>',
    css=BUB + f"""
.mk{{position:absolute;left:{jx + jw + 74}px;font-size:18px;font-weight:600;color:var(--body)}}.mk b{{display:block;font-family:'JetBrains Mono';font-size:30px}}
.gv{{position:absolute;left:{jx + jw + 74}px;width:420px;display:flex;gap:8px;align-items:flex-start;font-size:17px;font-weight:600;color:var(--red);line-height:1.35}}.gv svg{{flex:none;margin-top:2px}}
""",
)

# ---------------------------------------------------------------- 4 sieve: managers only review the rocks
rim_y = 190
sieve = (f'<path d="M452 {rim_y} Q 712 440 972 {rim_y}" fill="#efeaff" stroke="#8f89b0" stroke-width="5"/>'
         + "".join(f'<line x1="{x}" y1="{rim_y + 4}" x2="{x}" y2="{rim_y + 4 + (1 - ((x - 712) / 260) ** 2) * 118:.0f}" stroke="#c9c2e0" stroke-width="2"/>' for x in range(482, 960, 26))
         + f'<ellipse cx="712" cy="{rim_y}" rx="260" ry="30" fill="none" stroke="#8f89b0" stroke-width="6"/>'
         + f'<rect x="968" y="{rim_y - 8}" width="170" height="16" rx="8" fill="#8f89b0"/>')
rocks = [(566, "−22% discount"), (712, "90-day terms"), (858, "Custom clause")]
rk = "".join(f'<path d="M{x - 68} {rim_y + 6} Q {x - 72} {rim_y - 52} {x - 10} {rim_y - 62} Q {x + 62} {rim_y - 64} {x + 66} {rim_y - 8} Q {x + 34} {rim_y + 16} {x - 68} {rim_y + 6} Z" fill="#7c7896"/>' for x, _ in rocks)
falling = "".join(paper(x, y, 40, 30, r) for x, y, r in ((540, 20, -12), (640, 50, 8), (760, 14, -6), (850, 60, 14), (700, 86, -3)))
through = "".join(paper(x, y, 30, 22, r) for x, y, r in ((672, 352, 10), (740, 386, -8), (704, 420, 4)))
tray = '<rect x="560" y="460" width="300" height="40" rx="6" fill="#d9f2e6" stroke="#9fdcc6" stroke-width="3"/>' + "".join(paper(590 + i * 6, 452 - i * 6, 220, 10, 0) for i in range(3))
P(
    "only-exceptions-get-caught",
    "Cost #3: managerial bandwidth",
    "Managers should only see what the sieve catches",
    "Quotes inside the guardrails fall straight through. Only real exceptions stay behind for a human decision.",
    svg(sieve + rk + falling + through + tray + person(1200, 500, shirt="#3b3466", s=1.15, flip=True))
    + "".join(f'<div class="rl" style="left:{x}px;top:{rim_y - 42}px">{t}</div>' for x, t in rocks)
    + '<div class="bubble" style="left:1110px;top:232px">“Only these<br>three need me.”</div>'
    + '<div class="in">84 quotes this week</div><div class="tl">81 auto-approved within guardrails</div>',
    css=BUB + """
.rl{position:absolute;transform:translateX(-50%);color:#fff;font-size:14px;font-weight:700;white-space:nowrap}
.in{position:absolute;left:250px;top:40px;font-size:20px;font-weight:700;color:var(--ink)}
.tl{position:absolute;left:880px;top:468px;font-size:17px;font-weight:700;color:var(--green)}
""",
)

# ---------------------------------------------------------------- 5 snowball rolling downhill
x0, y0, x1, y1 = 40, 110, 1384, 470
a = math.atan2(y1 - y0, x1 - x0)
ny = lambda x: y0 + (x - x0) * (y1 - y0) / (x1 - x0)
balls = [(170, 22, "Wrong SKU set-up"), (380, 38, "Rebill"), (640, 58, "Credit memo"), (930, 80, "Delayed revenue"), (1230, 104, "Lost buyer trust")]
bs, bh = "", ""
for x, r, t in balls:
    cx, cy = x + r * math.sin(a), ny(x) - r * math.cos(a)
    bs += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r}" fill="#fff" stroke="#c9d6e6" stroke-width="4"/><path d="M{cx - r * .5:.0f} {cy - r * .2:.0f} q {r * .3:.0f} {-r * .3:.0f} {r * .6:.0f} 0" fill="none" stroke="#dbe6f2" stroke-width="3"/>'
    bh += f'<div class="bt" style="left:{cx:.0f}px;top:{cy - r - 34:.0f}px">{t}</div>'
P(
    "errors-snowball-after-signature",
    "Cost #4: post-close revenue leakage",
    "Errors found after signature snowball",
    "A check skipped at quote time comes back as a rebill, a credit memo, late revenue and a buyer who trusts you less.",
    svg(f'<path d="M{x0} {y0} L{x1} {y1} L{x1} 520 L{x0} 520 Z" fill="#eef3f9"/><line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#c9d6e6" stroke-width="5"/>' + bs)
    + bh + '<div class="st">Caught at quote time, this costs one edit.</div>',
    css=".bt{position:absolute;transform:translateX(-50%);font-size:18px;font-weight:700;color:var(--ink);white-space:nowrap}"
    ".st{position:absolute;left:60px;top:300px;width:420px;font-size:19px;font-weight:600;color:var(--green)}",
)

# ---------------------------------------------------------------- 6 gatekeeper vs guardrails
def car(x, y, col, w=96):
    return (f'<path d="M{x + 16} {y - 14} L{x + 30} {y - 34} H{x + 66} L{x + 80} {y - 14} Z" fill="{col}" opacity=".75"/>'
            f'<rect x="{x}" y="{y - 16}" width="{w}" height="28" rx="9" fill="{col}"/>'
            f'<circle cx="{x + 22}" cy="{y + 14}" r="9" fill="#3b3466"/><circle cx="{x + 74}" cy="{y + 14}" r="9" fill="#3b3466"/>')


R1, R2 = 170, 380
road = lambda y: f'<rect x="300" y="{y - 40}" width="960" height="80" fill="#ece9f5"/>' + "".join(f'<rect x="{x}" y="{y + 30}" width="44" height="5" rx="2" fill="#fff"/>' for x in range(320, 1240, 90))
gate = (f'<rect x="980" y="{R1 - 110}" width="70" height="80" rx="6" fill="#fff" stroke="#d6d2e6" stroke-width="3"/>'
        f'<rect x="1010" y="{R1 - 30}" width="14" height="60" fill="#8f89b0"/>'
        f'<rect x="900" y="{R1 - 8}" width="124" height="12" rx="6" fill="#e5484d"/>'
        + "".join(f'<rect x="{900 + k * 30}" y="{R1 - 8}" width="14" height="12" fill="#fff"/>' for k in range(4)))
q1 = "".join(car(x, R1 + 18, c) for x, c in ((780, "#8fb3f0"), (670, "#b39bf7"), (560, "#f0b27a"), (450, "#9fdcc6"), (340, "#c9c2e0")))
rails = "".join(f'<line x1="300" y1="{y}" x2="1260" y2="{y}" stroke="#8f89b0" stroke-width="4"/>' + "".join(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 14}" stroke="#8f89b0" stroke-width="4"/>' for x in range(320, 1260, 60)) for y in (R2 - 58,))
rails += f'<line x1="300" y1="{R2 + 50}" x2="640" y2="{R2 + 50}" stroke="#8f89b0" stroke-width="4"/><line x1="820" y1="{R2 + 50}" x2="1260" y2="{R2 + 50}" stroke="#8f89b0" stroke-width="4"/>'
bay = f'<path d="M640 {R2 + 40} L670 {R2 + 100} H790 L820 {R2 + 40} Z" fill="#ece9f5"/>'
q2 = "".join(car(x, R2 + 18, c) for x, c in ((360, "#8fb3f0"), (560, "#b39bf7"), (880, "#f0b27a"), (1080, "#9fdcc6"))) + car(682, R2 + 82, "#e5484d")
dest = "".join(f'<rect x="1270" y="{y - 60}" width="110" height="100" rx="8" fill="#fff" stroke="#d6d2e6" stroke-width="3"/><path d="M1270 {y - 60} L1325 {y - 92} L1380 {y - 60}" fill="#c9c2e0"/>' for y in (R1, R2))
P(
    "gatekeepers-vs-guardrails",
    "Policy-based vs automated approvals",
    "Gatekeepers stop everything. Guardrails stop risk.",
    "Manual policy queues every deal at one barrier. Automated rules let compliant quotes flow and pull over only the exceptions.",
    svg(road(R1) + road(R2) + bay + gate + q1 + rails + q2 + dest)
    + f'<div class="rd" style="top:{R1 - 30}px">Policy-based<em>every quote waits for a person</em></div>'
    + f'<div class="rd" style="top:{R2 - 30}px;color:var(--acc)">Automated<em>only exceptions pull over</em></div>'
    + f'<div class="ds" style="top:{R1 - 20}px">Order</div><div class="ds" style="top:{R2 - 20}px">Order</div>'
    + f'<div class="xl" style="top:{R2 + 70}px">−22% discount · manager review</div>',
    css="""
.rd{position:absolute;left:30px;width:250px;font-size:21px;font-weight:800;color:var(--ink)}.rd em{display:block;font-style:normal;font-size:15px;font-weight:500;color:var(--body);margin-top:4px}
.ds{position:absolute;left:1270px;width:110px;text-align:center;font-size:16px;font-weight:700;color:var(--ink)}
.xl{position:absolute;left:830px;font-size:15px;font-weight:700;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 7 two trays and a rubber stamp
D_ = 440
def tray(x, n):
    s = f'<rect x="{x}" y="{D_ - 30}" width="300" height="30" rx="6" fill="#fff" stroke="#c9c2e0" stroke-width="4"/>'
    for i in range(n):
        s += paper(x + 30 + (i * 5) % 12 - 6, D_ - 36 - i * 13, 240, 11, [1, -1, 2, -2, 0][i % 5])
    return s, D_ - 36 - (n - 1) * 13


t1, top1 = tray(250, 12)
t2, top2 = tray(800, 18)
stamp = (f'<rect x="880" y="{top2 - 34}" width="140" height="30" rx="4" fill="#e5484d"/>'
         f'<rect x="938" y="{top2 - 110}" width="24" height="76" rx="6" fill="#3b3466"/>'
         f'<ellipse cx="950" cy="{top2 - 120}" rx="42" ry="22" fill="#3b3466"/>')
P(
    "most-approvals-are-rubber-stamps",
    "A simple self-diagnostic",
    "Most approval work is rubber-stamping",
    "Sort a week of approvals. Many teams find the bigger pile never needed human judgment.",
    svg(f'<rect x="120" y="{D_}" width="1184" height="18" rx="4" fill="#a5814d"/>' + t1 + t2 + stamp)
    + f'<div class="tr" style="left:400px"><b>about 40%</b>needed real judgment</div>'
    + f'<div class="tr" style="left:950px;color:var(--red)"><b>about 60%</b>low-risk, approved on sight</div>',
    css=".tr{position:absolute;top:462px;transform:translateX(-50%);width:420px;text-align:center;font-size:16px;font-weight:600;color:var(--body)}.tr b{font-family:'JetBrains Mono';font-size:19px;color:var(--ink);margin-right:8px}",
)
