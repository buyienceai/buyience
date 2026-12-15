import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# ---------------------------------------------------------------- 1 hero
steps = [
    ("scan-text", "Read and interpret", "Part numbers, units"),
    ("map-pin", "Match customer", "Which site is plant 2?"),
    ("tag", "Look up price", "Contract, tier, quote"),
    ("warehouse", "Check stock", "Every warehouse"),
    ("credit-card", "Check credit", "Limit and terms"),
    ("keyboard", "Key the order", "Line by line"),
    ("mail-check", "Confirm back", "Often with fixes"),
    ("wrench", "Fix what went wrong", "Picks, returns"),
]
nodes = "".join(
    f'<div class="nd{" on" if i == 5 else ""}"><div class="ci">{icon(ic, 30, "#fff" if i == 5 else "#6d5df6")}</div>'
    f'<div class="n">{i + 1}</div><div class="h">{a}</div><div class="m">{b}</div></div>'
    for i, (ic, a, b) in enumerate(steps)
)
P(
    "eight-steps",
    "Manual order entry",
    "Typing is one step out of eight",
    "Follow one emailed purchase order. Most of the time goes before and after the keyboard.",
    f"""
<div class="po">
  <div class="po-h"><span>PURCHASE ORDER</span><b class="mono">PO-4471</b></div>
  <div class="po-l"><i style="width:70%"></i><i style="width:45%"></i></div>
  <div class="po-t"><span>Cust. part no.</span><span>Qty</span></div>
  <div class="po-r"><i style="width:60%"></i><i style="width:20%"></i></div>
  <div class="po-r"><i style="width:52%"></i><i style="width:16%"></i></div>
  <div class="po-r"><i style="width:66%"></i><i style="width:22%"></i></div>
  <div class="po-note">deliver to plant 2!</div>
  <div class="po-pdf">PDF</div>
</div>
<div class="track">
  <div class="br br1"><span>Before anyone types · 5 steps</span></div>
  <div class="br br2"><span>Counted</span></div>
  <div class="br br3"><span>After · 2 steps</span></div>
  <div class="line"></div>
  <div class="nodes">{nodes}</div>
</div>""",
    foot="One emailed PDF purchase order, start to finish",
    css="""
.po{position:absolute;left:0;top:90px;width:250px;height:330px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:22px 20px;transform:rotate(-4deg);box-shadow:0 18px 40px rgba(27,19,64,.10)}
.po-h{display:flex;justify-content:space-between;font-size:12px;font-weight:700;letter-spacing:.12em;color:var(--mute)}.po-h b{color:var(--ink);letter-spacing:0;font-size:14px}
.po-l{margin:16px 0 18px;display:flex;flex-direction:column;gap:7px}.po-l i,.po-r i{display:block;height:8px;border-radius:4px;background:#ece9f8}
.po-t{display:flex;justify-content:space-between;font-size:12px;color:var(--faint);font-weight:600;border-bottom:1px solid var(--line);padding-bottom:6px;margin-bottom:10px}
.po-r{display:flex;justify-content:space-between;margin-bottom:12px}
.po-note{margin-top:18px;font:italic 600 17px/1.2 Inter;color:#c27803;transform:rotate(-3deg);background:#fff4d6;display:inline-block;padding:4px 8px;border-radius:6px}
.po-pdf{position:absolute;right:-14px;bottom:24px;background:#e5484d;color:#fff;font-weight:800;font-size:14px;padding:5px 10px;border-radius:8px;transform:rotate(4deg)}
.track{position:absolute;left:310px;right:0;top:80px;bottom:0}
.br{position:absolute;top:24px;height:46px;border:2px solid var(--p300);border-bottom:0;border-radius:12px 12px 0 0;display:flex;justify-content:center}
.br span{position:relative;top:-14px;background:var(--bg);padding:0 10px;font-size:16px;font-weight:700;color:var(--p600);height:24px}
.br1{left:0;width:calc(62.5% - 10px)}.br2{left:62.5%;width:12.5%;border-color:var(--p700)}.br2 span{color:var(--p700)}.br3{left:calc(75% + 10px);width:calc(25% - 10px)}
.line{position:absolute;left:4%;right:4%;top:134px;height:4px;border-radius:2px;background:linear-gradient(90deg,#ddd5fc,#8b5cf6 70%,#ddd5fc)}
.nodes{position:absolute;left:0;right:0;top:96px;display:grid;grid-template-columns:repeat(8,1fr)}
.nd{display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 4px}
.ci{width:80px;height:80px;border-radius:50%;background:#fff;border:3px solid var(--p300);display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px rgba(109,93,246,.12)}
.nd.on .ci{width:96px;height:96px;margin:-8px 0 -8px;background:linear-gradient(135deg,#a07cf5,#6d5df6);border-color:#6d5df6;box-shadow:0 12px 30px rgba(109,93,246,.35)}
.n{margin-top:16px;font-size:14px;font-weight:700;color:var(--p600);letter-spacing:.08em}
.nd .h{margin-top:4px;font-size:19px;line-height:1.2}.nd .m{margin-top:6px;font-size:15px;line-height:1.3}
.nd.on .h{color:var(--p700)}
""",
)

