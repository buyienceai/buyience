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

SKU = "Bearing 6205-2RS"
LIST = 18.00
TIERS = [("Standard", 0), ("Tier 2", 4), ("Tier 3", 7)]
VOL = [("1–99", 0), ("100–499", 5), ("500+", 10)]


def rs(v):
    return f"₹{v:,.2f}"


def price(tier_off, vol_off):
    return round(LIST * (1 - tier_off / 100) * (1 - vol_off / 100), 2)


# ---------------------------------------------------------------- 0 hero: monthly repeat orders, price drifting by habit
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
DRIFT = [16.42, 16.42, 16.10, 16.42, 15.80, 15.80, 15.60, 15.80, 15.40, 15.40, 15.20, 15.00]
REPS = ["AK", "AK", "SJ", "AK", "SJ", "RM", "SJ", "AK", "RM", "SJ", "RM", "SJ"]
TIER2 = price(4, 5)
assert TIER2 == 16.42
lo, hi = 14.6, 16.7
CW, CH = 1180, 250
xs = [40 + k * (CW - 80) / 11 for k in range(12)]
ys = [20 + (hi - v) / (hi - lo) * (CH - 40) for v in DRIFT]
yt = 20 + (hi - TIER2) / (hi - lo) * (CH - 40)
svg = f'<line x1="20" x2="{CW - 20}" y1="{yt:.0f}" y2="{yt:.0f}" stroke="#12a27e" stroke-width="2.5" stroke-dasharray="8 6"/>'
svg += f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in zip(xs, ys))}" fill="none" stroke="#e5484d" stroke-width="4" stroke-linejoin="round"/>'
for x, y, v in zip(xs, ys, DRIFT):
    svg += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#e5484d" stroke="#fff" stroke-width="3"/><text x="{x:.0f}" y="{y + 30:.0f}" text-anchor="middle" font-size="15" font-weight="700" fill="#3e3a63" font-family="JetBrains Mono">{v:.2f}</text>'
cells = "".join(f'<div class="mo0"><span>{m}</span><i>{icon("package", 16)}</i><em>{r}</em></div>' for m, r in zip(MONTHS, REPS))
P(
    "repeat-pricing-by-habit",
    "How to price fasteners and MRO parts for repeat buyers",
    "Repeat business deserves a pricing policy, not a habit",
    f"Twelve monthly reorders of the same {SKU}. Three reps, no rule, and the price only goes one way.",
    f"""
<div class="cd0 card">
  <div class="hd0"><span class="tag p">{icon("repeat", 15)} Acme Plant Services · 200 a month</span><div class="lg0"><span><i class="g"></i>Tier 2 price {rs(TIER2)}</span><span><i class="r"></i>Price actually charged</span></div></div>
  <svg width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}" style="display:block;margin:6px auto 0">{svg}</svg>
  <div class="mos">{cells}</div>
  <div class="gap0">{icon("trending-down", 18)} {rs(TIER2 - DRIFT[-1])} a unit below tier by December · {rs((TIER2 - DRIFT[-1]) * 200)} a month on this one SKU</div>
</div>
""",
    css=SHARED + """
.cd0{position:absolute;inset:0;padding:18px 26px;display:flex;flex-direction:column}
.hd0{display:flex;align-items:center;justify-content:space-between}
.lg0{display:flex;gap:20px}.lg0 span{display:flex;align-items:center;gap:8px;font-size:14px;color:var(--mute)}.lg0 i{width:16px;height:4px;border-radius:2px}.lg0 i.g{background:var(--green)}.lg0 i.r{background:var(--red)}
.mos{display:grid;grid-template-columns:repeat(12,1fr);gap:8px;padding:0 6px}
.mo0{display:flex;flex-direction:column;align-items:center;gap:4px;background:#f6f7fa;border-radius:10px;padding:8px 0}
.mo0 span{font-size:13px;font-weight:700;color:var(--mute)}.mo0 i{color:#4b5470;display:flex}.mo0 em{font-style:normal;font-size:12px;font-weight:800;color:var(--p700);background:var(--p100);border-radius:999px;padding:1px 8px}
.gap0{margin-top:auto;display:flex;align-items:center;gap:8px;font-size:17px;font-weight:700;color:var(--red);background:var(--red-bg);border:1px solid var(--red-line);border-radius:12px;padding:10px 16px;width:fit-content}
""",
)

