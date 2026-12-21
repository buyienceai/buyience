"""Infographics for 'The real cost of headless commerce for B2B companies'.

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
"""


def P(name, eyebrow, title, sub, stage, foot="Illustrative example", css=""):
    page(D, name, eyebrow, title, sub, stage, foot, BASE + css)


def person(x, y, shirt="#6d5df6", skin="#f2c9a5", hair="#2c2350", s=1.0, arms="down", flip=False):
    p = (f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
         f'<path d="M-14 0 L-10 -58 M14 0 L10 -58" stroke="#3b3466" stroke-width="10" stroke-linecap="round"/>'
         f'<rect x="-22" y="-120" width="44" height="66" rx="18" fill="{shirt}"/>'
         f'<circle cx="0" cy="-142" r="20" fill="{skin}"/>'
         f'<path d="M-20 -146 Q-18 -166 0 -164 Q18 -166 20 -146 Q10 -156 -20 -146Z" fill="{hair}"/>')
    if arms == "up":
        p += f'<path d="M-18 -110 L-34 -150 M18 -110 L34 -150" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/>'
    elif arms == "forward":
        p += f'<path d="M-18 -106 L-26 -66 M18 -106 L48 -96" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/>'
    else:
        p += f'<path d="M-18 -106 L-26 -66 M18 -106 L26 -66" stroke="{shirt}" stroke-width="11" stroke-linecap="round"/>'
    return p + "</g>"


# ---------------------------------------------------------------- 0 hero: shiny car body on a hoist, engine parts on the floor
parts = [("Pricing logic", 70, 410, -4), ("Quote approvals", 300, 432, 3), ("Reordering", 560, 410, -2),
         ("ERP sync", 800, 430, 4), ("Customer rules", 1030, 412, -3)]
