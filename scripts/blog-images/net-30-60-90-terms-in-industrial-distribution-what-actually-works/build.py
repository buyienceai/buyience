import os
import sys
from datetime import date, timedelta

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


def d(x):
    return x.strftime("%-d %b")


# ---------------------------------------------------------------- 0 hero: every invoice on terms is a loan
INV = 480000
RESTOCK = date(2026, 2, 24)
INVOICED = date(2026, 3, 6)
DUE = INVOICED + timedelta(days=60)
PAID = DUE + timedelta(days=11)
OUT_DAYS = (PAID - RESTOCK).days
assert d(DUE) == "5 May" and d(PAID) == "16 May" and OUT_DAYS == 81
T0 = RESTOCK
SPAN = (PAID - T0).days


def xpos(day, w=780, pad=30):
    return pad + (day - T0).days / SPAN * (w - 2 * pad)


marks = [
    (RESTOCK, "Restock paid", "You pay your supplier", "rd", "arrow-up-right"),
    (INVOICED, "Shipped & invoiced", "Net 60 clock starts", "p", "file-text"),
    (DUE, "Due", "Day 60 after invoice", "a", "calendar-clock"),
    (PAID, "Paid", "11 days late", "g", "hand-coins"),
]
tl = ""
for i, (dt, t, sub, tone, ic) in enumerate(marks):
    x = xpos(dt)
    up = i % 2 == 0
    tl += f'<div class="mk {tone} {"up" if up else "dn"}" style="left:{x:.0f}px"><i></i><div class="mb"><span class="mono">{d(dt)}</span><b>{t}</b><small>{sub}</small></div></div>'
P(
    "every-invoice-is-a-loan",
    "Net 30/60/90 terms in industrial distribution",
    "Every invoice on terms is a short-term loan",
    "“We offer Net 60” is easy. Managing it is what shows up on your cash flow.",
    f"""
<div class="iv card">
  <div class="ih"><span class="tag sl">{icon("file-text", 15)} Invoice INV-30418</span><span class="chip p">Net 60</span></div>
  <div class="kv"><span>Customer</span><b>Apex Plant Services</b></div>
  <div class="kv"><span>Invoice date</span><b class="mono">{d(INVOICED)} 2026</b></div>
  <div class="kv"><span>Due</span><b class="mono">{d(DUE)} 2026</b></div>
  <div class="am"><span>Amount</span><b class="mono">₹{INV / 1e5:.1f} L</b></div>
  <div class="stamp">60-DAY LOAN · 0% INTEREST</div>
</div>
<div class="tlw card">
  <span class="tag p">{icon("clock", 15)} Where your cash is</span>
  <div class="tl">
    <div class="bar"><div class="gap" style="left:{xpos(RESTOCK):.0f}px;width:{xpos(PAID) - xpos(RESTOCK):.0f}px"></div></div>
    {tl}
  </div>
  <div class="st3"><div><span>Stock cost paid</span><b class="mono">₹{INV * 0.78 / 1e5:.1f} L</b></div><div><span>Invoice value</span><b class="mono">₹{INV / 1e5:.1f} L</b></div><div><span>Interest charged</span><b class="mono">₹0</b></div></div>
  <div class="ot"><b class="mono">{OUT_DAYS} days</b><span>between paying for the stock and getting paid for it</span></div>
</div>
""",
    css=SHARED + """
.iv{position:absolute;left:0;top:0;bottom:0;width:520px;padding:26px 28px;display:flex;flex-direction:column;gap:14px;overflow:hidden}
.ih{display:flex;justify-content:space-between;align-items:center}
.kv{display:flex;justify-content:space-between;font-size:18px;border-bottom:1px solid var(--line);padding-bottom:12px}.kv span{color:var(--mute)}.kv b{color:var(--ink)}
.am{margin-top:auto;display:flex;justify-content:space-between;align-items:baseline}.am span{font-size:18px;color:var(--mute)}.am b{font-size:48px;color:var(--ink)}
.stamp{position:absolute;left:84px;top:268px;white-space:nowrap;transform:rotate(-8deg);border:4px solid var(--red);color:var(--red);font-weight:800;font-size:22px;letter-spacing:.08em;padding:8px 16px;border-radius:10px;opacity:.85;background:rgba(255,255,255,.7)}
.tlw{position:absolute;left:556px;right:0;top:0;bottom:0;padding:24px 28px;display:flex;flex-direction:column}
.tl{position:relative;height:290px;margin-top:0;width:780px}
.bar{position:absolute;left:0;right:0;top:146px;height:8px;background:#eef0f5;border-radius:999px}
.gap{position:absolute;top:-6px;height:20px;border-radius:999px;background:repeating-linear-gradient(45deg,#fbd5d6 0 10px,#fde8e8 10px 20px);border:1px solid var(--red-line)}
.mk{position:absolute;top:0;width:0;height:300px}
.mk i{position:absolute;left:-11px;top:139px;width:22px;height:22px;border-radius:50%;border:4px solid #fff;box-shadow:0 0 0 2px var(--c)}
.mk{--c:var(--p700)}.mk.rd{--c:var(--red)}.mk.a{--c:var(--amber)}.mk.g{--c:var(--green)}
.mk i{background:var(--c)}
.mb{position:absolute;left:-90px;width:180px;text-align:center;display:flex;flex-direction:column;gap:2px}
.mk.up .mb{bottom:176px}.mk.dn .mb{top:176px}
.mb span{font-size:15px;font-weight:700;color:var(--c)}.mb b{font-size:18px;color:var(--ink)}.mb small{font-size:14px;color:var(--mute)}
.st3{margin-top:auto;margin-bottom:14px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.st3 div{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:10px 14px}.st3 span{display:block;font-size:14px;color:var(--mute)}.st3 b{font-size:22px;color:var(--ink)}
.ot{display:flex;align-items:baseline;gap:14px;background:var(--red-bg);border:1px solid var(--red-line);border-radius:14px;padding:14px 18px}
.ot b{font-size:34px;color:var(--red)}.ot span{font-size:17px;color:var(--body)}
""",
)