# ---------------------------------------------------------------- 2 ledger
rows = [
    ("Wages · customer service", "a", "£ ····"),
    ("Wages · inside sales", "a", "£ ····"),
    ("Return freight", "c", "£ ····"),
    ("Credit notes", "c", "£ ····"),
    ("Re-deliveries", "c", "£ ····"),
    ("Overtime", "b", "£ ····"),
]
lr = "".join(
    f'<div class="lr"><span class="dot d{t}"></span><span class="nm">{n}</span><span class="v mono">{v}</span></div>'
    for n, t, v in rows
)
reasons = [
    ("a", "users", "Spread across people", "Customer service keys it, sales prices it, the warehouse checks stock, accounts fixes the invoice."),
    ("b", "briefcase", "Looks like normal work", "Typing orders reads as the job, not as a cost of how the job is done."),
    ("c", "shuffle", "Coded as something else", "A wrong shipment lands in returns or freight. A customer nobody called isn’t coded at all."),
]
rc = "".join(
    f'<div class="rs"><div class="ri r{t}">{icon(ic, 26)}</div><div><div class="h">{h}</div><div class="m">{m}</div></div></div>'
    for t, ic, h, m in reasons
)
P(
    "why-it-stays-hidden",
    "Why the cost stays hidden",
    "It never shows up as a line in the budget",
    "The cost is real, but it is booked under other names.",
    f"""
<div class="wrap">
  <div class="card led">
    <div class="lh"><div class="h">Monthly cost report</div><span class="chip n">{icon("receipt", 16)} Finance view</span></div>
    {lr}
    <div class="lr miss"><span class="dot"></span><span class="nm">Manual order entry</span><span class="v mono">—</span><span class="tagm">Not a line anywhere</span></div>
  </div>
  <div class="rsn">{rc}</div>
</div>""",
    foot="Why manual order entry is underestimated",
    css="""
.wrap{display:grid;grid-template-columns:1.05fr 1fr;gap:48px;height:100%}
.led{padding:26px 30px;display:flex;flex-direction:column}.lh{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}.lh .h{font-size:24px}
.lr{display:grid;grid-template-columns:18px 1fr auto;align-items:center;gap:14px;padding:11px 0;border-bottom:1px solid var(--line);font-size:19px;color:var(--ink)}
.v{color:var(--mute)}.dot{width:12px;height:12px;border-radius:50%}.da{background:#8b5cf6}.db{background:#c847e9}.dc{background:#f59e0b}
.lr.miss{position:relative;margin-top:10px;border:2px dashed var(--red);border-radius:12px;padding:12px 14px;background:var(--red-bg);grid-template-columns:18px 1fr auto}
.lr.miss .nm{font-weight:700}.lr.miss .v{color:var(--red);font-weight:700;font-size:22px}
.tagm{position:absolute;right:14px;top:-15px;background:var(--red);color:#fff;font-size:13px;font-weight:700;padding:4px 10px;border-radius:999px}
.rsn{display:flex;flex-direction:column;justify-content:space-between;gap:18px}
.rs{display:flex;gap:18px;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px 22px;flex:1}
.ri{width:52px;height:52px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ra{background:#efe9fe;color:#8b5cf6}.rb{background:#fbe8fd;color:#c847e9}.rc{background:#fff4e0;color:#d98a04}
.rs .h{font-size:22px}.rs .m{font-size:17px;margin-top:4px;line-height:1.4}
""",
)