# ---------------------------------------------------------------- 1 four measurable sources of repeat value
VIS = [
    '<div class="hb1"><div><span>New</span><i style="width:100%" class="r"></i></div><div><span>Repeat</span><i style="width:11%" class="g"></i></div></div>',
    '<svg class="sp1" viewBox="0 0 260 70"><polyline points="0,40 22,36 44,42 66,37 88,41 110,38 132,40 154,36 176,41 198,38 220,40 242,37 260,39" fill="none" stroke="#12a27e" stroke-width="3"/><polyline points="0,50 22,12 44,60 66,22 88,66 110,8 132,48 154,30 176,64 198,14 220,56 242,26 260,44" fill="none" stroke="#c3c8d6" stroke-width="2" stroke-dasharray="4 4"/></svg>',
    '<div class="dg1">' + "".join("<i></i>" for _ in range(24)) + "</div>",
    '<div class="bxs1">' + "".join(f'<i class="{"g" if k < 12 else ""}"></i>' for k in range(31)) + "</div>",
]
VAL = [
    ("user-plus", "Lower acquisition cost", "No sales chase, credit setup or onboarding", [("New account", "≈ 9 h"), ("Repeat", "≈ 1 h")]),
    ("calendar-sync", "Predictability", "Known cycle means tighter forecasts and less safety stock", [("Forecast error", "±8%"), ("One-off buyer", "±40%")]),
    ("shield-check", "Lower credit risk", "Once there's a payment history to read", [("On-time payments", "24 of 24"), ("Days late, avg", "0")]),
    ("boxes", "Order consolidation", "Regular orders pick and ship together", [("Shipments a year", "12"), ("If sporadic", "31")]),
]
vals = ""
for (ic, t, s, kv), vis in zip(VAL, VIS):
    vals += f'<div class="vb1 card"><div class="ic g">{icon(ic, 22)}</div><b>{t}</b><span>{s}</span><div class="vz1">{vis}</div><div class="kv1">{"".join(f"<div><em>{a}</em><strong class=\'mono\'>{b}</strong></div>" for a, b in kv)}</div></div>'
P(
    "what-repeat-is-worth",
    "Separate what a repeat relationship is actually worth",
    "Price the value, not the years",
    "Four measurable savings justify better pricing. 'They've been with us a while' isn't one of them.",
    f"""
<div class="no1 card"><div class="ic rd">{icon("heart-crack", 24)}</div><div><s>“Loyal for years, give them 10%”</s><span>Arbitrary, unmeasured, drifts</span></div></div>
<div class="vbs">{vals}</div>
""",
    css=SHARED + """
.no1{position:absolute;left:0;right:0;top:0;height:84px;display:flex;align-items:center;gap:16px;padding:0 24px;border-left:4px solid var(--red)}
.no1 s{display:block;font-size:22px;font-weight:700;color:var(--faint);text-decoration-color:var(--red);text-decoration-thickness:3px}.no1 span{font-size:15px;color:var(--red);font-weight:600}
.vbs{position:absolute;left:0;right:0;top:104px;bottom:0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.vb1{padding:18px 20px;display:flex;flex-direction:column;gap:8px;border-top:4px solid var(--green)}
.vb1 b{font-size:20px;color:var(--ink);margin-top:6px}.vb1>span{font-size:15px;color:var(--mute);line-height:1.35}
.vz1{flex:1;display:flex;align-items:center;justify-content:center;min-height:0}
.hb1{width:100%;display:flex;flex-direction:column;gap:10px}.hb1 div{display:flex;align-items:center;gap:10px}.hb1 span{width:56px;font-size:13px;color:var(--mute)}.hb1 i{height:22px;border-radius:6px}.hb1 i.r{background:#c3c8d6;flex:none;max-width:calc(100% - 66px)}.hb1 i.g{background:var(--green)}
.sp1{width:100%;height:70px}
.dg1{display:grid;grid-template-columns:repeat(8,1fr);gap:6px;width:100%}.dg1 i{aspect-ratio:1;border-radius:50%;background:var(--green)}
.bxs1{display:grid;grid-template-columns:repeat(11,1fr);gap:4px;width:100%}.bxs1 i{aspect-ratio:1;border-radius:3px;background:#dde1ea}.bxs1 i.g{background:var(--green)}
.kv1{display:flex;flex-direction:column;gap:6px}.kv1 div{display:flex;justify-content:space-between;align-items:center;background:#f6f7fa;border-radius:10px;padding:8px 12px}
.kv1 em{font-style:normal;font-size:14px;color:var(--mute)}.kv1 strong{font-size:17px;color:var(--ink)}.kv1 div:first-child{background:var(--green-bg)}.kv1 div:first-child strong{color:var(--green)}
""",
)