# ---------------------------------------------------------------- 1 what Net 30/60/90 means: counted from the invoice date
ORDERED = date(2026, 3, 2)
SHIPPED = date(2026, 3, 5)
TERMS = [(30, "Most accounts", "p"), (60, "Larger, longer-tenured", "a"), (90, "Strategic accounts", "rd")]
dues = [INVOICED + timedelta(days=n) for n, _, _ in TERMS]
assert [d(x) for x in dues] == ["5 Apr", "5 May", "4 Jun"]
CAL0 = date(2026, 3, 1)
CAL_SPAN = (date(2026, 6, 10) - CAL0).days
CW = 1360


def cx(day):
    return 20 + (day - CAL0).days / CAL_SPAN * (CW - 40)


ticks = ""
for m, name in [(date(2026, 3, 1), "Mar"), (date(2026, 4, 1), "Apr"), (date(2026, 5, 1), "May"), (date(2026, 6, 1), "Jun")]:
    ticks += f'<div class="mt" style="left:{cx(m):.0f}px"><span>{name}</span></div>'
pre = ""
for dt, t, tone in [(INVOICED, "Invoiced", "p")]:
    pre += f'<div class="ev {tone}" style="left:{cx(dt):.0f}px"><i></i></div>'
lanes = ""
for k, ((n, who, tone), due) in enumerate(zip(TERMS, dues)):
    lanes += f"""<div class="ln {tone}" style="top:{140 + k * 92}px"><div class="lr" style="left:{cx(INVOICED):.0f}px;width:{cx(due) - cx(INVOICED):.0f}px"><b class="mono">Net {n}</b><span>{who}</span></div>
<div class="du" style="left:{cx(due):.0f}px"><em class="mono">Due {d(due)}</em></div></div>"""
P(
    "what-net-terms-mean",
    "What Net 30/60/90 actually means",
    "The clock starts at the invoice, not the order",
    "Net 30, 60 or 90 is the number of days from the invoice date until payment is due.",
    f"""
<div class="cal card">
  <div class="ax">{ticks}</div>
  <div class="pre">{pre}
    <div class="pl inv" style="left:{cx(INVOICED) + 26:.0f}px">{icon("shopping-cart", 15)} Ordered <span class="mono">{d(ORDERED)}</span> · {icon("truck", 15)} Shipped <span class="mono">{d(SHIPPED)}</span> · {icon("file-text", 15)} Invoice date <span class="mono">{d(INVOICED)}</span>: day 0</div>
  </div>
  <div class="vl" style="left:{cx(INVOICED):.0f}px"></div>
  {lanes}
  <div class="tip">{icon("alert-triangle", 16)} Invoicing 10 days after shipping adds 10 days to every term. Invoice on dispatch.</div>
</div>
""",
    css=SHARED + """
.cal{position:absolute;inset:0;padding:0 22px;overflow:hidden}
.ax{position:absolute;left:22px;right:22px;top:0;height:40px;border-bottom:1px solid var(--line)}
.mt{position:absolute;top:0;height:520px;border-left:1px dashed #e3e1f1}
.mt span{position:absolute;left:10px;top:10px;font-size:15px;font-weight:700;color:var(--faint)}
.pre{position:absolute;left:22px;top:60px;right:22px;height:70px}
.ev{position:absolute;top:10px}.ev i{position:absolute;left:-8px;width:16px;height:16px;border-radius:50%;background:#c3c8d6}.ev.p i{background:var(--p700)}
.pl{position:absolute;top:0;font-size:14px;font-weight:600;color:var(--mute);line-height:1.3;white-space:nowrap}
.pl.inv{top:4px;display:flex;align-items:center;gap:6px;font-size:16px;font-weight:600;color:var(--body);background:var(--p50);border-radius:8px;padding:4px 10px}
.vl{position:absolute;top:60px;bottom:20px;margin-left:22px;border-left:3px solid var(--p700)}
.ln{position:absolute;left:22px;right:22px;height:72px}
.tip{position:absolute;left:22px;right:22px;bottom:20px;display:flex;align-items:center;gap:8px;font-size:16px;font-weight:600;color:var(--amber);background:var(--amber-bg);border:1px solid #f3dc9b;border-radius:12px;padding:12px 16px}
.lr{position:absolute;top:0;height:72px;border-radius:0 14px 14px 0;display:flex;align-items:center;gap:16px;padding:0 18px}
.ln.p .lr{background:var(--p100)}.ln.a .lr{background:var(--amber-bg);border:1px solid #f3dc9b}.ln.rd .lr{background:var(--red-bg);border:1px solid var(--red-line)}
.lr b{font-size:22px;color:var(--ink)}.lr span{font-size:16px;color:var(--mute)}
.du{position:absolute;top:0;height:72px;display:flex;align-items:center}
.du em{margin-left:12px;font-style:normal;font-size:17px;font-weight:700;white-space:nowrap}
.ln.p .du em{color:var(--p700)}.ln.a .du em{color:var(--amber)}.ln.rd .du em{color:var(--red)}
""",
)

