import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# One illustrative gifting brand: weekly units shipped over a year (week 1 = first week of January).
# Quiet base, a small March year-end bump, a festive / year-end peak in weeks 41–48, a tail in December.
W = [300] * 52
for i, v in zip(range(9, 12), [520, 640, 480]):
    W[i] = v
for i, v in zip(range(40, 48), [1400, 2200, 3100, 3600, 3300, 2600, 2000, 1500]):
    W[i] = v
for i, v in zip(range(48, 52), [700, 450, 320, 260]):
    W[i] = v
TOTAL = sum(W)
AVG = TOTAL / 52
PEAK = max(W)
TOP8 = sum(sorted(W)[-8:]) / TOTAL
NEAR_AVG = sum(1 for v in W if abs(v - AVG) / AVG <= 0.25)
assert TOTAL == 34170 and round(AVG) == 657 and PEAK == 3600
assert round(TOP8 * 100) == 58 and round(PEAK / AVG, 1) == 5.5
assert NEAR_AVG == 3  # only three weeks of the year land within ±25% of the average
IDLE = sum(AVG - v for v in W if v < AVG)
SHORT = sum(v - AVG for v in W if v > AVG)
assert round(IDLE) == round(SHORT)  # what sits idle all year equals what can't be served at peak

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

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


def year_bars(w, h, pad_l=0, pad_b=34, gap=4, label_months=True, hi=(40, 48)):
    """52 weekly bars; peak window weeks highlighted in purple, the rest slate."""
    bw = (w - pad_l - gap * 51) / 52
    top = 14
    sc = (h - pad_b - top) / PEAK
    out = ""
    for k, v in enumerate(W):
        x = pad_l + k * (bw + gap)
        bh = v * sc
        col = "#8662f2" if hi[0] <= k < hi[1] else "#cfd3e0"
        out += f'<rect x="{x:.1f}" y="{h - pad_b - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2.5" fill="{col}"/>'
    if label_months:
        for m, name in enumerate(MONTHS):
            x = pad_l + (m * 52 / 12 + 52 / 24) * (bw + gap)
            out += f'<text x="{x:.0f}" y="{h - 8}" text-anchor="middle" font-size="14" font-weight="600" fill="#9a97b5" font-family="Inter">{name}</text>'
    ay = h - pad_b - AVG * sc
    return out, ay, bw, sc


# ---------------------------------------------------------------- 0 hero: the year is not an average
bars, ay, bw, sc = year_bars(1424, 400)
x0 = 40 * (bw + 4)
x1 = 48 * (bw + 4) - 4
hero_svg = (
    f'<rect x="{x0 - 8:.0f}" y="0" width="{x1 - x0 + 16:.0f}" height="366" rx="12" fill="#f3f1fd"/>'
    + bars
    + f'<line x1="0" x2="1424" y1="{ay:.1f}" y2="{ay:.1f}" stroke="#1b1340" stroke-width="2.5" stroke-dasharray="8 6"/>'
)
P(
    "peak-not-average",
    "Seasonal demand spikes in corporate gifting",
    "Plan for the weeks that happen, not the average",
    "One gifting brand's year, week by week. The average week describes almost none of them.",
    f"""
<svg class="yr" width="1424" height="400" viewBox="0 0 1424 400">{hero_svg}</svg>
<div class="avl" style="top:{ay - 42:.0f}px">{icon("minus", 16)} Average week: {AVG:,.0f} units</div>
<div class="pk card" style="left:{x0 - 410:.0f}px">
  <span class="tag p">{icon("trending-up", 15)} Peak window · 8 weeks</span>
  <b class="mono">{TOP8 * 100:.0f}%</b><span>of the year's units</span>
  <div class="pk2"><em class="mono">{PEAK / AVG:.1f}×</em> the average in the busiest week</div>
</div>
<div class="bt5">
  <span class="chip sl">{icon("calendar", 15)} Only {NEAR_AVG} of 52 weeks land within 25% of the average</span>
  <span class="chip p">{icon("gauge", 15)} Busiest week: {PEAK:,} units, the number to plan capacity for</span>
</div>
""",
    css=SHARED + """
.yr{position:absolute;left:0;top:0}
.avl{position:absolute;left:12px;display:flex;align-items:center;gap:6px;font-size:15px;font-weight:700;color:var(--ink);background:var(--bg);padding:2px 8px;border-radius:6px}
.pk{position:absolute;top:24px;width:380px;padding:20px 24px;display:flex;flex-direction:column;gap:2px;border:2px solid var(--p300)}
.pk .tag{margin-bottom:6px}.pk b{font-size:60px;line-height:1;color:var(--ink)}.pk>span{font-size:17px;color:var(--mute)}
.pk2{margin-top:12px;padding-top:12px;border-top:1px solid var(--line);font-size:16px;color:var(--body)}.pk2 em{font-style:normal;font-weight:700;font-size:20px;color:var(--p700);margin-right:4px}
.bt5{position:absolute;left:0;right:0;bottom:0;display:flex;gap:14px}
""",
)