# ---------------------------------------------------------------- 2 tiers defined by measurable criteria
CRIT = ["12-month volume", "Orders a year", "Payment history", "Relationship"]
TROWS = [("Standard", "0%", ["Under ₹5 lakh", "Under 6", "New or mixed", "Under 1 year"]), ("Tier 2", "−4%", ["₹5–20 lakh", "6–12", "12 months on time", "1–3 years"]), ("Tier 3", "−7%", ["Over ₹20 lakh", "12+", "24 months on time", "3+ years"])]
hdr = "".join(f"<span>{c}</span>" for c in CRIT)
trs = "".join(f'<div class="tr2 t{k}"><div class="tn2"><b>{n}</b><em class="mono">{o}</em></div>{"".join(f"<span>{x}</span>" for x in xs_)}</div>' for k, (n, o, xs_) in enumerate(TROWS))
P(
    "tiers-from-criteria",
    "Build repeat pricing as tiers, not a flat discount",
    "Tiers move on numbers, not feelings",
    "Define each tier by volume, frequency, payment history and tenure. Set the gaps from real cost savings.",
    f"""
<div class="tb2 card">
  <div class="th2"><span>Tier · off list</span>{hdr}</div>
  {trs}
</div>
<div class="mv2 card">
  <span class="tag p">{icon("arrow-up-down", 15)} At review</span>
  <div class="mm2 up"><div class="ic g">{icon("arrow-up", 18)}</div><div><b>Kiran Fabricators</b><span>Volume ₹4.6 → ₹7.9 lakh</span></div><em class="chip g">→ Tier 2</em></div>
  <div class="mm2 dn"><div class="ic rd">{icon("arrow-down", 18)}</div><div><b>Delta Pumps</b><span>5 late payments this year</span></div><em class="chip rd">→ Standard</em></div>
  <div class="mm2"><div class="ic sl">{icon("minus", 18)}</div><div><b>Acme Plant Services</b><span>Criteria unchanged</span></div><em class="chip sl">Stays Tier 2</em></div>
</div>
""",
    css=SHARED + """
.tb2{position:absolute;left:0;top:0;bottom:0;width:960px;padding:14px 22px;display:flex;flex-direction:column}
.th2,.tr2{display:grid;grid-template-columns:1.1fr repeat(4,1fr);gap:12px;align-items:center}
.th2{padding:8px 4px 12px;border-bottom:1px solid var(--line)}.th2 span{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint)}
.tr2{flex:1;border-bottom:1px solid var(--line);padding:0 4px}.tr2:last-child{border-bottom:none}
.tr2>span{font-size:16px;color:var(--body)}
.tn2{display:flex;align-items:center;gap:12px}.tn2 b{font-size:20px;color:var(--ink)}.tn2 em{font-style:normal;font-size:16px;font-weight:700;border-radius:8px;padding:4px 10px}
.t0 .tn2 em{background:#eef0f5;color:#4b5470}.t1 .tn2 em{background:var(--p100);color:var(--p700)}.t2 .tn2 em{background:var(--p600);color:#fff}
.mv2{position:absolute;left:984px;right:0;top:0;bottom:0;padding:18px 20px;display:flex;flex-direction:column;gap:12px}
.mm2{flex:1;display:flex;flex-direction:column;gap:8px;border:1px solid var(--line);border-radius:14px;padding:12px 14px;position:relative}
.mm2 .ic{width:34px;height:34px;border-radius:10px;position:absolute;right:12px;top:12px}
.mm2 b{display:block;font-size:17px;color:var(--ink)}.mm2 span{font-size:14px;color:var(--mute)}.mm2 .chip{font-style:normal;font-size:13px;padding:3px 10px}
""",
    foot="Illustrative criteria and discounts",
)

# ---------------------------------------------------------------- 3 tier x volume grid
grid = '<div class="gh3"><span></span>' + "".join(f"<span>{v} units</span>" for v, _ in VOL) + "</div>"
HL = {(1, 1): "A", (1, 2): "B"}
for ti, (tn, to) in enumerate(TIERS):
    grid += f'<div class="gr3"><span class="tl3">{tn}<em>−{to}%</em></span>' if to else f'<div class="gr3"><span class="tl3">{tn}<em>list</em></span>'
    for vi, (vn, vo) in enumerate(VOL):
        h = HL.get((ti, vi))
        grid += f'<div class="cl3 {"hl" + h if h else ""}"><b class="mono">{rs(price(to, vo))}</b>{f"<i>{h}</i>" if h else ""}</div>'
    grid += "</div>"