# ---------------------------------------------------------------- 3 iceberg
P(
    "six-cost-buckets",
    "The six cost buckets",
    "Most of the cost sits below the waterline",
    "Entry labour and errors are easy to see. The other four hold most of the cost.",
    f"""
<svg class="ice" width="1424" height="520" viewBox="0 0 1424 520">
  <defs>
    <linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ebe7fd"/><stop offset="1" stop-color="#d5cafb"/></linearGradient>
    <linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a07cf5"/><stop offset="1" stop-color="#6d5df6"/></linearGradient>
  </defs>
  <rect x="0" y="150" width="1424" height="370" rx="0" fill="url(#w)"/>
  <path d="M0 150 Q 60 140 120 150 T 240 150 T 360 150 T 480 150 T 600 150 T 720 150 T 840 150 T 960 150 T 1080 150 T 1200 150 T 1320 150 T 1424 150" stroke="#b39bf7" stroke-width="3" fill="none"/>
  <path d="M600 150 L 655 40 L 700 70 L 745 10 L 820 150 Z" fill="#fff" stroke="#c9b8fa" stroke-width="3"/>
  <path d="M600 150 L 820 150 L 1010 300 L 960 470 L 760 515 L 520 480 L 410 330 Z" fill="url(#b)" opacity=".92"/>
</svg>
<div class="lab top l1"><span class="num">1</span><div><div class="h">Entry labour</div><div class="m">Steps 1–7, every order</div></div></div>
<div class="lab top l2"><span class="num">2</span><div><div class="h">Errors and rework</div><div class="m">Re-picks, freight, credit notes</div></div></div>
<div class="lab bot l3"><span class="num">3</span><div><div class="h">Delay</div><div class="m">Keyed tomorrow, paid later</div></div></div>
<div class="lab bot l4"><span class="num">4</span><div><div class="h">Capacity ceiling</div><div class="m">More orders, more people keying</div></div></div>
<div class="lab bot l5"><span class="num">5</span><div><div class="h">Key-person risk</div><div class="m">Two people know which address</div></div></div>
<div class="lab bot l6"><span class="num">6</span><div><div class="h">Lost selling time</div><div class="m">Keying instead of chasing quotes</div></div></div>
<div class="side s1">{icon("eye", 20)} Easy to see</div>
<div class="side s2">{icon("eye-off", 20)} Hidden</div>
""",
    foot="Cost of manual order entry",
    css="""
.ice{position:absolute;inset:0}
.lab{position:absolute;display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 18px;box-shadow:0 8px 22px rgba(27,19,64,.08);width:330px}
.lab .h{font-size:21px}.lab .m{font-size:16px}
.l1{left:150px;top:20px}.l2{left:910px;top:20px}
.bot{background:rgba(255,255,255,.95)}
.l3{left:40px;top:210px}.l4{left:40px;top:350px}.l5{left:1054px;top:210px}.l6{left:1054px;top:350px}
.side{position:absolute;right:0;font-size:16px;font-weight:700;display:flex;gap:8px;align-items:center;letter-spacing:.06em;text-transform:uppercase}
.s1{top:100px;color:var(--p600)}.s2{bottom:12px;color:#fff;background:var(--p700);padding:6px 12px;border-radius:999px}
""",
)

# ---------------------------------------------------------------- 4 gauge
signs = [
    ("Afternoon orders ship a day late", True),
    ("“Catching up on orders” every week", True),
    ("Only a few people can enter some accounts", True),
    ("Credit notes for wrong items every month", False),
    ("Hiring someone mainly to key orders", False),
    ("Quotes unfollowed because reps are keying", False),
]
li = "".join(
    f'<div class="sg{" on" if on else ""}"><span class="bx">{icon("check", 20, "#fff", 3) if on else ""}</span>{t}</div>'
    for t, on in signs
)
import math  # noqa: E402

segs = []
for i in range(6):
    a0 = math.pi * (1 - i / 6) - 0.02
    a1 = math.pi * (1 - (i + 1) / 6) + 0.02
    r1, r2, cx, cy = 210, 150, 250, 240
    pts = [
        (cx + r1 * math.cos(a0), cy - r1 * math.sin(a0)),
        (cx + r1 * math.cos(a1), cy - r1 * math.sin(a1)),
        (cx + r2 * math.cos(a1), cy - r2 * math.sin(a1)),
        (cx + r2 * math.cos(a0), cy - r2 * math.sin(a0)),
    ]
    col = ["#d7f2e8", "#bfe9d9", "#c9b8fa", "#a07cf5", "#8662f2", "#6d5df6"][i]
    segs.append(
        f'<path d="M{pts[0][0]:.1f} {pts[0][1]:.1f} A{r1} {r1} 0 0 1 {pts[1][0]:.1f} {pts[1][1]:.1f} '
        f'L{pts[2][0]:.1f} {pts[2][1]:.1f} A{r2} {r2} 0 0 0 {pts[3][0]:.1f} {pts[3][1]:.1f} Z" fill="{col}"/>'
    )
