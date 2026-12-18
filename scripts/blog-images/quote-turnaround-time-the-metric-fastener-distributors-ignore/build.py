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
PART = "M12 × 50 hex bolt, zinc"
QTY = "2,000"


def rs(v):
    return f"₹{v:,.2f}"


def hm(m):
    return f"{m // 60}h {m % 60:02d}m" if m >= 60 else f"{m}m"


# The one quote followed through the post: received 9:12, sent 16:52
STEPS = [("Waiting in the inbox", 138, "w", "inbox"), ("Checking current pricing", 45, "k", "calculator"), ("Checking stock", 35, "k", "warehouse"),
         ("Waiting for approval", 185, "w", "user-check"), ("Formatting and sending", 57, "k", "file-text")]
TOTAL = sum(s[1] for s in STEPS)
assert TOTAL == 460  # 7h 40m, 9:12 -> 16:52
WORK = sum(s[1] for s in STEPS if s[2] == "k")
WAIT = TOTAL - WORK

# ---------------------------------------------------------------- 0 hero: three suppliers, one RFQ
# timeline Mon 09:00 .. Thu 12:00 compressed: Mon gets most width
LANES = [
    ("Supplier A", "Mon 11:40", "2h 30m", 6.85, "won"),
    ("You", "Mon 16:52", "7h 40m", 6.78, "late"),
    ("Supplier C", "Thu 10:05", "3 days", 6.62, "late"),
]
POS = {"Mon 09:10": 0.0, "Mon 11:40": 0.12, "Mon 14:20": 0.36, "Mon 16:52": 0.52, "Thu 10:05": 0.93}
TW = 1180
lanes = ""
for name, at, took, pr, st in LANES:
    x = POS[at] * TW
    lanes += f'''<div class="ln0 {st} {"last" if at.startswith("Thu") else ""}"><div class="nm0"><b>{name}</b><span>{took} to quote</span></div>
<div class="tr0"><div class="bar0" style="width:{x:.0f}px"></div><div class="qt0" style="left:{x:.0f}px"><i>{icon("file-text", 16)}</i><div><b class="mono">{rs(pr)}</b><span>{at}</span></div>{'<em class="chip g">'+icon("check", 13)+' Ordered</em>' if st == "won" else '<em class="chip sl">After the PO</em>'}</div></div></div>'''
po = POS["Mon 14:20"] * TW
P(
    "first-credible-quote-wins",
    "Quote turnaround time in fastener distribution",
    "The first credible quote usually wins",
    f"One RFQ for {QTY} {PART}, sent to three suppliers. The cheapest quote arrived after the order was placed.",
    f"""
<div class="tl0 card">
  <div class="hd0"><span class="tag p">{icon("mail", 15)} RFQ · {QTY} × {PART}</span><span class="mono rq0">Sent Mon 09:10</span></div>
  <div class="ax0">{"".join(f'<span style="left:{POS[k] * TW + 190:.0f}px">{k}</span>' for k in ["Mon 09:10", "Thu 10:05"])}<em style="left:{POS["Mon 14:20"] * TW + 190:.0f}px">{icon("shopping-cart", 14)} Buyer places PO · Mon 14:20</em></div>
  {lanes}
  <div class="po0" style="left:{po + 190 + 24:.0f}px"></div>
  <div class="ft0">{icon("trending-down", 16)} Your quote was {rs(6.85 - 6.78)} cheaper per bolt and arrived 2h 32m after the order went to Supplier A.</div>
</div>
""",
    css=SHARED + """
.tl0{position:absolute;inset:0;padding:20px 24px;display:flex;flex-direction:column;gap:14px}
.hd0{display:flex;justify-content:space-between;align-items:center}.rq0{font-size:14px;color:var(--mute)}
.ax0{position:relative;height:18px;font-size:13px;font-weight:700;color:var(--faint)}.ax0 span{position:absolute;transform:translateX(-10%)}.ax0 em{position:absolute;transform:translateX(-50%);font-style:normal;display:flex;align-items:center;gap:6px;white-space:nowrap;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:999px;padding:2px 10px;top:-4px}
.ln0{display:flex;align-items:center;gap:20px;flex:1}
.nm0{width:170px;flex:none}.nm0 b{display:block;font-size:19px;color:var(--ink)}.nm0 span{font-size:14px;color:var(--mute)}
.tr0{position:relative;flex:1;height:100%;border-left:2px solid var(--line)}
.bar0{position:absolute;left:0;top:50%;height:10px;margin-top:-5px;border-radius:0 6px 6px 0;background:#e3e6ee}
.ln0.won .bar0{background:var(--green)}.ln0.late .bar0{background:#c9ccd8}
.qt0{position:absolute;top:50%;transform:translateY(-50%);display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:8px 12px;box-shadow:0 6px 18px rgba(27,19,64,.07);white-space:nowrap}
.qt0 i{width:32px;height:32px;border-radius:9px;display:flex;align-items:center;justify-content:center;background:#eef0f5;color:#4b5470}
.ln0.won .qt0{border-color:var(--green-line)}.ln0.won .qt0 i{background:var(--green-bg);color:var(--green)}
.qt0 b{display:block;font-size:18px;color:var(--ink)}.qt0 span{font-size:13px;color:var(--mute)}.qt0 .chip{font-style:normal;font-size:13px;padding:3px 10px}
.ln0.last .qt0{transform:translate(-100%,-50%)}
.po0{position:absolute;top:76px;bottom:84px;border-left:3px dashed var(--green)}
.po0 span{position:absolute;bottom:-30px;left:-12px;display:flex;align-items:center;gap:6px;white-space:nowrap;font-size:14px;font-weight:700;color:var(--green)}
.ft0{display:flex;align-items:center;gap:8px;font-size:16px;font-weight:600;color:var(--red);background:var(--red-bg);border:1px solid var(--red-line);border-radius:12px;padding:10px 14px;width:fit-content}
""",
)

