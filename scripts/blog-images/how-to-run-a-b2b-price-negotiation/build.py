import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# The buyer side is drawn in neutral slate; the seller's numbers in purple, the floor in red.
SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.r{background:var(--red-bg);color:var(--red)}.ic.n{background:#eef0f5;color:#4b5470}.ic.a{background:var(--amber-bg);color:var(--amber)}
.tag{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.tag.n{color:#4b5470}.tag.p{color:var(--p700)}.tag.r{color:var(--red)}.tag.g{color:var(--green)}.tag.a{color:var(--amber)}
.chip.a{background:var(--amber-bg);color:var(--amber);border:1px solid #f3dc9b}
.chip.s{background:#eef0f5;color:#4b5470;border:1px solid #dde1ea}
"""

# ---------------------------------------------------------------- 0 hero: the two sides of the table
P(
    "two-sides-of-the-table",
    "B2B price negotiation",
    "A trained buyer across from a part-time negotiator",
    "That asymmetry, not weak pricing, is where most distribution margin goes.",
    f"""
<div class="card side buyer">
  <div class="sh"><div class="ic n">{icon("briefcase", 26)}</div><div><b>Procurement manager</b><span>negotiates for a living</span></div><span class="chip s">prepared</span></div>
  <div class="it"><div class="ii">{icon("book-open", 20)}</div><div><b>The playbook</b><small>Same proven moves, every supplier, every week</small></div></div>
  <div class="it"><div class="ii">{icon("award", 20)}</div><div><b>The scorecard</b><small>Measured on savings: target −6% this year</small></div></div>
  <div class="it"><div class="ii">{icon("notebook-pen", 20)}</div><div><b>The notes</b>
    <div class="nums"><span class="mono">₹46.20 last order</span><span class="mono">₹44.90 rival quote</span><span class="mono">₹45 budget</span></div></div></div>
</div>
<div class="mid">
  <svg width="200" height="190" viewBox="0 0 200 190">
    <line x1="100" y1="40" x2="100" y2="170" stroke="#9a97b5" stroke-width="5"/>
    <rect x="60" y="168" width="80" height="12" rx="6" fill="#9a97b5"/>
    <line x1="30" y1="62" x2="170" y2="22" stroke="#4b5470" stroke-width="6" stroke-linecap="round"/>
    <line x1="30" y1="62" x2="12" y2="112" stroke="#4b5470" stroke-width="2"/><line x1="30" y1="62" x2="48" y2="112" stroke="#4b5470" stroke-width="2"/>
    <path d="M4 112 H56 A26 14 0 0 1 4 112 Z" fill="#cfd4e2" stroke="#4b5470" stroke-width="3"/>
    <rect x="16" y="96" width="12" height="14" rx="2" fill="#4b5470"/><rect x="30" y="92" width="12" height="18" rx="2" fill="#4b5470"/>
    <line x1="170" y1="22" x2="152" y2="72" stroke="#8662f2" stroke-width="2"/><line x1="170" y1="22" x2="188" y2="72" stroke="#8662f2" stroke-width="2"/>
    <path d="M144 72 H196 A26 14 0 0 1 144 72 Z" fill="#ebe7fd" stroke="#8662f2" stroke-width="3"/>
    <rect x="164" y="56" width="12" height="14" rx="2" fill="#8662f2"/>
    <circle cx="100" cy="40" r="9" fill="#4b5470"/>
  </svg>
  <span>the scale tips<br>before the call</span>
</div>
<div class="card side rep">
  <div class="sh"><div class="ic p">{icon("user-round", 26)}</div><div><b>Your rep</b><span>negotiates between other duties</span></div><span class="chip a">fitting it in</span></div>
  <div class="todo">
    <div class="td dn">{icon("circle-check", 18)}<span>Chase order #4471</span></div>
    <div class="td dn">{icon("circle-check", 18)}<span>Service 12 accounts</span></div>
    <div class="td dn">{icon("circle-check", 18)}<span>Return 6 calls</span></div>
    <div class="td dn">{icon("circle-check", 18)}<span>Fix a delivery address</span></div>
    <div class="td now">{icon("clock", 18)}<span>Price call with Contractor A · 3 pm</span></div>
  </div>
  <div class="know">
    <div class="k"><span>List price</span><b class="mono">₹48.00</b></div>
    <div class="k q"><span>Floor</span><b>? {icon("circle-x", 18)}</b></div>
    <div class="k q"><span>History</span><b>? {icon("circle-x", 18)}</b></div>
  </div>
</div>
""",
    css=SHARED + """
.side{position:absolute;top:0;bottom:0;width:590px;padding:24px 26px;display:flex;flex-direction:column;gap:14px}
.buyer{left:0;border:2px solid #cfd4e2}.rep{right:0;border:2px solid var(--p200)}
.sh{display:flex;align-items:center;gap:14px;padding-bottom:14px;border-bottom:1px solid var(--line)}
.sh b{display:block;font-size:22px;color:var(--ink)}.sh span{font-size:15px;color:var(--mute)}.sh .chip{margin-left:auto;font-size:14px}
.it{flex:1;display:flex;gap:14px;align-items:center;border:1px solid var(--line);border-radius:14px;padding:12px 16px}
.ii{width:40px;height:40px;border-radius:10px;background:#eef0f5;color:#4b5470;display:flex;align-items:center;justify-content:center;flex:none}
.it b{display:block;font-size:18px;color:var(--ink)}.it small{font-size:15px;color:var(--mute)}
.nums{display:flex;gap:8px;margin-top:6px}.nums span{font-size:13px;background:#eef0f5;color:#4b5470;border-radius:8px;padding:4px 8px}
.mid{position:absolute;left:590px;right:590px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;text-align:center}
.mid span{font-size:15px;font-weight:700;color:var(--mute);line-height:1.3}
.todo{flex:1;display:flex;flex-direction:column;gap:8px}
.td{flex:1;display:flex;gap:10px;align-items:center;font-size:17px;color:var(--ink);padding:9px 14px;border-radius:12px;border:1px solid var(--line)}
.td.dn{color:var(--mute)}.td.dn span{text-decoration:line-through}.td.dn svg{color:var(--green)}
.td.now{border:2px solid var(--p300);background:var(--p50);font-weight:700}.td.now svg{color:var(--p700)}
.know{margin-top:auto;display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:10px}
.k{border:1px solid var(--p200);background:var(--p50);border-radius:14px;padding:10px 14px}
.k span{display:block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.k b{display:flex;gap:6px;align-items:center;font-size:24px;color:var(--p700)}
.k.q{border-color:var(--red-line);background:var(--red-bg)}.k.q b{color:var(--red)}
""",
)

# ---------------------------------------------------------------- 1 three numbers on a price ruler + account history
hist = [46.8, 46.5, 46.9, 46.2, 45.9, 46.1, 45.6, 45.4, 45.7, 45.2, 45.0, 45.1]
hx = lambda i: 40 + i * 52  # noqa: E731
hy = lambda v: 22 + (47.1 - v) * 130  # noqa: E731
pts = " ".join(f"{hx(i)},{hy(v):.1f}" for i, v in enumerate(hist))
P(
    "three-numbers",
    "Before the conversation",
    "Walk in with three numbers, not one",
    "The floor from landed cost, an opening with room above it, and a walk-away for the relationship.",
    f"""
<div class="card ruler">
  <div class="tag p">{icon("ruler", 16)} Deal prep · 2,000 × M10 bolts</div>
  <div class="scale">
    <div class="band room"><span>room to concede</span></div>
    <div class="band danger"><span>not worth doing</span></div>
    <div class="mk open"><i></i><div><b>Opening</b><small>where you start</small></div><span class="mono">₹48.00</span></div>
    <div class="mk floor"><i></i><div><b>Floor</b><small>landed cost ₹36.90 + minimum margin</small></div><span class="mono">₹42.40</span></div>
    <div class="mk walk"><i></i><div><b>Walk-away</b><small>this account is worth a thin deal</small></div><span class="mono">₹41.20</span></div>
  </div>
</div>
<div class="card acct">
  <div class="ah"><div class="tag n">{icon("history", 16)} Contractor A · last 12 months</div><span class="m">price paid per unit</span></div>
  <svg width="640" height="300" viewBox="0 0 640 300" style="overflow:visible">
    <line x1="30" y1="{hy(47):.0f}" x2="630" y2="{hy(47):.0f}" stroke="#eeeaf8"/><line x1="30" y1="{hy(46):.0f}" x2="630" y2="{hy(46):.0f}" stroke="#eeeaf8"/><line x1="30" y1="{hy(45):.0f}" x2="630" y2="{hy(45):.0f}" stroke="#eeeaf8"/>
    <text x="-2" y="{hy(47)+5:.0f}" font-size="12" fill="#9a97b5" font-family="Inter">4.70</text><text x="-2" y="{hy(46)+5:.0f}" font-size="12" fill="#9a97b5" font-family="Inter">4.60</text><text x="-2" y="{hy(45)+5:.0f}" font-size="12" fill="#9a97b5" font-family="Inter">4.50</text>
    <polyline points="{pts}" fill="none" stroke="#6d5df6" stroke-width="4" stroke-linejoin="round"/>
    {"".join(f'<circle cx="{hx(i)}" cy="{hy(v):.1f}" r="5" fill="#fff" stroke="#6d5df6" stroke-width="3"/>' for i, v in enumerate(hist))}
  </svg>
  <div class="facts">
    <div class="f"><span>Usually pays</span><b class="mono">₹45.10</b></div>
    <div class="f a"><span>Pushes</span><b>every order</b></div>
    <div class="f g"><span>Has walked</span><b>never</b></div>
  </div>
</div>
""",
    css=SHARED + """
.ruler{position:absolute;left:0;top:0;bottom:0;width:640px;padding:22px 26px}
.scale{position:absolute;left:26px;right:26px;top:66px;bottom:22px;border-left:6px solid var(--p200)}
.band{position:absolute;left:0;right:0;display:flex;align-items:center;padding-left:24px;font-size:14px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.room{top:60px;height:150px;background:linear-gradient(180deg,#effaf6,#f6fcfa);color:var(--green);border-radius:0 12px 12px 0}
.room span{position:absolute;right:16px;top:50%;margin-top:-10px}.danger span{position:absolute;right:16px;bottom:10px}
.danger{top:350px;bottom:0;background:repeating-linear-gradient(135deg,#fff4f4 0 12px,#ffecec 12px 24px);color:var(--red);border-radius:0 12px 12px 0}
.mk{position:absolute;left:-14px;right:0;display:flex;align-items:center;gap:16px}
.mk i{width:22px;height:22px;border-radius:50%;border:5px solid #fff;flex:none;box-shadow:0 0 0 2px currentColor}
.mk b{display:block;font-size:22px;color:var(--ink)}.mk small{font-size:15px;color:var(--mute)}
.mk>span{margin-left:auto;font-size:26px;font-weight:600;padding:6px 14px;border-radius:12px;background:#fff;border:2px solid currentColor}
.open{top:4px;color:var(--p700)}.open i{background:var(--p700)}
.floor{top:212px;color:var(--red)}.floor i{background:var(--red)}
.walk{top:300px;color:var(--amber)}.walk i{background:var(--amber)}
.acct{position:absolute;left:680px;right:0;top:0;bottom:0;padding:22px 26px;display:flex;flex-direction:column;gap:12px}
.ah{display:flex;justify-content:space-between;align-items:center;font-size:15px}
.facts{margin-top:auto;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.f{border:1px solid var(--p200);background:var(--p50);border-radius:14px;padding:12px 16px}
.f span{display:block;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.f b{font-size:24px;color:var(--p700)}.f.a{border-color:#f3dc9b;background:var(--amber-bg)}.f.a b{color:var(--amber)}
.f.g{border-color:var(--green-line);background:var(--green-bg)}.f.g b{color:var(--green)}
""",
)

# ---------------------------------------------------------------- 2 the mixing desk: price is one lever of eight
faders = [
    ("tag", "Price", "−4%", 70, "high", True),
    ("calendar-days", "Payment terms", "Net 60 → 30", 30, "low", False),
    ("target", "Volume commitment", "12k / year", 40, "low", False),
    ("boxes", "Order consolidation", "monthly", 55, "low", False),
    ("clock", "Lead time", "+5 days", 35, "low", False),
    ("truck", "Delivery schedule", "staged", 60, "none", False),
    ("layers", "Product mix", "hold add-ons", 45, "low", False),
    ("package", "Packaging", "bulk packed", 25, "low", False),
]
cost = {"high": ("r", "costs margin"), "low": ("g", "low cost"), "none": ("g", "often neutral")}
P(
    "trade-something-other-than-price",
    "What to trade",
    "Price is one lever. There are seven more.",
    "Most cost you less than margin does, and every concession should buy something back.",
    f"""
<div class="desk">
  {"".join(f'''<div class="ch {'lk' if lock else ''}">
    <div class="ci">{icon(i, 22)}</div>
    <div class="trk"><div class="slot"></div><div class="knob" style="bottom:{pos}%">{icon("lock", 16) if lock else ""}</div></div>
    <div class="val mono">{val}</div>
    <b>{name}</b>
    <span class="cost {cost[c][0]}">{cost[c][1]}</span>
  </div>''' for i, name, val, pos, c, lock in faders)}
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.desk{position:absolute;inset:0;background:#fff;border:1px solid var(--line);border-radius:24px;box-shadow:0 14px 34px rgba(27,19,64,.06);display:grid;grid-template-columns:repeat(8,1fr);padding:22px 14px}
.ch{display:flex;flex-direction:column;align-items:center;gap:10px;border-right:1px dashed var(--line);padding:0 8px;text-align:center}
.ch:last-child{border-right:0}
.ci{width:44px;height:44px;border-radius:12px;background:var(--p100);color:var(--p700);display:flex;align-items:center;justify-content:center}
.trk{position:relative;flex:1;width:60px}
.slot{position:absolute;left:50%;top:0;bottom:0;width:10px;margin-left:-5px;border-radius:6px;background:linear-gradient(180deg,#ebe7fd,#ddd5fc)}
.knob{position:absolute;left:4px;width:52px;height:30px;margin-bottom:-15px;border-radius:8px;background:var(--p700);box-shadow:0 4px 10px rgba(109,93,246,.35);display:flex;align-items:center;justify-content:center;color:#fff}
.knob:after{content:"";position:absolute;left:10px;right:10px;top:14px;height:2px;background:rgba(255,255,255,.6)}
.val{font-size:15px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:8px;padding:3px 8px;white-space:nowrap}
.ch b{font-size:16px;line-height:1.2;color:var(--ink);height:40px;display:flex;align-items:center}
.cost{font-size:13px;font-weight:700;border-radius:999px;padding:3px 10px}
.cost.g{background:var(--green-bg);color:var(--green)}.cost.r{background:var(--red-bg);color:var(--red)}
.lk{background:repeating-linear-gradient(135deg,#fff 0 10px,#fff7f7 10px 20px);border-radius:16px;border-right:0;margin-right:10px;outline:2px solid var(--red-line)}
.lk .ci{background:var(--red-bg);color:var(--red)}.lk .slot{background:#f8d3d4}.lk .knob{background:var(--red);box-shadow:0 4px 10px rgba(229,72,77,.35)}
.lk .knob:after{display:none}.lk .val{color:var(--red);background:var(--red-bg)}
""",
)

# ---------------------------------------------------------------- 3 concession shape: two staircases + the conditional reply
def stairs(steps, cls, end):
    mx = 4.0
    bars = "".join(
        f'<div class="bar {cls}"><span class="mono">{s}%</span><div style="height:{(float(s) / mx) * 100:.0f}%"></div><small>move {n + 1}</small></div>'
        for n, s in enumerate(steps)
    )
    return bars + end


P(
    "concession-discipline",
    "Concession discipline",
    "Concessions that shrink read as a limit",
    "The shape of the sequence says more than “final offer”. Attach a condition to every move.",
    f"""
<div class="card pane bad">
  <div class="ph"><div class="tag r">{icon("trending-down", 16)} Reads as an endless ladder</div></div>
  <div class="bars">{stairs(["4", "3", "3", "2.5"], "r", '<div class="bar more"><span>?</span><div></div><small>keep asking</small></div>')}</div>
</div>
<div class="card pane good">
  <div class="ph"><div class="tag g">{icon("shield-check", 16)} Reads as a limit</div></div>
  <div class="bars">{stairs(["4", "1.5", "0.5"], "g", f'<div class="bar wall"><span>{icon("lock", 18)}</span><div></div><small>the floor</small></div>')}</div>
</div>
<div class="talk">
  <div class="bub x"><span class="ix">{icon("circle-x", 20)}</span><span>“Fine, I can do that price.”<small>The buyer learns that asking is enough</small></span></div>
  <div class="bub ok"><span class="ix">{icon("circle-check", 20)}</span><span>“I can do that price with <b>Net 30 instead of Net 60</b>.”<small>The trade stays visible, and you can withdraw it if they decline</small></span></div>
  <div class="rules"><span class="chip p">{icon("undo-2", 15)} Never two in a row</span><span class="chip p">{icon("clock", 15)} Slow down</span></div>
</div>
""",
    css=SHARED + """
.pane{position:absolute;top:0;height:330px;width:690px;padding:18px 24px;display:flex;flex-direction:column}
.bad{left:0;border:2px solid var(--red-line)}.good{right:0;border:2px solid var(--green-line)}
.bars{flex:1;display:flex;gap:18px;align-items:flex-end;padding-top:12px}
.bar{flex:1;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px}
.bar>div{width:100%;border-radius:10px 10px 4px 4px}
.bar span{font-size:22px;font-weight:700}.bar small{font-size:14px;color:var(--mute)}
.bar.r>div{background:linear-gradient(180deg,#f58b8f,#e5484d)}.bar.r span{color:var(--red)}
.bar.g>div{background:linear-gradient(180deg,#5fd0b0,#12a27e)}.bar.g span{color:var(--green)}
.bar.more>div{height:70%;border:3px dashed var(--red);background:var(--red-bg)}.bar.more span{color:var(--red);font-size:28px}
.bar.wall>div{height:100%;background:repeating-linear-gradient(135deg,#ffecec 0 10px,#fff 10px 20px);border:3px solid var(--red);border-radius:10px}
.bar.wall span{color:var(--red)}
.talk{position:absolute;left:0;right:0;top:352px;bottom:0;display:grid;grid-template-columns:1fr 1.35fr auto;gap:16px;align-items:stretch}
.bub{display:flex;align-items:center;gap:12px;border-radius:20px 20px 20px 6px;padding:0 22px;font-size:20px;color:var(--ink)}
.bub small{display:block;margin-top:6px;font-size:15px;color:var(--mute)}.bub.x{background:var(--red-bg);border:1px solid var(--red-line)}.bub.x .ix{color:var(--red)}
.bub.ok{background:var(--green-bg);border:1px solid var(--green-line)}.bub.ok .ix{color:var(--green)}.bub b{color:var(--green)}
.rules{display:flex;flex-direction:column;justify-content:center;gap:10px}.rules .chip{font-size:16px}
""",
)

# ---------------------------------------------------------------- 4 "your competitor is cheaper": decision flow
P(
    "competitor-is-cheaper",
    "The most-used move",
    "“Your competitor is cheaper”: check before you match",
    "Comparability first, then your floor. Prefer a conditional match to an outright one.",
    f"""
<svg class="wires" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M260 260 H320" stroke="#c9b8fa" stroke-width="4" fill="none"/>
  <path d="M660 200 C700 200 700 95 740 95" stroke="#12a27e" stroke-width="4" fill="none"/>
  <path d="M660 330 C700 330 700 350 740 350" stroke="#8662f2" stroke-width="4" fill="none"/>
  <path d="M1040 350 C1070 350 1070 275 1100 275" stroke="#8662f2" stroke-width="4" fill="none"/>
  <path d="M1040 350 C1070 350 1070 435 1100 435" stroke="#9aa3ba" stroke-width="4" fill="none"/>
</svg>
<div class="bubble"><span class="ic n">{icon("message-square", 24)}</span><b>“Your competitor<br>is cheaper.”</b><small>procurement, every cycle</small></div>
<div class="card chk">
  <div class="tag p">{icon("list-checks", 16)} Is it comparable?</div>
  {"".join(f'<div class="ci"><span>{icon(i, 18)}</span>{t}</div>' for i, t in [("ruler", "Same specification"), ("hash", "Same quantity"), ("clock", "Same lead time"), ("calendar-days", "Same payment terms"), ("truck", "Same freight treatment")])}
</div>
<span class="wl g" style="left:672px;top:118px">No</span><span class="wl p" style="left:670px;top:318px">Yes</span>
<div class="card res no"><div class="ic g">{icon("circle-check", 24)}</div><div><b>Resolved without moving price</b><small>Asking politely for the detail settles a meaningful share</small></div></div>
<div class="card res q"><div class="ic p">{icon("scale", 24)}</div><div><b>A real decision</b><small>What is the account worth at the matched price?</small></div></div>
<div class="card res m"><div class="tag p">{icon("handshake", 15)} Above your floor</div><b>Match conditionally</b><small>for a volume commitment, or on this line only</small></div>
<div class="card res lo"><div class="tag n">{icon("circle-x", 15)} Below your floor</div><b>Let it go</b><small>a correct outcome, not a failure</small></div>
""",
    css=SHARED + """
.wires{position:absolute;inset:0}
.bubble{position:absolute;left:0;top:150px;width:260px;height:220px;background:#fff;border:2px solid #cfd4e2;border-radius:24px 24px 24px 6px;padding:22px;display:flex;flex-direction:column;gap:10px}
.bubble b{font-size:24px;line-height:1.2;color:var(--ink)}.bubble small{font-size:15px;color:var(--mute)}
.chk{position:absolute;left:320px;top:30px;width:340px;bottom:30px;padding:20px 22px;display:flex;flex-direction:column;gap:9px;border:2px solid var(--p200)}
.ci{flex:1;display:flex;gap:10px;align-items:center;font-size:17px;color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:8px 12px}
.ci span{color:var(--p700)}
.wl{position:absolute;font-size:14px;font-weight:700;border-radius:999px;padding:3px 10px;background:#fff}.wl.g{color:var(--green);border:2px solid var(--green-line)}.wl.p{color:var(--p700);border:2px solid var(--p200)}
.res{position:absolute;padding:18px 20px}
.res b{display:block;font-size:20px;color:var(--ink)}.res small{display:block;font-size:15px;color:var(--mute);margin-top:4px}
.no{left:740px;right:0;top:30px;height:130px;display:flex;gap:16px;align-items:center;border:2px solid var(--green-line);background:var(--green-bg)}
.q{left:740px;width:300px;top:250px;height:200px;display:flex;flex-direction:column;gap:12px;border:2px solid var(--p200)}
.m{left:1100px;right:0;top:200px;height:150px;border:2px solid var(--p300);background:var(--p50)}
.lo{left:1100px;right:0;top:370px;height:130px;border:2px solid #dde1ea;background:#f6f7fa}
.m .tag,.lo .tag{margin-bottom:6px;font-size:13px}
""",
)

# ---------------------------------------------------------------- 5 rounds three and four: price slides toward the floor
rounds = [("Round 1", "day 1", 48.0, 1), ("Round 2", "day 3", 46.1, 2), ("Round 3", "day 9", 44.6, 3), ("Round 4", "month end", 42.4, 5)]
X = lambda i: 80 + i * 175  # noqa: E731
Y = lambda v: 40 + (48.3 - v) * 46  # noqa: E731
P(
    "rounds-three-and-four",
    "What the revision count tells you",
    "Rounds three and four are where discipline breaks",
    "Time invested, month end and sunk cost all push the same way. That is what the floor is for.",
    f"""
<div class="card chart">
  <svg width="820" height="400" viewBox="0 0 820 400">
    <rect x="40" y="{Y(42.4):.0f}" width="760" height="{400 - Y(42.4):.0f}" fill="#fff4f4"/>
    <line x1="40" y1="{Y(42.4):.0f}" x2="800" y2="{Y(42.4):.0f}" stroke="#e5484d" stroke-width="3" stroke-dasharray="10 8"/>
    <text x="50" y="{Y(42.4) - 12:.0f}" text-anchor="start" font-size="16" font-weight="700" fill="#e5484d" font-family="Inter">Floor ₹42.40</text>
    <polyline points="{" ".join(f"{X(i)},{Y(v):.0f}" for i, (_, _, v, _) in enumerate(rounds))}" fill="none" stroke="#6d5df6" stroke-width="5" stroke-linejoin="round"/>
    <line x1="{X(3)}" y1="{Y(42.4):.0f}" x2="{X(3)}" y2="{Y(41.5):.0f}" stroke="#e5484d" stroke-width="3" stroke-dasharray="4 5"/>
    <circle cx="{X(3)}" cy="{Y(41.5):.0f}" r="9" fill="#fff" stroke="#e5484d" stroke-width="4"/>
    <text x="{X(3) - 18}" y="{Y(41.5) + 6:.0f}" text-anchor="end" font-size="16" font-weight="700" fill="#e5484d" font-family="Inter">asked ₹41.50</text>
    {"".join(f'<circle cx="{X(i)}" cy="{Y(v):.0f}" r="10" fill="#6d5df6" stroke="#fff" stroke-width="4"/><text x="{X(i) + 16}" y="{Y(v) - 14:.0f}" font-size="18" font-weight="700" fill="#1b1340" font-family="JetBrains Mono">₹{v:.2f}</text>' for i, (_, _, v, _) in enumerate(rounds))}
    <text x="{X(3) + 16}" y="{Y(42.4) + 30:.0f}" font-size="15" font-weight="700" fill="#12a27e" font-family="Inter">held</text>
  </svg>
  <div class="ax">{"".join(f'<div class="rd" style="left:{X(i) - 70}px"><b>{r}</b><small>{d}</small><div class="pr">{"".join("<i></i>" for _ in range(p))}</div></div>' for i, (r, d, _, p) in enumerate(rounds))}</div>
  <div class="plab">pressure on the rep</div>
</div>
<div class="sig">
  <div class="card s g"><div class="ic g">{icon("zap", 22)}</div><div><b>Back fast with a specific counter</b><small>engaged, and probably close</small></div></div>
  <div class="card s a"><div class="ic a">{icon("hourglass", 22)}</div><div><b>Two weeks, then “can you do better?”</b><small>often shopping your number elsewhere</small></div></div>
  <div class="card s r"><div class="ic r">{icon("shield-check", 22)}</div><div><b>The floor holds in round four</b><small>the moment judgement is least reliable</small></div></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.chart{position:absolute;left:0;top:0;bottom:0;width:880px;padding:8px 30px 0;overflow:hidden}
.chart svg{position:absolute;left:30px;top:0}
.ax{position:absolute;left:30px;right:30px;bottom:0;height:120px;background:#fff;border-top:1px solid var(--line)}
.rd{position:absolute;top:12px;width:140px;text-align:center}
.rd b{display:block;font-size:17px;color:var(--ink)}.rd small{font-size:14px;color:var(--mute)}
.pr{display:flex;gap:4px;justify-content:center;margin-top:8px}.pr i{width:16px;height:16px;border-radius:4px;background:var(--amber)}
.plab{position:absolute;right:40px;bottom:44px;width:110px;line-height:1.3;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--amber)}
.sig{position:absolute;left:910px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.s{flex:1;display:flex;gap:16px;align-items:center;padding:16px 20px}
.s b{display:block;font-size:19px;line-height:1.25;color:var(--ink)}.s small{font-size:15px;color:var(--mute)}
.s.g{border:2px solid var(--green-line)}.s.a{border:2px solid #f3dc9b}.s.r{border:2px solid var(--red-line)}
""",
)

# ---------------------------------------------------------------- 6 record what happened: the log entry and its three uses
prices = [47.2, 46.4, 45.8, 45.1, 44.6]
sx = lambda i: 14 + i * 62  # noqa: E731
sy = lambda v: 12 + (47.4 - v) * 26  # noqa: E731
P(
    "record-what-happened",
    "Capture what happened",
    "Buyers keep records. Sellers should too.",
    "The price, what it bought, who approved it and why, saved as the deal closes.",
    f"""
<div class="card log">
  <div class="lh"><div class="ic p">{icon("file-text", 24)}</div><div><b>Negotiation record</b><span>Contractor A · 2,000 × M10 bolts · 3 rounds</span></div><span class="chip g">{icon("circle-check", 15)} saved</span></div>
  <div class="fr"><span>Price agreed</span><b class="mono">₹44.60 <s>₹48.00</s></b></div>
  <div class="fr"><span>Traded for</span><b><em>Net 30 instead of Net 60</em><em>12,000 units / year</em></b></div>
  <div class="fr"><span>Approved by</span><b class="who"><i>SM</i>Sales manager · exception −1.2%</b></div>
  <div class="fr"><span>Reason</span><b>Rival quote checked: same spec, terms and freight</b></div>
</div>
<div class="uses">
  <div class="card u"><div class="ic p">{icon("message-square", 22)}</div><div><b>Next quarter’s question</b><small>“Why did our price move?” answered from the record</small></div></div>
  <div class="card u"><div class="ic a">{icon("trending-down", 22)}</div><div><b>Ratchet check</b><small>Is this account pulling you down order by order?</small></div>
    <svg width="280" height="70" viewBox="0 0 280 70"><polyline points="{" ".join(f"{sx(i)},{sy(v):.0f}" for i, v in enumerate(prices))}" fill="none" stroke="#c27803" stroke-width="4"/>{"".join(f'<circle cx="{sx(i)}" cy="{sy(v):.0f}" r="6" fill="#c27803"/>' for i, v in enumerate(prices))}</svg></div>
  <div class="card u"><div class="ic g">{icon("users", 22)}</div><div><b>Clean handover</b><small>A new rep sees the shape of the relationship, not a cold start</small></div></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.log{position:absolute;left:0;top:0;bottom:0;width:760px;padding:22px 26px;display:flex;flex-direction:column;gap:12px;border:2px solid var(--p200)}
.lh{display:flex;align-items:center;gap:14px;padding-bottom:14px;border-bottom:1px solid var(--line)}
.lh b{display:block;font-size:22px;color:var(--ink)}.lh span{font-size:15px;color:var(--mute)}.lh .chip{margin-left:auto;font-size:14px}
.fr{flex:1;display:grid;grid-template-columns:170px 1fr;align-items:center;border:1px solid var(--line);border-radius:14px;padding:0 18px}
.fr>span{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.fr b{font-size:19px;color:var(--ink);display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.fr b.mono{font-size:24px;color:var(--p700)}.fr s{font-size:17px;color:var(--faint)}
.fr em{font-style:normal;font-size:16px;background:var(--p50);border:1px solid var(--p200);color:var(--p700);border-radius:999px;padding:4px 12px}
.who i{font-style:normal;width:32px;height:32px;border-radius:50%;background:var(--p700);color:#fff;font-size:13px;display:flex;align-items:center;justify-content:center}
.uses{position:absolute;left:790px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.u{flex:1;display:flex;gap:16px;align-items:center;padding:14px 20px;position:relative}
.u b{display:block;font-size:19px;color:var(--ink)}.u small{font-size:15px;color:var(--mute)}
.u svg{flex:none;width:150px}
""",
)
