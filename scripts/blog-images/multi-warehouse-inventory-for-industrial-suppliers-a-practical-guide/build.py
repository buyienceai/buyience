import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# One illustrative fastener distributor with three warehouses and one SKU: M10 hex bolts, boxes of 100.
ITEM = "M10 hex bolt, zinc · box of 100"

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

# ---------------------------------------------------------------- 0 hero: "50 in stock", but where, and is it current?
# Storefront adds up the last synced on-hand counts. Reality per warehouse:
PUNE_ON, PUNE_ALLOC = 30, 12           # counted, but 12 already allocated to open orders
CHN_SYNCED, CHN_SOLD_SINCE = 20, 9     # last sync 4 hours ago; 9 sold since
DEL_ON, DEL_TRANSIT = 0, 15            # empty shelf, 15 inbound from Pune, not received
SHOWN = PUNE_ON + CHN_SYNCED + DEL_ON
REAL = (PUNE_ON - PUNE_ALLOC) + (CHN_SYNCED - CHN_SOLD_SINCE) + DEL_ON
assert SHOWN == 50 and REAL == 29

WHS = [
    ("Pune", "map-pin", [("Counted on hand", PUNE_ON, ""), ("Allocated to open orders", -PUNE_ALLOC, "rd")], PUNE_ON - PUNE_ALLOC, "Live count", "g"),
    ("Chennai", "map-pin", [("On hand at last sync", CHN_SYNCED, ""), ("Sold since, not synced", -CHN_SOLD_SINCE, "rd")], CHN_SYNCED - CHN_SOLD_SINCE, "Synced 4 h ago", "a"),
    ("Delhi", "map-pin", [("On the shelf", DEL_ON, ""), ("Inbound from Pune, not received", DEL_TRANSIT, "sl")], DEL_ON, "Shelf empty", "sl"),
]
wh_html = ""
for name, ic, lines, free, status, tone in WHS:
    li = "".join(
        f'<div class="ln"><span>{t}</span><b class="mono {c}">{("+" if c == "sl" else "") if v >= 0 else "−"}{abs(v)}</b></div>' for t, v, c in lines
    )
    wh_html += f"""<div class="wh card"><div class="ic sl">{icon("warehouse", 24)}</div>
<div class="wn"><b>{name}</b><span class="chip {tone}">{status}</span></div>
<div class="wl">{li}</div>
<div class="wf"><em class="mono">{free}</em><span>free to promise</span></div></div>"""

P(
    "fifty-units-where",
    "Multi-warehouse inventory for industrial suppliers",
    "“50 in stock.” Where, and as of when?",
    "Add a second warehouse and one stock number turns into a question about location and timing.",
    f"""
<div class="sf win">
  <div class="wb"><i></i><i></i><i></i><span>Storefront · product page</span></div>
  <div class="sfb">
    <div class="pi">{icon("package", 44, "#6d5df6", 1.6)}</div>
    <b>{ITEM}</b>
    <div class="st">{icon("circle-check", 20)} In stock: <em class="mono">{SHOWN}</em></div>
    <small>Adds up the last on-hand count from every warehouse</small>
    <div class="sfr"><span>Delivery</span><b>1–2 days</b></div>
    <div class="sfr"><span>Ships from</span><b>Nearest warehouse</b></div>
    <div class="buy">{icon("shopping-cart", 18)} Add 40 to order</div>
  </div>
</div>
<svg class="fan" width="150" height="520" viewBox="0 0 150 520">
  <path d="M0 260 C70 260 70 86 150 86" stroke="#c9b8fa" stroke-width="3" fill="none"/>
  <path d="M0 260 L150 260" stroke="#c9b8fa" stroke-width="3" fill="none"/>
  <path d="M0 260 C70 260 70 434 150 434" stroke="#c9b8fa" stroke-width="3" fill="none"/>
  <circle cx="4" cy="260" r="7" fill="#6d5df6"/>
</svg>
<div class="whs">{wh_html}</div>
<div class="tot"><span class="chip rd">{icon("alert-triangle", 15)} Actually free to promise right now: {REAL}, not {SHOWN}</span></div>
""",
    css=SHARED + """
.sf{position:absolute;left:0;top:0;bottom:0;width:420px;display:flex;flex-direction:column}
.sfb{flex:1;padding:24px 26px;display:flex;flex-direction:column;gap:12px}
.pi{width:96px;height:96px;border-radius:18px;background:var(--p50);display:flex;align-items:center;justify-content:center}
.sfb>b{font-size:22px;line-height:1.25;color:var(--ink)}
.st{display:flex;align-items:center;gap:8px;font-size:22px;font-weight:700;color:var(--green)}.st em{font-style:normal;font-size:36px}
.sfb small{font-size:15px;color:var(--mute)}
.sfr{display:flex;justify-content:space-between;font-size:16px;border-top:1px solid var(--line);padding-top:10px}.sfr span{color:var(--mute)}.sfr b{color:var(--ink)}
.buy{margin-top:auto;display:flex;align-items:center;justify-content:center;gap:10px;background:var(--p700);color:#fff;font-size:18px;font-weight:700;border-radius:12px;height:54px}
.fan{position:absolute;left:420px;top:0}
.whs{position:absolute;left:570px;right:0;top:0;height:452px;display:flex;flex-direction:column;gap:14px}
.wh{flex:1;display:flex;align-items:center;gap:18px;padding:0 24px}
.wn{width:170px;display:flex;flex-direction:column;gap:6px}.wn b{font-size:22px;color:var(--ink)}.wn .chip{font-size:13px;padding:3px 10px}
.wl{flex:1;display:flex;flex-direction:column;gap:6px;border-left:1px solid var(--line);padding-left:20px}
.ln{display:flex;justify-content:space-between;gap:12px;font-size:16px;color:var(--body)}.ln b{color:var(--ink)}.ln b.rd{color:var(--red)}.ln b.sl{color:#4b5470}
.wf{width:150px;display:flex;flex-direction:column;align-items:flex-end}.wf em{font-style:normal;font-size:40px;font-weight:700;line-height:1;color:var(--ink)}.wf span{font-size:14px;color:var(--mute)}
.tot{position:absolute;left:570px;right:0;bottom:0;display:flex;justify-content:flex-end}.tot .chip{font-size:17px;padding:9px 16px}
""",
)

