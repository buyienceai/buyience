"""Infographics for 'Why manual B2B quoting is costing you deals'.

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

# ---------------------------------------------------------------- 0 hero: the broken bridge
C = 300
ry = lambda t: C + 90 * 4 * t * (1 - t)
rx = lambda t: 300 + 824 * t
deck_l = " ".join(f"{rx(t / 100):.0f},{ry(t / 100):.0f}" for t in range(0, 37))
deck_r = " ".join(f"{rx(t / 100):.0f},{ry(t / 100):.0f}" for t in range(68, 101))
planks = "".join(f'<line x1="{rx(t / 100):.0f}" y1="{ry(t / 100) - 6:.0f}" x2="{rx(t / 100):.0f}" y2="{ry(t / 100) + 10:.0f}" stroke="#a5814d" stroke-width="12"/>' for t in list(range(3, 36, 4)) + list(range(70, 98, 4)))
rail = lambda t: ry(t) - 70
hand = '<path d="M300 230 Q 712 350 1124 230" fill="none" stroke="#a5814d" stroke-width="4"/>'
sus = "".join(f'<line x1="{rx(t / 100):.0f}" y1="{230 + 120 * 4 * (t / 100) * (1 - t / 100) / 1:.0f}" x2="{rx(t / 100):.0f}" y2="{ry(t / 100):.0f}" stroke="#c9a77a" stroke-width="2"/>' for t in list(range(7, 36, 8)) + list(range(72, 98, 8)))
dang = (f'<path d="M{rx(.36):.0f} {ry(.36):.0f} q 10 40 -6 90" fill="none" stroke="#a5814d" stroke-width="5"/>'
        f'<path d="M{rx(.68):.0f} {ry(.68):.0f} q -10 40 8 80" fill="none" stroke="#a5814d" stroke-width="5"/>')
P(
    "the-gap-after-create-quote",
    "Why manual B2B quoting is costing you deals",
    "Deals fall through the gap after “Create quote”",
    "The quote screen was never the problem. Deals die in the price checks, approvals and ERP checks that follow.",
    svg('<rect x="300" y="300" width="824" height="220" fill="#2a2450"/>'
        '<path d="M0 300 H300 L320 520 H0 Z" fill="#d7c9a8"/><path d="M1124 300 H1424 V520 H1104 Z" fill="#d7c9a8"/>'
        '<rect x="0" y="292" width="306" height="12" fill="#9fcf8f"/><rect x="1118" y="292" width="306" height="12" fill="#9fcf8f"/>'
        + hand + sus + f'<polyline points="{deck_l}" fill="none" stroke="#a5814d" stroke-width="5"/><polyline points="{deck_r}" fill="none" stroke="#a5814d" stroke-width="5"/>' + planks + dang
        + person(170, 296, shirt=PURPLE, arms="forward", s=1.05) + person(1270, 296, shirt=ORANGE, s=1.05, flip=True)
        + '<g transform="rotate(-8 236 200)"><rect x="214" y="170" width="46" height="58" rx="3" fill="#fff" stroke="#d6d2e6" stroke-width="2"/><rect x="222" y="182" width="30" height="5" fill="#c9c2e0"/><rect x="222" y="194" width="22" height="5" fill="#c9c2e0"/></g>')
    + '<div class="gp">price check · approval · ERP check · revision</div>'
    + '<div class="bubble" style="left:1110px;top:40px">“Can you send<br>a quote?”</div>'
    + '<div class="bubble" style="left:60px;top:40px">“It’s ready…<br>once it’s approved.”</div>',
    css=BUB + ".gp{position:absolute;left:300px;top:460px;width:824px;text-align:center;font-size:19px;font-weight:700;color:#cfc9ee;letter-spacing:.02em}",
)

# ---------------------------------------------------------------- 1 the case file
tl = [("Mon 9:10", "Buyer asks for a quote"), ("Mon 11:30", "Needs 9% off, above the rep's limit"), ("Tue to Thu", "Approver travelling, quote waits"),
      ("Fri", "Competitor sends a quote in 48 h"), ("Mon", "Our quote finally goes out")]
P(
    "logged-as-competitive-loss",
    "The hidden cost: deal leakage",
    "Logged as a competitive loss. Really a quoting failure.",
    "Deals that leak while a quote waits for approval show up in the CRM as losses to a competitor.",
    """
