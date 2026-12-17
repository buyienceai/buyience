import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# One illustrative order: 400 branded bottles, 2-colour logo on one side, split 150 blue / 150 white / 100 black,
# gift-boxed, event in 5 weeks. Screen print: setup ₹1,500 per colour per location, run ₹6 per colour per unit.
# Bottle breaks: 100–249 ₹172 · 250–499 ₹160 · 500+ ₹152 (supplier prices on the order total).
# White bottles need a different ink for contrast → setup repeats for 2 colours (+₹3,000).
BREAKS = [(100, 172), (250, 160), (500, 152)]


def bottle_price(q):
    return [p for lo, p in BREAKS if q >= lo][-1]


SETUP = 2 * 1 * 1500 + 2 * 1500  # 2 colours × 1 location, plus white-ink re-setup
RUN = 2 * 6
BOX = 35


def cost(q):
    return bottle_price(q) * q + RUN * q + SETUP + BOX * q


TARGET, FLOOR = 0.28, 0.20
C400, C600 = cost(400), cost(600)
assert (C400, C600) == (88800, 125400)
P400, P600 = C400 / (1 - TARGET), C600 / (1 - TARGET)
assert round(P400 / 400) == 308 and round(P600 / 600) == 290
# Concessions on the 400 quote: absorb setup (−₹6,000 price), ₹8/unit discount (−₹3,200), upgraded box (+₹10/unit cost)
steps = [("Quoted", P400, C400)]
steps.append(("Setup absorbed", steps[-1][1] - 6000, steps[-1][2]))
steps.append(("₹8 off per unit", steps[-1][1] - 3200, steps[-1][2]))
steps.append(("Box upgraded free", steps[-1][1], steps[-1][2] + 4000))
MGS = [(n, (p - c) / p * 100) for n, p, c in steps]
assert [round(m, 1) for _, m in MGS] == [28.0, 24.3, 22.2, 18.7]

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

COL = {"blue": ("#3d6fd8", "#2f58b0"), "white": ("#f4f5f9", "#c9cdd9"), "black": ("#2b2f3a", "#15181f")}


def bottle(c, w=90, logo=True, x=0, y=0):
    """Simple insulated bottle with a 2-colour logo band. Height = 2.6 × width."""
    fill, edge = COL[c]
    h = w * 2.6
    cap = f'<rect x="{w * .3}" y="0" width="{w * .4}" height="{h * .1}" rx="{w * .06}" fill="#3b4363"/>'
    neck = f'<path d="M{w * .32} {h * .1} L{w * .68} {h * .1} L{w * .78} {h * .2} L{w * .22} {h * .2} Z" fill="{fill}" stroke="{edge}" stroke-width="2"/>'
    body = f'<rect x="{w * .1}" y="{h * .19}" width="{w * .8}" height="{h * .8}" rx="{w * .16}" fill="{fill}" stroke="{edge}" stroke-width="2"/>'
    shine = f'<rect x="{w * .2}" y="{h * .26}" width="{w * .08}" height="{h * .6}" rx="{w * .04}" fill="#fff" opacity=".25"/>'
    lg = ""
    if logo:
        ink = "#6d5df6" if c != "white" else "#4a3fb8"
        ink2 = "#ffffff" if c != "white" else "#e0793a"
        lg = (
            f'<circle cx="{w * .5}" cy="{h * .5}" r="{w * .17}" fill="{ink}"/>'
            f'<path d="M{w * .42} {h * .5} L{w * .5} {h * .44} L{w * .58} {h * .5} L{w * .5} {h * .56} Z" fill="{ink2}"/>'
            f'<rect x="{w * .3}" y="{h * .6}" width="{w * .4}" height="{h * .03}" rx="2" fill="{ink}"/>'
        )
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{cap}{neck}{body}{shine}{lg}</svg>'