na = math.pi * (1 - 3 / 6)
needle = f'<line x1="250" y1="240" x2="{250 + 175 * math.cos(na):.1f}" y2="{240 - 175 * math.sin(na):.1f}" stroke="#1b1340" stroke-width="7" stroke-linecap="round"/><circle cx="250" cy="240" r="16" fill="#1b1340"/>'
P(
    "signs-cost-is-too-high",
    "Signs it’s already too high",
    "You don’t need a calculation to spot it",
    "Tick what’s true this month. Three or more, and it’s time to measure.",
    f"""
<div class="two"><div class="list">{li}</div>
<div class="card gz">
  <svg width="500" height="270" viewBox="0 0 500 270">{"".join(segs)}{needle}</svg>
  <div class="gl"><span>0</span><span>6</span></div>
  <div class="read"><span class="big grad-text">3 of 6</span><span class="m">ticked</span></div>
  <div class="zone">{icon("chart-no-axes-column", 20)} Run the one-week tracking this month</div>
</div></div>""",
    foot="Self-check example",
    css="""
.two{display:grid;grid-template-columns:1fr 560px;gap:40px;height:100%}
.list{display:flex;flex-direction:column;gap:12px;justify-content:center}
.sg{display:flex;gap:16px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 18px;font-size:20px;color:var(--mute);font-weight:500}
.sg.on{color:var(--ink);border-color:var(--p300);background:#fdfcff}
.bx{width:32px;height:32px;border-radius:9px;border:2px solid var(--p300);display:flex;align-items:center;justify-content:center;flex:none}.sg.on .bx{background:var(--p700);border-color:var(--p700)}
.gz{display:flex;flex-direction:column;align-items:center;padding:24px 24px 26px}
.gl{width:420px;display:flex;justify-content:space-between;margin-top:-14px;font-size:16px;font-weight:700;color:var(--faint)}
.read{display:flex;align-items:baseline;gap:12px;margin-top:4px}.read .big{font-size:64px;font-weight:800;letter-spacing:-.03em}.read .m{font-size:22px}
.zone{margin-top:auto;display:flex;align-items:center;gap:10px;background:var(--p50);color:var(--p700);font-weight:700;font-size:19px;padding:12px 18px;border-radius:12px}
""",
)

# ---------------------------------------------------------------- 5 receipt + week bar
cells = "".join(
    f'<i class="{"e" if h < 30 else "r" if h < 36 else "f"}"></i>' for h in range(40)
)
P(
    "one-week-model",
    "Work out your own number",
    "One week of tracking gives you the figure",
    "Time a sample of orders, count the corrections, and add them up.",
    f"""
<div class="wrap">
  <div class="rc">
    <div class="rh"><span>{icon("receipt", 22)}</span><b>Order entry · one week</b></div>
    <div class="rl"><span>150 manual orders × 12 min</span><b class="mono">30.0 h</b></div>
    <div class="rl"><span>8 corrections × 45 min</span><b class="mono">6.0 h</b></div>
    <div class="rl dim"><span>Return freight, credit notes</span><b class="mono">+ £</b></div>
    <div class="rl dim"><span>Lost selling time</span><b class="mono">not timed</b></div>
    <div class="rt"><span>Total</span><b class="mono">36.0 h</b></div>
  </div>
  <div class="card wk">
    <div class="h">Against one 40-hour working week</div>
    <div class="bar">{cells}</div>
    <div class="lg"><span><i class="e"></i>Entry · 30 h</span><span><i class="r"></i>Rework · 6 h</span><span><i class="f"></i>Left · 4 h</span></div>
    <div class="fte"><span class="big grad-text">≈ 1 person</span><span class="m">full time, just keying and fixing orders</span></div>
  </div>
</div>""",
    foot="Illustration, not a benchmark",
    css="""
.wrap{display:grid;grid-template-columns:520px 1fr;gap:44px;height:100%;align-items:center}
.rc{background:#fff;border:1px solid var(--line);padding:28px 30px 44px;border-radius:16px 16px 0 0;position:relative;box-shadow:0 18px 40px rgba(27,19,64,.08);
  -webkit-mask:linear-gradient(#000 0 0) top/100% calc(100% - 14px) no-repeat,radial-gradient(circle at 12px 0,transparent 8px,#000 8.5px) bottom/24px 14px repeat-x}
.rh{display:flex;gap:12px;align-items:center;color:var(--p700);font-size:21px;padding-bottom:16px;border-bottom:2px dashed var(--line);margin-bottom:8px}.rh b{color:var(--ink)}
.rl{display:flex;justify-content:space-between;padding:13px 0;font-size:20px;color:var(--ink)}.rl b{font-weight:600}.rl.dim{color:var(--faint)}.rl.dim b{font-weight:500}
.rt{display:flex;justify-content:space-between;margin-top:10px;padding-top:16px;border-top:2px dashed var(--line);font-size:26px;font-weight:800;color:var(--ink)}.rt b{color:var(--p700)}
.wk{padding:32px 36px;display:flex;flex-direction:column;gap:22px;height:100%;justify-content:center}.wk .h{font-size:24px}
.bar{display:grid;grid-template-columns:repeat(40,1fr);gap:4px;height:84px}.bar i{border-radius:5px}
i.e{background:linear-gradient(180deg,#8b5cf6,#6d5df6)}i.r{background:#c847e9}i.f{background:#e8e5f6}
.lg{display:flex;gap:26px;font-size:18px;color:var(--mute);font-weight:600}.lg span{display:flex;gap:8px;align-items:center}.lg i{display:inline-block;width:16px;height:16px;border-radius:4px}
.fte{display:flex;align-items:baseline;gap:16px;margin-top:8px}.fte .big{font-size:64px;font-weight:800;letter-spacing:-.03em}.fte .m{font-size:21px}
""",
)