pa, pb = price(4, 5), price(4, 10)
def wf3(vo, p):
    return (f'<div class="wf3"><span><small>List</small><b class="mono">{rs(LIST)}</b></span>{icon("arrow-right", 14)}'
            f'<span><small>Tier 2</small><b class="mono">−4%</b></span>{icon("arrow-right", 14)}'
            f'<span><small>Volume</small><b class="mono">−{vo}%</b></span>{icon("arrow-right", 14)}'
            f'<span class="fx"><small>Price</small><b class="mono">{rs(p)}</b></span></div>')
P(
    "tier-and-volume-layers",
    "Combine tier pricing with volume breaks",
    "Tier sets the baseline. Volume breaks still apply on top.",
    f"Two Tier 2 customers buying the same {SKU} pay different prices because they order different quantities.",
    f"""
<div class="gd3 card">
  <div class="ax3"><span class="tag p">{icon("layers", 15)} {SKU} · list {rs(LIST)}</span><span class="vx3">{icon("arrow-right", 14)} Volume break</span></div>
  {grid}
</div>
<div class="cs3">
  <div class="cc3 card a"><div class="hd3"><i>A</i><div><b>Acme Plant Services</b><span>Tier 2 · 200 a month</span></div><strong class="mono">{rs(pa)}</strong></div>{wf3(5, pa)}</div>
  <div class="cc3 card b"><div class="hd3"><i>B</i><div><b>Rao Engineering</b><span>Tier 2 · orders 600 a quarter</span></div><strong class="mono">{rs(pb)}</strong></div>{wf3(10, pb)}</div>
  <div class="nt3">{icon("info", 16)} Same tier, same relationship value. The {rs(pa - pb)} gap is the volume break.</div>
</div>
""",
    css=SHARED + """
.gd3{position:absolute;left:0;top:0;bottom:0;width:860px;padding:18px 22px;display:flex;flex-direction:column;gap:8px}
.ax3{display:flex;justify-content:space-between;align-items:center}.vx3{display:flex;align-items:center;gap:6px;font-size:13px;font-weight:700;color:var(--faint)}
.gh3,.gr3{display:grid;grid-template-columns:170px repeat(3,1fr);gap:10px}
.gh3 span{text-align:center;font-size:14px;font-weight:700;color:var(--mute)}
.gr3{flex:1}
.tl3{display:flex;flex-direction:column;justify-content:center;font-size:18px;font-weight:700;color:var(--ink)}.tl3 em{font-style:normal;font-size:14px;color:var(--p700)}
.cl3{position:relative;display:flex;align-items:center;justify-content:center;background:#f6f7fa;border-radius:12px}.cl3 b{font-size:22px;color:var(--ink)}
.cl3.hlA,.cl3.hlB{background:var(--p600)}.cl3.hlA b,.cl3.hlB b{color:#fff}
.cl3 i{position:absolute;top:8px;right:10px;font-style:normal;width:24px;height:24px;border-radius:50%;background:#fff;color:var(--p700);font-size:13px;font-weight:800;display:flex;align-items:center;justify-content:center}
.cs3{position:absolute;left:884px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:16px}
.cc3{flex:1;display:flex;flex-direction:column;justify-content:center;gap:18px;padding:0 20px}.hd3{display:flex;align-items:center;gap:14px}
.wf3{display:flex;align-items:center;gap:6px;color:var(--faint)}.wf3 span{flex:1;background:#f6f7fa;border-radius:10px;padding:8px 10px;display:flex;flex-direction:column;gap:2px}.wf3 small{font-size:12px;color:var(--mute);font-weight:600}.wf3 b{font-size:15px;color:var(--ink)}.wf3 .fx{background:var(--p100)}.wf3 .fx b{color:var(--p700)}
.cc3 i{font-style:normal;width:38px;height:38px;border-radius:50%;background:var(--p600);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}
.cc3 b{display:block;font-size:18px;color:var(--ink)}.cc3 span{font-size:14px;color:var(--mute)}.cc3 strong{margin-left:auto;font-size:26px;color:var(--p700)}
.nt3{display:flex;align-items:flex-start;gap:8px;font-size:15px;color:var(--body);background:var(--p50);border-radius:12px;padding:12px 14px}.nt3 svg{flex:none;margin-top:2px;color:var(--p600)}
""",
    foot="Illustrative example · tier discount then volume break",
)

