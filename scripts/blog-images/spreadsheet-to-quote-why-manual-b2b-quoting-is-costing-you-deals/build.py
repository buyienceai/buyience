import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# Third parties in neutral slate; Buyience in purple. One illustrative request: 400 units, three suppliers.
# Stage hours (work / wait): request waits 5, pricing 2.5, stock 0.5 + 2.5 wait, approval 18 wait, document 1 = 29.5 h.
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

STAGES = [  # name, icon, work h, wait h
    ("Request waits", "inbox", 0, 5),
    ("Pricing checked by hand", "calculator", 2.5, 0),
    ("Stock checked separately", "warehouse", 0.5, 2.5),
    ("Approval", "user-check", 0, 18),
    ("Document built", "file-text", 1, 0),
]
WORK = sum(w for _, _, w, _ in STAGES)
WAIT = sum(t for _, _, _, t in STAGES)
assert (WORK, WAIT) == (4, 25.5)

# ---------------------------------------------------------------- 0 hero: lost-deal reasons vs the real cause
deals = [
    ("Fab Works · 400 × M12 bolts", "Lost to competitor", "Quote sent on day 3, theirs on day 1"),
    ("Delta Engineering · MRO kit", "Price", "Quoted on a 2-month-old cost sheet"),
    ("Sunrise Pumps · fittings", "Went quiet", "Complete quote waited 18 h for approval"),
    ("Kaveri Tools · consumables", "Lost to competitor", "Stock check stalled the quote a day"),
]
rows = "".join(
    f'<div class="dr"><span class="dn">{n}</span><span class="st">Closed lost</span><span class="rs">{r}</span></div>' for n, r, _ in deals
)
causes = "".join(f'<div class="cz" style="top:{y - 40}px">{icon("file-spreadsheet", 18)}<span>{c}</span></div>' for (_, _, c), y in zip(deals, (143, 251, 359, 467)))
wires = "".join(
    f'<path d="M0 {y} C60 {y} 60 {y} 120 {y}" stroke="#c9b8fa" stroke-width="3" fill="none" stroke-dasharray="7 6"/><circle cx="0" cy="{y}" r="6" fill="#6d5df6"/><circle cx="120" cy="{y}" r="6" fill="#6d5df6"/>'
    for y in (143, 251, 359, 467)
)
P(
    "the-reason-field",
    "Spreadsheet-to-quote",
    "The spreadsheet is never in the reason field",
    "Manual quoting loses deals that get logged as price, competitor or silence.",
    f"""
<div class="win crm">
  <div class="wb"><i></i><i></i><i></i><span>CRM · Lost deals this quarter</span></div>
  <div class="hd"><span>Deal</span><span>Stage</span><span>Loss reason</span></div>
  {rows}
</div>
<svg class="wr" width="120" height="520" viewBox="0 0 120 520">{wires}</svg>
<div class="side">
  <span class="tag p">{icon("search", 15)} What actually happened</span>
  {causes}
</div>
""",
    css=SHARED + """
.crm{position:absolute;left:0;top:0;bottom:0;width:820px}
.hd,.dr{display:grid;grid-template-columns:1fr 130px 210px;gap:14px;align-items:center;padding:0 22px}
.hd{height:44px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--faint);border-bottom:1px solid var(--line)}
.dr{height:108px;border-bottom:1px solid #f0eff7}.dr:last-child{border-bottom:0}
.dn{font-size:18px;font-weight:600;color:var(--ink)}
.st{font-size:14px;font-weight:600;color:var(--red);background:var(--red-bg);border-radius:999px;padding:4px 12px;width:fit-content}
.rs{font-size:16px;color:#4b5470;background:#f3f4f7;border:1px dashed #c3c8d6;border-radius:10px;padding:8px 12px}
.wr{position:absolute;left:820px;top:0}
.side{position:absolute;left:940px;right:0;top:0;bottom:0;display:flex;flex-direction:column}
.side .tag{position:absolute;top:30px;left:4px}
.cz{position:absolute;left:0;right:0;height:80px;display:flex;align-items:center;gap:12px;font-size:17px;font-weight:600;color:var(--ink);background:#fff;border:2px solid var(--p300);border-radius:14px;padding:0 18px}
.cz svg{color:var(--p700);flex:none}
""",
)

