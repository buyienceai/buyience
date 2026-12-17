import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# Third parties and the legacy platform in neutral slate; Buyience in purple. Amounts in ₹ lakh, illustrative.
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

STAY = [("Workaround dev time", 12), ("Integration upkeep", 9), ("Manual process labour", 10), ("Errors and rework", 4), ("Revenue lost to gaps", 20)]
MOVE = [("Subscription", 8), ("Implementation", 14), ("Data migration", 6), ("Integration rebuild", 7), ("Training", 3), ("Productivity dip", 8)]
STAY_T = sum(v for _, v in STAY)  # 55
MOVE_B = sum(v for _, v in MOVE)  # 46
CONT = 12  # ~25% contingency
MOVE_T = MOVE_B + CONT  # 58
assert (STAY_T, MOVE_T) == (55, 58)

# ---------------------------------------------------------------- 0 hero: a seesaw tipped by the yearly cost of working around the platform
def blocks(items, cx, top_y, fill, stroke, ink):
    out, y = "", top_y
    for n, w, ic in items:
        y -= 50
        out += (f'<rect x="{cx - w / 2}" y="{y}" width="{w}" height="44" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
                f'<text x="{cx}" y="{y + 28}" text-anchor="middle" class="bt" fill="{ink}">{n}</text>')
    return out


