import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# Suppliers and outside systems are drawn in neutral slate with no logos; Buyience in purple.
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

# ---------------------------------------------------------------- 0 hero: a typo upstream comes out as a confident margin
P(
    "upstream-of-every-price",
    "Supplier management for distributors",
    "Your supplier process is upstream of every price",
    "A wrong cost doesn’t fail loudly. It flows downstream and comes out as a healthy-looking margin.",
    f"""
<svg class="pipe" width="1424" height="520" viewBox="0 0 1424 520">
  <line x1="0" y1="250" x2="1424" y2="250" stroke="#ddd5fc" stroke-width="34" stroke-linecap="round"/>
  <line x1="0" y1="250" x2="1424" y2="250" stroke="#b39bf7" stroke-width="6" stroke-dasharray="18 22"/>
  <line x1="530" y1="250" x2="1424" y2="250" stroke="#e5484d" stroke-width="6" stroke-dasharray="18 22" opacity=".7"/>
</svg>
<div class="card nd">
  <div class="tag n">{icon("receipt", 15)} Supplier invoice</div>
  <div class="doc"><div class="dr"><span>M10 hex bolt</span><b class="mono">₹38.20</b></div><div class="dr"><span>Qty</span><b class="mono">5,000</b></div><div class="dr"><span>Terms</span><b>Net 45</b></div></div>
  <div class="hl">{icon("arrow-down", 16)} the real unit cost</div>
</div>
<div class="card nd typo">
  <div class="tag rd">{icon("keyboard", 15)} Typed into the cost field</div>
  <div class="big mono">₹36.20</div>
  <div class="sb">invoice said <b class="mono">₹38.20</b></div>
  <div class="drip"><svg width="40" height="56" viewBox="0 0 40 56"><path d="M20 2 C28 18 36 28 36 38 A16 16 0 0 1 4 38 C4 28 12 18 20 2 Z" fill="#e5484d"/></svg><span>one digit off, by hand, weeks late</span></div>
</div>
<div class="card nd">
  <div class="tag n">{icon("shield", 15)} Margin floor</div>
  <div class="big mono n">₹41.60</div>
  <div class="fm"><span class="mono">₹36.20 ÷ (1 − 13%)</span><small>13% minimum margin</small></div>
  <small>computed on the typed cost, with confidence</small>
</div>
<div class="card nd qt">
  <div class="tag g">{icon("file-text", 15)} Quote at ₹44.40</div>
  <div class="ok">{icon("circle-check", 22)} Margin <b class="mono">18.5%</b></div>
  <div class="dr"><span>Price</span><b class="mono">₹44.40</b></div>
  <div class="dr"><span>Cost used</span><b class="mono">₹36.20</b></div>
  <div class="real">{icon("triangle-alert", 18)} Real margin <b class="mono">14.0%</b></div>
</div>
""",
    css=SHARED + """
.pipe{position:absolute;inset:0}
.nd{position:absolute;top:60px;width:300px;height:380px;padding:20px 22px;display:flex;flex-direction:column;gap:14px}
.nd:nth-of-type(1){left:0}.nd:nth-of-type(2){left:375px}.nd:nth-of-type(3){left:750px}.nd:nth-of-type(4){left:1124px}
.nd small{margin-top:auto;font-size:15px;color:var(--mute)}
.doc{display:flex;flex-direction:column;gap:2px}
.dr{display:flex;justify-content:space-between;border-bottom:1px solid var(--line);padding:10px 0;font-size:17px;color:var(--ink)}
.hl{margin-top:auto;display:flex;gap:6px;align-items:center;font-size:15px;font-weight:600;color:var(--green);background:var(--green-bg);border-radius:10px;padding:8px 12px}.sb{font-size:16px;color:var(--mute)}.sb b{color:var(--ink)}.fm{display:flex;flex-direction:column;gap:4px;background:#f6f7fa;border:1px solid #dde1ea;border-radius:12px;padding:12px 14px}.fm span{font-size:18px;color:var(--ink)}.fm small{margin-top:0!important}
.typo{border:2px solid var(--red-line);background:#fffafa}
.big{font-size:52px;font-weight:700;color:var(--red);line-height:1.1}.big.n{color:#4b5470}
.drip{margin-top:auto;display:flex;gap:12px;align-items:center;font-size:15px;color:var(--red);font-weight:600}
.qt{border:2px solid var(--green-line)}
.ok{display:flex;gap:10px;align-items:center;font-size:22px;color:var(--green);font-weight:700;background:var(--green-bg);border-radius:14px;padding:14px 16px}
.ok b{font-size:26px}
.real{margin-top:auto;display:flex;gap:8px;align-items:center;font-size:16px;color:var(--red);font-weight:600;border:2px dashed var(--red-line);border-radius:12px;padding:10px 12px}
.real b{font-size:18px}
""",
)