# ---------------------------------------------------------------- 4 standing agreement, scoped to one SKU and quantity range
STAND = 15.90
months = "".join(f'<div class="sm4"><span>{m}</span><b class="mono">200</b><small class="mono">{rs(STAND)}</small><em>{icon("check", 12)}</em></div>' for m in MONTHS)
P(
    "standing-agreement-scope",
    "Handle recurring orders differently from ad hoc ones",
    "A standing price for the pattern, and only the pattern",
    "Same SKU, same quantity, same cycle: agree it once. Anything outside the fence goes through tier and volume pricing.",
    f"""
<div class="fn4">
  <div class="fh4"><span class="tag g">{icon("file-signature", 15)} Standing agreement · Acme Plant Services</span><div class="sc4">{"".join(f'<em>{x}</em>' for x in [SKU, "150–250 a month", f"{rs(STAND)} each", "Review every 6 months"])}</div></div>
  <div class="sms">{months}</div>
  <div class="nr4">{icon("circle-check", 16)} Ordered on the same cycle, no re-quote, no rep needed</div>
</div>
<div class="ou4">
  <div class="oc4 card"><div class="ic sl">{icon("package", 20)}</div><div><b>V-belt B-52 · 30 units</b><span>Different product</span></div><div class="pp4"><s class="mono">{rs(STAND)}</s><b class="mono">{rs(412.80)}</b><em>Tier 2 + volume</em></div></div>
  <div class="oc4 card"><div class="ic sl">{icon("package-plus", 20)}</div><div><b>{SKU} · 900 one-off</b><span>Outside the 150–250 range</span></div><div class="pp4"><s class="mono">{rs(STAND)}</s><b class="mono">{rs(price(4, 10))}</b><em>Tier 2 + 500+ break</em></div></div>
</div>
""",
    css=SHARED + """
.fn4{position:absolute;left:0;top:0;bottom:0;width:860px;border:3px dashed var(--green);border-radius:22px;background:#fbfefd;padding:18px 22px;display:flex;flex-direction:column;gap:14px}
.fh4{display:flex;flex-direction:column;gap:10px}.sc4{display:flex;flex-wrap:wrap;gap:8px}.sc4 em{font-style:normal;font-size:15px;font-weight:700;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:999px;padding:5px 12px}
.sms{flex:1;display:grid;grid-template-columns:repeat(6,1fr);grid-template-rows:1fr 1fr;gap:10px}
.sm4{background:#fff;border:1px solid var(--line);border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;position:relative}
.sm4 small{font-size:13px;color:var(--green);font-weight:600}.sm4 span{font-size:13px;font-weight:700;color:var(--mute)}.sm4 b{font-size:20px;color:var(--ink)}.sm4 em{position:absolute;top:8px;right:8px;width:20px;height:20px;border-radius:50%;background:var(--green);color:#fff;display:flex;align-items:center;justify-content:center}
.nr4{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:var(--green)}
.ou4{position:absolute;left:890px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:18px}
.oc4{flex:1;padding:18px 20px;display:flex;flex-direction:column;gap:12px;border-left:4px solid #c3c8d6;position:relative}
.oc4 .ic{width:40px;height:40px;border-radius:12px}
.oc4 b{display:block;font-size:18px;color:var(--ink)}.oc4 span{font-size:14px;color:var(--mute)}
.pp4{margin-top:auto;display:flex;align-items:baseline;gap:10px}.pp4 s{font-size:15px;color:var(--red)}.pp4 b{font-size:24px;color:var(--ink)}.pp4 em{margin-left:auto;font-style:normal;font-size:13px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:999px;padding:3px 10px}
""",
)

# ---------------------------------------------------------------- 5 review standing price: cost rises under a locked price
COST0, STEP = 13.20, 0.24
cost = [COST0 + STEP * m for m in range(13)]
cross = next(m for m in range(13) if cost[m] > STAND)
assert cross == 12 or cross == 11
lo5, hi5 = 12.5, 16.6
CW5, CH5 = 860, 420
x5 = lambda m: 50 + m * (CW5 - 80) / 12  # noqa: E731
y5 = lambda v: 20 + (hi5 - v) / (hi5 - lo5) * (CH5 - 60)  # noqa: E731
g5 = f'<rect x="{x5(cross - 0.7):.0f}" y="20" width="{x5(12) - x5(cross - 0.7) + 10:.0f}" height="{CH5 - 60}" fill="#fff4f4"/>'
g5 += f'<line x1="{x5(0):.0f}" x2="{x5(12):.0f}" y1="{y5(STAND):.0f}" y2="{y5(STAND):.0f}" stroke="#6d5df6" stroke-width="4"/>'
g5 += f'<polyline points="{" ".join(f"{x5(m):.0f},{y5(v):.0f}" for m, v in enumerate(cost))}" fill="none" stroke="#e5484d" stroke-width="4"/>'
g5 += f'<line x1="{x5(6):.0f}" x2="{x5(6):.0f}" y1="20" y2="{CH5 - 40}" stroke="#12a27e" stroke-width="2.5" stroke-dasharray="6 5"/>'
for m in (0, 3, 6, 9, 12):
    g5 += f'<text x="{x5(m):.0f}" y="{CH5 - 14}" text-anchor="middle" font-size="14" font-weight="600" fill="#9a97b5" font-family="Inter">Month {m}</text>'