# ---------------------------------------------------------------- 1 win rate by turnaround
WR = [("Under 4 hours", 46), ("Same day", 38), ("Next day", 24), ("2–3 days", 13), ("4+ days", 6)]
bars = "".join(f'<div class="b1"><div class="bv1"><b class="mono">{v}%</b><div style="height:{v / 50 * 100:.0f}%"></div></div><span>{k}</span></div>' for k, v in WR)
P(
    "win-rate-by-turnaround",
    "Why quote speed matters more in fastener and MRO",
    "Turnaround time is an input into win rate",
    "When the part is commoditised and a line is waiting, the buyer acts on the first quote they can trust.",
    f"""
<div class="ch1 card">
  <div class="hd1"><span class="tag p">{icon("trophy", 15)} Quotes won, by time to quote</span><span class="lg1">Share of quotes that became orders</span></div>
  <div class="bs1">{bars}</div>
</div>
<div class="sd1">
  <div class="cd1 card"><div class="ic rd">{icon("factory", 22)}</div><div><b>Line 3 is waiting</b><span>500 M10 bolts needed for Friday's shutdown</span></div></div>
  <div class="cd1 card"><div class="ic sl">{icon("copy", 22)}</div><div><b>Same part, three suppliers</b><span>Grade, finish and size are standard everywhere</span></div></div>
  <div class="cd1 card"><div class="ic g">{icon("zap", 22)}</div><div><b>First credible quote</b><span>Price and stock the buyer can act on today</span></div></div>
</div>
""",
    css=SHARED + """
.ch1{position:absolute;left:0;top:0;bottom:0;width:900px;padding:20px 24px;display:flex;flex-direction:column;gap:12px}
.hd1{display:flex;justify-content:space-between;align-items:center}.lg1{font-size:14px;color:var(--mute)}
.bs1{flex:1;display:flex;gap:26px;align-items:stretch;border-bottom:2px solid var(--line);padding:0 10px}
.b1{flex:1;display:flex;flex-direction:column;gap:10px}.bv1{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:8px}
.bv1 div{width:100%;border-radius:12px 12px 0 0;background:var(--p600)}.bv1 b{font-size:24px;color:var(--ink)}
.b1:nth-child(n+3) .bv1 div{background:var(--p300)}
.b1 span{text-align:center;font-size:15px;font-weight:700;color:var(--mute);margin-bottom:-36px;height:26px}
.bs1{margin-bottom:34px}
.sd1{position:absolute;left:924px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.cd1{flex:1;display:flex;align-items:center;gap:16px;padding:0 20px}
.cd1 b{display:block;font-size:19px;color:var(--ink);margin-bottom:4px}.cd1 span{font-size:15px;color:var(--mute);line-height:1.35}
""",
    foot="Illustrative win rates",
)