# ---------------------------------------------------------------- 1 averages mislead: idle all year, short at peak
CW, CH = 1384, 470
bw2 = CW / 52
sc2 = (CH - 50) / PEAK
base = CH - 30
dem = " ".join(f"L{(k + .5) * bw2:.1f} {base - v * sc2:.1f}" for k, v in enumerate(W))
capy = base - AVG * sc2
area = f"M0 {base} L0 {base - W[0] * sc2:.1f} {dem} L{CW} {base - W[-1] * sc2:.1f} L{CW} {base} Z"
avg_svg = (
    '<defs><clipPath id="above"><rect x="0" y="0" width="1400" height="' + f"{capy:.1f}" + '"/></clipPath>'
    '<clipPath id="below"><rect x="0" y="' + f"{capy:.1f}" + '" width="1400" height="400"/></clipPath></defs>'
    f'<rect x="0" y="{capy:.1f}" width="{CW}" height="{base - capy:.1f}" fill="#e7e9f0" clip-path="url(#below)"/>'
    f'<path d="{area}" fill="#ddd5fc" clip-path="url(#below)"/>'
    f'<path d="{area}" fill="#fbd5d6" clip-path="url(#above)"/>'
    f'<path d="M0 {base - W[0] * sc2:.1f} {dem}" fill="none" stroke="#6d5df6" stroke-width="3"/>'
    f'<line x1="0" x2="{CW}" y1="{capy:.1f}" y2="{capy:.1f}" stroke="#1b1340" stroke-width="2.5" stroke-dasharray="8 6"/>'
    f'<line x1="0" x2="{CW}" y1="{base}" y2="{base}" stroke="#c3c8d6"/>'
    + "".join(
        f'<text x="{(m * 52 / 12 + 52 / 24) * bw2:.0f}" y="{CH - 6}" text-anchor="middle" font-size="14" font-weight="600" fill="#9a97b5" font-family="Inter">{n}</text>'
        for m, n in enumerate(MONTHS)
    )
)
P(
    "averages-mislead",
    "Why annual averages mislead in gifting",
    "Capacity set to the average fails twice",
    f"Capacity planned for {AVG:,.0f} units a week: idle for most of the year, overwhelmed in the weeks that matter.",
    f"""
<div class="am card"><svg class="ch" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}">{avg_svg}</svg>
  <div class="cl6" style="top:{capy + 24 - 34:.0f}px">Capacity at the average · {AVG:,.0f} / week</div>
  <div class="lb6 idle" style="left:560px;top:{capy + 24 + 6:.0f}px">{icon("pause", 16)} Idle capacity, Jan–Sep</div>
  <div class="lb6 shrt" style="left:680px;top:110px">{icon("alert-triangle", 16)} Orders beyond capacity at peak: {SHORT:,.0f} units</div>
</div>
""",
    css=SHARED + """
.am{position:absolute;inset:0;padding:30px 20px 0}
.am .ch{position:absolute;left:20px;top:24px}
.cl6{position:absolute;left:34px;font-size:15px;font-weight:700;color:var(--ink);background:#fff;padding:2px 8px;border-radius:6px}
.lb6{position:absolute;display:flex;align-items:center;gap:8px;font-size:16px;font-weight:700;border-radius:999px;padding:7px 14px}
.lb6.idle{color:#4b5470;background:#fff;border:1px solid #dde1ea}
.lb6.shrt{color:var(--red);background:#fff;border:1px solid var(--red-line)}
""",
)

# ---------------------------------------------------------------- 2 step 1: what the peak actually looks like
LEAD_BUCKETS = [("Under 2 wks", 22), ("2–3 wks", 31), ("3–5 wks", 29), ("Over 5 wks", 18)]
assert sum(p for _, p in LEAD_BUCKETS) == 100
LOST = [("Declined, no capacity", 21, 8.4), ("Delivered late", 9, 3.6), ("Rushed at a loss", 8, 2.2)]
LOST_N = sum(n for _, n, _ in LOST)
LOST_V = sum(v for _, _, v in LOST)
assert LOST_N == 38 and round(LOST_V, 1) == 14.2
SKUS = [("Steel bottle", 18), ("Desk hamper", 13), ("Notebook set", 9), ("Tea gift box", 7), ("Laptop sleeve", 6), ("Travel mug", 5)]
SKU_SHARE = sum(p for _, p in SKUS)
assert SKU_SHARE == 58