# ---------------------------------------------------------------- 2 revenue grows faster than cash
GROWTH, MARGIN, OPEX, CASH0 = 0.04, 0.22, 6.0, 30.0  # ₹ lakh / month
N = 12
REV = [40 * (1 + GROWTH) ** m for m in range(N + 1)]
COL = [0.0] * (N + 4)
COL[0] = 40.0  # last month's sales, collected this month
for m in range(N):
    s60 = min(0.10 + 0.04 * m, 0.50)
    s90 = min(0.015 * m, 0.15)
    COL[m + 1] += REV[m] * (1 - s60 - s90)
    COL[m + 2] += REV[m] * s60
    COL[m + 3] += REV[m] * s90
CASH = []
c = CASH0
for m in range(N):
    c += COL[m] - REV[m + 1] * (1 - MARGIN) - OPEX  # stock for next month's sales is bought this month
    CASH.append(c)
PROFIT = [REV[m] * MARGIN - OPEX for m in range(N)]
assert all(p > 0 for p in PROFIT)
assert round(REV[0]) == 40 and round(REV[N - 1], 1) == 61.6 and round(CASH[-1], 1) == 3.7
assert round(PROFIT[0], 1) == 2.8 and round(PROFIT[-1], 1) == 7.5
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
GW, GH, B = 980, 470, 420
bw = 56
step = (GW - 60) / N
sc = (B - 30) / 70
g = ""
for m in range(N):
    x = 40 + m * step + (step - bw) / 2
    g += f'<rect x="{x:.1f}" y="{B - REV[m] * sc:.1f}" width="{bw}" height="{REV[m] * sc:.1f}" rx="6" fill="#ddd5fc"/>'
    g += f'<rect x="{x:.1f}" y="{B - PROFIT[m] * sc:.1f}" width="{bw}" height="{PROFIT[m] * sc:.1f}" rx="4" fill="#8662f2"/>'
    g += f'<text x="{x + bw / 2:.1f}" y="{B + 30}" text-anchor="middle" font-size="14" font-weight="600" fill="#9a97b5" font-family="Inter">{MON[m]}</text>'
pts = " ".join(f"{40 + m * step + step / 2:.1f},{B - CASH[m] * sc:.1f}" for m in range(N))
g += f'<polyline points="{pts}" fill="none" stroke="#e5484d" stroke-width="4" stroke-linejoin="round"/>'
for m in (0, N - 1):
    g += f'<circle cx="{40 + m * step + step / 2:.1f}" cy="{B - CASH[m] * sc:.1f}" r="7" fill="#e5484d" stroke="#fff" stroke-width="3"/>'
g += f'<line x1="30" x2="{GW - 10}" y1="{B}" y2="{B}" stroke="#c3c8d6" stroke-width="2"/>'
P(
    "growth-outpaces-cash",
    "Why this matters in fastener and MRO distribution",
    "Profitable on paper, short of cash in the bank",
    "Thin margins, heavy inventory and longer terms for bigger accounts: growth can outrun the cash conversion cycle.",
    f"""
<div class="gc card">
  <svg width="{GW}" height="{GH}" viewBox="0 0 {GW} {GH}">{g}</svg>
  <div class="cl1" style="left:{40 + step / 2 - 20:.0f}px;top:{B - CASH[0] * sc - 50:.0f}px">Cash ₹{CASH0:.0f} L</div>
  <div class="cl1" style="left:{40 + (N - 1) * step - 80:.0f}px;top:{B - CASH[-1] * sc - 52:.0f}px">Cash ₹{CASH[-1]:.1f} L</div>
  <div class="lgd"><span><i style="background:#ddd5fc"></i>Monthly revenue</span><span><i style="background:#8662f2"></i>Monthly profit</span><span><i style="background:#e5484d;height:4px"></i>Cash in the bank</span></div>
</div>
<div class="side">
  <div class="st card"><span class="tag p">{icon("trending-up", 15)} Revenue</span><b class="mono">₹{REV[0]:.0f} L → ₹{REV[N - 1]:.1f} L</b><small>a month, up {(REV[N - 1] / REV[0] - 1) * 100:.0f}% in a year</small></div>
  <div class="st card"><span class="tag g">{icon("circle-check", 15)} Profit every month</span><b class="mono">₹{PROFIT[0]:.1f} L → ₹{PROFIT[-1]:.1f} L</b><small>at {MARGIN * 100:.0f}% gross margin</small></div>
  <div class="st card bad"><span class="tag rd">{icon("trending-down", 15)} Cash</span><b class="mono">₹{CASH0:.0f} L → ₹{CASH[-1]:.1f} L</b><small>as Net 60/90 grows from 10% to 65% of sales</small></div>
</div>
""",
    css=SHARED + """
.gc{position:absolute;left:0;top:0;bottom:0;width:1020px;padding:10px 20px 0}
.gc svg{position:absolute;left:20px;top:0}
.cl1{position:absolute;font-size:16px;font-weight:700;color:var(--red);background:#fff;border:1px solid var(--red-line);border-radius:8px;padding:3px 10px;white-space:nowrap}
.lgd{position:absolute;right:24px;top:18px;display:flex;gap:18px;font-size:14px;font-weight:600;color:var(--mute)}
.lgd span{display:flex;align-items:center;gap:6px}.lgd i{width:16px;height:12px;border-radius:3px;display:inline-block}
.side{position:absolute;left:1044px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.st{flex:1;padding:0 22px;display:flex;flex-direction:column;justify-content:center;gap:4px}
.st b{font-size:26px;color:var(--ink)}.st small{font-size:15px;color:var(--mute)}
.st.bad{border:2px solid var(--red-line)}.st.bad b{color:var(--red)}
""",
    foot="Illustrative model · ₹ lakh a month · stock bought a month ahead of sales",
)