# ---------------------------------------------------------------- 6 staircase
st = [
    ("repeat", "Repeat orders", "Move to a buyer portal at agreed prices", 80),
    ("file-check", "Orders from quotes", "Accepted quote becomes the order", 160),
    ("layers", "Complex orders", "Structured requirements at intake", 245),
    ("mail", "Emailed PDF POs", "Faster entry, or test a PO reader", 330),
]
bars = "".join(
    f'<div class="sc"><div class="hd2"><div class="ic">{icon(ic, 26, "#fff" if i == 0 else "#6d5df6")}</div><div class="h">{a}</div><div class="m">{b}</div></div>'
    f'<div class="bw"><div class="b b{i}" style="height:{h}px">{"<span class=fl>Start here</span>" if i == 0 else ""}{"<span class=fl2>Last</span>" if i == 3 else ""}<span class="k">{i + 1}</span></div></div></div>'
    for i, (ic, a, b, h) in enumerate(st)
)
P(
    "what-to-automate-first",
    "What to automate first",
    "Start with the orders that are easiest to move",
    "Effort rises from left to right. Re-run the tracking after each step.",
    f'<div class="axis">Effort to move {icon("arrow-right", 22)}</div><div class="stairs">{bars}</div>',
    foot="Order sources, in the order to tackle them",
    css="""
.axis{position:absolute;left:0;top:10px;display:flex;align-items:center;gap:8px;font-size:17px;font-weight:700;color:var(--p600);letter-spacing:.06em;text-transform:uppercase}
.stairs{display:grid;grid-template-columns:repeat(4,1fr);gap:26px;height:100%}
.sc{display:flex;flex-direction:column;justify-content:flex-end;gap:16px}.hd2 .ic{width:50px;height:50px;border-radius:14px;background:var(--p100);display:flex;align-items:center;justify-content:center;margin-bottom:12px}
.sc:first-child .ic{background:var(--p700)}
.hd2 .h{font-size:24px}.hd2 .m{font-size:17px;margin-top:4px;min-height:48px}
.bw{display:flex;align-items:flex-end}.b{width:100%;border-radius:18px 18px 6px 6px;position:relative;display:flex;align-items:flex-end;padding:18px 20px}
.b0{background:linear-gradient(180deg,#ddd5fc,#c9b8fa)}.b1{background:linear-gradient(180deg,#c9b8fa,#b39bf7)}.b2{background:linear-gradient(180deg,#a07cf5,#8662f2)}.b3{background:linear-gradient(180deg,#7c5cf0,#6d5df6)}
.k{font-size:44px;font-weight:800;color:rgba(255,255,255,.9)}.b0 .k,.b1 .k{color:#6d5df6}
.fl,.fl2{position:absolute;top:-16px;left:18px;font-size:15px;font-weight:700;padding:5px 12px;border-radius:999px}.fl{background:var(--green);color:#fff;left:auto;right:18px}.fl2{background:#fff;color:var(--ink);border:1px solid var(--line)}
""",
)