# ---------------------------------------------------------------- 2 start and stop the clock
MARKS = [("09:12", "Request received", "mail", "start"), ("11:30", "Rep opens it", "mail-open", ""), ("12:50", "Draft done", "file-pen", ""),
         ("15:55", "Approved", "user-check", ""), ("16:52", "Quote delivered", "send", "stop")]


def mins(t):
    h, m = map(int, t.split(":"))
    return h * 60 + m


T0 = mins("09:12")
W2 = 1300
mk = ""
for t, lab, ic, kind in MARKS:
    x = (mins(t) - T0) / TOTAL * W2
    mk += f'<div class="mk2 {kind}" style="left:{x:.0f}px"><i>{icon(ic, 18)}</i><b class="mono">{t}</b><span>{lab}</span></div>'
x_open, x_draft = (mins("11:30") - T0) / TOTAL * W2, (mins("12:50") - T0) / TOTAL * W2
P(
    "start-and-stop-the-clock",
    "How to actually measure quote turnaround time",
    "Start the clock at the request. Stop it at the buyer.",
    "The rep remembers 80 minutes of work. The buyer waited 7 hours 40 minutes.",
    f"""
<div class="tk2 card">
  <div class="ax2">{mk}</div>
  <div class="rl2">
    <div class="row2"><span class="lb2 rd">{icon("eye-off", 15)} What gets felt</span><div class="tr2"><div class="sg2 felt" style="left:{x_open:.0f}px;width:{x_draft - x_open:.0f}px"><b class="mono">1h 20m</b></div></div></div>
    <div class="row2"><span class="lb2 g">{icon("timer", 15)} What the buyer waits</span><div class="tr2"><div class="sg2 real" style="left:0;width:{W2:.0f}px"><b class="mono">{hm(TOTAL)}</b></div></div></div>
  </div>
  <div class="ch2"><em class="chip g">{icon("play", 13)} Start: request received by email, phone or web form</em><em class="chip rd">{icon("x", 13)} Not when a rep opens it</em><em class="chip rd">{icon("x", 13)} Not when the draft is done</em><em class="chip g">{icon("square", 13)} Stop: quote in the buyer's hands</em></div>
</div>
""",
    css=SHARED + """
.tk2{position:absolute;inset:0;padding:22px 40px 22px 40px;display:flex;flex-direction:column;gap:22px}
.ax2{position:relative;height:150px;margin:0 20px;border-bottom:3px solid var(--line)}
.mk2{position:absolute;bottom:-11px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:4px;width:120px;text-align:center}
.mk2 i{order:-1;width:38px;height:38px;border-radius:11px;background:#eef0f5;color:#4b5470;display:flex;align-items:center;justify-content:center}
.mk2 b{font-size:18px;color:var(--ink)}.mk2 span{font-size:14px;color:var(--mute);margin-bottom:6px}
.mk2::after{content:"";width:16px;height:16px;border-radius:50%;background:#c3c8d6;border:3px solid #fff}
.mk2.start i,.mk2.stop i{background:var(--green-bg);color:var(--green)}.mk2.start::after,.mk2.stop::after{background:var(--green)}
.mk2.start{transform:translateX(-22%)}.mk2.stop{transform:translateX(-62%)}
.rl2{display:flex;flex-direction:column;gap:14px;flex:1;justify-content:center}
.row2{display:flex;flex-direction:column;gap:8px}
.lb2{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:700}.lb2.rd{color:var(--red)}.lb2.g{color:var(--green)}
.tr2{position:relative;height:44px;margin:0 20px;background:#f6f7fa;border-radius:10px}
.sg2{position:absolute;top:0;bottom:0;border-radius:10px;display:flex;align-items:center;justify-content:center}.sg2 b{font-size:18px}
.sg2.felt{background:var(--red-bg);border:2px dashed var(--red-line)}.sg2.felt b{color:var(--red)}
.sg2.real{background:var(--green)}.sg2.real b{color:#fff}
.ch2{display:flex;gap:10px;flex-wrap:wrap}.ch2 .chip{font-style:normal;font-size:14px;padding:5px 12px}
""",
    foot="Illustrative quote",
)

# ---------------------------------------------------------------- 3 distribution, not average
HIST = [("0–2h", 9), ("2–4h", 8), ("4–8h", 7), ("8–24h", 6), ("1–2d", 5), ("2–3d", 3), ("3d+", 2)]
MID = [1, 3, 6, 16, 36, 60, 90]
N = sum(c for _, c in HIST)
assert N == 40
MEAN = sum(m * c for m, (_, c) in zip(MID, HIST)) / N
OVER = sum(c for k, c in HIST[4:])
hb = ""
for i, (k, c) in enumerate(HIST):
    dots = "".join('<i></i>' for _ in range(c))
    hb += f'<div class="hc3 {"ov" if i >= 4 else ""}"><b class="mono">{c}</b><div class="dt3">{dots}</div><span>{k}</span></div>'
