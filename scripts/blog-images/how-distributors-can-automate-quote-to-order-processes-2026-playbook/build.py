"""Infographics for 'How distributors can automate quote-to-order processes (2026 playbook)'.

Hand-built scenes, one picture per idea (see CLAUDE.md "Blog guide images").
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
CITED = "Industry estimates as quoted in the article"

BASE = """
.stage{position:absolute}
.abs{position:absolute}
.paper{position:absolute;background:#fff;border:1px solid #e6e2f3;border-radius:6px;box-shadow:0 18px 40px rgba(27,19,64,.10),0 2px 4px rgba(27,19,64,.05)}
.av{border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;flex:none}
.lbl{font-size:15px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.bubble{position:absolute;background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px 16px;font-size:17px;color:var(--ink);box-shadow:0 10px 26px rgba(27,19,64,.08)}
.win{position:absolute;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 18px 40px rgba(27,19,64,.10)}
.wb{display:flex;align-items:center;gap:7px;background:#f1f2f6;padding:11px 16px;font-size:14px;color:var(--mute)}
.wb i{width:10px;height:10px;border-radius:50%;background:#c3c8d6}.wb span{margin-left:8px}
"""


def P(name, eyebrow, title, sub, stage, foot="Illustrative example", css=""):
    page(D, name, eyebrow, title, sub, stage, foot, BASE + css)


# ---------------------------------------------------------------- 0 hero: agreed PO, still being typed
rows = [("CPVC-075", "¾\" CPVC pipe, 10 ft", "240"), ("ELB-90-075", "¾\" 90° elbow", "600"), ("TEE-075", "¾\" tee", "320"),
        ("BV-100", "1\" brass ball valve", "48"), ("PEX-050-R", "½\" PEX coil, 100 ft", "36"), ("CPL-050", "½\" coupling", "900"),
        ("HNG-075", "¾\" pipe hanger", "400")][:6]
po = "".join(f'<div class="pr"><span class="mono">{a}</span><span>{b}</span><b class="mono">{c}</b></div>' for a, b, c in rows)
erp = "".join(
    f'<div class="er {"done" if i < 5 else ("now" if i == 5 else "")}"><span class="mono">{i + 33}</span><span class="mono">{(rows*2)[i][0] if i < 6 else ""}</span>'
    f'<span class="bar"></span></div>' for i in range(8))
P(
    "agreed-but-still-typing",
    "The quote-to-order gap",
    "The order is agreed. Someone is still typing it.",
    "The price was settled last week. Between revenue earned and revenue booked sits one person, re-keying.",
    f"""
<div class="paper po">
  <div class="poh"><div><div class="lbl" style="color:var(--mute)">Purchase order · 100 lines</div><div class="h" style="font-size:22px">PO-4471</div><div class="m" style="font-size:15px">Hartley Plumbing</div></div></div>
  {po}
  <div class="more mono">+ 94 more lines</div>
  <div class="stamp">AGREED</div>
</div>
<svg class="abs" style="left:395px;top:120px" width="210" height="160" viewBox="0 0 210 160"><path d="M6 120 C 60 20, 140 10, 200 60" fill="none" stroke="#b39bf7" stroke-width="4" stroke-dasharray="10 9" stroke-linecap="round"/><path d="M186 44 L203 62 L180 70" fill="none" stroke="#b39bf7" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="desk">
  <div class="clock"><svg width="120" height="120" viewBox="0 0 120 120"><circle cx="60" cy="60" r="54" fill="#fff" stroke="#1b1340" stroke-width="6"/>
  {''.join(f'<line x1="{60 + 44 * math.sin(math.radians(a))}" y1="{60 - 44 * math.cos(math.radians(a))}" x2="{60 + 50 * math.sin(math.radians(a))}" y2="{60 - 50 * math.cos(math.radians(a))}" stroke="#9a97b5" stroke-width="3"/>' for a in range(0, 360, 30))}
  <path d="M60 60 L60 10 A50 50 0 0 1 103.3 85 Z" fill="#fde2e3"/><line x1="60" y1="60" x2="60" y2="22" stroke="#1b1340" stroke-width="6" stroke-linecap="round"/><line x1="60" y1="60" x2="88" y2="76" stroke="#e5484d" stroke-width="5" stroke-linecap="round"/><circle cx="60" cy="60" r="6" fill="#1b1340"/></svg>
  <div class="ct"><b class="mono">8:05 → 9:35</b><span>one 100-line PO</span></div></div>
  <svg class="abs" style="left:20px;top:170px" width="300" height="300" viewBox="0 0 300 300">
    <ellipse cx="150" cy="286" rx="140" ry="10" fill="#e8e5f6"/>
    <circle cx="150" cy="70" r="44" fill="#f4c7a1"/><path d="M106 64 C108 26 192 22 194 62 C 180 44 130 42 106 64Z" fill="#3e2d6b"/>
    <path d="M70 230 C 70 150 100 126 150 126 C 200 126 230 150 230 230 Z" fill="#8662f2"/>
    <rect x="40" y="226" width="220" height="16" rx="6" fill="#1b1340"/>
    <path d="M78 226 L98 160 L202 160 L222 226 Z" fill="#cfd3e0"/><path d="M92 220 L108 168 L192 168 L208 220 Z" fill="#eef0f5"/>
    <circle cx="150" cy="194" r="7" fill="#9aa1b8"/>
    <rect x="58" y="242" width="16" height="44" fill="#1b1340"/><rect x="226" y="242" width="16" height="44" fill="#1b1340"/>
  </svg>
  <div class="keys mono">tap tap tap</div>
</div>
<svg class="abs" style="left:880px;top:300px" width="110" height="80" viewBox="0 0 110 80"><path d="M6 40 L96 40" stroke="#b39bf7" stroke-width="4" stroke-dasharray="10 9" stroke-linecap="round"/><path d="M82 26 L100 40 L82 54" fill="none" stroke="#b39bf7" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="win erp">
  <div class="wb"><i></i><i></i><i></i><span>ERP · New sales order</span></div>
  <div style="padding:16px 20px">{erp}
  <div class="prog"><div class="pl"><span>Line 38 of 100</span><b class="mono">38%</b></div><div class="pt"><i style="width:38%"></i></div></div></div>
</div>
""",
    css="""
.po{left:0;top:10px;width:400px;height:500px;transform:rotate(-3deg);padding:24px 26px}
.poh{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:2px solid var(--ink);padding-bottom:12px;margin-bottom:6px}
.pr{display:grid;grid-template-columns:110px 1fr 50px;gap:8px;font-size:15px;padding:9px 0;border-bottom:1px dashed #e6e2f3;color:var(--body)}
.pr .mono{font-size:13px;color:var(--mute)}.pr b{text-align:right;color:var(--ink)}
.more{margin-top:12px;font-size:14px;color:var(--faint)}
.stamp{position:absolute;right:20px;bottom:16px;transform:rotate(-14deg);border:5px solid var(--green);color:var(--green);font-weight:800;font-size:40px;letter-spacing:.14em;padding:4px 18px;border-radius:10px;opacity:.9}
.desk{position:absolute;left:560px;top:0;width:340px;height:520px}
.clock{position:absolute;left:40px;top:0;display:flex;align-items:center;gap:14px}
.ct{display:flex;flex-direction:column}.ct b{font-size:22px;color:var(--red)}.ct span{font-size:15px;color:var(--mute)}
.keys{position:absolute;left:210px;top:330px;font-size:15px;color:var(--p700);transform:rotate(-8deg);background:var(--p100);padding:4px 10px;border-radius:8px}
.erp{left:990px;top:40px;width:434px;height:440px}
.er{display:grid;grid-template-columns:40px 110px 1fr;gap:10px;align-items:center;padding:8px 0;border-bottom:1px solid #f0eef8;font-size:14px;color:var(--mute)}
.er .bar{height:10px;border-radius:5px;background:#eef0f5}
.er.done .bar{background:#cfc4fb}.er.now .bar{background:linear-gradient(90deg,#8662f2 40%,#eef0f5 40%)}
.er.now{color:var(--ink)}
.prog{margin-top:18px}.pl{display:flex;justify-content:space-between;font-size:16px;color:var(--ink);margin-bottom:8px}
.pt{height:14px;border-radius:7px;background:#eef0f5;overflow:hidden}.pt i{display:block;height:100%;background:var(--red)}
""",
)

# ---------------------------------------------------------------- 1 two clocks: where the day goes
def clockface(frac, color, label_in):
    a = 360 * frac
    x = 200 + 170 * math.sin(math.radians(a))
    y = 200 - 170 * math.cos(math.radians(a))
    large = 1 if a > 180 else 0
    ticks = "".join(
        f'<line x1="{200 + 178 * math.sin(math.radians(t))}" y1="{200 - 178 * math.cos(math.radians(t))}" x2="{200 + 190 * math.sin(math.radians(t))}" y2="{200 - 190 * math.cos(math.radians(t))}" stroke="#9a97b5" stroke-width="4" stroke-linecap="round"/>'
        for t in range(0, 360, 45))
    hours = ["9", "10", "11", "12", "1", "2", "3", "4"]
    hl = "".join(
        f'<text x="{200 + 150 * math.sin(math.radians(i * 45))}" y="{208 - 150 * math.cos(math.radians(i * 45))}" text-anchor="middle" font-size="18" font-weight="600" fill="#6b6890" font-family="Inter">{h}</text>'
        for i, h in enumerate(hours))
    return f"""<svg width="400" height="400" viewBox="0 0 400 400">
<circle cx="200" cy="200" r="196" fill="#fff" stroke="#1b1340" stroke-width="8"/>
<path d="M200 200 L200 30 A170 170 0 {large} 1 {x:.1f} {y:.1f} Z" fill="{color}" opacity=".9"/>
<path d="M200 200 L{x:.1f} {y:.1f} A170 170 0 {1 - large} 1 200 30 Z" fill="#dff5ec"/>
{ticks}
<circle cx="200" cy="200" r="78" fill="#fff"/>
<text x="200" y="196" text-anchor="middle" font-size="44" font-weight="800" fill="#1b1340" font-family="Inter">{label_in}</text>
<text x="200" y="226" text-anchor="middle" font-size="16" fill="#6b6890" font-family="Inter">of the day</text>
</svg>"""


P(
    "where-the-day-goes",
    "Your salespeople aren't selling",
    "Most of the working day goes on typing",
    "You hired people to solve problems and build accounts. The clock says they mostly key in quotes and orders.",
    f"""
<div class="clk" style="left:40px"><div class="cl">{clockface(0.8, "#e5484d", "80%")}</div>
  <div class="cap"><b>Inside sales rep</b><span>up to 80% of time quoting, not selling</span></div></div>
<div class="clk" style="left:520px"><div class="cl">{clockface(0.5, "#f0a93b", "50%+")}</div>
  <div class="cap"><b>Customer service rep</b><span>at least half the day on order entry and quoting, say 63% of distributors</span></div></div>
<div class="hired">
  <div class="lbl" style="color:var(--green)">{icon("heart-handshake", 16)} What they were hired for</div>
  <div class="hl"><span>{icon("message-circle-question", 22)}</span>Technical questions</div>
  <div class="hl"><span>{icon("trending-up", 22)}</span>Upselling</div>
  <div class="hl"><span>{icon("wrench", 22)}</span>Solving problems</div>
  <div class="hl"><span>{icon("users", 22)}</span>Building relationships</div>
  <div class="squeeze">{icon("arrow-down-to-line", 18)} squeezed into the green slice</div>
</div>
<div class="leg"><span><i style="background:#e5484d"></i>quoting and order entry</span><span><i style="background:#dff5ec;border:1px solid #c6ecdf"></i>everything else</span></div>
""",
    foot=CITED,
    css="""
.clk{position:absolute;top:-30px;width:420px;display:flex;flex-direction:column;align-items:center}
.cl{transform:scale(.98)}
.cap{margin-top:-6px;text-align:center}.cap b{display:block;color:var(--ink);font-size:21px}.cap span{font-size:16px;color:var(--mute)}
.hired{position:absolute;right:0;top:10px;width:380px;background:#fff;border:1px solid var(--green-line);border-radius:24px;padding:24px 26px;box-shadow:0 14px 34px rgba(18,162,126,.08)}
.hired .lbl{display:flex;align-items:center;gap:8px;margin-bottom:12px}
.hl{display:flex;align-items:center;gap:14px;padding:12px 0;font-size:19px;color:var(--ink);font-weight:600;border-bottom:1px dashed var(--green-line)}
.hl span{width:42px;height:42px;border-radius:50%;background:var(--green-bg);color:var(--green);display:flex;align-items:center;justify-content:center}
.squeeze{margin-top:14px;font-size:15px;color:var(--mute);display:flex;gap:8px;align-items:center}
.leg{position:absolute;right:0;top:440px;display:flex;gap:20px;font-size:15px;color:var(--mute)}
.leg span{display:flex;align-items:center;gap:8px}.leg i{width:14px;height:14px;border-radius:4px;display:block}
""",
)

# ---------------------------------------------------------------- 2 receipt for one manual order
docs = "".join(f'<i class="{"ok" if i == 7 else ""}">{icon("check" if i == 7 else "x", 14, stroke=3)}</i>' for i in range(20))
inv = "".join(f'<i class="{"bad" if (i * 37) % 100 < 39 else ""}"></i>' for i in range(100))
P(
    "the-receipt-for-one-order",
    "Every order carries a real cost",
    "The receipt nobody prints for a typed order",
    "Labour, errors and rework, for a single PO that was already agreed.",
    f"""
<div class="rcpt">
  <div class="rh mono">MANUAL ORDER ENTRY<br><span>1 PO · 100 lines · agreed price</span></div>
  <div class="rl mono"><span>Entry time</span><b>60–90 min</b></div>
  <div class="rl mono"><span>Direct labour</span><b>$30–100</b></div>
  <div class="rl mono"><span>Entries mistyped</span><b>1–2%</b></div>
  <div class="rl mono"><span>Cost per error</span><b>≈ $75</b></div>
  <div class="rl mono dim"><span>Follow-ups, re-ships</span><b>extra</b></div>
  <div class="rt mono"><span>Paid by</span><b>your margin</b></div>
  <div class="bc">{''.join(f'<i style="width:{w}px"></i>' for w in [3,1,2,4,1,3,2,1,4,2,1,3,1,2,4,1,3,2,2,1,4,1,3,2,1,3,4,1,2,3])}</div>
  <svg class="zig" width="360" height="18" viewBox="0 0 360 18"><path d="M0 0 {' '.join(f'L{x * 18 + 9} 16 L{x * 18 + 18} 0' for x in range(20))} Z" fill="#fff"/></svg>
</div>
<div class="right">
  <div class="blk">
    <div class="bt"><b>1 in 20</b><span>purchase orders match correctly on the first try</span></div>
    <div class="pos">{docs}</div>
  </div>
  <div class="blk">
    <div class="bt"><b class="r">39 in 100</b><span>invoices contain errors</span></div>
    <div class="inv">{inv}</div>
  </div>
</div>
""",
    foot=CITED,
    css="""
.rcpt{position:absolute;left:60px;top:-20px;width:360px;background:#fff;padding:26px 28px 34px;box-shadow:0 22px 48px rgba(27,19,64,.12);transform:rotate(2deg)}
.zig{position:absolute;left:0;bottom:-16px;filter:drop-shadow(0 6px 6px rgba(27,19,64,.06))}
.rh{text-align:center;font-weight:600;color:var(--ink);font-size:20px;border-bottom:2px dashed #d9d5ea;padding-bottom:14px;margin-bottom:10px}
.rh span{font-size:14px;font-weight:400;color:var(--mute)}
.rl{display:flex;justify-content:space-between;font-size:17px;padding:9px 0;color:var(--body)}.rl b{color:var(--ink)}
.rl.dim{color:var(--faint)}.rl.dim b{color:var(--faint)}
.rt{display:flex;justify-content:space-between;border-top:2px dashed #d9d5ea;margin-top:10px;padding-top:14px;font-size:19px}.rt b{color:var(--red)}
.bc{display:flex;gap:3px;justify-content:center;margin-top:20px;height:44px}.bc i{display:block;background:#1b1340;height:100%}
.right{position:absolute;left:560px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:22px}
.blk{flex:1;background:#fff;border:1px solid var(--line);border-radius:24px;padding:22px 28px;display:flex;align-items:center;gap:30px}
.bt{width:250px;flex:none}.bt b{display:block;font-size:52px;font-weight:800;color:var(--ink);letter-spacing:-.02em;line-height:1}.bt b.r{color:var(--red)}
.bt span{display:block;margin-top:8px;font-size:17px;color:var(--mute)}
.pos{display:grid;grid-template-columns:repeat(10,44px);gap:8px}
.pos i{width:44px;height:56px;border-radius:6px;background:#fff4f4;border:1px solid var(--red-line);color:var(--red);display:flex;align-items:flex-end;justify-content:center;padding-bottom:6px;position:relative}
.pos i:before{content:"";position:absolute;left:9px;right:9px;top:10px;height:3px;background:#f3c5c7;box-shadow:0 8px 0 #f3c5c7,0 16px 0 #f3c5c7}
.pos i.ok{background:var(--green-bg);border-color:var(--green-line);color:var(--green)}.pos i.ok:before{background:#bfe8d9;box-shadow:0 8px 0 #bfe8d9,0 16px 0 #bfe8d9}
.inv{display:grid;grid-template-columns:repeat(20,20px);gap:5px}
.inv i{width:20px;height:26px;border-radius:3px;background:#eceaf6}.inv i.bad{background:var(--red)}
""",
)

# ---------------------------------------------------------------- 3 the race for the contractor
P(
    "first-answer-wins",
    "Speed decides who wins the deal",
    "The contractor buys from whoever answers first",
    "A 150-line RFQ lands in two inboxes. One gets retyped into the ERP. The other gets priced.",
    f"""
<svg class="abs" style="left:0;top:0" width="260" height="520" viewBox="0 0 260 520"><path d="M176 190 C 205 190, 205 165, 236 165" fill="none" stroke="#b39bf7" stroke-width="4" stroke-linecap="round"/><path d="M176 206 C 210 206, 200 405, 236 405" fill="none" stroke="#b39bf7" stroke-width="4" stroke-linecap="round"/></svg>
<div class="start"><div class="env">{icon("mail", 40)}</div><b>150-line RFQ</b><span>from a contractor</span></div>
<div class="lane l1">
  <div class="who"><span class="av" style="width:44px;height:44px;background:#9aa1b8">{icon("building-2", 22)}</span><b>Competitor</b></div>
  <div class="road"><div class="dash"></div></div>
  <div class="plane" style="left:860px">{icon("send", 34)}</div>
  <div class="tm g mono">quote in minutes</div>
</div>
<div class="lane l2">
  <div class="who"><span class="av" style="width:44px;height:44px;background:#8662f2">{icon("user", 22)}</span><b>You</b></div>
  <div class="road"><div class="dash"></div></div>
  <div class="typing"><span class="mono">retyping · line 41 of 150</span><div class="dots"><i></i><i></i><i></i></div></div>
  <div class="tm r mono">quote in hours</div>
</div>
<div class="finish">
  <svg width="70" height="380" viewBox="0 0 70 380"><rect x="6" y="0" width="6" height="380" fill="#1b1340"/>
  {''.join(f'<rect x="{12 + (c * 14)}" y="{r * 14}" width="14" height="14" fill="{"#1b1340" if (r + c) % 2 == 0 else "#fff"}"/>' for r in range(4) for c in range(4))}
  <rect x="12" y="0" width="56" height="56" fill="none" stroke="#1b1340" stroke-width="2"/></svg>
  <div class="buyer">
    <svg width="120" height="140" viewBox="0 0 120 140"><circle cx="60" cy="52" r="30" fill="#e8b48a"/><path d="M26 44 Q60 0 94 44 L100 50 L20 50 Z" fill="#f0a93b"/><rect x="18" y="46" width="84" height="8" rx="4" fill="#c27803"/><path d="M14 140 C14 96 36 86 60 86 C84 86 106 96 106 140 Z" fill="#3e5a8a"/></svg>
    <div class="bubble sb">“Already ordered it elsewhere.”</div>
  </div>
</div>
""",
    css="""
.start{position:absolute;left:0;top:150px;width:170px;text-align:center}
.env{width:92px;height:92px;margin:0 auto 12px;border-radius:24px;background:var(--p100);color:var(--p700);display:flex;align-items:center;justify-content:center;box-shadow:0 12px 26px rgba(109,93,246,.18)}
.start b{display:block;color:var(--ink);font-size:19px}.start span{font-size:15px;color:var(--mute)}
.lane{position:absolute;left:240px;width:960px;height:200px}
.l1{top:50px}.l2{top:290px}
.who{display:flex;align-items:center;gap:12px;font-size:18px;color:var(--ink)}
.road{position:absolute;left:0;right:0;top:70px;height:90px;background:#e7e4f3;border-radius:46px}
.dash{position:absolute;left:30px;right:30px;top:43px;height:4px;background:repeating-linear-gradient(90deg,#fff 0 30px,transparent 30px 56px)}
.plane{position:absolute;top:86px;width:60px;height:60px;border-radius:50%;background:var(--green);color:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(18,162,126,.35)}
.l1 .road:after{content:"";position:absolute;left:30px;width:850px;top:41px;height:8px;border-radius:4px;background:linear-gradient(90deg,rgba(18,162,126,0),#12a27e)}
.typing{position:absolute;left:150px;top:86px;display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--line);border-radius:30px;padding:14px 20px;font-size:16px;color:var(--ink);box-shadow:0 10px 24px rgba(27,19,64,.08)}
.dots{display:flex;gap:5px}.dots i{width:9px;height:9px;border-radius:50%;background:var(--p400)}
.tm{position:absolute;right:0;top:18px;font-size:16px;font-weight:600;padding:5px 12px;border-radius:8px}
.tm.g{color:var(--green);background:var(--green-bg)}.tm.r{color:var(--red);background:var(--red-bg)}
.finish{position:absolute;left:1210px;top:60px;width:220px;height:470px}
.finish svg{position:absolute;left:0;top:0}
.buyer{position:absolute;left:60px;top:110px}
.sb{left:-40px;top:150px;width:200px;font-weight:600;font-size:16px}
""",
)

# ---------------------------------------------------------------- 4 hiring your way out: desks vs margin
cols = []
for i in range(5):
    vol = 120 + i * 70
    desks = "".join(f'<div class="dk">{icon("monitor", 20)}<i></i></div>' for _ in range(i + 1))
    coins = "".join('<i></i>' for _ in range(6 - i))
    cols.append(f"""<div class="yr">
  <div class="coins">{coins}</div>
  <div class="vb" style="height:{vol}px"><span class="mono">{["1×", "1.5×", "2×", "2.5×", "3×"][i]}</span></div>
  <div class="desks">{desks}</div>
  <div class="yl">Year {i + 1}</div></div>""")
P(
    "you-cant-hire-your-way-out",
    "The math that used to work is broken",
    "Another CSR for every volume jump stops working",
    "Each extra order costs 40+ minutes of loaded labour, so headcount grows with volume and margin shrinks.",
    f"""
<div class="yrs">{''.join(cols)}</div>
<div class="side">
  <div class="sk"><span class="sw" style="background:#ddd5fc"></span>Orders per month</div>
  <div class="sk"><span class="sw" style="background:#1b1340;border-radius:50%"></span>CSRs hired to keep up</div>
  <div class="sk"><span class="sw" style="background:#f0a93b;border-radius:50%"></span>Margin left per order</div>
  <div class="big"><b class="mono">40+ min</b><span>of fully loaded labour per extra order</span></div>
  <div class="note">{icon("lightbulb", 18)} The way out: process more orders with the same team, accurately</div>
</div>
""",
    css="""
.yrs{position:absolute;left:20px;top:0;width:960px;height:520px;display:flex;justify-content:space-between;align-items:flex-end}
.yr{width:170px;display:flex;flex-direction:column;align-items:center}
.coins{display:flex;flex-direction:column-reverse;align-items:center;margin-bottom:10px}
.coins i{display:block;width:60px;height:14px;border-radius:50%;background:#f0a93b;border:2px solid #c27803;margin-top:-5px}
.vb{width:120px;background:linear-gradient(180deg,#ddd5fc,#ebe7fd);border-radius:14px 14px 0 0;display:flex;align-items:flex-start;justify-content:center;padding-top:10px}
.vb span{font-size:18px;color:var(--p700);font-weight:600}
.desks{width:170px;display:flex;flex-wrap:wrap;justify-content:center;gap:6px;background:#fff;border:1px solid var(--line);border-radius:0 0 14px 14px;padding:10px 6px;min-height:84px;align-content:flex-start}
.dk{width:44px;height:30px;border-radius:6px;background:#1b1340;color:#fff;display:flex;align-items:center;justify-content:center;position:relative}
.yl{margin-top:10px;font-size:16px;color:var(--mute);font-weight:600}
.side{position:absolute;right:0;top:10px;width:360px}
.sk{display:flex;align-items:center;gap:12px;font-size:17px;color:var(--ink);padding:8px 0}
.sw{width:20px;height:20px;border-radius:5px;display:block}
.big{margin-top:24px;background:#fff;border:1px solid var(--line);border-radius:22px;padding:22px 24px}
.big b{display:block;font-size:46px;font-weight:600;color:var(--red);line-height:1}.big span{display:block;margin-top:8px;font-size:17px;color:var(--mute)}
.note{margin-top:20px;display:flex;gap:10px;font-size:17px;color:var(--green);font-weight:600;line-height:1.35}
""",
)

# ---------------------------------------------------------------- 5 seven handoffs on a winding road
stops = [
    ("inbox", "Request arrives", "email, PDF, phone, form", 70, 90),
    ("scan-search", "Match part numbers", "theirs to yours", 330, 50),
    ("badge-percent", "Look up contract price", "per customer tier", 590, 110),
    ("warehouse", "Confirm stock", "before you promise", 850, 60),
    ("brain", "Check configuration", "rules in a veteran's head", 1110, 120),
    ("mail-question", "Chase approval", "email, chat, verbal", 980, 380),
    ("keyboard", "Key into the ERP", "finally booked", 560, 400),
]
pins = "".join(
    f'<div class="stop" style="left:{x}px;top:{y}px"><div class="pin">{icon(ic, 26)}<em>{i + 1}</em></div><b>{t}</b><span>{s}</span></div>'
    for i, (ic, t, s, x, y) in enumerate(stops))
P(
    "seven-handoffs",
    "Why it's so hard to fix by hand",
    "Seven handoffs before an order is booked",
    "Each one is a place where the deal stalls, an error slips in or a competitor gets ahead.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <path id="rd" d="M40 150 C 250 60, 380 120, 520 150 S 800 60, 930 110 S 1300 120, 1330 260 S 1200 440, 1040 430 S 760 470, 590 440" fill="none" stroke="#e1ddf1" stroke-width="56" stroke-linecap="round"/>
  <path d="M40 150 C 250 60, 380 120, 520 150 S 800 60, 930 110 S 1300 120, 1330 260 S 1200 440, 1040 430 S 760 470, 590 440" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="18 16"/>
</svg>
{pins}
<div class="haz" style="left:470px;top:250px">{icon("triangle-alert", 22)} wrong part matched</div>
<div class="haz" style="left:1180px;top:290px">{icon("hourglass", 22)} stalls for days</div>
<div class="haz" style="left:250px;top:300px">{icon("car-front", 22)} competitor overtakes</div>
""",
    css="""
.stop{position:absolute;width:210px;display:flex;flex-direction:column;align-items:flex-start}
.pin{position:relative;width:62px;height:62px;border-radius:50% 50% 50% 8px;transform:rotate(-45deg);background:#fff;border:3px solid var(--p600);display:flex;align-items:center;justify-content:center;color:var(--p700);box-shadow:0 10px 22px rgba(109,93,246,.2);margin-bottom:10px}
.pin svg{transform:rotate(45deg)}
.pin em{position:absolute;right:-12px;top:-12px;transform:rotate(45deg);width:28px;height:28px;border-radius:50%;background:var(--ink);color:#fff;font-style:normal;font-size:14px;font-weight:700;display:flex;align-items:center;justify-content:center}
.stop b{font-size:18px;color:var(--ink);background:rgba(249,248,254,.9);padding:0 4px;border-radius:4px}.stop span{font-size:15px;color:var(--mute);padding:0 4px}
.haz{position:absolute;display:flex;align-items:center;gap:8px;background:var(--amber-bg);color:var(--amber);border:2px solid #f3dc9b;font-weight:700;font-size:15px;padding:7px 14px;border-radius:10px;transform:rotate(-3deg)}
""",
)

# ---------------------------------------------------------------- 6 the sorting machine
chan = [("mail", "Email"), ("file-text", "PDF"), ("file-spreadsheet", "Spreadsheet"), ("globe", "Portal"), ("phone", "Phone")]
ch = "".join(f'<div class="cn" style="top:{20 + i * 92}px">{icon(a, 22)}<span>{b}</span></div>' for i, (a, b) in enumerate(chan))
pipes = "".join(f'<path d="M150 {48 + i * 92} C 260 {48 + i * 92}, 250 250, 330 250" fill="none" stroke="#cfc4fb" stroke-width="10" stroke-linecap="round"/>' for i in range(5))
P(
    "the-sorting-machine",
    "End-to-end automation",
    "Clean orders flow through. People see exceptions.",
    "Capture any format, price and validate it, route on rules, and post to the ERP with no one typing.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">{pipes}
 <path d="M820 250 L1080 250" stroke="#12a27e" stroke-width="22" stroke-linecap="round"/>
 <path d="M720 330 C 720 420, 760 440, 840 450" fill="none" stroke="#f0a93b" stroke-width="12" stroke-linecap="round"/>
 {''.join(f'<rect x="{850 + k * 56}" y="236" width="34" height="28" rx="5" fill="#fff" stroke="#12a27e" stroke-width="2"/>' for k in range(4))}
</svg>
{ch}
<div class="mach">
  <div class="mt lbl">Buyience quote-to-order</div>
  <div class="st"><span>{icon("scan-text", 22)}</span><b>Capture</b><em>reads intent, not templates</em></div>
  <div class="st"><span>{icon("calculator", 22)}</span><b>Price &amp; configure</b><em>contract price, feasible builds</em></div>
  <div class="st"><span>{icon("git-fork", 22)}</span><b>Route on rules</b><em>deep discount → sales director<br>thin margin → finance</em></div>
  <div class="gear"><svg width="70" height="70" viewBox="0 0 24 24" fill="none" stroke="#c9b8fa" stroke-width="1.6"><path d="M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6Z"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1Z"/></svg></div>
</div>
<div class="erp2"><div class="eic">{icon("database", 34)}</div><b>ERP</b><span>order booked, nobody typed</span>
  <div class="stat"><b class="mono">75–80%</b><span>straight through on first contact</span></div>
  <div class="stat"><b class="mono">99%+</b><span>on repeat customers</span></div></div>
<div class="human"><span class="av" style="width:54px;height:54px;background:#f0a93b">{icon("user-check", 26)}</span>
  <div><b>A person checks</b><span>missing field · price mismatch · low-confidence line</span></div></div>
""",
    foot="Benchmarks as quoted in the article",
    css="""
.cn{position:absolute;left:0;width:150px;height:56px;border-radius:14px;background:#fff;border:1px solid var(--line);display:flex;align-items:center;gap:10px;padding:0 16px;color:var(--p700);font-size:16px;box-shadow:0 6px 16px rgba(27,19,64,.05)}
.cn span{color:var(--ink);font-weight:600}
.mach{position:absolute;left:330px;top:40px;width:490px;height:290px;background:#1b1340;border-radius:28px;padding:22px 26px;color:#fff;box-shadow:0 24px 50px rgba(27,19,64,.25);overflow:hidden}
.mt{color:var(--p300);margin-bottom:12px}
.st{display:grid;grid-template-columns:44px 170px 1fr;align-items:center;gap:12px;padding:12px 0;border-top:1px solid rgba(255,255,255,.1)}
.st span{width:44px;height:44px;border-radius:50%;background:rgba(201,184,250,.15);color:var(--p300);display:flex;align-items:center;justify-content:center}
.st b{font-size:18px}.st em{font-style:normal;font-size:14px;color:#b8b3d9;line-height:1.35}
.gear{position:absolute;right:-12px;bottom:-14px;opacity:.5}
.erp2{position:absolute;left:1090px;top:40px;width:334px;background:#fff;border:2px solid var(--green-line);border-radius:26px;padding:22px 24px;box-shadow:0 18px 40px rgba(18,162,126,.12)}
.eic{width:64px;height:64px;border-radius:18px;background:var(--green);color:#fff;display:flex;align-items:center;justify-content:center;margin-bottom:10px}
.erp2>b{font-size:26px;color:var(--ink)}.erp2>span{display:block;font-size:15px;color:var(--mute);margin-bottom:6px}
.stat{display:flex;align-items:baseline;gap:12px;padding:10px 0;border-top:1px dashed var(--green-line)}
.stat b{font-size:28px;color:var(--green);font-weight:600;flex:none}.stat span{font-size:15px;color:var(--body)}
.human{position:absolute;left:850px;top:410px;display:flex;align-items:center;gap:14px;background:#fff;border:2px solid #f3dc9b;border-radius:20px;padding:14px 20px;box-shadow:0 12px 26px rgba(194,120,3,.1)}
.human b{display:block;color:var(--ink);font-size:18px}.human span{font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 7 metro map of the platform
P(
    "one-line-from-request-to-delivery",
    "Buyience for distributors",
    "One line from request to delivery",
    "Quote, negotiate, order and fulfil on one platform, with the follow-ups running on their own.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M60 200 L1340 200" stroke="#8662f2" stroke-width="18" stroke-linecap="round"/>
  <path d="M940 200 C 940 330, 1000 330, 1000 440" fill="none" stroke="#12a27e" stroke-width="18" stroke-linecap="round"/>
  <path d="M300 200 Q300 70 520 70 L1000 70 Q1180 70 1180 190" fill="none" stroke="#f0a93b" stroke-width="10" stroke-dasharray="2 16" stroke-linecap="round"/>
  {''.join(f'<circle cx="{x}" cy="200" r="26" fill="#fff" stroke="#1b1340" stroke-width="8"/>' for x in [60, 340, 660, 940, 1340])}
  <circle cx="1000" cy="450" r="22" fill="#fff" stroke="#12a27e" stroke-width="8"/>
</svg>
<div class="sta" style="left:0;top:240px;width:170px"><b>Request</b><span>any channel</span></div>
<div class="sta big" style="left:230px;top:240px">
  <div class="sh">{icon("sparkles", 20)} AI Quote Engine</div>
  <div class="mini"><span>Recommended price</span><b class="mono">₹48.20</b></div>
  <div class="mini"><span>Win probability</span><b class="mono">shown</b></div>
  <div class="floor"><i style="width:70%"></i><em style="left:52%"></em></div><div class="fl">never below your 20% floor</div>
</div>
<div class="sta big" style="left:540px;top:240px;width:250px">
  <div class="sh">{icon("messages-square", 20)} Digital Sales Room</div>
  <div class="chat l">Can you do Net 60?</div><div class="chat r">Net 45, same price ✓</div>
  <div class="fl">counter-offers and terms, logged</div>
</div>
<div class="sta" style="left:880px;top:110px;width:150px"><b>Order booked</b><span>no re-keying</span></div>
<div class="sta big" style="left:1150px;top:240px;width:274px">
  <div class="sh">{icon("warehouse", 20)} Orders &amp; inventory</div>
  <div class="shelf"><i class="g"></i><i class="g"></i><i class="a"></i><i class="g"></i><i></i><i class="g"></i></div>
  <div class="fl">in stock · shipped · running low</div>
</div>
<div class="sto"><span class="moon">{icon("moon", 22)}</span><div><b>B2B storefront</b><span>buyers reorder at their price, 24/7</span></div></div>
<div class="auto">{icon("bell-ring", 18)} Smart automation: follow-ups, reminders, expiring-quote alerts</div>
""",
    css="""
.sta{position:absolute}.sta b{display:block;color:var(--ink);font-size:19px}.sta span{font-size:15px;color:var(--mute)}
.sta.big{width:290px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:16px 18px;box-shadow:0 14px 30px rgba(27,19,64,.07)}
.sh{display:flex;align-items:center;gap:8px;font-weight:700;color:var(--p700);font-size:17px;margin-bottom:10px}
.mini{display:flex;justify-content:space-between;font-size:15px;padding:5px 0;color:var(--body)}.mini b{color:var(--ink);font-size:15px}
.floor{position:relative;height:12px;border-radius:6px;background:#eef0f5;margin-top:10px}.floor i{display:block;height:100%;border-radius:6px;background:var(--green)}
.floor em{position:absolute;top:-6px;width:3px;height:24px;background:var(--ink)}
.fl{margin-top:8px;font-size:14px;color:var(--mute)}
.chat{font-size:14px;padding:7px 12px;border-radius:14px;margin:5px 0;width:fit-content}
.chat.l{background:#f1f2f6;color:var(--ink)}.chat.r{background:var(--p600);color:#fff;margin-left:auto}
.shelf{display:grid;grid-template-columns:repeat(6,1fr);gap:6px;border-bottom:4px solid #9aa1b8;padding-bottom:4px}
.shelf i{height:34px;border-radius:4px;background:#eef0f5}.shelf i.g{background:#bfe8d9}.shelf i.a{background:#f8dca4}
.sto{position:absolute;left:1040px;top:412px;display:flex;align-items:center;gap:14px;background:#fff;border:2px solid var(--green-line);border-radius:20px;padding:12px 18px}
.moon{width:46px;height:46px;border-radius:50%;background:#1b1340;color:#f8dca4;display:flex;align-items:center;justify-content:center}
.sto b{display:block;color:var(--ink);font-size:17px}.sto span{font-size:14px;color:var(--mute)}
.auto{position:absolute;left:520px;top:30px;display:flex;align-items:center;gap:8px;background:var(--amber-bg);color:var(--amber);font-weight:600;font-size:15px;padding:6px 14px;border-radius:999px;border:1px solid #f3dc9b}
""",
)

# ---------------------------------------------------------------- 8 days, not months
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"]
mp = "".join(f'<div class="mo" style="transform:rotate({(-1) ** i * 2}deg)"><div class="mh">{m}</div><div class="mg">{"".join("<i></i>" for _ in range(20))}</div></div>' for i, m in enumerate(months))
week = "".join(f'<div class="d {c}"><b>{n}</b>{t}</div>' for n, c, t in [
    ("Mon", "c1", f'<span>{icon("user-plus", 16)} Sign up</span><span>{icon("clock", 16)} store ready in under 10 min</span>'),
    ("Tue", "c2", f'<span>{icon("file-spreadsheet", 16)} import products</span><span>or connect WooCommerce</span>'),
    ("Wed", "c3", f'<span>{icon("badge-check", 16)} selling</span>'),
    ("Thu", "c3", f'<span>{icon("badge-check", 16)} selling</span>'), ("Fri", "c3", f'<span>{icon("badge-check", 16)} selling</span>')])
P(
    "days-not-months",
    "“This sounds like a huge project”",
    "From signup to selling in days, not months",
    "No consultants, no technical team. If your CSRs use email and a browser, they can run it.",
    f"""
<div class="old">
  <div class="lbl" style="color:var(--red)">{icon("calendar-x", 16)} The B2B software project you've heard about</div>
  <div class="mos">{mp}</div>
  <div class="tags"><span>consultants</span><span>6–9 month plan</span><span>rip and replace</span></div>
</div>
<div class="new">
  <div class="lbl" style="color:var(--green)">{icon("calendar-check", 16)} Buyience</div>
  <div class="wk">{week}</div>
  <div class="ai"><span class="av" style="width:40px;height:40px;background:#8662f2">{icon("bot", 20)}</span><div class="bubble" style="position:static">“What do you sell, and who to?” AI setup assistant</div></div>
</div>
""",
    css="""
.old{position:absolute;left:0;top:0;width:690px;height:520px;background:#fff;border:1px solid var(--line);border-radius:26px;padding:24px 26px}
.old .lbl,.new .lbl{display:flex;gap:8px;align-items:center}
.mos{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:18px}
.mo{background:#fff;border:1px solid #e6e2f3;border-radius:10px;overflow:hidden;box-shadow:0 6px 14px rgba(27,19,64,.06)}
.mh{background:#e5484d;color:#fff;font-weight:700;font-size:15px;padding:5px 12px}
.mg{display:grid;grid-template-columns:repeat(5,1fr);gap:4px;padding:8px}.mg i{height:11px;border-radius:2px;background:#f3eff9}
.tags{display:flex;gap:10px;margin-top:20px}.tags span{font-size:15px;color:var(--red);background:var(--red-bg);border:1px solid var(--red-line);padding:5px 12px;border-radius:8px;text-decoration:line-through}
.new{position:absolute;left:730px;top:0;right:0;height:520px;background:#fff;border:2px solid var(--green-line);border-radius:26px;padding:24px 26px}
.wk{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:18px}
.d{height:300px;border:1px solid #e6e2f3;border-radius:14px;padding:10px;display:flex;flex-direction:column;gap:8px;background:#fbfbfe}
.d b{font-size:15px;color:var(--mute)}
.d span{display:flex;gap:6px;font-size:13px;line-height:1.3;color:var(--ink);align-items:flex-start}
.d.c1,.d.c2,.d.c3{background:var(--green-bg);border-color:var(--green-line)}.d.c3{background:#12a27e}.d.c3 b,.d.c3 span{color:#fff;font-weight:700}
.ai{display:flex;align-items:center;gap:12px;margin-top:40px}.ai .bubble{font-size:16px}
""",
)
print("built", len([f for f in os.listdir(D) if f.endswith('.html')]), "slides")
