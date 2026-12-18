import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# Generic architecture in neutral slate; Buyience in purple. Costs are illustrative, in ₹ lakh.
# Note: never name a class .l, .r, .n, .s or .q here (footer / kit classes use them).
SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.rd{background:var(--red-bg);color:var(--red)}.ic.sl{background:#eef0f5;color:#4b5470}.ic.a{background:var(--amber-bg);color:var(--amber)}
.tag{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;white-space:nowrap}
.tag.sl{color:#4b5470}.tag.p{color:var(--p700)}.tag.rd{color:var(--red)}.tag.g{color:var(--green)}.tag.a{color:var(--amber)}
.chip.a{background:var(--amber-bg);color:var(--amber);border:1px solid #f3dc9b}
.chip.sl{background:#eef0f5;color:#4b5470;border:1px solid #dde1ea}
.blk{border-radius:14px;display:flex;align-items:center;gap:10px;font-weight:700;color:var(--ink)}
.fe{background:var(--p50);border:2px solid var(--p300)}
.be{background:#3b4363;border:2px solid #3b4363;color:#fff}
.mini{display:flex;flex-wrap:wrap;gap:6px}
.mini span{font-size:13px;font-weight:600;border-radius:8px;padding:3px 9px}
.fe .mini span{background:#fff;color:var(--p700);border:1px solid var(--p200)}
.be .mini span{background:rgba(255,255,255,.12);color:#dfe3f0}
"""

# ---------------------------------------------------------------- 0 hero: same backend job, different owner of the storefront
fe_items = "".join(f"<span>{t}</span>" for t in ["Themes", "Search", "Cart", "Checkout", "Accounts"])
be_items = "".join(f"<span>{t}</span>" for t in ["Catalogue", "Pricing", "Orders", "Inventory"])
surf = [("globe", "Web"), ("smartphone", "Mobile app"), ("briefcase", "Field sales"), ("handshake", "Partner portal")]
tiles = "".join(f'<div class="tile">{icon(i, 22)}<span>{t}</span></div>' for i, t in surf)
SX = [59, 187, 315, 443]
TY, BY = 162, 330  # tile bottom, backend top  # tile centres in the right panel (4 × 118 + 3 × 10, from 0)
hw = "".join(
    f'<path d="M{x} {TY} L{x} {BY - 8}" stroke="#a07cf5" stroke-width="3" fill="none" stroke-dasharray="7 6"/>'
    f'<circle cx="{x}" cy="{TY}" r="5" fill="#6d5df6"/><rect x="{x - 16}" y="{BY - 12}" width="32" height="14" rx="4" fill="#6d5df6"/>'
    f'<text x="{x}" y="{(TY + BY) // 2 + 4}" text-anchor="middle" font-size="12" font-weight="700" fill="#6d5df6" font-family="JetBrains Mono" paint-order="stroke" stroke="#f9f8fe" stroke-width="8">API</text>'
    for x in SX
)
P(
    "who-owns-the-storefront",
    "Headless vs traditional B2B commerce",
    "Same backend. The question is who builds the front.",
    "The architecture matters less than whether you have front-end engineering capacity.",
    f"""
<div class="pane lp">
  <span class="tag sl">{icon("box", 15)} Traditional</span>
  <div class="unit">
    <div class="blk fe up"><div class="bh">{icon("layout-template", 20)} Storefront</div><div class="mini">{fe_items}</div></div>
    <div class="joint"><i></i><i></i><i></i><i></i></div>
    <div class="blk be dn"><div class="bh">{icon("database", 20)} Commerce backend</div><div class="mini">{be_items}</div></div>
    <div class="vend">One vendor, one system</div>
  </div>
  <div class="ft"><span class="chip g">{icon("shield-check", 16)} Vendor maintains the storefront</span><span class="chip sl">{icon("timer", 16)} Weeks to launch</span></div>
</div>
<div class="mid card">
  <div class="ic p">{icon("user-cog", 26)}</div>
  <b>Who maintains the storefront in two years?</b>
  <small>Name a person or a retained agency with budget. If you can't, the cost of headless has no owner.</small>
</div>
<div class="pane rp">
  <span class="tag p">{icon("blocks", 15)} Headless</span>
  <div class="tiles">{tiles}</div>
  <svg class="hw" width="524" height="340" viewBox="0 0 524 340">{hw}</svg>
  <div class="blk be bb"><div class="bh">{icon("database", 20)} Commerce backend · APIs</div><div class="mini">{be_items}</div></div>
  <div class="ft"><span class="chip a">{icon("wrench", 16)} Your team maintains every front</span><span class="chip sl">{icon("timer", 16)} Months to launch</span></div>
</div>
""",
    css=SHARED + """
.pane{position:absolute;top:0;bottom:0}
.lp{left:0;width:500px}.rp{right:0;width:524px}
.pane>.tag{position:absolute;top:0;left:0}
.unit{position:absolute;top:40px;left:0;right:0;height:418px;display:flex;flex-direction:column;border:2px dashed #c3c8d6;border-radius:22px;padding:16px}
.up,.dn{flex-direction:column;align-items:flex-start;gap:12px;padding:18px 20px}
.up,.dn{flex:1;justify-content:center}
.bh{display:flex;align-items:center;gap:10px;font-size:19px}
.fe .bh{color:var(--p700)}
.joint{height:22px;display:flex;justify-content:space-around;padding:0 40px}
.joint i{width:10px;height:22px;background:#8b93ad;border-radius:2px}
.vend{position:absolute;bottom:-14px;left:50%;transform:translateX(-50%);background:var(--bg);padding:0 12px;font-size:14px;font-weight:600;color:#4b5470;white-space:nowrap}
.ft{position:absolute;left:0;right:0;bottom:0;display:flex;gap:10px;flex-wrap:nowrap}
.ft .chip{font-size:15px;white-space:nowrap}
.mid{position:absolute;left:540px;width:344px;top:124px;height:250px;padding:26px;display:flex;flex-direction:column;gap:14px;border:2px solid var(--p300);box-shadow:0 16px 40px rgba(109,93,246,.14)}
.mid b{font-size:24px;line-height:1.25;color:var(--ink)}
.mid small{font-size:16px;color:var(--mute);line-height:1.45}
.tiles{position:absolute;top:40px;left:0;right:0;display:flex;gap:10px}
.tile{width:118px;height:122px;border-radius:14px;background:var(--p50);border:2px solid var(--p300);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;color:var(--p700)}
.tile span{font-size:14px;font-weight:700;color:var(--ink);white-space:nowrap}
.hw{position:absolute;top:0;left:0}
.bb{position:absolute;left:0;right:0;top:330px;height:128px;justify-content:center;flex-direction:column;align-items:flex-start;gap:10px;padding:14px 20px}
""",
)

# ---------------------------------------------------------------- 1 a spectrum, not two camps
def arch(kind):
    if kind == "trad":
        return '<div class="ab fe2">Storefront</div><div class="ab be2 tight">Backend</div>'
    if kind == "dec":
        return '<div class="ab fe2">Own front end</div><div class="api">API</div><div class="ab be2">Integrated backend</div>'
    if kind == "head":
        return (
            '<div class="row3"><div class="ab fe2 sm">Web</div><div class="ab fe2 sm">App</div><div class="ab fe2 sm">Portal</div></div>'
            '<div class="api">APIs</div><div class="ab be2">Commerce backend</div>'
        )
    return (
        '<div class="row3"><div class="ab fe2 sm">Web</div><div class="ab fe2 sm">App</div><div class="ab fe2 sm">Portal</div></div>'
        '<div class="api">APIs</div><div class="row4"><div class="ab be2 sm">Cart</div><div class="ab be2 sm">Price</div><div class="ab be2 sm">Search</div><div class="ab be2 sm">CMS</div></div>'
    )


BADGE = f'<span class="bdg">{icon("map-pin", 15)} Where a lot of mid-market B2B lands</span>'
stops = [
    ("trad", "Traditional", "Storefront and backend ship together"),
    ("dec", "Decoupled front end", "Own front end, backend stays integrated"),
    ("head", "Headless", "Every front end built against APIs"),
    ("mach", "Composable / MACH", "Backend split into replaceable services"),
]
cards = "".join(
    f'<div class="sc{" hot" if kd == "dec" else ""}" style="left:{k * 364}px">{BADGE if kd == "dec" else ""}<div class="dia">{arch(kd)}</div></div>'
    f'<div class="dot" style="left:{k * 364 + 166}px"></div>'
    f'<div class="lab" style="left:{k * 364}px"><b>{t}</b><small>{d}</small></div>'
    for k, (kd, t, d) in enumerate(stops)
)
P(
    "a-spectrum-not-two-camps",
    "The actual technical difference",
    "A position on a spectrum, not one of two camps",
    "How far you separate the storefront from the backend, and whether you split the backend too.",
    f"""
{cards}
<div class="track"></div>
<div class="arrow"><span>More separation · more freedom · more to build and maintain</span>{icon("arrow-right", 22)}</div>
""",
    css=SHARED + """
.sc{position:absolute;top:14px;width:332px;height:280px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px;box-shadow:0 8px 24px rgba(27,19,64,.05)}
.dia{height:100%;display:flex;flex-direction:column;justify-content:center;gap:12px}
.ab{height:64px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:700}
.ab.sm{flex:1;height:56px;font-size:14px}
.fe2{background:var(--p50);border:2px solid var(--p300);color:var(--p700)}
.be2{background:#3b4363;color:#fff}
.tight{margin-top:-8px;border-top:2px solid #8b93ad}
.row3,.row4{display:flex;gap:8px}
.api{align-self:center;font:700 12px var(--mono);color:#6d5df6;border:2px dashed var(--p400);border-radius:999px;padding:2px 12px;background:#fff}
.track{position:absolute;left:166px;right:${166}px;top:337px;height:6px;border-radius:3px;background:linear-gradient(90deg,#c3c8d6,#6d5df6)}
.dot{position:absolute;top:325px;width:30px;height:30px;margin-left:-15px;border-radius:50%;background:#fff;border:5px solid #6d5df6;z-index:2}
.lab{position:absolute;top:372px;width:332px;text-align:center;display:flex;flex-direction:column;gap:4px}
.lab b{font-size:21px;color:var(--ink)}.lab small{font-size:16px;color:var(--mute)}
.arrow{position:absolute;left:0;right:0;bottom:0;height:44px;display:flex;align-items:center;justify-content:center;gap:12px;font-size:17px;font-weight:600;color:#4b5470;background:#fff;border:1px solid var(--line);border-radius:999px}
.arrow svg{color:var(--p700)}
.sc.hot{border:3px solid var(--amber)}
.bdg{position:absolute;top:-15px;left:50%;transform:translateX(-50%);white-space:nowrap;background:var(--amber-bg);color:var(--amber);border:1px solid #f3dc9b;border-radius:999px;padding:3px 12px;font-size:14px;font-weight:700;display:flex;gap:6px;align-items:center}
.band{position:absolute;left:150px;width:396px;top:244px;height:20px;border-top:3px solid var(--amber);border-left:3px solid var(--amber);border-right:3px solid var(--amber);border-radius:10px 10px 0 0}
.band span{position:absolute;top:-16px;left:50%;transform:translateX(-50%);white-space:nowrap;background:var(--amber-bg);color:var(--amber);border:1px solid #f3dc9b;border-radius:999px;padding:3px 12px;font-size:14px;font-weight:700;display:flex;gap:6px;align-items:center}
""".replace("${166}", "166"),
)

# ---------------------------------------------------------------- 2 one backend, many surfaces
left = [("globe", "Web storefront", "buyers.yourco.in"), ("smartphone", "Mobile app", "Reorder on site"), ("briefcase", "Field sales tool", "Rep at the counter")]
right = [("handshake", "Partner portal", "Dealer pricing"), ("plug", "Procurement punchout", "Buyer's own system")]
LY, RY = [10, 200, 390], [100, 300]
sl = "".join(
    f'<div class="sf" style="left:0;top:{y}px"><div class="ic p">{icon(i, 24)}</div><div><b>{t}</b><small>{d}</small></div><span class="rel mono">v{3 + k}.{k * 2}</span></div>'
    for k, ((i, t, d), y) in enumerate(zip(left, LY))
)
sr = "".join(
    f'<div class="sf" style="right:0;top:{y}px"><div class="ic p">{icon(i, 24)}</div><div><b>{t}</b><small>{d}</small></div><span class="rel mono">v{2 + k}.{k + 1}</span></div>'
    for k, ((i, t, d), y) in enumerate(zip(right, RY))
)
wires = "".join(
    f'<path d="M340 {y + 60} C440 {y + 60} 420 {260} 512 {260 - 60 + k * 60}" stroke="#a07cf5" stroke-width="3" fill="none"/><circle cx="340" cy="{y + 60}" r="6" fill="#6d5df6"/>'
    for k, y in enumerate(LY)
) + "".join(
    f'<path d="M1084 {y + 60} C984 {y + 60} 1004 260 912 {230 + k * 60}" stroke="#a07cf5" stroke-width="3" fill="none"/><circle cx="1084" cy="{y + 60}" r="6" fill="#6d5df6"/>'
    for k, y in enumerate(RY)
)
P(
    "one-backend-many-surfaces",
    "What headless genuinely gives you",
    "One backend, every surface you sell through",
    "Each front end consumes the same APIs and ships on its own release cycle.",
    f"""
<svg class="wz" width="1424" height="520" viewBox="0 0 1424 520">{wires}</svg>
{sl}{sr}
<div class="hub">
  <span class="tag" style="color:#c9cee0">{icon("database", 15)} Commerce backend</span>
  <div class="apis">{"".join(f'<span class="mono">/{t}</span>' for t in ["catalogue", "prices", "orders", "inventory"])}</div>
  <div class="relb"><span class="mono">v8.1</span> backend deploys on its own schedule</div>
</div>
<div class="note">{icon("git-branch", 16)} Front-end changes don't wait for a backend deploy, and the other way round</div>
""",
    css=SHARED + """
.wz{position:absolute;inset:0}
.sf{position:absolute;width:340px;height:120px;background:#fff;border:2px solid var(--p300);border-radius:18px;padding:18px;display:flex;align-items:center;gap:14px}
.sf b{display:block;font-size:19px;color:var(--ink)}.sf small{font-size:15px;color:var(--mute)}
.rel{position:absolute;top:-12px;right:14px;font-size:12px;font-weight:700;color:var(--p700);background:var(--p100);border-radius:999px;padding:2px 9px}
.hub{position:absolute;left:512px;width:400px;top:150px;height:220px;background:#3b4363;border-radius:22px;padding:22px;display:flex;flex-direction:column;gap:16px;box-shadow:0 18px 40px rgba(27,19,64,.18)}
.apis{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.apis span{font-size:16px;font-weight:600;color:#fff;background:rgba(255,255,255,.12);border-radius:10px;padding:8px 12px}
.relb{font-size:14px;color:#c9cee0}.relb span{color:#fff;background:rgba(255,255,255,.16);border-radius:999px;padding:1px 8px;margin-right:6px}
.note{position:absolute;left:392px;width:640px;white-space:nowrap;bottom:0;display:flex;gap:8px;align-items:center;justify-content:center;text-align:center;font-size:15px;font-weight:600;color:#4b5470;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 14px}
""",
)

# ---------------------------------------------------------------- 3 iceberg: you now own the front end
below = [
    "Category pages", "Search", "Faceted navigation", "Cart", "Checkout", "Account management",
    "SEO handling", "Structured data", "Accessibility", "Image optimisation", "Internationalisation",
    "Dependency patches", "Framework upgrades", "Performance regressions",
]
pills = "".join(f"<span>{t}</span>" for t in below)
vendors = [("server", "Hosting"), ("search", "Search service"), ("file-text", "CMS"), ("users", "Agency"), ("database", "Backend vendor")]
vrows = "".join(f'<div class="vr">{icon(i, 18)}<span>{t}</span><em>contract</em></div>' for i, t in vendors)
P(
    "you-own-the-front-end",
    "What headless costs",
    "The APIs are the tip. The storefront is yours.",
    "Everything a traditional platform ships built and maintained becomes your backlog.",
    f"""
<svg class="berg" width="960" height="520" viewBox="0 0 960 520">
  <rect x="0" y="150" width="960" height="370" rx="22" fill="#eceaf9"/><rect x="0" y="150" width="960" height="30" fill="#eceaf9"/>
  <path d="M0 150 Q40 140 80 150 T160 150 T240 150 T320 150 T400 150 T480 150 T560 150 T640 150 T720 150 T800 150 T880 150 T960 150" stroke="#a9a2dd" stroke-width="3" fill="none"/>
  <path d="M330 150 L420 46 L470 70 L520 22 L610 150 Z" fill="#fff" stroke="#b39bf7" stroke-width="3" stroke-linejoin="round"/>
  <path d="M330 150 L170 190 L90 320 L150 470 L420 512 L760 480 L880 330 L820 200 L610 150 Z" fill="#f8f7ff" stroke="#b39bf7" stroke-width="3" stroke-linejoin="round" opacity=".96"/>
</svg>
<div class="tip"><b class="mono">APIs</b></div><span class="tag p tipl">{icon("plug", 15)} From the vendor</span><svg class="tipw" width="110" height="50" viewBox="0 0 110 50"><path d="M6 6 L96 40" stroke="#a07cf5" stroke-width="2"/><circle cx="96" cy="40" r="4" fill="#6d5df6"/></svg>
<div class="under">
  <span class="tag rd">{icon("wrench", 15)} Now your build and your maintenance</span>
  <div class="pills">{pills}</div>
</div>
<div class="who card">
  <span class="tag a">{icon("phone-call", 15)} More moving parts</span>
  <b>Something breaks at checkout. Who do you call?</b>
  {vrows}
</div>
""",
    css=SHARED + """
.berg{position:absolute;left:0;top:0}
.tip{position:absolute;left:376px;top:96px;width:190px;display:flex;justify-content:center}.tip b{font-size:28px;color:var(--p700)}
.tipl{position:absolute;left:150px;top:22px}.tipw{position:absolute;left:300px;top:34px}
.under{position:absolute;left:150px;width:680px;top:196px;display:flex;flex-direction:column;align-items:center;gap:16px}
.pills{display:flex;flex-wrap:wrap;justify-content:center;gap:10px}
.pills span{font-size:16px;font-weight:600;color:var(--ink);background:#fff;border:1px solid var(--red-line);border-radius:999px;padding:7px 14px;box-shadow:0 2px 6px rgba(229,72,77,.06)}
.who{position:absolute;right:0;top:0;bottom:0;width:420px;padding:24px;display:flex;flex-direction:column;gap:12px}
.who b{font-size:21px;line-height:1.3;color:var(--ink);margin-bottom:4px}
.vr{flex:1;display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:12px;padding:0 14px;color:#4b5470}
.vr span{font-size:17px;font-weight:600;color:var(--ink)}
.vr em{margin-left:auto;font-style:normal;font-size:12px;font-weight:700;color:var(--amber);background:var(--amber-bg);border-radius:999px;padding:2px 9px}
""",
)

# ---------------------------------------------------------------- 4 cost profiles over 36 months (₹ lakh, illustrative)
X0, X1, Y0, Y1, YMAX = 70, 760, 470, 30, 120
X = lambda m: X0 + m / 36 * (X1 - X0)  # noqa: E731
Y = lambda v: Y0 - v / YMAX * (Y0 - Y1)  # noqa: E731
trad = lambda m: 3 + 1.15 * m  # noqa: E731
quoted = lambda m: 30 + 1.0 * m  # noqa: E731
actual = lambda m: 30 + 2.2 * m + (8 if m >= 18 else 0)  # noqa: E731
assert round(trad(36), 1) == 44.4 and quoted(36) == 66 and round(actual(36), 1) == 117.2


def pts(f, a=0, b=36):
    return " ".join(f"{X(m):.1f},{Y(f(m)):.1f}" for m in range(a, b + 1))


gap_poly = " ".join(f"{X(m):.1f},{Y(actual(m)):.1f}" for m in range(0, 18)) + f" {X(17.99):.1f},{Y(actual(17.99)):.1f} {X(18):.1f},{Y(actual(18)):.1f} " + " ".join(
    f"{X(m):.1f},{Y(actual(m)):.1f}" for m in range(18, 37)
) + " " + " ".join(f"{X(m):.1f},{Y(quoted(m)):.1f}" for m in range(36, -1, -1))
grid = "".join(
    f'<line x1="{X0}" x2="{X1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#ebe9f5"/><text x="{X0 - 12}" y="{Y(v) + 5:.1f}" text-anchor="end" font-size="14" fill="#9a97b5">{v}</text>'
    for v in (0, 30, 60, 90, 120)
) + "".join(
    f'<text x="{X(m):.1f}" y="{Y0 + 26}" text-anchor="middle" font-size="14" fill="#9a97b5">{"Month " if m == 0 else ""}{m}</text>' for m in (0, 6, 12, 18, 24, 30, 36)
)
P(
    "cost-profiles-differ-in-shape",
    "Where the costs actually land",
    "The build gets quoted. The upkeep usually doesn't.",
    "Three-year running cost of a comparable storefront, ₹ lakh. Headless carries two ongoing costs, not one.",
    f"""
<div class="chart card">
<svg width="960" height="520" viewBox="0 0 960 520">
  {grid}
  <text x="{X0}" y="18" font-size="13" font-weight="700" fill="#6b6890" letter-spacing="1">CUMULATIVE ₹ LAKH</text>
  <polygon points="{gap_poly}" fill="#fde8e9" opacity=".9"/>
  <polyline points="{pts(quoted)}" fill="none" stroke="#a07cf5" stroke-width="3" stroke-dasharray="8 6"/>
  <polyline points="{pts(actual, 0, 17)} {X(17.99):.1f},{Y(actual(17.99)):.1f} {X(18):.1f},{Y(actual(18)):.1f} {pts(actual, 18, 36)}" fill="none" stroke="#6d5df6" stroke-width="5" stroke-linejoin="round"/>
  <polyline points="{pts(trad)}" fill="none" stroke="#4b5470" stroke-width="5"/>
  <line x1="{X(18):.1f}" x2="{X(18):.1f}" y1="{Y1}" y2="{Y0}" stroke="#e5484d" stroke-width="2" stroke-dasharray="5 5"/>
  <circle cx="{X(36):.1f}" cy="{Y(actual(36)):.1f}" r="7" fill="#6d5df6"/><circle cx="{X(36):.1f}" cy="{Y(quoted(36)):.1f}" r="6" fill="#fff" stroke="#a07cf5" stroke-width="3"/><circle cx="{X(36):.1f}" cy="{Y(trad(36)):.1f}" r="7" fill="#4b5470"/>
</svg>
<div class="end" style="top:{Y(actual(36)) - 16:.0f}px"><b style="color:var(--p700)">₹117 L</b>headless, actual</div>
<div class="end" style="top:{Y(quoted(36)) - 16:.0f}px"><b style="color:var(--p500)">₹66 L</b>as quoted</div>
<div class="end" style="top:{Y(trad(36)) - 16:.0f}px"><b style="color:#4b5470">₹44 L</b>traditional</div>
<div class="m18" style="left:{X(18) - 300:.0f}px">Month 18: breaking framework release, original developer gone</div>
<div class="gapl" style="left:{X(24):.0f}px;top:{(Y(actual(26)) + Y(quoted(26))) / 2 - 14:.0f}px">Maintenance nobody quoted</div>
</div>
<div class="side">
  <div class="kc card"><span class="tag p">{icon("file-check", 15)} In the proposal</span><b>₹30 L build</b><small>plus ₹1 L a month backend subscription</small></div>
  <div class="kc card bad"><span class="tag rd">{icon("file-x", 15)} Rarely in the proposal</span><b>₹1.2 L a month</b><small>front-end upkeep, plus ₹8 L when the builder leaves</small></div>
  <div class="kc card"><span class="tag sl">{icon("box", 15)} Traditional</span><b>₹3 L setup</b><small>₹1.15 L a month; the cost is theming constraint</small></div>
</div>
""",
    css=SHARED + """
.chart{position:absolute;left:0;top:0;width:1000px;height:520px;padding:0 20px}
.chart svg{position:absolute;left:20px;top:0}
.end{position:absolute;left:800px;font-size:14px;color:var(--mute);white-space:nowrap;display:flex;flex-direction:column;line-height:1.2}
.end b{font-size:20px;font-weight:800}
.m18{position:absolute;top:44px;width:300px;font-size:14px;font-weight:600;color:var(--red);text-align:right;padding-right:12px;line-height:1.3}
.gapl{position:absolute;font-size:14px;font-weight:700;color:var(--red);white-space:nowrap}
.side{position:absolute;right:0;top:0;bottom:0;width:390px;display:flex;flex-direction:column;gap:14px}
.kc{flex:1;padding:18px 22px;display:flex;flex-direction:column;justify-content:center;gap:6px}
.kc b{font-size:28px;font-weight:800;color:var(--ink)}.kc small{font-size:15px;color:var(--mute)}
.kc.bad{border:2px solid var(--red-line);background:#fffafa}
""",
)

# ---------------------------------------------------------------- 5 who should choose which
COLS = ["One web storefront", "Two or three surfaces", "Web, app, field tool, portal"]
ROWS = ["In-house front-end team", "One developer or a retained agency", "No front-end developer"]
CELL = [
    [("mid", "Decoupled, or headless if themes block you"), ("hd", "Headless"), ("hd", "Headless")],
    [("tr", "Traditional"), ("mid", "Lightly decoupled"), ("mid", "API-first, decouple the busy surfaces")],
    [("tr", "Traditional"), ("tr", "Traditional, or API-first with a default storefront"), ("mid", "Staff it first, then decouple")],
]
cells = ""
for r, row in enumerate(CELL):
    for c, (k, t) in enumerate(row):
        mark = '<em class="most">' + icon("map-pin", 14) + " Most SMB distributors</em>" if (r, c) == (2, 0) else ""
        cells += f'<div class="cl {k}" style="grid-row:{r + 1};grid-column:{c + 1}"><span>{t}</span>{mark}</div>'
P(
    "who-should-choose-which",
    "Who should choose which",
    "Capacity and surfaces decide it, not fashion",
    "Where you sit depends on who can build front ends and how many you actually need.",
    f"""
<div class="ylab">{icon("users", 16)} Front-end engineering capacity</div>
<div class="rlabs">{"".join(f"<span>{t}</span>" for t in ROWS)}</div>
<div class="grid">{cells}</div>
<div class="clabs">{"".join(f"<span>{t}</span>" for t in COLS)}</div>
<div class="xlab">Surfaces you deliver to {icon("arrow-right", 16)}</div>
<div class="tips">
  <div class="tp card"><span class="tag p">{icon("arrow-up-right", 15)} Tips it to headless</span><ul><li>Front-end engineers already on staff</li><li>Several surfaces from one backend</li><li>A buying flow themes can't express</li><li>Replaceable parts, by strategy</li></ul></div>
  <div class="tp card"><span class="tag sl">{icon("arrow-down-left", 15)} Tips it to traditional</span><ul><li>Launch in weeks</li><li>A conventional catalogue and flow</li><li>Engineering time better spent on integrations</li></ul></div>
</div>
""",
    css=SHARED + """
.ylab{position:absolute;left:0;top:0;font-size:14px;font-weight:700;color:var(--mute);display:flex;gap:6px;align-items:center;letter-spacing:.04em}
.rlabs{position:absolute;left:0;top:34px;width:190px;height:400px;display:grid;grid-template-rows:repeat(3,1fr);gap:10px}
.rlabs span{display:flex;align-items:center;font-size:16px;font-weight:600;color:var(--ink);line-height:1.3}
.grid{position:absolute;left:200px;top:34px;width:780px;height:400px;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);gap:10px}
.cl{position:relative;border-radius:16px;display:flex;align-items:center;justify-content:center;text-align:center;padding:12px 16px;font-size:17px;font-weight:700;line-height:1.3}
.cl.tr{background:#eef0f5;color:#3b4363;border:2px solid #dde1ea}
.cl.mid{background:var(--p50);color:var(--p700);border:2px solid var(--p200)}
.cl.hd{background:var(--p600);color:#fff}
.most{position:absolute;top:-13px;left:50%;transform:translateX(-50%);white-space:nowrap;font-style:normal;font-size:13px;font-weight:700;color:var(--amber);background:var(--amber-bg);border:1px solid #f3dc9b;border-radius:999px;padding:2px 10px;display:flex;gap:5px;align-items:center}
.cl:has(.most){border:3px solid var(--amber)}
.clabs{position:absolute;left:200px;top:444px;width:780px;display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.clabs span{text-align:center;font-size:16px;font-weight:600;color:var(--ink)}
.xlab{position:absolute;left:200px;width:780px;bottom:0;display:flex;justify-content:center;gap:6px;align-items:center;font-size:14px;font-weight:700;color:var(--mute);letter-spacing:.04em}
.tips{position:absolute;right:0;top:34px;width:400px;height:400px;display:flex;flex-direction:column;gap:14px}
.tp{flex:1;padding:20px 22px;display:flex;flex-direction:column;gap:10px}
.tp ul{list-style:none;display:flex;flex-direction:column;gap:8px}
.tp li{font-size:17px;color:var(--ink);padding-left:18px;position:relative}
.tp li:before{content:"";position:absolute;left:0;top:10px;width:8px;height:8px;border-radius:50%;background:var(--p400)}
""",
)

# ---------------------------------------------------------------- 6 four questions worksheet
QS = [
    ("Who maintains the storefront in two years?", "Not named yet", "rd", "A risk with no mitigation"),
    ("What specifically can't your theming do?", "It looks dated", "a", "That's a redesign, not a replatform"),
    ("How many surfaces do you deliver to?", "One web storefront", "a", "A weak case for headless"),
    ("What's your realistic launch deadline?", "10 weeks, team of two", "rd", "Constrains the choice on its own"),
]
qrows = "".join(
    f'<div class="qrow"><span class="qn">{k + 1}</span><div class="qq"><b>{q}</b><div class="ans">{icon("pen-line", 16)}<span>{a}</span></div></div>'
    f'<span class="chip {c}">{icon("circle-alert" if c == "a" else "circle-x", 15)} {m}</span></div>'
    for k, (q, a, c, m) in enumerate(QS)
)
P(
    "four-questions-not-architecture",
    "How to decide without the architecture debate",
    "Four questions, none of them about architecture",
    "Answer them honestly for your own business before anyone draws a diagram.",
    f"""
<div class="sheet card">
  <div class="sh"><span class="tag sl">{icon("clipboard-list", 15)} Platform decision worksheet</span><span class="mono co">Example distributor</span></div>
  {qrows}
</div>
<div class="verdict card">
  <span class="tag p">{icon("gauge", 15)} Case for headless</span>
  <div class="meter">{"".join('<i></i>' for _ in range(4))}</div>
  <div class="sc0">0 of 4</div>
  <div class="cks">{"".join(f'<div class="ck">{icon("x", 16)}<span>{t}</span></div>' for t in ["A named maintainer", "A blocked requirement", "Several surfaces", "Time to build"])}</div>
  <div class="stamp">Start integrated.<br>Decouple later if it's real.</div>
</div>
""",
    css=SHARED + """
.sheet{position:absolute;left:0;top:0;bottom:0;width:964px;padding:20px 24px;display:flex;flex-direction:column;gap:8px}
.sh{display:flex;justify-content:space-between;align-items:center;padding-bottom:6px;border-bottom:1px solid var(--line)}
.co{font-size:14px;color:var(--faint)}
.qrow{flex:1;display:flex;align-items:center;gap:16px;border-bottom:1px dashed #e6e4f2}
.qrow:last-child{border-bottom:0}
.qn{width:36px;height:36px;border-radius:10px;background:var(--p100);color:var(--p700);font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}
.qq{flex:1;display:flex;flex-direction:column;gap:6px}
.qq b{font-size:19px;color:var(--ink)}
.ans{display:flex;gap:8px;align-items:center;color:var(--p600);font-size:17px;font-weight:600;font-style:italic;border-bottom:2px solid var(--p200);width:fit-content;padding:0 6px 2px 0}
.qrow .chip{font-size:15px;white-space:nowrap;flex:none}
.chip.rd{background:var(--red-bg);color:var(--red);border:1px solid var(--red-line)}
.verdict{position:absolute;right:0;top:0;bottom:0;width:420px;padding:22px 26px 26px;display:flex;flex-direction:column;align-items:center;gap:12px}
.verdict .tag{align-self:flex-start}
.meter{display:flex;gap:10px;margin-top:6px}
.meter i{width:66px;height:22px;border-radius:6px;background:#eceaf5;border:2px dashed #d6d2ea}
.sc0{font-size:40px;font-weight:800;color:var(--ink);margin-top:-6px}
.cks{width:100%;display:flex;flex-direction:column;gap:8px}
.ck{display:flex;gap:10px;align-items:center;font-size:16px;color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:7px 12px}.ck svg{color:var(--red)}
.stamp{margin-top:auto;transform:rotate(-3deg);border:4px solid var(--p600);color:var(--p700);border-radius:16px;padding:18px 22px;font-size:24px;font-weight:800;line-height:1.25;text-align:center;background:var(--p50)}
""",
)

# ---------------------------------------------------------------- 7 polished storefront on a cracked foundation
layers = [
    ("calculator", "Pricing", "Lives in a spreadsheet"),
    ("file-text", "Quoting", "Reps build quotes by hand"),
    ("warehouse", "Inventory", "Stock checked by asking"),
]
crack = '<svg class="crk" width="120" height="70" viewBox="0 0 120 70"><path d="M10 0 L30 24 L22 36 L48 52 L40 70" stroke="#e5484d" stroke-width="3" fill="none"/><path d="M30 24 L58 20" stroke="#e5484d" stroke-width="2" fill="none"/></svg>'
lay = "".join(
    f'<div class="ly">{icon(i, 22)}<b>{t}</b><span>{d}</span>{crack.replace("class=\"crk\"", f"class=\"crk\" style=\"right:{x}px\"")}</div>' for (i, t, d), x in zip(layers, (40, 150, 80))
)
drivers = [("Pricing accuracy", 92, "p"), ("Quote speed", 86, "p"), ("Inventory visibility", 78, "p"), ("Negotiation", 72, "p"), ("Storefront rendering", 22, "sl")]
bars = "".join(
    f'<div class="dv"><span>{n}</span><div class="tr"><i class="{c}" style="width:{w}%"></i></div></div>' for n, w, c in drivers
)
P(
    "storefront-on-a-cracked-foundation",
    "What matters more for B2B distributors",
    "A beautiful front on a spreadsheet foundation",
    "For most distributors, deals turn on pricing, quote speed and stock, not on how a page renders.",
    f"""
<div class="bld">
  <div class="front">
    <div class="awn"></div>
    <div class="win2">
      <div class="gl"><span>{icon("sparkles", 18)} New headless storefront</span><small>Custom framework · fast pages · months of build</small></div>
    </div>
  </div>
  {lay}
</div>
<div class="drv card">
  <span class="tag p">{icon("trophy", 15)} Where B2B deals are won or lost</span>
  {bars}
  <small class="nt">Relative weight, illustrative</small>
</div>
""",
    css=SHARED + """
.bld{position:absolute;left:0;top:0;bottom:0;width:820px;display:flex;flex-direction:column}
.front{height:210px;position:relative;background:#fff;border:2px solid var(--p300);border-radius:22px 22px 0 0;padding:34px 30px 18px;box-shadow:0 18px 40px rgba(109,93,246,.12)}
.awn{position:absolute;left:24px;right:24px;top:0;height:20px;background:repeating-linear-gradient(90deg,var(--p500) 0 40px,var(--p200) 40px 80px);border-radius:0 0 12px 12px}
.win2{height:100%;border-radius:14px;background:linear-gradient(135deg,#f3f1fd,#e3dcfd 60%,#f7f5ff);border:2px solid var(--p200);display:flex;align-items:center;justify-content:center}
.gl{display:flex;flex-direction:column;align-items:center;gap:6px}
.gl span{display:flex;gap:8px;align-items:center;font-size:24px;font-weight:800;color:var(--p700)}
.gl small{font-size:15px;color:var(--mute)}
.ly{position:relative;flex:1;display:flex;align-items:center;gap:14px;padding:0 26px;background:#eef0f5;border:2px solid #d6dae5;border-top:0;color:#4b5470;overflow:hidden}
.ly:last-child{border-radius:0 0 18px 18px}
.ly b{font-size:20px;color:var(--ink);width:120px}.ly span{font-size:18px;color:var(--red);font-weight:600}
.crk{position:absolute;right:60px;top:10px;opacity:.9}
.drv{position:absolute;right:0;top:0;bottom:0;width:560px;padding:24px 26px;display:flex;flex-direction:column;gap:14px}
.dv{flex:1;display:flex;flex-direction:column;justify-content:center;gap:8px}
.dv span{font-size:18px;font-weight:600;color:var(--ink)}
.tr{height:18px;border-radius:9px;background:#f0eef8}
.tr i{display:block;height:100%;border-radius:9px}.tr i.p{background:var(--grad)}.tr i.sl{background:#b7bdcf}
.nt{font-size:13px;color:var(--faint);text-align:right}
""",
)

# ---------------------------------------------------------------- 8 Buyience: API-first with a storefront included
apis = ["Commerce", "Pricing", "Quoting", "Orders"]
P(
    "start-integrated-decouple-later",
    "Where Buyience sits",
    "Start with the storefront, keep the APIs open",
    "Nova Core is API-first and ships a usable B2B storefront, so a custom front end is optional.",
    f"""
<div class="now">
  <span class="tag g">{icon("rocket", 15)} Day one · no front-end team needed</span>
  <div class="sfm">
    <div class="wb2"><i></i><i></i><i></i><span>B2B storefront</span></div>
    <div class="sfb">
      <div class="srch">{icon("search", 16)} M12 hex bolt</div>
      <div class="pl"><b>M12 × 50 hex bolt</b><span class="mono">₹3.90</span><em>Your price</em></div>
      <div class="pl"><b>M12 nyloc nut</b><span class="mono">₹1.20</span><em>Your price</em></div>
      <div class="pl"><b>M12 flat washer</b><span class="mono">₹0.40</span><em>Your price</em></div>
      <div class="btn">{icon("file-text", 15)} Request quote</div>
    </div>
  </div>
</div>
<div class="later">
  <span class="tag p">{icon("clock", 15)} Later · only if the need is real</span>
  <div class="slot">
    {"".join(f'<div class="opt">{icon(i, 22)}<span>{t}</span></div>' for i, t in [("smartphone", "Mobile app"), ("briefcase", "Field sales tool"), ("layout-template", "Custom front end")])}
    <small>Your build, against the same APIs</small>
  </div>
</div>
<svg class="cn" width="1424" height="80" viewBox="0 0 1424 80">
  <path d="M330 0 L330 80" stroke="#6d5df6" stroke-width="5"/>
  <path d="M1080 0 L1080 80" stroke="#a07cf5" stroke-width="4" stroke-dasharray="9 7"/>
</svg>
<div class="core">
  <span class="cb">{icon("cpu", 22)} Nova Core</span>
  {"".join(f'<span class="ap mono">/{a.lower()}</span>' for a in apis)}
  <span class="af">API-first</span>
</div>
""",
    css=SHARED + """
.now{position:absolute;left:0;top:0;width:660px;height:340px;display:flex;flex-direction:column;gap:12px}
.later{position:absolute;right:0;top:0;width:690px;height:340px;display:flex;flex-direction:column;gap:12px}
.sfm{flex:1;background:#fff;border:2px solid var(--p300);border-radius:18px;overflow:hidden;box-shadow:0 14px 34px rgba(27,19,64,.08);display:flex;flex-direction:column}
.wb2{display:flex;align-items:center;gap:7px;background:#f1f2f6;padding:10px 16px;font-size:14px;color:var(--mute)}
.wb2 i{width:11px;height:11px;border-radius:50%;background:#c3c8d6}.wb2 span{margin-left:10px}
.sfb{flex:1;padding:14px 18px;display:flex;flex-direction:column;gap:9px}
.srch{display:flex;gap:8px;align-items:center;font-size:15px;color:var(--mute);border:1px solid var(--line);border-radius:10px;padding:7px 12px}
.pl{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:10px;padding:9px 14px}
.pl b{font-size:16px;color:var(--ink)}.pl span{margin-left:auto;font-size:17px;font-weight:700;color:var(--ink)}
.pl em{font-style:normal;font-size:12px;font-weight:700;color:var(--green);background:var(--green-bg);border-radius:999px;padding:2px 8px}
.btn{align-self:flex-end;display:flex;gap:6px;align-items:center;background:var(--p700);color:#fff;font-size:15px;font-weight:700;border-radius:10px;padding:8px 16px}
.slot{flex:1;border:3px dashed var(--p300);border-radius:18px;background:rgba(243,241,253,.5);display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:14px;padding:20px;align-content:center}
.opt{width:190px;height:150px;border-radius:14px;background:#fff;border:2px dashed var(--p300);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:var(--p600)}
.opt span{font-size:16px;font-weight:700;color:var(--ink)}
.slot small{width:100%;text-align:center;font-size:15px;color:var(--mute)}
.cn{position:absolute;left:0;top:340px}
.core{position:absolute;left:0;right:0;bottom:0;height:100px;border-radius:22px;background:linear-gradient(90deg,#5b3fd9,#7c5cf0);display:flex;align-items:center;gap:14px;padding:0 28px;box-shadow:0 18px 40px rgba(109,93,246,.25)}
.cb{display:flex;gap:10px;align-items:center;font-size:24px;font-weight:800;color:#fff;margin-right:14px}
.ap{font-size:17px;font-weight:600;color:#fff;background:rgba(255,255,255,.16);border-radius:10px;padding:8px 14px}
.af{margin-left:auto;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#e8e0ff}
""",
)