# ---------------------------------------------------------------- 3 policy 1: a terms ladder with criteria
STEPS = [
    ("Prepay", "New account", ["No payment history yet"], "sl"),
    ("Net 30", "Earned", ["6 months paid on time", "Credit check passed"], "p"),
    ("Net 60", "Established", ["12+ months on time", "Steady monthly volume"], "a"),
    ("Net 90", "Strategic", ["Finance approval", "Reviewed every 6 months"], "rd"),
]
stairs = ""
for k, (t, who, crit, tone) in enumerate(STEPS):
    h = 150 + k * 100
    stairs += f"""<div class="sp {tone}" style="left:{k * 270}px;height:{h}px"><div class="sh"><b class="mono">{t}</b><span>{who}</span></div>
<div class="cr">{"".join(f'<em>{icon("check", 13)} {c}</em>' for c in crit)}</div></div>"""
P(
    "terms-ladder",
    "Policy 1: Tier terms to a defined credit policy",
    "Terms are earned, one step at a time",
    "Written criteria move an account up, and a review can move it back down. A rep's gut feeling does neither.",
    f"""
<div class="lad">{stairs}
  <svg class="up" width="1080" height="120" viewBox="0 0 1080 120"><path d="M60 100 C 380 100 640 40 1030 14" stroke="#12a27e" stroke-width="3" stroke-dasharray="8 7" fill="none"/><path d="M1020 4 L1040 13 L1022 26 Z" fill="#12a27e"/></svg>
  <div class="upl">{icon("trending-up", 16)} Payment history moves accounts up</div>
</div>
<div class="dn card">
  <div class="ic rd">{icon("trending-down", 24)}</div>
  <b>Review trigger</b>
  <span>Paying late for two cycles drops an account one step, or back to prepay</span>
  <div class="ex"><b>Sunrise Pumps</b><div><em class="mono">Net 60</em>{icon("arrow-right", 15)}<em class="mono on">Prepay</em></div><small>14 days late on average</small></div>
  <div class="cri">
    <span class="tag sl">The written criteria</span>
    <div>{icon("history", 15)} Payment history</div>
    <div>{icon("shield-check", 15)} Credit check</div>
    <div>{icon("bar-chart-3", 15)} Order volume</div>
    <div>{icon("handshake", 15)} Relationship length</div>
  </div>
</div>
""",
    css=SHARED + """
.lad{position:absolute;left:0;top:0;bottom:0;width:1080px}
.sp{position:absolute;bottom:0;width:262px;border-radius:16px 16px 0 0;padding:18px 18px;display:flex;flex-direction:column;gap:10px;border:1px solid var(--line);border-bottom:none}
.sp.sl{background:#eef0f5}.sp.p{background:var(--p100)}.sp.a{background:var(--amber-bg)}.sp.rd{background:var(--red-bg)}
.sh b{display:block;font-size:28px;color:var(--ink)}.sh span{font-size:15px;font-weight:600;color:var(--mute)}
.cr{display:flex;flex-direction:column;gap:6px}
.cr em{display:flex;align-items:center;gap:6px;font-style:normal;font-size:14px;font-weight:600;color:var(--ink);background:#fff;border-radius:8px;padding:5px 9px;width:fit-content}
.cr em svg{color:var(--green)}
.up{position:absolute;left:0;top:0}
.upl{position:absolute;left:40px;top:36px;display:flex;align-items:center;gap:8px;font-size:16px;font-weight:700;color:var(--green)}
.dn{position:absolute;right:0;top:0;bottom:0;width:316px;padding:24px;display:flex;flex-direction:column;gap:10px}
.dn>b{font-size:22px;color:var(--ink);margin-top:4px}.dn>span{font-size:16px;line-height:1.4;color:var(--body)}
.ex{background:var(--red-bg);border:1px solid var(--red-line);border-radius:12px;padding:10px 14px;display:flex;flex-direction:column;gap:4px}.ex b{font-size:16px;color:var(--ink)}.ex div{display:flex;align-items:center;gap:8px;color:var(--red)}.ex em{font-style:normal;font-size:16px;font-weight:700;color:var(--mute)}.ex em.on{color:var(--red)}.ex small{font-size:13px;color:var(--mute)}
.cri{margin-top:auto;display:flex;flex-direction:column;gap:8px}
.cri div{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:10px;padding:9px 12px}
""",
    foot="Illustrative policy · set your own thresholds",
)