# ---------------------------------------------------------------- 1 the dependency staircase
steps = [
    ("contact", "Supplier records", "price, MOQ, lead time, terms"),
    ("file-plus", "Purchase orders", "PO dates and origin"),
    ("package-check", "Receiving match", "true qty and cost"),
    ("refresh-ccw", "Cost into pricing", "current cost in floors"),
    ("timer", "Measured lead times", "the real spread"),
    ("calculator", "Reorder points", "buy signals on real inputs"),
    ("trophy", "Supplier performance", "rankings for renewals"),
]
blocks = "".join(
    f'<div class="st" style="height:{150 + i * 48}px"><span class="sn">{i + 1}</span><div class="si">{icon(ic, 22)}</div><b>{t}</b><small>{icon("arrow-right", 13)} {g}</small></div>'
    for i, (ic, t, g) in enumerate(steps)
)
P(
    "dependency-order",
    "Why the sequence matters",
    "Automate in dependency order, not pain order",
    "Each step produces the data the next one needs. Out of order, you get automation that is precise and wrong.",
    f"""
<svg class="arc" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M100 360 C320 0 900 -20 1110 120" stroke="#e5484d" stroke-width="4" stroke-dasharray="12 10" fill="none"/>
  <path d="M1096 106 L1112 122 L1090 128" stroke="#e5484d" stroke-width="4" fill="none" stroke-linecap="round"/>
</svg>
<div class="cut"><span>{icon("circle-x", 18)}</span>Start with reorder points: confident buy signals on quoted lead times</div>
<div class="stairs">{blocks}</div>
""",
    css=SHARED + """
.arc{position:absolute;inset:0;z-index:2;pointer-events:none}
.cut{position:absolute;left:330px;top:8px;z-index:3;display:flex;gap:8px;align-items:center;background:#fff;border:2px solid var(--red-line);color:var(--red);font-weight:700;font-size:16px;border-radius:999px;padding:8px 16px}
.stairs{position:absolute;inset:0;display:flex;gap:10px;align-items:flex-end}
.st{flex:1;position:relative;background:#fff;border:2px solid var(--p200);border-radius:18px 18px 6px 6px;padding:16px 14px;display:flex;flex-direction:column;gap:8px;box-shadow:0 8px 20px rgba(27,19,64,.05)}
.st:nth-child(1){background:var(--p50);border-color:var(--p300)}
.sn{position:absolute;right:14px;top:12px;font-size:28px;font-weight:800;color:var(--p200)}
.si{width:40px;height:40px;border-radius:10px;background:var(--p100);color:var(--p700);display:flex;align-items:center;justify-content:center}
.st b{font-size:18px;line-height:1.2;color:var(--ink)}
.st small{display:flex;gap:4px;align-items:flex-start;font-size:14px;line-height:1.3;color:var(--green);font-weight:600}.st small svg{flex:none;margin-top:2px}
""",
)