# ---------------------------------------------------------------- 7 flow
P(
    "where-buyience-fits",
    "Where Buyience fits",
    "What stops being re-keyed, and what doesn’t",
    "Orders that start inside Buyience are never typed again.",
    f"""
<svg class="wires" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M380 70 C 470 70, 470 200, 560 220" stroke="#12a27e" stroke-width="4" fill="none"/>
  <path d="M380 210 C 460 210, 480 240, 560 250" stroke="#12a27e" stroke-width="4" fill="none"/>
  <path d="M380 400 C 430 400, 430 400, 470 400" stroke="#b9b5d3" stroke-width="3" stroke-dasharray="8 8" fill="none"/>
  <path d="M640 400 C 700 400, 700 320, 700 300" stroke="#b9b5d3" stroke-width="3" stroke-dasharray="8 8" fill="none"/>
  <path d="M900 250 C 980 250, 980 90, 1060 90" stroke="#8b5cf6" stroke-width="4" fill="none"/>
  <path d="M900 250 L 1060 250" stroke="#8b5cf6" stroke-width="4" fill="none"/>
  <path d="M900 250 C 980 250, 980 410, 1060 410" stroke="#8b5cf6" stroke-width="4" fill="none"/>
</svg>
<div class="in i1"><div class="ic g">{icon("store", 26)}</div><div><div class="h">Buyer portal order</div><div class="m">At the buyer’s own prices</div></div></div>
<div class="in i2"><div class="ic g">{icon("file-check", 26)}</div><div><div class="h">Accepted quote</div><div class="m">Converts to an order</div></div></div>
<div class="in i3 off"><div class="ic n">{icon("mail", 26)}</div><div><div class="h">Emailed PDF PO</div><div class="m">Not read automatically</div></div></div>
<div class="hand">{icon("keyboard", 20)} Typed in by hand</div>
<div class="core"><div class="lab">In Buyience</div><div class="h">One order</div><div class="chip w">{icon("check", 16)} No re-keying</div></div>
<div class="out o1"><div class="ic p">{icon("warehouse", 24)}</div><div class="h">Stock reserved</div><div class="m">Across warehouses</div></div>
<div class="out o2"><div class="ic p">{icon("calendar-clock", 24)}</div><div class="h">Terms applied</div><div class="m">Net 30/60/90 from the account</div></div>
<div class="out o3"><div class="ic p">{icon("package-check", 24)}</div><div class="h">Ready to fulfil</div><div class="m">No second entry</div></div>
""",
    foot="How Buyience handles order entry",
    css="""
.wires{position:absolute;inset:0}
.in{position:absolute;left:0;width:380px;display:flex;gap:16px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px 22px;box-shadow:0 8px 22px rgba(27,19,64,.06)}
.in .h{font-size:22px}.in .m{font-size:16px}.i1{top:25px}.i2{top:165px}.i3{top:355px}.in.off{background:#fbfaff;border-style:dashed}
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}.ic.g{background:var(--green-bg);color:var(--green)}.ic.n{background:#f0eef8;color:var(--mute)}.ic.p{background:var(--p100);color:var(--p700)}
.hand{position:absolute;left:470px;top:378px;display:flex;gap:8px;align-items:center;background:#fff;border:2px dashed #b9b5d3;border-radius:12px;padding:10px 14px;font-size:17px;font-weight:600;color:var(--mute)}
.core{position:absolute;left:560px;top:150px;width:340px;height:200px;border-radius:24px;background:linear-gradient(135deg,#8b5cf6,#6d5df6);box-shadow:0 20px 44px rgba(109,93,246,.35);color:#fff;display:flex;flex-direction:column;justify-content:center;padding:30px 34px;gap:10px}
.core .lab{font-size:15px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#ddd5fc}.core .h{font-size:40px;color:#fff}.chip.w{background:rgba(255,255,255,.2);color:#fff}
.out{position:absolute;left:1060px;right:0;display:grid;grid-template-columns:50px 1fr;grid-template-rows:auto auto;column-gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px}
.out .ic{grid-row:1/3}.out .h{font-size:20px}.out .m{font-size:15px}.o1{top:45px}.o2{top:205px}.o3{top:365px}
""",
)
print("built", D)