# ---------------------------------------------------------------- 4 policy 2: separate the sales decision from the credit decision
ACC = [  # account, avg days late, how hard they negotiated (1-3), rep-set terms
    ("Apex Plant Services", 2, 1, "Net 30", "Net 60"),
    ("Kaveri Engineering", 21, 3, "Net 90", "Net 30"),
    ("Delta Fabricators", 0, 2, "Net 60", "Net 60"),
    ("Sunrise Pumps", 14, 3, "Net 60", "Prepay"),
    ("Metro MRO Stores", 3, 1, "Net 30", "Net 30"),
]
rows = ""
for name, late, push, rep, pol in ACC:
    tone = "g" if late <= 3 else ("a" if late <= 14 else "rd")
    rows += f"""<div class="tr"><span>{name}</span><span class="mono {tone}">{late}d</span><span class="ng">{"".join('<i class="on"></i>' if k < push else '<i></i>' for k in range(3))}</span>
<span class="chip {'rd' if rep != pol and late > 3 else 'sl'}">{rep}</span><span class="chip {'g' if pol != 'Prepay' else 'a'}">{pol}</span></div>"""
P(
    "sales-vs-credit",
    "Policy 2: Separate the sales decision from the credit decision",
    "When reps set terms, the hardest negotiator wins",
    "The same five accounts: terms agreed while closing a deal, against terms set by the credit policy.",
    f"""
<div class="tb card">
  <div class="tr hd"><span>Account</span><span>Avg days late</span><span>Pushed on terms</span><span>Set by the rep</span><span>Set by credit</span></div>
  {rows}
</div>
<div class="nt2">
  <div class="cl2 bad">{icon("circle-x", 18)} Kaveri pays 21 days late and holds Net 90</div>
  <div class="cl2 good">{icon("circle-check", 18)} Apex pays on time and earns Net 60</div>
</div>
""",
    css=SHARED + """
.tb{position:absolute;left:0;right:0;top:0;height:430px;padding:6px 26px;display:flex;flex-direction:column}
.tr{flex:1;display:grid;grid-template-columns:2.2fr 1.2fr 1.4fr 1.2fr 1.2fr;align-items:center;border-bottom:1px solid var(--line);font-size:18px;color:var(--ink)}
.tr:last-child{border-bottom:none}
.tr.hd{flex:0 0 52px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--faint)}
.tr .chip{font-size:15px;padding:4px 14px}
.mono.g{color:var(--green);font-weight:700}.mono.a{color:var(--amber);font-weight:700}.mono.rd{color:var(--red);font-weight:700}
.ng{display:flex;gap:5px}.ng i{width:30px;height:10px;border-radius:999px;background:#eef0f5}.ng i.on{background:var(--p600)}
.nt2{position:absolute;left:0;right:0;bottom:0;display:flex;gap:16px}
.cl2{flex:1;display:flex;align-items:center;gap:10px;font-size:17px;font-weight:600;border-radius:14px;padding:12px 18px}
.cl2.bad{background:var(--red-bg);border:1px solid var(--red-line);color:var(--red)}
.cl2.good{background:var(--green-bg);border:1px solid var(--green-line);color:var(--green)}
""",
)

