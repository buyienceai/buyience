import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# One illustrative programme: employee recognition, 6 offices, ~5,000 units a year (forecast, not guaranteed).
# Unit cost falls with volume (setup amortised): ₹410 at 5,000, ₹455 at 2,000.
# One committed rate ₹480 vs volume bands: 1,000–2,499 ₹530 · 2,500–4,999 ₹500 · 5,000+ ₹480.
MG = lambda p, c: (p - c) / p * 100  # noqa: E731
assert round(MG(480, 410), 1) == 14.6 and round(MG(480, 455), 1) == 5.2 and round(MG(530, 455), 1) == 14.2
assert 500 - 18 + 30 == 512  # repriced scenario: band price, bamboo instead of steel, 2-colour print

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

# ---------------------------------------------------------------- 0 hero: an RFP's path from inbox to repeat orders
stations = [
    ("filter", "Qualify", "Bid or no bid", "a"),
    ("library", "Respond", "From reusable parts", "p"),
    ("refresh-cw", "Reprice", "Same-day scenarios", "p"),
    ("handshake", "Hand over", "Kickoff before order 1", "p"),
    ("shopping-bag", "Reorder", "Portal, programme pricing", "g"),
]
SXX = [k * 184 for k in range(5)]
st = "".join(
    f'<div class="stn" style="left:{x}px"><div class="ic {c}">{icon(i, 24)}</div><b>{t}</b><span>{d}</span></div>' for (i, t, d, c), x in zip(stations, SXX)
)
P(
    "rfp-to-repeat-orders",
    "Corporate gifting RFPs",
    "Won on speed and structure, kept after the award",
    "Qualify hard, respond from components, reprice fast, then hand over to a programme that runs itself.",
    f"""
<div class="rfp win">
  <div class="wb"><i></i><i></i><i></i><span>RFP · Employee recognition 2027</span></div>
  <div class="rb2">
    <div class="kv"><span>Client</span><b>IT services firm · 6 offices</b></div>
    <div class="kv"><span>Volume</span><b>≈ 5,000 units a year</b><em>forecast</em></div>
    <div class="kv"><span>Scope</span><b>Awards, welcome kits, 4 events</b></div>
    <div class="kv"><span>Deadline</span><b>14 March · scoring not shared</b></div>
    <div class="kv"><span>Mandatory</span><b>Insurance, data terms, sourcing code</b></div>
  </div>
</div>
<svg class="lk" width="80" height="520" viewBox="0 0 80 520"><path d="M0 185 L80 185" stroke="#a07cf5" stroke-width="4"/><circle cx="0" cy="185" r="7" fill="#6d5df6"/></svg>
<div class="track">
  <div class="rail2"></div>
  {st}
</div>
<div class="out card"><div class="ic g">{icon("gift", 26)}</div><div><b>Programme live</b><span>Orders placed by the client's own people</span></div></div>
""",
    css=SHARED + """
.rfp{position:absolute;left:0;top:0;bottom:0;width:440px;border:2px solid var(--p300)}
.rb2{padding:12px 20px;display:flex;flex-direction:column;height:calc(100% - 42px)}
.kv{flex:1;display:flex;align-items:center;gap:14px;border-bottom:1px dashed #e6e4f2}
.kv:last-child{border-bottom:0}
.kv span{width:90px;font-size:14px;font-weight:600;color:var(--faint);text-transform:uppercase;letter-spacing:.06em}
.kv b{font-size:17px;color:var(--ink)}
.kv em{margin-left:auto;font-style:normal;font-size:12px;font-weight:700;color:var(--amber);background:var(--amber-bg);border-radius:999px;padding:2px 8px}
.lk{position:absolute;left:440px;top:0}
.track{position:absolute;left:520px;right:0;top:40px;height:290px}
.rail2{position:absolute;left:0;right:0;top:143px;height:4px;background:linear-gradient(90deg,var(--amber),var(--p600) 30%,var(--green));border-radius:2px}
.stn{position:absolute;top:0;width:168px;height:290px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:66px 16px 22px;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;text-align:center;gap:8px;box-shadow:0 8px 20px rgba(27,19,64,.05)}
.stn .ic{width:60px;height:60px}
.stn b{font-size:20px;color:var(--ink);margin-top:8px}.stn span{font-size:15px;color:var(--mute);line-height:1.35}
.out{position:absolute;left:520px;right:0;bottom:0;height:150px;display:flex;align-items:center;gap:18px;padding:0 26px;border:2px solid var(--green-line);background:var(--green-bg)}
.out b{display:block;font-size:21px;color:var(--ink)}.out span{font-size:16px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 1 qualify: bid / no-bid scorecard
QS = [
    ("Genuine re-evaluation, or an incumbent expected to keep it?", "Incumbent for 6 years", "rd"),
    ("Any relationship before the RFP appeared?", "Arrived cold", "rd"),
    ("Do the requirements match what we do well?", "Embroidery-heavy; we print", "a"),
    ("Are volume and margin worth the commitment?", "Yes, at banded pricing", "g"),
    ("Can we meet every mandatory compliance item?", "Needs a certification we lack", "rd"),
]
rows = "".join(
    f'<div class="qr2"><span class="qn">{k + 1}</span><b>{q}</b><span class="chip {c}">{icon({"rd": "circle-x", "a": "circle-alert", "g": "circle-check"}[c], 15)} {a}</span></div>'
    for k, (q, a, c) in enumerate(QS)
)
P(
    "qualify-before-you-respond",
    "Qualify before you invest the time",
    "The most valuable RFP decision is no",
    "Five honest questions on day one, before forty hours go into a response you can't win.",
    f"""
<div class="sc card">
  <div class="sh"><span class="tag sl">{icon("clipboard-check", 15)} Bid / no-bid · Employee recognition 2027</span><span class="mm">Day 1 · 25 minutes</span></div>
  {rows}
</div>
<div class="vd card">
  <div class="stamp">No bid</div>
  <div class="dots">{"".join(f'<i class="{c}"></i>' for _, _, c in QS)}<span>3 red · 1 mandatory</span></div>
  <div class="mand">{icon("shield-x", 18)} A failed mandatory item disqualifies, however strong the rest</div>
  <div class="hrs"><b>40 h</b><span>kept for an RFP you can win</span></div>
</div>
""",
    css=SHARED + """
.sc{position:absolute;left:0;top:0;bottom:0;width:960px;padding:16px 24px;display:flex;flex-direction:column}
.sh{display:flex;justify-content:space-between;align-items:center;padding-bottom:10px;border-bottom:1px solid var(--line)}
.mm{font-size:14px;color:var(--faint)}
.qr2{flex:1;display:flex;align-items:center;gap:16px;border-bottom:1px dashed #e6e4f2}
.qr2:last-child{border-bottom:0}
.qn{width:34px;height:34px;border-radius:10px;background:var(--p100);color:var(--p700);font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}
.qr2 b{flex:1;font-size:18px;color:var(--ink);font-weight:600}
.qr2 .chip{font-size:15px;white-space:nowrap}
.vd{position:absolute;right:0;top:0;bottom:0;width:420px;padding:28px;display:flex;flex-direction:column;align-items:center;justify-content:space-between}
.stamp{margin-top:20px;transform:rotate(-6deg);border:5px solid var(--red);color:var(--red);border-radius:16px;padding:14px 34px;font-size:46px;font-weight:900;letter-spacing:.04em;text-transform:uppercase;background:var(--red-bg)}
.dots{display:flex;gap:10px;align-items:center}.dots i{width:22px;height:22px;border-radius:50%}.dots i.rd{background:var(--red)}.dots i.a{background:#e9b949}.dots i.g{background:var(--green)}.dots span{margin-left:8px;font-size:15px;font-weight:700;color:var(--ink)}
.mand{display:flex;gap:10px;align-items:flex-start;font-size:16px;font-weight:600;color:var(--red);line-height:1.4}
.mand svg{flex:none;margin-top:2px}
.hrs{width:100%;display:flex;align-items:baseline;gap:12px;border-top:1px solid var(--line);padding-top:18px}
.hrs b{font-size:42px;font-weight:800;color:var(--green)}.hrs span{font-size:16px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 2 responses from reusable components
lib = [
    ("award", "Capability statements", "Reviewed Nov 2026", "g"),
    ("workflow", "Order-to-fulfilment process", "Reviewed Nov 2026", "g"),
    ("shield-check", "Insurance, data, sourcing", "Reviewed Oct 2026", "g"),
    ("quote", "Case examples, cleared", "Reviewed Sep 2026", "g"),
    ("calculator", "Pricing framework", "Stale · 2024 capacity", "rd"),
]
shelf = "".join(
    f'<div class="bk {c}"><div class="ic {"p" if c == "g" else "rd"}">{icon(i, 20)}</div><div><b>{t}</b><span>{d}</span></div></div>' for i, t, d, c in lib
)
doc = [
    ("Company and capability", "from library", "lib"),
    ("How we run your programme", "tailored to their priorities", "tl"),
    ("Order intake, proofing, fulfilment", "from library", "lib"),
    ("Compliance documents", "from library", "lib"),
    ("Pricing for your programme", "adapted framework", "tl"),
]
sec = "".join(f'<div class="ds {c}"><b>{t}</b><span>{d}</span></div>' for t, d, c in doc)
YS = [52, 148, 244, 340, 436]
YD = [96, 176, 256, 336, 416]
wires = "".join(
    f'<path d="M0 {a} C70 {a} 70 {b} 140 {b}" stroke="{"#f3a5a8" if k == 4 else "#c9b8fa"}" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/>'
    for k, (a, b) in enumerate(zip(YS, [YD[0], YD[2], YD[3], YD[0], YD[4]]))
)
P(
    "build-from-components",
    "Build responses from components",
    "Assemble the answer, then tailor what scores",
    "A current library drafts the overlapping sections; your effort goes where this client's priorities are.",
    f"""
<div class="shelf">
  <span class="tag p">{icon("library", 15)} Response library</span>
  {shelf}
</div>
<svg class="wz" width="140" height="520" viewBox="0 0 140 520">{wires}</svg>
<div class="rdoc win">
  <div class="wb"><i></i><i></i><i></i><span>Response · Employee recognition 2027</span></div>
  <div class="db">{sec}</div>
</div>
<div class="leg"><span class="lb lib"></span> drafted from the library <span class="lb tl"></span> written for this RFP</div>
""",
    css=SHARED + """
.shelf{position:absolute;left:0;top:0;bottom:0;width:520px;display:flex;flex-direction:column;gap:10px}
.bk{flex:1;display:flex;align-items:center;gap:14px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:0 16px}
.bk b{display:block;font-size:17px;color:var(--ink)}.bk span{font-size:14px;font-weight:600;color:var(--green)}
.bk.rd{border:2px solid var(--red-line);background:#fffafa}.bk.rd span{color:var(--red)}
.wz{position:absolute;left:520px;top:0}
.rdoc{position:absolute;left:660px;right:0;top:20px;bottom:40px;border:2px solid var(--p300)}
.db{padding:14px 18px;display:flex;flex-direction:column;gap:8px;height:calc(100% - 42px)}
.ds{flex:1;display:flex;align-items:center;justify-content:space-between;border-radius:12px;padding:0 16px}
.ds b{font-size:17px;color:var(--ink)}.ds span{font-size:14px;font-weight:600}
.ds.lib{background:#f6f5fb;border:1px solid var(--line)}.ds.lib span{color:var(--mute)}
.ds.tl{background:var(--p50);border:2px solid var(--p400)}.ds.tl span{color:var(--p700)}
.leg{position:absolute;left:660px;right:0;bottom:0;display:flex;gap:10px;align-items:center;justify-content:center;font-size:14px;color:var(--mute)}
.lb{width:22px;height:14px;border-radius:4px;margin-left:12px}.lb.lib{background:#f6f5fb;border:1px solid var(--line)}.lb.tl{background:var(--p50);border:2px solid var(--p400)}
""",
)

# ---------------------------------------------------------------- 3 price a programme, not an order
def mbar(label, price, cost, units, bad=False):
    m = MG(price, cost)
    w = m / 20 * 100
    return (
        f'<div class="mb"><div class="mh"><span>{label}</span><b class="mono">₹{price} · {units:,} units</b></div>'
        f'<div class="tr3"><i class="{"bad" if bad else ""}" style="width:{w:.0f}%"></i><em class="mono">{m:.1f}%</em></div></div>'
    )


P(
    "price-the-programme",
    "Price for a programme, not a single order",
    "A forecast isn't a commitment. Price like it.",
    "“Approximately 5,000 units a year” arrived as 2,000. Margin per unit, one rate vs volume bands.",
    f"""
<div class="pc card">
  <span class="tag rd">{icon("lock", 15)} One rate, priced on the forecast</span>
  {mbar("If 5,000 arrive", 480, 410, 5000)}
  {mbar("If 2,000 arrive", 480, 455, 2000, True)}
  <div class="gp bad2"><span>Gross profit on the 2,000 that arrived</span><b>₹50,000</b></div>
  <small>Setup and decoration spread over fewer units: cost ₹410 becomes ₹455</small>
</div>
<div class="pc card good">
  <span class="tag g">{icon("layers", 15)} Volume bands</span>
  <div class="bands">{"".join(f'<span class="{c}"><b class="mono">{r}</b>₹{p}</span>' for r, p, c in [("1,000–2,499", 530, "on"), ("2,500–4,999", 500, ""), ("5,000+", 480, "")])}</div>
  {mbar("If 2,000 arrive", 530, 455, 2000)}
  <div class="gp"><span>Gross profit on the 2,000 that arrived</span><b>₹1,50,000</b></div>
  <small>The price follows the volume that actually arrives</small>
</div>
<div class="extras">
  <div class="ex card"><span class="tag p">{icon("receipt", 15)} Programme costs, shown separately</span><div class="ln3">{"".join(f'<i>{t}</i>' for t in ["Account manager", "Branded portal", "Stock warehousing", "Quarterly reporting"])}</div></div>
  <div class="ex card"><span class="tag p">{icon("list", 15)} Rate card for the unplanned</span><div class="ln3">{"".join(f'<i>{t}</i>' for t in ["48 h rush +12%", "Extra decoration +₹35", "New event setup ₹8,000"])}</div></div>
  <div class="ex card"><span class="tag a">{icon("calendar-sync", 15)} Review trigger</span><div class="ln3"><i>Input costs move more than 5%</i></div></div>
</div>
""",
    css=SHARED + """
.pc{position:absolute;top:0;width:440px;height:520px;padding:22px;display:flex;flex-direction:column;gap:16px}
.pc:first-child{left:0}.good{left:464px;border:2px solid var(--green-line)}
.mb{display:flex;flex-direction:column;gap:8px}
.mh{display:flex;justify-content:space-between;font-size:16px;color:var(--mute)}.mh b{font-size:15px;color:var(--ink)}
.tr3{position:relative;height:42px;border-radius:10px;background:#f3f2f9}
.tr3 i{position:absolute;left:0;top:0;bottom:0;border-radius:10px;background:var(--green)}.tr3 i.bad{background:var(--red)}
.tr3 em{position:absolute;right:12px;top:9px;font-style:normal;font-size:18px;font-weight:700;color:var(--ink)}
.gp{margin-top:auto;border-radius:14px;padding:14px 18px;background:var(--green-bg);border:1px solid var(--green-line);display:flex;flex-direction:column;gap:2px}.gp span{font-size:14px;color:var(--mute)}.gp b{font-size:32px;font-weight:800;color:var(--green)}
.gp.bad2{background:var(--red-bg);border-color:var(--red-line)}.gp.bad2 b{color:var(--red)}
.pc small{font-size:15px;color:var(--mute);line-height:1.4}
.bands{display:flex;gap:8px}
.bands span{flex:1;display:flex;flex-direction:column;align-items:center;gap:2px;border:1px solid var(--line);border-radius:12px;padding:10px 4px;font-size:20px;font-weight:700;color:var(--ink)}
.bands span b{font-size:13px;color:var(--mute)}
.bands span.on{border:2px solid var(--green);background:var(--green-bg)}
.extras{position:absolute;right:0;top:0;bottom:0;width:496px;display:flex;flex-direction:column;gap:12px}
.ex{flex:1;padding:16px 20px;display:flex;flex-direction:column;justify-content:center;gap:10px}
.ln3{display:flex;flex-wrap:wrap;gap:8px}
.ln3 i{font-style:normal;font-size:15px;font-weight:600;color:var(--ink);background:#f3f4f7;border:1px solid #e3e5ee;border-radius:10px;padding:6px 12px}
""",
)

# ---------------------------------------------------------------- 4 reprice scenarios the same day
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
dh = "".join(f'<span style="left:{k * 20}%">{d}</span>' for k, d in enumerate(days))
P(
    "reprice-the-same-day",
    "Respond fast enough to stay in the evaluation",
    "Shortlisted. Now reprice it by tonight.",
    "A revised scenario is a configuration change, not a new quote. It should be priced like one.",
    f"""
<div class="ask">
  <div class="bub2">{icon("mail", 18)}<div><b>Evaluator · Monday 10:00</b><span>What would this cost at 3,000 units instead of 5,000, with the bamboo bottle, in two colours?</span></div></div>
</div>
<div class="cfg card">
  <span class="tag p">{icon("sliders-horizontal", 15)} Configuration change</span>
  <div class="cr"><span>Quantity</span><s class="mono">5,000</s><b class="mono">3,000</b></div>
  <div class="cr"><span>Product</span><s>Steel bottle</s><b>Bamboo bottle</b></div>
  <div class="cr"><span>Print</span><s>1 colour</s><b>2 colours</b></div>
  <div class="calc mono">₹500 band − ₹18 bamboo + ₹30 print = <b>₹512</b></div>
</div>
<div class="lanes card">
  <div class="dh">{dh}</div>
  <div class="dl"><span>{icon("flag", 14)} Evaluator's shortlist call · Wed</span></div>
  <div class="ln4"><span class="who2">{icon("file-spreadsheet", 16)} Bidder rebuilding a spreadsheet</span><div class="bar2 slow"><i>Rebuild, recheck, re-approve</i></div><em class="late">Returned Thursday</em></div>
  <div class="ln4"><span class="who2 me">{icon("zap", 16)} You, rule-driven repricing</span><div class="bar2 fast"><i>40 min</i></div><em class="ok3">Returned Monday 10:40</em></div>
</div>
""",
    css=SHARED + """
.ask{position:absolute;left:0;top:0;width:560px;height:150px}
.bub2{height:100%;display:flex;gap:14px;align-items:flex-start;background:#fff;border:2px solid #f3c9a8;border-radius:18px 18px 18px 4px;padding:20px 22px;color:#c0601f}
.bub2 b{display:block;font-size:15px;color:#c0601f;margin-bottom:4px}.bub2 span{font-size:19px;color:var(--ink);line-height:1.4;font-weight:600}
.cfg{position:absolute;left:0;top:170px;bottom:0;width:560px;padding:18px 22px;display:flex;flex-direction:column;gap:8px}
.cr{flex:1;display:flex;align-items:center;gap:14px;border-bottom:1px dashed #e6e4f2}
.cr span{width:90px;font-size:14px;font-weight:600;color:var(--faint);text-transform:uppercase;letter-spacing:.06em}
.cr s{font-size:17px;color:var(--faint)}.cr b{font-size:18px;color:var(--p700)}
.calc{font-size:16px;color:var(--mute);background:var(--p50);border-radius:10px;padding:10px 14px}.calc b{font-size:20px;color:var(--ink)}
.lanes{position:absolute;left:600px;right:0;top:0;bottom:0;padding:26px 28px;display:flex;flex-direction:column;gap:20px}
.dh{position:relative;height:24px;margin-left:0;border-bottom:1px solid var(--line)}
.dh span{position:absolute;top:0;font-size:14px;font-weight:700;color:var(--faint)}
.ln4{flex:1;display:flex;flex-direction:column;justify-content:center;gap:10px;position:relative}
.who2{display:flex;gap:8px;align-items:center;font-size:17px;font-weight:700;color:#4b5470}.who2.me{color:var(--p700)}
.dl{position:absolute;left:calc(28px + (100% - 56px) * .5);top:58px;bottom:26px;border-left:3px dashed var(--amber)}
.dl span{position:absolute;bottom:-4px;left:8px;white-space:nowrap;display:flex;gap:6px;align-items:center;font-size:14px;font-weight:700;color:var(--amber)}
.bar2{height:70px;border-radius:12px;position:relative}
.bar2 i{position:absolute;left:16px;top:24px;font-style:normal;font-size:15px;font-weight:700;color:#fff;white-space:nowrap}
.slow{width:72%;background:repeating-linear-gradient(135deg,#9aa1b8 0 12px,#8b93ad 12px 24px)}
.fast{width:6%;min-width:84px;background:var(--p600)}
.ln4 em{font-style:normal;font-size:15px;font-weight:700}.late{color:var(--red)}.ok3{color:var(--green)}
""",
)

# ---------------------------------------------------------------- 5 award to first order: the handoff
items = [
    ("clipboard-list", "Every commitment", "10-day turnaround, quarterly report, any capability claimed"),
    ("calculator", "Pricing as rules", "Bands, programme costs, rate card, review trigger. Not a PDF."),
    ("shield-check", "Client requirements", "Approval workflow, sourcing and decoration limits"),
    ("users", "Named contacts", "Who orders, who approves, on both sides"),
]
pk = "".join(f'<div class="pi">{icon(i, 20)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in items)
P(
    "award-to-first-order",
    "Treat award-to-first-order as a process",
    "The writer hands over. The runner inherits it.",
    "Run a structured kickoff before the first order goes into production, not after.",
    f"""
<div class="pers"><div class="avb">{icon("pen-tool", 26)}</div><b>Bid writer</b><span>Wrote the commitments</span></div>
<div class="pack card">
  <span class="tag p">{icon("package", 15)} Handover pack</span>
  {pk}
</div>
<div class="pers rt"><div class="avb g">{icon("user-cog", 26)}</div><b>Programme manager</b><span>Has to deliver them</span></div>
<svg class="ar" width="1424" height="300" viewBox="0 0 1424 300"><path d="M210 150 L326 150" stroke="#a07cf5" stroke-width="4" marker-end="url(#h)"/><path d="M1094 150 L1200 150" stroke="#a07cf5" stroke-width="4" marker-end="url(#h)"/>
<defs><marker id="h" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#a07cf5"/></marker></defs></svg>
<div class="tl2">
  {"".join(f'<div class="ms {c}"><i></i><b>{t}</b><span>{d}</span></div>' for t, d, c in [("Award", "Week 0", "done"), ("Kickoff", "Week 1 · both sides", "key"), ("First proof approved", "Week 2", ""), ("First delivery", "Week 3", "")])}
</div>
""",
    css=SHARED + """
.pers{position:absolute;left:0;top:40px;width:200px;height:220px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;text-align:center}
.pers.rt{left:auto;right:0}
.avb{width:84px;height:84px;border-radius:50%;background:var(--p100);color:var(--p700);display:flex;align-items:center;justify-content:center}.avb.g{background:var(--green-bg);color:var(--green)}
.pers b{font-size:19px;color:var(--ink)}.pers span{font-size:15px;color:var(--mute)}
.pack{position:absolute;left:340px;right:340px;top:0;height:340px;padding:18px 22px;display:flex;flex-direction:column;gap:8px;border:2px solid var(--p300)}
.pi{flex:1;display:flex;align-items:center;gap:14px;border:1px solid var(--line);border-radius:12px;padding:0 16px;color:var(--p700)}
.pi b{display:block;font-size:17px;color:var(--ink)}.pi span{font-size:14px;color:var(--mute)}
.ar{position:absolute;left:0;top:0}
.tl2{position:absolute;left:0;right:0;bottom:0;height:130px;display:flex;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px 30px;gap:0}
.ms{flex:1;position:relative;display:flex;flex-direction:column;gap:4px;padding-top:26px}
.ms:before{content:"";position:absolute;left:0;right:0;top:8px;height:4px;background:var(--line)}
.ms i{position:absolute;left:0;top:0;width:20px;height:20px;border-radius:50%;background:#fff;border:4px solid #c3c8d6}
.ms.done i{background:var(--p600);border-color:var(--p600)}.ms.key i{border-color:var(--p600)}
.ms b{font-size:18px;color:var(--ink)}.ms span{font-size:14px;color:var(--mute)}
.ms.key b{color:var(--p700)}
""",
)

# ---------------------------------------------------------------- 6 set up the ordering mechanism
orderers = [
    ("Office managers × 6", "Up to ₹50,000 an order", "building"),
    ("HR programme lead", "Up to ₹2,00,000", "user-round"),
    ("Anything larger", "Routed to the client's finance", "shield-check"),
]
oc = "".join(f'<div class="oc">{icon(i, 20)}<div><b>{t}</b><span>{d}</span></div></div>' for t, d, i in orderers)
P(
    "ordering-mechanism",
    "Set up the ordering mechanism early",
    "Let the client order without asking for a quote",
    "Authorised orderers, limits and programme pricing set before volume arrives.",
    f"""
<div class="who3"><span class="tag" style="color:#c0601f">{icon("building-2", 15)} Client · who can order</span>{oc}</div>
<svg class="wz2" width="140" height="520" viewBox="0 0 140 520">{"".join(f'<path d="M0 {y} C70 {y} 70 260 140 260" stroke="#e8a06c" stroke-width="3" fill="none"/>' for y in (106, 260, 414))}</svg>
<div class="ptl win">
  <div class="wb"><i></i><i></i><i></i><span>Recognition programme portal</span></div>
  <div class="pb">
    <div class="pl2"><b>Bamboo bottle, 2-colour logo</b><span class="mono">₹512</span><em>Programme price</em></div>
    <div class="pl2"><b>Welcome kit · 5 items</b><span class="mono">₹1,240</span><em>Programme price</em></div>
    <div class="cart"><span>Qty 120 · Pune office</span><span class="mono">₹61,440</span><em class="apv">{icon("shield-check", 13)} Over ₹50,000 · sent to HR lead</em></div>
  </div>
</div>
<div class="rep card"><span class="tag p">{icon("chart-column", 15)} Client reporting</span><div class="bars3">{"".join(f'<i style="height:{h}%"></i>' for h in (40, 62, 55, 90, 70, 48))}</div><small>Spend by office, every quarter</small></div>
""",
    css=SHARED + """
.who3{position:absolute;left:0;top:0;bottom:0;width:400px;display:flex;flex-direction:column;gap:12px}
.oc{flex:1;display:flex;align-items:center;gap:14px;background:#fff;border:2px solid #f3c9a8;border-radius:16px;padding:0 18px;color:#c0601f}
.oc b{display:block;font-size:18px;color:var(--ink)}.oc span{font-size:15px;color:var(--mute)}
.wz2{position:absolute;left:400px;top:0}
.ptl{position:absolute;left:540px;width:540px;top:0;bottom:0;border:2px solid var(--p300)}
.pb{padding:18px;display:flex;flex-direction:column;gap:12px;height:calc(100% - 42px)}
.pl2{flex:1;display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:12px;padding:0 16px}
.pl2 b{flex:1;font-size:17px;color:var(--ink)}.pl2 span{font-size:18px;font-weight:700;color:var(--ink)}
.pl2 em{font-style:normal;font-size:12px;font-weight:700;color:var(--green);background:var(--green-bg);border-radius:999px;padding:2px 8px}
.cart{flex:1.3;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;background:var(--p50);border:2px solid var(--p200);border-radius:12px;padding:12px 16px}
.cart span{font-size:17px;font-weight:600;color:var(--ink)}
.apv{width:100%;font-style:normal;display:flex;gap:6px;align-items:center;font-size:14px;font-weight:700;color:var(--amber)}
.rep{position:absolute;right:0;top:0;bottom:0;width:300px;padding:22px;display:flex;flex-direction:column;gap:14px}
.bars3{flex:1;display:flex;align-items:flex-end;gap:10px;border-bottom:2px solid var(--line)}
.bars3 i{flex:1;background:var(--p300);border-radius:6px 6px 0 0}.bars3 i:nth-child(4){background:var(--p600)}
.rep small{font-size:15px;color:var(--mute)}
""",
)
assert 120 * 512 == 61440

# ---------------------------------------------------------------- 7 Nova Core: programme rules, scenarios, portal
P(
    "nova-core-gifting-programme",
    "How Nova Core supports gifting programmes",
    "One programme, priced by rules end to end",
    "Scenario repricing during evaluation, then the same rules apply in the client's portal.",
    f"""
<div class="rules card">
  <span class="tag p">{icon("book-open-check", 15)} Programme rules · Recognition 2027</span>
  {"".join(f'<div class="ru">{icon(i, 18)}<span>{t}</span><b class="mono">{v}</b></div>' for i, t, v in [("layers", "Band 1,000–2,499", "₹530"), ("layers", "Band 2,500–4,999", "₹500"), ("layers", "Band 5,000+", "₹480"), ("palette", "Each extra print colour", "+₹30"), ("timer", "48 h rush", "+12%"), ("calendar-sync", "Review if input cost moves", "> 5%")])}
</div>
<svg class="cn2" width="110" height="520" viewBox="0 0 110 520"><path d="M0 150 L110 150" stroke="#6d5df6" stroke-width="4"/><path d="M0 380 L110 380" stroke="#6d5df6" stroke-width="4"/><circle cx="0" cy="150" r="6" fill="#6d5df6"/><circle cx="0" cy="380" r="6" fill="#6d5df6"/></svg>
<div class="scn card">
  <span class="tag p">{icon("git-compare", 15)} During evaluation · CPQ scenarios</span>
  <div class="cmp"><div><small>Submitted</small><b>5,000 · steel · 1 colour</b><em class="mono">₹480</em></div>{icon("arrow-right", 22)}<div class="nw"><small>Revised · 40 min</small><b>3,000 · bamboo · 2 colours</b><em class="mono">₹512</em></div></div>
</div>
<div class="prt card">
  <span class="tag g">{icon("shopping-bag", 15)} After award · client portal</span>
  <div class="cmp"><div><small>Pune office orders 120</small><b>Programme price applied</b><em class="mono">₹512</em></div><div class="nw g2"><small>No quote request</small><b>Over ₹50,000 · approval</b><em>HR lead</em></div></div>
</div>
""",
    css=SHARED + """
.rules{position:absolute;left:0;top:0;bottom:0;width:520px;padding:20px 22px;display:flex;flex-direction:column;gap:8px;border:2px solid var(--p300)}
.ru{flex:1;display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:12px;padding:0 14px;color:var(--p700)}
.ru span{flex:1;font-size:16px;font-weight:600;color:var(--ink)}.ru b{font-size:17px;color:var(--ink)}
.cn2{position:absolute;left:520px;top:0}
.scn,.prt{position:absolute;left:630px;right:0;height:250px;padding:20px 24px;display:flex;flex-direction:column;gap:16px}
.scn{top:0}.prt{bottom:0;border:2px solid var(--green-line)}
.cmp{flex:1;display:flex;align-items:center;gap:16px;color:var(--p600)}
.cmp>div{flex:1;height:100%;border:1px solid var(--line);border-radius:14px;padding:14px 18px;display:flex;flex-direction:column;gap:4px;justify-content:center}
.cmp small{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint)}
.cmp b{font-size:17px;color:var(--ink)}.cmp em{font-style:normal;font-size:26px;font-weight:700;color:var(--ink)}
.cmp .nw{border:2px solid var(--p400);background:var(--p50)}.cmp .nw em{color:var(--p700)}
.cmp .g2{border:2px solid #f3dc9b;background:var(--amber-bg)}.cmp .g2 em{font-family:Inter;font-size:20px;color:var(--amber)}
""",
)