P(
    "distribution-not-average",
    "Track each quote, not a vague average",
    "An average can look fine while a quarter of buyers wait",
    "Forty quotes from one month. The mean says under a day. The tail says otherwise.",
    f"""
<div class="hs3 card">
  <div class="hd3"><span class="tag p">{icon("chart-column", 15)} 40 quotes · time to deliver</span><span class="tg3">{icon("flag", 14)} Target: within 24 hours</span></div>
  <div class="gr3">{hb}<div class="tl3"></div></div>
</div>
<div class="st3">
  <div class="sc3 card x"><span>Average</span><b class="mono">{MEAN:.1f}h</b><em>“Under a day, we're fine”</em></div>
  <div class="sc3 card"><span>Median</span><b class="mono">5h</b><em>Half of quotes are out within 5 hours</em></div>
  <div class="sc3 card rd"><span>Over the 24-hour target</span><b class="mono">{OVER} of {N}</b><em>{OVER / N:.0%} of buyers waited more than a day</em></div>
</div>
""",
    css=SHARED + """
.hs3{position:absolute;left:0;top:0;bottom:0;width:930px;padding:20px 24px;display:flex;flex-direction:column;gap:14px}
.hd3{display:flex;justify-content:space-between;align-items:center}.tg3{display:flex;align-items:center;gap:6px;font-size:14px;font-weight:700;color:var(--red)}
.gr3{position:relative;flex:1;display:flex;gap:14px;align-items:stretch}
.hc3{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:8px}
.hc3 b{font-size:18px;color:var(--ink)}.hc3 span{font-size:15px;font-weight:700;color:var(--mute);padding-top:8px;border-top:2px solid var(--line);width:100%;text-align:center}
.dt3{display:flex;flex-direction:column-reverse;gap:6px;align-items:center}
.dt3 i{width:44px;height:30px;border-radius:8px;background:var(--p300)}.hc3.ov .dt3 i{background:var(--red);opacity:.85}
.tl3{position:absolute;left:calc(4 * (100% - 84px) / 7 + 4 * 14px - 7px);top:0;bottom:38px;border-left:3px dashed var(--red)}
.st3{position:absolute;left:954px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.sc3{flex:1;display:flex;flex-direction:column;justify-content:center;gap:4px;padding:0 22px;border-left:5px solid var(--p600)}
.sc3 span{font-size:15px;font-weight:700;color:var(--mute)}.sc3 b{font-size:34px;color:var(--ink)}.sc3 em{font-style:normal;font-size:14px;color:var(--mute)}
.sc3.x{border-left-color:#c3c8d6}.sc3.x b{color:var(--faint);text-decoration:line-through;text-decoration-thickness:3px}
.sc3.rd{border-left-color:var(--red)}.sc3.rd b{color:var(--red)}
""",
    foot="Illustrative month of quotes",
)

