import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# Third parties in neutral slate with no logos; Buyience in purple.
# Margin = (price - cost) / price. Floor price = cost / (1 - floor %).
# Note: never name a class .l or .r here (the footer uses them).
SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.rd{background:var(--red-bg);color:var(--red)}.ic.n{background:#eef0f5;color:#4b5470}.ic.a{background:var(--amber-bg);color:var(--amber)}
.tag{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.tag.n{color:#4b5470}.tag.p{color:var(--p700)}.tag.rd{color:var(--red)}.tag.g{color:var(--green)}.tag.a{color:var(--amber)}
.chip.a{background:var(--amber-bg);color:var(--amber);border:1px solid #f3dc9b}
.chip.s{background:#eef0f5;color:#4b5470;border:1px solid #dde1ea}
.win{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;box-shadow:0 14px 34px rgba(27,19,64,.08)}
.wb{display:flex;align-items:center;gap:7px;background:#f1f2f6;padding:12px 16px;font-size:14px;color:var(--mute)}
.wb i{width:11px;height:11px;border-radius:50%;background:#c3c8d6}.wb span{margin-left:10px}
"""

# ---------------------------------------------------------------- 0 hero: policy finds the loss a month later, a floor stops it at the price
pol = [
    ("pencil", "Price set", "₹45.50 a unit", ""),
    ("send", "Quote sent", "same day", ""),
    ("handshake", "Won", "2,000 units", ""),
    ("receipt", "Invoiced", "₹91,000", ""),
]
flo = [
    ("pencil", "Price set", "₹45.50 a unit"),
    ("send", "Sent at ₹47.50", "or approved below"),
    ("handshake", "Won", "margin intact"),
]
P(
    "before-the-quote-is-sent",
    "Margin guardrails in B2B quoting",
    "A policy tells you what you lost. A floor stops it.",
    "The difference is timing: checked a month later, or enforced while the price can still change.",
    f"""
<div class="lane pl">
  <div class="lh"><span class="tag n">{icon("calendar", 15)} Margin policy</span><small>checked after the fact</small></div>
  <div class="track">
    <div class="ln n"></div>
    {"".join(f'<div class="node"><div class="ic n">{icon(i, 22)}</div><b>{t}</b><small>{s}</small></div>' for i, t, s, _ in pol)}
    <div class="node end bad"><div class="rep"><div class="rh">{icon("file-bar-chart", 16)} Month-end review</div><div class="rb"><span>M12 anchor</span><b class="mono">12.1%</b></div><div class="rb"><span>policy</span><b class="mono">15.0%</b></div><div class="rl">{icon("triangle-alert", 15)} found 4 weeks late</div></div></div>
  </div>
</div>
<div class="lane fl">
  <div class="lh"><span class="tag p">{icon("shield-check", 15)} Margin floor</span><small>enforced at the price</small></div>
  <div class="track">
    <div class="ln p"></div>
    <div class="node"><div class="ic p">{icon("pencil", 22)}</div><b>Price set</b><small>₹45.50 a unit</small></div>
    <div class="gate"><div class="bar"></div><div class="gc"><div class="gh">{icon("shield-alert", 18)} Below floor</div><div class="gr"><span>margin</span><b class="mono">12.1%</b></div><div class="gr"><span>floor</span><b class="mono">15.0%</b></div><div class="go">{icon("user-check", 15)} routed for approval</div></div></div>
    {"".join(f'<div class="node"><div class="ic p">{icon(i, 22)}</div><b>{t}</b><small>{s}</small></div>' for i, t, s in flo[1:])}
  </div>
</div>
""",
    css=SHARED + """
.lane{position:absolute;left:0;right:0;height:240px;border-radius:24px;padding:18px 26px}
.pl{top:0;background:#f6f7fa;border:1px solid #dde1ea}
.fl{bottom:0;background:#fff;border:2px solid var(--p300);box-shadow:0 14px 34px rgba(109,93,246,.1)}
.lh{display:flex;gap:14px;align-items:baseline}.lh small{font-size:15px;color:var(--mute)}
.track{position:relative;display:flex;align-items:flex-start;justify-content:space-between;margin-top:22px;height:170px}
.ln{position:absolute;left:40px;right:120px;top:24px;height:4px;border-radius:4px}
.ln.n{background:repeating-linear-gradient(90deg,#c3c8d6 0 14px,transparent 14px 24px)}
.ln.p{background:var(--p300)}
.node{position:relative;width:180px;display:flex;flex-direction:column;align-items:flex-start;gap:6px}
.node b{font-size:19px;color:var(--ink)}.node small{font-size:15px;color:var(--mute)}
.node.end{width:300px}
.rep{background:#fff;border:2px solid var(--red-line);border-radius:16px;padding:12px 16px;width:300px;margin-top:-14px;box-shadow:0 10px 24px rgba(229,72,77,.1)}
.rh{display:flex;gap:8px;align-items:center;font-size:15px;font-weight:700;color:var(--ink);padding-bottom:6px;border-bottom:1px solid var(--line)}
.rb{display:flex;justify-content:space-between;font-size:15px;color:var(--mute);padding:5px 0}.rb b{color:var(--ink)}
.rb:nth-of-type(2) b{color:var(--red)}
.rl{display:flex;gap:6px;align-items:center;font-size:14px;font-weight:700;color:var(--red);background:var(--red-bg);border-radius:8px;padding:6px 10px}
.gate{position:relative;width:330px;height:170px;margin-top:-14px}
.bar{position:absolute;left:0;top:0;bottom:0;width:10px;border-radius:6px;background:repeating-linear-gradient(180deg,var(--p700) 0 16px,#fff 16px 26px);border:2px solid var(--p700)}
.gc{position:absolute;left:24px;right:0;top:0;background:var(--p50);border:2px solid var(--p300);border-radius:16px;padding:12px 16px}
.gh{display:flex;gap:8px;align-items:center;font-size:16px;font-weight:700;color:var(--p700);padding-bottom:4px}
.gr{display:flex;justify-content:space-between;font-size:15px;color:var(--mute);padding:3px 0}.gr b{color:var(--ink)}
.go{margin-top:6px;display:flex;gap:6px;align-items:center;font-size:14px;font-weight:700;color:#fff;background:var(--p700);border-radius:8px;padding:6px 10px;width:fit-content}
""",
)

# ---------------------------------------------------------------- 1 anatomy: cost basis + threshold + behaviour on one ruler
lo, hi, W = 36.0, 52.0, 1424
X = lambda v: round((v - lo) / (hi - lo) * W)  # noqa: E731
ticks = "".join(
    f'<line x1="{X(v)}" y1="196" x2="{X(v)}" y2="{212 if v % 2 == 0 else 204}" stroke="#b9bdd0" stroke-width="2"/>'
    + (f'<text x="{X(v)}" y="236" text-anchor="middle">₹{v:.0f}</text>' if v % 2 == 0 else "")
    for v in [float(x) for x in range(37, 52)]
)
P(
    "three-parts-of-a-floor",
    "What a margin floor actually is",
    "Three decisions inside one number",
    "A cost basis, a threshold and an enforcement behaviour. The protection lives in those choices.",
    f"""
<svg class="ruler" width="1424" height="520" viewBox="0 0 1424 520">
  <rect x="0" y="176" width="{X(40)}" height="20" fill="#eef0f5"/>
  <rect x="{X(40)}" y="176" width="{X(47.06) - X(40)}" height="20" fill="#fbe3e4"/>
  <rect x="{X(47.06)}" y="176" width="{W - X(47.06)}" height="20" fill="#dff5ec"/>
  <line x1="0" y1="196" x2="1424" y2="196" stroke="#9aa0b8" stroke-width="2"/>
  {ticks}
  <line x1="{X(40)}" y1="120" x2="{X(40)}" y2="196" stroke="#4b5470" stroke-width="4"/>
  <line x1="{X(47.06)}" y1="120" x2="{X(47.06)}" y2="196" stroke="#6d5df6" stroke-width="4"/>
  <path d="M{X(45.5)} 150 l-14 -22 h28 z" fill="#e5484d"/>
  <line x1="{X(45.5)}" y1="150" x2="{X(45.5)}" y2="196" stroke="#e5484d" stroke-width="4" stroke-dasharray="6 5"/>
  <path d="M{X(40)} 262 V276 H{X(47.06)} V262" stroke="#6d5df6" stroke-width="3" fill="none"/>
    <text x="{(X(40) + X(47.06)) / 2}" y="302" text-anchor="middle" class="lab">+15% minimum margin</text>
</svg>
<div class="pin cost" style="left:{X(40) - 214}px"><span class="tag n">{icon("package", 14)} Cost basis</span><b class="mono">₹40.00</b><small>landed, replacement</small></div>
<div class="pin floor" style="left:{X(47.06) + 14}px"><span class="tag p">{icon("shield", 14)} Floor price</span><b class="mono">₹47.06</b><small>₹40.00 ÷ (1 − 15%)</small></div>
<div class="pin prop" style="left:{X(45.5) - 250}px"><span class="tag rd">{icon("pencil", 14)} Rep proposes</span><b class="mono">₹45.50</b><small>12.1% margin</small></div>
<div class="parts">
  <div class="card pt"><div class="ic n">{icon("package", 22)}</div><div><b>1 · Cost basis</b><small>Which cost, including freight and duty, refreshed how often</small></div></div>
  <div class="card pt"><div class="ic p">{icon("percent", 22)}</div><div><b>2 · Threshold</b><small>Minimum % or ₹ contribution, by category or customer tier</small></div></div>
  <div class="card pt hot"><div class="ic a">{icon("route", 22)}</div><div><b>3 · Behaviour at breach</b><small>Warn, block, or route ₹45.50 to a manager for approval</small></div></div>
</div>
""",
    css=SHARED + """
.ruler{position:absolute;inset:0}
.ruler text{font:500 15px Inter;fill:#6b6890}.ruler .lab{font:700 17px Inter;fill:#6d5df6}
.pin{position:absolute;top:4px;width:236px;display:flex;flex-direction:column;gap:2px}
.pin b{font-size:30px;color:var(--ink)}.pin small{font-size:14px;color:var(--mute)}
.pin.cost{top:0;align-items:flex-end;text-align:right;width:200px}
.pin.prop{top:0;align-items:flex-end;text-align:right}.pin.prop b{color:var(--red)}
.pin.floor b{color:var(--p700)}
.parts{position:absolute;left:0;right:0;bottom:0;height:180px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.pt{display:flex;gap:16px;align-items:flex-start;padding:26px 24px}
.pt b{display:block;font-size:22px;color:var(--ink);margin-bottom:6px}.pt small{font-size:17px;line-height:1.4;color:var(--mute)}
.pt.hot{border:2px solid #f3dc9b}
""",
)

# ---------------------------------------------------------------- 2 four cost bases for the same item over a year of rising cost
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
repl = [36.0, 36.4, 37.0, 37.6, 38.3, 39.0, 39.8, 40.6, 41.5, 42.4, 43.2, 44.0]
wavg = [35.4, 35.6, 35.9, 36.3, 36.8, 37.3, 37.9, 38.5, 39.2, 39.9, 40.6, 41.2]
lastp = [36.2, 36.2, 37.1, 37.1, 38.5, 38.5, 39.6, 40.9, 40.9, 42.2, 43.4, 38.5]
std = [36.0] * 12
cx = lambda i: 70 + i * 74  # noqa: E731
cy = lambda v: round(440 - (v - 34) / 12 * 400)  # noqa: E731
poly = lambda vals: " ".join(f"{cx(i)},{cy(v)}" for i, v in enumerate(vals))  # noqa: E731
grid = "".join(
    f'<line x1="60" y1="{cy(v)}" x2="900" y2="{cy(v)}" stroke="#ece9f7"/><text x="50" y="{cy(v) + 5}" text-anchor="end">₹{v}</text>'
    for v in (36, 38, 40, 42, 44, 46)
)
mlab = "".join(f'<text x="{cx(i)}" y="474" text-anchor="middle">{m}</text>' for i, m in enumerate(months))
steps_last = "".join(f'<circle cx="{cx(i)}" cy="{cy(v)}" r="6" fill="#fff" stroke="#c27803" stroke-width="3"/>' for i, v in enumerate(lastp))
bases = [
    ("Standard (set Jan)", "₹36.00", "25.0%", True, "#4b5470"),
    ("Last purchase", "₹38.50", "19.8%", True, "#c27803"),
    ("Weighted average", "₹41.20", "14.2%", False, "#8a8fa8"),
    ("Replacement", "₹44.00", "8.3%", False, "#6d5df6"),
]
P(
    "four-costs-four-floors",
    "The cost basis question",
    "Same item, four costs, four different floors",
    "In a rising-cost category, the floor built on the wrong cost approves quotes that lose money.",
    f"""
<svg class="ch" width="920" height="520" viewBox="0 0 920 520">
  {grid}{mlab}
  <polyline points="{poly(std)}" fill="none" stroke="#4b5470" stroke-width="4" stroke-dasharray="10 8"/>
  <polyline points="{poly(wavg)}" fill="none" stroke="#8a8fa8" stroke-width="4"/>
  <polyline points="{poly(lastp)}" fill="none" stroke="#c27803" stroke-width="2" opacity=".5"/>
  {steps_last}
  <polyline points="{poly(repl)}" fill="none" stroke="#6d5df6" stroke-width="5"/>
  <circle cx="{cx(11)}" cy="{cy(44)}" r="8" fill="#6d5df6"/>
  <text x="{cx(10) - 4}" y="{cy(38.5) + 34}" text-anchor="middle" class="ann">one cheap lot</text>
</svg>
<div class="card side">
  <div class="sh"><span class="tag n">{icon("file-text", 14)} A ₹48.00 quote in December</span><small>15% floor</small></div>
  {"".join(f'<div class="br"><i style="background:{c}"></i><div class="bn"><b>{n}</b><small class="mono">cost {v}</small></div><span class="mono {"ok" if ok else "no"}">{m}</span>{icon("circle-check" if ok else "circle-x", 22, "#12a27e" if ok else "#e5484d")}</div>' for n, v, m, ok, c in bases)}
  <div class="warn">{icon("triangle-alert", 17)} Two of the four approve a quote that is below floor on replacement cost</div>
</div>
""",
    css=SHARED + """
.ch{position:absolute;left:0;top:0}
.ch text{font:500 14px Inter;fill:#6b6890}.ch .ann{font:600 14px Inter;fill:#c27803}
.side{position:absolute;left:950px;right:0;top:0;bottom:0;padding:18px 22px;display:flex;flex-direction:column}
.sh{display:flex;justify-content:space-between;align-items:baseline;padding-bottom:10px;border-bottom:1px solid var(--line)}.sh small{font-size:14px;color:var(--mute)}
.br{flex:1;display:flex;align-items:center;gap:12px;border-bottom:1px solid var(--line)}
.br i{width:14px;height:14px;border-radius:4px;flex:none}
.bn{flex:1}.bn b{display:block;font-size:17px;color:var(--ink)}.bn small{font-size:14px;color:var(--mute)}
.br span{font-size:20px;font-weight:600}.br .ok{color:var(--green)}.br .no{color:var(--red)}
.warn{margin-top:14px;display:flex;gap:8px;align-items:flex-start;font-size:15px;line-height:1.35;font-weight:600;color:var(--red);background:var(--red-bg);border-radius:12px;padding:10px 12px}
.warn svg{flex:none;margin-top:2px}
""",
)

# ---------------------------------------------------------------- 3 landed cost and staleness
stack = [("Unit cost", 44.00, "#6d5df6"), ("Freight", 3.10, "#a07cf5"), ("Duty", 2.60, "#c9b8fa"), ("Handling", 1.30, "#ddd5fc")]
sy = lambda v: 470 - v * 7.4  # noqa: E731
acc = 0.0
segs = ""
for n, v, c in stack:
    y1, y2 = sy(acc + v), sy(acc)
    segs += f'<rect x="250" y="{y1:.0f}" width="170" height="{y2 - y1:.0f}" fill="{c}"/>'
    ly = (y1 + y2) / 2 + 5 if n == "Unit cost" else {"Freight": 172, "Duty": 198, "Handling": 224}[n]
    segs += f'<line x1="420" y1="{(y1 + y2) / 2:.0f}" x2="432" y2="{ly - 5:.0f}" stroke="#b9bdd0" stroke-width="1.5"/>'
    segs += f'<text x="436" y="{ly:.0f}">{n} <tspan class="mono">₹{v:.2f}</tspan></text>'
    acc += v
P(
    "landed-and-current",
    "Landed cost and staleness",
    "The floor is only as true as the cost under it",
    "Leave out freight and duty, or let the cost stop updating, and the floor is too low by exactly that much.",
    f"""
<svg class="lc" width="780" height="520" viewBox="0 0 780 520">
  <rect x="40" y="{sy(44):.0f}" width="170" height="{470 - sy(44):.0f}" fill="#6d5df6"/>
  <text x="125" y="500" text-anchor="middle" class="cap">Unit only</text>
  {segs}
  <text x="335" y="500" text-anchor="middle" class="cap">Landed</text>
  <line x1="20" y1="{sy(51.76):.0f}" x2="640" y2="{sy(51.76):.0f}" stroke="#4b5470" stroke-width="3" stroke-dasharray="8 6"/>
  <text x="20" y="{sy(51.76) - 10:.0f}" class="fl">floor ₹51.76</text>
  <line x1="230" y1="{sy(60.00):.0f}" x2="640" y2="{sy(60.00):.0f}" stroke="#6d5df6" stroke-width="3" stroke-dasharray="8 6"/>
  <text x="230" y="{sy(60.00) - 10:.0f}" class="fl p">floor ₹60.00</text>
  <path d="M630 {sy(60):.0f} H650 V{sy(51.76):.0f} H630" stroke="#e5484d" stroke-width="3" fill="none"/>
  <text x="664" y="{sy(55.9) - 4:.0f}" class="gap">₹8.24</text>
  <text x="664" y="{sy(55.9) + 20:.0f}" class="gs">a unit too low</text>
</svg>
<div class="win stale">
  <div class="wb"><i></i><i></i><i></i><span>Quote · M12 stainless anchor</span></div>
  <div class="sq">
    <div class="qr"><span>Price</span><b class="mono">₹53.00</b></div>
    <div class="qr"><span>Cost on file</span><b class="mono">₹44.00</b></div>
    <div class="qr"><span>Floor on file</span><b class="mono">₹51.76</b></div>
    <div class="clock">{icon("clock-alert", 20)} cost last updated <b>12 Jul</b> · 157 days ago</div>
    <div class="green">{icon("circle-check", 26)} <div><b>Above floor</b><small>17.0% on the stale cost</small></div></div>
    <div class="truth">{icon("triangle-alert", 18)} On today’s landed cost of ₹51.00 the margin is <b class="mono">3.8%</b></div>
  </div>
</div>
""",
    css=SHARED + """
.lc{position:absolute;left:0;top:0}
.lc text{font:500 16px Inter;fill:#3e3a63}.lc .cap{font:700 17px Inter;fill:#1b1340}
.lc .fl{font:700 15px Inter;fill:#4b5470}.lc .fl.p{fill:#6d5df6}
.lc .gap{font:800 34px Inter;fill:#e5484d}.lc .gs{font:600 16px Inter;fill:#e5484d}
.stale{position:absolute;left:800px;right:0;top:0;bottom:0;display:flex;flex-direction:column}
.sq{flex:1;padding:18px 24px;display:flex;flex-direction:column;justify-content:space-between}
.qr{display:flex;justify-content:space-between;font-size:18px;color:var(--mute);border-bottom:1px solid var(--line);padding:8px 0}.qr b{color:var(--ink);font-size:20px}
.clock{display:flex;gap:8px;align-items:center;font-size:16px;color:var(--amber);background:var(--amber-bg);border:1px solid #f3dc9b;border-radius:10px;padding:8px 12px}
.green{display:flex;gap:14px;align-items:center;background:var(--green-bg);border:2px solid var(--green-line);border-radius:14px;padding:14px 18px;color:var(--green)}
.green b{display:block;font-size:22px}.green small{font-size:15px;color:var(--mute)}
.truth{margin-top:auto;display:flex;gap:8px;align-items:center;font-size:16px;color:var(--red);font-weight:600;border:2px dashed var(--red-line);border-radius:12px;padding:12px 14px}
.truth svg{flex:none}
""",
)

# ---------------------------------------------------------------- 4 blended total hides a loss-making line
lines = [
    ("Hex bolt M10", "10,000", "₹4.20", "₹3.20", "23.8%", ""),
    ("Stainless anchor M12", "2,000", "₹48.00", "₹51.00", "−6.3%", "bad"),
    ("Flat washer M10", "20,000", "₹0.90", "₹0.62", "31.1%", ""),
    ("Threaded rod 1 m", "500", "₹210.00", "₹150.00", "28.6%", ""),
]
P(
    "check-every-line",
    "Line level, not quote level",
    "A healthy total can hide a line sold below cost",
    "Blended margin averages a loss into a profitable quote. Line-level checks find the line.",
    f"""
<div class="win qt">
  <div class="wb"><i></i><i></i><i></i><span>Quote Q-2184 · 4 lines · 15% floor</span></div>
  <div class="th"><span>Item</span><span>Qty</span><span>Price</span><span>Cost</span><span>Margin</span></div>
  {"".join(f'<div class="tr {c}"><span>{n}</span><span class="mono">{q}</span><span class="mono">{p}</span><span class="mono">{co}</span><b class="mono">{m}</b></div>' for n, q, p, co, m, c in lines)}
  <div class="tot"><span>Quote total</span><span class="mono">₹2,61,000</span><b class="mono">15.2%</b></div>
</div>
<div class="verdicts">
  <div class="card vd blend"><span class="tag n">{icon("sigma", 14)} Checked on the total</span><div class="vv">{icon("circle-check", 30)} <b class="mono">15.2%</b></div><small>Shows green. The anchor line ships at a loss of ₹6,000.</small><div class="mix"><i class="pos" style="flex:45.6"></i><i class="neg" style="flex:6"></i></div><div class="mixl"><span>₹45,600 profit on 3 lines</span><span class="neg">−₹6,000 on 1</span></div></div>
  <div class="card vd line"><span class="tag p">{icon("list-checks", 14)} Checked on every line</span><div class="vv">{icon("circle-x", 30)} <b>Line 2</b></div><small>Anchor at −6.3% routes for approval. Fix that line, not the whole quote.</small><div class="lchips">{"".join(f'<span class="{c}">{n}</span>' for n, c in [("1 ✓", "g"), ("2 ✗", "rd"), ("3 ✓", "g"), ("4 ✓", "g")])}</div></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.qt{position:absolute;left:0;top:0;bottom:0;width:900px;display:flex;flex-direction:column}
.th,.tr,.tot{display:grid;grid-template-columns:1fr 110px 120px 120px 110px;align-items:center;padding:0 24px;column-gap:10px}
.th{height:46px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);border-bottom:1px solid var(--line)}
.th span:not(:first-child),.tr span:not(:first-child),.tr b,.tot span:not(:first-child),.tot b{text-align:right}
.tr{flex:1;font-size:18px;color:var(--ink);border-bottom:1px solid var(--line)}.tr b{font-size:19px;color:var(--green)}
.tr.bad{background:var(--red-bg);box-shadow:inset 4px 0 0 var(--red)}.tr.bad b{color:var(--red)}
.tot{height:80px;font-size:19px;font-weight:700;color:var(--ink);background:#f6f7fa;grid-template-columns:1fr 240px 110px}.tot b{color:var(--green);font-size:22px}
.verdicts{position:absolute;left:930px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:20px}
.vd{flex:1;padding:20px 22px;display:flex;flex-direction:column;gap:10px}
.vd small{font-size:16px;line-height:1.4;color:var(--mute)}
.vv{display:flex;gap:12px;align-items:center}.vv b{font-size:34px}
.blend{background:#f6f7fa;border-color:#dde1ea}.blend .vv{color:var(--green)}
.line{border:2px solid var(--p300)}.line .vv{color:var(--red)}
.mix{margin-top:auto;display:flex;height:18px;border-radius:9px;overflow:hidden;gap:3px}.mix .pos{background:var(--green)}.mix .neg{background:var(--red)}
.mixl{display:flex;justify-content:space-between;font-size:14px;color:var(--mute);font-weight:600}.mixl .neg{color:var(--red)}
.lchips{margin-top:auto;display:flex;gap:10px}.lchips span{flex:1;text-align:center;font-size:15px;font-weight:700;border-radius:10px;padding:8px 0}
.lchips .g{background:var(--green-bg);color:var(--green)}.lchips .rd{background:var(--red-bg);color:var(--red);border:2px solid var(--red-line)}
""",
)

# ---------------------------------------------------------------- 5 warn, block or route
P(
    "warn-block-or-route",
    "What happens at the moment of breach",
    "Warn, block, or route it for approval",
    "Warnings get clicked through. Blocks get worked around. A fast approval keeps the exception and the record.",
    f"""
<div class="col3">
  <div class="opt">
    <div class="oh"><span class="tag a">{icon("triangle-alert", 14)} Soft warning</span></div>
    <div class="win mk">
      <div class="wb"><i></i><i></i><i></i></div>
      <div class="mb"><div class="mq">{"".join(f'<div class="mr {c}"><span>{n}</span><b class="mono">{m}</b></div>' for n, m, c in [("Hex bolt M10", "23.8%", ""), ("Anchor M12", "12.1%", "wa"), ("Flat washer", "31.1%", "")])}</div><div class="ban">{icon("triangle-alert", 18)} Line 2 is below the 15% floor</div>
        <div class="btns"><span class="b2">Edit price</span><span class="b1">Send anyway {icon("mouse-pointer-2", 22, "#1b1340")}</span></div></div>
    </div>
    <div class="out bad">{icon("repeat", 18)} Dismissed 41 times this month</div>
  </div>
  <div class="opt">
    <div class="oh"><span class="tag rd">{icon("lock", 14)} Hard block</span></div>
    <div class="win mk">
      <div class="wb"><i></i><i></i><i></i></div>
      <div class="mb"><div class="mq">{"".join(f'<div class="mr {c}"><span>{n}</span><b class="mono">{m}</b></div>' for n, m, c in [("Hex bolt M10", "23.8%", ""), ("Anchor M12", "12.1%", "bl"), ("Flat washer", "31.1%", "")])}</div><div class="blk">{icon("lock", 34)}<b>Can’t send below floor</b></div>
        <div class="side">{icon("arrow-down-right", 18)} {icon("mail", 18)} quote retyped in email</div></div>
    </div>
    <div class="out bad">{icon("eye-off", 18)} No price, no reason, no record</div>
  </div>
  <div class="opt good">
    <div class="oh"><span class="tag p">{icon("route", 14)} Routed approval</span></div>
    <div class="win mk">
      <div class="wb"><i></i><i></i><i></i><span>Approval request</span></div>
      <div class="mb"><div class="ar"><span>Anchor M12 at ₹45.50</span><b class="mono">12.1%</b></div>
        <div class="ar s"><span>Floor</span><b class="mono">15.0% · ₹47.06</b></div><div class="ar s"><span>Requested by</span><b>AK · 09:12</b></div><div class="why">“Into a ₹4.1L project order”</div>
        <div class="appr"><div class="av">SM</div><div><b>Sales manager</b><small>Approved in 4 min</small></div>{icon("circle-check", 24, "#12a27e")}</div></div>
    </div>
    <div class="out ok">{icon("history", 18)} Exception kept, and on the record</div>
  </div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.col3{position:absolute;inset:0;display:grid;grid-template-columns:repeat(3,1fr);gap:30px}
.opt{display:flex;flex-direction:column;gap:14px}
.mk{flex:1;display:flex;flex-direction:column}
.mb{flex:1;padding:18px 20px;display:flex;flex-direction:column;gap:14px}
.ban{display:flex;gap:8px;align-items:center;font-size:17px;font-weight:600;color:var(--amber);background:var(--amber-bg);border:1px solid #f3dc9b;border-radius:12px;padding:12px 14px}
.btns{margin-top:auto;display:flex;gap:12px;justify-content:flex-end}
.btns span{display:flex;gap:6px;align-items:center;font-size:16px;font-weight:600;border-radius:10px;padding:10px 16px}
.b2{border:1px solid var(--line);color:var(--mute)}.b1{background:var(--amber);color:#fff;position:relative}
.b1 svg{position:absolute;right:-10px;bottom:-16px}
.blk{flex:1;display:flex;flex-direction:row;align-items:center;justify-content:center;gap:12px;color:var(--red);background:var(--red-bg);border-radius:14px}
.blk b{font-size:20px;color:var(--ink)}
.mq{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.mr{display:flex;justify-content:space-between;font-size:16px;color:var(--ink);padding:9px 14px;border-bottom:1px solid var(--line)}.mr:last-child{border-bottom:0}.mr b{color:var(--green)}
.mr.wa{background:var(--amber-bg)}.mr.wa b{color:var(--amber)}.mr.bl{background:var(--red-bg)}.mr.bl b{color:var(--red)}
.ar.s{font-size:15px;color:var(--mute)}.ar.s b{color:var(--ink)}
.side{display:flex;gap:8px;align-items:center;font-size:16px;color:#4b5470;font-weight:600;background:#eef0f5;border-radius:10px;padding:10px 14px}
.ar{display:flex;justify-content:space-between;font-size:17px;color:var(--ink);border-bottom:1px solid var(--line);padding-bottom:10px}.ar b{color:var(--red)}
.why{font-size:16px;color:var(--mute);font-style:italic;background:var(--p50);border-radius:10px;padding:10px 12px}
.appr{margin-top:auto;display:flex;gap:12px;align-items:center;border:2px solid var(--green-line);background:var(--green-bg);border-radius:14px;padding:10px 14px}
.appr div:nth-child(2){flex:1}.appr b{display:block;font-size:16px;color:var(--ink)}.appr small{font-size:14px;color:var(--green);font-weight:600}
.av{width:38px;height:38px;border-radius:50%;background:var(--p100);color:var(--p700);font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center}
.good .mk{border:2px solid var(--p300)}
.out{display:flex;gap:8px;align-items:center;font-size:16px;font-weight:700;border-radius:12px;padding:12px 14px}
.out.bad{color:var(--red);background:var(--red-bg)}.out.ok{color:var(--green);background:var(--green-bg)}
""",
)

# ---------------------------------------------------------------- 6 the audit trail and what it shows
log = [
    ("09:12", "AK", "Anchor M12", "₹45.50", "approved", "project order", "p"),
    ("10:40", "RS", "Anchor M12", "₹46.00", "approved", "match competitor", "p"),
    ("11:05", "AK", "Hex bolt M10", "₹4.20", "above floor", "—", "g"),
    ("13:22", "NV", "Anchor M12", "₹45.00", "approved", "slow stock", "p"),
    ("15:48", "RS", "Threaded rod", "₹196.00", "rejected", "no reason given", "rd"),
]
cats = [("Stainless anchors", 9), ("Threaded rod", 2), ("Flat washers", 1), ("Hex bolts", 0)]
P(
    "every-change-leaves-a-trail",
    "The audit trail is half the value",
    "Every price change leaves a trail",
    "Who set it, against what floor, and why. A pattern of exceptions is information about the rule.",
    f"""
<div class="win lg">
  <div class="wb"><i></i><i></i><i></i><span>Price-change history · today</span></div>
  <div class="lh"><span>Time</span><span>Rep</span><span>Line</span><span>Price</span><span>Floor check</span><span>Reason</span></div>
  {"".join(f'<div class="lr"><span class="mono">{t}</span><span><i class="av">{r}</i></span><span>{n}</span><span class="mono">{p}</span><span><em class="{c}">{a}</em></span><span class="m">{w}</span></div>' for t, r, n, p, a, w, c in log)}
</div>
<div class="card pat">
  <span class="tag n">{icon("bar-chart-3", 14)} Overrides by category · 30 days</span>
  {"".join(f'<div class="pr"><span>{n}</span><div class="pb"><i style="width:{max(v, 0.15) / 9 * 100:.0f}%" class="{"hot" if v == 9 else ""}"></i></div><b class="mono">{v}</b></div>' for n, v in cats)}
  <div class="ins">{icon("lightbulb", 18)} Nine on one category: check the floor or its cost, before the reps</div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.lg{position:absolute;left:0;top:0;bottom:0;width:900px;display:flex;flex-direction:column}
.lh,.lr{display:grid;grid-template-columns:70px 60px 1.1fr 100px 140px 1.2fr;align-items:center;gap:10px;padding:0 22px}
.lh{height:44px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);border-bottom:1px solid var(--line)}
.lr{flex:1;font-size:17px;color:var(--ink);border-bottom:1px solid var(--line)}.lr:last-child{border-bottom:0}
.lr .m{color:var(--mute);font-size:15px}
.av{font-style:normal;display:inline-flex;width:34px;height:34px;border-radius:50%;background:#eef0f5;color:#4b5470;font-size:13px;font-weight:700;align-items:center;justify-content:center}
.lr em{font-style:normal;font-size:14px;font-weight:700;border-radius:999px;padding:4px 10px}
.lr em.p{background:var(--p100);color:var(--p700)}.lr em.g{background:var(--green-bg);color:var(--green)}.lr em.rd{background:var(--red-bg);color:var(--red)}
.pat{position:absolute;left:930px;right:0;top:0;bottom:0;padding:22px 24px;display:flex;flex-direction:column;gap:6px}
.pr{flex:1;display:grid;grid-template-columns:1fr 30px;align-content:center;align-items:center;gap:6px 10px}.pr span{grid-column:1/-1}
.pr span{font-size:16px;color:var(--ink);font-weight:600}
.pr b{font-size:18px;color:var(--ink);text-align:right}
.pb{height:16px;border-radius:8px;background:#f1f2f6}
.pb i{display:block;height:100%;border-radius:8px;background:#b9bdd0}.pb i.hot{background:var(--p700)}
.ins{display:flex;gap:8px;align-items:flex-start;font-size:15px;line-height:1.35;font-weight:600;color:var(--p700);background:var(--p50);border:1px solid var(--p200);border-radius:12px;padding:10px 12px}
.ins svg{flex:none;margin-top:2px}
""",
)

# ---------------------------------------------------------------- 7 start small: one category, observe, then route and expand
vol = [("Fasteners", 100), ("Anchors", 62), ("Tools", 38), ("Safety", 24)]
hist = [2, 5, 9, 14, 18, 15, 10, 6, 3]
obs = [("W1", 38), ("W2", 22), ("W3", 11), ("W4", 7)]
P(
    "start-with-one-category",
    "How to set your first floor",
    "Start with one category, in observe mode",
    "Calibrate on what you’ve actually achieved, watch what would have breached, then turn on approvals.",
    f"""
<div class="flow">
  <div class="card stp"><div class="sh"><span class="num">1</span><b>Highest-volume category</b></div>
    <div class="vb">{"".join(f'<div class="vr"><span>{n}</span><i style="width:{v}%" class="{"on" if v == 100 else ""}"></i></div>' for n, v in vol)}</div>
    <small class="sc">where getting it right moves the most money</small></div>
  <div class="card stp"><div class="sh"><span class="num">2</span><b>True landed cost</b></div>
    <div class="ls"><div class="lsb"><i style="flex:44"></i><i style="flex:3.1"></i><i style="flex:2.6"></i><i style="flex:1.3"></i></div><small>unit + freight + duty + handling</small><b class="mono">₹51.00</b></div>
    <small class="sc">decide the cost basis and how often it refreshes</small></div>
  <div class="card stp"><div class="sh"><span class="num">3</span><b>Floor from history</b></div>
    <div class="hg">{"".join(f'<i style="height:{h * 12}px" class="{"lo" if k < 2 else ""}"></i>' for k, h in enumerate(hist))}<div class="fm"><span>floor 18%</span></div></div><div class="ax"><span>8%</span><span>20%</span><span>32%</span></div>
    <small class="sc">achieved margins, last 12 months; floor below most of them</small></div>
  <div class="card stp"><div class="sh"><span class="num">4</span><b>Observe mode</b></div>
    <div class="ob">{"".join(f'<div class="oc"><b class="mono">{v}</b><i style="height:{v * 6}px"></i><span>{w}</span></div>' for w, v in obs)}</div>
    <small class="sc">would-have-breached quotes a week, logged, nothing blocked</small></div>
  <div class="card stp go"><div class="sh"><span class="num">5</span><b>Route and expand</b></div>
    <div class="ex"><div class="pill on">{icon("route", 15)} Approvals on · Fasteners</div><div class="pill">{icon("plus", 15)} Anchors next</div><div class="pill">{icon("plus", 15)} then Tools</div></div>
    <small class="sc">once the first category behaves</small></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.flow{position:absolute;inset:0;display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
.stp{padding:18px 16px;display:flex;flex-direction:column;gap:14px}
.sh{display:flex;gap:10px;align-items:center}.sh b{font-size:17px;line-height:1.2;color:var(--ink)}
.sc{margin-top:auto;font-size:14px;line-height:1.35;color:var(--mute)}
.vb{flex:1;display:flex;flex-direction:column;justify-content:center;gap:16px}
.vr span{display:block;font-size:14px;color:var(--mute);margin-bottom:4px}
.vr i{display:block;height:20px;border-radius:6px;background:#dde1ea}.vr i.on{background:var(--p700)}
.ls{flex:1;display:flex;flex-direction:column;justify-content:center;gap:12px}
.lsb{display:flex;height:220px;flex-direction:column-reverse;border-radius:10px;overflow:hidden;width:90px;align-self:center}
.lsb i:nth-child(1){background:var(--p700)}.lsb i:nth-child(2){background:var(--p500)}.lsb i:nth-child(3){background:var(--p300)}.lsb i:nth-child(4){background:var(--p200)}
.ls small{font-size:14px;color:var(--mute);text-align:center}.ls b{font-size:26px;color:var(--ink);text-align:center}
.hg{position:relative;height:270px;margin-top:10px;display:flex;align-items:flex-end;gap:5px;padding-top:20px;border-bottom:2px solid #dde1ea}
.hg i{flex:1;background:var(--p300);border-radius:4px 4px 0 0}.hg i.lo{background:#dde1ea}
.fm{position:absolute;left:calc(2 * (100% + 5px) / 9 - 4px);top:0;bottom:0;border-left:3px dashed var(--p700)}.fm span{position:absolute;left:6px;top:-4px;font-size:13px;font-weight:700;color:var(--p700);white-space:nowrap}
.ax{display:flex;justify-content:space-between;font-size:12px;color:var(--mute);margin-top:-8px}
.ob{height:290px;display:flex;align-items:flex-end;gap:10px}
.oc{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px}
.oc b{font-size:16px;color:var(--ink)}.oc i{width:100%;background:var(--amber);border-radius:6px 6px 0 0;opacity:.75}.oc span{font-size:13px;color:var(--mute)}
.go{border:2px solid var(--p300)}
.ex{flex:1;display:flex;flex-direction:column;justify-content:center;gap:12px}
.pill{display:flex;gap:8px;align-items:center;font-size:15px;font-weight:600;color:#4b5470;border:1px dashed #c3c8d6;border-radius:12px;padding:12px}
.pill.on{color:#fff;background:var(--p700);border:0}
""",
)