# ---------------------------------------------------------------- 1 the better quote that arrived too late
HX = lambda h: 140 + h / 72 * 1240  # noqa: E731
sup = [
    ("Supplier A", "building", 4, "₹18.40", "n", ""),
    ("Supplier B", "building", 20, "₹18.10", "g", "Wins"),
    ("You", "building-2", 62, "₹17.60", "rd", "Too late"),
]
lanes = ""
for k, (n, ic, h, pr, c, badge) in enumerate(sup):
    y = 40 + k * 120
    lanes += (
        f'<div class="ln" style="top:{y}px"><div class="who">{icon(ic, 18)} {n}</div></div>'
        f'<div class="qt {c}" style="top:{y + 8}px;left:{HX(h) - 8}px"><b class="mono">{pr}</b><small>sent at {h} h</small>{f"<em>{badge}</em>" if badge else ""}</div>'
    )
ticks = "".join(
    f'<div class="tk" style="left:{HX(h)}px"><span>{lab}</span></div>' for h, lab in [(0, "Request"), (24, "Day 1 ends"), (48, "Day 2 ends"), (72, "Day 3 ends")]
)
P(
    "better-quote-too-late",
    "The deal you lose without knowing why",
    "The best price, two days too late",
    "400 units, three suppliers. The buyer ordered before the cheapest quote arrived.",
    f"""
{ticks}
{lanes}
<div class="dec" style="left:{HX(30)}px"><span>{icon("shopping-cart", 15)} Buyer orders at 30 h</span></div>
<div class="crm"><span class="tag rd" style="white-space:nowrap">{icon("file-x", 15)} Your CRM says</span><b>Lost to competitor</b><small>Real cause: turnaround time, not price</small></div>
""",
    css=SHARED + """
.tk{position:absolute;top:0;bottom:96px;border-left:2px dashed #dde1ea}
.tk span{position:absolute;bottom:-28px;left:-40px;width:80px;text-align:center;font-size:14px;color:var(--mute)}
.ln{position:absolute;left:0;right:0;height:96px;border-radius:16px;background:#fff;border:1px solid var(--line)}
.who{position:absolute;left:18px;top:34px;display:flex;gap:8px;align-items:center;font-size:17px;font-weight:700;color:var(--ink)}
.qt{position:absolute;height:80px;width:150px;border-radius:12px;padding:10px 14px;display:flex;flex-direction:column;justify-content:center;border:2px solid}
.qt b{font-size:22px}.qt small{font-size:13px;color:var(--mute)}
.qt em{position:absolute;right:10px;top:-12px;font-style:normal;font-size:12px;font-weight:700;border-radius:999px;padding:2px 8px;color:#fff}
.qt.n{background:#f6f7fa;border-color:#c3c8d6}.qt.n b{color:#4b5470}
.qt.g{background:var(--green-bg);border-color:var(--green)}.qt.g b{color:var(--green)}.qt.g em{background:var(--green)}
.qt.rd{background:var(--red-bg);border-color:var(--red);left:auto !important;right:0}.qt.rd b{color:var(--red)}.qt.rd em{background:var(--red)}
.dec{position:absolute;top:0;bottom:96px;border-left:4px solid var(--green)}
.dec span{position:absolute;top:-14px;left:10px;white-space:nowrap;display:flex;gap:6px;align-items:center;font-size:14px;font-weight:700;color:var(--green);background:var(--bg);padding:0 6px}
.crm{position:absolute;right:0;bottom:0;width:760px;height:60px;display:flex;align-items:center;gap:14px;background:#fff;border:2px solid var(--red-line);border-radius:14px;padding:0 18px}
.crm b{font-size:18px;color:var(--ink)}.crm small{font-size:14px;color:var(--mute);margin-left:auto}
""",
)

# ---------------------------------------------------------------- 2 five stages: mostly waiting
PX = 32  # px per hour
bars, x = "", 0.0
for k, (n, ic, wk, wt) in enumerate(STAGES):
    w_px, t_px = wk * PX, wt * PX
    total = wk + wt
    seg = ""
    if wk:
        seg += f'<i class="wk" style="width:{w_px}px"></i>'
    if wt:
        seg += f'<i class="wt" style="width:{t_px}px"></i>'
    bars += (
        f'<div class="gr"><div class="gl"><span class="ic n">{icon(ic, 18)}</span><b>{k + 1}. {n}</b></div>'
        f'<div class="gt"><div class="gb" style="margin-left:{x * PX}px">{seg}<span class="mono">{total:g} h</span></div></div></div>'
    )
    x += total