# ---------------------------------------------------------------- 2 one supplier record from four scattered sources
srcs = [("calculator", "Accounting system", "prices, payment terms"), ("mail", "Inbox", "quoted lead times"), ("sheet", "Spreadsheet", "MOQs, contacts"), ("brain", "One person’s memory", "who to call, what slips")]
fields = [
    ("Product", "M10 hex bolt, zinc", None),
    ("Price", "₹36.90 / unit", "read by the 3-way match"),
    ("Minimum order", "5,000 units", "read by PO creation"),
    ("Lead time (quoted)", "10 days", "read by reorder points"),
    ("Payment terms", "Net 45", None),
    ("Owner", "Purchasing lead", "keeps it current"),
]
sw = "".join(f'<path d="M340 {55 + i * 137} C440 {55 + i * 137} 440 260 540 260" stroke="#cfd4e2" stroke-width="3" fill="none"/>' for i in range(4))
P(
    "one-supplier-record",
    "Step 1 · Supplier records and terms",
    "One record per supplier, per product",
    "The unglamorous foundation. Every later step reads from it.",
    f"""
<svg class="wires" width="1424" height="520" viewBox="0 0 1424 520">{sw}<path d="M540 260 H580" stroke="#b39bf7" stroke-width="4"/></svg>
<div class="srcs">{"".join(f'<div class="card sc"><div class="ic n">{icon(i, 22)}</div><div><b>{t}</b><small>{s}</small></div></div>' for i, t, s in srcs)}</div>
<div class="win rec">
  <div class="wb"><i></i><i></i><i></i><span>Supplier A · fasteners</span></div>
  {"".join(f'<div class="fr"><span>{k}</span><b>{v}</b>{f"<em>{icon('arrow-right', 13)} {u}</em>" if u else ""}</div>' for k, v, u in fields)}
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.wires{position:absolute;inset:0}
.srcs{position:absolute;left:0;top:0;bottom:0;width:340px;display:flex;flex-direction:column;gap:14px}
.sc{flex:1;display:flex;gap:14px;align-items:center;padding:0 18px;border-style:dashed;border-color:#cfd4e2}
.sc b{display:block;font-size:18px;color:var(--ink)}.sc small{font-size:15px;color:var(--mute)}
.rec{position:absolute;left:580px;right:0;top:0;bottom:0;border:2px solid var(--p300);display:flex;flex-direction:column}
.fr{flex:1;display:grid;grid-template-columns:220px 1fr auto;align-items:center;gap:14px;padding:0 24px;border-bottom:1px solid var(--line)}
.fr:last-child{border-bottom:0}
.fr span{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.fr b{font-size:20px;color:var(--ink)}
.fr em{font-style:normal;display:flex;gap:6px;align-items:center;font-size:14px;font-weight:600;color:var(--p700);background:var(--p50);border:1px solid var(--p200);border-radius:999px;padding:4px 12px}
""",
)

