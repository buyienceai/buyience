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

SKU = "M8 × 40 hex bolt, zinc"
CUST = "Sharma Engineering"
COST = 4.70
FLOOR = 0.12
RIGHT = 5.60  # current Tier 2 price
FP = round(COST / (1 - FLOOR), 2)
assert FP == 5.34


def rs(v):
    return f"₹{v:,.2f}"


def mg(p, c=COST):
    return (p - c) / p


# ---------------------------------------------------------------- 0 hero: margin waterfall
WF = [("Margin the price list intends", 22.0, "base"), ("Stale list prices", -1.6, "leak"), ("Inconsistent discounting", -1.3, "leak"), ("Deals below the floor", -1.1, "leak"), ("Margin actually earned", 18.0, "end")]
assert round(22.0 - 1.6 - 1.3 - 1.1, 1) == 18.0
SC = 24
cols = ""
lvl = 0
for nm, v, k in WF:
    if k == "base":
        top, h = v, v
        lvl = v
    elif k == "leak":
        top, h = lvl, -v
        lvl += v
    else:
        top, h = v, v
    cols += f'''<div class="wc0 {k}"><div class="bx0" style="bottom:{(top - h) / SC * 100:.2f}%;height:{h / SC * 100:.2f}%"></div>
<b class="mono" style="bottom:calc({top / SC * 100:.2f}% + 8px)">{f"{v:+.1f} pts" if k == "leak" else f"{v:.1f}%"}</b><span>{nm}</span></div>'''
P(
    "margin-leaks-quote-by-quote",
    "How fastener distributors can stop losing margin on manual quotes",
    "Manual quoting doesn't fail loudly. It leaks.",
    "No single quote looks wrong. Over a quarter, small gaps between the price list and what was quoted add up.",
    f"""
<div class="wf0 card">
  <span class="tag p">{icon("droplets", 15)} Gross margin on quoted orders · one quarter</span>
  <div class="cs0">{cols}</div>
</div>
<div class="sd0 card">
  <div class="ic rd">{icon("timer", 22)}</div>
  <b>And the quotes that never land</b>
  <span>20–30 minutes per line item by hand. Deals go to whoever answered first.</span>
  <div class="ql0">{"".join(f'<i class="{c}"></i>' for c in ["w", "l", "w", "l", "l", "w", "l", "w", "l", "l", "w", "w", "l", "l", "w"])}</div>
  <em class="lg0"><i class="w"></i>Won <i class="l"></i>Lost to a faster quote</em>
</div>
""",
    css=SHARED + """
.wf0{position:absolute;left:0;top:0;bottom:0;width:1000px;padding:20px 24px;display:flex;flex-direction:column;gap:12px}
.cs0{flex:1;display:flex;gap:26px;border-bottom:2px solid var(--line);margin:30px 0 50px}
.wc0{flex:1;position:relative}
.bx0{position:absolute;left:0;right:0;border-radius:10px}
.wc0.base .bx0{background:var(--p300)}.wc0.leak .bx0{background:repeating-linear-gradient(135deg,#fde3e4 0 8px,#f8c9cb 8px 16px);border:1px solid var(--red-line)}.wc0.end .bx0{background:var(--p600)}
.wc0 b{position:absolute;left:0;right:0;text-align:center;font-size:20px;color:var(--ink)}.wc0.leak b{color:var(--red)}.wc0.end b{color:var(--p700)}
.wc0 span{position:absolute;left:-8px;right:-8px;bottom:-46px;text-align:center;font-size:14px;font-weight:600;color:var(--mute);line-height:1.25}
.sd0{position:absolute;left:1024px;right:0;top:0;bottom:0;padding:22px;display:flex;flex-direction:column;gap:12px}
.sd0 b{font-size:20px;color:var(--ink)}.sd0 > span{font-size:15px;color:var(--mute);line-height:1.4}
.ql0{flex:1;margin-top:8px;display:grid;grid-template-columns:repeat(5,1fr);grid-auto-rows:1fr;gap:10px}.ql0 i{border-radius:10px}.ql0 i.w{background:var(--green-bg);border:1px solid var(--green-line)}.ql0 i.l{background:var(--red-bg);border:1px dashed var(--red)}
.lg0{display:flex;align-items:center;gap:6px;font-style:normal;font-size:13px;color:var(--mute)}.lg0 i{width:12px;height:12px;border-radius:3px;margin-left:6px}.lg0 i.w{background:var(--green-bg);border:1px solid var(--green-line)}.lg0 i.l{background:var(--red-bg);border:1px dashed var(--red)}
""",
    foot="Illustrative quarter",
)