mg = lambda m: (STAND - cost[m]) / STAND * 100  # noqa: E731
P(
    "standing-price-needs-review",
    "Build in a review for standing agreements",
    "A price locked a year ago can end up below cost",
    "Steel and zinc move. A standing rate nobody reviews keeps shrinking the margin until it's gone.",
    f"""
<div class="ch5 card">
  <div class="lg5"><span><i style="background:#6d5df6"></i>Standing price {rs(STAND)}, locked</span><span><i style="background:#e5484d"></i>Landed cost per unit</span></div>
  <svg width="{CW5}" height="{CH5}" viewBox="0 0 {CW5} {CH5}">{g5}</svg>
  <div class="rv5" style="left:{x5(6) + 24:.0f}px">{icon("calendar-check", 14)} 6-month review</div>
  <div class="bc5">{icon("triangle-alert", 14)} Below cost</div>
</div>
<div class="mg5">
  {"".join(f'<div class="mc5 card {c}"><span>{lbl}</span><b class="mono">{mg(m):.0f}%</b><em>margin · cost {rs(cost[m])}</em></div>' for lbl, m, c in [("When agreed", 0, "g"), ("At the 6-month review", 6, "a"), ("Month 12, never reviewed", 12, "rd")])}
</div>
""",
    css=SHARED + """
.ch5{position:absolute;left:0;top:0;bottom:0;width:920px;padding:18px 24px;display:flex;flex-direction:column;gap:6px}
.lg5{display:flex;gap:22px}.lg5 span{display:flex;align-items:center;gap:8px;font-size:15px;color:var(--mute)}.lg5 i{width:18px;height:4px;border-radius:2px}
.rv5{position:absolute;top:64px;display:flex;align-items:center;gap:6px;font-size:14px;font-weight:700;color:var(--green);background:#fff;border:1px solid var(--green-line);border-radius:8px;padding:4px 10px}
.bc5{position:absolute;right:30px;top:64px;display:flex;align-items:center;gap:6px;font-size:14px;font-weight:700;color:var(--red)}
.mg5{position:absolute;left:944px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.mc5{flex:1;padding:14px 20px;display:flex;flex-direction:column;justify-content:center;gap:2px}
.mc5 span{font-size:15px;font-weight:600;color:var(--mute)}.mc5 b{font-size:40px}.mc5 em{font-style:normal;font-size:14px;color:var(--faint)}
.mc5.g{border-left:4px solid var(--green)}.mc5.g b{color:var(--green)}.mc5.a{border-left:4px solid var(--amber)}.mc5.a b{color:var(--amber)}.mc5.rd{border-left:4px solid var(--red)}.mc5.rd b{color:var(--red)}
""",
    foot="Illustrative cost trend",
)

# ---------------------------------------------------------------- 6 exceptions become the baseline (staircase) + guards
FLOOR = 15.80
STEPS = [("Tier 2 price", TIER2, "Policy", "p"), ("Goodwill for a late delivery", 15.90, "SJ · “one-time”", "a"), ("Matched on next order", 15.90, "RM · “what they got last time”", "a"), ("“Bit better this time?”", 15.60, "SJ · no approval", "rd"), ("New effective baseline", 15.60, "Nobody decided this", "rd")]
lo6, hi6 = 14.9, 16.5
sts = ""
for k, (t, v, who, c) in enumerate(STEPS):
    sts += f'<div class="sp6 {c}" style="left:{k * 20}%;height:{(v - lo6) / (hi6 - lo6) * 100:.0f}%"><b class="mono">{rs(v)}</b><span>{t}</span><em>{who}</em></div>'