# ---------------------------------------------------------------- 3 three-way match
docs = [
    ("file-text", "Purchase order", "PO-4471", [("Qty", "5,000", ""), ("Unit price", "₹36.90", ""), ("Total", "₹1,84,500", "")]),
    ("package-check", "Goods received", "GRN-2210", [("Qty", "4,800 · short 200", "bad"), ("Unit price", "—", ""), ("Checked by", "Dock team", "")]),
    ("receipt", "Supplier invoice", "INV-88310", [("Qty", "5,000", ""), ("Unit price", "₹38.20 · +₹1.30", "bad"), ("Total", "₹1,91,000", "bad")]),
]
P(
    "three-way-match",
    "Step 3 · Receiving reconciliation",
    "Catch it at the dock, not later in the margin",
    "Ordered, received and invoiced, side by side. Discrepancies get flagged instead of absorbed.",
    f"""
<div class="docs">
  {"".join(f'''<div class="card dc"><div class="dh"><div class="ic n">{icon(i, 22)}</div><div><b>{t}</b><small class="mono">{n}</small></div></div>
    <div class="dr"><span>Item</span><b>M10 hex bolt</b></div>
    {"".join(f'<div class="dr {c}"><span>{k}</span><b class="mono">{v}</b></div>' for k, v, c in rows)}</div>''' for i, t, n, rows in docs)}
</div>
<div class="res">
  <div class="rs"><div class="ic g">{icon("warehouse", 22)}</div><div><b>Stock updated to 4,800</b><small>not a phantom 5,000 that someone later promises</small></div></div>
  <div class="rs"><div class="ic a">{icon("hand", 22)}</div><div><b>Invoice held for review</b><small>price and quantity both differ from the PO</small></div></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.docs{position:absolute;left:0;right:0;top:0;height:360px;display:grid;grid-template-columns:repeat(3,1fr);gap:40px}
.dc{padding:18px 22px;display:flex;flex-direction:column}
.dh{display:flex;gap:14px;align-items:center;padding-bottom:12px;border-bottom:1px solid var(--line)}
.dh b{display:block;font-size:20px;color:var(--ink)}.dh small{font-size:14px;color:var(--mute)}
.dr{flex:1;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--line);font-size:16px;color:var(--mute);padding:0 4px}
.dr:last-child{border-bottom:0}.dr b{font-size:19px;color:var(--ink)}
.dr.bad{background:var(--red-bg);border-radius:10px;border-bottom-color:transparent;padding:0 10px}.dr.bad b{color:var(--red)}
.flag{position:absolute;display:flex;gap:6px;align-items:center;background:var(--red);color:#fff;font-weight:700;font-size:14px;border-radius:999px;padding:6px 12px;box-shadow:0 6px 14px rgba(229,72,77,.3)}
.f1{left:398px;top:150px}.f2{left:870px;top:222px}
.res{position:absolute;left:0;right:0;bottom:0;height:130px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.rs{display:flex;gap:16px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:20px;padding:0 24px}
.rs:first-child{border:2px solid var(--green-line)}.rs:last-child{border:2px solid #f3dc9b}
.rs b{display:block;font-size:20px;color:var(--ink)}.rs small{font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 4 cost into the floor: connected lane vs stale lane
def lane(cls, tagtxt, tagic, nodes, verdict):
    cells = "".join(
        f'<div class="nd2"><span>{k}</span><b class="mono">{v}</b><small>{s}</small></div>' + ('<div class="ar">' + icon("arrow-right", 22) + "</div>")
        for k, v, s in nodes
    )
    return f'<div class="lane {cls}"><div class="lt">{icon(tagic, 18)} {tagtxt}</div><div class="row">{cells}{verdict}</div></div>'


P(
    "cost-into-the-floor",
    "Step 4 · Cost flowing through to pricing",
    "A floor on stale cost approves quotes it should block",
    "Connect receiving to cost, and cost to the margin floor. Then the floor checks what you actually pay.",
    lane(
        "on",
        "Connected",
        "refresh-ccw",
        [("PO received", "₹38.20", "new supplier cost"), ("Landed cost", "₹38.20", "updated on receipt"), ("Margin floor", "₹43.90", "recalculated, 13% minimum")],
        f'<div class="vd bad2">{icon("octagon-x", 24)}<div><b>Quote at ₹43.00 blocked</b><small>below the real floor</small></div></div>',
    )
    + lane(
        "off",
        "Stale",
        "clock",
        [("Cost field", "₹36.90", "74 days old"), ("Landed cost", "₹36.90", "when someone gets round to it"), ("Margin floor", "₹42.40", "computed on old cost")],
        f'<div class="vd ok2">{icon("circle-check", 24)}<div><b>Quote at ₹43.00 approved</b><small>real margin 11.2%, under 13%</small></div></div>',
    ),
    foot="Illustrative example",
    css=SHARED + """
.lane{position:absolute;left:0;right:0;height:240px;border-radius:22px;padding:16px 22px;display:flex;flex-direction:column;gap:12px}
.lane.on{top:0;background:var(--p50);border:2px solid var(--p200)}.lane.off{bottom:0;background:#f6f7fa;border:2px dashed #cfd4e2}
.lt{display:flex;gap:8px;align-items:center;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.on .lt{color:var(--p700)}.off .lt{color:#4b5470}
.row{flex:1;display:flex;align-items:stretch;gap:8px}
.nd2{flex:1;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 18px;display:flex;flex-direction:column;justify-content:center}
.nd2 span{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.nd2 b{font-size:30px;color:var(--ink)}.nd2 small{font-size:14px;color:var(--mute)}
.on .nd2 b{color:var(--p700)}
.ar{display:flex;align-items:center;color:var(--faint)}
.vd{flex:1.25;border-radius:16px;display:flex;gap:12px;align-items:center;padding:0 18px}
.vd b{display:block;font-size:19px}.vd small{font-size:14px}
.bad2{background:#fff;border:2px solid var(--green-line);color:var(--green)}.bad2 b{color:var(--ink)}.bad2 small{color:var(--green);font-weight:600}
.ok2{background:#fff;border:2px solid var(--red-line);color:var(--red)}.ok2 b{color:var(--ink)}.ok2 small{color:var(--red);font-weight:600}
""",
)

# ---------------------------------------------------------------- 5 lead times: plan around the spread, then the reorder point
a_days = [12, 13, 14, 14, 15, 16, 13, 14, 15, 14, 12, 16]
b_days = [7, 9, 10, 11, 12, 12, 14, 8, 25, 18, 7, 11]
DX = lambda d: 40 + d * 26  # noqa: E731


def strip(days, y, col):
    seen = {}
    out = ""
    for d in days:
        k = seen.get(d, 0)
        seen[d] = k + 1
        out += f'<circle cx="{DX(d)}" cy="{y - k * 18}" r="8" fill="{col}"/>'
    lo, hi, avg = min(days), max(days), sum(days) / len(days)
    out += f'<line x1="{DX(lo)}" y1="{y + 24}" x2="{DX(hi)}" y2="{y + 24}" stroke="{col}" stroke-width="4"/>'
    out += f'<line x1="{DX(lo)}" y1="{y + 16}" x2="{DX(lo)}" y2="{y + 32}" stroke="{col}" stroke-width="4"/><line x1="{DX(hi)}" y1="{y + 16}" x2="{DX(hi)}" y2="{y + 32}" stroke="{col}" stroke-width="4"/>'
    out += f'<path d="M{DX(avg)} {y + 34} l-8 14 h16 z" fill="#1b1340"/>'
    return out


axis = "".join(f'<line x1="{DX(d)}" y1="40" x2="{DX(d)}" y2="420" stroke="#f0eef9"/><text x="{DX(d)}" y="446" text-anchor="middle" font-size="14" fill="#9a97b5" font-family="Inter">{d}</text>' for d in range(0, 31, 5))
P(
    "plan-around-the-spread",
    "Steps 5 and 6 · Lead times, then reorder points",
    "Plan around the spread, not the average",
    "Measure promised against actual per supplier. Variability, not a long average, is what causes stockouts.",
    f"""
<div class="card ch">
  <svg width="860" height="460" viewBox="0 0 860 460">
    {axis}
    <line x1="{DX(10)}" y1="30" x2="{DX(10)}" y2="420" stroke="#4b5470" stroke-width="3" stroke-dasharray="8 6"/>
    <text x="{DX(10) + 8}" y="30" font-size="14" font-weight="700" fill="#4b5470" font-family="Inter">10 days quoted</text>
    {strip(a_days, 170, "#12a27e")}{strip(b_days, 360, "#c27803")}
    <text x="{DX(17) + 10}" y="150" font-size="17" font-weight="700" fill="#12a27e" font-family="Inter">Supplier A · avg 14, range 12–16</text>
    <text x="{DX(17) + 10}" y="290" font-size="17" font-weight="700" fill="#c27803" font-family="Inter">Supplier B · avg 12, range 7–25</text>
    <text x="850" y="30" text-anchor="end" font-size="14" fill="#9a97b5" font-family="Inter">days, last 12 deliveries</text>
  </svg>
</div>
<div class="card rop">
  <div class="tag p">{icon("calculator", 15)} Reorder point, per location</div>
  <div class="bars">
    <div class="bc2"><div class="stk"><i class="sf" style="height:36px"></i><i class="us" style="height:168px"></i></div><b class="mono">680</b><small>Supplier A</small></div>
    <div class="bc2"><div class="stk"><i class="sf" style="height:156px"></i><i class="us" style="height:144px"></i></div><b class="mono">1,000</b><small>Supplier B</small></div>
  </div>
  <div class="lg2"><span><i class="us"></i>usage over lead time</span><span><i class="sf"></i>safety stock for the spread</span></div>
</div>
""",
    foot="Illustrative example · 40 units a day",
    css=SHARED + """
.ch{position:absolute;left:0;top:0;bottom:0;width:900px;padding:20px}
.rop{position:absolute;left:930px;right:0;top:0;bottom:0;padding:20px 24px;display:flex;flex-direction:column;gap:14px}
.bars{flex:1;display:flex;gap:30px;justify-content:center;align-items:flex-end}
.bc2{display:flex;flex-direction:column;align-items:center;gap:6px}
.stk{width:110px;display:flex;flex-direction:column;border-radius:12px 12px 4px 4px;overflow:hidden}
.stk i,.lg2 i{display:block}.us{background:linear-gradient(180deg,#a07cf5,#6d5df6)}.sf{background:repeating-linear-gradient(135deg,#fff8eb 0 8px,#f7e2b5 8px 16px);border:2px solid var(--amber)}
.bc2 b{font-size:24px;color:var(--ink)}.bc2 small{font-size:15px;color:var(--mute)}
.lg2{display:flex;flex-direction:column;gap:6px;font-size:14px;color:var(--mute)}.lg2 span{display:flex;gap:8px;align-items:center}.lg2 i{width:16px;height:16px;border-radius:4px}
""",
)

# ---------------------------------------------------------------- 6 supplier scorecard and the renewal conversation
rows = [
    ("Supplier A", 96, 99, [36.6, 36.9, 36.9, 36.9, 37.0], 1, "g"),
    ("Supplier C", 88, 97, [12.1, 12.2, 12.4, 12.4, 12.6], 3, "g"),
    ("Supplier B", 61, 92, [8.2, 8.9, 9.4, 9.9, 10.6], 7, "a"),
    ("Supplier D", 31, 84, [4.1, 4.6, 4.2, 5.0, 5.4], 8, "rd"),
]


def spark(vals):
    lo, hi = min(vals), max(vals)
    span = (hi - lo) or 1
    pts = " ".join(f"{6 + i * 30},{34 - (v - lo) / span * 26:.0f}" for i, v in enumerate(vals))
    rise = (vals[-1] - vals[0]) / vals[0] * 100
    col = "#12a27e" if rise < 3 else "#c27803" if rise < 15 else "#e5484d"
    return f'<svg width="132" height="40" viewBox="0 0 132 40"><polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3"/></svg><span class="mono" style="color:{col}">+{rise:.0f}%</span>'


P(
    "supplier-scorecard",
    "Step 7 · Supplier performance",
    "Rank suppliers on your own records",
    "Renewals change character when you can quote the numbers instead of a feeling.",
    f"""
<div class="win sc2">
  <div class="wb"><i></i><i></i><i></i><span>Supplier performance · last 6 months</span></div>
  <div class="hd2"><span>Supplier</span><span>On time</span><span>Fill rate</span><span>Price trend</span><span>Discrepancies</span></div>
  {"".join(f'<div class="rw2"><b>{n}</b><span class="mt"><i style="width:{o}%" class="{c}"></i><em class="mono">{o}%</em></span><span class="mono">{f}%</span><span class="sp">{spark(pv)}</span><span class="ds {c}">{d}</span></div>' for n, o, f, pv, d, c in rows)}
</div>
<div class="talk">
  <div class="bub">{icon("message-square", 22)}<span>“Your last eleven deliveries averaged <b>nine days late</b>.”</span></div>
  <div class="vs2">instead of</div>
  <div class="bub x">{icon("message-square", 22)}<span>“You always seem to run late.”</span></div>
  <div class="card late"><div class="tag rd">Supplier D · days late, last 11</div><div class="lbs"><div class="lb"><i style="height:36px"></i></div><div class="lb"><i style="height:72px"></i></div><div class="lb"><i style="height:54px"></i></div><div class="lb"><i style="height:48px"></i></div><div class="lb"><i style="height:84px"></i></div><div class="lb"><i style="height:42px"></i></div><div class="lb"><i style="height:60px"></i></div><div class="lb"><i style="height:54px"></i></div><div class="lb"><i style="height:30px"></i></div><div class="lb"><i style="height:66px"></i></div><div class="lb"><i style="height:48px"></i></div><div class="avg"><span>avg 9</span></div></div></div>
  <div class="risk">{icon("triangle-alert", 18)}<span><b>Single source:</b> 3 products only from Supplier D</span></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.sc2{position:absolute;left:0;top:0;bottom:0;width:900px;border:2px solid var(--p200)}
.hd2,.rw2{display:grid;grid-template-columns:1.1fr 1.4fr .8fr 1.4fr .9fr;gap:14px;align-items:center;padding:0 24px}
.hd2{font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--faint);padding-top:14px;padding-bottom:8px}
.rw2{height:96px;border-top:1px solid var(--line);font-size:18px;color:var(--ink)}
.rw2 b{font-size:19px}
.mt{display:flex;align-items:center;gap:10px}.mt i{display:block;height:12px;border-radius:6px;max-width:130px}
.mt i.g{background:var(--green)}.mt i.a{background:var(--amber)}.mt i.rd{background:var(--red)}.mt em{font-style:normal;font-size:16px}
.sp{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600}
.ds{width:44px;height:36px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-weight:800}
.ds.g{background:var(--green-bg);color:var(--green)}.ds.a{background:var(--amber-bg);color:var(--amber)}.ds.rd{background:var(--red-bg);color:var(--red)}
.talk{position:absolute;left:930px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:12px}
.bub{display:flex;gap:12px;align-items:flex-start;background:var(--p50);border:2px solid var(--p300);border-radius:22px 22px 22px 6px;padding:20px 22px;font-size:21px;line-height:1.35;color:var(--ink)}
.bub svg{color:var(--p700);flex:none;margin-top:3px}.bub b{color:var(--p700)}
.bub.x{background:#f6f7fa;border:2px dashed #cfd4e2;color:var(--mute)}.bub.x svg{color:#9aa3ba}
.vs2{text-align:center;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--faint)}
.late{flex:1;padding:14px 18px;display:flex;flex-direction:column;gap:8px}.late .tag{font-size:12px}
.lbs{position:relative;flex:1;display:flex;gap:8px;align-items:flex-end}.lb{flex:1}.lb i{display:block;border-radius:6px 6px 2px 2px;background:linear-gradient(180deg,#f58b8f,#e5484d)}
.avg{position:absolute;left:0;right:0;bottom:54px;border-top:2px dashed var(--ink)}.avg span{position:absolute;right:0;top:-24px;font-size:13px;font-weight:700;color:var(--ink);background:#fff;padding:0 4px}
.risk{display:flex;gap:10px;align-items:center;font-size:16px;color:var(--ink);background:var(--red-bg);border:1px solid var(--red-line);border-radius:14px;padding:14px 16px}
.risk svg{color:var(--red);flex:none}
""",
)