# ---------------------------------------------------------------- 5 policy 3 + 5: terms on the customer record, on every document
DOCS = [
    ("Quote", "Q-5521", "file-text", [("Lines", "14"), ("Price tier", "Tier B"), ("Total", "₹2.4 L"), ("Valid until", "20 Mar")]),
    ("Order", "SO-8840", "clipboard-list", [("Ordered", d(ORDERED)), ("Shipped", d(SHIPPED)), ("Total", "₹2.4 L"), ("Status", "Delivered")]),
    ("Invoice", "INV-30562", "receipt", [("Invoiced", d(INVOICED)), ("Amount", "₹2.4 L"), ("Due", d(dues[0])), ("Status", "Open")]),
]
docs = ""
for t, no, ic, kv in DOCS:
    docs += f"""<div class="dc card"><div class="dh"><div class="ic p">{icon(ic, 22)}</div><div><b>{t}</b><span class="mono">{no}</span></div></div>
{"".join(f'<div class="kv2"><span>{a}</span><b class="mono">{b}</b></div>' for a, b in kv)}
<div class="tm">{icon("calendar-clock", 15)} Payment terms: Net 30</div></div>"""
P(
    "terms-on-every-document",
    "Policy 3 and 5: Track terms with every order, show them at every stage",
    "Terms live on the customer, not in someone's memory",
    "Set once on the account, then carried onto every quote, order and invoice the customer sees.",
    f"""
<div class="cu card">
  <div class="ic p">{icon("building-2", 26)}</div>
  <div class="cn"><b>Metro MRO Stores</b><span>Customer record</span></div>
  <div class="cf"><span>Price tier</span><b>Tier B</b></div>
  <div class="cf"><span>Credit limit</span><b class="mono">₹6 L</b></div>
  <div class="cf hi"><span>Payment terms</span><b>Net 30</b></div>
  <div class="cf"><span>Last reviewed</span><b class="mono">Jan 2026</b></div>
</div>
<svg class="fl3" width="1424" height="90" viewBox="0 0 1424 90">
  <path d="M712 6 L712 40 M230 40 L1194 40 M230 40 L230 84 M712 40 L712 84 M1194 40 L1194 84" stroke="#8662f2" stroke-width="3" fill="none"/>
  <circle cx="712" cy="6" r="6" fill="#8662f2"/>
</svg>
<div class="dcs">{docs}</div>
""",
    css=SHARED + """
.cu{position:absolute;left:0;right:0;top:0;height:96px;padding:0 24px;display:flex;align-items:center;gap:26px;border:2px solid var(--p300)}
.cn{min-width:220px}.cn b{display:block;font-size:22px;color:var(--ink)}.cn span{font-size:14px;color:var(--mute)}
.cf{display:flex;flex-direction:column;padding-left:22px;border-left:1px solid var(--line)}.cf span{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint)}.cf b{font-size:19px;color:var(--ink)}
.cf.hi{background:var(--p100);border:none;border-radius:12px;padding:8px 16px}.cf.hi b{color:var(--p700)}
.fl3{position:absolute;left:0;top:96px}
.dcs{position:absolute;left:0;right:0;top:180px;bottom:0;display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.dc{padding:20px 22px;display:flex;flex-direction:column;gap:12px}
.dh{display:flex;align-items:center;gap:12px}.dh b{display:block;font-size:20px;color:var(--ink)}.dh span{font-size:14px;color:var(--mute)}
.kv2{display:flex;justify-content:space-between;font-size:16px;border-bottom:1px solid var(--line);padding-bottom:8px}.kv2 span{color:var(--mute)}.kv2 b{color:var(--ink)}
.tm{margin-top:auto;display:flex;align-items:center;gap:8px;font-size:16px;font-weight:700;color:var(--p700);background:var(--p50);border:1px solid var(--p200);border-radius:10px;padding:10px 14px}
""",
)

# ---------------------------------------------------------------- 6 review triggers: one account's payment drift
DAYS = [24, 27, 26, 29, 30, 31, 30, 33, 35, 34, 38, 41]
assert len(DAYS) == 12
CW2, CH2, B2 = 900, 440, 380
sx = (CW2 - 80) / (len(DAYS) - 1)
sy = (B2 - 30) / 35


def py(v):
    return B2 - (v - 15) * sy


cg = f'<rect x="40" y="{py(50):.1f}" width="{CW2 - 60}" height="{py(30) - py(50):.1f}" fill="#fff4f4"/>'
cg += f'<line x1="40" x2="{CW2 - 20}" y1="{py(30):.1f}" y2="{py(30):.1f}" stroke="#1b1340" stroke-width="2.5" stroke-dasharray="8 6"/>'
pts = " ".join(f"{50 + k * sx:.1f},{py(v):.1f}" for k, v in enumerate(DAYS))
cg += f'<polyline points="{pts}" fill="none" stroke="#8662f2" stroke-width="3.5" stroke-linejoin="round"/>'
for k, v in enumerate(DAYS):
    col = "#12a27e" if v < 28 else ("#c27803" if v <= 31 else "#e5484d")
    cg += f'<circle cx="{50 + k * sx:.1f}" cy="{py(v):.1f}" r="8" fill="{col}" stroke="#fff" stroke-width="3"/>'
    cg += f'<text x="{50 + k * sx:.1f}" y="{B2 + 30}" text-anchor="middle" font-size="13" font-weight="600" fill="#9a97b5" font-family="Inter">#{k + 1}</text>'
for v in (20, 30, 40, 50):
    cg += f'<text x="30" y="{py(v) + 5:.1f}" text-anchor="end" font-size="13" font-weight="600" fill="#9a97b5" font-family="JetBrains Mono">{v}</text>'
TRIG = [
    ("calendar-clock", "Paying at the edge of terms, or just past it", "Invoices #4–#7"),
    ("package", "Asks for longer terms right after a large order", "After invoice #8"),
    ("message-square", "Terms granted verbally, outside the credit process", "Rep agreed Net 45"),
    ("history", "Terms set 12–18+ months ago with no review", "Last reviewed 2024"),
]
P(
    "review-triggers",
    "When to extend terms, and when not to",
    "Watch the drift, not just the default",
    "One Net 30 account over twelve invoices. Each signal is a reason to review, not an automatic cut.",
    f"""
<div class="ch2 card">
  <span class="tag p">{icon("line-chart", 15)} Days to pay, per invoice</span>
  <svg class="cht" width="{CW2}" height="{CH2}" viewBox="0 0 {CW2} {CH2}">{cg}</svg>
  <div class="nl" style="top:{py(30) + 44:.0f}px">Net 30</div>
  <div class="zl" style="top:{py(50) + 46:.0f}px">{icon("alert-triangle", 14)} Past terms</div>
</div>
<div class="trg">{"".join(f'<div class="tg card"><div class="ic a">{icon(ic, 22)}</div><div><b>{t}</b><span>{s}</span></div></div>' for ic, t, s in TRIG)}</div>
""",
    css=SHARED + """
.ch2{position:absolute;left:0;top:0;bottom:0;width:940px;padding:18px 20px}
.ch2 .cht{position:absolute;left:20px;top:56px}
.nl{position:absolute;right:34px;font-size:15px;font-weight:700;color:var(--ink);background:#fff;padding:1px 8px;border-radius:6px}
.zl{position:absolute;left:80px;display:flex;align-items:center;gap:6px;font-size:14px;font-weight:700;color:var(--red)}
.trg{position:absolute;left:964px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:12px}
.tg{flex:1;display:flex;align-items:center;gap:14px;padding:0 18px}
.tg b{display:block;font-size:16px;line-height:1.3;color:var(--ink)}.tg span{font-size:14px;color:var(--amber);font-weight:600}
""",
)