P(
    "exceptions-become-baseline",
    "Avoid the drift that erodes margin",
    "One-time exceptions quietly become the price",
    "No single bad decision. Just small, reasonable-looking favours that the next order inherits.",
    f"""
<div class="st6 card">
  <div class="pl6">{sts}<div class="fl6" style="bottom:{(FLOOR - lo6) / (hi6 - lo6) * 100:.0f}%"><span>Margin floor {rs(FLOOR)}</span></div></div>
</div>
<div class="gd6">
  <div class="gc6 card"><div class="ic g">{icon("shield", 20)}</div><div><b>Margin floor</b><span>Every exception has to clear it</span></div></div>
  <div class="gc6 card"><div class="ic g">{icon("user-check", 20)}</div><div><b>Approval below tier</b><span>A manager signs off, with a reason</span></div></div>
  <div class="gc6 card"><div class="ic g">{icon("scan-search", 20)}</div><div><b>Review what's charged</b><span>Effective price per customer, not the price on paper</span></div></div>
</div>
""",
    css=SHARED + """
.st6{position:absolute;left:0;top:0;bottom:0;width:960px;padding:24px 24px 18px}
.pl6{position:relative;height:100%;border-bottom:2px solid #c3c8d6}
.sp6{position:absolute;bottom:0;width:calc(20% - 10px);border-radius:12px 12px 0 0;padding:12px 12px;display:flex;flex-direction:column;justify-content:flex-end;gap:4px;box-sizing:border-box}
.sp6 b{font-size:22px}.sp6 span{font-size:14px;font-weight:700;color:var(--ink);line-height:1.25}.sp6 em{font-style:normal;font-size:12px;color:var(--mute)}
.sp6.p{background:var(--p100)}.sp6.p b{color:var(--p700)}.sp6.a{background:var(--amber-bg);border:1px solid #f3dc9b}.sp6.a b{color:var(--amber)}.sp6.rd{background:var(--red-bg);border:1px solid var(--red-line)}.sp6.rd b{color:var(--red)}
.fl6{position:absolute;left:-8px;right:-8px;border-top:3px dashed var(--ink);z-index:2}
.fl6 span{position:absolute;right:0;top:-30px;font-size:14px;font-weight:700;color:var(--ink);background:#fff;border-radius:6px;padding:2px 8px}
.gd6{position:absolute;left:984px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.gc6{flex:1;display:flex;align-items:center;gap:14px;padding:0 18px;border-left:4px solid var(--green)}
.gc6 .ic{width:44px;height:44px;border-radius:12px}.gc6 b{display:block;font-size:18px;color:var(--ink)}.gc6 span{font-size:14px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 7 annual review board: tier assignments and effective price
REV = [("Acme Plant Services", "Tier 2", 16.42, 15.60, "+4%", "On time", "Reset to tier price", "a"), ("Kiran Fabricators", "Standard", 18.00, 17.95, "+72%", "On time", "Move up to Tier 2", "g"), ("Delta Pumps", "Tier 2", 16.42, 16.40, "−18%", "5 late", "Move down to Standard", "rd"), ("Rao Engineering", "Tier 2 · 500+", 15.55, 15.52, "+6%", "On time", "No change", "sl"), ("Nair Tools", "Tier 2", 16.42, 16.38, "+2%", "On time", "No change", "sl")]
rv = ""
for n, tr, paper, eff, vol, pay, rec, c in REV:
    gap = (eff - paper) / paper * 100
    rv += f'<div class="rr7"><b>{n}</b><span>{tr}</span><span class="mono">{rs(paper)}</span><span class="mono {"bad" if gap < -2 else ""}">{rs(eff)}</span><span class="mono">{vol}</span><span class="{"bad" if "late" in pay else ""}">{pay}</span><em class="chip {c}">{rec}</em></div>'
P(
    "annual-pricing-review",
    "Renewing and reviewing repeat-buyer pricing",
    "Review tiers and real prices at least once a year",
    "Compare what each customer is actually charged with their tier, and move tiers both ways when the numbers change.",
    f"""
<div class="win rb7">
  <div class="wb"><i></i><i></i><i></i><span>Annual pricing review · bearings and fasteners</span></div>
  <div class="bb7">
    <div class="hh7"><span>Customer</span><span>Tier</span><span>Tier price</span><span>Avg charged</span><span>Volume, 12 mo</span><span>Payments</span><span>Decision</span></div>
    {rv}
  </div>
</div>
""",
    css=SHARED + """
.rb7{position:absolute;inset:0;display:flex;flex-direction:column}
.bb7{flex:1;padding:8px 24px 12px;display:flex;flex-direction:column}
.hh7,.rr7{display:grid;grid-template-columns:1.6fr .8fr .9fr .9fr .9fr .8fr 1.4fr;align-items:center;gap:10px}
.hh7{padding:10px 0;border-bottom:1px solid var(--line)}.hh7 span{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint)}
.rr7{flex:1;border-bottom:1px solid var(--line);font-size:16px;color:var(--body)}.rr7:last-child{border-bottom:none}.rr7 b{color:var(--ink);font-size:17px}
.rr7 .bad{color:var(--red);font-weight:700}
.rr7 .chip{font-style:normal;font-size:14px;padding:4px 12px}
""",
    foot="Illustrative review",
)

# ---------------------------------------------------------------- 8 Nova Core: line-level resolution + drift tracking
RES = [("List price", rs(LIST), "sl"), ("Customer tier · Tier 2", "−4%", "p"), ("Volume break · 100–499", "−5%", "p"), ("Standing agreement · 150–250 a month", rs(STAND), "g"), ("Margin floor check", "Passes", "g")]
hist = [16.42, 15.90, 15.90, 15.90, 15.90, 15.90, 15.90, 15.90]
P(
    "nova-core-repeat-pricing",
    "How Nova Core supports repeat-buyer pricing",
    "The right repeat price on every line, every time",
    "Tier, volume and standing rates resolve on each line. Floors apply and every price charged is tracked.",
    f"""