stay_b = [("Revenue lost to gaps", 420, ""), ("Workaround dev time", 390, ""), ("Manual process labour", 360, ""), ("Integration upkeep", 330, ""), ("Errors and rework", 300, "")]
move_b = [("Implementation", 320, ""), ("Data migration", 290, ""), ("Training and dip", 260, "")]
P(
    "stay-or-replace-seesaw",
    "When to replace a legacy B2B platform",
    "Not old. Is it in the way?",
    "Replace when the platform blocks revenue, or working around it costs more than moving.",
    f"""
<svg class="scale" width="1424" height="520" viewBox="0 0 1424 520">
  <ellipse cx="712" cy="508" rx="260" ry="10" fill="#e8e5f6"/>
  <path d="M712 404 L622 500 H802 Z" fill="#4b5470"/>
  <rect x="600" y="494" width="224" height="16" rx="8" fill="#9aa0b8"/>
  <g transform="rotate(-6 712 396)">
    <rect x="80" y="386" width="1264" height="20" rx="10" fill="#1b1340"/>
    <rect x="80" y="386" width="1264" height="6" rx="3" fill="#3e3a63"/>
    {blocks(stay_b, 330, 384, "#fff4f4", "#f3a3a5", "#e5484d")}
    {blocks(move_b, 1110, 384, "#f3f1fd", "#c9b8fa", "#6d5df6")}
  </g>
  <circle cx="712" cy="396" r="15" fill="#6d5df6" stroke="#fff" stroke-width="4"/>
</svg>
<div class="tg stay"><span class="tag rd">{icon("wrench", 15)} Working around it</span><small>paid every year</small></div>
<div class="tg move"><span class="tag p">{icon("refresh-cw", 15)} Replacing it</span><small>paid once, plus contingency</small></div>
<div class="q"><div class="ic p">{icon("scale", 22)}</div><div><b>The real test</b><small>Is it blocking revenue, or costing more to work around than to replace?</small></div></div>
""",
    css=SHARED + """
.scale{position:absolute;inset:0}
.scale .bt{font:600 17px Inter}
.tg{position:absolute;display:flex;flex-direction:column;gap:2px}
.tg small{font-size:15px;color:var(--mute)}
.stay{left:150px;bottom:0;align-items:center;width:360px}
.move{right:120px;top:400px;align-items:center;width:300px}
.q{position:absolute;left:50%;transform:translateX(-50%);top:0;display:flex;gap:14px;align-items:center;background:#fff;border:2px solid var(--p300);border-radius:16px;padding:14px 22px;width:720px;box-shadow:0 10px 24px rgba(109,93,246,.1)}
.q b{display:block;font-size:19px;color:var(--ink)}.q small{font-size:16px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 1 signals 1-2: quote-to-cash steps mostly outside the platform
steps = [
    ("mail", "Request", "Email inbox", False),
    ("sheet", "Price", "Rate spreadsheet", False),
    ("file-text", "Quote", "Word document", False),
    ("user-check", "Approve", "Email thread", False),
    ("shopping-cart", "Order", "Platform", True),
    ("receipt", "Invoice", "ERP", False),
]
P(
    "decisions-made-elsewhere",
    "Signals 1 and 2: workarounds and pricing",
    "The platform only records the outcome",
    "Map quote-to-cash. When most steps happen outside it, the workarounds are the process.",
    f"""
<div class="band out"><span class="tag rd">{icon("unplug", 15)} Outside the platform</span></div>
<div class="band in"><span class="tag n">{icon("server", 15)} Inside the platform</span></div>
<div class="flow">
  {"".join(f'<div class="st {"i" if ins else "o"}"><span class="sn mono">{k + 1}</span><div class="ic {"n" if ins else "rd"}">{icon(i, 22)}</div><b>{t}</b><small>{w}</small></div>' for k, (i, t, w, ins) in enumerate(steps))}
</div>
<div class="sum"><b class="mono">1 of 6</b><span>steps in the platform</span></div>
<div class="card pr">
  <div class="ph">{icon("sheet", 16)} rates_2026_v4.xlsx <span class="chip r">Signal 2: pricing outside</span></div>
  <div class="prow"><span>Tier B · M10 bolt</span><b class="mono">₹4.10</b><small>{icon("clock", 13)} rate from March</small></div>
  <div class="prow"><span>Contract · Acme Fab</span><b class="mono">₹3.85</b><small>{icon("pencil", 13)} typed by hand</small></div>
  <div class="prow"><span>Extra 6% discount</span><b class="mono">?</b><small>{icon("circle-help", 13)} nobody can trace it</small></div>
</div>
""",
    css=SHARED + """
.band{position:absolute;left:0;width:880px;border-radius:20px;padding:14px 20px}
.out{top:0;height:232px;background:var(--red-bg);border:1px dashed var(--red-line)}
.in{top:248px;height:150px;background:#f3f4f7;border:1px solid #dde1ea}
.flow{position:absolute;left:20px;top:52px;width:840px;display:grid;grid-template-columns:repeat(6,1fr);gap:12px}
.st{position:relative;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 12px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;height:162px}
.st.i{margin-top:222px;height:116px;gap:4px;border:2px solid #9aa0b8;padding:10px}
.st.i .ic{width:36px;height:36px}.st.i .sn{display:none}
.st b{font-size:17px;color:var(--ink)}.st small{font-size:13px;color:var(--mute)}
.st.o small{color:var(--red);font-weight:600}
.sn{position:absolute;top:8px;left:10px;font-size:13px;color:var(--faint)}
.sum{position:absolute;left:0;bottom:0;width:880px;height:104px;display:flex;align-items:center;gap:16px;padding:0 24px;background:#fff;border:1px solid var(--line);border-radius:20px}
.sum b{font-size:40px;color:var(--red)}.sum span{font-size:19px;color:var(--ink);font-weight:600}
.pr{position:absolute;right:0;top:0;bottom:0;width:520px;padding:20px 22px;display:flex;flex-direction:column;gap:12px;border:2px solid var(--red-line)}
.ph{display:flex;align-items:center;gap:8px;font-size:15px;font-family:var(--mono);color:#2f6b45;flex-wrap:wrap}.ph .chip{font-family:Inter;margin-top:8px}
.prow{flex:1;display:grid;grid-template-columns:1fr auto;grid-template-rows:auto auto;align-items:center;background:#fafbfd;border:1px solid var(--line);border-radius:14px;padding:12px 16px}
.prow span{font-size:17px;color:var(--ink);font-weight:600}.prow b{font-size:22px;color:var(--ink);grid-row:1/3;grid-column:2}
.prow small{display:flex;gap:6px;align-items:center;font-size:14px;color:var(--amber);font-weight:600}
.prow:last-child small{color:var(--red)}
""",
)

# ---------------------------------------------------------------- 2 signal 3: old vs unsupportable
checks = ["Vendor support and end-of-life", "Can you hire for the stack?", "Security patches still issued", "Connectors for your version"]
P(
    "old-vs-unsupportable",
    "Signal 3: unsupportable technology",
    "Age isn't the problem. Support is.",
    "A supported ten-year-old platform is fine. A three-year-old one you can't staff isn't.",
    f"""
<div class="card pf ok">
  <div class="top"><div class="ic n">{icon("server", 24)}</div><div><b>Platform A</b><small>live since 2016</small></div><span class="age mono">10 yrs</span></div>
  {"".join(f'<div class="ck g">{icon("circle-check", 20)}<span>{c}</span><b>{v}</b></div>' for c, v in zip(checks, ["supported", "3 devs on staff", "monthly", "available"]))}
  <div class="vd g">{icon("thumbs-up", 18)} Old, but doing its job. Keep it.</div>
</div>
<div class="vs">vs</div>
<div class="card pf bad">
  <div class="top"><div class="ic n">{icon("server", 24)}</div><div><b>Platform B</b><small>live since 2023</small></div><span class="age mono">3 yrs</span></div>
  {"".join(f'<div class="ck rd">{icon("circle-x", 20)}<span>{c}</span><b>{v}</b></div>' for c, v in zip(checks, ["end of life 2027", "1 developer knows it", "stopped", "ERP connector dropped"]))}
  <div class="vd rd">{icon("triangle-alert", 18)} New, but unsupportable. A real signal.</div>
</div>
""",
    css=SHARED + """
.pf{position:absolute;top:0;bottom:0;width:640px;padding:22px 26px;display:flex;flex-direction:column;gap:10px}
.ok{left:0}.bad{right:0;border:2px solid var(--red-line)}
.top{display:flex;gap:14px;align-items:center;margin-bottom:6px}
.top b{display:block;font-size:22px;color:var(--ink)}.top small{font-size:15px;color:var(--mute)}
.age{margin-left:auto;font-size:30px;font-weight:700;color:#4b5470;background:#eef0f5;border-radius:12px;padding:4px 14px}
.ck{flex:1;display:flex;align-items:center;gap:12px;border-radius:12px;padding:0 16px;font-size:17px;color:var(--ink)}
.ck b{margin-left:auto;font-size:15px}
.ck.g{background:var(--green-bg)}.ck.g svg,.ck.g b{color:var(--green)}
.ck.rd{background:var(--red-bg)}.ck.rd svg,.ck.rd b{color:var(--red)}
.vd{display:flex;gap:10px;align-items:center;font-size:17px;font-weight:700;border-radius:12px;padding:12px 16px;margin-top:4px}
.vd.g{color:var(--green);border:2px solid var(--green-line)}.vd.rd{color:#fff;background:var(--red)}
.vs{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:64px;height:64px;border-radius:50%;background:#fff;border:2px solid var(--line);display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:800;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 3 signal 4: integration cost crosses the platform cost
yrs = [("Y1", [1.4, 0.8, 0.6, 0.4]), ("Y2", [1.8, 1.2, 0.9, 0.7]), ("Y3", [2.2, 1.6, 1.3, 1.0]), ("Y4", [2.6, 2.1, 1.8, 1.4]), ("Y5", [3.0, 2.5, 2.2, 1.7])]
parts = [("ERP sync", "#6b7491"), ("Middleware", "#9aa0b8"), ("Connector dev time", "#c3c8d6"), ("Failed-sync firefighting", "#e5484d")]
H, MAXV, X0, BW, GAP = 410, 10.0, 90, 150, 70
Y = lambda v: 40 + H - v / MAXV * H  # noqa: E731
bars, labels = "", ""
for k, (yl, vs) in enumerate(yrs):
    x, acc = X0 + k * (BW + GAP), 0.0
    for v, (_, col) in zip(vs, parts):
        bars += f'<rect x="{x}" y="{Y(acc + v):.0f}" width="{BW}" height="{v / MAXV * H:.0f}" fill="{col}"/>'
        acc += v
    labels += f'<text x="{x + BW / 2}" y="{Y(acc) - 10:.0f}" text-anchor="middle" class="tv">₹{acc:.1f}L</text><text x="{x + BW / 2}" y="{40 + H + 30}" text-anchor="middle" class="tx">{yl}</text>'
grid = "".join(f'<line x1="70" x2="1160" y1="{Y(v):.0f}" y2="{Y(v):.0f}" stroke="#ece9f8"/><text x="58" y="{Y(v) + 5:.0f}" text-anchor="end" class="ty">₹{v}L</text>' for v in (0, 2, 4, 6, 8, 10))
P(
    "integration-cost-crossover",
    "Signal 4: integration cost exceeds platform cost",
    "The year the upkeep costs more than moving",
    "Track what keeping the platform connected costs. It creeps up until the economics flip.",
    f"""
<svg class="ch" width="1180" height="520" viewBox="0 0 1180 520">
  {grid}{bars}{labels}
  <line x1="70" x2="1160" y1="{Y(7.0):.0f}" y2="{Y(7.0):.0f}" stroke="#6d5df6" stroke-width="4" stroke-dasharray="12 8"/>
  <rect x="86" y="{Y(7.0) - 44:.0f}" width="380" height="32" rx="8" fill="#ebe7fd"/>
  <text x="276" y="{Y(7.0) - 22:.0f}" text-anchor="middle" class="pl">Modern platform, migration included: ₹7.0L/yr</text>
</svg>
<div class="leg">
  {"".join(f'<span><i style="background:{c}"></i>{n}</span>' for n, c in parts)}
  <div class="flip">{icon("trending-up", 22)}<div><b>Y4</b><small>upkeep passes the cost of a modern platform</small></div></div>
</div>
""",
    css=SHARED + """
.ch{position:absolute;left:0;top:0}
.ch .tv{font:700 17px 'JetBrains Mono';fill:#1b1340}.ch .tx{font:600 17px Inter;fill:#6b6890}.ch .ty{font:500 14px Inter;fill:#9a97b5}
.ch .pl{font:700 15px Inter;fill:#6d5df6}
.leg{position:absolute;right:0;top:0;bottom:0;width:220px;display:flex;flex-direction:column;gap:14px;justify-content:center;font-size:15px;color:var(--body)}
.leg span{display:flex;gap:10px;align-items:center}.leg i{width:16px;height:16px;border-radius:4px;flex:none}
.flip{margin-top:18px;display:flex;gap:12px;align-items:flex-start;background:var(--red-bg);border:2px solid var(--red-line);border-radius:14px;padding:14px;color:var(--red)}
.flip b{display:block;font-size:24px}.flip small{font-size:14px;color:var(--body)}
""",
    foot="Illustrative example: annual cost in ₹ lakh",
)

# ---------------------------------------------------------------- 4 signal 5: buyer requests you structurally can't meet
reqs = [
    ("Self-service ordering", 14, "custom build"),
    ("Visible account pricing", 12, "custom build"),
    ("Real-time stock", 11, "custom build"),
    ("Order history", 9, "partial"),
    ("Reorder lists", 7, "custom build"),
]
P(
    "buyer-requests-pattern",
    "Signal 5: buyer expectations",
    "Not one request. A pattern.",
    "Expectations buyers now assume, that your platform can't meet without custom development.",
    f"""
<div class="win log">
  <div class="wb"><i></i><i></i><i></i><span>Account requests · last 12 months</span></div>
  <div class="lh"><span>Request</span><span>Asked</span><span>Your platform</span><span>Competitors</span></div>
  {"".join(f'<div class="lr"><b>{n}</b><span class="bar"><i style="width:{c * 15}px"></i><em class="mono">{c}</em></span><span class="chip {"r" if s == "custom build" else "a"}">{s}</span><span class="cp">{icon("check", 16)}{icon("check", 16)}{icon("check", 16) if c > 8 else icon("minus", 16)}</span></div>' for n, c, s in reqs)}
</div>
<div class="side">
  <div class="card lost"><div class="ic rd">{icon("user-x", 24)}</div><b class="mono">3</b><span>accounts lost this year</span><small>exit reason traced to platform capability, not price or service</small>
    {"".join(f'<div class="la"><span>{a}</span><em>{w}</em></div>' for a, w in [("Account 1", "no self-service ordering"), ("Account 2", "no live stock"), ("Account 3", "pricing not visible")])}</div>
  <div class="card dat"><div class="ic a">{icon("clipboard-list", 22)}</div><span>That's data, not a feature request</span></div>
</div>
""",
    css=SHARED + """
.log{position:absolute;left:0;top:0;bottom:0;width:960px}
.lh,.lr{display:grid;grid-template-columns:260px 1fr 160px 120px;align-items:center;gap:14px;padding:0 22px}
.lh{height:40px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--faint);border-bottom:1px solid var(--line)}
.lr{height:86px;border-bottom:1px solid #f0eff7}
.lr b{font-size:18px;color:var(--ink)}
.bar{display:flex;align-items:center;gap:10px}.bar i{height:22px;border-radius:6px;background:var(--p400);display:block}.bar em{font-style:normal;font-weight:700;color:var(--p700);font-size:17px}
.lr .chip{font-size:14px}
.cp{display:flex;gap:4px;color:#4b5470}
.side{position:absolute;right:0;top:0;bottom:0;width:440px;display:flex;flex-direction:column;gap:18px}
.lost{flex:1;padding:24px;display:flex;flex-direction:column;gap:8px;border:2px solid var(--red-line)}
.lost b{font-size:60px;line-height:1;color:var(--red);margin-top:8px}.lost span{font-size:20px;font-weight:700;color:var(--ink)}.lost small{font-size:16px;color:var(--mute)}
.la{display:flex;justify-content:space-between;font-size:15px;background:var(--red-bg);border-radius:10px;padding:8px 12px}.la:first-of-type{margin-top:auto}.la span{color:var(--ink);font-weight:600}.la em{font-style:normal;color:var(--red)}
.dat{height:96px;display:flex;gap:14px;align-items:center;padding:0 22px;font-size:18px;font-weight:700;color:var(--ink)}
""",
)

# ---------------------------------------------------------------- 5 signal 6: vendor roadmap diverges from yours
rel = [("Q1", "Enterprise SSO"), ("Q2", "D2C checkout"), ("Q3", "Marketplace apps"), ("Q4", "Enterprise analytics"), ("Q5", "Subscriptions")]
P(
    "vendor-roadmap-diverged",
    "Signal 6: the vendor's direction",
    "Their roadmap no longer includes you",
    "When releases serve another segment and your features go into maintenance, the future isn't yours.",
    f"""
<svg class="road" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M0 270 H600" stroke="#c3c8d6" stroke-width="44" fill="none"/>
  <path d="M600 270 C820 270 900 180 1424 175" stroke="#c3c8d6" stroke-width="40" fill="none"/>
  <path d="M600 270 C820 270 900 400 1424 410" stroke="#ddd5fc" stroke-width="40" fill="none"/>
  <path d="M0 270 H600" stroke="#fff" stroke-width="3" stroke-dasharray="18 14" fill="none"/>
  <path d="M600 270 C820 270 900 180 1424 175" stroke="#fff" stroke-width="3" stroke-dasharray="18 14" fill="none"/>
  <path d="M600 270 C820 270 900 400 1424 410" stroke="#fff" stroke-width="3" stroke-dasharray="18 14" fill="none"/>
  <circle cx="120" cy="270" r="16" fill="#6d5df6" stroke="#fff" stroke-width="4"/>
</svg>
<div class="you">You are here</div>
<div class="lbl up"><span class="tag n">{icon("building-2", 15)} Vendor heads upmarket</span></div>
<div class="lbl dn"><span class="tag p">{icon("warehouse", 15)} Your business: mid-market distribution</span></div>
<div class="rel">
  {"".join(f'<div class="rc"><span class="mono">{q}</span><b>{t}</b><small>for you: {icon("minus", 13)} nothing</small></div>' for q, t in rel)}
</div>
<div class="card mm">
  <span class="tag a">{icon("wrench", 15)} Maintenance mode</span>
  {"".join(f'<div class="mi">{icon("pause-circle", 17)}<span>{t}</span></div>' for t in ["Customer-specific price lists", "Quote requests", "Bulk order upload"])}
</div>
""",
    css=SHARED + """
.road{position:absolute;inset:0}
.lbl{position:absolute;background:#fff;border:1px solid var(--line);border-radius:999px;padding:8px 16px}
.up{right:20px;top:214px}.dn{right:20px;bottom:30px}
.you{position:absolute;left:70px;top:206px;font-size:14px;font-weight:700;color:var(--p700)}
.rel{position:absolute;left:600px;right:0;top:0;display:flex;gap:10px;flex-direction:row;transform:rotate(-0deg)}
.rc{flex:1;background:#fff;border:1px solid #dde1ea;border-radius:14px;padding:10px 12px;display:flex;flex-direction:column;gap:2px;box-shadow:0 8px 20px rgba(27,19,64,.06)}
.rc span{font-size:13px;color:var(--faint)}.rc b{font-size:16px;color:var(--ink);line-height:1.25}.rc small{display:flex;gap:4px;align-items:center;font-size:13px;color:var(--red);margin-top:4px}
.mm{position:absolute;left:0;bottom:0;width:540px;padding:20px 22px;display:flex;flex-direction:column;gap:10px;border:2px solid #f3dc9b}
.mi{display:flex;gap:10px;align-items:center;font-size:17px;color:var(--ink);background:var(--amber-bg);border-radius:10px;padding:10px 14px}.mi svg{color:var(--amber)}
""",
)

# ---------------------------------------------------------------- 6 three false alarms
P(
    "three-false-alarms",
    "Triggers that look urgent but usually aren't",
    "Three alarms that rarely justify a replatform",
    "Visible, loud and common reasons, but weak ones on their own.",
    f"""
<div class="card fa">
  <div class="sir">{icon("siren", 30)}</div>
  <b>“It looks dated”</b>
  <div class="viz"><div class="cbar"><span>Redesign</span><i style="width:22%"></i></div><div class="cbar"><span>Replatform</span><i class="big" style="width:100%"></i></div></div>
  <small>Often fixable with a new front end, for a fraction of the cost</small>
</div>
<div class="card fa">
  <div class="sir">{icon("siren", 30)}</div>
  <b>“One person hates it”</b>
  <div class="viz ppl">{icon("user-round-x", 34, "#e5484d")}{"".join(icon("user-round", 34, "#9aa0b8") for _ in range(7))}</div>
  <small>Usually one workflow or frustration. Find it before migrating the business</small>
</div>
<div class="card fa">
  <div class="sir">{icon("siren", 30)}</div>
  <b>“A competitor replatformed”</b>
  <div class="viz cmp"><div class="cb">{icon("building", 20)} Competitor<em>their constraints</em></div><div class="ne">≠</div><div class="cb y">{icon("building-2", 20)} You<em>your constraints</em></div></div>
  <small>And you don't know whether their project went well</small>
</div>
<div class="stamp">usually not</div>
""",
    css=SHARED + """
.fa{position:absolute;top:0;bottom:0;width:452px;padding:24px 26px;display:flex;flex-direction:column;gap:14px}
.fa:nth-child(1){left:0}.fa:nth-child(2){left:486px}.fa:nth-child(3){right:0}
.sir{width:60px;height:60px;border-radius:16px;background:var(--amber-bg);color:var(--amber);display:flex;align-items:center;justify-content:center}
.fa b{font-size:24px;color:var(--ink)}
.fa small{font-size:16px;line-height:1.45;color:var(--mute);margin-top:auto}
.viz{flex:1;display:flex;flex-direction:column;justify-content:center;gap:14px;background:#fafbfd;border:1px solid var(--line);border-radius:14px;padding:16px}
.cbar span{display:block;font-size:14px;color:var(--mute);margin-bottom:4px}.cbar i{display:block;height:24px;border-radius:6px;background:var(--green)}.cbar i.big{background:var(--red)}
.ppl{flex-direction:row;flex-wrap:wrap;align-content:center;justify-content:center;gap:12px}
.cmp{flex-direction:row;align-items:center;justify-content:space-between}
.cb{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:16px;font-weight:700;color:#4b5470;background:#fff;border:1px solid #dde1ea;border-radius:12px;padding:14px 12px;width:150px}
.cb em{font-style:normal;font-size:13px;font-weight:500;color:var(--mute)}.cb.y{color:var(--p700);border-color:var(--p300)}
.ne{font-size:36px;font-weight:800;color:var(--red)}
.stamp{position:absolute;right:20px;top:-30px;transform:rotate(8deg);border:4px solid var(--red);color:var(--red);font-size:24px;font-weight:800;text-transform:uppercase;letter-spacing:.1em;padding:4px 16px;border-radius:10px;background:rgba(255,255,255,.85)}
""",
)

# ---------------------------------------------------------------- 7 cost of staying vs moving vs partial
SC = 16.5  # px per lakh
stay_c = ["#e5484d", "#f07e81", "#f3a3a5", "#f8c9ca"]
move_c = ["#6d5df6", "#8662f2", "#a07cf5", "#b39bf7", "#c9b8fa", "#ddd5fc"]
PART = [("Subscription", 4), ("Implementation", 6), ("Integration via API", 4), ("Training and dip", 3)]
PART_T = sum(v for _, v in PART) + 4  # + contingency


def stack(items, cols, hatch_last=False):
    out = ""
    for k, ((n, v), c) in enumerate(zip(items, cols)):
        cls = " h" if hatch_last and k == len(items) - 1 else ""
        lab = f"{n} {v}" if v * SC >= 190 else str(v)
        out += f'<div class="sg{cls}" style="width:{v * SC}px;background:{c}"><span>{lab}</span></div>'
    return out


def cap(items):
    return '<div class="cap">' + " · ".join(f"{n} {v}" for n, v in items) + "</div>"


P(
    "stay-vs-move-cost",
    "How to decide, concretely",
    "Price staying, moving, and moving part",
    "Annualise the cost of staying, add contingency to the move, and don't skip the partial option.",
    f"""
<div class="card rows">
  <div class="rw"><div class="rl"><b>Stay</b><small>per year</small></div><div class="stk">{stack(STAY[:4], stay_c)}<div class="sg h" style="width:{STAY[4][1] * SC}px"><span>Lost revenue 20</span></div></div><b class="tot mono rd">₹{STAY_T}L</b></div>{cap(STAY)}
  <div class="rw"><div class="rl"><b>Full replatform</b><small>year one</small></div><div class="stk">{stack(MOVE, move_c)}<div class="sg ct" style="width:{CONT * SC}px"><span>Contingency {CONT}</span></div></div><b class="tot mono p">₹{MOVE_T}L</b></div>{cap(MOVE + [("contingency", CONT)])}
  <div class="rw"><div class="rl"><b>Partial move</b><small>pricing and quoting layer</small></div><div class="stk">{stack(PART, move_c[1:])}<div class="sg ct" style="width:{4 * SC}px"><span>4</span></div></div><b class="tot mono g">₹{PART_T}L</b></div>{cap(PART + [("contingency", 4)])}
</div>
<div class="notes">
  <div class="nt">{icon("triangle-alert", 18)}<span>Lost revenue is the uncomfortable estimate, and usually the largest</span></div>
  <div class="nt">{icon("calendar-range", 18)}<span>Plan the move in a seasonal trough, never before a peak</span></div>
  <div class="nt">{icon("git-branch", 18)}<span>Partial moves are often skipped because sales processes sell full replacement</span></div>
</div>
""",
    css=SHARED + """
.rows{position:absolute;left:0;right:0;top:0;height:376px;padding:18px 26px;display:flex;flex-direction:column;justify-content:space-between}
.cap{margin:-8px 0 0 218px;font-size:13px;color:var(--mute)}
.rw{display:flex;align-items:center;gap:18px}
.rl{width:200px;flex:none}.rl b{display:block;font-size:20px;color:var(--ink)}.rl small{font-size:14px;color:var(--mute)}
.stk{display:flex;height:62px;border-radius:10px;overflow:hidden;gap:2px}
.sg{height:100%;display:flex;align-items:flex-end;padding:0 0 6px 8px;font-size:13px;font-weight:600;color:#fff;overflow:hidden;white-space:nowrap}
.sg span{writing-mode:horizontal-tb}
.sg.h{background:repeating-linear-gradient(135deg,#e5484d 0 9px,#f07e81 9px 18px)}
.sg.ct{background:repeating-linear-gradient(135deg,#ddd5fc 0 9px,#fff 9px 18px);color:var(--p700);border:1px dashed var(--p400)}
.rw:nth-child(1) .sg:nth-child(4){color:var(--red)}
.tot{margin-left:auto;font-size:30px;font-weight:700}.tot.rd{color:var(--red)}.tot.p{color:var(--p700)}.tot.g{color:var(--green)}
.notes{position:absolute;left:0;right:0;bottom:0;height:116px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.nt{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:0 20px;font-size:16px;color:var(--ink)}
.nt svg{color:var(--p700);flex:none}.nt:first-child svg{color:var(--red)}
""",
    foot="Illustrative example: ₹ lakh",
)

# ---------------------------------------------------------------- 8 the partial move: keep the storefront, replace the pricing layer
paths = [
    ("Keep the platform", "fix the look, add a tool", 1, 1, "n", "costs stay at ₹55L a year"),
    ("Replace pricing and quoting", "API layer beside the storefront", 2, 2, "p", "₹21L in year one"),
    ("Full replatform", "everything at once", 5, 5, "rd", "₹58L in year one"),
]
P(
    "replace-one-layer",
    "Cost of partial moves",
    "Replacement isn't all or nothing",
    "If the storefront is fine and quoting is the constraint, replace that layer and keep the rest.",
    f"""
<div class="arch">
  <div class="node keep"><span class="tag n">{icon("check", 14)} Keep</span><div class="ic n">{icon("store", 24)}</div><b>Existing storefront</b><small>catalogue, checkout, accounts</small></div>
  <div class="wire"><span class="mono">API</span></div>
  <div class="node new"><span class="tag p">{icon("refresh-cw", 14)} Replace</span><div class="ic p">{icon("calculator", 24)}</div><b>Pricing and quoting layer</b><small>tiers, volume breaks, contracts, margin floors</small></div>
  <div class="wire"><span class="mono">sync</span></div>
  <div class="node keep"><span class="tag n">{icon("check", 14)} Keep</span><div class="ic n">{icon("database", 24)}</div><b>ERP</b><small>stock, invoicing, ledgers</small></div>
</div>
<div class="paths">
  {"".join(f'<div class="card pa {c}"><b>{t}</b><small>{s}</small><div class="ct {c}">{cost}</div><div class="mt"><span>risk</span><div class="dots">{"".join(f"<i class={chr(34)}{"on" if k < r else ""}{chr(34)}></i>" for k in range(5))}</div></div><div class="mt"><span>time</span><div class="dots">{"".join(f"<i class={chr(34)}{"on" if k < tm else ""}{chr(34)}></i>" for k in range(5))}</div></div></div>' for t, s, r, tm, c, cost in paths)}
</div>
""",
    css=SHARED + """
.arch{position:absolute;left:0;right:0;top:0;height:200px;display:flex;align-items:center}
.node{position:relative;width:360px;height:190px;border-radius:20px;background:#fff;border:1px solid var(--line);padding:20px 22px;display:flex;flex-direction:column;gap:8px}
.node .tag{position:absolute;top:18px;right:20px}
.node b{font-size:21px;color:var(--ink);margin-top:6px}.node small{font-size:15px;color:var(--mute)}
.keep{background:#f6f7fa;border:1px solid #dde1ea}
.new{border:2px solid var(--p300);box-shadow:0 14px 34px rgba(109,93,246,.12);width:420px}
.wire{flex:1;height:4px;background:var(--p300);position:relative;display:flex;justify-content:center}
.wire span{position:absolute;top:-16px;background:var(--p100);color:var(--p700);font-size:13px;font-weight:700;border-radius:8px;padding:6px 10px}
.paths{position:absolute;left:0;right:0;bottom:0;height:270px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.pa{padding:20px 22px;display:flex;flex-direction:column;gap:8px}
.pa b{font-size:20px;color:var(--ink)}.pa small{font-size:15px;color:var(--mute);margin-bottom:auto}
.pa.p{border:2px solid var(--p300)}
.ct{font-family:var(--mono);font-size:24px;font-weight:700;margin:14px 0 18px}.ct.n{color:#4b5470}.ct.p{color:var(--p700)}.ct.rd{color:var(--red)}
.mt{display:flex;align-items:center;gap:14px;font-size:14px;color:var(--mute)}.mt span{width:40px}
.dots{display:flex;gap:6px}.dots i{width:34px;height:12px;border-radius:6px;background:#eef0f5}
.n .dots i.on{background:#9aa0b8}.p .dots i.on{background:var(--p500)}.rd .dots i.on{background:var(--red)}
""",
)

# ---------------------------------------------------------------- 9 before committing: an evaluation scorecard
MARKS = ["ynq", "qyn", "nyq", "yqn", "nyy"]
qs = [
    ("calculator", "Can it hold your pricing model?", "Run your real tiers, breaks and contracts at line level", "Test with real pricing"),
    ("database", "What happens to your data?", "Order history, accounts, negotiated rates, quote records", "Get the migration map"),
    ("clock", "What's the realistic timeline?", "Ask similar-sized references what overran", "Call 2 references"),
    ("plug", "What does integration involve?", "Which fields sync, which way, how often, on failure", "See the field list"),
    ("footprints", "Is there a smaller first step?", "If they only sell full replacement, notice it", "Ask for a phase 1"),
]
P(
    "before-you-commit",
    "What to check before committing",
    "Five questions before you sign",
    "Test with your own pricing and data, not the vendor's demo example.",
    f"""
<div class="win sc">
  <div class="wb"><i></i><i></i><i></i><span>Platform evaluation · vendor shortlist</span><span class="vh"><em>A</em><em>B</em><em>C</em></span></div>
  {"".join(f'<div class="qr"><div class="ic p">{icon(i, 22)}</div><div class="qt"><b>{t}</b><small>{s}</small></div><div class="vn">{"".join(f'<span class="v m{m}">{icon({"y": "circle-check", "n": "circle-x", "q": "circle-help"}[m], 22)}</span>' for m in mk)}</div><span class="act">{icon("square-check", 16)} {a}</span></div>' for (i, t, s, a), mk in zip(qs, MARKS))}
</div>
""",
    css=SHARED + """
.sc{position:absolute;inset:0;border:2px solid var(--p300)}
.qr{display:flex;align-items:center;gap:18px;height:92px;padding:0 26px;border-bottom:1px solid #f0eff7}
.qr:last-child{border-bottom:0}
.qt b{display:block;font-size:20px;color:var(--ink)}.qt small{font-size:16px;color:var(--mute)}
.vn{margin-left:auto;display:flex;gap:0;width:240px}.v{width:80px;display:flex;justify-content:center}.v.my{color:var(--green)}.v.mn{color:var(--red)}.v.mq{color:var(--amber)}
.vh{margin-left:auto !important;display:flex;width:240px;margin-right:236px}.vh em{width:80px;text-align:center;font-style:normal;font-weight:700;color:var(--ink)}
.act{width:220px;justify-content:center;margin-left:16px;display:flex;gap:8px;align-items:center;font-size:15px;font-weight:700;color:var(--p700);background:var(--p50);border:1px solid var(--p200);border-radius:10px;padding:9px 14px;white-space:nowrap}
""",
)