# ---------------------------------------------------------------- 4 segment by complexity, set your own benchmark
SEG = [
    ("Simple", "Single SKU, standard catalogue, repeat customer", "layers", 8, "Same day · 8h", 3, 12),
    ("Standard multi-line", "Several catalogue lines, known customer", "list", 24, "Within 24h", 9, 20),
    ("Complex or custom", "Custom specs or a first-time customer", "puzzle", 72, "Within 72h", 50, 30),
]
SCALE = 80
rows = ""
for nm, ds, ic, tgt, tl, med, miss in SEG:
    rows += f'''<div class="sr4"><div class="ic sl">{icon(ic, 22)}</div><div class="sn4"><b>{nm}</b><span>{ds}</span><em class="chip g">{icon("target", 13)} {tl}</em></div>
<div class="tk4"><div class="ok4" style="width:{tgt / SCALE * 100:.1f}%"></div><div class="md4" style="left:{med / SCALE * 100:.1f}%"><b class="mono">{med}h</b></div></div>
<div class="ms4"><b class="mono">{miss}%</b><span>miss target</span></div></div>'''
P(
    "benchmark-by-complexity",
    "What a reasonable benchmark looks like",
    "Set your own targets, one per kind of quote",
    "No universal standard exists. Start with same day for simple quotes and a defined, longer window for complex ones.",
    f"""
<div class="sg4 card">
  <div class="hd4"><span class="tag p">{icon("target", 15)} Internal benchmark · median time to quote</span><span class="lg4"><i class="a"></i>Target window <i class="b"></i>Median this month</span></div>
  <div class="sc4"><span></span><div class="ax4">{"".join(f'<em style="left:{h / SCALE * 100:.1f}%">{h}h</em>' for h in [0, 8, 24, 48, 72])}</div><span></span></div>
  {rows}
</div>
""",
    css=SHARED + """
.sg4{position:absolute;inset:0;padding:20px 24px;display:flex;flex-direction:column;gap:10px}
.hd4{display:flex;justify-content:space-between;align-items:center}
.lg4{display:flex;align-items:center;gap:8px;font-size:14px;color:var(--mute)}.lg4 i{width:14px;height:14px;border-radius:4px;margin-left:10px}.lg4 i.a{background:var(--green-bg);border:1px solid var(--green-line)}.lg4 i.b{background:var(--p600);border-radius:50%}
.sc4,.sr4{display:grid;grid-template-columns:50px 330px 1fr 140px;gap:18px;align-items:center}
.sc4{grid-template-columns:398px 1fr 140px}
.ax4{position:relative;height:20px}.ax4 em{position:absolute;transform:translateX(-50%);font-style:normal;font-size:13px;font-weight:700;color:var(--faint)}
.sr4{flex:1;border-top:1px solid var(--line)}
.sn4 b{display:block;font-size:19px;color:var(--ink)}.sn4 span{display:block;font-size:14px;color:var(--mute);margin-bottom:6px}.sn4 .chip{font-style:normal;font-size:13px;padding:2px 10px}
.tk4{position:relative;height:46px;background:#f6f7fa;border-radius:10px}
.ok4{position:absolute;left:0;top:0;bottom:0;background:var(--green-bg);border:1px solid var(--green-line);border-radius:10px;display:flex;align-items:center;padding-left:12px}
.ok4 span{font-size:14px;font-weight:700;color:var(--green);white-space:nowrap}
.md4{position:absolute;top:50%;width:20px;height:20px;margin:-10px 0 0 -10px;border-radius:50%;background:var(--p600);border:3px solid #fff;box-shadow:0 2px 6px rgba(27,19,64,.25)}
.md4 b{position:absolute;top:-30px;left:50%;transform:translateX(-50%);font-size:15px;color:var(--p700);white-space:nowrap}
.ms4{text-align:right}.ms4 b{display:block;font-size:24px;color:var(--red)}.ms4 span{font-size:13px;color:var(--mute)}
""",
    foot="Illustrative targets and results",
)

# ---------------------------------------------------------------- 5 where the time goes
segs = ""
for nm, m, kind, ic in STEPS:
    segs += f'<div class="sg5 {kind}" style="flex:{m}"><b class="mono">{hm(m)}</b></div>'
WHY = ["Shared inbox on a busy morning", "Cost, tier and volume worked out by hand", "Rang the Chennai warehouse to confirm", "A discount needed the sales manager", "Typed into a template, then emailed"]
cards = ""
for (nm, m, kind, ic), why in zip(STEPS, WHY):
    cards += f'<div class="cd5 card {kind}"><div class="ic {"a" if kind == "w" else "sl"}">{icon(ic, 22)}</div><b>{nm}</b><span class="mono">{hm(m)}</span><small>{why}</small><em class="chip {"a" if kind == "w" else "sl"}">{"Waiting on a person" if kind == "w" else "Manual work"}</em></div>'
