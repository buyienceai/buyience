"""Infographics for 'The Universal Commerce Protocol is here. Most B2B platforms aren't ready for it.'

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
.win{position:absolute;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 18px 40px rgba(27,19,64,.10)}
.wb{display:flex;align-items:center;gap:7px;background:#f1f2f6;padding:11px 16px;font-size:14px;color:var(--mute)}
.wb i{width:10px;height:10px;border-radius:50%;background:#c3c8d6}.wb span{margin-left:8px}
.tag{position:absolute;font-size:16px;font-weight:600;color:var(--ink);display:flex;gap:8px;align-items:center}
"""


def P(name, eyebrow, title, sub, stage, foot="Illustrative example", css=""):
    page(D, name, eyebrow, title, sub, stage, foot, BASE + css)


def robot(x, y, s=1.0, col="#6d5df6"):
    """Friendly agent head; (x, y) is the centre."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<line x1="0" y1="-62" x2="0" y2="-84" stroke="{col}" stroke-width="5"/><circle cx="0" cy="-90" r="9" fill="#c847e9"/>'
            f'<rect x="-62" y="-62" width="124" height="104" rx="30" fill="{col}"/>'
            f'<rect x="-44" y="-40" width="88" height="54" rx="18" fill="#1b1340"/>'
            f'<circle cx="-18" cy="-13" r="9" fill="#7ee2c3"/><circle cx="18" cy="-13" r="9" fill="#7ee2c3"/>'
            f'<rect x="-74" y="-24" width="12" height="34" rx="6" fill="{col}"/><rect x="62" y="-24" width="12" height="34" rx="6" fill="{col}"/>'
            f'<rect x="-40" y="46" width="80" height="16" rx="8" fill="#ddd5fc"/></g>')


# ---------------------------------------------------------------- 0 hero: word magnets
verbs = [("discover", -3), ("price", 2), ("quote", -2), ("order", 3)]
vh = "".join(f'<span class="mg v" style="transform:rotate({r}deg)">{w}</span>' for w, r in verbs)
sent = [("Quote", "v", -2), ("500 × M8 hex bolts", "n", 1), ("at", "c", 0), ("tier B price", "n", -1), ("from Pune", "n", 2),
        ("by Friday", "n", -2), ("on", "c", 0), ("Net 45", "n", 1), ("within margin", "n", -1)]
sh = "".join(f'<span class="mg {c}" style="transform:rotate({r}deg)">{w}</span>' for w, c, r in sent)
P(
    "the-verbs-and-the-sentences",
    "The Universal Commerce Protocol",
    "UCP defines the verbs. You write the sentences.",
    "UCP gives AI agents a shared way to discover, price, quote and order. Your backend has to fill in the rest.",
    f"""
<div class="fr">
  <svg class="abs" style="left:24px;top:40px" width="200" height="200" viewBox="-100 -110 200 200">{robot(0, 0, 1.15)}</svg>
  <div class="row1"><div class="lbl" style="color:var(--p700)">from the agent, via UCP</div><div class="mgs">{vh}</div></div>
  <div class="row2"><div class="lbl" style="color:var(--mute)">from your backend</div><div class="mgs">{sh}</div></div>
  <div class="row3"><span>{icon("database", 18)}</span>pricing rules · live stock · contract terms · approval rules</div>
</div>
""",
    css="""