mini, *_ = year_bars(656, 120, pad_b=4, gap=2, label_months=False)
P(
    "know-your-peak",
    "Step 1: Establish what your peak looks like",
    "Measure the peak from last year's data",
    "Four numbers from your own history, not from a sense of how busy it felt.",
    f"""
<div class="kp card">
  <span class="tag p">{icon("calendar-range", 15)} Share in the top 8 weeks</span>
  <div class="kp1"><b class="mono">{TOP8 * 100:.0f}%</b><span>of annual units</span></div>
  <svg width="656" height="120" viewBox="0 0 656 120">{mini}</svg>
</div>
<div class="kp card kp-r">
  <span class="tag p">{icon("hourglass", 15)} Ordered how long before the arrive-by date</span>
  <div class="hb">{"".join(f'<div><em style="height:{p * 3.2:.0f}px" class="{"hot" if i < 2 else ""}"></em><b class="mono">{p}%</b><span>{lbl}</span></div>' for i, (lbl, p) in enumerate(LEAD_BUCKETS))}</div>
  <small>{LEAD_BUCKETS[0][1] + LEAD_BUCKETS[1][1]}% arrive inside three weeks of the deadline</small>
</div>
<div class="kp card kp-b">
  <span class="tag rd">{icon("circle-x", 15)} What you turned away last peak</span>
  <div class="kp1"><b class="mono">{LOST_N}</b><span>orders · ₹{LOST_V:.1f} L that revenue reports never show</span></div>
  <div class="ls">{"".join(f'<div><span>{t}</span><b class="mono">{n}</b><em class="mono">₹{v:.1f} L</em></div>' for t, n, v in LOST)}</div>
</div>
<div class="kp card kp-r kp-b">
  <span class="tag p">{icon("boxes", 15)} Where the peak concentrates</span>
  <div class="sk">{"".join(f'<div><span>{t}</span><i style="width:{p * 15}px"></i><b class="mono">{p}%</b></div>' for t, p in SKUS)}</div>
  <small>6 of 140 SKUs carry {SKU_SHARE}% of peak units</small>
</div>
""",
    css=SHARED + """
.kp{position:absolute;left:0;top:0;width:700px;height:254px;padding:18px 22px;display:flex;flex-direction:column;gap:8px}
.kp-r{left:auto;right:0}.kp-b{top:auto;bottom:0}
.kp1{display:flex;align-items:baseline;gap:12px}.kp1 b{font-size:46px;line-height:1.05;color:var(--ink)}.kp1 span{font-size:16px;color:var(--mute)}
.kp svg{margin-top:auto}
.hb{flex:1;display:flex;align-items:flex-end;gap:16px}
.hb div{flex:1;display:flex;flex-direction:column;align-items:center;gap:3px}
.hb em{width:100%;border-radius:8px 8px 0 0;background:#cfd3e0}.hb em.hot{background:var(--p600)}
.hb b{font-size:16px;color:var(--ink)}.hb span{font-size:13px;color:var(--mute)}
.kp small{font-size:15px;font-weight:600;color:var(--p700)}
.ls{margin-top:auto;display:flex;flex-direction:column;border:1px solid var(--line);border-radius:12px}
.ls div{display:flex;align-items:center;padding:8px 14px;font-size:15px;color:var(--ink)}.ls div+div{border-top:1px solid var(--line)}
.ls span{flex:1}.ls b{width:50px;font-size:15px}.ls em{font-style:normal;width:80px;text-align:right;color:var(--red);font-size:15px}
.sk{flex:1;display:flex;flex-direction:column;justify-content:center;gap:5px}
.sk div{display:flex;align-items:center;gap:10px;font-size:14px;color:var(--ink)}
.sk span{width:120px}.sk i{height:16px;border-radius:5px;background:var(--p500)}.sk b{font-size:14px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 3 step 2: backward schedule from the arrive-by date
ARRIVE = date(2026, 12, 11)
TRANSIT, PRODUCE, PROOF, SUPPLIER = 3, 18, 6, 56
SHIP = ARRIVE - timedelta(days=TRANSIT)
PROD = SHIP - timedelta(days=PRODUCE)
FINAL = PROD - timedelta(days=PROOF)
COMMIT = FINAL - timedelta(days=SUPPLIER)
assert (ARRIVE - FINAL).days == 27  # orders finalise about four weeks before the deadline
assert COMMIT == date(2026, 9, 19), COMMIT
VIS = 9  # % of the season's orders already placed on the commit date
fd = lambda d: d.strftime("%-d %b")  # noqa: E731
ORD = {COMMIT: VIS, date(2026, 10, 3): 21, date(2026, 10, 17): 40, date(2026, 10, 31): 66, FINAL: 92, PROD: 100, ARRIVE: 100}
SPAN = (ARRIVE - COMMIT).days
px = lambda d: (d - COMMIT).days / SPAN * 100  # noqa: E731
ocp = [((d - COMMIT).days / SPAN * 1286, 140 - v * 1.3) for d, v in ORD.items()]
ocv = (
    f'<path d="M0 140 ' + " ".join(f"L{x:.1f} {y:.1f}" for x, y in ocp) + ' L1286 140 Z" fill="#ebe7fd"/>'
    + '<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in ocp) + '" fill="none" stroke="#8662f2" stroke-width="3" vector-effect="non-scaling-stroke"/>'
    + f'<line x1="0" x2="1286" y1="140" y2="140" stroke="#c3c8d6"/>'
)
segs = [
    ("Supplier lead time", COMMIT, FINAL, "sup", f"{SUPPLIER // 7} weeks"),
    ("Proofing", FINAL, PROD, "pp", f"{PROOF} days"),
    ("Production and customisation", PROD, SHIP, "pp", f"{PRODUCE} days"),
    ("Transit", SHIP, ARRIVE, "pp tn", f"{TRANSIT}d"),
]
P(
    "plan-backward-from-arrival",
    "Step 2: Work backward from arrival dates",
    "The stock decision comes before the orders do",
    "Count back from a fixed event date through every link, including the supplier's lead time.",
    f"""
<div class="bk card">
  <div class="bk-h"><span class="tag sl">{icon("arrow-left", 15)} Counting back from the event</span><span class="chip g">{icon("flag", 15)} Arrive by {fd(ARRIVE)}</span></div>
  <div class="tr">
    {"".join(f'<div class="sg {c}" style="left:{px(a):.2f}%;width:{px(b) - px(a):.2f}%"><b>{t}</b><span class="mono">{d}</span></div>' for t, a, b, c, d in segs)}
  </div>
  <div class="ds">
    {"".join(f'<div class="dt{" cm" if d == COMMIT else ""}{" fn" if d == FINAL else ""}{" pa" if d == PROD else ""}" style="left:{px(d):.2f}%"><i></i><b class="mono">{fd(d)}</b><span>{lbl}</span></div>' for d, lbl in [(COMMIT, "Commit stock"), (FINAL, "Orders finalise"), (PROD, "Proof approved"), (ARRIVE, "Event")])}
  </div>
  <div class="vz">
    <span class="tag sl">{icon("eye", 15)} Share of the season's orders placed</span>
    <svg class="oc" width="1286" height="150" viewBox="0 0 1286 150" preserveAspectRatio="none">{ocv}</svg>
    <div class="oc1" style="left:calc(40px + {px(COMMIT):.2f}%)"><b class="mono">{VIS}%</b> placed when stock is committed</div>
    <div class="oc2" style="left:calc(40px + (100% - 80px) * {px(FINAL) / 100:.4f})"><b class="mono">{ORD[FINAL]}%</b> by finalisation</div>
  </div>
</div>
""",
    css=SHARED + """
.bk{position:absolute;inset:0;padding:22px 28px}
.bk-h{display:flex;justify-content:space-between;align-items:center}
.tr{position:relative;height:90px;margin:28px 40px 0}
.sg{position:absolute;top:0;bottom:0;border-radius:12px;display:flex;flex-direction:column;justify-content:center;padding:0 14px;gap:2px;overflow:hidden;border:2px solid #fff}
.sg b{font-size:16px;color:var(--ink);white-space:nowrap}.sg span{font-size:14px;color:var(--mute);white-space:nowrap}
.sg.sup{background:var(--amber-bg);border-color:#f3dc9b}.sg.sup b{color:var(--amber)}
.sg.pp{background:var(--p100)}
.sg.tn{overflow:visible}.sg.tn b{position:absolute;right:0;top:-28px;font-size:14px}.sg.tn span{font-size:13px}.sg.tn{padding:0;align-items:center}
.ds{position:relative;height:100px;margin:0 40px}
.dt{position:absolute;top:0;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:2px;white-space:nowrap}
.dt i{width:2px;height:16px;background:#c3c8d6}.dt b{font-size:15px;color:var(--ink)}.dt span{font-size:13px;color:var(--mute)}
.dt.cm{transform:none;align-items:flex-start}.dt.cm i{background:var(--amber)}.dt.cm b{color:var(--amber)}
.dt.fn i{background:var(--p600)}.dt.pa i{height:58px}.dt.pa{z-index:1}
.dt:last-child{transform:translateX(-100%);align-items:flex-end}
.vz{position:absolute;left:28px;right:28px;bottom:20px;height:200px;border-top:1px solid var(--line);padding-top:14px}
.oc{position:absolute;left:40px;right:40px;bottom:0;width:calc(100% - 80px)}
.oc1,.oc2{position:absolute;font-size:15px;color:var(--mute);white-space:nowrap;background:#fff;padding:2px 6px;border-radius:6px}
.oc1{bottom:34px;margin-left:8px}.oc1 b{color:var(--amber);font-size:17px}
.oc2{top:40px;transform:translateX(-100%);margin-left:-10px}.oc2 b{color:var(--p700);font-size:17px}
""",
)

# ---------------------------------------------------------------- 4 step 3: commit early vs keep flexible; blank vs decorated
commit = [("Long supplier lead time", "8–12 wks"), ("Consistent top sellers", "3 yrs steady"), ("Base used across configurations", "9 SKUs"), ("Custom supplier runs", "MOQ 2,000")]
flex = [("Short, reliable lead time", "1–2 wks"), ("New or unproven", "no history"), ("One client's programme", "not contracted"), ("High obsolescence risk", "this year only")]
progs = [("Bank · client gifts", "#3d6fd8"), ("Pharma · sales kits", "#12a27e"), ("IT firm · onboarding", "#c27803")]
fan = "".join(f'<path d="M150 90 C230 90 230 {30 + k * 60} 310 {30 + k * 60}" stroke="#a07cf5" stroke-width="2.5" fill="none"/>' for k in range(3))


def btl(x, y, fill, edge, logo=None):
    s = (
        f'<rect x="{x + 14}" y="{y}" width="20" height="10" rx="3" fill="#3b4363"/>'
        f'<path d="M{x + 12} {y + 10} L{x + 36} {y + 10} L{x + 42} {y + 22} L{x + 6} {y + 22} Z" fill="{fill}" stroke="{edge}" stroke-width="2"/>'
        f'<rect x="{x + 4}" y="{y + 20}" width="40" height="92" rx="9" fill="{fill}" stroke="{edge}" stroke-width="2"/>'
    )
    if logo:
        s += f'<circle cx="{x + 24}" cy="{y + 62}" r="9" fill="{logo}"/>'
    return s


P(
    "commit-or-keep-flexible",
    "Step 3: Separate what to pre-commit",
    "Commit to blanks, not to bets",
    "Pre-commit where lead time and history justify the cash. A blank can still go to whichever programme lands.",
    f"""
<div class="cf card">
  <div class="cfc"><span class="tag a">{icon("lock", 15)} Commit early</span>{"".join(f'<div class="ci"><span>{t}</span><em class="mono">{d}</em></div>' for t, d in commit)}</div>
  <div class="cfc"><span class="tag g">{icon("unlock", 15)} Keep flexible</span>{"".join(f'<div class="ci g"><span>{t}</span><em class="mono">{d}</em></div>' for t, d in flex)}</div>
</div>
<div class="bd card">
  <span class="tag p">{icon("git-fork", 15)} Blank stock keeps options open</span>
  <div class="bdr">
    <svg width="330" height="180" viewBox="0 0 330 180">{fan}{btl(70, 34, "#f4f5f9", "#c9cdd9")}</svg>
    <div class="pg">{"".join(f'<div><i style="background:{c}"></i>{t}</div>' for t, c in progs)}</div>
  </div>
  <div class="bdr lk">
    <svg width="330" height="130" viewBox="0 0 330 130"><path d="M150 65 L310 65" stroke="#e5484d" stroke-width="2.5" stroke-dasharray="6 5"/>{btl(70, 8, "#3d6fd8", "#2f58b0", "#ffffff")}</svg>
    <div class="pg"><div><i style="background:#3d6fd8"></i>Bank only, if it orders</div></div>
  </div>
  <small>Blank: 1 commitment, 3 possible programmes. Decorated: 1 programme or write-off.</small>
</div>
""",
    css=SHARED + """
.cf{position:absolute;left:0;top:0;bottom:0;width:720px;padding:22px;display:flex;gap:16px}
.cfc{flex:1;display:flex;flex-direction:column;gap:10px}
.cfc .tag{margin-bottom:4px}
.ci{flex:1;display:flex;flex-direction:column;justify-content:center;gap:4px;border:1px solid #f3dc9b;background:var(--amber-bg);border-radius:12px;padding:0 16px}
.ci span{font-size:17px;font-weight:600;color:var(--ink)}.ci em{font-style:normal;font-size:14px;color:var(--amber)}
.ci.g{border-color:var(--green-line);background:var(--green-bg)}.ci.g em{color:var(--green)}
.bd{position:absolute;right:0;top:0;bottom:0;width:676px;padding:22px 24px;display:flex;flex-direction:column;gap:6px}
.bdr{flex:1;display:flex;align-items:center}
.bdr svg{flex:none}
.pg{display:flex;flex-direction:column;gap:30px;margin-left:-14px}
.pg div{display:flex;align-items:center;gap:10px;font-size:16px;font-weight:600;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:10px;padding:5px 12px}
.pg i{width:12px;height:12px;border-radius:50%}
.lk{border-top:1px solid var(--line);padding-top:6px}
.lk .pg div{border-color:var(--red-line);color:var(--red)}
.bd small{margin-top:auto;font-size:15px;font-weight:600;color:var(--p700)}
""",
)

# ---------------------------------------------------------------- 5 step 4: capacity, not just inventory (the narrowest pipe sets the flow)
STAGES = [("Stock on hand", "package", 6000), ("Quoting", "file-text", 3000), ("Decoration", "brush", 2400), ("Packing and shipping", "truck", 2800)]
FLOW = min(c for *_, c in STAGES)
OVER = PEAK - FLOW
assert FLOW == 2400 and OVER == 1200
pipe = ""
SW = 300
for k, (t, ic, c) in enumerate(STAGES):
    hgt = c / 6000 * 220
    y = 150 - hgt / 2
    col = "#fbd5d6" if c == FLOW else "#ddd5fc"
    edge = "#e5484d" if c == FLOW else "#a07cf5"
    pipe += f'<rect x="{120 + k * SW}" y="{y:.0f}" width="{SW}" height="{hgt:.0f}" fill="{col}" stroke="{edge}" stroke-width="2.5"/>'
flow_h = FLOW / 6000 * 220
pipe += f'<rect x="120" y="{150 - flow_h / 2:.0f}" width="{SW * 4}" height="{flow_h:.0f}" fill="#8662f2" opacity=".35"/>'
pipe += '<path d="M0 150 L104 150" stroke="#6d5df6" stroke-width="8"/><path d="M100 134 L120 150 L100 166 Z" fill="#6d5df6"/>'
pipe += f'<path d="M{120 + SW * 4} 150 L{120 + SW * 4 + 50} 150" stroke="#6d5df6" stroke-width="8"/>'
pipe += f'<path d="M{120 + SW * 2 + SW / 2} {150 - flow_h / 2 - 4:.0f} C{120 + SW * 2 + SW / 2} {150 - flow_h / 2 - 50:.0f} {120 + SW * 2 + SW / 2 + 40} {150 - flow_h / 2 - 50:.0f} {120 + SW * 2 + SW / 2 + 70} {150 - flow_h / 2 - 50:.0f}" stroke="#e5484d" stroke-width="2.5" fill="none" stroke-dasharray="5 4"/>'
P(
    "capacity-not-inventory",
    "Step 4: Plan capacity, not just inventory",
    "Stock is the widest pipe. The narrowest sets the week.",
    "Peak-week throughput in units: whatever has the lowest ceiling decides what ships.",
    f"""
<div class="cp card">
  <div class="dm"><span class="tag p">Peak week</span><b class="mono">{PEAK:,}</b><span>units ordered</span></div>
  <svg class="pp" width="1390" height="300" viewBox="0 0 1390 300">{pipe}</svg>
  <div class="cpl">{"".join(f'<div class="{"bn" if c == FLOW else ""}">{icon(ic, 17)}<b>{t}</b><span class="mono">{c:,} / wk</span></div>' for t, ic, c in STAGES)}</div>
  <div class="ov">{icon("alert-triangle", 16)} {OVER:,} units a week over the decoration ceiling</div>
  <div class="ot"><b class="mono">{FLOW:,}</b><span>ship</span></div>
</div>
<div class="nt">
  <span class="chip sl">{icon("file-text", 15)} Manual quoting shrinks exactly when requests surge</span>
  <span class="chip sl">{icon("users", 15)} Temporary staff are hired and trained before the peak</span>
  <span class="chip sl">{icon("calendar-x", 15)} Carrier cut-offs shorten the window further</span>
</div>
""",
    css=SHARED + """
.cp{position:absolute;left:0;right:0;top:0;height:440px}
.pp{position:absolute;left:0;top:70px}
.dm{position:absolute;left:24px;top:20px;display:flex;align-items:baseline;gap:10px}.dm b{font-size:30px;color:var(--ink)}.dm span{font-size:15px;color:var(--mute)}
.cpl{position:absolute;left:120px;top:356px;width:1200px;display:flex}
.cpl div{flex:1;display:flex;align-items:center;justify-content:center;gap:8px;font-size:16px;color:var(--p700)}
.cpl b{color:var(--ink)}.cpl span{font-size:14px;color:var(--mute)}
.cpl .bn,.cpl .bn span{color:var(--red)}
.ov{position:absolute;left:802px;top:104px;display:flex;gap:8px;align-items:center;font-size:15px;font-weight:700;color:var(--red);background:#fff;border:1px solid var(--red-line);border-radius:999px;padding:6px 14px}
.ot{position:absolute;right:16px;top:236px;display:flex;flex-direction:column;align-items:flex-end}.ot b{font-size:26px;color:var(--ink)}.ot span{font-size:14px;color:var(--mute)}
.nt{position:absolute;left:0;right:0;bottom:0;display:flex;gap:12px}
""",
)

# ---------------------------------------------------------------- 6 step 5: a checkpoint early enough to act on
WS, WE = 30, 52
FC = {w: 0 for w in range(WS, WE + 1)}
cum = 0
for w in range(WS, WE + 1):
    cum += W[w - 1] * (1 if w < 36 else 1)
    FC[w] = cum
UP = 1.22  # actual orders run 22% above forecast from the first early signals
ACT = {w: FC[w] * (1 + (UP - 1) * min(1, max(0, (w - 30) / 2))) for w in FC}
LEAD_W = 8
GOOD, LATE = 32, 43
assert GOOD + LEAD_W < 41 and LATE + LEAD_W > 48  # the early check lands before the peak; the late one after it
gw, gh = 1000, 456
xs = lambda w: 40 + (w - WS) / (WE - WS) * (gw - 60)  # noqa: E731
ys = lambda v: gh - 40 - v / (ACT[WE] * 1.05) * (gh - 70)  # noqa: E731
fcl = " ".join(f"{'M' if i == 0 else 'L'}{xs(w):.1f} {ys(v):.1f}" for i, (w, v) in enumerate(FC.items()))
acl = " ".join(f"{'M' if i == 0 else 'L'}{xs(w):.1f} {ys(v):.1f}" for i, (w, v) in enumerate(ACT.items()) if w <= LATE)
ck = (
    f'<rect x="{xs(40.5):.0f}" y="20" width="{xs(48.5) - xs(40.5):.0f}" height="{gh - 60}" fill="#f3f1fd"/>'
    f'<text x="{(xs(40.5) + xs(48.5)) / 2:.0f}" y="44" text-anchor="middle" font-size="14" font-weight="700" fill="#6d5df6" font-family="Inter">PEAK</text>'
    f'<line x1="40" x2="{gw - 20}" y1="{gh - 40}" y2="{gh - 40}" stroke="#c3c8d6"/>'
    f'<path d="{fcl}" fill="none" stroke="#9a97b5" stroke-width="3" stroke-dasharray="8 6"/>'
    f'<path d="{acl}" fill="none" stroke="#6d5df6" stroke-width="4"/>'
    + "".join(
        f'<text x="{xs(w):.0f}" y="{gh - 14}" text-anchor="middle" font-size="13" font-weight="600" fill="#9a97b5" font-family="Inter">Wk {w}</text>'
        for w in range(WS, WE + 1, 4)
    )
)
gy = ys(ACT[GOOD])
ck += f'<rect x="{xs(GOOD) + 16:.0f}" y="{gy - 64:.0f}" width="170" height="30" rx="15" fill="#fff" stroke="#c9b8fa"/>'
ck += f'<path d="M{xs(GOOD) + 6:.0f} {gy - 8:.0f} L{xs(GOOD) + 30:.0f} {gy - 34:.0f}" stroke="#a07cf5" stroke-width="2"/>'
ck += f'<text x="{xs(GOOD) + 101:.0f}" y="{gy - 44:.0f}" text-anchor="middle" font-size="14" font-weight="700" fill="#6d5df6" font-family="Inter">+{round((UP - 1) * 100)}% vs forecast</text>'
for w, col, lbl in [(GOOD, "#12a27e", "Reorder lands"), (LATE, "#e5484d", "Reorder lands")]:
    y = ys(ACT[w])
    ck += f'<line x1="{xs(w):.0f}" x2="{xs(w):.0f}" y1="50" y2="{gh - 40}" stroke="{col}" stroke-width="2.5"/>'
    ck += f'<circle cx="{xs(w):.0f}" cy="{y:.0f}" r="7" fill="{col}"/>'
    yy = 128 if w == GOOD else 76
    ck += f'<path d="M{xs(w):.0f} {yy} L{xs(w + LEAD_W) - 6:.0f} {yy}" stroke="{col}" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M{xs(w + LEAD_W) - 10:.0f} {yy - 6} L{xs(w + LEAD_W):.0f} {yy} L{xs(w + LEAD_W) - 10:.0f} {yy + 6} Z" fill="{col}"/>'
    ck += f'<text x="{xs(w + LEAD_W) - 4:.0f}" y="{yy - 10}" text-anchor="end" font-size="14" font-weight="700" fill="{col}" font-family="Inter">Reorder lands wk {w + LEAD_W}</text>'
P(
    "checkpoint-before-lead-time",
    "Step 5: Build a decision point",
    "Check the forecast while a reorder can still arrive",
    f"Orders run {round((UP - 1) * 100)}% above forecast. With an {LEAD_W}-week supplier lead time, the week you check decides everything.",
    f"""
<div class="ckc card">
  <div class="lg7"><span><i class="fc"></i>Forecast</span><span><i class="ac"></i>Actual orders, cumulative</span></div>
  <svg width="{gw}" height="{gh}" viewBox="0 0 {gw} {gh}">{ck}</svg>
</div>
<div class="ckr">
  <div class="cko card g">
    <span class="tag g">{icon("check-circle", 15)} Checkpoint at week {GOOD}</span>
    <b>Early signal, still time</b>
    <span class="sm7">Orders already 22% over forecast. A reorder now lands in week {GOOD + LEAD_W}, before the peak</span>
  </div>
  <div class="cko card rd">
    <span class="tag rd">{icon("x-circle", 15)} Checkpoint at week {LATE}</span>
    <b>Accurate, and too late</b>
    <span class="sm7">The shortfall is certain. A reorder lands in week {LATE + LEAD_W}, after the peak has passed</span>
  </div>
</div>
""",
    css=SHARED + """
.ckc{position:absolute;left:0;top:0;bottom:0;width:1040px;padding:16px 20px 0}
.ckc svg{margin-top:4px}
.lg7{display:flex;gap:22px;font-size:15px;font-weight:600;color:var(--ink)}.lg7 span{display:flex;align-items:center;gap:8px}
.lg7 i{width:26px}.lg7 .fc{border-top:3px dashed #9a97b5}.lg7 .ac{border-top:4px solid #6d5df6}
.ckr{position:absolute;right:0;top:0;bottom:0;width:356px;display:flex;flex-direction:column;gap:16px}
.cko{flex:1;padding:22px;display:flex;flex-direction:column;justify-content:center;gap:10px}
.cko b{font-size:24px;line-height:1.2;color:var(--ink)}.sm7{font-size:16px;color:var(--mute);line-height:1.45}
.cko.g{border:2px solid var(--green-line)}.cko.rd{border:2px solid var(--red-line)}
""",
)

# ---------------------------------------------------------------- 7 step 6: do the infrastructure work in the off-season
import math  # noqa: E402

PH = [
    ("Review the peak", 0, 1, "#ebe7fd", "#6d5df6", "Jan"),
    ("Change systems", 1, 6, "#d8f3ea", "#12a27e", "Feb–Jun"),
    ("Run it live, fix", 6, 8, "#e3edfc", "#3d6fd8", "Jul–Aug"),
    ("Commit stock", 8, 9, "#fff1d6", "#c27803", "Sep"),
    ("Peak: freeze changes", 9, 12, "#fde3e4", "#e5484d", "Oct–Dec"),
]
CX, CY, R0, R1 = 260, 260, 150, 236


def arc(a0, a1, r0, r1):
    t0, t1 = a0 / 12 * 2 * math.pi - math.pi / 2, a1 / 12 * 2 * math.pi - math.pi / 2
    big = 1 if a1 - a0 > 6 else 0
    p = lambda r, t: f"{CX + r * math.cos(t):.1f} {CY + r * math.sin(t):.1f}"  # noqa: E731
    return f"M{p(r1, t0)} A{r1} {r1} 0 {big} 1 {p(r1, t1)} L{p(r0, t1)} A{r0} {r0} 0 {big} 0 {p(r0, t0)} Z"


ring = "".join(f'<path d="{arc(a, b, R0, R1)}" fill="{f}" stroke="#fff" stroke-width="5"/>' for _, a, b, f, _, _ in PH)
for m, n in enumerate(MONTHS):
    t = (m + .5) / 12 * 2 * math.pi - math.pi / 2
    ring += f'<text x="{CX + (R1 - 22) * math.cos(t):.1f}" y="{CY + (R1 - 22) * math.sin(t) + 5:.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="#4b5470" font-family="Inter">{n}</text>'
ring += f'<circle cx="{CX}" cy="{CY}" r="{R0 - 14}" fill="#fff" stroke="#e8e5f6" stroke-width="2"/>'
P(
    "fix-it-in-the-off-season",
    "Step 6: Do the infrastructure work in the off-season",
    "Fix it in February, not in October",
    "The pain is loudest at peak. The time to act on it is the slow months that follow.",
    f"""
<div class="cyc card">
  <svg width="520" height="520" viewBox="0 0 520 520">{ring}</svg>
  <div class="ctr"><b>One gifting year</b><span>Change in the quiet months, run it before it matters</span></div>
</div>
<div class="phs">
  {"".join(f'<div class="ph card" style="--c:{c};--f:{f}"><em class="mono">{mo}</em><b>{t}</b><span>{d}</span></div>' for (t, _, _, f, c, mo), d in zip(PH, ["List what broke: quotes that queued, orders declined, stock that ran out", "New quoting process, inventory system or fulfilment workflow", "Use it on normal orders so the team knows it before volume arrives", "Commit long-lead stock against the new numbers", "No new systems. Run what's been tested."]))}
</div>
""",
    css=SHARED + """
.cyc{position:absolute;left:0;top:0;bottom:0;width:560px;display:flex;align-items:center;justify-content:center}
.cyc svg{width:500px;height:500px}
.ctr{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:220px;text-align:center;display:flex;flex-direction:column;gap:6px}
.ctr b{font-size:22px;color:var(--ink)}.ctr span{font-size:15px;color:var(--mute);line-height:1.4}
.phs{position:absolute;left:592px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:10px}
.ph{flex:1;display:grid;grid-template-columns:110px 1fr;grid-template-rows:auto auto;column-gap:16px;align-content:center;padding:0 20px;border-left:6px solid var(--c)}
.ph em{grid-row:1/3;align-self:center;font-style:normal;font-size:15px;font-weight:700;color:var(--c);background:var(--f);border-radius:8px;padding:6px 8px;text-align:center}
.ph b{font-size:18px;color:var(--ink)}.ph span{font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 8 Nova Core: ATP across warehouses + quotes flagged against stock at peak
WH = [("Steel bottle, blank", 1800, 640, 900), ("Desk hamper base", 950, 420, 300), ("Tea gift box", 2200, 1500, 0), ("Notebook set", 1400, 1100, 600)]
rows = ""
for name, blr, res, delhi in WH:
    atp = blr + delhi - res
    rows += f'<tr><td>{name}</td><td class="mono">{blr:,}</td><td class="mono">{delhi:,}</td><td class="mono">{res:,}</td><td class="mono atp">{atp:,}</td></tr>'
NEED = 2400
ATP0 = WH[0][1] + WH[0][3] - WH[0][2]
assert ATP0 == 2060 and NEED - ATP0 == 340
P(
    "nova-core-peak-planning",
    "How Nova Core supports seasonal planning",
    "Quote at peak against stock you can actually promise",
    "Available-to-promise across warehouses in real time, and large quotes flagged against it before they're confirmed.",
    f"""
<div class="win nv">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · Inventory · Available to promise</span></div>
  <div class="nvb">
    <table><thead><tr><th>Item</th><th>Bengaluru</th><th>Delhi</th><th>Reserved</th><th>ATP</th></tr></thead><tbody>{rows}</tbody></table>
    <div class="lv">{icon("refresh-cw", 14)} Live · updates as quotes are accepted and orders ship</div>
  </div>
</div>
<svg class="cn9" width="64" height="520" viewBox="0 0 64 520"><path d="M0 230 L48 230" stroke="#6d5df6" stroke-width="4"/><path d="M44 220 L58 230 L44 240 Z" fill="#6d5df6"/></svg>
<div class="qf card">
  <span class="tag p">{icon("sparkles", 15)} AI Quote Engine · Q-4418</span>
  <b>{NEED:,} steel bottles for a bank's year-end client gifts</b>
  <div class="fl">{icon("alert-triangle", 18)}<div><b>Needs {NEED:,} · {ATP0:,} available to promise</b><span>{NEED - ATP0} short. Flagged before the quote is confirmed.</span></div></div>
  <div class="op">
    <div>{icon("truck", 16)} Transfer 340 from the inbound PO, lands wk 44</div>
    <div>{icon("calendar", 16)} Or split delivery: {ATP0:,} now, 340 in wk 45</div>
  </div>
  <div class="hd">{icon("lock", 16)} {ATP0:,} held for Q-4418 for 7 days, off-limits to other quotes</div>
  <div class="qq">{icon("list-checks", 16)} 46 peak-week quotes priced with no manual queue</div>
</div>
""",
    css=SHARED + """
.nv{position:absolute;left:0;top:0;bottom:0;width:800px;display:flex;flex-direction:column}
.nvb{flex:1;padding:16px 20px;display:flex;flex-direction:column;gap:14px}
table{width:100%;border-collapse:collapse}
th{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--faint);text-align:right;padding:10px 12px;border-bottom:1px solid var(--line)}
th:first-child,td:first-child{text-align:left}
td{font-size:17px;color:var(--ink);text-align:right;padding:0 12px;height:76px;border-bottom:1px solid var(--line)}
td.atp{font-weight:700;color:var(--green)}
.lv{margin-top:auto;display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:var(--green);background:var(--green-bg);border-radius:10px;padding:10px 14px}
.cn9{position:absolute;left:806px;top:0}
.qf{position:absolute;right:0;top:0;bottom:0;width:550px;padding:22px 24px;display:flex;flex-direction:column;gap:14px;border:2px solid var(--p300)}
.qf>b{font-size:22px;line-height:1.25;color:var(--ink)}
.fl{display:flex;gap:12px;align-items:flex-start;background:var(--amber-bg);border:1px solid #f3dc9b;border-radius:12px;padding:12px 14px;color:var(--amber)}
.fl b{display:block;font-size:17px;color:var(--ink)}.fl span{font-size:15px;color:var(--amber);font-weight:600}
.op{display:flex;flex-direction:column;gap:8px}
.op div{display:flex;align-items:center;gap:10px;font-size:16px;color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:10px 14px}.op svg{color:var(--p700);flex:none}
.hd{display:flex;align-items:center;gap:10px;font-size:15px;font-weight:600;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:10px;padding:10px 14px}
.qq{margin-top:auto;display:flex;align-items:center;gap:10px;font-size:15px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:10px;padding:10px 14px}
""",
)
