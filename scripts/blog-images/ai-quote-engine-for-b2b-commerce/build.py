"""Infographics for 'Quote in B2B and AI quote engine: how it works'.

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
    return f'<path d="M{x - 18 * s} {y - 108 * s} L{x - 52 * s} {y - 158 * s} M{x + 18 * s} {y - 108 * s} L{x + 52 * s} {y - 158 * s}" stroke="{shirt}" stroke-width="{11 * s}" stroke-linecap="round"/>'


# ---------------------------------------------------------------- 0 hero: juggling four things
F = 500
balls = [(470, 250, "#2f6fe0", "Customer<br>expectations"), (610, 110, "#12a27e", "Margin<br>targets"), (814, 110, "#e8833a", "Operational<br>feasibility"), (954, 250, "#c847e9", "Approval<br>workflows")]
P(
    "juggling-every-quote",
    "Quote in B2B and the AI quote engine",
    "Every B2B quote is a juggling act",
    "Customer expectations, margin targets, what operations can deliver and who has to approve, all at the same time.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>'
        + '<path d="M470 250 C 500 120, 560 110, 610 110 C 680 40, 744 40, 814 110 C 864 110, 924 120, 954 250" fill="none" stroke="#c9c3e6" stroke-width="3" stroke-dasharray="8 8"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="64" fill="{c}"/>' for x, y, c, _ in balls)
        + person(712, F, shirt=PURPLE, s=1.6) + arms_up(712, F, 1.6)
        + person(1230, F, shirt=ORANGE, s=1.4, flip=True, arms="forward")
        + person(200, F, shirt=BLUE, s=1.4))
    + "".join(f'<div class="bl" style="left:{x}px;top:{y}px">{t}</div>' for x, y, _, t in balls)
    + '<div class="bubble" style="left:1090px;top:170px">“Any update on<br>that quote?”</div>'
    + '<div class="bubble" style="left:80px;top:170px">“Is that margin<br>approved yet?”</div>',
    css=BUB + ".bl{position:absolute;transform:translate(-50%,-50%);width:120px;text-align:center;font-size:15px;font-weight:700;color:#fff;line-height:1.2}",
)

# ---------------------------------------------------------------- 1 the relay that stalls
F = 470
runners = [(220, BLUE, "Sales"), (560, "#12a27e", "Finance"), (900, "#e8833a", "Operations")]
glass = ""
for x in (390, 730, 1070):
    glass += (f'<path d="M{x - 26} 250 H{x + 26} M{x - 26} 330 H{x + 26}" stroke="#a5814d" stroke-width="8" stroke-linecap="round"/>'
              f'<path d="M{x - 20} 254 L{x + 20} 254 L{x + 3} 290 L{x + 20} 326 L{x - 20} 326 L{x - 3} 290 Z" fill="#eaf4fb" stroke="#a9cfea" stroke-width="3"/>'
              f'<path d="M{x - 12} 262 L{x + 12} 262 L{x} 284 Z M{x - 16} 324 L{x + 16} 324 L{x} 310 Z" fill="#e8b04a"/>')
P(
    "the-relay-that-stalls",
    "Why quoting breaks down",
    "Every handoff waits, and the buyer doesn't",
    "Sales waits on finance, finance waits on clarity and operations checks late. By the time the quote arrives, momentum is gone.",
    svg(f'<rect x="40" y="{F}" width="1344" height="40" fill="#f1c9b0"/><line x1="40" y1="{F + 20}" x2="1384" y2="{F + 20}" stroke="#fff" stroke-width="3" stroke-dasharray="20 14"/>'
        + "".join(f'<rect x="1150" y="{F + i * 10}" width="10" height="10" fill="{"#3b3466" if (i + j) % 2 else "#fff"}" transform="translate({j * 10} 0)"/>' for i in range(4) for j in range(2))
        + glass
        + "".join(person(x, F, shirt=c, s=1.6, arms="forward") for x, c, _ in runners)
        + '<rect x="290" y="294" width="44" height="16" rx="4" fill="#fff" stroke="#3b3466" stroke-width="3"/>'
        + person(1270, F, shirt="#8f89b0", s=1.6, lean=6))
    + "".join(f'<div class="rn" style="left:{x}px">{t}</div>' for x, _, t in runners)
    + "".join(f'<div class="wt" style="left:{x}px">{t}</div>' for x, t in ((390, "waits on<br>finance"), (730, "waits on<br>clarity"), (1070, "checks<br>too late")))
    + '<div class="rn" style="left:1270px;color:var(--red)">Buyer moved on</div>',
    css="""