P(
    "where-the-time-goes",
    "Where the time actually goes",
    "No step looks broken. Together they take a working day.",
    f"The same quote, received 09:12 and delivered 16:52. Most of the {hm(TOTAL)} is waiting, not working.",
    f"""
<div class="tb5 card">
  <div class="hd5"><span class="tag p">{icon("timer", 15)} {QTY} × {PART}</span><span class="sm5"><em class="chip sl">Work {hm(WORK)}</em><em class="chip a">Waiting {hm(WAIT)}</em><b class="mono">{hm(TOTAL)}</b></span></div>
  <div class="br5">{segs}</div>
  <div class="ax5"><span class="mono">09:12</span><span class="mono">16:52</span></div>
</div>
<div class="cs5">{cards}</div>
""",
    css=SHARED + """
.tb5{position:absolute;left:0;right:0;top:0;height:196px;padding:20px 24px;display:flex;flex-direction:column;gap:12px;box-sizing:border-box}
.hd5{display:flex;justify-content:space-between;align-items:center}.sm5{display:flex;align-items:center;gap:10px}.sm5 .chip{font-style:normal;font-size:14px;padding:4px 12px}.sm5 b{font-size:26px;color:var(--ink);margin-left:6px}
.br5{display:flex;gap:4px;height:62px}
.sg5{display:flex;align-items:center;justify-content:center;border-radius:10px}.sg5 b{font-size:17px}
.sg5.k{background:#e6e8f0}.sg5.k b{color:#4b5470}
.sg5.w{background:repeating-linear-gradient(135deg,#fff3d6 0 10px,#ffe9b8 10px 20px);border:1px solid #f3dc9b}.sg5.w b{color:var(--amber)}
.ax5{display:flex;justify-content:space-between;font-size:14px;color:var(--faint)}
.cs5{position:absolute;left:0;right:0;top:216px;bottom:0;display:flex;gap:14px}
.cd5{flex:1;display:flex;flex-direction:column;gap:8px;padding:18px}
.cd5 b{font-size:17px;color:var(--ink);line-height:1.25;margin-top:6px}.cd5 span{font-size:26px;font-weight:600;color:var(--ink)}.cd5.w span{color:var(--amber)}
.cd5 small{font-size:14px;color:var(--mute);line-height:1.4}.cd5 .chip{font-style:normal;font-size:13px;padding:3px 10px;margin-top:auto}
""",
    foot="Illustrative quote",
)

# ---------------------------------------------------------------- 6 what moves the needle
FIX = [
    ("Waiting in the inbox", 138, 138, "inbox", "Not touched by these fixes", "sl"),
    ("Checking current pricing", 45, 1, "calculator", "Tier, volume and contract prices resolve automatically", "g"),
    ("Checking stock", 35, 0, "warehouse", "Live stock across every warehouse at the moment of quoting", "g"),
    ("Waiting for approval", 185, 0, "user-check", "Quotes within pricing rules need no sign-off; exceptions route automatically", "g"),
    ("Formatting and sending", 57, 2, "file-text", "The quote document builds itself from the same data", "g"),
]
AFTER = sum(f[2] for f in FIX)
assert sum(f[1] for f in FIX) == TOTAL
MX = 190
fr = ""
for nm, b, a, ic, how, c in FIX:
    fr += f'''<div class="fr6"><div class="ic {"sl" if c == "sl" else "g"}">{icon(ic, 20)}</div><div class="fn6"><b>{nm}</b><span>{how}</span></div>
<div class="bb6"><div class="bf6" style="width:{b / MX * 100:.1f}%"></div><div class="af6 {c}" style="width:{max(a / MX * 100, 0.8):.1f}%"></div></div>
<div class="vv6"><s class="mono">{hm(b)}</s><b class="mono {c}">{hm(a) if a else "0m"}</b></div></div>'''
P(
    "what-moves-the-needle",
    "What actually moves the needle",
    "Take the manual steps out, not the effort",
    "Nobody is asked to work faster. Pricing, stock, approvals and formatting stop needing a person.",
    f"""
<div class="fx6 card">
  <div class="hd6"><span class="tag p">{icon("gauge", 15)} Same quote, before and after</span><span class="tt6"><s class="mono">{hm(TOTAL)}</s>{icon("arrow-right", 18)}<b class="mono">{hm(AFTER)}</b></span></div>
  {fr}
</div>
""",
    css=SHARED + """
.fx6{position:absolute;inset:0;padding:18px 24px;display:flex;flex-direction:column;gap:4px}
.hd6{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px}
.tt6{display:flex;align-items:center;gap:10px;color:var(--faint)}.tt6 s{font-size:20px;color:var(--faint)}.tt6 b{font-size:28px;color:var(--green)}
.fr6{flex:1;display:grid;grid-template-columns:44px 560px 1fr 170px;gap:18px;align-items:center;border-top:1px solid var(--line)}
.fr6 .ic{width:44px;height:44px;border-radius:12px}
.fn6 b{display:block;font-size:18px;color:var(--ink)}.fn6 span{font-size:14px;color:var(--mute)}
.bb6{display:flex;flex-direction:column;gap:5px}
.bf6{height:12px;border-radius:6px;background:repeating-linear-gradient(135deg,#eceef4 0 6px,#dfe2ea 6px 12px)}
.af6{height:12px;border-radius:6px;background:var(--green)}.af6.sl{background:#9aa1b5}
.vv6{display:flex;justify-content:flex-end;align-items:baseline;gap:10px}.vv6 s{font-size:15px;color:var(--faint)}.vv6 b{font-size:20px}.vv6 b.g{color:var(--green)}.vv6 b.sl{color:#4b5470}
""",
    foot="Illustrative example",
)