# ---------------------------------------------------------------- 1 two reps, two prices
REPS = [
    ("Arjun", "Q2_price_sheet.xlsx", 5.40, "Price sheet from last quarter", "a", [("Sheet updated", "3 Apr"), ("Cost on the sheet", rs(4.55)), ("Cost today", rs(COST))]),
    ("Meera", "“What feels fair”", 5.05, "Discounted to close", "rd", [("Started from", rs(RIGHT)), ("Discount given", "10%"), ("Approval", "none recorded")]),
]
rc = ""
for nm, src, p, why, c, kv in REPS:
    m = mg(p)
    rc += f'''<div class="rp1 card"><div class="hd1"><div class="av1">{nm[0]}</div><div><b>{nm}</b><span>{icon("file-spreadsheet", 13)} {src}</span></div></div>
<div class="kx1">{"".join(f'<div><span>{a}</span><b>{b}</b></div>' for a, b in kv)}</div>
<div class="pr1"><b class="mono">{rs(p)}</b><em class="chip {c}">{why}</em></div>
<div class="mb1"><div class="mf1 {c}" style="width:{m / 0.2 * 100:.0f}%"></div><i style="left:{FLOOR / 0.2 * 100:.0f}%"></i></div>
<div class="mv1"><span class="mono">{m:.1%} margin</span><span>{"Above the floor, below current price" if p >= FP else "Below the 12% floor"}</span></div></div>'''
P(
    "two-reps-two-prices",
    "Where the margin actually leaks",
    "Same customer, same bolt, same month, two prices",
    f"Neither rep can see the current price or the floor. One quotes from an old sheet, the other from instinct.",
    f"""
<div class="sr1 card">
  <span class="tag p">{icon("tag", 15)} Current Tier 2 price</span>
  <b class="mono">{rs(RIGHT)}</b>
  <div class="kv1"><span>Customer</span><b>{CUST}</b></div>
  <div class="kv1"><span>Part</span><b>{SKU}</b></div>
  <div class="kv1"><span>Cost today</span><b class="mono">{rs(COST)}</b></div>
  <div class="kv1"><span>Floor price · 12%</span><b class="mono">{rs(FP)}</b></div>
  <em class="chip sl">{icon("trending-up", 13)} Steel and zinc up since Q2</em>
</div>
{rc}
""",
    css=SHARED + """
.sr1{position:absolute;left:0;top:0;bottom:0;width:420px;padding:20px 22px;display:flex;flex-direction:column;gap:8px}
.sr1 > b{font-size:44px;color:var(--green);margin-bottom:6px}
.kv1{display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--line);padding:10px 0;font-size:15px}.kv1 span{color:var(--mute)}.kv1 b{color:var(--ink);font-size:15px}
.sr1 .chip{font-style:normal;font-size:13px;padding:3px 10px;margin-top:auto}
.rp1{position:absolute;top:0;bottom:0;width:480px;padding:22px;display:flex;flex-direction:column;gap:16px}
.rp1:nth-of-type(2){left:444px}.rp1:nth-of-type(3){left:944px}
.hd1{display:flex;align-items:center;gap:12px}.av1{width:44px;height:44px;border-radius:50%;background:#eef0f5;color:#4b5470;font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center}
.hd1 b{display:block;font-size:19px;color:var(--ink)}.hd1 span{display:flex;align-items:center;gap:6px;font-size:14px;color:var(--mute)}
.kx1{background:#f6f7fa;border-radius:12px;padding:4px 14px}.kx1 div{display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px dashed var(--line);font-size:15px;color:var(--mute)}.kx1 div:last-child{border-bottom:0}.kx1 b{color:var(--ink);font-size:15px}
.pr1{margin-top:auto;display:flex;flex-direction:column;gap:10px}.pr1 b{font-size:56px;color:var(--ink)}.pr1 .chip{font-style:normal;font-size:14px;padding:4px 12px}
.mb1{position:relative;height:16px;border-radius:8px;background:#f1f2f6}.mf1{height:100%;border-radius:8px}.mf1.a{background:var(--amber)}.mf1.rd{background:var(--red)}
.mb1 i{position:absolute;top:-7px;bottom:-7px;border-left:3px solid var(--ink)}
.mv1{display:flex;justify-content:space-between;font-size:14px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 2 time cost becomes opportunity cost
LINES = 12
MIN = 25
TOT = LINES * MIN
assert TOT == 300
blocks = "".join(f'<div class="lb2"><span class="mono">L{i + 1}</span></div>' for i in range(LINES))
P(
    "quote-time-opportunity-cost",
    "Time cost that becomes an opportunity cost",
    "Five hours to quote twelve lines",
    "Check cost, apply the tier, adjust for volume, format, send. At 25 minutes a line, a faster competitor gets there first.",
    f"""
<div class="tm2 card">
  <div class="hd2"><span class="tag p">{icon("timer", 15)} Manual quote · 12 lines · {MIN} min a line</span><b class="mono">{TOT // 60}h 00m</b></div>
  <div class="tr2">{blocks}</div>
  <div class="ax2"><span class="mono">09:00</span><span class="mono">11:00</span><span class="mono">13:00</span><span class="mono">14:30</span></div>
  <div class="ev2">
    <div class="e2 cp" style="left:18%"><i>{icon("zap", 16)}</i><div><b>11:00 · Competitor quote arrives</b><span>Buyer has a price to act on</span></div></div>
    <div class="e2 us" style="left:76%"><i>{icon("send", 16)}</i><div><b>14:30 · Your quote sent</b><span>Accurate, and late</span></div></div>
  </div>
  <div class="pl2"><span>Every line, by hand</span>{"".join(f'<em><b class="mono">{m}m</b>{s}</em>' for s, m in [("Check current cost", 8), ("Apply the tier", 5), ("Adjust for volume", 4), ("Format", 6), ("Send", 2)])}</div>
</div>
<div class="st2">
  <div class="sc2 card"><span>Per line, by hand</span><b class="mono">20–30 min</b></div>
  <div class="sc2 card"><span>Quotes a rep builds a week</span><b class="mono">≈ 15</b></div>
  <div class="sc2 card rd"><span>The real cost</span><b>Deals that go to whoever answered first</b></div>
</div>
""",
    css=SHARED + """
.tm2{position:absolute;left:0;top:0;bottom:0;width:1000px;padding:20px 24px;display:flex;flex-direction:column;gap:12px}
.hd2{display:flex;justify-content:space-between;align-items:center}.hd2 b{font-size:28px;color:var(--ink)}
.tr2{display:grid;grid-template-columns:repeat(12,1fr);gap:6px;height:70px;margin-top:10px}
.lb2{background:repeating-linear-gradient(135deg,#ebe7fd 0 8px,#ddd5fc 8px 16px);border-radius:8px;display:flex;align-items:center;justify-content:center}.lb2 span{font-size:14px;font-weight:600;color:var(--p700)}
.ax2{display:flex;justify-content:space-between;font-size:13px;color:var(--faint)}
.ev2{position:relative;flex:1}
.pl2{display:flex;align-items:center;gap:8px;border-top:1px solid var(--line);padding-top:14px}.pl2 > span{font-size:14px;font-weight:700;color:var(--mute);margin-right:4px}.pl2 em{flex:1;font-style:normal;display:flex;flex-direction:column;gap:2px;background:#f6f7fa;border-radius:10px;padding:8px 10px;font-size:13px;color:var(--mute)}.pl2 b{font-size:17px;color:var(--p700)}
.e2{position:absolute;top:20px;transform:translateX(-50%);display:flex;gap:12px;align-items:flex-start;border-radius:14px;padding:14px 16px;width:330px}
.e2::before{content:"";position:absolute;left:50%;top:-30px;height:30px;border-left:3px dashed}
.e2 i{width:34px;height:34px;border-radius:10px;display:flex;align-items:center;justify-content:center;flex:none}
.e2 b{display:block;font-size:16px}.e2 span{font-size:14px;color:var(--mute)}
.e2.cp{background:var(--red-bg);border:1px solid var(--red-line)}.e2.cp::before{border-color:var(--red)}.e2.cp i{background:#fff;color:var(--red)}.e2.cp b{color:var(--red)}
.e2.us{background:#f6f7fa;border:1px solid var(--line)}.e2.us::before{border-color:#9aa1b5}.e2.us i{background:#fff;color:#4b5470}.e2.us b{color:var(--ink)}
.st2{position:absolute;left:1024px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.sc2{flex:1;display:flex;flex-direction:column;justify-content:center;gap:4px;padding:0 20px;border-left:5px solid var(--p600)}
.sc2 span{font-size:14px;font-weight:700;color:var(--mute)}.sc2 b{font-size:30px;color:var(--ink)}
.sc2.rd{border-left-color:var(--red)}.sc2.rd b{font-size:18px;color:var(--red);line-height:1.3}
""",
)

# ---------------------------------------------------------------- 3 self-audit
AUD = [
    ("Same pricing logic for the same customer?", 17, 25, "Discount depended on the rep or the day"),
    ("Cost data current when quoted?", 14, 25, "Pulled from a sheet weeks old"),
    ("Approval recorded below tier price?", 4, 11, "The reason lives in someone's inbox"),
    ("Every quote above the floor, after the fact?", 21, 25, "Calculated once the order shipped"),
]
ar = ""
for q, ok, n, bad in AUD:
    ar += f'''<div class="ar3"><div class="aq3"><b>{q}</b><span>{icon("circle-alert", 13)} {n - ok} of {n}: {bad}</span></div>
<div class="ab3">{"".join(f'<i class="{"ok" if k < ok else "no"}"></i>' for k in range(n))}</div><b class="mono">{ok}/{n}</b></div>'''
P(
    "quote-self-audit",
    "A quick self-audit",
    "Pull your last 25 quotes and check",
    "Most distributors find at least one uncomfortable answer. That's usually where the margin is going.",
    f"""
<div class="au3 card">
  <div class="hd3"><span class="tag p">{icon("clipboard-check", 15)} Audit · last 25 quotes</span><span class="lg3"><i class="ok"></i>Passes <i class="no"></i>Doesn't</span></div>
  {ar}
</div>
<div class="tm3 card">
  <span class="tag sl">{icon("timer", 15)} Request to send</span>
  <b class="mono">2h 40m</b><span>median build time, timed honestly</span>
  <div class="dt3">{"".join(f'<div style="height:{h}%"></div>' for h in [20, 35, 55, 80, 100, 70, 45, 30, 20, 12])}</div>
  <em>Including the back-and-forth to confirm prices</em>
</div>
""",
    css=SHARED + """
.au3{position:absolute;left:0;top:0;bottom:0;width:1040px;padding:20px 24px;display:flex;flex-direction:column;gap:4px}
.hd3{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px}
.lg3{display:flex;align-items:center;gap:6px;font-size:13px;color:var(--mute)}.lg3 i{width:12px;height:12px;border-radius:3px;margin-left:8px}.lg3 i.ok{background:var(--green)}.lg3 i.no{background:var(--red-bg);border:1px solid var(--red)}
.ar3{flex:1;display:grid;grid-template-columns:420px 1fr 70px;gap:18px;align-items:center;border-top:1px solid var(--line)}
.aq3 b{display:block;font-size:17px;color:var(--ink)}.aq3 span{display:flex;align-items:center;gap:6px;font-size:14px;color:var(--red);margin-top:4px}
.ab3{display:flex;gap:4px}.ab3 i{flex:1;max-width:18px;height:30px;border-radius:4px}.ab3 i.ok{background:var(--green)}.ab3 i.no{background:var(--red-bg);border:1px solid var(--red)}
.ar3 > b{font-size:18px;color:var(--ink);text-align:right}
.tm3{position:absolute;left:1064px;right:0;top:0;bottom:0;padding:20px;display:flex;flex-direction:column;gap:6px}
.tm3 > b{font-size:42px;color:var(--ink);margin-top:10px}.tm3 > span{font-size:14px;color:var(--mute)}
.dt3{flex:1;display:flex;align-items:flex-end;gap:5px;margin:16px 0 8px;border-bottom:2px solid var(--line)}.dt3 div{flex:1;background:var(--p300);border-radius:4px 4px 0 0}
.tm3 em{font-style:normal;font-size:13px;color:var(--mute)}
""",
    foot="Illustrative audit",
)

# ---------------------------------------------------------------- 4 line-level pricing vs blanket discount
OL = [
    ("200 × " + SKU, "Tier 2", 5.60, 5.15, COST, "Below floor"),
    ("1,000 × " + SKU, "Tier 2 + 1,000 break", 5.32, 5.15, 4.55, "Gave away more"),
    ("1,000 × M8 nyloc nut", "Contract rate", 1.85, 1.98, 1.55, "Ignores the contract"),
]
lr = ""
for nm, why, good, gen, c, issue in OL:
    fpl = c / (1 - FLOOR)
    lr += f'''<div class="ol4"><div class="on4"><b>{nm}</b><span>{why}</span></div>
<div class="gn4"><b class="mono">{rs(gen)}</b><em class="chip rd">{issue}</em></div>
<div class="ll4"><b class="mono">{rs(good)}</b><em class="chip g">{icon("check", 12)} {mg(good, c):.0%} margin</em></div></div>'''
P(
    "line-level-pricing",
    "Why fastener distribution is a hard case for generic tools",
    "One blanket discount can't price a fastener order",
    "Three lines on one order. Each needs its own price from tier, volume or contract, not one percentage.",
    f"""
<div class="lp4 card">
  <div class="hh4"><span></span><span class="tag rd">{icon("percent", 14)} Generic cart · 8% off the quote</span><span class="tag g">{icon("list-checks", 14)} Resolved per line</span></div>
  {lr}
</div>
""",
    css=SHARED + """
.lp4{position:absolute;inset:0;padding:22px 28px;display:flex;flex-direction:column;gap:6px}
.hh4,.ol4{display:grid;grid-template-columns:1fr 360px 360px;gap:22px;align-items:center}
.hh4{padding-bottom:10px}
.ol4{flex:1;border-top:1px solid var(--line)}
.on4 b{display:block;font-size:20px;color:var(--ink)}.on4 span{font-size:15px;color:var(--p700);font-weight:600}
.gn4,.ll4{display:flex;align-items:center;justify-content:space-between;border-radius:14px;padding:14px 18px;height:70px;box-sizing:border-box}
.gn4{background:var(--red-bg);border:1px solid var(--red-line)}.ll4{background:var(--green-bg);border:1px solid var(--green-line)}
.gn4 b{font-size:26px;color:var(--red)}.ll4 b{font-size:26px;color:var(--ink)}
.gn4 .chip,.ll4 .chip{font-style:normal;font-size:13px;padding:3px 10px;background:#fff}
""",
)

# ---------------------------------------------------------------- 5 SKU count and approvals
MULT = [("Diameters", 8), ("Lengths", 14), ("Materials", 4), ("Finishes", 5), ("Grades", 3)]
tot = 1
for _, v in MULT:
    tot *= v
assert tot == 6720
P(
    "built-for-fastener-complexity",
    "What handling complexity well actually requires",
    "Thousands of variants, and approvals in minutes",
    "One family of hex bolts is thousands of SKUs. And a floor only helps if real exceptions get a fast answer.",
    f"""
<div class="sk5 card">
  <span class="tag p">{icon("boxes", 15)} One hex bolt family</span>
  <div class="ml5">{"×".join(f'<div class="mf5"><b class="mono">{v}</b><span>{k}</span></div>' for k, v in MULT)}<span class="eq5">=</span><div class="mf5 tt"><b class="mono">{tot:,}</b><span>SKUs</span></div></div>
  <div class="gr5">{"".join('<i></i>' for _ in range(210))}</div>
  <div class="nt5">{icon("info", 15)} Add nuts, washers and anchors and a catalogue reaches tens of thousands of variants</div>
</div>
<div class="ap5 card">
  <span class="tag sl">{icon("user-check", 15)} Exception approval: 9% off a 5,000-unit order</span>
  <div class="ar5 bad"><span>Email chain to a manager</span><div class="tb5"><div style="width:100%"></div></div><b class="mono">2 days</b></div>
  <div class="ar5 good"><span>Routed in the quote, with the margin shown</span><div class="tb5"><div style="width:4%"></div></div><b class="mono">20 min</b></div>
  <div class="ck5"><em class="chip g">{icon("check", 13)} Contract terms known before the quote opens</em><em class="chip g">{icon("check", 13)} Each line priced on its own</em></div>
</div>
""",
    css=SHARED + """
.sk5{position:absolute;left:0;top:0;bottom:0;width:700px;padding:20px 22px;display:flex;flex-direction:column;gap:14px}
.ml5{display:flex;align-items:center;gap:8px;font-size:20px;font-weight:700;color:var(--faint)}
.mf5{flex:1;display:flex;flex-direction:column;align-items:center;background:#f6f7fa;border-radius:12px;padding:10px 4px}.mf5 b{font-size:24px;color:var(--ink)}.mf5 span{font-size:12px;font-weight:600;color:var(--mute)}
.mf5.tt{flex:1.4;background:var(--p600)}.mf5.tt b,.mf5.tt span{color:#fff}.eq5{font-size:22px}
.gr5{flex:1;display:grid;grid-template-columns:repeat(30,1fr);gap:3px;align-content:stretch}.gr5 i{background:var(--p200);border-radius:2px}
.nt5{display:flex;align-items:center;gap:8px;font-size:14px;color:var(--mute)}
.ap5{position:absolute;left:724px;right:0;top:0;bottom:0;padding:20px 22px;display:flex;flex-direction:column;gap:14px}
.ar5{flex:1;display:flex;flex-direction:column;justify-content:center;gap:10px;border-top:1px solid var(--line)}
.ar5 span{font-size:17px;font-weight:700;color:var(--ink)}
.tb5{height:26px;border-radius:8px;background:#f1f2f6}.tb5 div{height:100%;border-radius:8px;min-width:24px}
.ar5.bad .tb5 div{background:repeating-linear-gradient(135deg,#fde3e4 0 8px,#f8c9cb 8px 16px)}.ar5.good .tb5 div{background:var(--green)}
.ar5 b{font-size:24px}.ar5.bad b{color:var(--red)}.ar5.good b{color:var(--green)}
.ck5{display:flex;flex-wrap:wrap;gap:8px}.ck5 .chip{font-style:normal;font-size:13px;padding:4px 12px}
""",
    foot="Illustrative catalogue and timings",
)

# ---------------------------------------------------------------- 6 governed quote flow
NODES = [
    ("database", "One price book", "Cost or list change updates everywhere at once", "p", f"Cost {rs(COST)} · updated 1 Aug"),
    ("calculator", "Rules apply themselves", "Customer rate, volume break and contract per line", "p", f"Tier 2 · {rs(RIGHT)}"),
    ("shield-check", "Floor the system enforces", "Room to negotiate, flagged before it goes out", "g", f"Floor {rs(FP)} · passes"),
    ("send", "Quote sent", "Formatted from the same data", "sl", "Q-3318 · 3 lines"),
    ("history", "Record of what was quoted", "Price, reason and approver, kept", "sl", "Saved to history"),
]
nd = ""
for k, (ic, t, d, c, ex) in enumerate(NODES):
    nd += f'<div class="nd6 card"><div class="ic {c}">{icon(ic, 22)}</div><span class="n6">{k + 1}</span><b>{t}</b><span>{d}</span><em class="mono">{ex}</em></div>'
    if k < len(NODES) - 1:
        nd += f'<div class="ar6">{icon("arrow-right", 22)}</div>'
P(
    "governed-quote-flow",
    "What a structured quoting process actually looks like",
    "From a manual task to a governed process",
    "Remove the steps where inconsistency creeps in. Reps still negotiate; the system holds the rules.",
    f"""
<div class="fl6">{nd}</div>
<div class="bt6">
  <div class="bx6 rd"><span class="tag rd">{icon("x", 14)} Manual task</span><div class="pl6">{"".join(f'<em class="chip rd">{x}</em>' for x in ["Spreadsheet on a laptop", "Rep recalculates", "Floor found after shipping", "Answer is in an old email"])}</div></div>
  <div class="bx6 g"><span class="tag g">{icon("check", 14)} Governed process</span><div class="pl6">{"".join(f'<em class="chip g">{x}</em>' for x in ["One source of truth", "Line-level rules", "Floor checked before send", "History in seconds"])}</div></div>
</div>
""",
    css=SHARED + """
.fl6{position:absolute;left:0;right:0;top:0;height:330px;display:flex;align-items:stretch;gap:8px}
.nd6{flex:1;position:relative;padding:20px 16px;display:flex;flex-direction:column;gap:8px}
.nd6 .n6{position:absolute;top:16px;right:16px;font-size:14px;font-weight:800;color:var(--faint)}
.nd6 b{font-size:18px;color:var(--ink);margin-top:8px;line-height:1.25}.nd6 > span:nth-of-type(2){font-size:14px;color:var(--mute);line-height:1.4}.nd6 em{margin-top:auto;font-style:normal;font-size:13px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:8px;padding:8px 10px}
.ar6{display:flex;align-items:center;color:var(--p400)}
.bt6{position:absolute;left:0;right:0;top:350px;bottom:0;display:flex;gap:16px}
.bx6{flex:1;border-radius:16px;padding:16px 18px;display:flex;flex-direction:column;gap:12px}
.bx6.rd{background:var(--red-bg);border:1px solid var(--red-line)}.bx6.g{background:var(--green-bg);border:1px solid var(--green-line)}
.pl6{display:flex;flex-wrap:wrap;gap:8px}.pl6 .chip{font-style:normal;font-size:14px;padding:4px 12px;background:#fff}
""",
)

# ---------------------------------------------------------------- 7 record of what was quoted
HIST = [
    ("Apr", 5.35, "Tier 2 price", "System", "sl"),
    ("May", 5.35, "Tier 2 price", "System", "sl"),
    ("Jun", 5.45, "Steel and zinc cost update · +2%", "Price book", "p"),
    ("Jul", 5.45, "Tier 2 price", "System", "sl"),
    ("Aug", 5.60, "Zinc surcharge passed through", "Price book", "p"),
    ("Aug", 5.32, "1,000-unit order · volume break", "System", "g"),
]
hr = "".join(f'<div class="hr7"><span class="mono">{m}</span><b class="mono">{rs(p)}</b><div class="rs7"><em class="chip {c}">{why}</em></div><span>{by}</span></div>' for m, p, why, by, c in HIST)
P(
    "quote-price-history",
    "A record of what was actually quoted",
    "Price questions answered in seconds",
    f"Every price {CUST} was quoted for the {SKU}, with the reason and who set it.",
    f"""
<div class="ch7 win">
  <div class="wb"><i></i><i></i><i></i><span>Price history · {CUST} · {SKU}</span></div>
  <div class="bd7">
    <div class="hr7 hh"><span>Month</span><span>Price</span><span>Reason</span><span>Set by</span></div>
    {hr}
  </div>
</div>
<div class="qa7">
  <div class="bb7 by"><span>{CUST}</span>Why is this month's bolt ₹0.15 more than July?</div>
  <div class="bb7 me"><span>Your rep · 30 seconds later</span>The August zinc surcharge moved our cost. It's on the quote history, and your 1,000-unit order still gets the volume break.</div>
</div>
""",
    css=SHARED + """
.ch7{position:absolute;left:0;top:0;bottom:0;width:900px;display:flex;flex-direction:column}
.bd7{flex:1;padding:6px 22px 14px;display:flex;flex-direction:column}
.hr7{flex:1;display:grid;grid-template-columns:70px 110px 1fr 120px;gap:14px;align-items:center;border-top:1px solid var(--line);font-size:15px;color:var(--mute)}
.hr7 b{font-size:18px;color:var(--ink)}.hr7 .chip{font-style:normal;font-size:13px;padding:3px 10px}
.hr7.hh{flex:none;height:40px;border-top:0;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--faint)}
.qa7{position:absolute;left:924px;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:16px}
.bb7{padding:16px 18px;font-size:17px;color:var(--ink);line-height:1.45}.bb7 span{display:block;font-size:13px;font-weight:700;color:var(--mute);margin-bottom:4px}
.bb7.by{background:#fff;border:1px solid var(--line);border-radius:16px 16px 16px 4px;margin-right:50px}
.bb7.me{background:var(--p100);border-radius:16px 16px 4px 16px;margin-left:30px}
""",
    foot="Illustrative example",
)

# ---------------------------------------------------------------- 8 Nova Core
QL = [("200 × " + SKU, "Tier 2", RIGHT, COST), ("1,000 × " + SKU, "Tier 2 + 1,000 break", 5.32, 4.55), ("1,000 × M8 nyloc nut", "Contract rate", 1.85, 1.55)]
ql = "".join(f'<div class="ql8"><div><b>{n}</b><span>{w}</span></div><b class="mono">{rs(p)}</b><em class="chip g">{mg(p, c):.0%}</em></div>' for n, w, p, c in QL)
P(
    "nova-core-governed-quoting",
    "What Buyience does for fastener and MRO distributors",
    "Governed pricing on every quote, from one platform",
    "Nova Core's AI Quote Engine prices each line from customer, volume and contract rules, and checks margin before sending.",
    f"""
<div class="qw8 win">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · AI Quote Engine · {CUST}</span></div>
  <div class="bd8">{ql}
    <div class="ft8"><em class="chip g">{icon("shield-check", 13)} All lines above the floor</em><em class="chip sl">{icon("history", 13)} Saved to price history</em></div>
  </div>
</div>
<div class="rt8">
  <div class="bm8 card"><div><b class="mono">80–90%</b><span>faster than manual quoting</span></div><div><b class="mono">95%+</b><span>pricing accuracy</span></div><em>Buyience product benchmarks</em></div>
  <div class="md8">{"".join(f'<div class="mo8 card"><div class="ic p">{icon(i, 18)}</div><b>{t}</b><span>{d}</span></div>' for i, t, d in [("warehouse", "Multi-warehouse inventory", "Stock by location on the quote"), ("store", "Self-service portal", "Buyers reorder at their price"), ("calendar-clock", "Net 30/60/90 terms", "Terms set per account"), ("messages-square", "Digital Sales Room", "Negotiate live with buyers")])}</div>
</div>
""",
    css=SHARED + """
.qw8{position:absolute;left:0;top:0;bottom:0;width:820px;display:flex;flex-direction:column}
.bd8{flex:1;padding:6px 22px 16px;display:flex;flex-direction:column}
.ql8{flex:1;display:grid;grid-template-columns:1fr 110px 64px;gap:14px;align-items:center;border-bottom:1px solid var(--line)}
.ql8 div b{display:block;font-size:18px;color:var(--ink)}.ql8 div span{font-size:14px;color:var(--p700);font-weight:600}.ql8 > b{font-size:21px;color:var(--ink);text-align:right}.ql8 .chip{font-style:normal;font-size:13px;padding:3px 10px}
.ft8{display:flex;gap:8px;padding-top:14px}.ft8 .chip{font-style:normal;font-size:14px;padding:4px 12px}
.rt8{position:absolute;left:844px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.bm8{padding:18px 20px;display:grid;grid-template-columns:1fr 1fr;gap:10px}.bm8 b{display:block;font-size:34px;color:var(--p700)}.bm8 span{font-size:14px;color:var(--mute)}.bm8 em{grid-column:1/-1;font-style:normal;font-size:12px;color:var(--faint)}
.md8{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.mo8{display:flex;flex-direction:column;justify-content:center;gap:10px;padding:14px 16px}.mo8 .ic{width:40px;height:40px;border-radius:11px}.mo8 b{font-size:16px;color:var(--ink)}.mo8 span{font-size:13px;color:var(--mute);margin-top:-6px}
""",
    foot="Illustrative quote · benchmarks from Buyience's own product testing",
)
