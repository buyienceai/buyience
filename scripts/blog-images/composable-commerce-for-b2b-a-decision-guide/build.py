"""Infographics for 'Composable commerce for B2B: a decision guide'.

Hand-built scenes, one picture per idea (see CLAUDE.md "Blog guide images").
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)

BASE = """
.abs{position:absolute}
.lbl{font-size:15px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.bubble{position:absolute;background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px 16px;font-size:17px;color:var(--ink);box-shadow:0 10px 26px rgba(27,19,64,.08)}
.tag{position:absolute;font-size:16px;font-weight:600;color:var(--ink);display:flex;gap:8px;align-items:center}
"""


def P(name, eyebrow, title, sub, stage, foot="Illustrative example", css=""):
    page(D, name, eyebrow, title, sub, stage, foot, BASE + css)


def person(x, y, shirt="#6d5df6", skin="#f2c9a5", hair="#2c2350", s=1.0, paper=False, flip=False):
    """Simple standing figure; (x, y) is the feet midpoint."""
    f = -1 if flip else 1
    p = (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
         f'<path d="M-14 0 L-10 -58 M14 0 L10 -58" stroke="#3b3466" stroke-width="10" stroke-linecap="round"/>'
         f'<rect x="-22" y="-120" width="44" height="66" rx="18" fill="{shirt}"/>'
         f'<circle cx="0" cy="-142" r="20" fill="{skin}"/>'
         f'<path d="M-20 -146 Q-18 -166 0 -164 Q18 -166 20 -146 Q10 -156 -20 -146Z" fill="{hair}"/>')
    if paper:
        p += ('<path d="M18 -108 L40 -84" stroke="' + shirt + '" stroke-width="11" stroke-linecap="round"/>'
              '<rect x="32" y="-112" width="34" height="44" rx="3" fill="#fff" stroke="#c9c4e4" stroke-width="2" transform="rotate(-8 49 -90)"/>'
              '<path d="M38 -100h20M38 -92h22M38 -84h14" stroke="#c9c4e4" stroke-width="2" transform="rotate(-8 49 -90)"/>')
    else:
        p += f'<path d="M-18 -106 L-26 -66 M18 -106 L26 -66" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/>'
    return p + "</g>"


def gear(cx, cy, r, teeth, fill, rot=0.0):
    pts = []
    n = teeth * 4
    for k in range(n):
        a = 2 * math.pi * k / n + rot
        rr = r if (k % 4) in (0, 1) else r * 0.82
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.5:.1f}" fill="#fff" opacity=".22"/>'
            "")


# ---------------------------------------------------------------- 0 hero: modular bricks, a rep walking the road between them
bricks = [("tag", "Pricing"), ("book-open", "Catalog"), ("warehouse", "Inventory"), ("stamp", "Approvals"), ("file-signature", "Terms")]
ROAD = 410
bh = ""
stems = ""
for i, (ic, t) in enumerate(bricks):
    x = 30 + i * 280
    cx = x + 120
    studs = "".join(f'<i style="left:{24 + k * 54}px"></i>' for k in range(4))
    bh += (f'<div class="brk" style="left:{x}px">{studs}<span>{icon(ic, 24)}</span><b>{t}</b>'
           f'<em class="mono">API ✓</em></div>')
    stems += (f'<path d="M{cx} 164 V {ROAD - 22}" stroke="#c9b8fa" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round"/>'
              f'<circle cx="{cx}" cy="{ROAD}" r="13" fill="#fff" stroke="#8662f2" stroke-width="4"/>')
steps = "".join(f'<ellipse cx="{x}" cy="{ROAD + (6 if k % 2 else -6)}" rx="7" ry="4" fill="#b39bf7" opacity="{0.25 + k * 0.1:.2f}"/>'
                for k, x in enumerate(range(440, 560, 22)))
P(
    "rep-walking-between-services",
    "Composable commerce for B2B",
    "Modular services, a rep running between them",
    "Composable at the service layer, still hand-carried at the workflow layer.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M0 {ROAD} H 1424" stroke="#ece9f6" stroke-width="40" stroke-linecap="round"/>
  <path d="M20 {ROAD} H 1404" stroke="#fff" stroke-width="3" stroke-dasharray="18 16"/>
  {stems}
  {steps}
  {person(600, ROAD + 14, "#e8833a", s=.9, paper=True)}
</svg>
{bh}
<div class="bubble" style="left:680px;top:236px;width:420px">“Pricing says ₹1,240. Now stock, then finance, then the contract…”</div>
<div class="wait"><span>{icon("hourglass", 20)}</span><div><b>Quote Q-4417</b><em>still being assembled by hand</em></div></div>
<div class="tag" style="left:20px;top:452px;color:var(--mute)">{icon("route", 18)} the workflow nobody composed</div>
""",
    css="""
.brk{position:absolute;top:40px;width:240px;height:120px;background:var(--p100);border:2px solid var(--p300);border-radius:14px;padding:16px 18px;display:flex;flex-direction:column;gap:2px;color:var(--p700)}
.brk i{position:absolute;top:-14px;width:40px;height:14px;border-radius:8px 8px 0 0;background:var(--p200);border:2px solid var(--p300);border-bottom:none}
.brk b{font-size:22px;color:var(--ink)}.brk em{font-style:normal;font-size:14px;color:var(--green);font-weight:600}
.wait{position:absolute;left:1124px;top:444px;width:300px;display:flex;gap:12px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 16px;box-shadow:0 10px 26px rgba(27,19,64,.08)}
.wait span{color:var(--amber)}.wait b{display:block;color:var(--ink);font-size:18px}.wait em{font-style:normal;font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 1 checkout vs negotiation table
papers = [("Quote v1", 600, 160, -8), ("v2 · −4%", 760, 140, 5), ("Config: 3 options", 930, 170, -4),
          ("Terms: Net 45", 650, 320, 6), ("Approval needed", 830, 340, -5), ("Stock: 2 warehouses", 1010, 310, 4)]
ph = "".join(f'<div class="pp" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{t}</div>' for t, x, y, r in papers)
P(
    "checkout-or-negotiation-table",
    "Why B2B composability is different",
    "B2C is a checkout. B2B is a negotiation.",
    "Decoupling the storefront helps the first. The second needs the workflow itself to be composable.",
    f"""
<div class="b2c">
  <div class="lbl" style="color:var(--mute)">B2C</div>
  <div class="line"><i></i>
    <div class="st" style="left:0">{icon("search", 22)}<b>Browse</b></div>
    <div class="st" style="left:150px">{icon("shopping-cart", 22)}<b>Cart</b></div>
    <div class="st" style="left:300px">{icon("credit-card", 22)}<b>Checkout</b></div>
  </div>
  <p>One path, one price, done.</p>
</div>
<svg class="abs" style="left:520px;top:0" width="904" height="520" viewBox="0 0 904 520">
  <ellipse cx="452" cy="272" rx="400" ry="150" fill="#efe9dc" stroke="#d9cfb8" stroke-width="3"/>
  <ellipse cx="452" cy="272" rx="370" ry="128" fill="#f6f1e6"/>
  {person(452, 112, "#e8833a", s=.55)}
  {person(452, 518, "#6d5df6", s=.55)}
  <path d="M300 236 C 380 210, 520 210, 600 236" fill="none" stroke="#b39bf7" stroke-width="3" stroke-dasharray="6 8" marker-end="url(#ah)"/>
  <path d="M600 308 C 520 334, 380 334, 300 308" fill="none" stroke="#e8833a" stroke-width="3" stroke-dasharray="6 8" marker-end="url(#ah2)"/>
  <defs><marker markerUnits="userSpaceOnUse" id="ah" markerWidth="18" markerHeight="18" refX="9" refY="9" orient="auto"><path d="M0 0L18 9L0 18z" fill="#b39bf7"/></marker>
  <marker markerUnits="userSpaceOnUse" id="ah2" markerWidth="18" markerHeight="18" refX="9" refY="9" orient="auto"><path d="M0 0L18 9L0 18z" fill="#e8833a"/></marker></defs>
</svg>
<div class="who" style="left:1010px;top:50px;color:#c4631c">{icon("building-2", 18)} Buyer: procurement + engineering</div>
<div class="who" style="left:1010px;top:480px;color:var(--p700)">{icon("user", 18)} Seller: rep + finance</div>
{ph}
""",
    css="""
.b2c{position:absolute;left:0;top:120px;width:470px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px 26px}
.b2c .line{position:relative;height:110px;margin:16px 0 4px}
.b2c .line>i{position:absolute;left:30px;right:60px;top:26px;height:4px;background:var(--p300);border-radius:2px}
.st{position:absolute;top:0;display:flex;flex-direction:column;align-items:center;gap:8px;width:110px;color:var(--p700)}
.st svg{background:var(--p100);border-radius:50%;padding:14px;width:56px;height:56px;box-sizing:border-box}
.st b{font-size:18px;color:var(--ink)}.b2c p{font-size:18px;color:var(--mute)}
.pp{position:absolute;background:#fff;border:1px solid #ddd3bd;border-radius:6px;padding:10px 14px;font-size:16px;font-weight:600;color:var(--ink);box-shadow:0 6px 14px rgba(80,60,20,.10)}
.who{position:absolute;font-size:16px;font-weight:600;display:flex;gap:8px;align-items:center}
""",
)

# ---------------------------------------------------------------- 2 building: floors without stairs
P(
    "floors-without-stairs",
    "The three composability layers",
    "Most stacks build the floors and skip the stairs",
    "Infrastructure and services get composed. The workflow that moves a quote between them often doesn't.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M330 60 L 730 6 L 1130 60 Z" fill="#ddd5fc" stroke="#b39bf7" stroke-width="3"/>
  <rect x="340" y="60" width="780" height="150" fill="#fff" stroke="#c9b8fa" stroke-width="3"/>
  <rect x="340" y="210" width="780" height="150" fill="#fff" stroke="#c9b8fa" stroke-width="3"/>
  <line x1="600" y1="60" x2="600" y2="360" stroke="#e8e5f6" stroke-width="3"/><line x1="860" y1="60" x2="860" y2="360" stroke="#e8e5f6" stroke-width="3"/>
  <rect x="300" y="360" width="860" height="70" rx="6" fill="#3e3a63"/>
  <path d="M300 430 L 1160 430 L 1180 470 L 280 470 Z" fill="#6b6890"/>
  <g stroke="#e5484d" stroke-width="3" stroke-dasharray="8 8" fill="none">
    <path d="M1124 360 L1124 335 L1139 335 L1139 310 L1154 310 L1154 285 L1169 285 L1169 260 L1184 260 L1184 235 L1199 235 L1199 210 L1214 210"/>
    <path d="M1124 210 L1124 185 L1139 185 L1139 160 L1154 160 L1154 135 L1169 135 L1169 110 L1184 110 L1184 85 L1199 85 L1199 60 L1214 60"/>
  </g>
  {person(470, 354, "#e8833a", s=.62, paper=True)}
</svg>
<div class="room" style="left:350px;top:228px">{icon("tag", 20)} Pricing</div>
<div class="room" style="left:612px;top:228px">{icon("book-open", 20)} Catalog</div>
<div class="room" style="left:872px;top:228px">{icon("search", 20)} Search</div>
<div class="room" style="left:350px;top:78px">{icon("warehouse", 20)} Inventory</div>
<div class="room" style="left:612px;top:78px">{icon("stamp", 20)} Approvals</div>
<div class="room" style="left:872px;top:78px">{icon("shopping-cart", 20)} Checkout</div>
<div class="fnd">{icon("cloud", 20)} Cloud · containers · CI/CD</div>
<div class="side" style="top:376px"><b>1 · Infrastructure</b><em>the foundation, usually solid</em></div>
<div class="side" style="top:190px"><b>2 · Services</b><em>rooms that work on their own</em></div>
<div class="side r" style="top:130px"><b>3 · Workflows</b><em>the stairs: quote → price → stock → approval → order</em><span>{icon("triangle-alert", 16)} often missing</span></div>
""",
    css="""
.room{position:absolute;display:flex;gap:8px;align-items:center;font-size:18px;font-weight:600;color:var(--ink)}.room svg{color:var(--p700)}
.fnd{position:absolute;left:300px;top:384px;width:860px;text-align:center;color:#fff;font-size:18px;font-weight:600;display:flex;gap:10px;justify-content:center;align-items:center}
.side{position:absolute;left:0;width:280px;text-align:right}.side b{display:block;font-size:20px;color:var(--ink)}.side em{font-style:normal;font-size:16px;color:var(--mute)}
.side.r{left:1238px;width:186px;text-align:left}.side.r b{color:var(--red)}.side.r span{display:flex;gap:6px;align-items:center;margin-top:8px;font-size:15px;font-weight:700;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 3 vending machine: price without context
notes = [("Contract tier B: −8%", 840, 30, -3, "#fff3b8"), ("Only 140 in Pune, 60 in Chennai", 1110, 60, 4, "#ffd9c2"),
         ("Margin floor 18%: does it clear?", 860, 250, 3, "#d9f2e6"), ("Net 45 agreed in March", 1130, 290, -4, "#e3dcff")]
nh = "".join(f'<div class="nt" style="left:{x}px;top:{y}px;transform:rotate({r}deg);background:{c}">{t}</div>' for t, x, y, r, c in notes)
P(
    "a-price-without-context",
    "Where workflow composability breaks down",
    "The pricing service doesn't know who's asking",
    "Technically independent, operationally isolated. The rep still adds the context by hand.",
    f"""
<svg class="abs" style="left:0;top:0" width="820" height="520" viewBox="0 0 820 520">
  <rect x="120" y="10" width="330" height="500" rx="24" fill="#3e3a63"/>
  <rect x="146" y="40" width="200" height="300" rx="10" fill="#cfd8ec"/>
  <g fill="#fff" opacity=".85">{"".join(f'<rect x="{160 + c * 62}" y="{58 + r * 70}" width="48" height="50" rx="6"/>' for r in range(4) for c in range(3))}</g>
  <rect x="364" y="60" width="64" height="120" rx="8" fill="#2b2450"/>
  <g fill="#8662f2">{"".join(f'<circle cx="{382 + c * 28}" cy="{84 + r * 28}" r="8"/>' for r in range(3) for c in range(2))}</g>
  <rect x="146" y="380" width="282" height="70" rx="10" fill="#2b2450"/>
  <path d="M180 440 L 230 500 L 360 486 L 330 432 Z" fill="#fff" stroke="#c9c4e4" stroke-width="2"/>
  {person(640, 500, "#e8833a", s=.9, flip=True)}
</svg>
<div class="vm">PRICING SERVICE</div>
<div class="tk mono">₹1,240<br><small>list price</small></div>
<div class="bubble" style="left:520px;top:120px;width:250px">“Fine, but for <b>this</b> customer?”</div>
{nh}
""",
    css="""
.vm{position:absolute;left:146px;top:344px;width:200px;text-align:center;color:#fff;font-size:14px;font-weight:700;letter-spacing:.14em}
.tk{position:absolute;left:226px;top:446px;transform:rotate(-6deg);font-size:20px;font-weight:700;color:var(--ink);line-height:1}.tk small{font-size:12px;color:var(--mute);font-family:Inter}
.nt{position:absolute;width:250px;min-height:120px;padding:18px;font-size:19px;font-weight:600;color:var(--ink);box-shadow:0 10px 20px rgba(27,19,64,.12);border-radius:3px}
""",
)

# ---------------------------------------------------------------- 4 approval without the reasons
P(
    "approval-without-the-reasons",
    "Approvals that aren't connected",
    "The approver gets the quote, not the reasons",
    "Routing is fast. Gathering the context to decide is the slow part.",
    f"""
<div class="ph">
  <div class="nb"><span>9:41</span><span>{icon("signal", 14)} {icon("battery", 16)}</span></div>
  <div class="ap">
    <div class="lbl" style="color:var(--amber)">{icon("bell", 14)} Approval request</div>
    <b>Q-4417 · Delta Fabrication</b>
    <div class="big mono">₹4,20,000 <em>at 18% off</em></div>
    <div class="q">Why 18%?<i>?</i></div><div class="q">Is it in stock?<i>?</i></div><div class="q">Margin vs floor?<i>?</i></div><div class="q">Customer history?<i>?</i></div>
    <div class="bt"><span>Reject</span><span class="ok">Approve</span></div>
  </div>
</div>
<div class="th">
  <div class="lbl" style="color:var(--mute)">{icon("message-square", 14)} #quote-approvals</div>
  <div class="m a"><b>Finance · Tue 10:02</b>Why 18% on this one? What's stock like?</div>
  <div class="m r"><b>Rep · Tue 15:30</b>Checking with the warehouse team</div>
  <div class="m r"><b>Rep · Wed 16:40</b>Pune has 140. Pulling their order history now</div>
  <div class="m a"><b>Finance · Thu 11:15</b>OK, approved</div>
  <div class="gap">{icon("clock", 18)} two days to approve, all of it spent gathering context</div>
</div>
""",
    css="""
.ph{position:absolute;left:140px;top:-10px;width:330px;height:540px;background:#1b1340;border-radius:44px;padding:14px}
.nb{display:flex;justify-content:space-between;color:#fff;font-size:13px;padding:6px 18px}.nb span{display:flex;gap:6px;align-items:center}
.ap{background:#fff;border-radius:30px;height:484px;padding:24px 20px;display:flex;flex-direction:column;gap:8px}
.ap .lbl{display:flex;gap:6px;align-items:center;font-size:13px}.ap>b{font-size:19px;color:var(--ink)}
.big{font-size:26px;font-weight:700;color:var(--ink);margin-bottom:6px}.big em{font-style:normal;font-family:Inter;font-size:16px;color:var(--red);font-weight:700}
.q{display:flex;justify-content:space-between;align-items:center;background:#f6f5fb;border:1px dashed #cfcae6;border-radius:10px;padding:9px 12px;font-size:16px;color:var(--mute)}
.q i{font-style:normal;width:24px;height:24px;border-radius:50%;background:var(--amber-bg);color:var(--amber);font-weight:800;display:flex;align-items:center;justify-content:center}
.bt{display:flex;gap:10px;margin-top:auto}.bt span{flex:1;text-align:center;border:1px solid var(--line);border-radius:12px;padding:10px;font-weight:700;color:var(--ink)}.bt .ok{background:var(--green);color:#fff;border-color:var(--green)}
.th{position:absolute;left:620px;top:10px;width:700px;display:flex;flex-direction:column;gap:12px}
.th .lbl{display:flex;gap:8px;align-items:center}
.m{max-width:470px;padding:12px 18px;border-radius:16px;font-size:18px;color:var(--ink);background:#fff;border:1px solid var(--line)}
.m b{display:block;font-size:13px;color:var(--mute);margin-bottom:2px}.m.r{align-self:flex-end;background:var(--p100);border-color:var(--p200)}
.gap{display:flex;gap:10px;align-items:center;margin-top:6px;font-size:19px;font-weight:700;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 5 revision loop
stations = [("file-plus", "Quote built"), ("send", "Sent for approval"), ("stamp", "Approved"),
            ("warehouse", "Stock checked"), ("triangle-alert", "Allocation changed"), ("pencil", "Revise & redo")]
cx, cy, R = 520, 262, 200
sh = ""
for k, (ic, t) in enumerate(stations):
    a = -math.pi / 2 + 2 * math.pi * k / 6
    x, y = cx + R * math.cos(a), cy + R * math.sin(a)
    bad = k == 4
    sh += f'<div class="sta{" bad" if bad else ""}" style="left:{x - 90:.0f}px;top:{y - 34:.0f}px"><span>{icon(ic, 20)}</span>{t}</div>'
P(
    "the-revision-loop",
    "Inventory checked too late",
    "Checking stock after the quote sends it round again",
    "An inventory service that's queried after quoting is clean on paper and too late in practice.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <defs><marker markerUnits="userSpaceOnUse" id="lp" markerWidth="22" markerHeight="22" refX="11" refY="11" orient="auto"><path d="M0 0L22 11L0 22z" fill="#b39bf7"/></marker></defs>
  <circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#ddd5fc" stroke-width="22"/>
  {"".join(f'<path d="M{cx + R * math.cos(-math.pi / 2 + 2 * math.pi * (k + .32) / 6):.0f} {cy + R * math.sin(-math.pi / 2 + 2 * math.pi * (k + .32) / 6):.0f} A{R} {R} 0 0 1 {cx + R * math.cos(-math.pi / 2 + 2 * math.pi * (k + .62) / 6):.0f} {cy + R * math.sin(-math.pi / 2 + 2 * math.pi * (k + .62) / 6):.0f}" fill="none" stroke="#b39bf7" stroke-width="5" marker-end="url(#lp)"/>' for k in range(6))}
  <path d="M760 262 C 860 262, 900 262, 1000 262" fill="none" stroke="#12a27e" stroke-width="5" stroke-dasharray="10 10" marker-end="url(#lp)"/>
</svg>
<div class="ctr"><div class="mono">Q-4417</div><b>v3</b><em>third time round</em></div>
{sh}
<div class="ex"><span>{icon("package-check", 26)}</span><div><b>Order</b><em>only after the loop lets go</em></div></div>
<div class="fix">{icon("lightbulb", 18)} Check live stock while the quote is being built, and the loop has nothing to send back.</div>
""",
    css="""
.ctr{position:absolute;left:420px;top:192px;width:200px;text-align:center}.ctr .mono{font-size:18px;color:var(--mute)}.ctr b{display:block;font-size:72px;line-height:1;color:var(--ink)}.ctr em{font-style:normal;font-size:16px;color:var(--red);font-weight:600}
.sta{position:absolute;width:180px;height:68px;background:#fff;border:1px solid var(--line);border-radius:14px;display:flex;gap:10px;align-items:center;padding:0 14px;font-size:16px;font-weight:600;color:var(--ink);box-shadow:0 8px 20px rgba(27,19,64,.07)}
.sta span{color:var(--p700)}.sta.bad{background:var(--red-bg);border-color:var(--red-line)}.sta.bad span{color:var(--red)}
.ex{position:absolute;left:1020px;top:222px;display:flex;gap:14px;align-items:center;background:var(--green-bg);border:1px solid var(--green-line);border-radius:16px;padding:16px 20px}
.ex span{color:var(--green)}.ex b{display:block;font-size:20px;color:var(--ink)}.ex em{font-style:normal;font-size:15px;color:var(--mute)}
.fix{position:absolute;left:1000px;top:360px;width:420px;display:flex;gap:10px;font-size:18px;color:var(--body)}.fix svg{color:var(--amber);flex:none;margin-top:3px}
""",
)

# ---------------------------------------------------------------- 6 switchboard vs score
socks = ["Pricing", "Stock", "Terms", "Approvals", "CRM", "ERP"]
sk = ""
for i, s in enumerate(socks):
    r, c = divmod(i, 2)
    sk += f'<div class="sock" style="left:{70 + c * 250}px;top:{90 + r * 120}px"><i></i>{s}</div>'
cables = [(110, 110, 360, 350, "#e8833a"), (360, 110, 110, 230, "#6d5df6"), (110, 230, 360, 230, "#12a27e"),
          (360, 350, 110, 110, "#c847e9"), (110, 350, 360, 110, "#e5484d"), (360, 230, 110, 350, "#c27803")]
cb = "".join(f'<path d="M{a} {b} C {a + (60 if a < 200 else -60)} {b + 150}, {c + (60 if c < 200 else -60)} {d + 150}, {c} {d}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity=".85"/>' for a, b, c, d, col in cables)
staves = ["Pricing", "Stock", "Terms", "Approvals"]
st = ""
for i, s in enumerate(staves):
    st += f'<div class="stv" style="top:{60 + i * 90}px"><b>{s}</b><div class="ln">{"".join("<i></i>" for _ in range(5))}</div></div>'
notes = "".join(f'<circle cx="{c}" cy="{78 + i * 90}" r="13" fill="#6d5df6"/><path d="M{c + 12} {78 + i * 90} v-44" stroke="#6d5df6" stroke-width="4"/>' for i, c in enumerate([380, 380, 380, 380]))
P(
    "connection-is-not-composition",
    "Integration vs workflow composability",
    "Connection is not composition",
    "APIs let every service talk. A composed workflow decides who plays when, in one transaction.",
    f"""
<div class="pan">
  <div class="lbl" style="color:var(--mute)">{icon("cable", 15)} Integration: everything can talk</div>
  <svg class="abs" style="left:0;top:0" width="520" height="470" viewBox="0 0 520 470">{cb}</svg>
  {sk}
  <div class="cap">APIs, webhooks, event streams: connected, but someone still conducts by hand.</div>
</div>
<div class="score">
  <div class="lbl" style="color:var(--p700)">{icon("music", 15)} Workflow: each part on cue</div>
  {st}
  <svg class="abs" style="left:150px;top:0" width="700" height="440" viewBox="0 0 700 440">
    <rect x="340" y="34" width="80" height="380" rx="14" fill="#ebe7fd"/>
    {"".join(f'<circle cx="{c}" cy="{78 + i * 90}" r="9" fill="#c9c4e4"/>' for i in range(4) for c in (120, 220, 520, 620))}
    {notes}
  </svg>
  <div class="bar">one quote, resolved in one beat</div>
</div>
""",
    css="""
.pan{position:absolute;left:0;top:0;width:520px;height:520px;background:#2b2450;border-radius:22px;padding:22px 26px;color:#fff}
.pan .lbl{color:#b8b3d6 !important;display:flex;gap:8px;align-items:center}
.sock{position:absolute;display:flex;gap:10px;align-items:center;font-size:17px;font-weight:600;color:#fff;z-index:2}
.sock i{width:28px;height:28px;border-radius:50%;background:#1b1340;border:4px solid #8c86b8}
.cap{position:absolute;left:26px;right:26px;bottom:22px;font-size:17px;color:#cfcbe8}
.score{position:absolute;left:580px;top:0;width:844px;height:520px;background:#fff;border:1px solid var(--line);border-radius:22px;padding:22px 26px}
.score .lbl{display:flex;gap:8px;align-items:center}
.stv{position:absolute;left:26px;right:26px;height:40px;display:flex;align-items:center}
.stv b{width:120px;font-size:17px;color:var(--ink)}.stv .ln{flex:1;height:36px;display:flex;flex-direction:column;justify-content:space-between}.stv .ln i{height:1px;background:#d6d2e6}
.bar{position:absolute;left:400px;bottom:20px;width:320px;text-align:center;font-size:15px;font-weight:700;color:var(--p700)}
""",
)

# ---------------------------------------------------------------- 7 iceberg
below = [("Middleware between pricing and stock", 520, 230), ("Sync jobs, retries, conflicts", 760, 280),
         ("Approval glue in email and Slack", 460, 330), ("Rework when a pricing rule changes", 720, 380),
         ("Months of build before a quote works", 560, 440)]
bh2 = "".join(f'<div class="ib" style="left:{x}px;top:{y}px">{t}</div>' for t, x, y in below)
P(
    "the-orchestration-iceberg",
    "Total cost of orchestration",
    "Licence savings float. Orchestration sits underneath.",
    "Count the work of making separate services act as one quoting workflow, not just the services.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <rect x="0" y="150" width="1424" height="370" fill="#e6e2fb"/>
  <path d="M0 150 Q 60 140 120 150 T 240 150 T 360 150 T 480 150 T 600 150 T 720 150 T 840 150 T 960 150 T 1080 150 T 1200 150 T 1320 150 T 1440 150" fill="none" stroke="#b39bf7" stroke-width="3"/>
  <path d="M640 150 L 700 40 L 740 70 L 790 20 L 850 150 Z" fill="#fff" stroke="#c9b8fa" stroke-width="3"/>
  <path d="M640 150 L 850 150 L 1040 260 L 1000 420 L 860 510 L 560 500 L 400 400 L 430 250 Z" fill="#f6f4ff" stroke="#c9b8fa" stroke-width="3" opacity=".95"/>
</svg>
<div class="top">{icon("piggy-bank", 20)} Licence savings: no monolith lock-in</div>
{bh2}
<div class="wl">waterline</div>
""",
    css="""
.top{position:absolute;left:560px;top:-6px;transform:translateY(-100%);display:none}
.top{display:flex;left:880px;top:40px;transform:none;gap:10px;align-items:center;font-size:20px;font-weight:700;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:14px;padding:12px 18px}
.ib{position:absolute;font-size:17px;font-weight:600;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:10px;padding:8px 14px;box-shadow:0 6px 14px rgba(27,19,64,.06)}
.wl{position:absolute;left:20px;top:124px;font-size:14px;color:var(--p700);font-weight:700;letter-spacing:.12em;text-transform:uppercase}
""",
)

# ---------------------------------------------------------------- 8 gears in one housing
P(
    "deployed-separately-resolved-together",
    "Where this connects to platform architecture",
    "Deployed separately, resolved together",
    "Buyience Nova Core keeps pricing, stock, terms and approvals on one data layer, so a quote resolves in one go.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <rect x="300" y="20" width="640" height="480" rx="40" fill="#fff" stroke="#c9b8fa" stroke-width="3"/>
  {gear(500, 170, 100, 12, "#8662f2", .1)}
  {gear(690, 150, 80, 10, "#c847e9", .25)}
  {gear(520, 360, 82, 10, "#e8833a", .05)}
  {gear(720, 340, 104, 12, "#12a27e", .2)}
  <g stroke="#c9b8fa" stroke-width="3" stroke-dasharray="6 8" fill="none">
    <path d="M300 120 L 180 120"/><path d="M300 400 L 180 400"/>
  </g>
  <path d="M940 260 L 1040 260" stroke="#6d5df6" stroke-width="5" marker-end="url(#ga)"/>
  <defs><marker markerUnits="userSpaceOnUse" id="ga" markerWidth="22" markerHeight="22" refX="11" refY="11" orient="auto"><path d="M0 0L22 11L0 22z" fill="#6d5df6"/></marker></defs>
</svg>
<div class="gl" style="left:440px;top:158px">Pricing</div><div class="gl" style="left:630px;top:138px">Stock</div>
<div class="gl" style="left:460px;top:348px">Terms</div><div class="gl" style="left:660px;top:328px">Approvals</div>
<div class="hs">{icon("layers", 16)} Buyience Nova Core · one data layer</div>
<div class="port" style="left:0;top:100px">{icon("shopping-bag", 18)} Storefront</div>
<div class="port" style="left:0;top:380px">{icon("database", 18)} ERP</div>
<div class="port" style="left:1020px;top:100px;display:none">{icon("code", 18)} API</div>
<div class="port" style="left:1018px;top:380px;display:none">{icon("user", 18)} Sales rep</div>
<div class="out">
  <div class="lbl" style="color:var(--green)">{icon("circle-check", 14)} Resolved in one transaction</div>
  <b>Q-4417 · Delta Fabrication</b>
  <div class="r"><span>Customer price</span><em>tier B, −8%</em></div>
  <div class="r"><span>Stock</span><em>140 Pune + 60 Chennai</em></div>
  <div class="r"><span>Terms</span><em>Net 45</em></div>
  <div class="r"><span>Margin</span><em>above floor, no approval</em></div>
</div>
""",
    css="""
.gl{position:absolute;width:120px;text-align:center;font-size:15px;font-weight:700;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.25)}
.hs{position:absolute;left:300px;top:470px;width:640px;text-align:center;font-size:15px;font-weight:700;color:var(--p700);display:flex;gap:8px;justify-content:center;align-items:center}
.port{position:absolute;width:170px;display:flex;gap:8px;align-items:center;justify-content:center;background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px;font-size:16px;font-weight:600;color:var(--ink)}
.out{position:absolute;left:1060px;top:120px;width:364px;background:#fff;border:2px solid var(--green-line);border-radius:18px;padding:18px 20px;display:flex;flex-direction:column;gap:8px;box-shadow:0 16px 34px rgba(18,162,126,.10)}
.out .lbl{display:flex;gap:6px;align-items:center;font-size:13px}.out b{font-size:19px;color:var(--ink)}
.r{display:flex;justify-content:space-between;font-size:15px;border-top:1px solid #f0eef8;padding-top:7px}.r span{color:var(--mute)}.r em{font-style:normal;color:var(--ink);font-weight:600}
""",
)

# ---------------------------------------------------------------- 9 blueprint vs napkin
P(
    "blueprint-or-napkin",
    "The readiness assessment",
    "Compose from a blueprint, not a napkin",
    "If the commercial workflow isn't written down yet, decomposing it just spreads the confusion out.",
    f"""
<div class="bp">
  <div class="lbl">{icon("ruler", 15)} Ready: a documented workflow</div>
  <svg class="abs" style="left:30px;top:70px" width="560" height="250" viewBox="0 0 560 250" fill="none" stroke="#fff" stroke-width="2.5">
    <rect x="0" y="90" width="110" height="60" rx="6"/><rect x="150" y="90" width="110" height="60" rx="6"/><rect x="300" y="20" width="110" height="60" rx="6"/><rect x="300" y="160" width="110" height="60" rx="6"/><rect x="450" y="90" width="110" height="60" rx="6"/>
    <path d="M110 120h40M260 120 L300 50M260 120 L300 190M410 50 L450 120M410 190 L450 120"/>
    <g fill="#fff" stroke="none" font-family="Inter" font-size="15" text-anchor="middle"><text x="55" y="125">Request</text><text x="205" y="125">Price</text><text x="355" y="55">Stock</text><text x="355" y="195">Approval</text><text x="505" y="125">Order</text></g>
  </svg>
  <ul><li>Quoting, pricing and approvals are written down</li><li>You know which monolith limits hurt</li><li>API skills in-house or via a partner</li><li>Workflows are stable enough to split</li></ul>
</div>
<div class="nap">
  <div class="lbl" style="color:#8a7a5a">{icon("coffee", 15)} Not yet: a napkin sketch</div>
  <svg class="abs" style="left:40px;top:70px" width="560" height="250" viewBox="0 0 560 250" fill="none" stroke="#5a5070" stroke-width="2.5" stroke-linecap="round">
    <path d="M20 120 C 60 60, 120 180, 170 110 S 260 40, 300 130 S 380 210, 420 120"/>
    <path d="M90 60 C 130 90, 160 30, 220 70" stroke-dasharray="4 7"/>
    <circle cx="170" cy="110" r="22"/><circle cx="300" cy="130" r="26"/><path d="M286 116 L314 144 M314 116 L286 144" stroke="#e5484d"/>
    <path d="M440 70 q 20 -30 40 0 q 20 30 -20 40 v 20" /><circle cx="460" cy="150" r="3" fill="#5a5070"/>
    <path d="M360 40 C 380 20, 400 60, 430 30" />
  </svg>
  <ul><li>Steps vary by rep or region</li><li>Going composable just to escape lock-in</li><li>No idea which step causes the friction</li><li>The rules live in people's heads</li></ul>
</div>
""",
    css="""
.bp{position:absolute;left:0;top:0;width:690px;height:520px;border-radius:20px;padding:22px 30px;background-color:#2f2a7a;background-image:linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px);background-size:28px 28px;color:#fff}
.bp .lbl{color:#cfc7ff;display:flex;gap:8px;align-items:center}
.nap{position:absolute;left:734px;top:14px;width:690px;height:500px;border-radius:6px;padding:22px 30px;background:#fbf7ee;box-shadow:0 18px 40px rgba(80,60,20,.14);transform:rotate(1.2deg);background-image:radial-gradient(circle at 20% 30%,rgba(0,0,0,.03),transparent 40%),radial-gradient(circle at 80% 70%,rgba(0,0,0,.04),transparent 40%)}
.nap .lbl{display:flex;gap:8px;align-items:center}
.bp ul,.nap ul{position:absolute;left:30px;right:30px;top:340px;list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:10px 24px;font-size:17px}
.bp li{color:#fff}.bp li::before{content:"✓ ";color:#7ee2c3;font-weight:800}
.nap li{color:#4a4260;font-family:"Comic Sans MS","Bradley Hand",cursive;font-size:18px}.nap li::before{content:"✗ ";color:var(--red);font-weight:800}
""",
)