P(
    "five-stages-mostly-waiting",
    "The five stages where a spreadsheet quote leaks",
    "Four hours of work, a day of waiting",
    "No single step looks broken. Together they take longer than buyers will wait.",
    f"""
<div class="card g">
  {bars}
  <div class="ax">{"".join(f'<span style="left:{h * PX}px">{h} h</span>' for h in (0, 8, 16, 24))}</div>
</div>
<div class="sum">
  <div class="sv"><i class="wk"></i><b class="mono">{WORK:g} h</b><span>work</span></div>
  <div class="sv"><i class="wt"></i><b class="mono">{WAIT:g} h</b><span>waiting on inbox, warehouse, manager</span></div>
  <div class="sv tot"><b class="mono">{WORK + WAIT:g} h</b><span>request to quote</span></div>
</div>
""",
    css=SHARED + """
.g{position:absolute;left:0;right:0;top:0;height:420px;padding:16px 24px 34px}
.gr{display:flex;align-items:center;height:72px;border-bottom:1px solid #f3f2fa}
.gl{width:330px;flex:none;display:flex;gap:12px;align-items:center}.gl .ic{width:38px;height:38px;border-radius:10px}
.gl b{font-size:17px;color:var(--ink)}
.gt{position:relative;flex:1;height:100%;display:flex;align-items:center}
.gb{display:flex;align-items:center;gap:0}
.gb i{display:block;height:32px}.gb i:first-child{border-radius:7px 0 0 7px}.gb i:last-of-type{border-radius:0 7px 7px 0}.gb i:only-of-type{border-radius:7px}
.gb span{margin-left:10px;font-size:15px;font-weight:700;color:var(--ink)}
.wk{background:var(--p600)}
.wt{background:repeating-linear-gradient(135deg,#f3a3a5 0 8px,#fde3e4 8px 16px);border:1px solid #f3a3a5}
.ax{position:absolute;left:354px;right:24px;bottom:10px;height:20px}
.ax span{position:absolute;font-size:13px;color:var(--faint);transform:translateX(-50%)}
.sum{position:absolute;left:0;right:0;bottom:0;height:84px;display:grid;grid-template-columns:1fr 1.6fr 1fr;gap:18px}
.sv{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:0 20px}
.sv i{width:22px;height:22px;border-radius:6px;display:block;flex:none}
.sv b{font-size:26px;color:var(--ink)}.sv span{font-size:15px;color:var(--mute)}
.sv.tot{border:2px solid var(--red-line)}.sv.tot b{color:var(--red)}
""",
)

# ---------------------------------------------------------------- 3 two reps, same customer, same part, two prices
def rep(name, steps, price, cls, diff):
    st = "".join(
        f'<div class="sp {k}"><span>{icon("check" if k == "y" else "x" if k == "n" else "triangle-alert", 16)}</span><b>{t}</b><em class="mono">{v}</em></div>'
        for t, v, k in steps
    )
    return f'<div class="card rp {cls}"><div class="rh"><div class="av">{icon("user-round", 22)}</div><b>{name}</b><span class="chip s">from the price sheet</span></div>{st}<div class="fp"><span>Quoted</span><b class="mono">{price}</b></div><div class="df {cls}">{diff}</div></div>'