# ---------------------------------------------------------------- 7 terms in three disconnected places
PLACES = [
    ("Accounting", "landmark", "sl", [("Metro MRO", "Net 30 · tightened 12 Jan")], ["12 Jan · terms Net 60 → Net 30", "Reason: 3 late payments"], "Rep quotes terms that no longer apply"),
    ("Sales spreadsheet", "file-spreadsheet", "p", [("Metro MRO", "Net 60")], ["Last edited Mar 2025", "Change from Jan never arrived"], "Late payer keeps generous terms"),
    ("Collections", "phone", "a", [("Next week", "Expecting ₹4.1 L")], ["SO-9120, ₹9 L, in negotiation", "Not on their radar"], "Collections can't plan for big orders"),
]
LEDGER = """<div class="mk3"><div class="g3 h"><span>Date</span><span>Entry</span><span>Terms</span></div>
<div class="g3"><span class="mono">08 Nov</span><span>Paid 9 days late</span><span>Net 60</span></div>
<div class="g3"><span class="mono">19 Dec</span><span>Paid 12 days late</span><span>Net 60</span></div>
<div class="g3 hi"><span class="mono">12 Jan</span><span>Terms tightened</span><span>Net 30</span></div></div>"""
SHEET = """<div class="mk3"><div class="g3 h"><span>Customer</span><span>Tier</span><span>Terms</span></div>
<div class="g3"><span>Apex Plant</span><span>A</span><span>Net 60</span></div>
<div class="g3 bad"><span>Metro MRO</span><span>B</span><span>Net 60</span></div>
<div class="g3"><span>Delta Fab</span><span>B</span><span>Net 30</span></div></div>"""
WEEK = "".join(f'<div class="wk"><i style="height:{h}px" class="{c}"></i><span>{dd}</span></div>' for dd, h, c in [("Mon", 50, ""), ("Tue", 34, ""), ("Wed", 70, ""), ("Thu", 22, ""), ("Fri", 40, ""), ("?", 120, "unk")])
CAL = f'<div class="mk3 cal3"><div class="wks">{WEEK}</div><small>Expected receipts next week · ₹9 L order not in view</small></div>'
MOCKS = [LEDGER, SHEET, CAL]
pl = ""
for k, (t, ic, tone, kv, notes, fail) in enumerate(PLACES):
    pl += f"""<div class="pc card" style="left:{k * 494}px"><div class="ph2"><div class="ic {tone}">{icon(ic, 24)}</div><b>{t}</b></div>
{"".join(f'<div class="pv"><span>{a}</span><b>{b}</b></div>' for a, b in kv)}
{MOCKS[k]}
<div class="fi">{icon("circle-x", 17)} {fail}</div></div>"""
P(
    "terms-in-three-places",
    "What breaks when terms live outside your order system",
    "Three places, three versions of the same terms",
    "A note in accounting, a column in a spreadsheet, and whatever collections remembers.",
    f"""
{pl}
<svg class="bk" width="1424" height="120" viewBox="0 0 1424 120">
  <path d="M436 60 L486 60" stroke="#c3c8d6" stroke-width="4" stroke-dasharray="10 8"/>
  <path d="M930 60 L980 60" stroke="#c3c8d6" stroke-width="4" stroke-dasharray="10 8"/>
  <g stroke="#e5484d" stroke-width="4" stroke-linecap="round"><path d="M452 46 L470 74 M470 46 L452 74"/><path d="M946 46 L964 74 M964 46 L946 74"/></g>
</svg>
""",
    css=SHARED + """
.pc{position:absolute;top:0;width:436px;height:520px;padding:22px 24px;display:flex;flex-direction:column;gap:14px}
.ph2{display:flex;align-items:center;gap:12px}.ph2 b{font-size:22px;color:var(--ink)}
.pv{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:12px 14px}.pv span{display:block;font-size:14px;color:var(--mute)}.pv b{font-size:19px;color:var(--ink)}
.mk3{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#fff}
.g3{display:grid;grid-template-columns:1fr 1.5fr .9fr;font-size:14px;color:var(--ink);border-bottom:1px solid var(--line)}.g3:last-child{border-bottom:none}
.g3 span{padding:9px 12px}.g3.h span{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint);background:#f6f7fa}
.g3.hi{background:var(--green-bg);font-weight:700}.g3.bad{background:var(--red-bg);color:var(--red);font-weight:700}
.cal3{padding:14px;display:flex;flex-direction:column;gap:10px}
.wks{display:flex;align-items:flex-end;gap:10px;height:150px}
.wk{flex:1;display:flex;flex-direction:column;align-items:center;gap:6px}.wk i{width:100%;border-radius:6px 6px 0 0;background:#c9b8fa}
.wk i.unk{background:repeating-linear-gradient(45deg,#fde3e4 0 8px,#fff 8px 16px);border:2px dashed var(--red)}
.wk span{font-size:12px;font-weight:700;color:var(--faint)}.cal3 small{font-size:13px;font-weight:600;color:var(--red)}
.bk{position:absolute;left:0;top:105px}
.fx3{position:absolute;left:0;right:0;bottom:0;height:150px;display:grid;grid-template-columns:repeat(3,1fr);gap:58px}
.fi{margin-top:auto;display:flex;align-items:center;gap:10px;font-size:16px;font-weight:600;color:var(--red);background:var(--red-bg);border:1px solid var(--red-line);border-radius:14px;padding:14px 16px}
""",
)