# ---------------------------------------------------------------- 7 review regularly
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
MED = [7.7, 7.4, 7.6, 3.1, 2.4, 2.3, 2.8, 3.4, 4.2, 4.6, 2.5, 2.3]
CW, CH = 900, 420
lo, hi = 0, 9
x7 = lambda i: 50 + i * (CW - 90) / 11  # noqa: E731
y7 = lambda v: 20 + (hi - v) / (hi - lo) * (CH - 70)  # noqa: E731
g = f'<rect x="{x7(6) - 20:.0f}" y="20" width="{x7(9) - x7(6) + 40:.0f}" height="{CH - 70}" fill="#fff8eb"/>'
for v in [0, 2, 4, 6, 8]:
    g += f'<line x1="40" x2="{CW - 20}" y1="{y7(v):.0f}" y2="{y7(v):.0f}" stroke="#efedf8"/><text x="30" y="{y7(v) + 5:.0f}" text-anchor="end" font-size="13" fill="#9a97b5" {SVGF}>{v}h</text>'
g += f'<polyline points="{" ".join(f"{x7(i):.0f},{y7(v):.0f}" for i, v in enumerate(MED))}" fill="none" stroke="#8662f2" stroke-width="4" stroke-linejoin="round"/>'
for i, v in enumerate(MED):
    g += f'<circle cx="{x7(i):.0f}" cy="{y7(v):.0f}" r="6" fill="#8662f2" stroke="#fff" stroke-width="3"/><text x="{x7(i) + (10 if i in (3, 10) else 0):.0f}" y="{y7(v) - 14:.0f}" text-anchor="{"start" if i in (3, 10) else "middle"}" font-size="14" font-weight="600" fill="#3e3a63" {MONOF}>{v}</text>'
    g += f'<text x="{x7(i):.0f}" y="{CH - 22}" text-anchor="middle" font-size="14" font-weight="600" fill="#9a97b5" {SVGF}>{MONTHS[i]}</text>'
for i, lab, col in [(3, "Fixes go live", "#12a27e"), (10, "Review restarts", "#12a27e")]:
    g += f'<line x1="{x7(i) - 0:.0f}" x2="{x7(i):.0f}" y1="20" y2="{CH - 50}" stroke="{col}" stroke-width="2" stroke-dasharray="5 5"/>'
g += f'<text x="{(x7(6) + x7(9)) / 2:.0f}" y="{y7(8.2):.0f}" text-anchor="middle" font-size="14" font-weight="700" fill="#c27803" {SVGF}>Nobody looking · drifts back</text>'
P(
    "review-turnaround-regularly",
    "Measure and review it regularly",
    "Left alone, turnaround drifts back",
    "Median time to quote by month. The gains held while someone watched the number, and slipped when nobody did.",
    f"""
<div class="cv7 card">
  <div class="hd7"><span class="tag p">{icon("trending-up", 15)} Median time to quote</span><span class="mk7"><em class="chip g">{icon("rocket", 13)} Apr · fixes go live</em><em class="chip g">{icon("calendar-check", 13)} Nov · monthly review restarts</em></span></div>
  <svg width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}">{g}</svg>
</div>
<div class="rv7 card">
  <span class="tag sl">{icon("clipboard-check", 15)} Monthly review</span>
  <div class="it7"><i>{icon("timer", 18)}</i><div><b>Median by segment</b><span>Simple, multi-line, complex</span></div></div>
  <div class="it7"><i>{icon("flag", 18)}</i><div><b>Share over target</b><span>The tail, not the mean</span></div></div>
  <div class="it7"><i>{icon("hourglass", 18)}</i><div><b>Slowest step</b><span>Where quotes waited longest</span></div></div>
  <div class="it7"><i>{icon("user-check", 18)}</i><div><b>Approvals raised</b><span>Exceptions, or rules too tight?</span></div></div>
</div>
""",
    css=SHARED + """
.cv7{position:absolute;left:0;top:0;bottom:0;width:960px;padding:18px 24px;display:flex;flex-direction:column;gap:6px}
.hd7{display:flex;justify-content:space-between;align-items:center}.mk7{display:flex;gap:8px}.mk7 .chip{font-style:normal;font-size:13px;padding:3px 10px}
.cv7 svg{margin-top:auto}
.rv7{position:absolute;left:984px;right:0;top:0;bottom:0;padding:20px;display:flex;flex-direction:column;gap:12px}
.it7{flex:1;display:flex;align-items:center;gap:14px;border-top:1px solid var(--line)}
.it7 i{width:40px;height:40px;border-radius:11px;background:var(--p100);color:var(--p700);display:flex;align-items:center;justify-content:center;flex:none}
.it7 b{display:block;font-size:17px;color:var(--ink)}.it7 span{font-size:14px;color:var(--mute)}
""",
    foot="Illustrative trend",
)