ph = "".join(f'<div class="pt" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{icon("cog", 18)} {t}</div>' for t, x, y, r in parts)
P(
    "the-body-without-the-engine",
    "The real cost of headless commerce",
    "Headless shifts complexity. It doesn't remove it.",
    "You get a beautiful, flexible frontend. The B2B engine underneath is yours to build.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <rect x="330" y="150" width="20" height="250" fill="#8c86b8"/><rect x="1080" y="150" width="20" height="250" fill="#8c86b8"/>
  <rect x="300" y="390" width="830" height="14" rx="6" fill="#6b6890"/>
  <rect x="330" y="214" width="770" height="14" rx="6" fill="#b8b3d6"/>
  <path d="M370 210 C 380 150, 450 120, 560 110 L 640 60 C 700 30, 860 30, 930 70 L 1010 112 C 1050 118, 1070 150, 1066 210 Z" fill="#8662f2"/>
  <path d="M660 70 C 720 46, 840 46, 900 78 L 930 108 L 640 108 Z" fill="#c9b8fa"/>
  <path d="M780 52 V 108" stroke="#8662f2" stroke-width="8"/>
  <path d="M390 170 H 1050" stroke="#a990f7" stroke-width="4"/>
  <circle cx="1040" cy="150" r="10" fill="#fff3b8"/>
  <circle cx="470" cy="214" r="40" fill="#f9f8fe" stroke="#d6d2e6" stroke-width="3" stroke-dasharray="6 6"/>
  <circle cx="950" cy="214" r="40" fill="#f9f8fe" stroke="#d6d2e6" stroke-width="3" stroke-dasharray="6 6"/>
  <rect x="0" y="470" width="1424" height="10" fill="#e8e5f6"/>
  {person(1260, 470, "#e8833a", s=.9)}
</svg>
<div class="lab">{icon("sparkles", 16)} Headless frontend: fast, flexible, looks great</div>
{ph}
<div class="bubble" style="left:1150px;top:180px;width:250px">“So who builds the engine?”</div>
""",
    css="""
.lab{position:absolute;left:520px;top:0;display:flex;gap:8px;align-items:center;font-size:17px;font-weight:700;color:var(--p700)}
.pt{position:absolute;display:flex;gap:8px;align-items:center;background:#fff;border:2px dashed #c9c4e4;border-radius:12px;padding:8px 14px;font-size:17px;font-weight:600;color:var(--ink)}.pt svg{color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 1 price tag with tags tied on
extra = [("ERP and system integrations", 300, 250, -8), ("Pricing, approvals, reordering", 520, 330, 5), ("Ongoing maintenance", 760, 260, -4),
         ("Infrastructure and hosting", 980, 340, 6), ("Developer time for every change", 1180, 250, -6)]
eh = ""
string = "M220 170 "
for t, x, y, r in extra:
    string += f"Q {x - 60} {y + 60}, {x + 30} {y + 4} "
    eh += (f'<div class="et" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">'
           f'<svg width="200" height="96" viewBox="0 0 200 96"><path d="M34 0 H 200 V 96 H 34 L 0 48 Z" fill="#fff" stroke="#e8c983" stroke-width="2.5"/><circle cx="26" cy="48" r="7" fill="#f9f8fe" stroke="#e8c983" stroke-width="2.5"/></svg>'
           f'<span>{t}</span></div>')
P(
    "the-first-tag-of-many",
    "What headless commerce cost includes",
    "The build price is only the first tag",
    "Most comparisons stop at setup. Integration, workflows, upkeep, hosting and developer time come after.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="{string}" fill="none" stroke="#c9a96a" stroke-width="3"/>
</svg>
<div class="mt"><svg width="300" height="170" viewBox="0 0 300 170"><path d="M56 0 H 300 V 170 H 56 L 0 85 Z" fill="#fff4d9" stroke="#e8c983" stroke-width="3"/><circle cx="42" cy="85" r="12" fill="#f9f8fe" stroke="#e8c983" stroke-width="3"/></svg>
  <div class="mtt"><em>on the proposal</em><b>Initial build</b></div></div>
{eh}
<div class="note">{icon("triangle-alert", 18)} not on the proposal</div>
""",
    css="""
.mt{position:absolute;left:0;top:80px;width:300px;height:170px;transform:rotate(-6deg);filter:drop-shadow(0 12px 18px rgba(120,90,20,.12))}
.mt svg,.et svg{position:absolute;left:0;top:0}
.mtt{position:absolute;left:76px;top:46px}.mtt em{font-style:normal;font-size:15px;font-weight:700;color:#8a6a1c;text-transform:uppercase;letter-spacing:.1em}.mtt b{display:block;font-size:34px;color:var(--ink)}
.et{position:absolute;width:200px;height:96px;filter:drop-shadow(0 8px 12px rgba(120,90,20,.10))}
.et span{position:absolute;left:44px;right:10px;top:0;bottom:0;display:flex;align-items:center;font-size:16px;font-weight:700;color:var(--ink);line-height:1.25}
.note{position:absolute;left:700px;top:460px;display:flex;gap:8px;align-items:center;font-size:18px;font-weight:700;color:var(--red)}
""",
)


# ---------------------------------------------------------------- burgers (missing patty / full)
def burger(cx, top, patty):
    w = 520
    x = cx - w / 2
    g = (f'<path d="M{x} {top + 110} C {x} {top}, {x + w} {top}, {x + w} {top + 110} Z" fill="#f0b45a"/>'
         + "".join(f'<ellipse cx="{x + 90 + k * 70}" cy="{top + 60 + (k % 2) * 16}" rx="9" ry="5" fill="#fff3d6"/>' for k in range(5)))
    y = top + 110
    if patty:
        g += (f'<path d="M{x - 10} {y + 4} q 38.57 22 77.14 0 t 77.14 0 t 77.14 0 t 77.14 0 t 77.14 0 t 77.14 0 t 77.14 0 L {x + w + 10} {y + 22} L {x - 10} {y + 22} Z" fill="#6fcf8f"/>'
              f'<rect x="{x}" y="{y + 18}" width="{w}" height="70" rx="22" fill="#6d5df6"/>')
        y += 90
    else:
        y += 100
    g += f'<path d="M{x} {y} H {x + w} C {x + w} {y + 60}, {x} {y + 60}, {x} {y} Z" fill="#e8a24a"/>'
    return g, y


b1, by = burger(430, 20, False)
P(
    "buns-with-an-empty-middle",
    "The core problem: a missing workflow layer",
    "Headless gives you the buns, not the filling",
    "Frontend on top, ERP underneath, and nothing in between to run B2B pricing, approvals and reordering.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520"><g transform="translate(-277.5 5) scale(1.75)">{b1}
  <rect x="170" y="140" width="520" height="80" rx="22" fill="none" stroke="#e5484d" stroke-width="2.5" stroke-dasharray="10 10"/></g>
</svg>
<div class="bl" style="left:20px;top:178px;width:910px">Headless frontend</div>
<div class="bl" style="left:20px;top:422px;width:910px">ERP</div>
<div class="miss">{icon("triangle-alert", 18)} pricing · approvals · reordering · customer rules</div>
<div class="spill">
  <div class="lbl" style="color:var(--mute)">so the logic ends up in</div>
  <div class="sp"><span>{icon("code", 20)}</span><b>Custom code</b><em>written and rewritten per change</em></div>
  <div class="sp"><span>{icon("database", 20)}</span><b>The ERP</b><em>not built for real-time rules</em></div>
  <div class="sp"><span>{icon("boxes", 20)}</span><b>Extra services</b><em>more tools, more seams</em></div>
  <div class="res">{icon("layers", 18)} fragmented logic, growing technical debt</div>
</div>
""",
    css="""
.bl{position:absolute;text-align:center;font-size:34px;font-weight:800;color:#5b3a0e}
.miss{position:absolute;left:20px;top:306px;width:910px;display:flex;gap:8px;justify-content:center;align-items:center;font-size:21px;font-weight:700;color:var(--red)}
.spill{position:absolute;left:980px;top:96px;width:444px;display:flex;flex-direction:column;gap:18px}
.sp{display:grid;grid-template-columns:56px 1fr;grid-template-rows:auto auto;column-gap:14px;align-items:center;font-size:17px}.sp span{grid-row:span 2}
.sp span{width:52px;height:52px;border-radius:50%;background:#fff;border:2px dashed #d6d2e6;display:flex;align-items:center;justify-content:center;color:var(--mute)}
.sp b{font-size:22px;color:var(--ink);align-self:end}.sp em{font-style:normal;color:var(--mute)}
.res{margin-top:6px;display:flex;gap:8px;align-items:center;font-size:19px;font-weight:700;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 3 kanban: a pricing tweak waits for a sprint
cols = [("Backlog", "Mon"), ("In development", "Sprint 14"), ("Testing", "Sprint 15"), ("Deployed", "Sprint 16")]
ch = ""
for i, (t, when) in enumerate(cols):
    card = ""
    if i == 0:
        card = '<div class="kc ghost">Add marketplace channel</div><div class="kc ghost">Fix sync retry</div>'
    if i == 1:
        card = f'<div class="kc hot"><b>PRICE-212</b>Change tier B discount from 8% to 10%<em>{icon("user", 14)} needs a developer</em></div><div class="kc ghost">Approval rule for orders over ₹5L</div>'
    if i == 2:
        card = '<div class="kc ghost">Update API version</div>'
    if i == 3:
        card = '<div class="kc ok">Customer-group price list</div>'
    ch += f'<div class="kcol"><div class="kh"><b>{t}</b><span class="mono">{when}</span></div>{card}</div>'
P(
    "a-pricing-tweak-waits-for-a-sprint",
    "Hidden cost: developer dependency",
    "Even a pricing tweak waits for a sprint",
    "When business rules live in custom code, every change goes through developers, testing and deployment.",
    f"""
<div class="board">{ch}</div>
<div class="wait">{icon("clock", 18)} about three sprints for one number</div>
""",
    css="""
.board{position:absolute;left:0;top:40px;width:1424px;height:340px;display:flex;gap:18px;background:#f1eff9;border-radius:20px;padding:18px}
.kcol{flex:1;display:flex;flex-direction:column;gap:12px}
.kh{display:flex;justify-content:space-between;align-items:center;padding:6px 4px}.kh b{font-size:18px;color:var(--ink)}.kh span{font-size:14px;color:var(--mute)}
.kc{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px;font-size:16px;color:var(--ink);box-shadow:0 4px 10px rgba(27,19,64,.05)}
.kc.ghost{color:var(--faint)}
.kc.hot{border:2px solid #f3c99b;box-shadow:0 12px 26px rgba(232,131,58,.16);font-size:18px;font-weight:600}
.kc.hot b{display:block;font-family:var(--mono);font-size:14px;color:var(--amber);margin-bottom:4px}.kc.hot em{display:flex;gap:6px;align-items:center;margin-top:8px;font-style:normal;font-size:14px;color:var(--mute);font-weight:500}
.kc.ok{color:var(--green)}
.wait{position:absolute;left:0;top:410px;width:1424px;justify-content:center;display:flex;gap:10px;align-items:center;font-size:22px;font-weight:700;color:var(--amber)}
""",
)

# ---------------------------------------------------------------- 4 stepping stones: more services, more hops
stones = [("Storefront", "", 40), ("API gateway", "+40 ms", 280), ("Pricing service", "+180 ms", 520), ("ERP", "+900 ms", 760),
          ("Inventory", "+250 ms", 1000), ("Back to buyer", "1.4 s total", 1220)]
sh = ""
for i, (t, ms, x) in enumerate(stones):
    y = 210 + (30 if i % 2 else 0)
    sh += (f'<div class="stn" style="left:{x}px;top:{y}px"><b>{t}</b>{f"<em class=mono>{ms}</em>" if ms else ""}</div>')
arcs = "".join(f'<path d="M{stones[i][2] + 90} {210 + (30 if i % 2 else 0)} Q {(stones[i][2] + stones[i + 1][2]) / 2 + 90} {60 + (i % 2) * 20} {stones[i + 1][2] + 90} {210 + (30 if (i + 1) % 2 else 0)}" fill="none" stroke="#b39bf7" stroke-width="3" stroke-dasharray="6 8"/>' for i in range(len(stones) - 1))
P(
    "more-services-more-hops",
    "Hidden cost: performance tradeoffs",
    "More services, more hops",
    "Without orchestration, one price check hops across several systems before the buyer sees an answer.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <rect x="0" y="200" width="1424" height="320" fill="#dcecf8"/>
  {"".join(f'<path d="M{x} {y} q 30 -8 60 0 t 60 0" fill="none" stroke="#b9d9f0" stroke-width="3"/>' for x, y in ((80, 498), (420, 504), (760, 498), (1120, 504)))}
  {arcs}
</svg>
{sh}
<div class="q">{icon("tag", 16)} “What's my price for 500 bolts?”</div>
<div class="bar"><div class="bl2"><i style="flex:40;background:#b39bf7"><span>40</span></i><i style="flex:180;background:#8662f2"><span>Pricing 180 ms</span></i><i style="flex:900;background:#e5484d"><span>ERP 900 ms</span></i><i style="flex:250;background:#e8833a"><span>Inventory 250 ms</span></i></div><b>the buyer waits about 1.4 s for one price</b></div>
""",
    css="""
.stn{position:absolute;width:180px;height:90px;border-radius:50% / 40%;background:#e9e5f6;border:3px solid #c9c2e0;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 10px 0 #c9c2e0}
.stn b{font-size:17px;color:var(--ink)}.stn em{font-style:normal;font-size:15px;color:var(--red);font-weight:600}
.bar{position:absolute;left:60px;right:60px;top:392px}.bl2{display:flex;height:36px;border-radius:10px;overflow:hidden;gap:2px}.bl2 i{display:flex;align-items:center;justify-content:center;color:#fff;font-style:normal;font-size:14px;font-weight:700;white-space:nowrap;overflow:hidden}.bar b{display:block;margin-top:12px;text-align:center;font-size:19px;color:var(--ink)}
.q{position:absolute;left:30px;top:60px;display:flex;gap:8px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 14px;font-size:17px;color:var(--ink);box-shadow:0 8px 18px rgba(27,19,64,.06)}
""",
)

# ---------------------------------------------------------------- 5 signpost: makes sense / becomes a problem
yes = ["You need custom frontend experiences", "You have strong development resources", "You sell across many channels", "Your workflows are already well defined"]
no = ["Workflows are unclear", "Pricing logic is fragmented", "ERP is already overloaded", "You rely on manual processes"]
P(
    "where-headless-fits",
    "When headless makes sense for B2B",
    "Headless fits some B2B teams, and hurts others",
    "It pays off when you have the people and the defined workflows to run it. Without them, the costs compound.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <rect x="700" y="40" width="24" height="480" rx="6" fill="#8c86b8"/>
  <path d="M724 60 H 1120 L 1170 110 L 1120 160 H 724 Z" fill="#12a27e"/>
  <path d="M700 200 H 264 L 214 250 L 264 300 H 700 Z" fill="#e5484d"/>
  <ellipse cx="712" cy="512" rx="90" ry="10" fill="#e8e5f6"/>
</svg>
<div class="sg" style="left:760px;top:84px">{icon("circle-check", 22)} Headless makes sense</div>
<div class="sg" style="left:280px;top:224px">{icon("triangle-alert", 22)} Headless becomes a problem</div>
<ul class="ls y">{"".join(f"<li>{t}</li>" for t in yes)}</ul>
<ul class="ls n">{"".join(f"<li>{t}</li>" for t in no)}</ul>
""",
    css="""
.sg{position:absolute;display:flex;gap:10px;align-items:center;font-size:24px;font-weight:800;color:#fff}
.ls{position:absolute;list-style:none;display:flex;flex-direction:column;gap:10px;font-size:18px;color:var(--ink)}
.ls.y{left:780px;top:190px}.ls.y li::before{content:"✓  ";color:var(--green);font-weight:800}
.ls.n{left:300px;top:330px}.ls.n li::before{content:"✗  ";color:var(--red);font-weight:800}
""",
)

# ---------------------------------------------------------------- 6 complete burger: headless + workflow layer
b2, _ = burger(500, 10, True)
P(
    "full-burger-workflow-layer",
    "The right approach",
    "Headless works with a workflow layer in the middle",
    "Give every layer one job: ERP holds the data, the workflow layer runs the logic, the frontend owns the experience.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520"><g transform="translate(-382.5 22.5) scale(1.75)">{b2}</g>
  <path d="M972 140 H 1004 M972 325 H 1004 M972 436 H 1004" stroke="#c9c4e4" stroke-width="2" stroke-dasharray="4 6"/>
</svg>
<div class="ly" style="top:110px"><b>{icon("monitor", 20)} Commerce → experience</b><em>headless storefront, portals, apps</em></div>
<div class="ly g" style="top:295px"><b>{icon("workflow", 20)} Workflow layer → logic</b><em>pricing, approvals, reordering, customer rules</em></div>
<div class="ly" style="top:406px"><b>{icon("database", 20)} ERP → data</b><em>inventory, orders, financials</em></div>
<div class="inlay">Workflow layer</div>
""",
    css="""
.ly{position:absolute;left:1016px;width:408px}.ly b{display:flex;gap:8px;align-items:center;font-size:21px;color:var(--ink)}.ly em{font-style:normal;font-size:17px;color:var(--mute)}
.ly.g b{color:var(--p700)}
.inlay{position:absolute;left:20px;top:302px;width:945px;text-align:center;color:#fff;font-size:38px;font-weight:800}
""",
)

# ---------------------------------------------------------------- 7 evaluate: five questions on a sticky board
qs = [("Where will pricing logic live?", "#fff3b8", -3), ("How will approvals and reorders run?", "#d9f2e6", 2), ("How many integrations will we maintain?", "#e3dcff", -2),
      ("What still needs a developer?", "#ffd9c2", 3), ("What happens when requirements change?", "#fde2e3", -1)]
qh = "".join(f'<div class="nt" style="left:{40 + i * 274}px;top:{60 + (i % 2) * 70}px;transform:rotate({r}deg);background:{c}"><i></i>{t}</div>' for i, (t, c, r) in enumerate(qs))
P(
    "five-questions-before-headless",
    "How to evaluate the true cost of headless",
    "Five questions to answer before you go headless",
    "If any answer is “we'll figure it out later”, the cost is already growing.",
    f"""
<div class="cork"></div>
{qh}
<div class="bt">{icon("lightbulb", 18)} Composable without orchestration is complexity without control.</div>
""",
    css="""
.cork{position:absolute;left:0;top:20px;width:1424px;height:380px;border-radius:20px;background:#d9b98c;background-image:radial-gradient(rgba(120,80,30,.18) 1.5px,transparent 1.5px);background-size:14px 14px;border:10px solid #b48a55}
.nt{position:absolute;width:250px;height:220px;padding:42px 22px 20px;font-size:21px;font-weight:700;color:var(--ink);line-height:1.35;box-shadow:0 12px 22px rgba(60,40,10,.22)}
.nt i{position:absolute;left:50%;top:12px;width:18px;height:18px;margin-left:-9px;border-radius:50%;background:#e5484d;box-shadow:0 3px 0 rgba(0,0,0,.2)}
.bt{position:absolute;left:0;top:440px;width:1424px;display:flex;gap:10px;justify-content:center;align-items:center;font-size:20px;font-weight:600;color:var(--ink)}.bt svg{color:var(--amber)}
""",
)
