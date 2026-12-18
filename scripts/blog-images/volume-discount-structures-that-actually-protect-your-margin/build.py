import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# Note: never name a class .l, .r, .n, .s or .q here (footer / kit classes use them).
SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.rd{background:var(--red-bg);color:var(--red)}.ic.sl{background:#eef0f5;color:#4b5470}.ic.a{background:var(--amber-bg);color:var(--amber)}
.tag{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;white-space:nowrap}
.tag.sl{color:#4b5470}.tag.p{color:var(--p700)}.tag.rd{color:var(--red)}.tag.g{color:var(--green)}.tag.a{color:var(--amber)}
.chip.a{background:var(--amber-bg);color:var(--amber);border:1px solid #f3dc9b}
.chip.sl{background:#eef0f5;color:#4b5470;border:1px solid #dde1ea}
.chip.rd{background:var(--red-bg);color:var(--red);border:1px solid var(--red-line)}
.win{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;box-shadow:0 14px 34px rgba(27,19,64,.08)}
.wb{display:flex;align-items:center;gap:7px;background:#f1f2f6;padding:11px 16px;font-size:14px;color:var(--mute);white-space:nowrap}
.wb i{width:11px;height:11px;border-radius:50%;background:#c3c8d6;flex:none}.wb span{margin-left:10px}
"""

SVGF = 'font-family="Inter"'
MONOF = 'font-family="JetBrains Mono"'
SKU = "M10 × 30 hex bolt, zinc"
LIST = 10.00
BASE = 7.50
F = 150  # fixed cost per order: processing, invoicing, minimum handling
FLOOR = 0.12


def fr(q):
    return 0.55 if q < 500 else 0.45 if q < 1000 else 0.40


def cost(q):
    return BASE + fr(q) + F / q


def floor_price(q):
    return cost(q) / (1 - FLOOR)


def rs(v):
    return f"₹{v:,.2f}"


def pc(v):
    return f"{v * 100:.1f}%"


assert round(cost(250), 2) == 8.65 and round(cost(1000), 2) == 8.05
FP1000 = round(floor_price(1000), 2)
assert FP1000 == 9.15
SHEET = 9.00  # 10% off at 1,000+
M_SHEET = (SHEET - cost(1000)) / SHEET

# ---------------------------------------------------------------- 0 hero
BRK = [("1–249", "List", LIST), ("250–999", "5% off", 9.50), ("1,000+", "10% off", SHEET)]
sheet = "".join(f'<div class="br0 {"hl" if k == 2 else ""}"><span>{q} units</span><em>{d}</em><b class="mono">{rs(p)}</b></div>' for k, (q, d, p) in enumerate(BRK))
lo, hi = 7.6, 10.2
def yy(v):
    return (v - lo) / (hi - lo) * 100
P(
    "round-number-discount",
    "Volume discount structures that protect margin",
    "A discount that sounds right can still lose money",
    "“10% off 1,000+” sounded attractive. On a 1,000-unit order of this bolt, it lands below the margin floor.",
    f"""
<div class="ps0 card">
  <span class="tag sl">{icon("file-spreadsheet", 15)} Price sheet · {SKU}</span>
  {sheet}
  <div class="nt0">{icon("message-circle", 15)} “Round, competitive, easy to explain”</div>
</div>
<div class="rl0 card">
  <span class="tag p">{icon("scale", 15)} One 1,000-unit order, per bolt</span>
  <div class="ch0">
    <div class="ax0"><div class="fl0" style="bottom:{yy(FP1000):.0f}%"><span>Margin floor price {rs(FP1000)} · 12%</span></div>
      <div class="cl0 c" style="height:{yy(cost(1000)):.0f}%"><b class="mono">{rs(cost(1000))}</b><span>Cost to serve</span></div>
      <div class="cl0 p" style="height:{yy(SHEET):.0f}%"><b class="mono">{rs(SHEET)}</b><span>Sheet price</span></div>
      <div class="cl0 l" style="height:{yy(LIST):.0f}%"><b class="mono">{rs(LIST)}</b><span>List</span></div>
    </div>
    <div class="ms0">
      <div class="mx0"><span>Margin at {rs(SHEET)}</span><b class="mono rd">{pc(M_SHEET)}</b></div>
      <div class="mx0"><span>Floor</span><b class="mono">12.0%</b></div>
      <div class="mx0 bd"><span>Below floor on this order</span><b class="mono rd">{rs((FP1000 - SHEET) * 1000)}</b></div>
    </div>
  </div>
</div>
""",
    css=SHARED + """
.ps0{position:absolute;left:0;top:0;bottom:0;width:470px;padding:20px;display:flex;flex-direction:column;gap:12px}
.br0{flex:1;display:grid;grid-template-columns:1fr auto auto;gap:14px;align-items:center;padding:0 16px;border:1px solid var(--line);border-radius:14px}
.br0 span{font-size:17px;font-weight:700;color:var(--ink)}.br0 em{font-style:normal;font-size:14px;font-weight:700;color:var(--mute)}.br0 b{font-size:20px;color:var(--ink)}
.br0.hl{background:var(--p50);border-color:var(--p300)}.br0.hl em{color:var(--p700)}
.nt0{display:flex;align-items:center;gap:8px;font-size:14px;color:var(--mute);font-style:italic}
.rl0{position:absolute;left:494px;right:0;top:0;bottom:0;padding:20px 24px;display:flex;flex-direction:column;gap:12px}
.ch0{flex:1;display:flex;gap:30px}
.ax0{position:relative;flex:1;display:flex;align-items:flex-end;gap:26px;padding:0 20px;border-bottom:2px solid var(--line)}
.cl0{flex:1;border-radius:12px 12px 0 0;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:12px;gap:2px}
.cl0 b{font-size:21px}.cl0 span{font-size:14px;font-weight:600}
.cl0.c{background:#e6e8f0}.cl0.c b,.cl0.c span{color:#4b5470}
.cl0.p{background:var(--red-bg);border:2px solid var(--red-line);border-bottom:0}.cl0.p b,.cl0.p span{color:var(--red)}
.cl0.l{background:var(--p100)}.cl0.l b,.cl0.l span{color:var(--p700)}
.fl0{position:absolute;left:0;right:0;border-top:3px dashed var(--green);z-index:2}
.fl0 span{position:absolute;left:8px;top:-30px;font-size:14px;font-weight:700;color:var(--green);background:#fff;padding:2px 8px;border-radius:6px}
.ms0{width:250px;display:flex;flex-direction:column;gap:12px;justify-content:center}
.mx0{border:1px solid var(--line);border-radius:14px;padding:12px 14px}.mx0 span{display:block;font-size:14px;color:var(--mute)}.mx0 b{font-size:28px;color:var(--ink)}.mx0 b.rd{color:var(--red)}
.mx0.bd{background:var(--red-bg);border-color:var(--red-line)}
""",
)

# ---------------------------------------------------------------- 1 the mistake: savings vs discount
COMP = [("Base unit cost", BASE, BASE, "#c3c8d6"), ("Freight and handling", fr(250), fr(1000), "#8fa3d8"), ("Fixed order costs, per unit", F / 250, F / 1000, "#b39bf7")]
SAVE = cost(250) - cost(1000)
DISC = LIST - SHEET
def stack(qi):
    h = ""
    for nm, a, b, c in COMP:
        v = a if qi == 0 else b
        h += f'<div class="sk1" style="flex:{v};background:{c}"><span class="mono">{rs(v)}</span></div>'
    return h
P(
    "volume-saves-some-costs",
    "The mistake most volume discount structures make",
    "Volume cuts some costs, not all of them",
    f"Going from 250 to 1,000 bolts saves {rs(SAVE)} a unit to serve. The price sheet gives away {rs(DISC)}.",
    f"""
<div class="cc1 card">
  <div class="hd1"><span class="tag p">{icon("layers", 15)} Cost to serve per bolt</span><span class="lg1">{"".join(f'<i style="background:{c}"></i>{nm}' for nm, _, _, c in COMP)}</span></div>
  <div class="rw1"><div class="lb1"><b>250-unit order</b><span class="mono">{rs(cost(250))}</span></div><div class="bar1" style="width:{cost(250) / 9 * 100:.1f}%">{stack(0)}</div></div>
  <div class="rw1"><div class="lb1"><b>1,000-unit order</b><span class="mono">{rs(cost(1000))}</span></div><div class="bar1" style="width:{cost(1000) / 9 * 100:.1f}%">{stack(1)}</div></div>
  <div class="ct1">{icon("check", 15)} Base unit cost doesn't move with order size</div>
</div>
<div class="vs1">
  <div class="vc1 card g"><span>Real saving per bolt</span><b class="mono">{rs(SAVE)}</b><em>{SAVE / LIST:.0%} of list</em></div>
  <div class="vc1 card rd"><span>Discount on the sheet</span><b class="mono">{rs(DISC)}</b><em>10% of list</em></div>
  <div class="gp1">{icon("trending-down", 16)} {rs(DISC - SAVE)} a bolt comes out of margin</div>
</div>
""",
    css=SHARED + """
.cc1{position:absolute;left:0;top:0;bottom:0;width:980px;padding:20px 24px;display:flex;flex-direction:column;gap:18px}
.hd1{display:flex;justify-content:space-between;align-items:center}.lg1{display:flex;align-items:center;gap:6px;font-size:13px;color:var(--mute)}.lg1 i{width:12px;height:12px;border-radius:3px;margin-left:10px}
.rw1{flex:1;display:flex;flex-direction:column;justify-content:center;gap:10px}
.lb1{display:flex;justify-content:space-between;width:100%}.lb1 b{font-size:18px;color:var(--ink)}.lb1 span{font-size:18px;color:var(--ink);font-weight:600}
.bar1{display:flex;gap:3px;height:84px}
.sk1{display:flex;align-items:center;justify-content:center;border-radius:8px;min-width:76px}.sk1 span{font-size:15px;font-weight:600;color:#1b1340}
.ct1{display:flex;align-items:center;gap:8px;font-size:15px;color:var(--mute)}
.vs1{position:absolute;left:1004px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.vc1{flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 22px;border-left:5px solid}
.vc1 span{font-size:15px;font-weight:700;color:var(--mute)}.vc1 b{font-size:40px}.vc1 em{font-style:normal;font-size:14px;color:var(--mute)}
.vc1.g{border-left-color:var(--green)}.vc1.g b{color:var(--green)}.vc1.rd{border-left-color:var(--red)}.vc1.rd b{color:var(--red)}
.gp1{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:700;color:var(--red);background:var(--red-bg);border:1px solid var(--red-line);border-radius:12px;padding:12px 14px}
""",
)

# ---------------------------------------------------------------- 2 step 1: margin floor build-up
BU = [("Base unit cost from supplier", BASE, "#c3c8d6", "package"), ("Freight and handling", fr(1000), "#8fa3d8", "truck"), ("Fixed order costs, spread", F / 1000, "#b39bf7", "receipt"), ("Minimum healthy margin · 12%", FP1000 - cost(1000), "#12a27e", "shield-check")]
SC = 9.6
acc = 0
wf = ""
for nm, v, c, ic in BU:
    wf += f'<div class="wc2"><div class="wt2" style="height:{v / SC * 100:.1f}%;bottom:{acc / SC * 100:.1f}%;background:{c}"></div><b class="mono" style="bottom:calc({(acc + v) / SC * 100:.1f}% + 6px)">+{rs(v)}</b><span>{nm}</span></div>'
    acc += v
wf += f'<div class="wc2 tot"><div class="wt2" style="height:{FP1000 / SC * 100:.1f}%;bottom:0;background:var(--p600)"></div><b class="mono" style="bottom:calc({FP1000 / SC * 100:.1f}% + 6px)">{rs(FP1000)}</b><span>Floor price, 1,000+</span></div>'
CATS = [("Fasteners", "12%"), ("Bearings", "15%"), ("Safety and PPE", "18%"), ("Cutting tools", "20%")]
P(
    "margin-floor-build-up",
    "Step 1: Know your true margin floor",
    "Build the floor first. Then set the breaks.",
    "Landed cost, fixed costs that don't shrink with volume, and the margin the business actually needs.",
    f"""
<div class="wf2 card">
  <span class="tag p">{icon("calculator", 15)} Floor price · {SKU} · 1,000-unit order</span>
  <div class="cs2">{wf}</div>
</div>
<div class="ct2 card">
  <span class="tag sl">{icon("folder-tree", 15)} Minimum margin by category</span>
  {"".join(f'<div class="cr2"><span>{n}</span><b class="mono">{m}</b></div>' for n, m in CATS)}
  <div class="nt2">{icon("info", 15)} Set per category, not one number for everything</div>
</div>
""",
    css=SHARED + """
.wf2{position:absolute;left:0;top:0;bottom:0;width:980px;padding:20px 24px;display:flex;flex-direction:column;gap:12px}
.cs2{flex:1;display:flex;gap:22px;border-bottom:2px solid var(--line);margin-bottom:56px}
.wc2{flex:1;position:relative;display:flex;flex-direction:column;justify-content:flex-end}
.wt2{position:absolute;left:0;right:0;border-radius:8px;min-height:6px}
.wc2 b{position:absolute;left:0;right:0;text-align:center;font-size:17px;color:var(--ink);top:auto}
.wc2 span{position:absolute;left:-6px;right:-6px;bottom:-50px;text-align:center;font-size:14px;font-weight:600;color:var(--mute);line-height:1.25}
.wc2.tot span{color:var(--p700)}.wc2.tot b{color:var(--p700);font-size:20px}
.ct2{position:absolute;left:1004px;right:0;top:0;bottom:0;padding:20px;display:flex;flex-direction:column;gap:8px}
.cr2{flex:1;display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--line);font-size:17px;color:var(--ink);font-weight:600}.cr2 b{font-size:20px;color:var(--green)}
.nt2{display:flex;align-items:center;gap:8px;font-size:14px;color:var(--mute);background:var(--p50);border-radius:10px;padding:10px 12px}
""",
    foot="Illustrative costs",
)

# ---------------------------------------------------------------- 3 step 2: two cost profiles, supportable discount by quantity
QS = [250, 500, 1000, 2000]
A = [1 - floor_price(q) / LIST for q in QS]
assert [round(a * 100, 1) for a in A] == [1.7, 6.2, 8.5, 9.4]
B = [0.015, 0.022, 0.027, 0.030]
SH = [0.05, 0.05, 0.10, 0.10]
CW, CH = 900, 420
x3 = lambda i: 70 + i * (CW - 140) / 3  # noqa: E731
y3 = lambda v: 20 + (0.12 - v) / 0.12 * (CH - 70)  # noqa: E731
g = ""
for v in [0, 0.04, 0.08, 0.12]:
    g += f'<line x1="50" x2="{CW - 20}" y1="{y3(v):.0f}" y2="{y3(v):.0f}" stroke="#efedf8"/><text x="40" y="{y3(v) + 5:.0f}" text-anchor="end" font-size="13" fill="#9a97b5" {SVGF}>{v:.0%}</text>'
g += f'<polyline points="{" ".join(f"{x3(i):.0f},{y3(v):.0f}" for i, v in enumerate(SH))}" fill="none" stroke="#e5484d" stroke-width="3" stroke-dasharray="8 6"/>'
for ser, col in [(A, "#8662f2"), (B, "#12a27e")]:
    g += f'<polyline points="{" ".join(f"{x3(i):.0f},{y3(v):.0f}" for i, v in enumerate(ser))}" fill="none" stroke="{col}" stroke-width="4" stroke-linejoin="round"/>'
    for i, v in enumerate(ser):
        g += f'<circle cx="{x3(i):.0f}" cy="{y3(v):.0f}" r="6" fill="{col}" stroke="#fff" stroke-width="3"/><text x="{x3(i):.0f}" y="{y3(v) + (-14 if (col == "#8662f2" and i == 0) else 26):.0f}" text-anchor="middle" font-size="14" font-weight="600" fill="{col}" {MONOF}>{v * 100:.1f}%</text>'
for i, q in enumerate(QS):
    g += f'<text x="{x3(i):.0f}" y="{CH - 18}" text-anchor="middle" font-size="14" font-weight="600" fill="#9a97b5" {SVGF}>{q:,} units</text>'
P(
    "supportable-discount-by-sku",
    "Step 2: Model what volume actually saves you",
    "Each SKU supports its own discount curve",
    "The deepest discount that still clears a 12% floor, by order size. One curve for every SKU fits neither.",
    f"""
<div class="cv3 card">
  <div class="hd3"><span class="tag p">{icon("chart-line", 15)} Deepest discount that clears the floor</span>
  <span class="lg3"><i style="background:#8662f2"></i>{SKU} <i style="background:#12a27e"></i>Stainless M8 bolt <i class="d"></i>One curve for all SKUs</span></div>
  <svg width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}">{g}</svg>
</div>
<div class="pf3">
  <div class="pc3 card"><div class="ic p">{icon("receipt", 22)}</div><div><b>High fixed per-order costs</b><span>Processing and handling spread over more units, so bigger orders can earn a deeper discount</span></div></div>
  <div class="pc3 card"><div class="ic g">{icon("ruler", 22)}</div><div><b>Mostly per-unit costs</b><span>Cost barely changes with order size, so there's little saving to pass on</span></div></div>
</div>
""",
    css=SHARED + """
.cv3{position:absolute;left:0;top:0;bottom:0;width:960px;padding:18px 24px;display:flex;flex-direction:column;gap:6px}
.hd3{display:flex;justify-content:space-between;align-items:center}
.lg3{display:flex;align-items:center;gap:6px;font-size:13px;color:var(--mute)}.lg3 i{width:16px;height:4px;border-radius:2px;margin-left:10px}.lg3 i.d{background:repeating-linear-gradient(90deg,#e5484d 0 5px,transparent 5px 8px)}
.cv3 svg{margin-top:auto}
.pf3{position:absolute;left:984px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.pc3{flex:1;display:flex;flex-direction:column;justify-content:center;gap:14px;padding:0 22px}
.pc3 b{display:block;font-size:19px;color:var(--ink);margin-bottom:6px}.pc3 span{font-size:15px;color:var(--mute);line-height:1.4}
""",
    foot="Illustrative costs, 12% floor",
)

# ---------------------------------------------------------------- 4 step 3: break points vs real order sizes
HB = [("<100", 8), ("100–249", 46), ("250–499", 58), ("500–749", 22), ("750–999", 14), ("1,000–1,499", 31), ("1,500–2,499", 12), ("2,500+", 5)]
NT = sum(c for _, c in HB)
assert NT == 196
q100 = NT - 8
q500 = sum(c for _, c in HB[3:])
q1000 = sum(c for _, c in HB[5:])
q2500 = 5
hist = "".join(f'<div class="hb4"><b class="mono">{c}</b><div style="height:{c / 60 * 100:.0f}%"></div><span>{k}</span></div>' for k, c in HB)
P(
    "breaks-around-real-orders",
    "Step 3: Set break points around real order-size patterns",
    "Put the breaks where orders actually cluster",
    "A year of orders for one bolt: one break everyone gets, one nobody reaches, and two that do real work.",
    f"""
<div class="hs4 card">
  <span class="tag p">{icon("chart-column", 15)} {NT} orders in 12 months, by size</span>
  <div class="gr4">{hist}
    <div class="mk4 bad" style="left:12.5%"><em>{icon("x", 12)} Break at 100</em></div>
    <div class="mk4 ok" style="left:37.5%"><em>{icon("check", 12)} 500</em></div>
    <div class="mk4 ok" style="left:62.5%"><em>{icon("check", 12)} 1,000</em></div>
    <div class="mk4 bad" style="left:87.5%"><em>{icon("x", 12)} 2,500</em></div>
  </div>
</div>
<div class="bs4">
  <div class="bk4 card rd"><b class="mono">{q100 / NT:.0%}</b><div><strong>Break at 100</strong><span>Almost everyone qualifies. Just a lower base price.</span></div></div>
  <div class="bk4 card rd"><b class="mono">{q2500 / NT:.0%}</b><div><strong>Break at 2,500</strong><span>Almost nobody reaches it. Decorative.</span></div></div>
  <div class="bk4 card g"><b class="mono">{q500 / NT:.0%} · {q1000 / NT:.0%}</b><div><strong>Breaks at 500 and 1,000</strong><span>Reward the larger clusters customers already order in</span></div></div>
</div>
""",
    css=SHARED + """
.hs4{position:absolute;left:0;top:0;bottom:0;width:960px;padding:20px 24px;display:flex;flex-direction:column;gap:12px}
.gr4{position:relative;flex:1;display:flex;gap:10px;padding-top:34px}
.hb4{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px}
.hb4 div{width:100%;background:var(--p300);border-radius:8px 8px 0 0}.hb4 b{font-size:16px;color:var(--ink)}
.hb4 span{font-size:13px;font-weight:700;color:var(--mute);border-top:2px solid var(--line);width:100%;text-align:center;padding-top:8px;white-space:nowrap}
.mk4{position:absolute;top:0;bottom:30px;border-left:3px dashed}
.mk4 em{position:absolute;top:0;left:50%;transform:translateX(-50%);font-style:normal;white-space:nowrap;display:flex;align-items:center;gap:4px;font-size:13px;font-weight:700;padding:2px 8px;border-radius:999px;background:#fff}
.mk4.bad{border-color:var(--red)}.mk4.bad em{color:var(--red);border:1px solid var(--red-line)}
.mk4.ok{border-color:var(--green)}.mk4.ok em{color:var(--green);border:1px solid var(--green-line)}
.bs4{position:absolute;left:984px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.bk4{flex:1;display:flex;flex-direction:column;justify-content:center;gap:6px;padding:0 20px;border-left:5px solid}
.bk4 > b{font-size:30px}.bk4 strong{display:block;font-size:16px;color:var(--ink)}.bk4 span{font-size:14px;color:var(--mute)}
.bk4.rd{border-left-color:var(--red)}.bk4.rd > b{color:var(--red)}.bk4.g{border-left-color:var(--green)}.bk4.g > b{color:var(--green)}
""",
    foot="Illustrative order history · share of orders that qualify",
)

# ---------------------------------------------------------------- 5 step 4: tier x volume rule
VOLD, TIERD = 0.06, 0.04
STK = round(LIST * (1 - VOLD) * (1 - TIERD), 2)
BET = round(LIST * (1 - max(VOLD, TIERD)), 2)
CEIL = FP1000
assert STK == 9.02 and BET == 9.40
RULES = [
    ("Stack both", f"6% volume, then 4% tier", STK, "rd", "Below the floor", [("List", rs(LIST)), ("Volume −6%", rs(9.40)), ("Tier −4%", rs(STK))]),
    ("Better of the two", "Only the 6% volume break applies", BET, "g", "Clears the floor", [("List", rs(LIST)), ("Volume −6%", rs(9.40)), ("Tier −4%", "not applied")]),
    ("Combined ceiling", "Stack, but never past 8.5% in total", CEIL, "g", "Stops at the floor", [("List", rs(LIST)), ("Both stacked", rs(STK)), ("Capped at −8.5%", rs(CEIL))]),
]
rc = ""
for nm, ds, p, c, verdict, steps in RULES:
    m = (p - cost(1000)) / p
    rc += f'''<div class="rc5 card {c}"><span class="tag {"rd" if c == "rd" else "g"}">{nm}</span><span class="ds5">{ds}</span>
<div class="sp5">{"".join(f'<div><span>{a}</span><b class="mono">{b}</b></div>' for a, b in steps)}</div>
<b class="mono">{rs(p)}</b><div class="mt5"><div style="width:{max(m, 0) / 0.2 * 100:.0f}%"></div><i style="left:{FLOOR / 0.2 * 100:.0f}%"></i></div>
<div class="vr5"><span class="mono">{pc(m)} margin</span><em class="chip {c}">{icon("check" if c == "g" else "x", 13)} {verdict}</em></div></div>'''
P(
    "tier-and-volume-rule",
    "Step 4: Decide how volume breaks interact with customer tiers",
    "Write the stacking rule down before a rep improvises it",
    f"A Preferred-tier customer (4% off) orders 1,000 bolts (6% break). Three rules, three prices against a {rs(FP1000)} floor.",
    f"""
<div class="rs5">{rc}</div>
""",
    css=SHARED + """
.rs5{position:absolute;inset:0;display:flex;gap:18px}
.rc5{flex:1;display:flex;flex-direction:column;gap:12px;padding:24px;border-top:5px solid}
.rc5.rd{border-top-color:var(--red)}.rc5.g{border-top-color:var(--green)}
.ds5{font-size:16px;color:var(--mute)}.sp5{display:flex;flex-direction:column;gap:0;border:1px solid var(--line);border-radius:12px;padding:4px 14px}.sp5 div{display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px dashed var(--line);font-size:15px;color:var(--body)}.sp5 div:last-child{border-bottom:0}.sp5 b{font-size:15px;color:var(--ink)}
.rc5 > b{font-size:48px;color:var(--ink);margin-top:auto}.rc5.rd > b{color:var(--red)}
.mt5{position:relative;height:14px;border-radius:7px;background:#f1f2f6}.mt5 div{height:100%;border-radius:7px;background:var(--green)}.rc5.rd .mt5 div{background:var(--red)}
.mt5 i{position:absolute;top:-6px;bottom:-6px;border-left:3px solid var(--ink)}
.vr5{display:flex;justify-content:space-between;align-items:center}.vr5 span{font-size:15px;color:var(--mute)}.vr5 .chip{font-style:normal;font-size:13px;padding:3px 10px}
""",
    foot=f"Illustrative example · floor marker at 12% margin",
)

# ---------------------------------------------------------------- 6 step 5: negotiation guardrail
ASK = 8.80
EXC = [("250–999 · 5%", 3, 1), ("1,000+ · 6%", 14, 11), ("2,000+ · 7%", 2, 0)]
P(
    "negotiation-guardrail",
    "Step 5: Build in negotiation guardrails",
    "Below the floor, the quote waits for approval",
    "A buyer pushes for 12% off. The rep can't grant it on the spot, and the request is counted.",
    f"""
<div class="ng6 win">
  <div class="wb"><i></i><i></i><i></i><span>Quote Q-2291 · 1,000 × {SKU}</span></div>
  <div class="bd6">
    <div class="bb6"><span>Buyer</span>“We'll commit to 1,000 if you can do 12% off.”</div>
    <div class="rw6"><span>Requested price</span><b class="mono rd">{rs(ASK)}</b></div>
    <div class="rw6"><span>Sheet price at 1,000+ · 6%</span><b class="mono">{rs(BET)}</b></div>
    <div class="rw6"><span>Floor price at 1,000</span><b class="mono">{rs(FP1000)}</b></div>
    <div class="al6">{icon("shield-alert", 18)}<div><b>Below the margin floor by {rs(FP1000 - ASK)} a bolt</b><span>Sent to the sales manager for approval before it reaches the buyer</span></div></div>
  </div>
</div>
<div class="ex6 card">
  <span class="tag sl">{icon("list-checks", 15)} Exception requests · last quarter</span>
  {"".join(f'<div class="er6 {"hot" if g >= 10 else ""}"><span>{k}</span><div class="eb6"><div class="rq6" style="width:{r / 15 * 100:.0f}%"></div><div class="gt6" style="width:{g / 15 * 100:.0f}%"></div></div><b class="mono">{g} of {r}</b></div>' for k, r, g in EXC)}
  <div class="lg6"><i class="a"></i>Requested <i class="b"></i>Granted</div>
  <div class="ht6">{icon("repeat", 15)} 11 of 14 granted at 1,000+: revisit the break, not the process</div>
</div>
""",
    css=SHARED + """
.ng6{position:absolute;left:0;top:0;bottom:0;width:760px;display:flex;flex-direction:column}
.bd6{flex:1;padding:18px 24px;display:flex;flex-direction:column;gap:14px}
.bb6{background:#f6f7fa;border-radius:14px 14px 14px 4px;padding:14px 16px;font-size:18px;color:var(--ink)}.bb6 span{display:block;font-size:13px;font-weight:700;color:var(--mute);margin-bottom:4px}
.rw6{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--line);padding-bottom:10px}.rw6 span{font-size:16px;color:var(--mute)}.rw6 b{font-size:24px;color:var(--ink)}.rw6 b.rd{color:var(--red)}
.al6{margin-top:auto;display:flex;gap:12px;align-items:flex-start;background:var(--amber-bg);border:1px solid #f3dc9b;border-radius:14px;padding:14px 16px;color:var(--amber)}
.al6 b{display:block;font-size:17px;color:var(--amber)}.al6 span{font-size:14px;color:var(--body)}
.ex6{position:absolute;left:784px;right:0;top:0;bottom:0;padding:20px;display:flex;flex-direction:column;gap:12px}
.er6{flex:1;display:grid;grid-template-columns:150px 1fr 90px;gap:14px;align-items:center;border-top:1px solid var(--line)}
.er6 span{font-size:15px;font-weight:700;color:var(--ink)}.er6 b{font-size:16px;color:var(--mute);text-align:right;white-space:nowrap}
.eb6{position:relative;height:30px}.rq6,.gt6{position:absolute;left:0;top:0;bottom:0;border-radius:8px}.rq6{background:#e6e8f0}.gt6{background:var(--p400)}
.er6.hot .gt6{background:var(--red)}.er6.hot b{color:var(--red)}
.lg6{display:flex;align-items:center;gap:6px;font-size:13px;color:var(--mute)}.lg6 i{width:12px;height:12px;border-radius:3px;margin-left:8px}.lg6 i.a{background:#e6e8f0}.lg6 i.b{background:var(--p400)}
.ht6{display:flex;align-items:center;gap:8px;font-size:14px;font-weight:700;color:var(--red);background:var(--red-bg);border:1px solid var(--red-line);border-radius:12px;padding:10px 12px}
""",
)

# ---------------------------------------------------------------- 7 step 6: review against cost data
YRS = [("Year 1", 8.05), ("Year 2", 8.30), ("Year 3", 8.55)]
PRICE = BET
yc = ""
for y, c in YRS:
    fp = c / (1 - FLOOR)
    m = (PRICE - c) / PRICE
    ok = PRICE >= fp
    yc += f'''<div class="yc7"><div class="pl7"><div class="cb7" style="height:{(c - 7) / 3 * 100:.0f}%"><span class="mono">{rs(c)}</span></div><div class="fp7" style="bottom:{(fp - 7) / 3 * 100:.0f}%"><span class="mono">floor {rs(fp)}</span></div></div>
<div class="yl7"><b>{y}</b><em class="chip {"g" if ok else "rd"}">{pc(m)} margin</em></div></div>'''
P(
    "review-against-cost-data",
    "Step 6: Revisit the structure against real cost data",
    "A break set once slips under the floor",
    f"The 1,000+ price stays at {rs(PRICE)} while freight and supplier prices rise. By year 3 it no longer clears 12%.",
    f"""
<div class="yr7 card">
  <div class="hd7"><span class="tag p">{icon("calendar-range", 15)} {SKU} · 1,000+ break</span><span class="lg7"><i class="c"></i>Cost to serve <i class="f"></i>Floor price <i class="p"></i>Break price {rs(PRICE)}</span></div>
  <div class="cs7">{yc}<div class="pr7" style="bottom:calc(58px + (100% - 58px) * {(PRICE - 7) / 3:.3f})"><span class="mono">{rs(PRICE)}</span></div></div>
</div>
<div class="rv7 card">
  <span class="tag sl">{icon("clipboard-check", 15)} Annual review, at minimum</span>
  <div class="it7"><i>{icon("truck", 18)}</i><div><b>Freight rates</b><span>Per-unit freight at each break</span></div></div>
  <div class="it7"><i>{icon("factory", 18)}</i><div><b>Supplier pricing</b><span>Base cost per category</span></div></div>
  <div class="it7"><i>{icon("package-check", 18)}</i><div><b>Fulfilment cost</b><span>Picking, packing, handling</span></div></div>
  <div class="it7"><i>{icon("sliders-horizontal", 18)}</i><div><b>Breaks and depths</b><span>Reset any that cross the floor</span></div></div>
</div>
""",
    css=SHARED + """
.yr7{position:absolute;left:0;top:0;bottom:0;width:960px;padding:20px 24px;display:flex;flex-direction:column;gap:12px}
.hd7{display:flex;justify-content:space-between;align-items:center}
.lg7{display:flex;align-items:center;gap:6px;font-size:13px;color:var(--mute)}.lg7 i{width:14px;height:4px;margin-left:10px;border-radius:2px}.lg7 i.c{background:#c3c8d6;height:12px;border-radius:3px}.lg7 i.f{background:repeating-linear-gradient(90deg,#12a27e 0 5px,transparent 5px 8px)}.lg7 i.p{background:#8662f2}
.cs7{position:relative;flex:1;display:flex;gap:60px;padding:0 60px}
.yc7{flex:1;display:flex;flex-direction:column;gap:10px}
.pl7{position:relative;flex:1;border-bottom:2px solid var(--line)}
.cb7{position:absolute;left:20%;right:20%;bottom:0;background:#e3e6ee;border-radius:10px 10px 0 0;display:flex;justify-content:center;padding-top:10px}.cb7 span{font-size:17px;font-weight:600;color:#4b5470}
.fp7{position:absolute;left:0;right:0;border-top:3px dashed var(--green)}.fp7 span{position:absolute;right:0;top:-26px;font-size:14px;font-weight:700;color:var(--green)}
.yl7{height:48px;display:flex;flex-direction:column;align-items:center;gap:4px}.yl7 b{font-size:16px;color:var(--ink)}.yl7 .chip{font-style:normal;font-size:13px;padding:2px 10px}
.pr7{position:absolute;left:20px;right:20px;border-top:4px solid var(--p600)}.pr7 span{position:absolute;left:0;top:-28px;font-size:15px;font-weight:700;color:var(--p700);background:#fff;padding:0 6px}
.rv7{position:absolute;left:984px;right:0;top:0;bottom:0;padding:20px;display:flex;flex-direction:column;gap:12px}
.it7{flex:1;display:flex;align-items:center;gap:14px;border-top:1px solid var(--line)}
.it7 i{width:40px;height:40px;border-radius:11px;background:var(--p100);color:var(--p700);display:flex;align-items:center;justify-content:center;flex:none}
.it7 b{display:block;font-size:17px;color:var(--ink)}.it7 span{font-size:14px;color:var(--mute)}
""",
    foot="Illustrative cost trend",
)

# ---------------------------------------------------------------- 8 paper vs what gets quoted
QD = [6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6.5, 7, 7, 7, 7.5, 8, 8, 8, 8, 9, 9, 10, 10, 10, 11, 12, 12, 13, 14]
VERBAL = {23, 27, 29}
FLOORD = 1 - FP1000 / LIST
below = sum(1 for d in QD if d / 100 > FLOORD)
assert below == 10
dots = ""
cnt = {}
for i, d in enumerate(QD):
    k = cnt.get(d, 0)
    cnt[d] = k + 1
    dots += f'<i class="{"bl" if d / 100 > FLOORD else ""} {"vb" if i in VERBAL else ""}" style="left:{(d - 5) / 10 * 100:.1f}%;bottom:{k * 30}px"></i>'
P(
    "paper-vs-quoted",
    "Where this breaks down without a system behind it",
    "The sheet says 6%. The quotes say something else.",
    "Thirty 1,000+ orders in a quarter. The structure on paper and what reps actually gave away have drifted apart.",
    f"""
<div class="dp8 card">
  <div class="hd8"><span class="tag p">{icon("scatter-chart", 15)} Discount actually quoted · 1,000+ orders</span><span class="lg8"><i></i>Within floor <i class="bl"></i>Below floor <i class="vb"></i>Agreed verbally, not recorded</span></div>
  <div class="pl8">{dots}
    <div class="sh8" style="left:{(6 - 5) / 10 * 100:.1f}%"><span>Price sheet 6%</span></div>
    <div class="fl8" style="left:{(FLOORD * 100 - 5) / 10 * 100:.1f}%"><span>Floor 8.5%</span></div>
  </div>
  <div class="ax8">{"".join(f'<span style="left:{(v - 5) / 10 * 100:.1f}%">{v}%</span>' for v in range(5, 16))}</div>
</div>
<div class="sm8">
  <div class="sc8 card"><b class="mono">{below} of {len(QD)}</b><span>quoted below the margin floor</span></div>
  <div class="sc8 card"><b class="mono">{len(VERBAL)}</b><span>exceptions agreed by phone, never recorded</span></div>
  <div class="sc8 card"><b class="mono">0</b><span>reps who could see the floor while quoting</span></div>
</div>
""",
    css=SHARED + """
.dp8{position:absolute;left:0;top:0;bottom:0;width:980px;padding:20px 30px;display:flex;flex-direction:column;gap:10px}
.hd8{display:flex;justify-content:space-between;align-items:center}
.lg8{display:flex;align-items:center;gap:6px;font-size:13px;color:var(--mute)}.lg8 i{width:12px;height:12px;border-radius:50%;background:var(--p400);margin-left:10px}.lg8 i.bl{background:var(--red)}.lg8 i.vb{background:#fff;border:2px dashed var(--red)}
.pl8{position:relative;flex:1;border-bottom:2px solid var(--line);margin:0 10px}
.pl8 > i{position:absolute;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:var(--p400);border:2px solid #fff}
.pl8 > i.bl{background:var(--red)}.pl8 > i.vb{background:#fff;border:2px dashed var(--red)}
.sh8,.fl8{position:absolute;top:0;bottom:0;border-left:3px dashed}.sh8{border-color:var(--p600)}.fl8{border-color:var(--green)}
.sh8 span,.fl8 span{position:absolute;top:0;left:8px;font-size:14px;font-weight:700;white-space:nowrap;background:#fff;padding:0 4px}.sh8 span{color:var(--p700)}.fl8 span{color:var(--green)}
.ax8{position:relative;height:20px;margin:0 10px}.ax8 span{position:absolute;transform:translateX(-50%);font-size:13px;font-weight:700;color:var(--faint)}
.sm8{position:absolute;left:1004px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.sc8{flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 22px;border-left:5px solid var(--red)}
.sc8 b{font-size:36px;color:var(--red)}.sc8 span{font-size:15px;color:var(--mute)}
""",
    foot="Illustrative quarter",
)

# ---------------------------------------------------------------- 9 Nova Core
P(
    "nova-core-floor-on-every-line",
    "How Nova Core handles this",
    "The floor follows every quote line",
    "Volume break, customer tier or negotiated exception: each line is checked, and anything below the floor is routed first.",
    f"""
<div class="qw9 win">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · AI Quote Engine · Q-2291</span></div>
  <div class="bd9">
    <div class="ln9"><b>1,000 × {SKU}</b><span class="mono">list {rs(LIST)}</span></div>
    <div class="rw9"><span>{icon("layers", 15)} Volume break · 1,000+</span><b class="mono">−6%</b></div>
    <div class="rw9"><span>{icon("users", 15)} Tier · Preferred</span><b class="mono">better-of rule</b></div>
    <div class="rw9"><span>{icon("handshake", 15)} Negotiated request</span><b class="mono rd">{rs(ASK)}</b></div>
    <div class="fm9"><div class="tr9"><div class="cur9" style="left:{(ASK - 8) / 2 * 100:.0f}%"></div><div class="flr9" style="left:{(FP1000 - 8) / 2 * 100:.0f}%"><span>floor {rs(FP1000)}</span></div><div class="ok9" style="left:{(BET - 8) / 2 * 100:.0f}%"><span>{rs(BET)}</span></div></div></div>
    <div class="ap9">{icon("user-check", 18)}<div><b>Approval request · Sales manager</b><span>12% off at 1,000 units · {rs(FP1000 - ASK)} a bolt below the floor</span></div></div>
    <div class="st9"><em class="chip a">{icon("clock", 13)} Routed for approval</em><em class="chip sl">Not sent to buyer yet</em></div>
  </div>
</div>
<div class="ds9 win">
  <div class="wb"><i></i><i></i><i></i><span>Digital Sales Room · Kaveri Engineering</span></div>
  <div class="bd9">
    <div class="msg9 by"><span>Buyer</span>Can you do {rs(ASK)} on the 1,000?</div>
    <div class="msg9 me"><span>You</span>Best I can confirm today is {rs(BET)}. I've asked my manager about more.</div>
    <div class="qc9"><div class="ic p">{icon("file-text", 20)}</div><div><b>Quote Q-2291 shared</b><span class="mono">1,000 × {rs(BET)} = {rs(BET * 1000)}</span></div></div>
    <div class="msg9 by"><span>Buyer</span>OK, hold {rs(BET)} while you check.</div>
    <div class="pos9">{icon("gauge", 16)} Deal position: <b class="mono">{pc((BET - cost(1000)) / BET)}</b> margin at {rs(BET)}, floor 12%</div>
  </div>
</div>
""",
    css=SHARED + """
.qw9{position:absolute;left:0;top:0;bottom:0;width:780px;display:flex;flex-direction:column}
.ds9{position:absolute;left:804px;right:0;top:0;bottom:0;display:flex;flex-direction:column}
.bd9{flex:1;padding:16px 22px;display:flex;flex-direction:column;gap:12px}
.ln9{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid var(--ink);padding-bottom:10px}.ln9 b{font-size:19px;color:var(--ink)}.ln9 span{font-size:15px;color:var(--mute)}
.rw9{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--line);padding-bottom:8px}
.rw9 span{display:flex;align-items:center;gap:8px;font-size:16px;color:var(--body)}.rw9 b{font-size:16px;color:var(--p700)}.rw9 b.rd{color:var(--red)}
.fm9{padding:30px 10px 6px}.tr9{position:relative;height:12px;border-radius:6px;background:linear-gradient(90deg,var(--red-bg),#fde3e4 57%,var(--green-bg) 57%)}
.cur9{position:absolute;top:-6px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:var(--red);border:3px solid #fff}
.ok9{position:absolute;top:-6px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:var(--green);border:3px solid #fff}.ok9 span{position:absolute;top:26px;left:50%;transform:translateX(-50%);font-size:13px;font-weight:700;color:var(--green)}
.flr9{position:absolute;top:-14px;bottom:-14px;border-left:3px solid var(--ink)}.flr9 span{position:absolute;top:-22px;left:-40px;font-size:13px;font-weight:700;color:var(--ink);white-space:nowrap}
.ap9{margin-top:auto;display:flex;gap:12px;align-items:flex-start;border:1px solid var(--line);border-radius:12px;padding:12px 14px;color:var(--amber)}.ap9 b{display:block;font-size:16px;color:var(--ink)}.ap9 span{font-size:14px;color:var(--mute)}
.st9{display:flex;gap:8px}.st9 .chip{font-style:normal;font-size:14px;padding:4px 12px}
.msg9{max-width:85%;padding:12px 14px;font-size:16px;color:var(--ink);line-height:1.4}.msg9 span{display:block;font-size:12px;font-weight:700;color:var(--mute);margin-bottom:2px}
.msg9.by{background:#f6f7fa;border-radius:14px 14px 14px 4px}.msg9.me{align-self:flex-end;background:var(--p100);border-radius:14px 14px 4px 14px}
.qc9{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:12px;padding:10px 14px}.qc9 .ic{width:40px;height:40px;border-radius:11px}.qc9 b{display:block;font-size:16px;color:var(--ink)}.qc9 span{font-size:14px;color:var(--mute)}
.pos9{margin-top:auto;display:flex;align-items:center;gap:8px;font-size:15px;color:var(--body);background:var(--green-bg);border:1px solid var(--green-line);border-radius:12px;padding:12px 14px}.pos9 b{color:var(--green)}
""",
)