.fr{position:absolute;left:0;top:0;width:1424px;height:520px;background:#fff;border:1px solid var(--line);border-radius:28px;box-shadow:0 18px 40px rgba(27,19,64,.06)}
.row1{position:absolute;left:260px;top:56px}.row2{position:absolute;left:260px;top:220px;right:40px}
.mgs{display:flex;flex-wrap:wrap;gap:16px 14px;margin-top:14px}
.mg{display:inline-block;padding:12px 20px;font-size:26px;font-weight:700;border-radius:6px;box-shadow:0 6px 0 rgba(27,19,64,.10),0 10px 18px rgba(27,19,64,.08)}
.mg.v{background:var(--p700);color:#fff;font-family:var(--mono);font-weight:600}
.mg.n{background:#fff7d6;color:var(--ink);border:1px solid #efe2a8}
.mg.c{background:#f1f2f6;color:var(--mute);font-weight:500}
.row3{position:absolute;left:260px;bottom:40px;display:flex;gap:10px;align-items:center;font-size:18px;color:var(--mute)}.row3 span{color:var(--p700)}
""",
)

# ---------------------------------------------------------------- 1 easy case vs real one
P(
    "running-shoes-are-the-easy-case",
    "The B2B readiness problem",
    "Running shoes are the easy case",
    "Consumer agent shopping is one product and one price. A procurement agent asks for much more.",
    f"""
<div class="win" style="left:0;top:0;width:560px;height:520px">
  <div class="wb"><i></i><i></i><i></i><span>Shopping assistant</span></div>
  <div class="cv">
    <div class="me">Running shoes, size 9, under $120</div>
    <div class="pc"><div class="sh">{icon("footprints", 40)}</div><div><b>Trail runner 2</b><em class="mono">$109 · in stock</em></div></div>
    <div class="buy">{icon("circle-check", 18)} Bought in the chat</div>
  </div>
</div>
<div class="win" style="left:620px;top:0;width:804px;height:520px">
  <div class="wb"><i></i><i></i><i></i><span>Procurement agent → your backend</span></div>
  <div class="cv">
    <div class="me wide">Order <b>12,000 M8 hex bolts</b> for Delta Fabrication: split across <b>3 warehouses</b>, use their <b>tier B contract price</b> and <b>volume discount</b>, <b>Net 45</b>, and route to <b>finance + ops</b> for approval before it ships.</div>
    <div class="need">
      <span>{icon("tag", 16)} customer price</span><span>{icon("layers", 16)} volume tier</span><span>{icon("warehouse", 16)} stock × 3 sites</span><span>{icon("file-signature", 16)} payment terms</span><span>{icon("stamp", 16)} approval chain</span>
    </div>
    <div class="rep">{icon("hourglass", 18)} “Let me check with finance and get back to you.”</div>
    <div class="gone">{icon("arrow-right", 16)} agent moves on to the next supplier</div>
  </div>
</div>
""",
    css="""
.cv{padding:26px;display:flex;flex-direction:column;gap:18px}
.me{align-self:flex-end;background:var(--p700);color:#fff;border-radius:18px 18px 4px 18px;padding:14px 18px;font-size:19px;max-width:420px}
.me.wide{max-width:700px;font-size:19px;line-height:1.5}.me b{font-weight:700;color:#fff;background:rgba(255,255,255,.16);padding:0 4px;border-radius:4px}
.pc{display:flex;gap:16px;align-items:center;border:1px solid var(--line);border-radius:16px;padding:16px;width:360px}
.sh{width:84px;height:84px;border-radius:14px;background:#fff1e6;color:#e8833a;display:flex;align-items:center;justify-content:center}
.pc b{display:block;font-size:20px;color:var(--ink)}.pc em{font-style:normal;color:var(--green);font-size:16px}
.buy{display:flex;gap:8px;align-items:center;color:var(--green);font-weight:700;font-size:18px}
.need{display:flex;flex-wrap:wrap;gap:10px}.need span{display:flex;gap:6px;align-items:center;font-size:15px;font-weight:600;color:var(--ink);background:#f6f5fb;border:1px solid var(--line);border-radius:8px;padding:6px 10px}.need svg{color:var(--p700)}
.rep{display:flex;gap:10px;align-items:center;background:var(--amber-bg);color:#7a4b00;border-radius:4px 18px 18px 18px;padding:14px 18px;font-size:18px;width:fit-content}
.gone{display:flex;gap:8px;align-items:center;color:var(--red);font-weight:700;font-size:17px}
""",
)

# ---------------------------------------------------------------- 2 robot vs human form
P(
    "built-for-humans-clicking-forms",
    "The readiness gap",
    "Most B2B backends were built for people clicking forms",
    "An agent needs structured answers in real time, not a form that promises an email later.",
    f"""
<div class="win" style="left:330px;top:0;width:640px;height:520px">
  <div class="wb"><i></i><i></i><i></i><span>yourstore.com/request-a-quote</span></div>
  <div class="fm">
    <b>Request a quote</b>
    <div class="f"><span>Company name</span><i></i></div>
    <div class="f"><span>Products and quantities</span><i style="height:56px"></i></div>
    <div class="f"><span>Delivery postcode</span><i></i></div>
    <div class="cap"><span class="bx"></span>I'm not a robot</div>
    <div class="sbm">Submit request</div>
    <em>{icon("mail", 15)} A sales rep will email you within 2 business days.</em>
  </div>
</div>
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  {robot(1150, 220, 1.3)}
  <path d="M1060 260 C 980 300, 900 340, 820 352" stroke="#6d5df6" stroke-width="12" stroke-linecap="round" fill="none"/>
  <circle cx="814" cy="354" r="14" fill="#6d5df6"/>
</svg>
<div class="bubble mono" style="left:1010px;top:20px;width:380px;font-size:16px">GET /price?customer=delta<br>&amp;sku=M8&amp;qty=12000</div>
<div class="tag" style="left:1020px;top:420px;color:var(--red)">{icon("ban", 18)} no endpoint, no structured answer</div>
<div class="tag" style="left:0;top:180px;width:300px;color:var(--mute);font-weight:500">Pricing in a rep's head, terms in an email thread, stock in a nightly sync.</div>
""",
    css="""
.fm{padding:20px 30px;display:flex;flex-direction:column;gap:9px}.fm>b{font-size:24px;color:var(--ink)}
.f span{display:block;font-size:14px;color:var(--mute);margin-bottom:4px}.f i{display:block;height:36px;border:1px solid #d6d2e6;border-radius:8px;background:#fafafe}
.cap{display:flex;gap:10px;align-items:center;border:1px solid #d6d2e6;border-radius:6px;padding:10px 12px;width:260px;font-size:16px;color:var(--ink);background:#f9f9f9}
.bx{width:24px;height:24px;border:2px solid #b8b8c8;border-radius:4px}
.sbm{background:var(--p700);color:#fff;border-radius:8px;padding:10px;text-align:center;font-weight:700;width:200px}
.fm em{font-style:normal;display:flex;gap:6px;align-items:center;font-size:15px;color:var(--amber)}
""",
)

# ---------------------------------------------------------------- 3 one query, four systems
qlines = [('{', None), ('  "customer": "delta-fab",', "a"), ('  "sku": "M8-HEX-40",', "d"), ('  "qty": 500,', "a"),
          ('  "deliver_to": "Pune 411019",', "b"), ('  "by": "2026-12-26",', "b"), ('  "spec": "ISO 4017, zinc",', "d"), ('  "need": "quote"', "c"), ('}', None)]
qh = "".join(f'<div class="ql {c or ""}">{t}</div>' for t, c in qlines)
sys_ = [("a", "tag", "Pricing", "contract rate, tier, margin rules", "₹6.40 / unit", 10),
        ("b", "warehouse", "Inventory", "available-to-promise by site and date", "500 from Pune, Dec 24", 140),
        ("c", "file-check", "Quote workflow", "terms, state and approval rules", "auto-approved · Net 45", 270),
        ("d", "boxes", "Product data", "specs, compatibility, substitutes", "ISO 4017 ✓ zinc ✓", 400)]
sy = ""
lines = ""
for k, ic, t, s, r, top in sys_:
    sy += f'<div class="sy {k}" style="top:{top}px"><span>{icon(ic, 22)}</span><div><b>{t}</b><em>{s}</em></div><code class="mono">{r}</code></div>'
cols = {"a": "#8662f2", "b": "#12a27e", "c": "#e8833a", "d": "#c847e9"}
ys = {"a": 130, "b": 230, "c": 330, "d": 280}
for k, ic, t, s, r, top in sys_:
    lines += f'<path d="M520 {ys[k]} C 600 {ys[k]}, 600 {top + 50}, 680 {top + 50}" fill="none" stroke="{cols[k]}" stroke-width="3"/>'
P(
    "one-query-four-systems",
    "What UCP requires from a B2B stack",
    "One agent query hits four systems at once",
    "Pricing, inventory, quoting and product data all have to answer in the same reply, with no one checking by hand.",
    f"""
<div class="code"><div class="lbl" style="color:#b8b3d6">{icon("bot", 14)} agent request</div>{qh}</div>
<svg class="abs" style="left:0;top:0" width="720" height="520" viewBox="0 0 720 520">{lines}</svg>
{sy}
""",
    css="""
.code{position:absolute;left:0;top:30px;width:520px;background:#1b1340;border-radius:20px;padding:22px 26px;font-family:var(--mono);font-size:20px;line-height:1.75;color:#cfcbe8}
.code .lbl{font-family:Inter;display:flex;gap:6px;align-items:center;margin-bottom:6px}
.ql{padding:0 6px;border-radius:4px;white-space:pre}.ql.a{background:rgba(134,98,242,.35);color:#fff}.ql.b{background:rgba(18,162,126,.35);color:#fff}.ql.c{background:rgba(232,131,58,.35);color:#fff}.ql.d{background:rgba(200,71,233,.32);color:#fff}
.sy{position:absolute;left:680px;width:744px;height:100px;display:flex;gap:16px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:0 20px;box-shadow:0 8px 20px rgba(27,19,64,.05)}
.sy>span{width:48px;height:48px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;flex:none}
.sy.a>span{background:#8662f2}.sy.b>span{background:#12a27e}.sy.c>span{background:#e8833a}.sy.d>span{background:#c847e9}
.sy b{display:block;font-size:20px;color:var(--ink)}.sy em{font-style:normal;font-size:16px;color:var(--mute)}.sy>div{flex:1}
.sy code{font-size:16px;color:var(--ink);background:#f6f5fb;border-radius:8px;padding:8px 12px;white-space:nowrap}
""",
)

# ---------------------------------------------------------------- 4 PDF vs living quote
states = [("Requested", 1), ("Priced", 1), ("Countered", 1), ("Accepted", 0), ("Ordered", 0)]
st = "".join(f'<div class="s{" on" if on else ""}"><i></i>{t}</div>' for t, on in states)
P(
    "agents-dont-read-pdfs",
    "Quoting must be a workflow",
    "Agents don't read PDFs",
    "To an agent, a quote is an object with state, rules and terms it can negotiate with, not a file in an email.",
    f"""
<div class="pdf">
  <div class="pg"><b>QUOTATION</b><i style="width:70%"></i><i></i><i style="width:85%"></i><i style="width:60%"></i><div class="tb">{"".join("<i></i>" for _ in range(8))}</div><i style="width:40%"></i></div>
  <div class="ext mono">Q-4417.pdf</div>
  <div class="cl">{icon("paperclip", 18)} attached to an email</div>
</div>
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  {robot(560, 240, 1.05)}
  <path d="M430 240 L 470 240" stroke="#e5484d" stroke-width="5" stroke-linecap="round"/>
  <circle cx="420" cy="140" r="34" fill="#fff4f4" stroke="#f8d3d4" stroke-width="2"/><path d="M404 124 L436 156 M436 124 L404 156" stroke="#e5484d" stroke-width="5" stroke-linecap="round"/>
  <path d="M660 240 L 730 240" stroke="#12a27e" stroke-width="5" stroke-linecap="round"/>
</svg>
<div class="obj">
  <div class="lbl" style="color:var(--green)">{icon("braces", 14)} quote as a live object</div>
  <div class="kv"><span>id</span><b class="mono">Q-4417</b></div>
  <div class="kv"><span>version</span><b class="mono">3</b></div>
  <div class="kv"><span>line</span><b class="mono">500 × M8-HEX-40 @ ₹6.40</b></div>
  <div class="kv"><span>terms</span><b class="mono">Net 45 · valid 14 days</b></div>
  <div class="kv"><span>rule</span><b class="mono">auto-approve if margin ≥ 18%</b></div>
  <div class="track">{st}</div>
</div>
""",
    css="""
.pdf{position:absolute;left:30px;top:50px;width:300px;height:400px;transform:rotate(-4deg)}
.pg{position:absolute;inset:0;background:#fff;border:1px solid var(--line);border-radius:8px;padding:28px;display:flex;flex-direction:column;gap:12px;box-shadow:0 14px 30px rgba(27,19,64,.10)}
.pg b{font-size:18px;letter-spacing:.12em;color:var(--ink)}.pg>i{display:block;height:9px;border-radius:5px;background:#e8e5f6}
.tb{display:grid;grid-template-columns:2fr 1fr;gap:8px;margin:8px 0}.tb i{height:14px;background:#f1eff9;border-radius:3px}
.ext{position:absolute;right:-16px;top:20px;background:var(--red);color:#fff;font-size:14px;padding:4px 10px;border-radius:6px}
.cl{position:absolute;left:20px;bottom:-40px;display:flex;gap:6px;align-items:center;font-size:16px;color:var(--mute)}
.obj{position:absolute;left:740px;top:10px;width:684px;background:#fff;border:2px solid var(--green-line);border-radius:20px;padding:22px 26px;display:flex;flex-direction:column;gap:6px;box-shadow:0 18px 40px rgba(18,162,126,.10)}
.obj .lbl{display:flex;gap:6px;align-items:center;margin-bottom:6px}
.kv{display:flex;gap:16px;align-items:center;border-top:1px solid #f0eef8;padding:9px 0;font-size:18px}.kv span{width:90px;color:var(--mute)}.kv b{color:var(--ink);font-weight:500}
.track{display:flex;justify-content:space-between;margin-top:14px;position:relative}
.track:before{content:"";position:absolute;left:10px;right:10px;top:9px;height:3px;background:#e8e5f6}
.s{position:relative;display:flex;flex-direction:column;align-items:center;gap:6px;font-size:15px;color:var(--mute);width:110px}
.s i{width:20px;height:20px;border-radius:50%;background:#fff;border:3px solid #d6d2e6}.s.on{color:var(--ink);font-weight:600}.s.on i{background:var(--green);border-color:var(--green)}
""",
)

# ---------------------------------------------------------------- 5 chain links
links = [("Catalog", "via MCP"), ("Pricing", "via UCP"), ("Inventory", "syncs every 24 h"), ("Delivery", "via A2A"), ("Payment", "via AP2")]
CY = 190
STEP = 270
X0 = 172
W, H, SW = 250, 130, 26      # front-facing link
SWW, SH = 330, 46            # side-on link
PUR, DARK, RED = "#8662f2", "#6d5df6", "#e5484d"


def front(cx, col, extra=""):
    return f'<rect x="{cx - W / 2}" y="{CY - H / 2}" width="{W}" height="{H}" rx="{H / 2}" fill="none" stroke="{col}" stroke-width="{SW}"{extra}/>'


def side(cx, col):
    return (f'<rect x="{cx - SWW / 2}" y="{CY - SH / 2}" width="{SWW}" height="{SH}" rx="{SH / 2}" fill="none" stroke="{col}" stroke-width="20"/>'
            f'<path d="M{cx - SWW / 2 + 30} {CY - SH / 2 - 4} H {cx + SWW / 2 - 30}" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".35"/>')


xs = [X0 + i * STEP for i in range(5)]
clips = "".join(f'<clipPath id="lc{i}"><rect x="{x - W / 2 - 20}" y="0" width="{W / 2 - 40}" height="400"/></clipPath>' for i, x in enumerate(xs))
clips += f'<clipPath id="bl"><rect x="0" y="0" width="{xs[2]}" height="400"/></clipPath><clipPath id="br"><rect x="{xs[2]}" y="0" width="1424" height="400"/></clipPath>'
g = ""
# front links (broken one split in two halves pulled apart)
for i in (0, 4):
    g += front(xs[i], PUR)
g += f'<g clip-path="url(#bl)" transform="translate(-16 6) rotate(-4 {xs[2]} {CY})">{front(xs[2], RED)}</g>'
g += f'<g clip-path="url(#br)" transform="translate(16 -6) rotate(4 {xs[2]} {CY})">{front(xs[2], RED)}</g>'
# side links pass through the front links
for i in (1, 3):
    g += side(xs[i], DARK)
# over-under: redraw the left arc of the right-hand front links on top
for i in (4,):
    g += f'<g clip-path="url(#lc{i})">{front(xs[i], PUR)}</g>'
g += f'<g clip-path="url(#br)" transform="translate(16 -6) rotate(4 {xs[2]} {CY})"><g clip-path="url(#lc2)">{front(xs[2], RED)}</g></g>'
# crack sparks at the break
bx = xs[2]
g += (f'<path d="M{bx - 6} {CY - H / 2 - 40} L {bx + 6} {CY - H / 2 - 18} M{bx - 26} {CY - H / 2 - 30} L {bx - 12} {CY - H / 2 - 12} M{bx + 26} {CY - H / 2 - 32} L {bx + 14} {CY - H / 2 - 12}"'
      f' stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
      f'<path d="M{bx - 6} {CY + H / 2 + 40} L {bx + 6} {CY + H / 2 + 18} M{bx - 26} {CY + H / 2 + 30} L {bx - 12} {CY + H / 2 + 12}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>')
svgl = f"<defs>{clips}</defs>{g}"
lk = "".join(f'<div class="ln{" weak" if i == 2 else ""}" style="left:{x - 130}px"><b>{t}</b><em>{sub}</em></div>' for i, ((t, sub), x) in enumerate(zip(links, xs)))
P(
    "one-weak-link",
    "The protocol stack is deeper than it appears",
    "The chain is only as strong as its weakest link",
    "An agent can use four protocols in one purchase. One stale system anywhere breaks the whole transaction.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="400" viewBox="0 0 1424 400">{svgl}</svg>
{lk}
<div class="why">{icon("triangle-alert", 22)}<div><b>Pricing is API-ready, but inventory syncs every 24 hours</b><em>so the delivery promise is wrong, and the agent escalates to a human or picks a supplier whose system answers.</em></div></div>
""",
    css="""
.ln{position:absolute;top:296px;width:260px;text-align:center}.ln b{display:block;font-size:26px;color:var(--ink)}.ln em{font-style:normal;font-size:18px;color:var(--mute)}
.ln.weak b,.ln.weak em{color:var(--red);font-weight:700}
.why{position:absolute;left:262px;top:404px;width:900px;display:flex;gap:14px;background:var(--red-bg);border:1px solid var(--red-line);border-radius:16px;padding:16px 22px;color:var(--red)}
.why svg{flex:none;margin-top:2px}.why b{display:block;font-size:20px;color:var(--ink)}.why em{font-style:normal;font-size:17px;color:var(--body)}
""",
)

# ---------------------------------------------------------------- 6 on hand vs ATP shelf
boxes = []
kinds = ["r"] * 6 + ["t"] * 4 + ["d"] * 2 + ["a"] * 9 + ["r"] * 3
P(
    "on-hand-isnt-available",
    "Where B2B platforms fall short",
    "On hand isn't available to promise",
    "An agent needs what you can actually commit, after reservations, transit and damage, not a raw stock count.",
    f"""
<svg class="abs" style="left:0;top:0" width="900" height="520" viewBox="0 0 900 520">
  <rect x="20" y="20" width="16" height="490" fill="#6b6890"/><rect x="824" y="20" width="16" height="490" fill="#6b6890"/>
  {"".join(f'<rect x="20" y="{y}" width="820" height="14" fill="#8c86b8"/>' for y in (160, 320, 480))}
  {"".join(
      f'<g><rect x="{50 + (i % 8) * 96}" y="{70 + (i // 8) * 160}" width="86" height="90" rx="6" fill="{ {"r": "#e3dcff", "t": "#ffe7cf", "d": "#ffd9d9", "a": "#d9f2e6"}[k] }" stroke="{ {"r": "#b39bf7", "t": "#e8a96a", "d": "#e5484d", "a": "#12a27e"}[k] }" stroke-width="2"/>'
      f'<path d="M{50 + (i % 8) * 96} {100 + (i // 8) * 160} h86" stroke="{ {"r": "#b39bf7", "t": "#e8a96a", "d": "#e5484d", "a": "#12a27e"}[k] }" stroke-width="2" opacity=".6"/></g>'
      for i, k in enumerate(kinds))}
</svg>
<div class="lg">
  <div class="rw"><span class="sw" style="background:#e3dcff;border-color:#b39bf7"></span><b>Reserved</b><em>for open orders</em><code class="mono">−180</code></div>
  <div class="rw"><span class="sw" style="background:#ffe7cf;border-color:#e8a96a"></span><b>In transit</b><em>not here yet</em><code class="mono">−80</code></div>
  <div class="rw"><span class="sw" style="background:#ffd9d9;border-color:#e5484d"></span><b>Damaged</b><em>on hold</em><code class="mono">−40</code></div>
  <div class="tot"><span>On hand</span><code class="mono">480</code></div>
  <div class="tot g"><span>Available to promise</span><code class="mono">180</code></div>
</div>
""",
    css="""
.lg{position:absolute;left:940px;top:30px;width:484px;display:flex;flex-direction:column;gap:12px}
.rw{display:flex;gap:12px;align-items:center;font-size:18px;color:var(--ink)}.rw em{font-style:normal;color:var(--mute);font-size:16px;flex:1}
.sw{width:28px;height:28px;border-radius:6px;border:2px solid}
.rw code{font-size:18px;color:var(--red)}
.tot{display:flex;justify-content:space-between;align-items:center;border-top:2px solid var(--line);padding-top:12px;font-size:20px;color:var(--mute)}.tot code{font-size:26px;color:var(--ink);text-decoration:line-through;text-decoration-color:var(--red)}
.tot.g{border:2px solid var(--green-line);background:var(--green-bg);border-radius:14px;padding:14px 18px;color:var(--green);font-weight:700}.tot.g code{color:var(--green);font-size:34px;text-decoration:none}
""",
)

# ---------------------------------------------------------------- 7 toll gate approvals
P(
    "approvals-need-a-gate",
    "Approvals with a programmatic interface",
    "Approvals need a gate, not an inbox",
    "Auto-approve inside margin bounds and escalate outside them, as programmable as the pricing itself.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M0 210 L 1424 210 M0 330 L1424 330" stroke="#c9c4e4" stroke-width="3"/>
  <path d="M0 270 L 1424 270" stroke="#e8e5f6" stroke-width="4" stroke-dasharray="26 22"/>
  <path d="M760 330 C 840 330, 860 440, 960 450 L 1424 450" stroke="#c9c4e4" stroke-width="3" fill="none"/>
  <path d="M800 340 C 860 360, 880 410, 960 410 L1424 410" stroke="#e8a96a" stroke-width="3" stroke-dasharray="8 8" fill="none"/>
  <rect x="640" y="90" width="110" height="120" rx="12" fill="#fff" stroke="#c9b8fa" stroke-width="3"/>
  <rect x="656" y="108" width="78" height="44" rx="6" fill="#1b1340"/><text x="695" y="137" font-family="JetBrains Mono" font-size="18" fill="#7ee2c3" text-anchor="middle">≥18%</text>
  <rect x="750" y="196" width="14" height="40" fill="#6b6890"/>
  <g transform="rotate(-62 757 200)"><rect x="757" y="192" width="300" height="16" rx="8" fill="#fff" stroke="#e5484d" stroke-width="3"/>
  {"".join(f'<rect x="{777 + k * 56}" y="194" width="26" height="12" fill="#e5484d"/>' for k in range(5))}</g>
</svg>
<div class="car" style="left:880px;top:226px"><span>{icon("file-check", 18)}</span><b>Q-4417</b><em>margin 22%</em></div>
<div class="car" style="left:380px;top:226px"><span>{icon("file-check", 18)}</span><b>Q-4418</b><em>margin 19%</em></div>
<div class="car slow" style="left:1080px;top:350px"><span>{icon("file-warning", 18)}</span><b>Q-4419</b><em>margin 12%</em></div>
<div class="ok">{icon("circle-check", 18)} inside bounds: approved in the same reply</div>
<div class="esc">{icon("user-check", 18)} outside bounds: escalated to finance with the reasons attached</div>
<div class="inbox">{icon("mail", 18)} <s>Approve? Reply to this email…</s></div>
""",
    css="""
.car{position:absolute;display:flex;gap:10px;align-items:center;background:#fff;border:2px solid var(--green-line);border-radius:14px;padding:10px 16px;box-shadow:0 8px 18px rgba(27,19,64,.08)}
.car span{color:var(--green)}.car b{font-size:17px;color:var(--ink)}.car em{font-style:normal;font-size:15px;color:var(--mute)}
.car.slow{border-color:#f3c99b}.car.slow span{color:var(--amber)}
.ok{position:absolute;left:880px;top:150px;display:flex;gap:8px;align-items:center;color:var(--green);font-weight:700;font-size:17px}
.esc{position:absolute;left:960px;top:466px;display:flex;gap:8px;align-items:center;color:var(--amber);font-weight:700;font-size:17px}
.inbox{position:absolute;left:0;top:420px;display:flex;gap:8px;align-items:center;font-size:18px;color:var(--faint)}
""",
)

# ---------------------------------------------------------------- 8 node vs destination
nodes = [("bot", "Buyer's agent", 380, 70), ("truck", "Logistics agent", 160, 300), ("credit-card", "Payment agent", 600, 430),
         ("store", "Supplier A", 820, 90), ("store", "Supplier B", 640, 250)]
edges = [(0, 3), (0, 4), (1, 4), (2, 4), (0, 1), (3, 4), (2, 0)]
pos = {i: (x + 70, y + 30) for i, (_, _, x, y) in enumerate(nodes)}
YOU = (1010, 300)
eh = "".join(f'<line x1="{pos[a][0]}" y1="{pos[a][1]}" x2="{pos[b][0]}" y2="{pos[b][1]}" stroke="#c9b8fa" stroke-width="3"/>' for a, b in edges)
eh += "".join(f'<line x1="{pos[a][0]}" y1="{pos[a][1]}" x2="{YOU[0]}" y2="{YOU[1]}" stroke="#8662f2" stroke-width="4"/>' for a in (0, 2, 4))
nh = "".join(f'<div class="nd" style="left:{x}px;top:{y}px">{icon(ic, 20)}{t}</div>' for ic, t, x, y in nodes)
P(
    "a-node-not-a-destination",
    "The window is open",
    "Be a node on the network, not a destination",
    "Agents route orders to backends that can answer. A storefront that needs a person to navigate it gets skipped.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">{eh}
  <circle cx="{YOU[0]}" cy="{YOU[1]}" r="86" fill="#ebe7fd"/><circle cx="{YOU[0]}" cy="{YOU[1]}" r="66" fill="#6d5df6"/>
  <rect x="1220" y="250" width="180" height="200" rx="10" fill="#fff" stroke="#d6d2e6" stroke-width="3"/>
  <path d="M1210 250 L1310 190 L1410 250Z" fill="#ece9f6" stroke="#d6d2e6" stroke-width="3"/>
  <rect x="1282" y="360" width="56" height="90" rx="4" fill="#ece9f6" stroke="#d6d2e6" stroke-width="2"/>
</svg>
{nh}
<div class="you">Your platform<br><small>agent-ready</small></div>
<div class="sign">{icon("hand", 14)} humans only</div>
<div class="dst">a store a person has to click through</div>
""",
    css="""
.nd{position:absolute;width:140px;height:60px;display:flex;gap:8px;align-items:center;justify-content:center;background:#fff;border:1px solid var(--line);border-radius:30px;font-size:15px;font-weight:600;color:var(--ink);box-shadow:0 8px 18px rgba(27,19,64,.06)}.nd svg{color:var(--p700)}
.you{position:absolute;left:940px;top:280px;width:140px;text-align:center;color:#fff;font-size:15px;font-weight:700;line-height:1.2}.you small{font-weight:500;opacity:.85}
.sign{position:absolute;left:1250px;top:290px;width:120px;display:flex;gap:6px;justify-content:center;align-items:center;background:var(--amber-bg);color:var(--amber);border:1px solid #f3dca8;border-radius:6px;padding:5px;font-size:14px;font-weight:700}
.dst{position:absolute;left:1200px;top:460px;width:224px;text-align:center;font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 9 power strip: Nova Core
sockets = [("tag", "Customer pricing"), ("warehouse", "Multi-warehouse stock"), ("file-check", "Quote workflow"), ("boxes", "Structured catalog"), ("stamp", "Approval rules")]
so = "".join(f'<div class="sk" style="left:{70 + i * 260}px"><div class="hole"><i></i><i></i></div><b>{icon(ic, 18)} {t}</b></div>' for i, (ic, t) in enumerate(sockets))
P(
    "already-wired-for-agents",
    "Where Buyience fits",
    "UCP asks for what good architecture already has",
    "Buyience Nova Core is API-first, with every capability independently addressable, so agents have something real to plug into.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M1380 276 C 1410 276, 1404 330, 1424 344" fill="none" stroke="#3e3a63" stroke-width="12" stroke-linecap="round"/>
</svg>
<div class="strip">{so}</div>
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  {"".join(f'<path d="M{190 + i * 260} 34 L {190 + i * 260} 216" stroke="#6d5df6" stroke-width="10"/><rect x="{156 + i * 260}" y="214" width="68" height="70" rx="12" fill="#6d5df6"/><rect x="{170 + i * 260}" y="226" width="40" height="8" rx="4" fill="#fff" opacity=".35"/>' for i in (0, 2))}
</svg>
<div class="nm">{icon("layers", 16)} Buyience Nova Core</div>
<div class="plug" style="left:110px;top:0">{icon("bot", 16)} agent via UCP</div>
<div class="plug" style="left:630px;top:0">{icon("bot", 16)} agent via MCP</div>
<div class="note">{icon("info", 16)} UCP-specific integration is still evolving for every platform. The structure it needs is already in place.</div>
""",
    css="""
.strip{position:absolute;left:0;top:176px;width:1380px;height:200px;background:#fff;border:2px solid #d6d2e6;border-radius:30px;box-shadow:0 18px 40px rgba(27,19,64,.08)}
.sk{position:absolute;top:30px;width:240px;display:flex;flex-direction:column;align-items:center;gap:14px}
.hole{width:100px;height:90px;border-radius:20px;background:#f3f1fd;border:2px solid #ddd5fc;display:flex;gap:22px;align-items:center;justify-content:center}
.hole i{width:12px;height:30px;border-radius:4px;background:#2b2450}
.sk b{display:flex;gap:6px;align-items:center;font-size:17px;color:var(--ink)}.sk b svg{color:var(--p700)}
.nm{position:absolute;left:0;top:390px;width:1380px;display:flex;gap:8px;justify-content:center;align-items:center;font-size:16px;font-weight:700;color:var(--p700)}
.plug{position:absolute;display:flex;gap:6px;align-items:center;background:var(--p100);color:var(--p700);border-radius:999px;padding:6px 14px;font-size:15px;font-weight:700;transform:translateX(-10px)}
.note{position:absolute;left:0;top:450px;display:flex;gap:8px;align-items:center;font-size:16px;color:var(--mute)}
""",
)