# ---------------------------------------------------------------- 8 Nova Core
LINES = [(PART, QTY, 6.78, "Tier 2 · 1,000+ break"), ("M12 hex nut, zinc", QTY, 1.92, "Tier 2 · 1,000+ break"), ("M12 flat washer, zinc", QTY, 0.64, "Contract rate")]
lr = "".join(f'<div class="lr8"><div><b>{p}</b><span>{why}</span></div><span class="mono q8">{q}</span><b class="mono">{rs(pr)}</b></div>' for p, q, pr, why in LINES)
tot = sum(pr * 2000 for _, _, pr, _ in LINES)
P(
    "nova-core-quote-in-seconds",
    "How Nova Core helps",
    "A complete quote while the buyer is still deciding",
    "The AI Quote Engine resolves pricing, checks live stock and builds the quote. Only real exceptions wait for a person.",
    f"""
<div class="qw8 win">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · AI Quote Engine · RFQ from Kaveri Engineering</span></div>
  <div class="bd8">
    {lr}
    <div class="tt8"><span>Quote total · {QTY} sets</span><b class="mono">{rs(tot)}</b></div>
  </div>
</div>
<div class="ck8">
  <div class="cr8 card"><div class="ic g">{icon("calculator", 20)}</div><div><b>Pricing resolved</b><span>Tier, volume and contract, per line</span></div><em class="chip g">{icon("check", 13)}</em></div>
  <div class="cr8 card"><div class="ic g">{icon("warehouse", 20)}</div><div><b>Stock checked</b><span>Pune 4,200 · Chennai 1,800</span></div><em class="chip g">{icon("check", 13)}</em></div>
  <div class="cr8 card"><div class="ic g">{icon("shield-check", 20)}</div><div><b>Margin floor</b><span>Within rules, no approval needed</span></div><em class="chip g">{icon("check", 13)}</em></div>
  <div class="cr8 card dk"><div class="ic p">{icon("send", 20)}</div><div><b>Quote ready in seconds</b><span>Manual: 20–30 minutes per line item</span></div></div>
</div>
""",
    css=SHARED + """
.qw8{position:absolute;left:0;top:0;bottom:0;width:860px;display:flex;flex-direction:column}
.bd8{flex:1;padding:6px 24px 18px;display:flex;flex-direction:column}
.lr8{flex:1;display:grid;grid-template-columns:1fr 110px 120px;gap:14px;align-items:center;border-bottom:1px solid var(--line)}
.lr8 b{font-size:18px;color:var(--ink)}.lr8 div span{display:block;font-size:14px;color:var(--p700);font-weight:600;margin-top:2px}.lr8 > b{text-align:right;font-size:20px}
.q8{font-size:16px;color:var(--mute);text-align:right}
.tt8{display:flex;justify-content:space-between;align-items:center;padding-top:16px}.tt8 span{font-size:16px;color:var(--mute)}.tt8 b{font-size:30px;color:var(--ink)}
.ck8{position:absolute;left:884px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:12px}
.cr8{flex:1;display:flex;align-items:center;gap:14px;padding:0 18px}
.cr8 .ic{width:44px;height:44px;border-radius:12px}
.cr8 b{display:block;font-size:17px;color:var(--ink)}.cr8 span{font-size:14px;color:var(--mute)}.cr8 .chip{margin-left:auto;padding:6px}
.cr8.dk{background:var(--p50);border-color:var(--p200)}.cr8.dk b{color:var(--p700)}
""",
    foot="Illustrative example",
)