<div class="fold"></div>
<div class="pg pl"><div class="ph">CRM opportunity</div>
<div class="fd"><span>Account</span><b>Delta Fab</b></div><div class="fd"><span>Value</span><b>₹6.2L</b></div>
<div class="fd"><span>Stage</span><b>Closed lost</b></div><div class="fd"><span>Loss reason</span><b class="rs">Competitive loss</b></div>
<div class="stp">Lost</div></div>
<div class="pg pr"><div class="ph">What actually happened</div>"""
    + "".join(f'<div class="tl"><span>{a}</span>{b}</div>' for a, b in tl)
    + "</div>",
    css="""
.fold{position:absolute;left:230px;top:10px;width:964px;height:500px;border-radius:16px;background:#e8c98f;box-shadow:0 16px 30px rgba(120,90,20,.18)}
.pg{position:absolute;top:30px;width:440px;height:460px;background:#fff;border-radius:8px;padding:28px 30px;box-shadow:0 4px 10px rgba(27,19,64,.08)}
.pl{left:252px;transform:rotate(-1deg)}.pr{left:732px;background:#fffdf3;transform:rotate(1deg)}
.ph{font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mute);margin-bottom:16px}
.fd{display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid var(--line);font-size:18px;color:var(--body)}.fd b{color:var(--ink)}.fd .rs{color:var(--red)}
.stp{position:absolute;left:150px;bottom:60px;transform:rotate(-12deg);border:4px solid var(--red);color:var(--red);border-radius:10px;padding:6px 22px;font-size:34px;font-weight:800;text-transform:uppercase;letter-spacing:.1em;opacity:.85}
.tl{display:grid;grid-template-columns:110px 1fr;gap:10px;padding:11px 0;border-bottom:1px dashed #e8e0c8;font-family:'Caveat','Comic Sans MS',cursive;font-size:22px;color:#2f4fa8;line-height:1.15}.tl span{color:#8a6a1c;font-weight:700}
""",
)

# ---------------------------------------------------------------- 2 tape measure: build time vs wait time
TY = 236
segs = [(226, 300, "#6d5df6", "Building the quote", "20 min"), (300, 560, "#f0b27a", "Price check", "half a day"), (560, 980, "#e5484d", "Approval", "2 days"),
        (980, 1150, "#f0b27a", "ERP check", "half a day"), (1150, 1300, "#c9a0a0", "Revision", "4 hours")]
tape = (f'<rect x="200" y="{TY}" width="1120" height="56" fill="#ffd95a" stroke="#d9a520" stroke-width="3"/>'
        + "".join(f'<line x1="{x}" y1="{TY}" x2="{x}" y2="{TY + (22 if x % 50 == 0 else 12)}" stroke="#7a5c10" stroke-width="2"/>' for x in range(220, 1320, 10))
        + f'<rect x="1316" y="{TY - 14}" width="14" height="84" rx="3" fill="#8f89b0"/>'
        + f'<circle cx="120" cy="{TY + 28}" r="96" fill="#3b3466"/><circle cx="120" cy="{TY + 28}" r="36" fill="#4a4373"/><circle cx="120" cy="{TY + 28}" r="10" fill="#8f89b0"/>')
bars = "".join(f'<rect x="{a + 2}" y="{TY + 30}" width="{b - a - 4}" height="22" rx="3" fill="{c}" opacity=".9"/>' for a, b, c, *_ in segs)
brk = "".join(f'<path d="M{a + 4} {TY + 70} V{TY + 82} H{b - 4} V{TY + 70}" fill="none" stroke="{c}" stroke-width="3"/>' for a, b, c, *_ in segs)
P(
    "build-time-vs-wait-time",
    "Why teams misdiagnose the problem",
    "A faster quote screen saves the shortest part",
    "Reps spend minutes building a quote and days waiting for prices, approvals and ERP checks.",
    svg(tape + bars + brk)
    + "".join(f'<div class="sg" style="left:{(a + b) / 2:.0f}px;color:{c}"><b>{t}</b>{d}</div>' for a, b, c, t, d in segs[1:])
    + f'<div class="sg0"><b>Building the quote · 20 min</b>the only part a new quote tool speeds up</div>'
    + f'<div class="tt">{icon("clock", 20, "var(--red)")} about 3 days from “Create quote” to the buyer’s inbox</div>'
    + svg(f'<path d="M263 {TY - 8} V{TY - 40}" stroke="#6d5df6" stroke-width="3"/>'),
    css=f"""
.sg{{position:absolute;top:{TY + 96}px;transform:translateX(-50%);text-align:center;font-size:17px;font-weight:600;white-space:nowrap}}.sg b{{display:block;font-size:21px;color:var(--ink)}}
.tt{{position:absolute;left:0;top:{TY + 200}px;width:1424px;display:flex;gap:8px;justify-content:center;align-items:center;font-size:22px;font-weight:700;color:var(--ink)}}
.sg0{{position:absolute;left:248px;top:{TY - 104}px;font-size:16px;font-weight:600;color:var(--acc)}}.sg0 b{{display:block;font-size:20px;color:var(--ink)}}
""",
)

# ---------------------------------------------------------------- 3 tree: quote is the fruit, decisions are the roots
G = 300
roots = [(250, "Which price applies?"), (560, "What can this rep approve?"), (870, "Who signs off exceptions?"), (1180, "Do the terms match ERP?")]
rt = "".join(f'<path d="M{702 + i * 7} {G} C {702 + i * 7} {G + 60}, {x} {G + 30}, {x} {G + 110}" fill="none" stroke="#8a6a3c" stroke-width="{10 - i}" stroke-linecap="round"/>' for i, (x, _) in enumerate(roots))
tree = (f'<rect x="0" y="{G}" width="1424" height="{520 - G}" fill="#efe4d0"/><rect x="0" y="{G - 6}" width="1424" height="10" fill="#9fcf8f"/>'
        + rt
        + f'<path d="M690 {G} L698 120 H726 L734 {G} Z" fill="#8a6a3c"/>'
        + '<path d="M712 160 L640 110 M712 180 L790 120" stroke="#8a6a3c" stroke-width="12" stroke-linecap="round"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in ((620, 118, 66, "#7cc48f"), (712, 92, 76, "#8fd2a0"), (810, 122, 68, "#7cc48f"), (712, 150, 56, "#6fb882")))
        + '<line x1="760" y1="150" x2="760" y2="178" stroke="#6b6890" stroke-width="2"/>'
        + '<g transform="rotate(6 760 210)"><rect x="732" y="176" width="56" height="70" rx="3" fill="#fff" stroke="#d6d2e6" stroke-width="2"/><rect x="740" y="190" width="38" height="5" fill="#c9c2e0"/><rect x="740" y="202" width="28" height="5" fill="#c9c2e0"/><rect x="740" y="226" width="40" height="8" fill="#6d5df6"/></g>')
P(
    "the-quote-is-the-fruit",
    "Quoting is a process, not a document",
    "The quote is the fruit. The decisions are the roots.",
    "A polished PDF can't fix a wrong price or an unclear approval. Those are decided underground, before the document.",
    svg(tree)
    + "".join(f'<div class="rq" style="left:{x}px">{t}</div>' for x, t in roots)
    + '<div class="ab">What buyers see</div><div class="ab" style="top:316px;color:#8a6a3c">Where the quote is really decided</div>'
    + '<div class="ql">Quote PDF</div>',
    css="""
.rq{position:absolute;top:422px;transform:translateX(-50%);width:280px;text-align:center;font-size:19px;font-weight:700;color:#5b3d12}
.ab{position:absolute;left:60px;top:236px;font-size:15px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--green)}
.ql{position:absolute;left:810px;top:200px;font-size:17px;font-weight:700;color:var(--ink)}
""",
)

# ---------------------------------------------------------------- 4 the rep leaves with the rules
F = 490
notes = [("Apex: old 6%<br>discount", 930, 226, -6, "#fff3a8"), ("Ask Ravi<br>above 10%", 1076, 234, 6, "#c9f0e0")]
P(
    "the-rules-walk-out-the-door",
    "Where manual quoting breaks",
    "When the rep leaves, the pricing rules leave too",
    "Volume tiers and old exceptions live in memory and email threads, until someone moves on or a deal gets audited.",
    svg(f'<line x1="40" y1="{F}" x2="1384" y2="{F}" stroke="#d9d4ec" stroke-width="4"/>'
        '<rect x="120" y="340" width="460" height="18" rx="4" fill="#a5814d"/><line x1="150" y1="358" x2="150" y2="490" stroke="#a5814d" stroke-width="10"/><line x1="550" y1="358" x2="550" y2="490" stroke="#a5814d" stroke-width="10"/>'
        '<rect x="200" y="150" width="300" height="180" rx="10" fill="#3b3466"/><rect x="212" y="162" width="276" height="156" rx="4" fill="#f3f1fd"/><rect x="330" y="330" width="40" height="12" fill="#3b3466"/>'
        '<rect x="1250" y="110" width="150" height="380" rx="4" fill="#efeaff" stroke="#c9c2e0" stroke-width="4"/>'
        '<path d="M1250 110 L1310 130 L1310 474 L1250 490 Z" fill="#c9c2e0"/><circle cx="1298" cy="310" r="6" fill="#8f89b0"/>'
        '<rect x="1275" y="70" width="100" height="32" rx="4" fill="#12a27e"/>'
        + person(870, F, shirt=PURPLE, arms="forward", s=1.2))
    + "".join(f'<div class="sn" style="left:{x}px;top:{y}px;background:{c};transform:rotate({r}deg)">{t}</div>' for t, x, y, r, c in notes)
    + svg('<rect x="916" y="336" width="290" height="100" rx="4" fill="#d9b98c" stroke="#b48a55" stroke-width="3"/><path d="M916 336 L894 312 M1206 336 L1228 312" stroke="#b48a55" stroke-width="4"/>')
    + '<div class="bx">tier rules · exceptions · who to ask</div>'
    + '<div class="ex">EXIT</div>'
    + '<div class="scr"><span>Pricing rules · Apex</span><b>none recorded</b><span>Approvals · tier 3</span><b>none recorded</b></div>',
    css="""
.bx{position:absolute;left:916px;top:372px;width:290px;text-align:center;font-size:16px;font-weight:700;color:#5b3d12}
.sn{position:absolute;width:132px;height:110px;padding:8px 8px 30px;font-family:'Caveat','Comic Sans MS',cursive;font-size:18px;font-weight:700;color:#3b2f12;line-height:1.15;text-align:center;box-shadow:0 6px 12px rgba(60,40,10,.16);display:flex;align-items:center;justify-content:center}
.ex{position:absolute;left:1275px;top:70px;width:100px;height:32px;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800;letter-spacing:.12em}
.scr{position:absolute;left:228px;top:176px;width:244px;font-size:14px;color:var(--mute)}.scr b{display:block;font-family:'JetBrains Mono';font-size:17px;color:var(--red);margin:2px 0 12px}
""",
)

# ---------------------------------------------------------------- 5 four-layer cake
tiers = [("1", "Data access", "Live customers, prices and contracts, never typed in by reps", "#8fb3f0"),
         ("2", "Decision logic", "Price and discount rules the business owns and can change", "#b39bf7"),
         ("3", "Approval routing", "Only exceptions go to a person, with full context", "#f0b27a"),
         ("4", "Audit trail", "Every price change, approval and version is traceable", "#9fdcc6")]
cake, lab = "", ""
for i, (n, t, d, c) in enumerate(tiers):
    w = 600 - i * 100
    y = 460 - (i + 1) * 90
    cake += f'<rect x="{440 - w / 2}" y="{y}" width="{w}" height="86" rx="12" fill="{c}"/><path d="M{440 - w / 2 + 8} {y + 8} q 20 16 40 0 t 40 0" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>'
    cake += f'<line x1="{440 + w / 2 + 10}" y1="{y + 43}" x2="790" y2="{y + 43}" stroke="#c9c4e4" stroke-width="2" stroke-dasharray="4 6"/>'
    lab += f'<div class="tn" style="top:{y + 26}px;left:{440 - w / 2}px;width:{w}px">{t}</div><div class="td" style="top:{y + 30}px"><b>{n}</b>{d}</div>'
P(
    "four-layers-under-a-quote",
    "Quoting is a workflow problem",
    "A quote that works sits on four layers",
    "Fix the layers under the quote and the document takes care of itself.",
    svg('<ellipse cx="440" cy="470" rx="360" ry="26" fill="#e3dff0"/>' + cake
        + '<g transform="rotate(-6 440 70)"><rect x="410" y="20" width="60" height="78" rx="3" fill="#fff" stroke="#d6d2e6" stroke-width="2"/><rect x="420" y="34" width="38" height="5" fill="#c9c2e0"/><rect x="420" y="46" width="28" height="5" fill="#c9c2e0"/><rect x="420" y="78" width="40" height="8" fill="#6d5df6"/></g>')
    + lab + '<div class="qt">Quote</div>',
    css="""
.tn{position:absolute;text-align:center;font-size:22px;font-weight:800;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.15)}
.td{position:absolute;left:806px;width:600px;display:flex;gap:12px;align-items:center;font-size:18px;color:var(--body)}.td b{flex:none;width:30px;height:30px;border-radius:50%;background:#3b3466;color:#fff;display:flex;align-items:center;justify-content:center;font-size:15px}
.qt{position:absolute;left:484px;top:44px;font-size:17px;font-weight:700;color:var(--ink)}
""",
)