# ---------------------------------------------------------------- 8 Nova Core: terms on the same record as pricing and orders
P(
    "nova-core-terms",
    "How Nova Core handles this",
    "What a customer pays, and when, in one place",
    "Net 30/60/90 sits on the same customer record as tiered pricing, so every quote and order carries it.",
    f"""
<div class="win nc">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · Customers · Metro MRO Stores</span></div>
  <div class="ncb">
    <div class="sec"><span class="tag sl">{icon("tag", 14)} Pricing</span><div class="row2"><b>Tier B</b><span>Volume breaks from 500 units</span></div></div>
    <div class="sec hi"><span class="tag p">{icon("calendar-clock", 14)} Payment terms</span>
      <div class="opts"><em>Prepay</em><em class="on">Net 30</em><em>Net 60</em><em>Net 90</em></div></div>
    <div class="sec"><span class="tag sl">{icon("truck", 14)} Order tracking</span><div class="ol"><span class="mono">SO-9120</span><span>₹3.2 L · shipped 18 Mar</span><span class="chip p">Net 30</span><span class="chip a">In transit</span></div></div>
    <div class="sec"><span class="tag sl">{icon("history", 14)} Recent orders</span>
      <div class="ol"><span class="mono">SO-8840</span><span>₹2.4 L</span><span class="chip p">Net 30</span><span class="chip g">Delivered</span></div>
      <div class="ol"><span class="mono">SO-8712</span><span>₹1.1 L</span><span class="chip p">Net 30</span><span class="chip g">Delivered</span></div>
    </div>
  </div>
</div>
<svg class="ar" width="70" height="520" viewBox="0 0 70 520"><path d="M0 260 L52 260" stroke="#6d5df6" stroke-width="4"/><path d="M50 248 L66 260 L50 272 Z" fill="#6d5df6"/></svg>
<div class="qp card">
  <span class="tag p">{icon("sparkles", 15)} New quote · Q-5602</span>
  <div class="ql2"><span>Hex bolts, nuts and washers · 14 lines</span><b class="mono">₹3.2 L</b></div>
  <div class="ql2"><span>Price tier</span><b>Tier B, applied</b></div>
  <div class="ql2 hi"><span>Payment terms</span><b>Net 30, from the account</b></div>
  <div class="ql2"><span>Due date on the order</span><b class="mono">Invoice date + 30 days</b></div>
  <div class="ql2"><span>Shown to the buyer</span><b>On the quote and the order</b></div>
  <div class="ok2 f">{icon("circle-check", 18)} The rep doesn't set terms. The account does.</div>
  <div class="ok2 p">{icon("truck", 18)} Order tracking shows the same terms on the order</div>
</div>
""",
    css=SHARED + """
.nc{position:absolute;left:0;top:0;bottom:0;width:760px;display:flex;flex-direction:column}
.ncb{flex:1;padding:18px 22px;display:flex;flex-direction:column;gap:14px}
.sec{border:1px solid var(--line);border-radius:14px;padding:14px 16px;display:flex;flex-direction:column;gap:10px}
.sec.hi{border:2px solid var(--p300);background:var(--p50)}
.row2{display:flex;align-items:baseline;gap:14px}.row2 b{font-size:20px;color:var(--ink)}.row2 span{font-size:15px;color:var(--mute)}
.opts{display:flex;gap:8px}.opts em{font-style:normal;font-size:16px;font-weight:700;color:var(--mute);background:#fff;border:1px solid var(--line);border-radius:10px;padding:8px 16px}
.opts em.on{color:#fff;background:var(--p700);border-color:var(--p700)}
.ol{display:grid;grid-template-columns:110px 1fr auto auto;gap:10px;align-items:center;font-size:16px;color:var(--ink)}.ol .chip{font-size:13px;padding:3px 10px}
.ar{position:absolute;left:770px;top:0}
.qp{position:absolute;right:0;top:0;bottom:0;width:580px;padding:24px;display:flex;flex-direction:column;gap:12px;border:2px solid var(--p300)}
.ql2{display:flex;justify-content:space-between;gap:12px;font-size:17px;border-bottom:1px solid var(--line);padding:6px 0 12px}.ql2 span{color:var(--mute)}.ql2 b{color:var(--ink)}
.ql2.hi b{color:var(--p700)}
.ok2{display:flex;align-items:center;gap:10px;font-size:16px;font-weight:600;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:12px;padding:12px 14px}
.ok2.f{margin-top:auto}
.ok2.p{color:var(--p700);background:var(--p50);border-color:var(--p200)}
""",
)