# ---------------------------------------------------------------- 1 four ways it breaks
P(
    "four-ways-it-breaks",
    "Why multi-warehouse inventory gets complicated",
    "It isn't storage. It's keeping every count in sync.",
    "When updates lag between locations, four predictable failures show up.",
    f"""
<div class="fw card">
  <span class="tag rd">{icon("circle-x", 15)} Overselling</span>
  <div class="vz">
    <div class="od"><span>Order</span><b class="mono">40</b><small>ships from Chennai</small></div>
    {icon("arrow-right", 26, "#c9b8fa")}
    <div class="bin"><div class="bf" style="height:{11 / 40 * 100:.0f}%"></div><b class="mono">11</b><small>free in Chennai</small></div>
    <div class="cap">Network total said 50. The shipping warehouse had 11: <em>29 short.</em></div>
  </div>
</div>
<div class="fw card fw-r">
  <span class="tag a">{icon("search-x", 15)} Phantom stockout</span>
  <div class="vz">
    <div class="shelf"><div class="bx"></div><div class="bx"></div><div class="bx"></div><b>Delhi shelf: 15 boxes</b></div>
    {icon("arrow-right", 26, "#c9b8fa")}
    <div class="sys"><span>System</span><b class="mono">0</b><small>receipt not posted</small></div>
    <div class="cap">Stock was there. The sale was declined anyway.</div>
  </div>
</div>
<div class="fw card fw-b">
  <span class="tag sl">{icon("file-spreadsheet", 15)} Reconciliation as a job</span>
  <div class="vz">
    <div class="shs">{"".join(f'<div class="sh">{icon("file-spreadsheet", 22, "#12a27e", 1.8)}<span>{w}.xlsx</span></div>' for w in ["Pune", "Chennai", "Delhi"])}</div>
    {icon("arrow-right", 26, "#c9b8fa")}
    <div class="who"><div class="ic sl">{icon("user", 24)}</div><small>Someone cross-checks them, every day</small></div>
    <div class="cap">Grows with every SKU and every location, and adds its own errors.</div>
  </div>
</div>
<div class="fw card fw-r fw-b">
  <span class="tag a">{icon("route", 15)} Ad hoc fulfilment</span>
  <div class="vz">
    <div class="od"><span>Order</span><b class="mono">Bengaluru</b><small>no rule set</small></div>
    {icon("arrow-right", 26, "#c9b8fa")}
    <div class="rt"><div><em class="bad">{icon("truck", 16)} Delhi</em><span class="mono">2,150 km</span></div><div><em>{icon("truck", 16)} Pune</em><span class="mono">840 km</span></div></div>
    <div class="cap">The first manager to see it ships it, not the best warehouse.</div>
  </div>
</div>
""",
    css=SHARED + """
.fw{position:absolute;left:0;top:0;width:700px;height:252px;padding:18px 24px;display:flex;flex-direction:column;gap:12px}
.fw-r{left:auto;right:0}.fw-b{top:auto;bottom:0}
.vz{flex:1;display:grid;grid-template-columns:auto auto auto 1fr;align-items:center;gap:18px}
.vz>svg{flex:none}
.od,.sys{width:150px;height:120px;border:1px solid var(--line);border-radius:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;background:var(--bg)}
.od span,.sys span{font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--faint)}
.od b,.sys b{font-size:30px;color:var(--ink);line-height:1.1}.od b.mono{font-size:24px}
.sys b{font-size:40px;color:var(--red)}
.od small,.sys small,.bin small,.who small{font-size:13px;color:var(--mute);text-align:center}
.bin{width:120px;height:120px;position:relative;border:2px solid #c3c8d6;border-top:none;border-radius:0 0 12px 12px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:6px}
.bf{position:absolute;left:0;right:0;bottom:0;background:#fbd5d6;border-radius:0 0 10px 10px}
.bin b{position:relative;font-size:28px;color:var(--red)}.bin small{position:relative}
.shelf{width:170px;height:120px;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;align-content:end;border-bottom:6px solid #c3c8d6;padding:0 8px}
.bx{height:44px;background:#f3dcb2;border:2px solid #d9b26f;border-radius:4px}
.shelf b{grid-column:1/4;font-size:14px;color:var(--ink);text-align:center;margin-bottom:4px;order:-1}
.shs{display:flex;flex-direction:column;gap:6px}
.sh{display:flex;align-items:center;gap:8px;font-size:14px;font-weight:600;color:var(--ink);background:var(--green-bg);border:1px solid var(--green-line);border-radius:8px;padding:5px 10px}
.who{width:170px;display:flex;flex-direction:column;align-items:center;gap:6px}
.rt{display:flex;flex-direction:column;gap:8px}
.rt div{display:flex;align-items:center;gap:10px;border:1px solid var(--line);border-radius:10px;padding:7px 12px;font-size:15px;color:var(--mute)}
.rt em{display:flex;align-items:center;gap:6px;font-style:normal;font-weight:700;color:var(--green);width:84px}.rt em.bad{color:var(--red)}
.cap{font-size:16px;line-height:1.4;color:var(--body)}.cap em{font-style:normal;font-weight:700;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 2 step 1: what "available" means (waterfall)
ON_HAND = 200
STEPS = [("Allocated to open orders", 60, "#e5484d"), ("Quality hold & returns", 15, "#c27803"), ("Safety stock", 25, "#8a90a8")]
ATP = ON_HAND - sum(v for _, v, _ in STEPS)
ALLOC_ONLY = ON_HAND - STEPS[0][1]
INBOUND = 40
assert ALLOC_ONLY == 140 and ATP == 100

CW, CH, BASE, TOPY = 940, 470, 410, 30
sc = (BASE - TOPY) / (ON_HAND + 20)
bars = []
x = 30
BW, GAP = 128, 50
y_top = BASE - ON_HAND * sc
bars.append(f'<rect x="{x}" y="{y_top:.1f}" width="{BW}" height="{ON_HAND * sc:.1f}" rx="8" fill="#4b5470"/>')
labels = [(x + BW / 2, y_top, f"{ON_HAND}", "On hand", "#1b1340")]
level = ON_HAND
for name, v, col in STEPS:
    nx = x + BW + GAP
    bars.append(f'<line x1="{x + BW}" x2="{nx}" y1="{BASE - level * sc:.1f}" y2="{BASE - level * sc:.1f}" stroke="#c3c8d6" stroke-dasharray="5 5" stroke-width="2"/>')
    x = nx
    top = BASE - level * sc
    bars.append(f'<rect x="{x}" y="{top:.1f}" width="{BW}" height="{v * sc:.1f}" rx="8" fill="{col}"/>')
    labels.append((x + BW / 2, top, f"−{v}", name, col))
    level -= v
nx = x + BW + GAP
bars.append(f'<line x1="{x + BW}" x2="{nx}" y1="{BASE - level * sc:.1f}" y2="{BASE - level * sc:.1f}" stroke="#c3c8d6" stroke-dasharray="5 5" stroke-width="2"/>')
x = nx
bars.append(f'<rect x="{x}" y="{BASE - ATP * sc:.1f}" width="{BW}" height="{ATP * sc:.1f}" rx="8" fill="#12a27e"/>')
labels.append((x + BW / 2, BASE - ATP * sc, f"{ATP}", "Available to promise", "#12a27e"))
wf_svg = "".join(bars) + f'<line x1="0" x2="{CW}" y1="{BASE}" y2="{BASE}" stroke="#c3c8d6" stroke-width="2"/>'
for cx, ty, num, name, col in labels:
    wf_svg += f'<text x="{cx:.0f}" y="{ty - 12:.0f}" text-anchor="middle" font-size="26" font-weight="700" fill="{col}" font-family="JetBrains Mono">{num}</text>'
lab_html = "".join(
    f'<div class="wl2" style="left:{cx - 80:.0f}px">{name}</div>' for cx, _, _, name, _ in labels
)
P(
    "what-available-means",
    "Step 1: Decide what “available” actually means",
    "On hand is not the number to sell from",
    f"One warehouse, one SKU: {ON_HAND} boxes on the shelf, {ATP} you can actually promise.",
    f"""
<div class="wf card">
  <svg width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}">{wf_svg}</svg>
  {lab_html}
