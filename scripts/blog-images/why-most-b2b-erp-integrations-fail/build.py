"""Infographics for 'Why most B2B ERP integrations fail'.

Hand-built scenes, one picture per idea (see CLAUDE.md "Blog guide images").
"""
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
.win{position:absolute;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 18px 40px rgba(27,19,64,.10)}
.wb{display:flex;align-items:center;gap:7px;background:#f1f2f6;padding:11px 16px;font-size:14px;color:var(--mute)}
.wb i{width:10px;height:10px;border-radius:50%;background:#c3c8d6}.wb span{margin-left:8px}
"""


def P(name, eyebrow, title, sub, stage, foot="Illustrative example", css=""):
    page(D, name, eyebrow, title, sub, stage, foot, BASE + css)


def person(x, y, shirt="#6d5df6", skin="#f2c9a5", hair="#2c2350", s=1.0, arms="down", hat=False, flip=False):
    """Standing figure, (x, y) = feet midpoint. Total height ~165*s."""
    p = (f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
         f'<path d="M-14 0 L-10 -58 M14 0 L10 -58" stroke="#3b3466" stroke-width="10" stroke-linecap="round"/>'
         f'<rect x="-22" y="-120" width="44" height="66" rx="18" fill="{shirt}"/>'
         f'<circle cx="0" cy="-142" r="20" fill="{skin}"/>'
         f'<path d="M-20 -146 Q-18 -166 0 -164 Q18 -166 20 -146 Q10 -156 -20 -146Z" fill="{hair}"/>')
    if hat:
        p += '<rect x="-20" y="-178" width="40" height="22" rx="6" fill="#fff" stroke="#d6d2e6" stroke-width="2"/><rect x="-24" y="-160" width="48" height="8" rx="4" fill="#fff" stroke="#d6d2e6" stroke-width="2"/>'
    if arms == "up":
        p += f'<path d="M-18 -110 L-34 -150 M18 -110 L34 -150" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/>'
    elif arms == "forward":
        p += f'<path d="M-18 -106 L-26 -66 M18 -106 L48 -96" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/>'
    else:
        p += f'<path d="M-18 -106 L-26 -66 M18 -106 L26 -66" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/>'
    return p + "</g>"


# ---------------------------------------------------------------- 0 hero: perfect joint, leaking pipe
leaks = [(230, "Pricing in spreadsheets"), (470, "Approvals in email"), (710, "No owner for the rules")]
drops = ""
for i, (x, _) in enumerate(leaks):
    drops += (f'<path d="M{x - 16} 214 l 10 -26 l 8 18 l 12 -24 l 6 30" fill="none" stroke="#e5484d" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<path d="M{x - 4} 216 C {x - 10} 290, {x + 8} 340, {x - 2} {420 if i != 2 else 392}" fill="none" stroke="#7cc4f0" stroke-width="7" stroke-linecap="round" opacity=".85"/>'
              + "".join(f'<path d="M{x + dx} {y} q -8 16 0 26 q 8 -10 0 -26z" fill="#a8d8f5"/>' for dx, y in ((-24, 260), (18, 300), (-14, 350))))
lk = "".join(f'<div class="lk" style="left:{x + 26}px;top:{250 + i * 0}px">{icon("droplets", 18)}<span>{t}</span></div>' for i, (x, t) in enumerate(leaks))
P(
    "connected-but-leaking",
    "Why most B2B ERP integrations fail",
    "The connection works. The plumbing doesn't.",
    "ERP integrations rarely fail because systems can't connect. They fail because integration is asked to fix broken workflows.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <ellipse cx="470" cy="440" rx="440" ry="34" fill="#d7ecfa"/>
  <ellipse cx="400" cy="432" rx="160" ry="8" fill="#eef8fe"/>
  <rect x="20" y="110" width="900" height="104" rx="14" fill="#d6d2e6"/>
  <rect x="20" y="120" width="900" height="22" rx="10" fill="#e8e5f6"/>
  <rect x="1060" y="110" width="344" height="104" rx="14" fill="#d6d2e6"/>
  <rect x="1060" y="120" width="344" height="22" rx="10" fill="#e8e5f6"/>
  <rect x="900" y="84" width="180" height="156" rx="18" fill="#8662f2"/>
  <rect x="914" y="96" width="152" height="26" rx="10" fill="#a990f7"/>
  {"".join(f'<circle cx="{926 + k * 43}" cy="{214}" r="8" fill="#d9cffd"/>' for k in range(4))}
  {drops}
  <path d="M676 392 L 744 392 L 734 460 L 686 460 Z" fill="#c9c4e4" stroke="#a39cc8" stroke-width="3"/>
  <path d="M672 392 H 748" stroke="#a39cc8" stroke-width="5" stroke-linecap="round"/>
  <ellipse cx="710" cy="398" rx="30" ry="5" fill="#7cc4f0"/>
</svg>
<div class="end l">{icon("shopping-cart", 24)} Ecommerce</div>
<div class="end r">{icon("database", 24)} ERP</div>
<div class="joint">{icon("circle-check", 18)} Integration: connected</div>
{lk}
""",
    css="""
.end{position:absolute;top:150px;display:flex;gap:10px;align-items:center;font-size:24px;font-weight:800;color:var(--ink)}
.end.l{left:50px}.end.r{left:1130px}
.joint{position:absolute;left:870px;top:22px;width:240px;display:flex;gap:8px;justify-content:center;align-items:center;background:var(--green-bg);color:var(--green);border:1px solid var(--green-line);border-radius:999px;padding:8px 14px;font-size:16px;font-weight:700}
.lk{position:absolute;width:190px;display:flex;gap:8px;align-items:flex-start;font-size:17px;font-weight:700;color:var(--red);line-height:1.3}.lk svg{flex:none;margin-top:2px}
""",
)

# ---------------------------------------------------------------- 1 funnel bottleneck
balls = [("Storefront", "#8662f2", 200, 40), ("CRM", "#12a27e", 420, 20), ("Pricing engine", "#e8833a", 640, 44),
         ("Reorders", "#c847e9", 860, 18), ("Quotes", "#6d5df6", 1060, 40), ("Stock checks", "#c27803", 300, 130),
         ("Approvals", "#e5484d", 560, 120), ("Order sync", "#12a27e", 820, 126), ("Customer data", "#8662f2", 1020, 130)]
bh = "".join(f'<div class="ball" style="left:{x}px;top:{y}px;background:{c}">{t}</div>' for t, c, x, y in balls)
P(
    "everything-through-erp",
    "Why ERP integrations matter so much",
    "When everything goes through ERP, ERP jams",
    "Inventory, orders, pricing and customer data sit in ERP, so every other system ends up queueing for it.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M90 120 L 1330 120 L 760 360 L 760 420 L 664 420 L 664 360 Z" fill="#ebe7fd" stroke="#b39bf7" stroke-width="3"/>
  <rect x="664" y="360" width="96" height="60" fill="#6d5df6"/>
  {"".join(f'<circle cx="{712 + (k % 2) * 10 - 5}" cy="{438 + k * 14}" r="6" fill="#8662f2" opacity="{1 - k * .2:.1f}"/>' for k in range(4))}
</svg>
{bh}
<div class="neck">{icon("database", 18)} ERP</div>
<div class="q">{icon("hourglass", 18)} everything else waits its turn</div>
""",
    css="""
.ball{position:absolute;height:54px;padding:0 20px;border-radius:27px;display:flex;align-items:center;color:#fff;font-size:17px;font-weight:700;box-shadow:0 8px 18px rgba(27,19,64,.15)}
.neck{position:absolute;left:664px;top:374px;width:96px;display:flex;gap:6px;justify-content:center;align-items:center;color:#fff;font-weight:700;font-size:16px}
.q{position:absolute;left:790px;top:420px;display:flex;gap:8px;align-items:center;font-size:18px;font-weight:600;color:var(--amber)}
""",
)

# ---------------------------------------------------------------- 2 spaghetti point-to-point
nodes = {"ERP": (712, 260), "Storefront": (180, 90), "CRM": (180, 430), "Pricing": (470, 40), "WMS": (980, 40),
         "Quoting": (1250, 110), "Accounting": (1250, 420), "Marketplace": (520, 480), "Reorders": (930, 480)}
pairs = [("ERP", k) for k in nodes if k != "ERP"] + [("Storefront", "Pricing"), ("CRM", "Quoting"), ("Pricing", "Quoting"),
         ("Storefront", "WMS"), ("Marketplace", "Accounting"), ("Reorders", "CRM"), ("Quoting", "WMS"), ("Pricing", "Marketplace")]
cols = ["#8662f2", "#e8833a", "#12a27e", "#c847e9", "#e5484d", "#c27803"]
wires = ""
for i, (a, b) in enumerate(pairs):
    (x1, y1), (x2, y2) = nodes[a], nodes[b]
    mx, my = (x1 + x2) / 2 + (60 if i % 2 else -60), (y1 + y2) / 2 + (50 if i % 3 else -50)
    wires += f'<path d="M{x1} {y1} Q {mx} {my} {x2} {y2}" fill="none" stroke="{cols[i % 6]}" stroke-width="4" opacity=".75"/>'
nh = "".join(f'<div class="nd{" erp" if k == "ERP" else ""}" style="left:{x - 75}px;top:{y - 25}px">{k}</div>' for k, (x, y) in nodes.items())
P(
    "point-to-point-spaghetti",
    "Fragile point-to-point integrations",
    "Every new system adds more wires to untangle",
    "Each tool connects straight to ERP, and to a few others, so one change can break five connections.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">{wires}</svg>
{nh}
<div class="cnt mono" style="left:auto;right:0;top:0">{len(pairs)} connections to maintain</div>
""",
    css="""
.nd{position:absolute;width:150px;height:50px;display:flex;align-items:center;justify-content:center;background:#fff;border:2px solid var(--line);border-radius:25px;font-size:17px;font-weight:700;color:var(--ink);box-shadow:0 8px 18px rgba(27,19,64,.07)}
.nd.erp{background:var(--ink);color:#fff;border-color:var(--ink);width:150px;height:60px;border-radius:30px;font-size:20px}
.cnt{position:absolute;left:0;top:250px;font-size:18px;color:var(--red);font-weight:600}
""",
)

# ---------------------------------------------------------------- 3 torn price tag
parts = [("ERP", "₹1,240", -10, 60, -12), ("Ecommerce", "₹1,190", 430, 20, 6), ("Spreadsheet", "₹1,265", 860, 70, -5)]
th = ""
for who, price, x, y, r in parts:
    th += (f'<div class="tp" style="left:{x + 60}px;top:{y}px;transform:rotate({r}deg)">'
           f'<svg width="380" height="230" viewBox="0 0 380 230"><path d="M70 0 H 340 L 360 40 L 336 80 L 362 120 L 338 160 L 360 200 L 340 230 H 70 L 0 115 Z" fill="#fff4d9" stroke="#e8c983" stroke-width="3"/>'
           f'<circle cx="58" cy="115" r="16" fill="#f9f8fe" stroke="#e8c983" stroke-width="3"/></svg>'
           f'<div class="tt"><em>{who} says</em><b class="mono">{price}</b><span>M8 hex bolt · Delta Fab</span></div></div>')
P(
    "a-price-with-three-owners",
    "No clear ownership of logic",
    "Pricing split three ways has no owner",
    "When pricing rules live in ERP, the storefront and a spreadsheet, each system quotes its own number.",
    f"""
{th}
<div class="q">{icon("circle-help", 20)} Which one does the buyer get? Whoever touched it last.</div>
""",
    css="""
.tp{position:absolute;width:380px;height:230px;filter:drop-shadow(0 12px 18px rgba(120,90,20,.12))}
.tp svg{position:absolute;left:0;top:0}
.tt{position:absolute;left:96px;top:44px;display:flex;flex-direction:column;gap:2px}
.tt em{font-style:normal;font-size:16px;font-weight:700;color:#8a6a1c;text-transform:uppercase;letter-spacing:.1em}
.tt b{font-size:52px;color:var(--ink);line-height:1.1}.tt span{font-size:16px;color:var(--mute)}
.q{position:absolute;left:0;top:420px;width:1424px;display:flex;gap:10px;justify-content:center;align-items:center;font-size:21px;font-weight:600;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 4 every click waits for ERP
P(
    "every-click-waits-for-erp",
    "Real-time dependency on ERP",
    "Every click waits for ERP",
    "When the storefront asks ERP for every price and stock check, buyers feel each round trip.",
    f"""
<div class="win" style="left:0;top:0;width:700px;height:520px">
  <div class="wb"><i></i><i></i><i></i><span>shop.yourstore.com/products/m8-hex-bolt</span></div>
  <div class="pg">
    <div class="im">{icon("package", 64)}</div>
    <div class="dt"><b>M8 hex bolt, zinc</b><em>SKU M8-HEX-40</em>
      <div class="sk"><i></i><i style="width:60%"></i></div>
      <div class="ld"><span class="sp"></span> Loading your price…</div>
      <div class="ld"><span class="sp"></span> Checking stock…</div>
      <div class="btn">Add to cart</div>
    </div>
  </div>
</div>
<svg class="abs" style="left:700px;top:0" width="724" height="520" viewBox="0 0 724 520">
  <path d="M10 170 C 120 170, 160 170, 300 170" stroke="#b39bf7" stroke-width="4" stroke-dasharray="8 10"/>
  <path d="M300 300 C 160 300, 120 300, 10 300" stroke="#b39bf7" stroke-width="4" stroke-dasharray="8 10"/>
  <rect x="330" y="80" width="230" height="330" rx="18" fill="#3e3a63"/>
  {"".join(f'<rect x="352" y="{104 + k * 72}" width="186" height="52" rx="8" fill="#2b2450"/><circle cx="378" cy="{130 + k * 72}" r="7" fill="{"#e5484d" if k == 1 else "#7ee2c3"}"/><rect x="398" y="{124 + k * 72}" width="110" height="10" rx="5" fill="#4f4a78"/>' for k in range(4))}
  <path d="M600 110 q 14 -20 0 -40 M630 130 q 22 -32 0 -64" stroke="#e8a96a" stroke-width="4" fill="none" stroke-linecap="round"/>
</svg>
<div class="lab" style="left:740px;top:126px">{icon("arrow-right", 16)} price for Delta Fab?</div>
<div class="lab" style="left:740px;top:310px">{icon("arrow-left", 16)} 8 s later…</div>
<div class="erp">ERP<br><small>also running month-end</small></div>
""",
    css="""
.pg{display:flex;gap:26px;padding:30px}
.im{width:230px;height:230px;border-radius:16px;background:#f3f1fd;color:var(--p400);display:flex;align-items:center;justify-content:center;flex:none}
.dt{flex:1;display:flex;flex-direction:column;gap:12px}.dt b{font-size:26px;color:var(--ink)}.dt em{font-style:normal;font-family:var(--mono);font-size:15px;color:var(--mute)}
.sk{display:flex;flex-direction:column;gap:8px}.sk i{display:block;height:12px;border-radius:6px;background:#eeecf6}
.ld{display:flex;gap:10px;align-items:center;font-size:18px;color:var(--mute)}
.sp{width:22px;height:22px;border-radius:50%;border:3px solid #e8e5f6;border-top-color:var(--p700)}
.btn{margin-top:12px;background:#d6d2e6;color:#fff;border-radius:10px;padding:12px;text-align:center;font-weight:700;font-size:18px}
.lab{position:absolute;display:flex;gap:6px;align-items:center;font-size:16px;font-weight:600;color:var(--p700)}
.erp{position:absolute;left:1030px;top:420px;width:230px;text-align:center;font-size:20px;font-weight:800;color:var(--ink);line-height:1.2}.erp small{font-size:15px;font-weight:500;color:var(--amber)}
""",
)

# ---------------------------------------------------------------- 5 restaurant: one job per system
P(
    "one-job-per-system",
    "What successful ERP integrations do differently",
    "Give every system one job",
    "Like a restaurant: the pantry holds the stock, the chef applies the recipe, front of house serves the guest.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <rect x="0" y="20" width="440" height="320" rx="16" fill="#efe9dc"/>
  {"".join(f'<rect x="30" y="{120 + k * 90}" width="380" height="12" rx="4" fill="#c9b58e"/>' for k in range(3))}
  {"".join(f'<rect x="{50 + c * 72}" y="{76 + r * 90}" width="52" height="44" rx="6" fill="{["#ffd9c2", "#d9f2e6", "#e3dcff", "#fff3b8", "#ffd9d9"][(r + c) % 5]}"/>' for r in range(3) for c in range(5))}
  <rect x="490" y="20" width="440" height="320" rx="16" fill="#ebe7fd"/>
  {person(710, 330, "#fff", s=.95, hat=True, arms="forward")}
  <rect x="530" y="250" width="360" height="90" rx="8" fill="#b39bf7"/>
  <rect x="570" y="210" width="80" height="40" rx="10" fill="#6d5df6"/><rect x="760" y="222" width="100" height="28" rx="14" fill="#8662f2"/>
  <rect x="980" y="20" width="444" height="320" rx="16" fill="#e6f5ef"/>
  {person(1110, 300, "#12a27e", s=.85)}
  <rect x="1010" y="240" width="230" height="100" rx="8" fill="#9fd9c4"/>
  <rect x="1010" y="232" width="230" height="14" rx="6" fill="#7ccdb0"/>
  {person(1330, 334, "#e8833a", s=.9, hair="#7a4a2a", arms="forward", flip=True)}
</svg>
<div class="rl" style="left:30px"><b>{icon("database", 20)} ERP = the pantry</b><em>inventory, orders, financial data</em></div>
<div class="rl" style="left:520px"><b>{icon("workflow", 20)} Workflow layer = the chef</b><em>pricing, approvals, reordering rules</em></div>
<div class="rl" style="left:1010px"><b>{icon("store", 20)} Ecommerce = front of house</b><em>what the buyer sees and does</em></div>
<div class="no" style="top:450px">{icon("x", 16)} The pantry doesn't take orders from guests.</div>
""",
    css="""
.rl{position:absolute;top:356px;width:400px;display:flex;flex-direction:column;gap:4px}
.rl b{display:flex;gap:8px;align-items:center;font-size:20px;color:var(--ink)}.rl em{font-style:normal;font-size:17px;color:var(--mute)}
.no{position:absolute;left:0;top:470px;width:1424px;display:flex;gap:8px;justify-content:center;align-items:center;font-size:18px;color:var(--mute);font-weight:600}
""",
)

# ---------------------------------------------------------------- 6 jenga of patches
blocks = ["Custom sync script", "Manual price fix", "Retry job", "CSV export", "Hard-coded tier", "Nightly batch",
          "Email approval", "Spreadsheet lookup", "Duplicate SKU map", "Hotfix", "Webhook patch", "Support ticket"]
jh = ""
for r in range(6):
    y = 430 - (r + 1) * 64
    for c in range(2):
        t = blocks[r * 2 + c]
        pulled = (r == 2 and c == 1)
        dx = 130 if pulled else 0
        jh += f'<div class="jb{" pl" if pulled else ""}" style="left:{470 + c * 244 + dx}px;top:{y}px;transform:rotate({(r % 2) * 1.2 - .6}deg)">{t}</div>'
costs = [("clock", "Delays", "longer timelines, higher cost"), ("wrench", "Operational load", "manual fixes, support overhead"),
         ("layers", "Technical debt", "fragile systems, expensive changes")]
ch = "".join(f'<div class="ct" style="top:{60 + i * 110}px"><span>{icon(ic, 22)}</span><div><b>{t}</b><em>{d}</em></div></div>' for i, (ic, t, d) in enumerate(costs))
P(
    "a-tower-of-patches",
    "The hidden cost of failed ERP integrations",
    "Failed integrations pile up as patches",
    "Each workaround holds the last one up, until changing anything feels like pulling a block.",
    f"""
<div class="base"></div>
{jh}
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  {person(1120, 300, "#e8833a", s=.8, arms="forward")}
  <path d="M1080 220 L 1050 220" stroke="#e8833a" stroke-width="10" stroke-linecap="round"/>
</svg>
<div class="bubble" style="left:1150px;top:60px;width:260px">“Can we just add one more tier?”</div>
{ch}
""",
    css="""
.base{position:absolute;left:440px;top:430px;width:550px;height:24px;border-radius:8px;background:#3e3a63}
.jb{position:absolute;width:236px;height:56px;border-radius:8px;background:#f3e3c3;border:2px solid #d9bf8a;display:flex;align-items:center;justify-content:center;font-size:16px;font-weight:600;color:#5b4520}
.jb.pl{background:#ffe1d1;border-color:#e8a96a;box-shadow:0 10px 18px rgba(120,60,20,.15)}
.ct{position:absolute;left:0;width:380px;display:flex;gap:14px;align-items:center}
.ct span{width:46px;height:46px;border-radius:50%;background:var(--red-bg);color:var(--red);display:flex;align-items:center;justify-content:center;flex:none}
.ct b{display:block;font-size:20px;color:var(--ink)}.ct em{font-style:normal;font-size:16px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 7 blueprint before pipes
steps = ["Decide which system owns each piece of data and logic", "Choose where pricing, approvals and reorders live",
         "Keep real-time and customer-facing work off ERP", "Plan the architecture, then build the connections"]
sh = "".join(f'<div class="bs"><i>{k + 1}</i>{t}</div>' for k, t in enumerate(steps))
P(
    "plan-before-pipes",
    "How to avoid ERP integration failure",
    "Draw the plan before you lay the pipes",
    "Start with architecture: who owns what and where workflows live. The integration is the easy part after that.",
    f"""
<div class="bp">
  <div class="lbl" style="color:#cfc7ff">{icon("ruler", 15)} Architecture first</div>
  <svg class="abs" style="left:30px;top:66px" width="600" height="200" viewBox="0 0 600 200" fill="none" stroke="#fff" stroke-width="2.5">
    <rect x="0" y="70" width="150" height="60" rx="8"/><rect x="225" y="70" width="150" height="60" rx="8"/><rect x="450" y="70" width="150" height="60" rx="8"/>
    <path d="M150 100 H 225 M375 100 H 450" stroke-dasharray="6 6"/>
    <g fill="#fff" stroke="none" font-family="Inter" font-size="16" text-anchor="middle"><text x="75" y="96">Ecommerce</text><text x="75" y="116" font-size="13" opacity=".7">experience</text>
    <text x="300" y="96">Workflow layer</text><text x="300" y="116" font-size="13" opacity=".7">logic</text>
    <text x="525" y="96">ERP</text><text x="525" y="116" font-size="13" opacity=".7">data</text></g>
  </svg>
  <div class="bl">{sh}</div>
</div>
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <g transform="translate(900 300)">
    <rect x="0" y="40" width="360" height="40" rx="20" fill="#c9c4e4"/><rect x="40" y="0" width="340" height="40" rx="20" fill="#d6d2e6"/><rect x="20" y="80" width="380" height="40" rx="20" fill="#bcb6da"/>
    {"".join(f'<circle cx="{x}" cy="{y}" r="20" fill="#a39cc8"/><circle cx="{x}" cy="{y}" r="10" fill="#f9f8fe"/>' for x, y in ((380, 20), (360, 60), (400, 100)))}
  </g>
  {person(1180, 290, "#6d5df6", s=.8)}
</svg>
<div class="bubble" style="left:900px;top:90px;width:340px">“Pipes are ready. Where does pricing live again?”</div>
<div class="tag" style="left:900px;top:440px;color:var(--mute);font-weight:500">integration, second</div>
""",
    css="""
.bp{position:absolute;left:0;top:0;width:820px;height:520px;border-radius:20px;padding:22px 30px;background-color:#2f2a7a;background-image:linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px);background-size:28px 28px;color:#fff}
.bp .lbl{display:flex;gap:8px;align-items:center}
.bl{position:absolute;left:30px;right:30px;top:290px;display:flex;flex-direction:column;gap:12px}
.bs{display:flex;gap:12px;align-items:center;font-size:19px}.bs i{font-style:normal;width:30px;height:30px;border-radius:50%;border:2px solid #cfc7ff;display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:700;flex:none}
""",
)