P(
    "two-reps-two-prices",
    "Pricing gets verified by hand",
    "Same customer, same part, two prices",
    "When pricing is interpretation instead of a rule, two reps reach different numbers.",
    f"""
<div class="top"><span class="chip n mono">M12 hex bolt · Fab Works · 600 units · March</span><span class="chip n mono">list ₹4.46</span></div>
{rep("Rep A", [("Tier B −8%", "₹4.10", "y"), ("Volume break 500+ −5%", "missed", "n"), ("Contract rate", "none", "y")], "₹4.10", "ra", "₹0.20 above the rule: loses the deal on price")}
{rep("Rep B", [("Tier B −8%", "₹4.10", "y"), ("Volume break 500+ −5%", "₹3.90", "y"), ("Old contract rate", "expired, used", "w")], "₹3.72", "rb", "₹0.18 below the rule: margin given away")}
<div class="rule"><div class="ic p">{icon("scale", 22)}</div><b>The rule says</b><b class="mono big">₹3.90</b><div class="lad">{"".join(f'<div class="ld"><span>{t}</span><b class="mono">{v}</b></div>' for t, v in [("List", "₹4.46"), ("Tier B −8%", "₹4.10"), ("500+ break −5%", "₹3.90")])}</div><small>Same answer every time, for every rep.</small></div>
""",
    css=SHARED + """
.top{position:absolute;left:0;top:0;display:flex;gap:10px}
.rp{position:absolute;top:58px;bottom:0;width:470px;padding:20px 22px;display:flex;flex-direction:column;gap:10px}
.ra{left:0}.rb{left:490px}
.rh{display:flex;align-items:center;gap:12px;margin-bottom:4px}.rh b{font-size:20px;color:var(--ink)}.rh .chip{margin-left:auto;font-size:13px}
.av{width:44px;height:44px;border-radius:50%;background:#eef0f5;color:#4b5470;display:flex;align-items:center;justify-content:center}
.sp{display:flex;align-items:center;gap:10px;height:54px;border-radius:12px;padding:0 14px;font-size:16px}
.sp b{color:var(--ink);font-weight:600}.sp em{margin-left:auto;font-style:normal;font-size:15px}
.sp.y{background:#f6f7fa}.sp.y span{color:#4b5470}.sp.y em{color:var(--ink)}
.sp.n{background:var(--red-bg)}.sp.n span,.sp.n em{color:var(--red)}
.sp.w{background:var(--amber-bg)}.sp.w span,.sp.w em{color:var(--amber)}
.fp{margin-top:auto;display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid var(--line);padding-top:12px;font-size:16px;color:var(--mute)}
.fp b{font-size:34px;color:var(--red)}
.rule{position:absolute;right:0;top:58px;bottom:0;width:440px;border-radius:20px;background:var(--p50);border:2px solid var(--p300);padding:24px;display:flex;flex-direction:column;gap:10px}
.rule b{font-size:20px;color:var(--ink)}.rule .big{font-size:56px;color:var(--p700)}
.rule small{font-size:16px;color:var(--body);margin-top:auto}
.lad{display:flex;flex-direction:column;gap:8px}.ld{display:flex;justify-content:space-between;background:#fff;border:1px solid var(--p200);border-radius:10px;padding:9px 14px;font-size:16px;color:var(--body)}.ld b{color:var(--p700)}
.df{font-size:14px;font-weight:600;border-radius:10px;padding:9px 12px}.df.ra{color:var(--red);background:var(--red-bg)}.df.rb{color:var(--amber);background:var(--amber-bg)}
.sp{height:60px !important}
""",
)