.rn{position:absolute;top:150px;white-space:nowrap;transform:translateX(-50%);font-size:22px;font-weight:800;color:var(--ink)}
.wt{position:absolute;top:180px;transform:translateX(-50%);width:160px;text-align:center;font-size:17px;font-weight:600;color:var(--body);line-height:1.25}
""",
)

# ---------------------------------------------------------------- 2 the rulebook that keeps growing
T = 440
books = [(300, 50, "2022", "38 rules", "#2f6fe0"), (520, 110, "2024", "140 rules", "#12a27e"), (780, 220, "2026", "412 rules", "#c847e9")]
bk = ""
for x, w, _, _, c in books:
    bk += f'<rect x="{x}" y="{T - 300}" width="{w}" height="300" rx="6" fill="{c}"/><rect x="{x + 6}" y="{T - 290}" width="{w - 12}" height="8" fill="#fff" opacity=".5"/><rect x="{x + 6}" y="{T - 18}" width="{w - 12}" height="8" fill="#fff" opacity=".5"/>'
tabs = "".join(f'<rect x="{x}" y="{T - 300 - h}" width="16" height="{h + 4}" rx="2" fill="{c}"/>' for x, h, c in ((540, 18, "#e8b04a"), (580, 26, "#f08a8a"), (796, 22, "#e8b04a"), (826, 34, "#f08a8a"), (860, 20, "#8fd3b6"), (896, 30, "#e8b04a"), (934, 16, "#f08a8a"), (966, 28, "#8fd3b6")))
P(
    "the-rulebook-that-keeps-growing",
    "The limits of rule-based quoting",
    "Rule-based CPQ grows with every exception",
    "Every new market, pricing model or special customer adds rules. Nothing learns from what actually won.",
    svg(f'<rect x="200" y="{T}" width="900" height="18" rx="4" fill="#a5814d"/><path d="M240 {T + 18} V500 M1060 {T + 18} V500" stroke="#8a6a3c" stroke-width="10"/>'
        + bk + tabs + person(1240, 500, shirt=ORANGE, s=1.4, flip=True))
    + "".join(f'<div class="sp" style="left:{x + w / 2:.0f}px">{n}</div><div class="yr" style="left:{x + w / 2:.0f}px">{y}</div>' for x, w, y, n, _ in books)
    + '<div class="nt" style="left:1120px;top:30px;transform:rotate(3deg)">Rule 212: if North region and qty &gt; 500, ask finance</div>'
    + '<div class="nt" style="left:1150px;top:150px;transform:rotate(-2deg)">Exception for Delta Fab: check with Priya</div>'
    + '<div class="ft">Enforces rules. Doesn’t learn from outcomes.</div>',
    css="""