</div>
<div class="vw">
  <div class="v card bad"><span class="tag rd">{icon("circle-x", 15)} On-hand view quotes</span><b class="mono">{ON_HAND}</b><small>Oversells everything already promised</small></div>
  <div class="v card mid"><span class="tag a">{icon("alert-triangle", 15)} Allocations-only view quotes</span><b class="mono">{ALLOC_ONLY}</b><small>Still sells held and safety stock</small></div>
  <div class="v card ok"><span class="tag g">{icon("circle-check", 15)} Available to promise</span><b class="mono">{ATP}</b><small>The number every quote and listing uses</small></div>
  <div class="ib">{icon("truck", 16)} +{INBOUND} inbound from Pune: not counted until received</div>
</div>
""",
    css=SHARED + """
.wf{position:absolute;left:0;top:0;bottom:0;width:980px;padding:6px 20px 0}
.wf svg{position:absolute;left:20px;top:0}
.wl2{position:absolute;top:438px;width:160px;margin-left:20px;text-align:center;font-size:15px;font-weight:600;line-height:1.25;color:var(--body)}
.vw{position:absolute;left:1004px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:12px}
.v{flex:1;padding:0 20px;display:flex;flex-direction:column;justify-content:center;gap:2px}
.v b{font-size:40px;line-height:1.1;color:var(--ink)}.v small{font-size:14px;color:var(--mute)}
.v.bad b{color:var(--red);text-decoration:line-through;text-decoration-thickness:3px}.v.mid b{color:var(--amber)}.v.ok{border:2px solid var(--green-line)}.v.ok b{color:var(--green)}
.ib{display:flex;align-items:center;gap:8px;font-size:14px;font-weight:600;color:#4b5470;background:#eef0f5;border:1px dashed #c3c8d6;border-radius:12px;padding:10px 14px}
""",
)

# ---------------------------------------------------------------- 3 step 2: fulfilment rules cascade
QTY = 120
CHN_FREE, PUNE_FREE = 80, 150
SPLIT, SINGLE = 2950, 2100
assert CHN_FREE < QTY <= PUNE_FREE and SPLIT > SINGLE
RULES = [
    ("shield-check", "Override for this customer?", "No contract warehouse set", "skip", "sl"),
    ("map-pin", "Nearest warehouse with the full quantity?", f"Chennai, 340 km: {CHN_FREE} free, needs {QTY}", "no", "rd"),
    ("boxes", "Next nearest with the full quantity", f"Pune, 840 km: {PUNE_FREE} free", "yes", "g"),
    ("indian-rupee", "Cheaper to split?", f"Chennai {CHN_FREE} + Pune {QTY - CHN_FREE}: ₹{SPLIT:,} vs ₹{SINGLE:,} from Pune", "no", "rd"),
]
rule_html = ""
for i, (ic, q, a, res, tone) in enumerate(RULES):
    mark = {"skip": "Skip", "no": "No", "yes": "Yes"}[res]
    rule_html += f"""<div class="rl card"><span class="rn mono">{i + 1}</span><div class="ic {tone if tone != 'rd' else 'sl'}">{icon(ic, 22)}</div>
<div class="rq"><b>{q}</b><span>{a}</span></div><span class="chip {tone}">{mark}</span></div>"""
P(
    "fulfilment-rules",
    "Step 2: Set clear fulfilment logic per warehouse",
    "Every order runs the same rules, automatically",
    "Proximity, stock level, cost and overrides, checked in a fixed order instead of by whoever sees the order first.",
    f"""
<div class="oc card">
  <span class="tag p">{icon("clipboard-list", 15)} Incoming order</span>
  <b class="mono">SO-2291</b>
  <div class="kv"><span>Ship to</span><b>Bengaluru</b></div>
  <div class="kv"><span>Item</span><b>M10 hex bolt</b></div>
  <div class="kv"><span>Quantity</span><b class="mono">{QTY} boxes</b></div>
  <div class="kv"><span>Service</span><b>Standard</b></div>
  <div class="wls">
    <span class="tag sl">{icon("warehouse", 14)} Warehouses</span>
    <div><em>Chennai</em><span class="mono">340 km</span><b class="mono">{CHN_FREE}</b></div>
    <div><em>Pune</em><span class="mono">840 km</span><b class="mono">{PUNE_FREE}</b></div>
    <div><em>Delhi</em><span class="mono">2,150 km</span><b class="mono">30</b></div>
  </div>
</div>
<div class="rls">{rule_html}</div>
<div class="res card">
  <div class="ic g">{icon("truck", 26)}</div>
  <span class="tag g">Ships from</span>
  <b>Pune</b>
  <small>One shipment, {QTY} boxes, ₹{SINGLE:,} freight</small>
  <div class="same">{icon("refresh-cw", 14)} Same answer for every order like it</div>
</div>
""",
    css=SHARED + """
.oc{position:absolute;left:0;top:0;bottom:0;width:300px;padding:22px;display:flex;flex-direction:column;gap:12px}
.oc>b{font-size:26px;color:var(--ink)}
.kv{display:flex;justify-content:space-between;border-top:1px solid var(--line);padding-top:10px;font-size:16px}.kv span{color:var(--mute)}.kv b{color:var(--ink)}
.wls{margin-top:auto;background:var(--bg);border-radius:12px;padding:12px 14px;display:flex;flex-direction:column;gap:7px}
.wls div{display:grid;grid-template-columns:1fr 78px 36px;font-size:15px;color:var(--mute)}.wls em{font-style:normal;color:var(--ink);font-weight:600}.wls b{text-align:right;color:var(--green)}
.rls{position:absolute;left:330px;right:330px;top:0;bottom:0;display:flex;flex-direction:column;gap:12px}
.rl{flex:1;display:flex;align-items:center;gap:14px;padding:0 18px}
.rn{width:28px;font-size:16px;font-weight:700;color:var(--faint)}
.rq{flex:1;display:flex;flex-direction:column;gap:2px}.rq b{font-size:17px;color:var(--ink)}.rq span{font-size:15px;color:var(--mute)}
.rl .chip{font-size:14px;padding:4px 12px}
.res{position:absolute;right:0;top:0;bottom:0;width:300px;padding:26px 22px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;text-align:center;border:2px solid var(--green-line)}
.res>b{font-size:44px;color:var(--ink);line-height:1}.res small{font-size:15px;color:var(--mute)}
.same{margin-top:14px;display:flex;align-items:center;gap:8px;font-size:14px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:10px;padding:8px 12px}
""",
    foot="Illustrative example · distances by road",
)

# ---------------------------------------------------------------- 4 step 3: live stock in quoting
EXPORT, TAKEN = 140, 78
LIVE_PUNE = EXPORT - TAKEN
LIVE_CHN = 80
WANT = 120
assert LIVE_PUNE == 62 and LIVE_PUNE + LIVE_CHN >= WANT and WANT - LIVE_PUNE == 58
P(
    "quote-on-live-stock",
    "Step 3: Real-time visibility in quoting and sales",
    "Quote from live stock, not this morning's export",
    "The warehouse team knows what's where. The rep building the quote needs to know it too, at that moment.",
    f"""
<div class="qt win">
  <div class="wb"><i></i><i></i><i></i><span>Quote Q-7710 · built 14:32 from the 09:00 export</span></div>
  <div class="qb">
    <div class="qr hd"><span>Item</span><span>Qty</span><span>Pune stock</span><span>Promise</span></div>
    <div class="qr"><span>M10 hex bolt</span><b class="mono">{WANT}</b><b class="mono">{EXPORT}</b><span class="chip g">Next day</span></div>
    <div class="qr"><span>M10 flat washer</span><b class="mono">{WANT}</b><b class="mono">460</b><span class="chip g">Next day</span></div>
    <div class="qr"><span>M10 hex nut</span><b class="mono">{WANT}</b><b class="mono">380</b><span class="chip g">Next day</span></div>
    <div class="ev">{icon("clock", 16)} Since 09:00 two orders took <b class="mono">{TAKEN}</b> boxes from Pune</div>
    <div class="out bad">{icon("circle-x", 20)}<div><b>Pune has {LIVE_PUNE}. The quote promised {WANT}.</b><span>{WANT - LIVE_PUNE} boxes short and a missed delivery date</span></div></div>
  </div>
</div>
<div class="vs">vs</div>
<div class="qt win ok">
  <div class="wb"><i></i><i></i><i></i><span>Quote Q-7710 · live available to promise, 14:32</span></div>
  <div class="qb">
    <div class="qr hd"><span>Item</span><span>Qty</span><span>ATP now</span><span>Ships from</span></div>
    <div class="qr"><span>M10 hex bolt</span><b class="mono">{LIVE_PUNE}</b><b class="mono">{LIVE_PUNE}</b><span class="chip p">Pune</span></div>
    <div class="qr"><span>M10 hex bolt</span><b class="mono">{WANT - LIVE_PUNE}</b><b class="mono">{LIVE_CHN}</b><span class="chip p">Chennai</span></div>
    <div class="qr"><span>M10 flat washer</span><b class="mono">{WANT}</b><b class="mono">412</b><span class="chip p">Pune</span></div>
    <div class="qr"><span>M10 hex nut</span><b class="mono">{WANT}</b><b class="mono">351</b><span class="chip p">Pune</span></div>
    <div class="out good">{icon("circle-check", 20)}<div><b>{WANT} boxes, split across two warehouses</b><span>Promise date set from where it really ships</span></div></div>
  </div>
</div>
""",
    css=SHARED + """
.qt{position:absolute;left:0;top:0;bottom:0;width:650px;display:flex;flex-direction:column}
.qt.ok{left:auto;right:0;border:2px solid var(--green-line)}
.qb{flex:1;padding:18px 22px;display:flex;flex-direction:column;gap:12px}
.qr{display:grid;grid-template-columns:1.6fr .7fr 1fr 1fr;align-items:center;font-size:17px;color:var(--ink);border-bottom:1px solid var(--line);padding:10px 0}
.qr.hd{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--faint);padding-top:0}
.qr .chip{font-size:14px;padding:4px 12px}
.ev{display:flex;align-items:center;gap:8px;font-size:16px;color:var(--amber);font-weight:600;background:var(--amber-bg);border-radius:10px;padding:10px 14px}
.out{margin-top:auto;display:flex;gap:12px;align-items:flex-start;border-radius:12px;padding:14px 16px}
.out b{display:block;font-size:18px;color:var(--ink)}.out span{font-size:15px}
.out.bad{background:var(--red-bg);border:1px solid var(--red-line);color:var(--red)}
.out.good{background:var(--green-bg);border:1px solid var(--green-line);color:var(--green)}
.vs{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:64px;height:64px;border-radius:50%;background:#fff;border:1px solid var(--line);display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:800;color:var(--faint)}
""",
)

# ---------------------------------------------------------------- 5 step 4: transfers as their own state
P_START, C_START, MOVE = 300, 40, 100
STAGES = [
    ("Transfer started", "clipboard-list", P_START - MOVE, MOVE, C_START, "Pune drops at once, before pickup"),
    ("On the road", "truck", P_START - MOVE, MOVE, C_START, "Visible as in transit, sold by no one"),
    ("On the dock", "package", P_START - MOVE, MOVE, C_START, "Arrived is not counted"),
    ("Received & counted", "package-check", P_START - MOVE, 0, C_START + MOVE, "Now Chennai can sell it"),
]
for _, _, a, b, c, _ in STAGES:
    assert a + b + c == P_START + C_START
MAXV = P_START
def scene(i):
    def bld(x, lbl):
        return (f'<path d="M{x} 86 L{x} 44 L{x + 40} 26 L{x + 80} 44 L{x + 80} 86 Z" fill="#f3f1fd" stroke="#8662f2" stroke-width="2.5"/>'
                f'<rect x="{x + 26}" y="58" width="28" height="28" fill="#fff" stroke="#8662f2" stroke-width="2"/>'
                f'<text x="{x + 40}" y="108" text-anchor="middle" font-size="13" font-weight="700" fill="#4b5470" font-family="Inter">{lbl}</text>')
    def boxes(x, y, col="#f3dcb2", ln="#d9b26f"):
        return "".join(f'<rect x="{x + dx}" y="{y + dy}" width="16" height="14" rx="2" fill="{col}" stroke="{ln}" stroke-width="1.5"/>' for dx, dy in [(0, 0), (18, 0), (9, -15)])
    s = '<line x1="10" x2="280" y1="87" y2="87" stroke="#c3c8d6" stroke-width="3"/>' + bld(6, "Pune") + bld(204, "Chennai")
    if i == 0:
        s += boxes(92, 72) + '<text x="110" y="40" text-anchor="middle" font-size="12" font-weight="700" fill="#c27803" font-family="Inter">picking</text>'
    elif i == 1:
        s += '<rect x="112" y="54" width="44" height="30" rx="4" fill="#c27803"/><rect x="156" y="64" width="20" height="20" rx="3" fill="#e0a43c"/>'
        s += '<circle cx="124" cy="86" r="6" fill="#1b1340"/><circle cx="166" cy="86" r="6" fill="#1b1340"/>'
    elif i == 2:
        s += boxes(160, 72) + '<text x="178" y="40" text-anchor="middle" font-size="12" font-weight="700" fill="#c27803" font-family="Inter">not counted</text>'
    else:
        s += boxes(231, 70, "#c6ecdf", "#12a27e")
    return f'<svg class="scn" width="310" height="124" viewBox="0 0 290 116">{s}</svg>'


st_html = ""
for i, (t, ic, pune, tr, chn, note) in enumerate(STAGES):
    def bar(v, col, lbl):
        return f'<div class="br"><span>{lbl}</span><div class="tk"><i style="width:{v / MAXV * 100:.0f}%;background:{col}"></i></div><b class="mono">{v}</b></div>'
    st_html += f"""<div class="sg card{' done' if i == 3 else ''}">
<div class="sh2"><div class="ic {'g' if i == 3 else 'p'}">{icon(ic, 24)}</div><div><em class="mono">{i + 1}</em><b>{t}</b></div></div>
{scene(i)}{bar(pune, "#8662f2", "Pune ATP")}{bar(tr, "#c27803", "In transit")}{bar(chn, "#12a27e" if i == 3 else "#cfd3e0", "Chennai ATP")}
<small>{note}</small></div>"""
P(
    "in-transit-is-its-own-state",
    "Step 4: Handle transfers deliberately",
    "Stock on a truck belongs to neither warehouse",
    f"Moving {MOVE} boxes from Pune to Chennai: in transit is tracked as its own state until the count is done.",
    f"""
<div class="road"><svg width="1424" height="40" viewBox="0 0 1424 40"><line x1="40" x2="1384" y1="20" y2="20" stroke="#c9b8fa" stroke-width="4" stroke-dasharray="14 10"/></svg></div>
<div class="sgs">{st_html}</div>
<div class="nt"><span class="chip sl">{icon("boxes", 15)} Network total stays {P_START + C_START} throughout: nothing counted twice, nothing lost</span></div>
""",
    css=SHARED + """
.road{position:absolute;left:0;right:0;top:44px;display:none}
.sgs{position:absolute;left:0;right:0;top:0;height:456px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.sg{position:relative;padding:20px 20px 18px;display:flex;flex-direction:column;gap:20px}
.sg.done{border:2px solid var(--green-line)}
.sh2{display:flex;align-items:center;gap:12px}.sh2 em{display:block;font-style:normal;font-size:13px;font-weight:700;color:var(--faint)}.sh2 b{font-size:19px;color:var(--ink)}
.br{display:grid;grid-template-columns:96px 1fr 46px;align-items:center;gap:10px;font-size:14px;color:var(--mute)}
.br b{font-size:17px;color:var(--ink);text-align:right}
.tk{height:22px;background:#f1f2f6;border-radius:999px;overflow:hidden}.tk i{display:block;height:100%;border-radius:999px}
.scn{align-self:center;margin:4px 0 10px}
.sg small{margin-top:auto;font-size:15px;line-height:1.35;color:var(--body);background:var(--bg);border-radius:10px;padding:10px 12px}
.nt{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:center}
""",
)

# ---------------------------------------------------------------- 6 step 5: reorder points per location (tanks)
TANKS = [  # name, weekly demand, lead weeks, safety, on hand now
    ("Pune", 420, 2, 180, 640),
    ("Chennai", 180, 2, 90, 430),
    ("Delhi", 60, 3, 40, 520),
]
BLANKET = 500
TMAX = 1200
rps = []
for n, d, lw, ss, oh in TANKS:
    rp = d * lw + ss
    rps.append(rp)
assert rps == [1020, 450, 220]
TH = 380
tank_html = ""
for (n, d, lw, ss, oh), rp in zip(TANKS, rps):
    lvl = oh / TMAX * TH
    rpy = TH - rp / TMAX * TH
    by = TH - BLANKET / TMAX * TH
    if rp > BLANKET:
        verdict, tone = f"Blanket {BLANKET} reorders too late: runs out", "rd"
    elif rp < BLANKET * 0.6:
        verdict, tone = f"Blanket {BLANKET} carries {BLANKET - rp} boxes it doesn't need", "a"
    else:
        verdict, tone = "Close to the blanket rule, by luck", "sl"
    tank_html += f"""<div class="tn card">
<div class="th"><b>{n}</b><span class="mono">{d}/wk · {lw} wk lead</span></div>
<div class="tb"><div class="tf" style="height:{lvl:.0f}px"></div>
<div class="rpl" style="top:{rpy:.0f}px"><em class="mono">own {rp:,}</em></div>
<div class="bkl" style="top:{by:.0f}px"></div></div>
<div class="vd {tone}">{verdict}</div></div>"""
P(
    "reorder-per-location",
    "Step 5: Stockout and reorder rules per location",
    "One reorder point is wrong for at least one warehouse",
    "Same SKU, three demand patterns. Each warehouse gets its own reorder point and safety stock.",
    f"""
<div class="tns">{tank_html}</div>
<div class="lg card">
  <div class="li"><i class="k1"></i><div><b>Company-wide reorder point</b><span class="mono">{BLANKET} boxes everywhere</span></div></div>
  <div class="li"><i class="k2"></i><div><b>Reorder point per warehouse</b><span>weekly demand × lead time + safety stock</span></div></div>
  <div class="li"><i class="k3"></i><div><b>Stock on hand now</b><span>boxes of 100</span></div></div>
  <div class="fm">{"".join(f'<div><b>{n}</b><span class="mono">{d} × {lw} + {ss} = {rp:,}</span></div>' for (n, d, lw, ss, _), rp in zip(TANKS, rps))}</div>
  <div class="rv">{icon("refresh-cw", 16)} Revisit each quarter as the regional mix shifts</div>
</div>
""",
    css=SHARED + """
.tns{position:absolute;left:0;top:0;bottom:0;width:1010px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.tn{padding:18px 20px;display:flex;flex-direction:column;gap:12px}
.th{display:flex;justify-content:space-between;align-items:baseline}.th b{font-size:22px;color:var(--ink)}.th span{font-size:14px;color:var(--mute)}
.tb{position:relative;height:""" + str(TH) + """px;margin:0 104px 0 16px;border:3px solid #c3c8d6;border-top:none;border-radius:0 0 18px 18px;background:#fafbfd}
.tf{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(#ddd5fc,#c9b8fa);border-radius:0 0 15px 15px}
.rpl{position:absolute;left:-6px;right:-6px;height:0;border-top:3px solid #6d5df6}
.rpl em{position:absolute;right:-100px;top:-12px;font-style:normal;font-size:14px;font-weight:700;color:var(--p700);background:#fff;padding:1px 4px;border-radius:4px}
.bkl{position:absolute;left:-12px;right:-12px;height:0;border-top:3px dashed #1b1340}
.vd{font-size:15px;font-weight:600;line-height:1.3;border-radius:10px;padding:8px 12px}
.vd.rd{background:var(--red-bg);color:var(--red)}.vd.a{background:var(--amber-bg);color:var(--amber)}.vd.sl{background:#eef0f5;color:#4b5470}
.lg{position:absolute;right:0;top:0;bottom:0;width:390px;padding:24px;display:flex;flex-direction:column;gap:20px}
.li{display:flex;gap:14px;align-items:flex-start}.li b{display:block;font-size:17px;color:var(--ink)}.li span{font-size:15px;color:var(--mute)}
.li i{flex:none;width:36px;margin-top:11px}
.k1{border-top:3px dashed #1b1340}.k2{border-top:3px solid #6d5df6}.k3{height:20px;margin-top:2px !important;border-radius:4px;background:#c9b8fa}
.fm{display:flex;flex-direction:column;gap:6px;background:var(--bg);border-radius:12px;padding:12px 14px}.fm div{display:flex;justify-content:space-between;font-size:15px}.fm b{color:var(--ink)}.fm span{color:var(--p700);font-weight:600}
.rv{margin-top:auto;display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:10px;padding:10px 14px}
""",
)

# ---------------------------------------------------------------- 7 where it breaks down: works small, fails at scale
SHEET = """<div class="mk sheet"><div class="tabs"><i class="on">Pune</i><i>Chennai</i><i>Delhi</i></div>
<div class="gr"><span>SKU</span><span>Pune</span><span>Master</span>
<span>M10 bolt</span><span class="mono">210</span><span class="mono bad">198</span>
<span>M10 nut</span><span class="mono">380</span><span class="mono">380</span>
<span>M12 bolt</span><span class="mono">96</span><span class="mono bad">120</span></div></div>"""
SHOP = f"""<div class="mk shop"><div class="pr">{icon("package", 26, "#6d5df6", 1.8)}<div><b>M10 hex bolt</b><em class="mono">In stock: 50</em></div></div>
<div class="wch"><i>Pune ?</i><i>Chennai ?</i><i>Delhi ?</i></div><small>Buyer can't tell where it ships from or when</small></div>"""
CALL = f"""<div class="mk call"><div class="bb in">Is the M12 in Delhi? Need 60 by Friday.</div>
<div class="bb out">Let me check with the warehouse and call you back…</div>
<div class="bb sys">{icon("clock", 13)} 2 h later, still waiting</div></div>"""
FIXES = [
    ("file-spreadsheet", "A spreadsheet per warehouse", "Reconciled by hand", "sl", SHEET),
    ("store", "One total on the storefront", "Same number whatever the location", "a", SHOP),
    ("phone", "Fulfilment by phone", "Whoever answers knows where stock sits", "rd", CALL),
]
fx = ""
for ic, t, d, tone, mk in FIXES:
    fx += f"""<div class="fx card"><div class="fh"><div class="ic {tone}">{icon(ic, 26)}</div><div><b>{t}</b><span>{d}</span></div></div>{mk}
<div class="sc2"><div class="seg ok">{icon("circle-check", 15)} 1 warehouse<br>300 SKUs</div><div class="seg mid">2 warehouses<br>1,200 SKUs</div><div class="seg bad">{icon("circle-x", 15)} 3+ warehouses<br>4,000 SKUs</div></div></div>"""
P(
    "works-small-breaks-at-scale",
    "Where this typically breaks down",
    "Workarounds that hold at one site and crack at three",
    "Each one is fine at small scale and becomes a liability as SKUs, sites and order volume grow.",
    f"""
<div class="fxs">{fx}</div>
<div class="ax"><span>{icon("trending-up", 16)} More warehouses, more SKUs, more orders</span></div>
""",
    css=SHARED + """
.fxs{position:absolute;left:0;right:0;top:0;height:456px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.fx{padding:24px;display:flex;flex-direction:column;gap:10px}
.fh{display:flex;gap:14px;align-items:center}.fh b{display:block;font-size:20px;color:var(--ink)}.fh span{font-size:15px;color:var(--mute)}
.mk{flex:1;margin:8px 0;border:1px solid var(--line);border-radius:14px;background:var(--bg);padding:14px;display:flex;flex-direction:column;gap:10px;justify-content:center}
.tabs{display:flex;gap:4px}.tabs i{font-style:normal;font-size:12px;font-weight:700;color:var(--mute);background:#fff;border:1px solid var(--line);border-radius:6px 6px 0 0;padding:3px 10px}.tabs i.on{color:var(--green);border-color:var(--green-line)}
.gr{display:grid;grid-template-columns:1.4fr 1fr 1fr;background:#fff;border:1px solid var(--line);border-radius:8px;overflow:hidden}
.gr span{font-size:14px;padding:6px 10px;border-bottom:1px solid var(--line);color:var(--ink)}.gr span:nth-child(-n+3){font-size:12px;font-weight:700;color:var(--faint);background:#f6f7fa}
.gr .bad{background:var(--red-bg);color:var(--red);font-weight:700}
.pr{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px 12px}.pr b{display:block;font-size:16px;color:var(--ink)}.pr em{font-style:normal;font-size:16px;font-weight:700;color:var(--green)}
.wch{display:flex;gap:6px}.wch i{font-style:normal;font-size:13px;font-weight:700;color:var(--faint);border:1px dashed #c3c8d6;border-radius:999px;padding:3px 10px}
.shop small{font-size:14px;color:var(--amber);font-weight:600}
.bb{font-size:14px;line-height:1.35;border-radius:12px;padding:8px 12px;max-width:85%}
.bb.in{background:#fff;border:1px solid var(--line);color:var(--ink)}.bb.out{align-self:flex-end;background:var(--p100);color:var(--p700)}
.bb.sys{align-self:center;display:flex;align-items:center;gap:6px;font-weight:700;color:var(--red);background:var(--red-bg)}
.sc2{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.seg{border-radius:10px;padding:12px 8px;font-size:13px;font-weight:700;line-height:1.35;text-align:center;display:flex;flex-direction:column;align-items:center;gap:4px}
.seg.ok{background:var(--green-bg);color:var(--green)}.seg.mid{background:var(--amber-bg);color:var(--amber)}.seg.bad{background:var(--red-bg);color:var(--red)}
.ax{position:absolute;left:0;right:0;bottom:0;height:40px;display:flex;align-items:center;justify-content:center;background:linear-gradient(90deg,var(--green-bg),var(--amber-bg),var(--red-bg));border-radius:999px}
.ax span{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:700;color:var(--ink)}
""",
)

# ---------------------------------------------------------------- 8 Nova Core: one system of record, flowing into quoting and storefront
NC = [("Pune", 210, 60, 0), ("Chennai", 140, 45, 100), ("Delhi", 30, 0, 15)]
rows = ""
tot_atp = 0
for w, oh, al, tr in NC:
    atp = oh - al
    tot_atp += atp
    rows += f'<tr><td>{w}</td><td class="mono">{oh}</td><td class="mono">{al}</td><td class="mono tr">{tr or "—"}</td><td class="mono atp">{atp}</td></tr>'
tot = [sum(c[k] for c in NC) for k in (1, 2, 3)]
assert tot_atp == 275 and tot == [380, 105, 115]
rows += f'<tr class="tt"><td>All warehouses</td><td class="mono">{tot[0]}</td><td class="mono">{tot[1]}</td><td class="mono tr">{tot[2]}</td><td class="mono atp">{tot_atp}</td></tr>'
P(
    "nova-core-live-stock",
    "How Nova Core handles this",
    "One live count, every location, straight into quotes",
    "Multi-warehouse stock updates in real time and feeds quoting and the storefront from the same record.",
    f"""
<div class="win nv">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · Inventory · {ITEM}</span></div>
  <div class="nvb">
    <table><thead><tr><th>Warehouse</th><th>On hand</th><th>Allocated</th><th>In transit</th><th>ATP</th></tr></thead><tbody>{rows}</tbody></table>
    <div class="lv">{icon("refresh-cw", 14)} Live · every sale, receipt, transfer and adjustment updates its own location</div>
  </div>
</div>
<svg class="cn9" width="76" height="520" viewBox="0 0 76 520"><path d="M0 260 C34 260 30 80 62 80" stroke="#6d5df6" stroke-width="4" fill="none"/><path d="M58 70 L72 80 L58 90 Z" fill="#6d5df6"/><path d="M0 260 L62 260" stroke="#6d5df6" stroke-width="4" fill="none"/><path d="M58 250 L72 260 L58 270 Z" fill="#6d5df6"/><path d="M0 260 C34 260 30 440 62 440" stroke="#6d5df6" stroke-width="4" fill="none"/><path d="M58 430 L72 440 L58 450 Z" fill="#6d5df6"/><circle cx="4" cy="260" r="7" fill="#6d5df6"/></svg>
<div class="uses">
  <div class="u card">
    <span class="tag p">{icon("sparkles", 15)} Quote Q-7710</span>
    <div class="ql"><b>M10 hex bolt × 120</b><span class="chip p">Pune 120 of 150</span></div>
    <small>{icon("circle-check", 15)} Priced and promised against ATP at 14:32</small>
  </div>
  <div class="u card">
    <span class="tag p">{icon("store", 15)} Storefront</span>
    <div class="ql"><b>In stock: <em class="mono">{tot_atp}</em></b><span class="chip g">Ships from Pune in 1 day</span></div>
    <small>{icon("circle-check", 15)} Available to promise, not raw on hand</small>
  </div>
  <div class="u card">
    <span class="tag p">{icon("truck", 15)} Orders & suppliers</span>
    <div class="ql"><b>PO-883 receiving at Chennai</b><span class="chip sl">100 in transit</span></div>
    <small>{icon("circle-check", 15)} Added to Chennai ATP once counted</small>
  </div>
</div>
""",
    css=SHARED + """
.nv{position:absolute;left:0;top:0;bottom:0;width:780px;display:flex;flex-direction:column}
.nvb{flex:1;padding:16px 20px;display:flex;flex-direction:column;gap:14px}
table{width:100%;border-collapse:collapse}
th{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--faint);text-align:right;padding:10px 12px;border-bottom:1px solid var(--line)}
th:first-child,td:first-child{text-align:left}
td{font-size:18px;color:var(--ink);text-align:right;padding:0 12px;height:76px;border-bottom:1px solid var(--line)}
tr.tt td{font-weight:700;background:var(--bg);border-bottom:none}
td.atp{font-weight:700;color:var(--green)}td.tr{color:var(--amber)}
.lv{margin-top:auto;display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:var(--green);background:var(--green-bg);border-radius:10px;padding:10px 14px}
.cn9{position:absolute;left:784px;top:0}
.uses{position:absolute;right:0;top:0;bottom:0;width:556px;display:flex;flex-direction:column;gap:14px}
.u{flex:1;padding:16px 20px;display:flex;flex-direction:column;justify-content:center;gap:8px}
.ql{display:flex;align-items:center;justify-content:space-between;gap:10px}.ql b{font-size:19px;color:var(--ink)}.ql em{font-style:normal;color:var(--green)}
.ql .chip{font-size:14px;padding:4px 12px}
.u small{display:flex;align-items:center;gap:6px;font-size:14px;color:var(--green);font-weight:600}
""",
)