# ---------------------------------------------------------------- 4 margin leaks out of an un-enforced pipe
P(
    "margin-leaks",
    "The margin leak running alongside",
    "A spreadsheet holds numbers. It enforces nothing.",
    "Three leaks no one decides on, each passing through unchecked before the quote goes out.",
    f"""
<svg class="pipe" width="1424" height="520" viewBox="0 0 1424 520">
  <rect x="150" y="40" width="1124" height="56" rx="10" fill="#dde1ea"/>
  <rect x="150" y="40" width="1124" height="14" rx="7" fill="#eef0f5"/>
  <rect x="134" y="30" width="22" height="76" rx="6" fill="#9aa0b8"/>
  <rect x="1268" y="30" width="22" height="76" rx="6" fill="#9aa0b8"/>
  {"".join(f'<ellipse cx="{x}" cy="96" rx="12" ry="6" fill="#1b1340"/><path d="M{x} 104 q-8 14 0 22 q8 -8 0 -22z" fill="#e5484d"/><path d="M{x} 136 q-7 12 0 19 q7 -7 0 -19z" fill="#e5484d" opacity=".7"/><line x1="{x}" y1="160" x2="{x}" y2="208" stroke="#f3a3a5" stroke-width="3" stroke-dasharray="6 6"/>' for x in (290, 712, 1134))}
</svg>
<div class="end in"><small>Intended</small><b class="mono">21.5%</b></div>
<div class="end out"><small>Achieved</small><b class="mono">19.8%</b></div>
<div class="card lk" style="left:0">
  <span class="tag rd">{icon("clock", 15)} Stale cost data</span>
  <div class="ps"><div><span>Cost on sheet</span><b class="mono">₹14.20</b><small>updated 14 Aug</small></div><div><span>Cost today</span><b class="mono rd">₹15.35</b><small>+8%</small></div></div>
  <small class="ft">Quotes priced on costs you no longer pay</small>
</div>
<div class="card lk" style="left:486px">
  <span class="tag rd">{icon("repeat", 15)} Discount drift</span>
  <div class="dd">{"".join(f'<div class="o{" f" if k == 0 else ""}"><small>{m}</small><b class="mono">−5%</b><em>{t}</em></div>' for k, (m, t) in enumerate([("Mar", "one-off"), ("Apr", "matched"), ("May", "matched"), ("Jun", "expected")]))}</div>
  <small class="ft">A favour becomes the price. Nobody decided it.</small>
</div>
<div class="card lk" style="right:0">
  <span class="tag rd">{icon("layers", 15)} Blended lines</span>
  <div class="bl">{"".join(f'<div class="b{" neg" if v < 0 else ""}"><span>Line {k + 1}</span><b class="mono">{v:+.1f}%</b></div>' for k, v in enumerate([24.0, 19.2, -2.1]))}<div class="b tot"><span>Quote</span><b class="mono">14.8%</b></div></div>
  <small class="ft">A loss line hides inside an acceptable total</small>
</div>
""",
    css=SHARED + """
.pipe{position:absolute;inset:0}
.end{position:absolute;top:34px;display:flex;flex-direction:column;align-items:center;width:120px}
.end small{font-size:13px;color:var(--mute)}.end b{font-size:26px}
.in{left:0}.in b{color:var(--green)}.out{right:0}.out b{color:var(--red)}
.lk{position:absolute;top:208px;bottom:0;width:452px;padding:18px 20px;display:flex;flex-direction:column;gap:12px;border:2px solid var(--red-line)}
.ft{margin-top:auto;font-size:15px;color:var(--mute)}
.ps{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:10px}
.ps div{background:#fafbfd;border:1px solid var(--line);border-radius:12px;padding:14px;display:flex;flex-direction:column;justify-content:center;gap:4px}
.ps span{font-size:13px;color:var(--mute)}.ps b{font-size:32px;color:var(--ink)}.ps b.rd{color:var(--red)}.ps small{font-size:13px;color:var(--mute)}
.dd{flex:1;display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.o{background:var(--red-bg);border:1px solid var(--red-line);border-radius:12px;padding:8px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}
.o.f{background:#fafbfd;border-color:var(--line)}
.o small{font-size:13px;color:var(--mute)}.o b{font-size:24px;color:var(--red)}.o.f b{color:#4b5470}.o em{font-style:normal;font-size:12px;color:var(--mute)}
.bl{flex:1;display:flex;flex-direction:column;gap:8px}
.b{flex:1;display:flex;justify-content:space-between;align-items:center;font-size:17px;background:#fafbfd;border-radius:8px;padding:0 14px}.b b{color:var(--ink)}
.b.neg{background:var(--red-bg)}.b.neg b,.b.neg span{color:var(--red);font-weight:700}
.b.tot{background:var(--green-bg)}.b.tot b{color:var(--green)}
""",
)

# ---------------------------------------------------------------- 5 why "work faster" backfires
def tbar(work, wait, scale=19):
    return f'<div class="tb"><i class="wk" style="width:{work * scale}px"></i><i class="wt" style="width:{wait * scale}px"></i><b class="mono">{work + wait:g} h</b></div>'