.sp{position:absolute;top:240px;transform:translateX(-50%) rotate(-90deg);font-size:20px;font-weight:800;color:#fff;white-space:nowrap}
.yr{position:absolute;top:466px;transform:translateX(-50%);font-size:18px;font-weight:700;color:var(--mute);display:none}
.nt{position:absolute;width:220px;padding:12px 14px;background:#fff6d6;border:1px solid #efd98f;font-size:15px;font-weight:600;color:#5b4a12;line-height:1.3;box-shadow:0 8px 18px rgba(27,19,64,.08)}
.ft{position:absolute;left:200px;top:20px;width:560px;font-size:22px;font-weight:800;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 3 rally co-driver
car = ('<path d="M250 440 L250 360 Q 252 330 290 326 L480 318 L560 230 Q 572 220 590 220 L860 220 Q 884 220 900 236 L990 318 L1110 330 Q 1150 336 1156 372 L1160 440 Z" fill="#6d5df6"/>'
       '<path d="M590 240 L740 240 L740 318 L520 318 Z" fill="#efeaff"/><path d="M760 240 L870 240 Q 880 240 888 250 L950 318 L760 318 Z" fill="#efeaff"/>'
       '<rect x="250" y="390" width="910" height="10" fill="#5546d6"/><text x="640" y="400" font-size="0">.</text>'
       '<circle cx="410" cy="446" r="56" fill="#2c2350"/><circle cx="410" cy="446" r="24" fill="#c9c3e6"/><circle cx="1010" cy="446" r="56" fill="#2c2350"/><circle cx="1010" cy="446" r="24" fill="#c9c3e6"/>'
       '<circle cx="650" cy="276" r="26" fill="#f2c9a5"/><path d="M624 268 Q 628 246 650 248 Q 672 246 676 268 Q 664 258 624 268Z" fill="#2c2350"/><rect x="664" y="282" width="44" height="34" rx="3" fill="#fff" stroke="#3b3466" stroke-width="3"/>'
       '<circle cx="830" cy="276" r="26" fill="#f2c9a5"/><path d="M804 268 Q 808 246 830 248 Q 852 246 856 268 Q 844 258 804 268Z" fill="#2c2350"/><circle cx="890" cy="300" r="22" fill="none" stroke="#3b3466" stroke-width="7"/>')
P(
    "the-co-driver-not-the-driver",
    "What an AI quote engine changes",
    "AI reads the road. Your rep still drives.",
    "An AI quote engine gives context while the quote is being built: how similar deals went and where risk usually shows up.",
    svg(f'<line x1="40" y1="502" x2="1384" y2="502" stroke="#d9d4ec" stroke-width="4"/>' + car
        + '<path d="M150 420 H210 M120 450 H210" stroke="#c9c3e6" stroke-width="5" stroke-linecap="round"/>')
    + '<div class="bubble pn" style="left:80px;top:10px"><span>Co-driver notes</span>Similar deals closed at 8–11% off<br>This config was revised on 3 of the last 5 quotes<br>14% here drops below your margin floor</div>'
    + '<div class="tg" style="left:620px;top:150px">AI<br><em>context</em></div><div class="tg" style="left:830px;top:150px">Rep<br><em>decides</em></div>'
    + '<div class="bubble" style="left:1050px;top:90px;width:260px">You choose the price.<br><span style="font-weight:500;color:var(--body);font-size:16px">AI never sets it for you.</span></div>',
    css=BUB + """
.pn{width:450px;font-size:17px;line-height:1.7}.pn span{display:block;font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--acc)}
.tg{position:absolute;transform:translateX(-50%);text-align:center;font-size:18px;font-weight:800;color:var(--ink);line-height:1.1}.tg em{font-style:normal;font-size:14px;font-weight:600;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 4 the quote line
Y = 170
st = [(230, "Context", "customer history and similar past deals"), (471, "Configure", "valid combinations, issues flagged early"), (712, "Price", "margin impact and past patterns, you decide"),
      (953, "Approve", "standard quotes move, unusual ones get eyes"), (1194, "Learn", "accepted, revised or rejected feeds back")]
line = (f'<path d="M230 {Y} H1194" stroke="#6d5df6" stroke-width="14" stroke-linecap="round"/>'
        f'<path d="M1194 {Y} C 1400 {Y}, 1400 420, 1194 420 H230 C 24 420, 24 {Y}, 230 {Y}" fill="none" stroke="#12a27e" stroke-width="10" stroke-dasharray="2 18" stroke-linecap="round"/>'
        + "".join(f'<circle cx="{x}" cy="{Y}" r="22" fill="#fff" stroke="#3b3466" stroke-width="7"/>' for x, _, _ in st)
        + '<rect x="640" y="400" width="150" height="40" rx="12" fill="#12a27e"/><rect x="656" y="408" width="24" height="16" rx="3" fill="#e9fbf3"/><rect x="690" y="408" width="24" height="16" rx="3" fill="#e9fbf3"/><rect x="724" y="408" width="24" height="16" rx="3" fill="#e9fbf3"/><rect x="758" y="408" width="20" height="16" rx="3" fill="#e9fbf3"/>')
P(
    "the-quote-line",
    "How the Buyience AI quote engine works",
    "Five stops on every quote, with a loop back",
    "AI support runs through the whole quote, and every outcome flows back so the next quote starts smarter.",
    svg(line)
    + "".join(f'<div class="sn" style="left:{x}px">{n}</div><div class="sd" style="left:{x}px">{d}</div>' for x, n, d in st)
    + '<div class="lp">Learning loop<span>outcomes make the next quote more predictable</span></div>',
    css="""
.sn{position:absolute;top:100px;transform:translateX(-50%);font-size:24px;font-weight:800;color:var(--ink)}
.sd{position:absolute;top:214px;transform:translateX(-50%);width:210px;text-align:center;font-size:16px;color:var(--body);line-height:1.35}
.lp{position:absolute;left:512px;top:456px;width:400px;text-align:center;font-size:20px;font-weight:800;color:#12a27e}.lp span{display:block;font-size:15px;font-weight:500;color:var(--body)}
""",
)

# ---------------------------------------------------------------- 5 the right-sized lift
G = 420
crate = lambda x, y, w=90, h=70: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#e0b97a" stroke="#a5814d" stroke-width="4"/><path d="M{x} {y} L{x + w} {y + h} M{x + w} {y} L{x} {y + h}" stroke="#a5814d" stroke-width="3"/>'
crane = ('<rect x="170" y="40" width="34" height="380" fill="#e8b04a"/>' + "".join(f'<path d="M170 {y} L204 {y + 34}" stroke="#a87b1f" stroke-width="3"/>' for y in range(44, 410, 34))
         + '<rect x="80" y="30" width="420" height="26" fill="#e8b04a"/><rect x="60" y="56" width="70" height="44" fill="#8f89b0"/><rect x="120" y="400" width="140" height="20" fill="#3b3466"/>'
         + '<line x1="440" y1="56" x2="440" y2="300" stroke="#3b3466" stroke-width="3"/>' + crate(410, 300, 60, 46))
forklift = ('<rect x="1000" y="300" width="200" height="90" rx="10" fill="#6d5df6"/><path d="M1020 300 V200 H1120 L1140 300" fill="none" stroke="#3b3466" stroke-width="8"/>'
            '<circle cx="1040" cy="392" r="28" fill="#2c2350"/><circle cx="1160" cy="392" r="28" fill="#2c2350"/>'
            '<rect x="1206" y="150" width="14" height="270" fill="#3b3466"/><rect x="1220" y="330" width="100" height="10" fill="#3b3466"/>' + crate(1226, 240, 90, 90)
            + '<circle cx="1080" cy="250" r="20" fill="#f2c9a5"/><rect x="1064" y="268" width="34" height="36" rx="10" fill="#e8833a"/>')
P(
    "the-right-sized-lift",
    "Why this matters for growing B2B teams",
    "Too heavy, too manual, or the right size",
    "Growing B2B teams sit between enterprise CPQ that takes months to set up and spreadsheets that no longer scale.",
    svg(f'<line x1="40" y1="{G}" x2="1384" y2="{G}" stroke="#d9d4ec" stroke-width="4"/>' + crane + forklift
        + crate(572, 350) + person(720, G, shirt=BLUE, s=1.3, arms="push", flip=True, lean=-14)
        + '<path d="M760 190 q 8 -14 0 -26 M786 200 q 10 -16 0 -30" fill="none" stroke="#a9cfea" stroke-width="4" stroke-linecap="round"/>')
    + "".join(f'<div class="ol" style="left:{x}px"><b style="color:{c}">{t}</b>{d}</div>' for x, c, t, d in ((280, "var(--ink)", "Enterprise CPQ", "powerful, but months to set up and a team to run"), (670, "var(--ink)", "Spreadsheets and email", "fine for a few quotes, breaks as you grow"), (1160, "var(--acc)", "Buyience", "built for real B2B complexity without the overhead")))
    + '<div class="qt" style="left:617px;top:376px">Quote</div><div class="qt" style="left:1271px;top:276px">Quote</div>',
    css="""
.ol{position:absolute;top:440px;transform:translateX(-50%);width:330px;text-align:center;font-size:16px;color:var(--body)}.ol b{display:block;font-size:22px;margin-bottom:2px}
.qt{position:absolute;transform:translateX(-50%);font-size:15px;font-weight:800;color:#5b3d12;background:#e0b97a;padding:0 4px}
""",
)
