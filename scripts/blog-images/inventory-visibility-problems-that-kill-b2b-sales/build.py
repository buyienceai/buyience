import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.r{background:var(--red-bg);color:var(--red)}.ic.n{background:#f0eef8;color:var(--mute)}.ic.s{background:var(--p700);color:#fff}
.hatch{background:repeating-linear-gradient(135deg,#ebe7fd 0 10px,#fff 10px 20px);border:2px dashed var(--p300)}
"""

# ---------------------------------------------------------------- 1 hero: leaky pipe
leaks = [
    ("Quoting blind", "Accepted, then can’t ship"),
    ("“Let me check”", "Hours while others answer"),
    ("Portal can’t be trusted", "Buyers phone, or leave"),
    ("Stock promised twice", "“Sorry, we oversold”"),
    ("Stock you can’t see", "On the shelf, sold as zero"),
    ("Silent backorders", "Short delivery, found late"),
]
drops = "".join(
    f'<div class="lk"><div class="hole"></div><svg class="drip" width="22" height="30" viewBox="0 0 22 30"><path d="M11 0 C11 0 0 14 0 20 a11 10 0 0 0 22 0 C22 14 11 0 11 0Z" fill="url(#dg)"/></svg>'
    f'<div class="lc"><div class="n">{i + 1}</div><div class="h">{a}</div><div class="m">{b}</div></div></div>'
    for i, (a, b) in enumerate(leaks)
)
P(
    "six-problems",
    "Inventory visibility",
    "Six places a sale leaks out",
    "Between “can you supply this?” and a full delivery, poor stock visibility loses orders quietly.",
    f"""
<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="dg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b39bf7"/><stop offset="1" stop-color="#6d5df6"/></linearGradient></defs></svg>
<div class="end e1"><div class="ic s">{icon("message-circle", 26)}</div><div><div class="h">“Can you supply 500 by Friday?”</div><div class="m">The buyer asks</div></div></div>
<div class="end e2"><div class="ic g">{icon("truck", 26)}</div><div><div class="h">Shipped in full</div><div class="m">What should happen</div></div></div>
<div class="pipe"><div class="flow"></div></div>
<div class="leaks">{drops}</div>
""",
    foot="The six problems in this guide",
    css=SHARED + """
.end{position:absolute;top:40px;display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 20px;box-shadow:0 8px 22px rgba(27,19,64,.06);z-index:2}
.end .h{font-size:20px}.end .m{font-size:15px}.e1{left:0}.e2{right:0}
.pipe{position:absolute;left:118px;right:118px;top:150px;height:34px;border-radius:17px;background:linear-gradient(180deg,#ddd5fc,#c9b8fa);box-shadow:inset 0 -6px 0 rgba(109,93,246,.18)}
.flow{position:absolute;inset:9px 14px;border-radius:9px;background:linear-gradient(90deg,#6d5df6 0%,#8b5cf6 40%,#c9b8fa 100%);opacity:.9}
.leaks{position:absolute;left:40px;right:40px;top:167px;display:grid;grid-template-columns:repeat(6,1fr);gap:18px}
.lk{display:flex;flex-direction:column;align-items:center}
.hole{width:18px;height:18px;border-radius:50%;background:#fff;border:4px solid #6d5df6;position:relative;z-index:1}
.drip{margin-top:10px}.lk:nth-child(even) .drip{margin-top:26px}
.lc{margin-top:16px;width:100%;min-height:178px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px 16px 22px;text-align:center;box-shadow:0 8px 22px rgba(27,19,64,.05)}
.lk:nth-child(even) .lc{margin-top:0;min-height:162px}
.lc .n{width:36px;height:36px;margin:0 auto 10px;border-radius:50%;background:var(--p100);color:var(--p700);font-weight:800;font-size:17px;display:flex;align-items:center;justify-content:center}
.lc .h{font-size:19px;line-height:1.2}.lc .m{margin-top:6px;font-size:15px;line-height:1.3}
""",
)

# ---------------------------------------------------------------- 2 warehouse vs sales
P(
    "warehouse-vs-sales",
    "Why it’s a sales problem",
    "The shelf can be right and the sale still lost",
    "The warehouse asks “does the system match the shelf?” Sales needs an answer while the buyer is deciding.",
    f"""
<div class="card wh">
  <div class="hd"><div class="ic n">{icon("warehouse", 24)}</div><div><div class="h">Warehouse view</div><div class="m">Cycle count</div></div></div>
  <div class="cnt"><span>Bin A-14 · system</span><b class="mono">300</b></div>
  <div class="cnt"><span>Bin A-14 · shelf</span><b class="mono">300</b></div>
  <div class="chip g">{icon("check", 16)} Counts match</div>
  <div class="blind">{icon("eye-off", 20)}<span>Accurate for the warehouse. Not visible to the rep who is quoting.</span></div>
</div>
<div class="card chat">
  <div class="hd"><div class="ic p">{icon("message-circle", 24)}</div><div><div class="h">Sales view</div><div class="m">The same morning</div></div></div>
  <div class="b by">Can you supply 500 by Friday?</div>
  <div class="b rep">Let me check and get back to you.</div>
  <div class="wait">{icon("hourglass", 16)} Phone the warehouse · walk the aisle · check yesterday’s sheet</div>
  <div class="b rep late"><span class="t mono">3 h later</span>Yes, we can do 500!</div>
  <div class="gone">{icon("circle-x", 18)} Buyer already ordered elsewhere</div>
</div>
<div class="card stat">
  <div class="ring"><svg width="200" height="200" viewBox="0 0 42 42"><circle cx="21" cy="21" r="15.9" fill="none" stroke="#ebe7fd" stroke-width="5"/>
  <circle cx="21" cy="21" r="15.9" fill="none" stroke="url(#sg)" stroke-width="5" stroke-dasharray="28 72" stroke-dashoffset="25" stroke-linecap="round"/>
  <defs><linearGradient id="sg"><stop offset="0" stop-color="#c847e9"/><stop offset="1" stop-color="#6d5df6"/></linearGradient></defs></svg>
  <div class="pct grad-text">28%</div></div>
  <div class="cap">of B2B buyers were put off ordering by inaccurate stock levels</div>
  <div class="also"><div class="ic p">{icon("store", 22)}</div><span>McKinsey’s B2B Pulse points the same way: buyers rank online product availability among the things they most want.</span></div>
  <div class="src">Sana Commerce 2025 B2B Buyer Report, 750 buyers. A vendor survey, as reported in the trade press.</div>
</div>
""",
    foot="Warehouse accuracy vs sales speed",
    css=SHARED + """
.card{position:absolute;top:0;bottom:0;padding:26px 28px;display:flex;flex-direction:column}
.hd{display:flex;gap:14px;align-items:center;margin-bottom:22px}.hd .h{font-size:21px}.hd .m{font-size:15px}
.wh{left:0;width:360px}.cnt{display:flex;justify-content:space-between;align-items:center;padding:16px 0;border-bottom:1px solid var(--line);font-size:17px;color:var(--body)}.cnt b{font-size:24px;color:var(--ink)}
.wh .chip{margin-top:26px;font-size:17px}.blind{margin-top:auto;display:flex;gap:12px;align-items:flex-start;background:var(--p50);border-radius:14px;padding:16px;font-size:16px;line-height:1.35;color:var(--body)}.blind svg{color:var(--p700);flex:none;margin-top:2px}
.chat{left:390px;width:600px;gap:14px}
.b{max-width:78%;padding:13px 18px;border-radius:18px;font-size:18px;line-height:1.3}
.by{background:#f0eef8;color:var(--ink);border-bottom-left-radius:6px}
.rep{align-self:flex-end;background:var(--p700);color:#fff;border-bottom-right-radius:6px}
.rep.late{opacity:.55;display:flex;flex-direction:column;gap:2px}.rep .t{font-size:12px;color:#ddd5fc}
.wait{align-self:center;display:flex;gap:8px;align-items:center;font-size:14px;color:var(--mute);background:#fff;border:1px dashed var(--line);border-radius:999px;padding:6px 14px}
.gone{align-self:center;margin-top:4px;display:flex;gap:8px;align-items:center;font-size:16px;font-weight:700;color:var(--red);background:var(--red-bg);border:1px solid var(--red-line);border-radius:999px;padding:8px 16px}
.stat{left:1020px;right:0;display:flex;flex-direction:column;align-items:center;text-align:center}
.ring{position:relative;width:200px;height:200px;flex:none}.pct{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:800;letter-spacing:-.02em}
.cap{margin-top:24px;font-size:18px;font-weight:600;color:var(--ink);line-height:1.35}
.also{margin-top:auto;display:flex;gap:12px;align-items:center;text-align:left;background:var(--p50);border-radius:14px;padding:14px;font-size:15px;line-height:1.35;color:var(--body)}
.src{margin-top:16px;padding-top:16px;border-top:1px solid var(--line);width:100%;font-size:13px;color:var(--faint);line-height:1.4}
""",
)

# ---------------------------------------------------------------- 3 quoting blind
opts = [
    ("package", "Ship short and explain"),
    ("clock", "Delay the whole order"),
    ("replace", "Go back and re‑quote"),
]
optc = "".join(
    f'<div class="op"><div class="ic r">{icon(ic, 22)}</div><div class="h">{t}</div><div class="x">{icon("circle-x", 22, "#e5484d")}</div></div>'
    for ic, t in opts
)
P(
    "quoting-blind",
    "Problem 1 · Quoting blind",
    "The quote was won. The stock wasn’t there.",
    "A quote built from a price list, not from live stock, is a promise made without checking.",
    f"""
<div class="card q">
  <div class="qh"><span>QUOTE</span><b class="mono">Q-1042</b></div>
  <div class="ql"><span>Hex bolt M10 · zinc</span><b class="mono">2,000</b></div>
  <div class="ql"><span>Unit price</span><b class="mono">agreed</b></div>
  <div class="ql dim"><span>Stock checked?</span><b>—</b></div>
  <div class="stamp">{icon("badge-check", 26)} ACCEPTED</div>
</div>
<svg class="arrow" width="90" height="40" viewBox="0 0 90 40"><path d="M4 20 H74" stroke="#c9b8fa" stroke-width="4" stroke-dasharray="8 7"/><path d="M68 9 L84 20 L68 31" stroke="#8662f2" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="right">
  <div class="card wb">
    <div class="wt"><div class="ic n">{icon("warehouse", 22)}</div><div class="h">Then the warehouse checks</div></div>
    <div class="bar"><div class="have"><b class="mono">1,200</b> available now</div><div class="miss hatch"><b class="mono">800</b> three weeks out</div></div>
    <div class="ax mono"><span>0</span><span>2,000 promised</span></div>
  </div>
  <svg class="fork" width="1000" height="90" viewBox="0 0 1000 90"><path d="M500 0 V34 M500 34 H170 V90 M500 34 V90 M500 34 H830 V90" stroke="#f2b8ba" stroke-width="3" fill="none"/></svg>
  <div class="ops">{optc}</div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.q{position:absolute;left:0;top:70px;width:330px;padding:26px 26px 30px;transform:rotate(-2deg)}
.qh{display:flex;justify-content:space-between;font-size:13px;font-weight:700;letter-spacing:.14em;color:var(--mute);padding-bottom:14px;border-bottom:1px solid var(--line)}.qh b{color:var(--ink);font-size:16px;letter-spacing:0}
.ql{display:flex;justify-content:space-between;padding:15px 0;border-bottom:1px solid var(--line);font-size:17px;color:var(--body)}.ql b{color:var(--ink)}.ql.dim span,.ql.dim b{color:var(--faint)}
.stamp{margin-top:26px;display:inline-flex;gap:10px;align-items:center;color:var(--green);border:3px solid var(--green);border-radius:12px;padding:8px 16px;font-weight:800;font-size:22px;letter-spacing:.1em;transform:rotate(-6deg)}
.arrow{position:absolute;left:350px;top:230px}
.right{position:absolute;left:424px;right:0;top:10px}
.wb{padding:28px 30px 24px}.wt{display:flex;gap:12px;align-items:center;margin-bottom:18px}.wt .h{font-size:21px}
.bar{display:flex;height:88px;border-radius:14px;overflow:hidden}
.have{flex:12;background:linear-gradient(90deg,#8b5cf6,#6d5df6);color:#fff;display:flex;align-items:center;gap:8px;padding:0 22px;font-size:18px}.have b{font-size:26px}
.miss{flex:8;border-radius:0 14px 14px 0;color:var(--p700);display:flex;align-items:center;gap:8px;padding:0 20px;font-size:18px;font-weight:600}.miss b{font-size:26px}
.ax{display:flex;justify-content:space-between;margin-top:10px;font-size:14px;color:var(--faint)}
.fork{display:block;margin:0 auto}
.ops{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.op{position:relative;background:#fff;border:1px solid var(--red-line);border-radius:18px;padding:26px 22px;display:flex;gap:14px;align-items:center}
.op .h{font-size:19px;line-height:1.25;padding-right:20px}.op .x{position:absolute;top:-11px;right:-11px;background:#fff;border-radius:50%}
""",
)

# ---------------------------------------------------------------- 4 double promise
P(
    "double-promise",
    "Problem 4 · The same stock promised twice",
    "300 units on the shelf. 600 units promised.",
    "If stock only leaves the system when it ships, every rep still sees it as free.",
    f"""
<div class="shelf"><div class="ic s">{icon("boxes", 28)}</div><div><div class="big mono">300</div><div class="m">units in one batch</div></div></div>
<div class="lane bad">
  <div class="lt"><span class="chip r">{icon("truck", 16)} Deducted when it ships</span></div>
  <div class="steps">
    <div class="rep"><div class="av a">A</div><div><div class="h">Rep A sees 300</div><div class="m">Confirms 300</div></div></div>
    <div class="rep"><div class="av b">B</div><div><div class="h">Rep B sees 300</div><div class="m">Confirms 300</div></div></div>
    <div class="meter"><div class="mt"><span>Promised</span><b class="mono">600 / 300</b></div><div class="mb"><i class="ok"></i><i class="over"></i></div></div>
    <div class="out r">{icon("phone", 20)} “Sorry, we oversold”</div>
  </div>
</div>
<div class="lane good">
  <div class="lt"><span class="chip g">{icon("lock", 16)} Reserved when confirmed</span></div>
  <div class="steps">
    <div class="rep"><div class="av a">A</div><div><div class="h">Rep A sees 300</div><div class="m">Confirms 300, held</div></div></div>
    <div class="rep"><div class="av b">B</div><div><div class="h">Rep B sees 0</div><div class="m">Offers the next date</div></div></div>
    <div class="meter"><div class="mt"><span>Promised</span><b class="mono">300 / 300</b></div><div class="mb"><i class="full"></i></div></div>
    <div class="out g">{icon("badge-check", 20)} Both told the truth</div>
  </div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.shelf{position:absolute;left:0;top:0;bottom:0;width:250px;background:linear-gradient(160deg,#8b5cf6,#6d5df6);border-radius:22px;color:#fff;display:flex;flex-direction:column;justify-content:center;gap:18px;padding:30px;box-shadow:0 20px 44px rgba(109,93,246,.3)}
.shelf .ic.s{background:rgba(255,255,255,.2);width:60px;height:60px}.big{font-size:72px;font-weight:800;line-height:1}.shelf .m{color:#ddd5fc;font-size:18px;margin-top:6px}
.lane{position:absolute;left:280px;right:0;height:242px;border-radius:22px;padding:24px 26px;display:flex;flex-direction:column;justify-content:space-between;border:1px solid var(--line);background:#fff}
.bad{top:0;background:linear-gradient(90deg,#fff,#fff6f6)}.good{bottom:0;background:linear-gradient(90deg,#fff,#f2fbf8)}
.lt .chip{font-size:16px}
.steps{margin-bottom:14px;display:grid;grid-template-columns:1fr 1fr 1.15fr 1.05fr;gap:18px;align-items:center}
.rep{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px 16px}
.rep .h{font-size:18px}.rep .m{font-size:15px}
.av{width:44px;height:44px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;color:#fff;font-size:18px;flex:none}.av.a{background:#8662f2}.av.b{background:#c847e9}
.meter{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px}
.mt{display:flex;justify-content:space-between;font-size:15px;color:var(--mute);margin-bottom:10px}.mt b{color:var(--ink);font-size:17px}
.mb{display:flex;height:22px;border-radius:11px;overflow:hidden;background:#f0eef8}
.mb .ok{flex:1;background:#8b5cf6}.mb .over{flex:1;background:repeating-linear-gradient(135deg,#e5484d 0 8px,#f7b4b6 8px 16px)}.mb .full{flex:1;background:var(--green)}
.out{display:flex;gap:10px;align-items:center;justify-content:center;border-radius:16px;padding:20px 14px;font-size:18px;font-weight:700;text-align:center}
.out.r{background:var(--red-bg);color:var(--red);border:1px solid var(--red-line)}.out.g{background:var(--green-bg);color:var(--green);border:1px solid var(--green-line)}
""",
)

# ---------------------------------------------------------------- 5 stating availability (annotated quote line)
P(
    "state-availability",
    "How to state availability",
    "Give a quantity, not a yes",
    "Five habits that make an availability figure on a quote something a buyer can plan around.",
    f"""
<div class="card ui">
  <div class="top"><div class="ic p">{icon("package", 24)}</div><div class="nm"><div class="h">Hex bolt M10 · zinc</div><div class="m mono">HB-M10-Z · quote line 1</div></div><div class="qty"><span class="m">Qty</span><b class="mono">2,000</b></div></div>
  <div class="av">
    <div class="bar"><div class="now"><b class="mono">1,200</b> available now</div><div class="due hatch"><b class="mono">800</b> due in on the 14th</div></div>
    <span class="pin p1">1</span><span class="pin p3">3</span>
  </div>
  <div class="meta">
    <div class="mi">{icon("map-pin", 18)} Ships from the North warehouse<span class="pin p2">2</span></div>
    <div class="mi">{icon("timer", 18)} Figure held for 7 days<span class="pin p4">4</span></div>
  </div>
  <div class="ops"><div class="ol">If you need it sooner<span class="pin p5">5</span></div>
    <label class="on"><i></i>Ship 1,200 now, 800 on the 14th</label>
    <label><i></i>Wait and ship all 2,000</label>
    <label><i></i>Substitute a stocked equivalent</label>
  </div>
</div>
<div class="notes">
  <div class="nt"><span class="pin">1</span><div><div class="h">A quantity, not “in stock”</div><div class="m">Say exactly how many</div></div></div>
  <div class="nt"><span class="pin">2</span><div><div class="h">Where it ships from</div><div class="m">If location changes delivery</div></div></div>
  <div class="nt"><span class="pin">3</span><div><div class="h">Now, apart from expected</div><div class="m">Incoming stock is a forecast</div></div></div>
  <div class="nt"><span class="pin">4</span><div><div class="h">A shelf life</div><div class="m">How long the figure holds</div></div></div>
  <div class="nt"><span class="pin">5</span><div><div class="h">Options when short</div><div class="m">Let the buyer choose</div></div></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.ui{position:absolute;left:0;top:0;bottom:0;width:860px;padding:26px 30px}
.top{display:flex;gap:16px;align-items:center;padding-bottom:20px;border-bottom:1px solid var(--line)}.nm{flex:1}.nm .h{font-size:22px}.nm .m{font-size:14px;margin-top:2px}
.qty{text-align:right}.qty .m{font-size:13px;display:block}.qty b{font-size:28px;color:var(--ink)}
.av{position:relative;margin-top:30px}
.bar{display:flex;height:70px;border-radius:12px;overflow:hidden}
.now{flex:12;background:linear-gradient(90deg,#8b5cf6,#6d5df6);color:#fff;display:flex;align-items:center;gap:8px;padding:0 20px;font-size:17px}.now b{font-size:22px}
.due{flex:8;border-radius:0 12px 12px 0;color:var(--p700);display:flex;align-items:center;gap:8px;padding:0 18px;font-size:17px;font-weight:600}.due b{font-size:22px}
.pin{display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;border-radius:50%;background:#c847e9;color:#fff;font-size:14px;font-weight:800;flex:none;box-shadow:0 0 0 4px #fff}
.av .pin{position:absolute;top:-13px}.p1{left:40px}.p3{left:calc(60% + 30px)}
.meta{display:flex;gap:14px;margin-top:28px}
.mi{position:relative;display:flex;gap:10px;align-items:center;background:var(--p50);border-radius:12px;padding:12px 16px;font-size:16px;font-weight:600;color:var(--body)}.mi svg{color:var(--p700)}
.mi .pin{position:absolute;top:-12px;right:-10px}
.ops{position:relative;margin-top:28px;border:1px solid var(--line);border-radius:14px;padding:18px 20px;display:flex;flex-direction:column;gap:14px}
.ol{font-size:14px;font-weight:700;color:var(--mute);letter-spacing:.08em;text-transform:uppercase}.ops .pin{position:absolute;top:-13px;right:-12px}
.ops label{display:flex;gap:12px;align-items:center;font-size:17px;color:var(--body)}
.ops label i{width:20px;height:20px;border-radius:50%;border:2px solid var(--p300);flex:none}.ops label.on i{border:6px solid var(--p700)}.ops label.on{color:var(--ink);font-weight:600}
.notes{position:absolute;left:900px;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:space-between}
.nt{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 18px}
.nt .pin{box-shadow:none}.nt .h{font-size:18px}.nt .m{font-size:14px;margin-top:2px}
""",
)

# ---------------------------------------------------------------- 6 four measures (dashboard tiles)
spark = [
    "M0 40 L20 34 L40 37 L60 26 L80 30 L100 18 L120 22 L140 12",
    "M0 18 L20 26 L40 22 L60 30 L80 28 L100 36 L120 33 L140 40",
    "M0 12 L20 20 L40 16 L60 28 L80 24 L100 34 L120 30 L140 38",
    "M0 38 L20 32 L40 34 L60 24 L80 26 L100 16 L120 18 L140 8",
]
tiles = [
    ("truck", "Short-ship rate", "orders shipped short", "confirmed orders", "Promises made without reliable stock data"),
    ("replace", "Quote retractions", "quotes revised or withdrawn for stock", "quotes sent", "Ask reps to tag these for a month"),
    ("timer", "Time to confirm", "hours from stock question", "to a clear answer", "Measured in hours? It’s costing quotes"),
    ("monitor-smartphone", "Portal-to-phone", "repeat orders by phone", "all repeat orders from portal buyers", "“Not sure it was in stock” is the tell"),
]
tc = "".join(
    f'<div class="tile"><div class="tt"><div class="ic p">{icon(ic, 24)}</div><div class="h">{n}</div></div>'
    f'<div class="fr"><div class="nu">{a}</div><div class="dn">{b}</div></div>'
    f'<svg class="sp" width="100%" height="48" viewBox="0 0 140 48" preserveAspectRatio="none"><path d="{spark[i]}" stroke="#b39bf7" stroke-width="3" fill="none" vector-effect="non-scaling-stroke"/></svg>'
    f'<div class="m">{t}</div></div>'
    for i, (ic, n, a, b, t) in enumerate(tiles)
)
P(
    "four-measures",
    "Measuring what it costs you",
    "Four numbers that make lost sales visible",
    "None needs special software. Track them for a month before changing anything.",
    f"""
<div class="dash">
  <div class="bar"><div class="dots"><i></i><i></i><i></i></div><div class="tb">{icon("chart-column", 18)} Stock visibility baseline</div><div class="chip p">{icon("calendar-clock", 16)} Track for 1 month</div></div>
  <div class="tiles">{tc}</div>
</div>
""",
    foot="Lines show shape only, not benchmarks",
    css=SHARED + """
.dash{position:absolute;inset:0;background:#fff;border:1px solid var(--line);border-radius:22px;box-shadow:0 14px 40px rgba(27,19,64,.07);overflow:hidden}
.bar{display:flex;align-items:center;gap:18px;padding:16px 24px;border-bottom:1px solid var(--line);background:var(--p50)}
.dots{display:flex;gap:7px}.dots i{width:12px;height:12px;border-radius:50%;background:#ddd5fc}
.tb{flex:1;display:flex;gap:10px;align-items:center;font-size:18px;font-weight:700;color:var(--ink)}.tb svg{color:var(--p700)}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;padding:24px;height:calc(100% - 69px)}
.tile{border:1px solid var(--line);border-radius:18px;padding:22px 22px 20px;display:flex;flex-direction:column;gap:16px}
.tt{display:flex;gap:12px;align-items:center}.tt .h{font-size:21px}
.fr{text-align:center;background:var(--p50);border-radius:14px;padding:16px 12px}
.nu{font-size:17px;font-weight:700;color:var(--p700);padding-bottom:10px;border-bottom:2px solid var(--p300)}
.dn{font-size:17px;font-weight:600;color:var(--body);padding-top:10px}
.sp{margin-top:auto}.tile .m{font-size:15px;line-height:1.35;min-height:42px}
""",
)

# ---------------------------------------------------------------- 7 where Buyience fits (hub)
P(
    "where-buyience-fits",
    "Where Buyience fits",
    "One stock picture for quoting and ordering",
    "Quotes, customer prices, orders and stock in one platform, with stock held the moment an order is placed.",
    f"""
<svg class="wires" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M370 120 C 470 120, 470 230, 552 245" stroke="#c9b8fa" stroke-width="4" fill="none"/>
  <path d="M370 400 C 470 400, 470 290, 552 275" stroke="#c9b8fa" stroke-width="4" fill="none"/>
  <path d="M872 260 C 960 260, 960 80, 1054 80" stroke="#8b5cf6" stroke-width="4" fill="none"/>
  <path d="M872 260 L 1054 260" stroke="#8b5cf6" stroke-width="4" fill="none"/>
  <path d="M872 260 C 960 260, 960 440, 1054 440" stroke="#12a27e" stroke-width="4" fill="none"/>
</svg>
<div class="in i1"><div class="ic p">{icon("warehouse", 26)}</div><div><div class="h">Every warehouse</div><div class="m">Multi-warehouse stock</div></div></div>
<div class="in i2"><div class="ic p">{icon("truck", 26)}</div><div><div class="h">Purchase orders</div><div class="m">Linked to incoming stock</div></div></div>
<div class="hub">
  <div class="lab">One live figure</div>
  <div class="row3"><div><b class="mono">1,200</b><span>available</span></div><div><b class="mono">300</b><span>reserved</span></div><div><b class="mono">800</b><span>incoming</span></div></div>
  <div class="chip w">{icon("lock", 16)} Held when an order is placed</div>
</div>
<div class="out o1"><div class="ic p">{icon("file-check", 24)}</div><div><div class="h">Reps quoting</div><div class="m">Stock next to the price</div></div></div>
<div class="out o2"><div class="ic p">{icon("store", 24)}</div><div><div class="h">Buyer portal</div><div class="m">The same figure buyers trust</div></div></div>
<div class="out o3"><div class="ic g">{icon("package-check", 24)}</div><div><div class="h">Confirmed orders</div><div class="m">Stop showing as free</div></div></div>
""",
    foot="How Buyience handles stock",
    css=SHARED + """
.wires{position:absolute;inset:0}
.in,.out{position:absolute;display:flex;gap:16px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px 22px;box-shadow:0 8px 22px rgba(27,19,64,.06)}
.in{left:0;width:370px}.in .h,.out .h{font-size:21px}.in .m,.out .m{font-size:15px}.i1{top:76px}.i2{top:356px}
.out{left:1054px;right:0;padding:16px 20px}.o1{top:38px}.o2{top:218px}.o3{top:398px}
.hub{position:absolute;left:552px;top:120px;width:320px;height:280px;border-radius:28px;background:linear-gradient(140deg,#8b5cf6,#6d5df6);box-shadow:0 22px 50px rgba(109,93,246,.36);color:#fff;padding:28px 26px;display:flex;flex-direction:column;gap:18px}
.hub .lab{font-size:15px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#ddd5fc}
.row3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.row3 div{background:rgba(255,255,255,.13);border-radius:14px;padding:12px 10px;display:flex;flex-direction:column;gap:2px}
.row3 b{font-size:26px}.row3 span{font-size:13px;color:#ddd5fc}
.chip.w{background:rgba(255,255,255,.2);color:#fff;margin-top:auto;white-space:nowrap;font-size:15px}
""",
)
print("built", D)