P(
    "work-faster-backfires",
    "Why “work faster” doesn't fix it",
    "Pushing harder shrinks the work, not the wait",
    "Waits on approvals and stock don't respond to urgency. Errors do.",
    f"""
<div class="card cmp">
  <div class="cr"><div class="cl"><b>Before</b><small>normal pace</small></div>{tbar(4, 25.5)}</div>
  <div class="cr"><div class="cl"><b>“Quote faster”</b><small>work 30% quicker</small></div>{tbar(2.8, 25.5)}</div>
  <div class="cap"><span><i class="wk"></i>work</span><span><i class="wt"></i>waiting: unchanged at 25.5 h</span></div>
</div>
<div class="card err">
  <span class="tag rd">{icon("bug", 15)} Errors per 100 quotes</span>
  <div class="ed">
    <div class="eg"><small>Before</small><div class="dots">{"".join(f'<i class="{"x" if k < 2 else ""}"></i>' for k in range(50))}</div><b class="mono">2</b></div>
    <div class="eg"><small>Under pressure</small><div class="dots">{"".join(f'<i class="{"x" if k < 5 else ""}"></i>' for k in range(50))}</div><b class="mono rd">5</b></div>
  </div>
  <small class="ft">Skipped checks, transcription slips, remembered prices instead of current ones</small>
</div>
""",
    css=SHARED + """
.cmp{position:absolute;left:0;top:0;bottom:0;width:900px;padding:26px 28px;display:flex;flex-direction:column;justify-content:space-around}
.cr{display:flex;align-items:center;gap:18px}
.cl{width:150px;flex:none}.cl b{display:block;font-size:20px;color:var(--ink)}.cl small{font-size:14px;color:var(--mute)}
.tb{display:flex;align-items:center}
.tb i{display:block;height:54px}.tb i.wk{border-radius:10px 0 0 10px}.tb i.wt{border-radius:0 10px 10px 0}
.tb b{margin-left:14px;font-size:24px;color:var(--ink);white-space:nowrap}
.wk{background:var(--p600)}
.wt{background:repeating-linear-gradient(135deg,#f3a3a5 0 8px,#fde3e4 8px 16px);border:1px solid #f3a3a5}
.cap{display:flex;gap:24px;font-size:15px;color:var(--mute)}.cap span{display:flex;gap:8px;align-items:center}.cap i{width:16px;height:16px;border-radius:4px;display:block}
.err{position:absolute;right:0;top:0;bottom:0;width:500px;padding:24px;display:flex;flex-direction:column;gap:14px;border:2px solid var(--red-line)}
.ed{flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px}
.eg{display:grid;grid-template-columns:110px 1fr 44px;align-items:center;gap:12px}
.eg small{font-size:15px;color:var(--mute)}.eg b{font-size:28px;color:var(--ink);text-align:right}.eg b.rd{color:var(--red)}
.dots{display:grid;grid-template-columns:repeat(10,1fr);gap:6px}.dots i{height:22px;border-radius:4px;background:#e3e6ee;display:block}.dots i.x{background:var(--red)}
.ft{margin-top:auto;font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 6 what to fix first, and what's left
fixes = [
    ("Pricing resolves itself", "tier, volume and contract rules", "calculator", "2.5 h → 6 min"),
    ("Margin floor before sending", "below-floor lines routed", "shield-check", "drift stopped"),
    ("Real-time inventory", "available-to-promise by warehouse", "warehouse", "3 h → 0"),
    ("Approval thresholds", "only true exceptions wait", "user-check", "18 h → exceptions"),
    ("Document from the data", "no retyping", "file-text", "1 h → instant"),
]
P(
    "fix-in-order",
    "What to fix first",
    "Five fixes, in order of return",
    "Remove the structural waits instead of asking anyone to move faster.",
    f"""
<div class="fx">
  {"".join(f'<div class="card f{" one" if k == 0 else ""}"><span class="num">{k + 1}</span><div class="ic p">{icon(i, 22)}</div><div class="ft"><b>{t}</b><small>{s}</small></div><span class="chip g mono">{r}</span></div>' for k, (t, s, i, r) in enumerate(fixes))}
</div>
<div class="card res">
  <span class="tag p">{icon("timer", 15)} Request to quote</span>
  <div class="rb"><small>Before</small><div class="bar"><i style="width:100%"></i></div><b class="mono rd">29.5 h</b></div>
  <div class="rb"><small>After</small><div class="bar"><i class="p" style="width:{5.1 / 29.5 * 100:.1f}%"></i></div><b class="mono p">5.1 h</b></div>
  <div class="ps">{"".join(f'<div class="pr"><span>{n}</span><em class="mono">{a}</em><b class="mono">{z}</b></div>' for n, a, z in [("Request waits", "5 h", "5 h"), ("Pricing", "2.5 h", "6 min"), ("Stock check", "3 h", "0"), ("Approval", "18 h", "exceptions"), ("Document", "1 h", "0")])}</div>
  <small class="nt">{icon("inbox", 15)} What's left is mostly the request waiting to be picked up</small>
</div>
""",
    css=SHARED + """
.fx{position:absolute;left:0;top:0;bottom:0;width:860px;display:flex;flex-direction:column;justify-content:space-between}
.f{height:92px;display:flex;align-items:center;gap:16px;padding:0 20px}
.f.one{border:2px solid var(--p300)}
.ft b{display:block;font-size:19px;color:var(--ink)}.ft small{font-size:15px;color:var(--mute)}
.f .chip{margin-left:auto;font-size:14px}
.res{position:absolute;right:0;top:0;bottom:0;width:540px;padding:22px 24px;display:flex;flex-direction:column;gap:14px}
.rb{display:grid;grid-template-columns:70px 1fr 90px;align-items:center;gap:14px}
.rb small{font-size:16px;color:var(--mute)}.rb b{font-size:24px;text-align:right}.rb b.rd{color:var(--red)}.rb b.p{color:var(--p700)}
.bar{height:44px;background:#f3f4f7;border-radius:10px;overflow:hidden}.bar i{display:block;height:100%;background:repeating-linear-gradient(135deg,#f3a3a5 0 8px,#fde3e4 8px 16px)}.bar i.p{background:var(--p600)}
.res .tag{margin-bottom:6px}
.ps{display:flex;flex-direction:column;gap:6px}.pr{display:grid;grid-template-columns:1fr 70px 100px;font-size:15px;color:var(--body);padding:6px 0;border-bottom:1px solid #f3f2fa}.pr em{font-style:normal;color:var(--red);text-decoration:line-through}.pr b{color:var(--p700);text-align:right}
.nt{margin-top:auto;display:flex;gap:8px;align-items:center;font-size:15px;color:var(--body);background:var(--p50);border-radius:12px;padding:12px 14px}
""",
)

# ---------------------------------------------------------------- 7 measure it: three numbers from records you already have
hist = [("< 4 h", 12), ("4–8 h", 14), ("8–24 h", 33), ("1–2 days", 27), ("> 2 days", 14)]
revs = [("1", 38), ("2", 31), ("3", 19), ("4+", 12)]
P(
    "measure-three-numbers",
    "How to find out what this is costing you",
    "Three numbers from records you already have",
    "Measure from request received, count revisions, and audit margin per line.",
    f"""
<div class="card m">
  <span class="tag p">{icon("timer", 15)} 1 · Real turnaround</span>
  <div class="hs">{"".join(f'<div class="hc"><b class="mono">{v}%</b><i class="{"late" if k > 2 else ""}" style="height:{v * 5.2}px"></i><span>{lab}</span></div>' for k, (lab, v) in enumerate(hist))}</div>
  <div class="kp"><span>Median <b class="mono">20 h</b></span><span class="bad"><b class="mono">41%</b> over a day</span></div>
</div>
<div class="card m">
  <span class="tag p">{icon("refresh-ccw", 15)} 2 · Revisions per quote</span>
  <div class="rv">{"".join(f'<div class="rr"><span class="mono">{lab}</span><div class="rt"><i style="width:{v * 2.2}%"></i></div><b class="mono">{v}%</b></div>' for lab, v in revs)}</div>
  <div class="kp"><span>Average <b class="mono">2.1</b> rounds</span></div>
</div>
<div class="card m hot">
  <span class="tag rd">{icon("percent", 15)} 3 · Effective vs intended margin</span>
  <div class="mg">
    <div class="mb"><i style="height:{21.5 * 11}px" class="g"></i><b class="mono">21.5%</b><span>intended</span></div>
    <div class="mb"><i style="height:{19.8 * 11}px" class="rd"></i><b class="mono">19.8%</b><span>achieved</span></div>
    <div class="gap"><b class="mono">1.7</b><span>points of drift</span></div>
  </div>
  <div class="kp"><span>The number that changes minds</span></div>
</div>
""",
    css=SHARED + """
.m{position:absolute;top:0;bottom:0;width:456px;padding:20px 22px;display:flex;flex-direction:column;gap:12px}
.m:nth-child(1){left:0}.m:nth-child(2){left:484px}.m:nth-child(3){right:0}
.m.hot{border:2px solid var(--red-line)}
.hs{flex:1;display:flex;align-items:flex-end;gap:10px}
.hc{flex:1;display:flex;flex-direction:column;align-items:center;gap:6px}
.hc i{display:block;width:100%;border-radius:8px 8px 0 0;background:var(--p400)}.hc i.late{background:var(--red)}
.hc b{font-size:15px;color:var(--ink)}.hc span{font-size:13px;color:var(--mute);white-space:nowrap}
.kp{display:flex;justify-content:space-between;font-size:16px;color:var(--mute);border-top:1px solid var(--line);padding-top:10px}
.kp b{color:var(--ink);font-size:18px}.kp .bad b{color:var(--red)}
.rv{flex:1;display:flex;flex-direction:column;justify-content:center;gap:28px}
.rr{display:grid;grid-template-columns:34px 1fr 50px;align-items:center;gap:10px;font-size:16px}
.rr span{color:var(--ink);font-weight:700}.rr b{text-align:right;color:var(--ink)}
.rt{height:36px;background:#f3f4f7;border-radius:7px;overflow:hidden}.rt i{display:block;height:100%;background:var(--p400)}
.mg{flex:1;display:flex;align-items:flex-end;gap:16px}
.mb{display:flex;flex-direction:column-reverse;align-items:center;gap:6px;width:110px}
.mb i{display:block;width:100%;border-radius:8px 8px 0 0}.mb i.g{background:var(--green)}.mb i.rd{background:var(--red)}
.mb b{font-size:19px;color:var(--ink)}.mb span{font-size:13px;color:var(--mute)}
.gap{margin-left:auto;align-self:center;display:flex;flex-direction:column;align-items:center;background:var(--red-bg);border-radius:14px;padding:14px}
.gap b{font-size:40px;color:var(--red);line-height:1}.gap span{font-size:13px;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 8 connected quoting in one screen
lines = [
    ("M12 hex bolt, zinc", "600", "₹3.90", "Tier B · 500+ break", "Pune 420 · Chennai 300", "22.4%", True),
    ("M12 nyloc nut", "600", "₹1.62", "Tier B", "Pune 1,800", "19.1%", True),
    ("Flat washer M12", "1,200", "₹0.41", "Contract rate", "Chennai 5,000", "13.2%", False),
]
P(
    "connected-quoting",
    "Where Buyience fits",
    "Pricing, stock, margin and approval on one quote",
    "Nova Core's AI Quote Engine resolves each line from rules and live data, so nobody has to move faster.",
    f"""
<div class="win q">
  <div class="wb"><i></i><i></i><i></i><span>Quote Q-2418 · Fab Works</span><span class="tm">{icon("timer", 15)} built in 6 min</span></div>
  <div class="qh"><span>Item</span><span>Qty</span><span>Price</span><span>Pricing rule</span><span>Available</span><span>Margin</span></div>
  {"".join(f'<div class="ql"><b>{n}</b><span class="mono">{q}</span><b class="mono">{p}</b><span class="c p">{icon("calculator", 14)} {r}</span><span class="c g">{icon("warehouse", 14)} {st}</span><span class="c {"g" if ok else "a"}">{icon("shield-check" if ok else "shield-alert", 14)} <span class="mono">{m}</span></span></div>' for n, q, p, r, st, m, ok in lines)}
  <div class="ap">{icon("user-check", 18)}<span>Line 3 is below the 15% floor: routed to Sales manager</span><b>Approved in 4 min</b></div>
  <div class="ft"><span class="chip g">{icon("file-check", 15)} Quote PDF generated from the data</span><span class="send">{icon("send", 16)} Send quote</span></div>
</div>
""",
    css=SHARED + """
.q{position:absolute;inset:0;border:2px solid var(--p300)}
.tm{margin-left:auto !important;display:flex;gap:6px;align-items:center;font-weight:700;color:var(--green)}
.qh,.ql{display:grid;grid-template-columns:1.3fr 80px 100px 1.2fr 1.3fr 130px;gap:14px;align-items:center;padding:0 24px}
.qh{height:42px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--faint);border-bottom:1px solid var(--line)}
.ql{height:88px;border-bottom:1px solid #f0eff7;font-size:17px}
.ql b{color:var(--ink)}.ql>span.mono{color:var(--body)}
.c{display:inline-flex;gap:6px;align-items:center;width:fit-content;font-size:14px;font-weight:600;border-radius:999px;padding:5px 12px}
.c.p{background:var(--p50);color:var(--p700)}.c.g{background:var(--green-bg);color:var(--green)}.c.a{background:var(--amber-bg);color:var(--amber)}
.ap{margin:16px 24px 0;display:flex;gap:10px;align-items:center;font-size:16px;color:var(--ink);background:var(--p50);border:1px solid var(--p200);border-radius:12px;padding:12px 16px}
.ap svg{color:var(--p700)}.ap b{margin-left:auto;color:var(--green)}
.ft{position:absolute;left:24px;right:24px;bottom:18px;display:flex;justify-content:space-between;align-items:center}
.send{display:flex;gap:8px;align-items:center;font-size:16px;font-weight:700;color:#fff;background:var(--p700);border-radius:10px;padding:11px 18px}
""",
)