<div class="win ql8">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · Quote Q-3318 · Acme Plant Services</span></div>
  <div class="qb8">
    <div class="ln8"><span>{SKU} · 200 units</span><b class="mono">{rs(STAND)}</b></div>
    {"".join(f'<div class="rs8 {c}"><span>{icon("corner-down-right", 14)} {a}</span><b class="mono">{b}</b></div>' for a, b, c in RES)}
    <div class="hx8">{"".join(f'<em class="chip {c}">{x}</em>' for x, c in [("Last 6 orders at " + rs(STAND), "g"), ("Standing rate review · 1 Jun", "p"), ("No rep recalculation", "sl")])}</div>
    <div class="qx8"><span>200 units × {rs(STAND)}</span><span>Tier 2 + 100–499 would be {rs(price(4, 5))}</span></div>
    <div class="tt8"><span>Line total</span><b class="mono">{rs(STAND * 200)}</b></div>
  </div>
</div>
<div class="win hs8">
  <div class="wb"><i></i><i></i><i></i><span>Price history · effective vs policy</span></div>
  <div class="hb8">
    {"".join(f'<div class="cu8"><div><b>{n}</b><span>{s}</span></div><svg viewBox="0 0 160 40"><polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3"/></svg><em class="chip {c}">{lab}</em></div>' for n, s, pts, col, c, lab in [("Acme Plant Services", "6205-2RS", "0,10 23,22 46,22 69,22 92,22 115,22 138,22 160,22", "#12a27e", "g", "On policy"), ("Delta Pumps", "M10 hex bolt", "0,8 23,12 46,14 69,20 92,24 115,28 138,32 160,36", "#e5484d", "rd", "Drift alert"), ("Nair Tools", "V-belt B-52", "0,20 23,20 46,18 69,20 92,20 115,19 138,20 160,20", "#12a27e", "g", "On policy")])}
  </div>
</div>
""",
    css=SHARED + """
.ql8{position:absolute;left:0;top:0;bottom:0;width:760px;display:flex;flex-direction:column}
.qb8{flex:1;padding:16px 24px;display:flex;flex-direction:column;gap:8px}
.ln8{display:flex;justify-content:space-between;font-size:20px;color:var(--ink);border-bottom:2px solid var(--ink);padding-bottom:10px}.ln8 b{font-size:22px;color:var(--p700)}
.rs8{display:flex;justify-content:space-between;align-items:center;font-size:16px;color:var(--body);border-bottom:1px solid var(--line);padding:7px 0}
.rs8 span{display:flex;align-items:center;gap:8px}.rs8 svg{color:var(--faint)}.rs8 b{font-size:16px}
.rs8.g b{color:var(--green)}.rs8.p b{color:var(--p700)}
.qx8{display:flex;justify-content:space-between;font-size:14px;color:var(--mute);border-top:1px dashed var(--line);padding-top:12px;margin-top:auto}
.hx8{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}.hx8 .chip{font-style:normal;font-size:14px;padding:4px 12px}
.tt8{margin-top:auto;display:flex;justify-content:space-between;align-items:baseline}.tt8 span{font-size:15px;color:var(--mute)}.tt8 b{font-size:26px;color:var(--ink)}
.hs8{position:absolute;left:784px;right:0;top:0;bottom:0;display:flex;flex-direction:column}
.hb8{flex:1;padding:8px 22px;display:flex;flex-direction:column}
.cu8{flex:1;display:flex;align-items:center;gap:14px;border-bottom:1px solid var(--line)}.cu8:last-child{border-bottom:none}
.cu8 b{display:block;font-size:17px;color:var(--ink)}.cu8 span{font-size:14px;color:var(--mute)}
.cu8 svg{width:150px;height:40px;margin-left:auto}.cu8 .chip{font-style:normal;font-size:13px;padding:3px 10px;width:96px;justify-content:center}
""",
)