# ---------------------------------------------------------------- 0 hero: one sentence, eight variables
vars_ = [
    ("package", "Base product", "Steel bottle, own breaks", 30, "l"),
    ("brush", "Decoration method", "Screen print", 112, "l"),
    ("palette", "Imprint colours", "2 colours", 194, "l"),
    ("map-pin", "Locations", "1 side", 276, "l"),
    ("settings-2", "Setup fees", "Per colour, per location", 30, "r"),
    ("split", "Variant split", "150 · 150 · 100", 112, "r"),
    ("gift", "Packaging", "Individual gift box", 194, "r"),
    ("timer", "Turnaround", "Event in 5 weeks", 276, "r"),
]
vc = "".join(
    f'<div class="vr {sd}" style="top:{y}px">{icon(i, 18)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d, y, sd in vars_
)
lines = "".join(
    f'<path d="M{430 if sd == "l" else 994} {y + 34} C{560 if sd == "l" else 864} {y + 34} {540 if sd == "l" else 884} {125 + (k % 4) * 36} {610 if sd == "l" else 814} {125 + (k % 4) * 36}" stroke="#c9b8fa" stroke-width="2" fill="none"/>'
    for k, (_, _, _, y, sd) in enumerate(vars_)
)
P(
    "one-sentence-eight-variables",
    "Quoting custom-branded gifts",
    "One sentence, eight variables that interact",
    "“400 bottles, 2-colour logo on one side, three bottle colours, event in five weeks.”",
    f"""
<svg class="wz" width="1424" height="360" viewBox="0 0 1424 360">{lines}</svg>
{vc}
<svg class="bt" width="300" height="260" viewBox="0 0 300 260">{bottle("blue", 84, x=10, y=24)}{bottle("white", 92, x=104, y=12)}{bottle("black", 84, x=206, y=24)}</svg>
<div class="res">
  <div class="rq">{icon("message-square", 18)} 400 bottles · 2-colour logo · 3 colours · 5 weeks</div>
  {icon("arrow-right", 22)}
  <div class="rp"><span>Configured quote</span><b class="mono">₹{P400:,.0f}</b><small>₹{P400 / 400:.0f} a unit · resolves from rules, not a rebuild</small></div>
</div>
""".replace("₹123,333", "₹1,23,333"),
    css=SHARED + """
.wz{position:absolute;left:0;top:0}
.vr{position:absolute;width:430px;height:68px;display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:0 16px;color:var(--p700)}
.vr.l{left:0}.vr.r{right:0}
.vr b{display:block;font-size:17px;color:var(--ink)}.vr span{font-size:14px;color:var(--mute)}
.bt{position:absolute;left:562px;top:20px}
.res{position:absolute;left:0;right:0;bottom:0;height:120px;display:flex;align-items:center;gap:18px;color:var(--p600)}
.rq{flex:1;height:100%;display:flex;align-items:center;gap:10px;background:#fff;border:2px solid #f3c9a8;border-radius:18px 18px 18px 4px;padding:0 22px;font-size:19px;font-weight:600;color:var(--ink)}
.rq svg{color:#c0601f}
.rp{flex:1;height:100%;display:flex;flex-direction:column;justify-content:center;gap:2px;background:var(--p50);border:2px solid var(--p300);border-radius:18px;padding:0 24px}
.rp span{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--p700)}
.rp b{font-size:32px;color:var(--ink)}.rp small{font-size:14px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 1 numbers fit in cells, relationships don't
cells = [
    ["Item", "Qty", "Cost", "Setup", "Print", "Total"],
    ["Bottle, blue", "150", "160", "", "", "24,000"],
    ["Bottle, white", "150", "160", "", "", "24,000"],
    ["Bottle, black", "100", "160", "", "", "16,000"],
    ["Screen print", "400", "", "3,000", "12", "7,800"],
    ["Gift box", "400", "35", "", "", "14,000"],
]
grid = "".join(
    f'<div class="rw{" hd2" if r == 0 else ""}">' + "".join(f'<span class="{"mono" if r and c else ""}">{v}</span>' for c, v in enumerate(row)) + "</div>"
    for r, row in enumerate(cells)
)
rules = [
    ("Setup = colours × locations", "and repeats when the ink must change"),
    ("Per-colour cost", "screen print yes, laser engraving no"),
    ("Break on total or per variant?", "150 at its own break costs ₹12 more"),
    ("Minimum per variant", "can force the client to change the split"),
]
rh = "".join(f'<div class="rl">{icon("link-2", 18)}<div><b>{t}</b><span>{d}</span></div></div>' for t, d in rules)
P(
    "relationships-live-in-a-head",
    "Why custom gift quoting resists spreadsheets",
    "The numbers fit in cells. The rules don't.",
    "A sheet stores the costs. How they depend on each other lives in whoever builds the quote.",
    f"""
<div class="sheet win">
  <div class="wb"><i></i><i></i><i></i><span>bottles_quote_v3.xlsx</span></div>
  <div class="gd">{grid}</div>
  <div class="miss">{icon("circle-help", 16)} White bottles need a second ink. Not in any cell.</div>
</div>
<svg class="th" width="120" height="520" viewBox="0 0 120 520"><path d="M0 260 C60 260 60 260 120 260" stroke="#c9b8fa" stroke-width="3" stroke-dasharray="6 6"/></svg>
<div class="head">
  <div class="hb"><div class="avh">{icon("user-round", 26)}</div><b>Lives in the quoter's head</b></div>
  {rh}
</div>
""",
    css=SHARED + """
.sheet{position:absolute;left:0;top:0;bottom:0;width:700px}
.gd{padding:10px 16px}
.rw{display:grid;grid-template-columns:1.6fr .6fr .7fr .7fr .6fr .9fr;border-bottom:1px solid #eceaf5;height:58px;align-items:center}
.rw span{font-size:16px;color:var(--ink);padding:0 8px;border-right:1px solid #f0eff7;height:100%;display:flex;align-items:center}
.rw span:last-child{border-right:0;justify-content:flex-end;font-weight:600}
.hd2{background:#f6f5fb;height:46px}.hd2 span{font-size:13px;font-weight:700;color:var(--faint);text-transform:uppercase;letter-spacing:.06em}
.miss{margin:16px;display:flex;gap:8px;align-items:center;font-size:15px;font-weight:600;color:var(--red);border:2px dashed var(--red-line);border-radius:12px;padding:12px 14px}
.th{position:absolute;left:700px;top:0}
.head{position:absolute;left:820px;right:0;top:0;bottom:0;border:2px dashed var(--p300);border-radius:24px;padding:18px 20px;display:flex;flex-direction:column;gap:10px;background:rgba(243,241,253,.4)}
.hb{display:flex;align-items:center;gap:12px}.hb b{font-size:18px;color:var(--p700)}
.avh{width:48px;height:48px;border-radius:50%;background:var(--p100);color:var(--p700);display:flex;align-items:center;justify-content:center}
.rl{flex:1;display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:0 16px;color:var(--p600)}
.rl b{display:block;font-size:17px;color:var(--ink)}.rl span{font-size:14px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 2 fixed vs per-unit: setup amortisation
QS = [50, 100, 200, 400, 600]
PER = 160 + RUN + BOX  # per-unit run cost at a flat ₹160 bottle, to isolate the setup effect
FIX = 3000  # this order's base setup, 2 colours × 1 location
H = 300
mx = PER + FIX / 50
bars = ""
for k, q in enumerate(QS):
    fu = FIX / q
    hp, hf = PER / mx * H, fu / mx * H
    bars += (
        f'<div class="bc" style="left:{60 + k * 150}px"><div class="stack"><i class="fx" style="height:{hf:.0f}px"><em>₹{fu:.0f}</em></i><i class="pu" style="height:{hp:.0f}px"></i></div>'
        f'<b class="mono">₹{PER + fu:.0f}</b><span>{q} units</span></div>'
    )
P(
    "fixed-vs-per-unit",
    "Separate fixed costs from per-unit costs",
    "Setup is paid once. Spread it, don't blend it.",
    "Per-unit cost of a bottle at five quantities: ₹3,000 of screen setup amortised over the run.",
    f"""
<div class="ch2 card">
  <div class="lgd"><span><i class="fx"></i> Setup share per unit</span><span><i class="pu"></i> Bottle, print run, gift box: ₹{PER} a unit</span></div>
  {bars}
</div>
<div class="qs card">
  <span class="tag p">{icon("layers", 15)} Quote kept in components</span>
  <div class="cl2 fixd"><span>Fixed · once per order</span><b>Screen setup, 2 colours</b><em class="mono">₹3,000</em></div>
  <div class="cl2"><span>Per unit · scales</span><b>Bottle, print run, gift box</b><em class="mono">₹{PER} × qty</em></div>
  <div class="ask2">{icon("message-circle-question", 16)} “What about 600?” <b>Answered instantly</b></div>
</div>
""",
    css=SHARED + """
.ch2{position:absolute;left:0;top:0;bottom:0;width:860px;padding:20px 24px}
.lgd{display:flex;gap:22px;font-size:15px;color:var(--mute)}.lgd span{display:flex;gap:8px;align-items:center}
.lgd i{width:16px;height:16px;border-radius:4px}
.fx{background:var(--amber)}.pu{background:var(--p300)}
.bc{position:absolute;bottom:20px;width:110px;display:flex;flex-direction:column;align-items:center;gap:6px}
.stack{display:flex;flex-direction:column;width:76px}
.stack i{display:block;position:relative}.stack i.fx{border-radius:8px 8px 0 0}.stack i.pu{border-radius:0 0 4px 4px}
.stack em{position:absolute;left:84px;top:50%;transform:translateY(-50%);font-style:normal;font-size:14px;font-weight:700;color:var(--amber);white-space:nowrap}
.bc b{font-size:19px;color:var(--ink)}.bc span{font-size:14px;color:var(--mute)}
.qs{position:absolute;right:0;top:0;bottom:0;width:520px;padding:22px;display:flex;flex-direction:column;gap:12px}
.cl2{flex:1;display:flex;flex-direction:column;justify-content:center;gap:2px;border:1px solid var(--line);border-radius:14px;padding:0 18px;position:relative}
.cl2 span{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--p700)}
.cl2.fixd span{color:var(--amber)}.cl2.fixd{border-left:6px solid var(--amber)}.cl2:not(.fixd){border-left:6px solid var(--p300)}
.cl2 b{font-size:18px;color:var(--ink)}.cl2 em{position:absolute;right:18px;top:50%;transform:translateY(-50%);font-style:normal;font-size:19px;font-weight:700;color:var(--ink)}
.ask2{display:flex;gap:8px;align-items:center;font-size:16px;color:var(--mute);background:var(--green-bg);border-radius:12px;padding:12px 16px}.ask2 b{color:var(--green);margin-left:auto}
""",
)
assert PER == 207

# ---------------------------------------------------------------- 3 decoration as a rule set
methods = [("Screen print", True), ("Pad print", False), ("Embroidery", False), ("Laser engraving", False), ("Full-colour digital", False)]
mp = "".join(f'<span class="{"on" if on else ""}">{m}</span>' for m, on in methods)
fired = [
    ("settings-2", "Setup basis: per colour, per location", "2 × 1 × ₹1,500", "₹3,000"),
    ("droplet", "Setup repeats if the ink must change", "White bottles: 2 more screens", "₹3,000"),
    ("printer", "Run cost per colour per unit", "2 × ₹6", "₹12 / unit"),
    ("badge-check", "Minimum order for the method", "50 · order is 400", "Pass"),
]
fr = "".join(
    f'<div class="fr2">{icon(i, 18)}<div><b>{t}</b><span class="mono">{c}</span></div><em class="mono">{v}</em></div>' for i, t, c, v in fired
)
P(
    "decoration-rule-set",
    "Model decoration as a rule set",
    "Pick the options. The rules resolve the cost.",
    "Define each method's setup basis, run cost, breaks and minimums once; every quote reuses them.",
    f"""
<div class="cfg2 card">
  <span class="tag sl">{icon("sliders-horizontal", 15)} Rep configures</span>
  <div class="grp"><small>Method</small><div class="mp">{mp}</div></div>
  <div class="grp"><small>Imprint colours</small><div class="stp2"><i>−</i><b>2</b><i>+</i></div></div>
  <div class="grp"><small>Locations</small><div class="stp2"><i>−</i><b>1</b><i>+</i></div></div>
  <div class="grp"><small>Bottle colours</small><div class="sw">{"".join(f'<i style="background:{COL[c][0]};border-color:{COL[c][1]}"></i>' for c in ("blue", "white", "black"))}</div></div>
</div>
<svg class="ar2" width="80" height="520" viewBox="0 0 80 520"><path d="M0 260 L64 260" stroke="#6d5df6" stroke-width="4"/><path d="M60 250 L74 260 L60 270 Z" fill="#6d5df6"/></svg>
<div class="rules2 card">
  <span class="tag p">{icon("zap", 15)} Screen print rules fire</span>
  {fr}
  <div class="tot2"><span>Decoration for 400</span><b class="mono">₹{SETUP + RUN * 400:,}</b></div>
</div>
""",
    css=SHARED + """
.cfg2{position:absolute;left:0;top:0;bottom:0;width:520px;padding:22px;display:flex;flex-direction:column;gap:14px}
.grp{flex:1;display:flex;flex-direction:column;justify-content:center;gap:8px;border-bottom:1px dashed #e6e4f2}
.grp:last-child{border-bottom:0}
.grp small{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint)}
.mp{display:flex;flex-wrap:wrap;gap:6px}.mp span{font-size:14px;font-weight:600;color:#4b5470;border:1px solid #dde1ea;border-radius:999px;padding:5px 11px}
.mp span.on{background:var(--p600);border-color:var(--p600);color:#fff}
.stp2{display:flex;align-items:center;gap:0;width:fit-content;border:1px solid var(--line);border-radius:10px;overflow:hidden}
.stp2 i{font-style:normal;width:38px;height:36px;display:flex;align-items:center;justify-content:center;background:#f6f5fb;color:var(--mute);font-size:18px}
.stp2 b{width:50px;text-align:center;font-size:18px;color:var(--ink)}
.sw{display:flex;gap:10px}.sw i{width:34px;height:34px;border-radius:50%;border:3px solid}
.ar2{position:absolute;left:530px;top:0}
.rules2{position:absolute;left:620px;right:0;top:0;bottom:0;padding:20px 22px;display:flex;flex-direction:column;gap:10px;border:2px solid var(--p300)}
.fr2{flex:1;display:flex;align-items:center;gap:14px;border:1px solid var(--line);border-radius:12px;padding:0 16px;color:var(--p600)}
.fr2 div{flex:1}.fr2 b{display:block;font-size:17px;color:var(--ink)}.fr2 span{font-size:14px;color:var(--mute)}
.fr2 em{font-style:normal;font-size:17px;font-weight:700;color:var(--ink);white-space:nowrap}
.tot2{display:flex;justify-content:space-between;align-items:center;background:var(--p50);border-radius:12px;padding:12px 18px}
.tot2 span{font-size:16px;font-weight:600;color:var(--p700)}.tot2 b{font-size:24px;color:var(--ink)}
""",
)
assert SETUP + RUN * 400 == 10800

# ---------------------------------------------------------------- 4 variant split
split = [("blue", 150), ("white", 150), ("black", 100)]
bot = "".join(
    f'<div class="vb2"><svg width="88" height="229" viewBox="0 0 88 228.8">{bottle(c, 88)}</svg><b class="mono">{q}</b><span>{c}</span></div>' for c, q in split
)
P(
    "variant-split-rules",
    "Handle variant splits explicitly",
    "400 bottles, three colours: which break applies?",
    "Three questions every split raises. Answer them once, as rules, not quote by quote.",
    f"""
<div class="sp3 card">
  <span class="tag sl">{icon("split", 15)} The split</span>
  <div class="bots">{bot}</div>
  <div class="tl3"><span class="mono">400</span> total</div>
</div>
<div class="qa card">
  <div class="qh"><span class="qn2">1</span><b>Does the break apply to the total or to each variant?</b></div>
  <div class="cmp2">
    <div><small>On the total · 400</small><em class="mono">₹160</em><span>250–499 break</span></div>
    <div class="bad3"><small>Per variant · 150 and 100</small><em class="mono">₹172</em><span>100–249 break · ₹4,800 more</span></div>
  </div>
</div>
<div class="qa card sm3">
  <div class="qh"><span class="qn2">2</span><b>Minimum per variant?</b></div>
  <span class="chip g">{icon("check", 15)} 100 per colour · black sits exactly on it</span>
</div>
<div class="qa card sm3 last2">
  <div class="qh"><span class="qn2">3</span><b>Does setup repeat per variant?</b></div>
  <span class="chip a">{icon("droplet", 15)} White needs a contrast ink · +₹3,000 setup</span>
</div>
""",
    css=SHARED + """
.sp3{position:absolute;left:0;top:0;bottom:0;width:440px;padding:22px;display:flex;flex-direction:column;gap:12px}
.bots{flex:1;display:flex;justify-content:space-around;align-items:flex-end}
.vb2{display:flex;flex-direction:column;align-items:center;gap:6px}
.vb2 b{font-size:22px;color:var(--ink)}.vb2 span{font-size:14px;color:var(--mute);text-transform:capitalize}
.tl3{text-align:center;font-size:16px;color:var(--mute);border-top:2px solid var(--line);padding-top:10px}.tl3 span{font-size:22px;font-weight:700;color:var(--ink)}
.qa{position:absolute;left:470px;right:0;padding:18px 22px;display:flex;flex-direction:column;gap:12px}
.qa:nth-of-type(2){top:0;height:260px}
.sm3{top:276px;height:114px;justify-content:center}.last2{top:406px}
.qh{display:flex;align-items:center;gap:12px}.qh b{font-size:19px;color:var(--ink)}
.qn2{width:32px;height:32px;border-radius:9px;background:var(--p100);color:var(--p700);font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}
.cmp2{flex:1;display:flex;gap:14px}
.cmp2>div{flex:1;border:2px solid var(--green-line);background:var(--green-bg);border-radius:14px;padding:14px 18px;display:flex;flex-direction:column;justify-content:center;gap:4px}
.cmp2 small{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--mute)}
.cmp2 em{font-style:normal;font-size:34px;font-weight:700;color:var(--green)}.cmp2 span{font-size:15px;color:var(--mute)}
.cmp2 .bad3{border-color:var(--red-line);background:var(--red-bg)}.cmp2 .bad3 em{color:var(--red)}
.sm3 .chip,.last2 .chip{font-size:16px}
""".replace(".qa:nth-of-type(2){top:0;height:260px}", ".qa{top:0;height:260px}"),
)
assert (172 - 160) * 400 == 4800

# ---------------------------------------------------------------- 5 lead time built into the quote (working back from the event)
WK = 5 * 7  # days to event
DX = lambda d: d / 38 * 100  # noqa: E731
tasks = [
    ("Stock: 40 black bottles inbound", 0, 10, "a"),
    ("Proof approved", 2, 5, "p"),
    ("Screen print, 2-colour logo", 10, 21, "p"),
    ("Gift boxing", 21, 24, "p"),
    ("Delivery", 24, 28, "p"),
]
gt = "".join(
    f'<div class="gr"><span class="gl">{t}</span><div class="gtr"><i class="{c}" style="left:{DX(a):.1f}%;width:{DX(b - a):.1f}%"></i></div></div>' for t, a, b, c in tasks
)
P(
    "lead-time-in-the-quote",
    "Build lead time into the quote",
    "A date is part of the price",
    "Turnaround depends on the configuration and on stock that can actually be promised.",
    f"""
<div class="gn card">
  <div class="gh"><span class="gl"></span><div class="gtr ax">{"".join(f'<span style="left:{DX(w * 7):.1f}%">Wk {w}</span>' for w in range(0, 6))}</div></div>
  {gt}
  <div class="ev" style="left:calc(260px + (100% - 284px) * {DX(WK) / 100:.3f})"><span>{icon("party-popper", 14)} Event</span></div>
  <div class="dv2" style="left:calc(260px + (100% - 284px) * {DX(28) / 100:.3f})"><span>Delivered day 28</span></div>
</div>
<div class="atp card">
  <span class="tag p">{icon("warehouse", 15)} Available to promise</span>
  {"".join(f'<div class="ar3"><svg width="26" height="68" viewBox="0 0 26 68">{bottle(c, 26, logo=False)}</svg><b>{c.capitalize()}</b><span class="mono">{have} / {need}</span><em class="{cl}">{st}</em></div>' for c, have, need, cl, st in [("blue", 420, 150, "ok4", "In stock"), ("white", 260, 150, "ok4", "In stock"), ("black", 60, 100, "wt", "40 in 10 days")])}
  <div class="rush"><span>Standard · 4 weeks</span><span class="rr">Rush · 2 weeks <b>+15%</b></span></div>
</div>
""",
    css=SHARED + """
.gn{position:absolute;left:0;top:0;bottom:0;width:900px;padding:18px 12px 18px 22px;display:flex;flex-direction:column}
.gh,.gr{display:flex;align-items:center}
.gh{height:34px}.gr{flex:1}
.gl{width:240px;flex:none;font-size:16px;font-weight:600;color:var(--ink);padding-right:12px}
.gtr{position:relative;flex:1;height:30px;margin-right:12px}
.gtr i{position:absolute;top:0;bottom:0;border-radius:8px}.gtr i.p{background:var(--p400)}.gtr i.a{background:repeating-linear-gradient(135deg,#f0c35a 0 8px,#e9b949 8px 16px)}
.ax span{position:absolute;top:6px;transform:translateX(-50%);font-size:13px;font-weight:700;color:var(--faint)}
.ev{position:absolute;top:44px;bottom:18px;border-left:3px solid var(--green)}
.ev span{position:absolute;top:30px;right:8px;white-space:nowrap;display:flex;gap:5px;align-items:center;font-size:13px;font-weight:700;color:var(--green);background:#fff;padding:0 4px}
.dv2{position:absolute;top:44px;bottom:18px;border-left:2px dashed var(--p500)}
.dv2 span{position:absolute;bottom:-2px;right:8px;white-space:nowrap;font-size:13px;font-weight:700;color:var(--p700)}
.atp{position:absolute;right:0;top:0;bottom:0;width:490px;padding:20px 22px;display:flex;flex-direction:column;gap:10px}
.ar3{flex:1;display:flex;align-items:center;gap:14px;border:1px solid var(--line);border-radius:12px;padding:0 14px}
.ar3 b{width:60px;font-size:17px;color:var(--ink)}.ar3 span{font-size:15px;color:var(--mute)}
.ar3 em{margin-left:auto;font-style:normal;font-size:13px;font-weight:700;border-radius:999px;padding:3px 10px;white-space:nowrap}
.ok4{color:var(--green);background:var(--green-bg)}.wt{color:var(--amber);background:var(--amber-bg)}
.rush{display:flex;gap:10px}.rush span{flex:1;text-align:center;font-size:15px;font-weight:600;color:#4b5470;background:#f3f4f7;border-radius:10px;padding:10px 6px}
.rush .rr{background:var(--amber-bg);color:var(--amber)}.rr b{margin-left:4px}
""",
)

# ---------------------------------------------------------------- 6 revisions are one input
rev = [
    ("Bottle break", "₹160 (250–499)", "₹152 (500+)"),
    ("Setup per unit", f"₹{SETUP / 400:.0f}", f"₹{SETUP / 600:.0f}"),
    ("Print run", f"₹{RUN * 400:,}", f"₹{RUN * 600:,}"),
    ("Gift boxes", f"₹{BOX * 400:,}", f"₹{BOX * 600:,}"),
    ("Total cost", f"₹{C400:,}", f"₹{C600:,}"),
]
rr = "".join(f'<div class="rv3"><span>{n}</span><s class="mono">{a}</s>{icon("arrow-right", 16)}<b class="mono">{b}</b></div>' for n, a, b in rev)
P(
    "revisions-are-one-input",
    "Make revisions cheap",
    "Change one input. Everything that depends on it moves.",
    "The client asks for 600 instead of 400 on the call. The answer comes back on the same call.",
    f"""
<div class="inp card">
  <span class="tag sl">{icon("pencil", 15)} The only edit</span>
  <div class="qty"><s class="mono">400</s>{icon("arrow-right", 26)}<b class="mono">600</b></div>
  <small>bottles, same spec</small>
</div>
<svg class="fan" width="140" height="520" viewBox="0 0 140 520">{"".join(f'<path d="M0 260 C70 260 70 {52 + k * 92} 140 {52 + k * 92}" stroke="#a07cf5" stroke-width="2.5" fill="none"/>' for k in range(5))}</svg>
<div class="outs">{rr}</div>
<div class="pu2 card"><span>Price a unit at 28% margin</span><div><s class="mono">₹{P400 / 400:.0f}</s>{icon("arrow-right", 20)}<b class="mono">₹{P600 / 600:.0f}</b></div><small>Ready before the call ends</small></div>
""",
    css=SHARED + """
.inp{position:absolute;left:0;top:130px;width:300px;height:260px;padding:22px;display:flex;flex-direction:column;justify-content:center;gap:12px;border:2px solid var(--p300)}
.qty{display:flex;align-items:center;gap:12px;color:var(--p600)}
.qty s{font-size:34px;color:var(--faint)}.qty b{font-size:52px;color:var(--p700)}
.inp small{font-size:15px;color:var(--mute)}
.fan{position:absolute;left:300px;top:0}
.outs{position:absolute;left:440px;width:600px;top:0;bottom:0;display:flex;flex-direction:column;gap:12px}
.rv3{flex:1;display:flex;align-items:center;gap:14px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:0 20px;color:var(--p500)}
.rv3 span{width:170px;font-size:17px;font-weight:600;color:var(--ink)}
.rv3 s{width:150px;font-size:16px;color:var(--faint)}.rv3 b{font-size:18px;color:var(--ink)}
.pu2{position:absolute;right:0;top:110px;width:330px;height:300px;padding:24px;display:flex;flex-direction:column;justify-content:center;gap:12px;background:var(--green-bg);border:2px solid var(--green-line)}
.pu2 span{font-size:14px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--green)}
.pu2 div{display:flex;align-items:center;gap:10px;color:var(--green)}
.pu2 s{font-size:28px;color:var(--faint)}.pu2 b{font-size:46px;color:var(--ink)}
.pu2 small{font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 7 margin through the configuration: concessions waterfall
X0, W = 40, 180
TOP, BOT, M0, M1 = 20, 400, 0, 30
Y = lambda m: BOT - (m - M0) / (M1 - M0) * (BOT - TOP)  # noqa: E731
wf = ""
for k, (n, m) in enumerate(MGS):
    x = X0 + k * (W + 40)
    col = "#12a27e" if m >= FLOOR * 100 else "#e5484d"
    if k == 0:
        wf += f'<rect x="{x}" y="{Y(m):.0f}" width="{W}" height="{BOT - Y(m):.0f}" rx="10" fill="{col}"/>'
    else:
        prev = MGS[k - 1][1]
        wf += f'<rect x="{x}" y="{Y(m):.0f}" width="{W}" height="{BOT - Y(m):.0f}" rx="10" fill="{col}" opacity=".9"/>'
        wf += f'<rect x="{x}" y="{Y(prev):.0f}" width="{W}" height="{Y(m) - Y(prev):.0f}" fill="#fde3e4" stroke="#f3a5a8" stroke-dasharray="5 4"/>'
        wf += f'<line x1="{x - 40}" x2="{x}" y1="{Y(prev):.0f}" y2="{Y(prev):.0f}" stroke="#c3c8d6" stroke-dasharray="4 4"/>'
    ly, lc = (Y(m) + 34, "#ffffff") if m < FLOOR * 100 else (Y(m) - 12, col)
    wf += f'<text x="{x + W / 2}" y="{ly:.0f}" text-anchor="middle" font-size="22" font-weight="800" fill="{lc}" font-family="Inter">{m:.1f}%</text>'
    wf += f'<text x="{x + W / 2}" y="{BOT + 30}" text-anchor="middle" font-size="16" font-weight="600" fill="#1b1340" font-family="Inter">{n}</text>'
wf += f'<line x1="20" x2="900" y1="{Y(20):.0f}" y2="{Y(20):.0f}" stroke="#1b1340" stroke-width="2.5" stroke-dasharray="8 6"/>'
P(
    "margin-through-configuration",
    "Keep margin visible through the configuration",
    "Three small favours, one quote below the floor",
    "Each concession looks harmless on its own. The floor is checked on the fully configured cost.",
    f"""
<div class="wfc card"><div class="lg5"><i></i>Margin floor 20%</div><svg width="920" height="460" viewBox="0 0 920 460">{wf}</svg></div>
<div class="gate card">
  <span class="tag rd">{icon("shield-alert", 15)} Before it's sent</span>
  <b>18.7% is under the 20% floor</b>
  <span class="sm4">Floor checked on bottle, decoration, setup, box and surcharges together</span>
  <div class="cl5">{"".join(f'<div><span>{n}</span><b class="mono">−{round(MGS[k][1], 1) - round(MGS[k + 1][1], 1):.1f} pts</b></div>' for k, (n, _) in enumerate(MGS[1:]))}</div>
  <div class="rt">{icon("user-check", 18)} Routed to the sales manager for approval</div>
  <div class="ck2">{icon("x", 16)} Checking after sending is checking too late</div>
</div>
""",
    css=SHARED + """
.wfc{position:absolute;left:0;top:0;bottom:0;width:960px;padding:26px 20px 0}
.gate{position:absolute;right:0;top:0;bottom:0;width:430px;padding:26px;display:flex;flex-direction:column;gap:16px;border:2px solid var(--red-line)}
.gate b{font-size:28px;line-height:1.2;color:var(--ink)}
.sm4{font-size:16px;color:var(--mute);line-height:1.45}
.rt{margin-top:auto;display:flex;gap:10px;align-items:center;font-size:16px;font-weight:700;color:var(--amber);background:var(--amber-bg);border:1px solid #f3dc9b;border-radius:12px;padding:12px 14px}
.lg5{position:absolute;right:26px;top:22px;display:flex;align-items:center;gap:8px;font-size:15px;font-weight:700;color:var(--ink)}.lg5 i{width:30px;border-top:2.5px dashed var(--ink)}
.cl5{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:12px}.cl5 div{display:flex;justify-content:space-between;padding:10px 14px;font-size:15px;color:var(--ink)}.cl5 div+div{border-top:1px solid var(--line)}.cl5 b{color:var(--red);font-size:15px}
.ck2{display:flex;gap:8px;align-items:center;font-size:15px;font-weight:600;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 8 Nova Core configured quote carried to the order
comp = [
    ("Bottle × 400 (break on total)", "₹64,000"),
    ("Screen print run, 2 colours", "₹4,800"),
    ("Setup, incl. white contrast ink", "₹6,000"),
    ("Individual gift box", "₹14,000"),
]
cr = "".join(f'<div class="cpl"><span>{n}</span><b class="mono">{v}</b></div>' for n, v in comp)
P(
    "nova-core-configured-gift-quote",
    "How Nova Core handles custom gift quoting",
    "Configured once, produced as quoted",
    "Rules resolve the configuration, margin is checked on the full cost, and the order carries the same spec.",
    f"""
<div class="qw win">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · CPQ · Bottles for annual offsite</span></div>
  <div class="qb">
    <div class="cfgl">{"".join(f'<span>{t}</span>' for t in ["Steel bottle", "Screen print", "2 colours", "1 location", "150 / 150 / 100", "Gift box", "Standard · 4 wks"])}</div>
    {cr}
    <div class="ttl"><span>Cost ₹88,800 · margin 28.0%</span><b class="mono">₹1,23,333</b><em>{icon("shield-check", 14)} Above 20% floor</em></div>
  </div>
</div>
<svg class="cn3" width="100" height="520" viewBox="0 0 100 520"><path d="M0 260 L84 260" stroke="#6d5df6" stroke-width="4"/><path d="M80 250 L94 260 L80 270 Z" fill="#6d5df6"/></svg>
<div class="wo card">
  <span class="tag g">{icon("factory", 15)} Production order · same spec</span>
  <svg width="260" height="200" viewBox="0 0 260 200">{bottle("blue", 66, x=12, y=14)}{bottle("white", 72, x=92, y=6)}{bottle("black", 66, x=180, y=14)}</svg>
  <div class="ws">{"".join(f'<span>{t}</span>' for t in ["150 blue · 150 white · 100 black", "2-colour logo, front", "Contrast ink on white", "Gift box each"])}</div>
</div>
""",
    css=SHARED + """
.qw{position:absolute;left:0;top:0;bottom:0;width:840px;border:2px solid var(--p300)}
.qb{padding:16px 20px;display:flex;flex-direction:column;gap:9px;height:calc(100% - 42px)}
.cfgl{display:flex;flex-wrap:wrap;gap:6px}.cfgl span{font-size:14px;font-weight:600;color:var(--p700);background:var(--p50);border:1px solid var(--p200);border-radius:8px;padding:4px 10px}
.cpl{flex:1;display:flex;align-items:center;justify-content:space-between;border:1px solid var(--line);border-radius:12px;padding:0 16px}
.cpl span{font-size:17px;color:var(--ink)}.cpl b{font-size:17px;color:var(--ink)}
.ttl{display:flex;align-items:center;gap:14px;background:var(--green-bg);border:1px solid var(--green-line);border-radius:12px;padding:12px 16px}
.ttl span{font-size:15px;color:var(--mute)}.ttl b{margin-left:auto;font-size:24px;color:var(--ink)}
.ttl em{font-style:normal;display:flex;gap:5px;align-items:center;font-size:13px;font-weight:700;color:var(--green)}
.cn3{position:absolute;left:840px;top:0}
.wo{position:absolute;left:940px;right:0;top:0;bottom:0;padding:22px;display:flex;flex-direction:column;align-items:center;gap:14px;border:2px solid var(--green-line)}
.wo .tag{align-self:flex-start}
.ws{width:100%;display:flex;flex-direction:column;gap:8px}.ws span{font-size:15px;font-weight:600;color:var(--ink);background:#f6f5fb;border-radius:10px;padding:8px 12px}
""",
)
assert 160 * 400 + RUN * 400 + SETUP + BOX * 400 == 88800
