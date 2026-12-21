"""Infographics for 'AI quote generation in B2B: what's real vs marketing'.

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
.av{border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;flex:none}
.bubble{position:absolute;background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px 16px;font-size:17px;color:var(--ink);box-shadow:0 10px 26px rgba(27,19,64,.08)}
.win{position:absolute;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 18px 40px rgba(27,19,64,.10)}
.wb{display:flex;align-items:center;gap:7px;background:#f1f2f6;padding:11px 16px;font-size:14px;color:var(--mute)}
.wb i{width:10px;height:10px;border-radius:50%;background:#c3c8d6}.wb span{margin-left:8px}
"""


def P(name, eyebrow, title, sub, stage, foot="Illustrative example", css=""):
    page(D, name, eyebrow, title, sub, stage, foot, BASE + css)


# ---------------------------------------------------------------- 0 hero: polished quote on one cracked stone foundation
SLW, SLH = 980, 120
stones = [  # polygon points (x, y) in slab coords; each stone sinks a little more
    [(0, 0), (238, 0), (226, 60), (244, SLH), (0, SLH)],
    [(238, 6), (492, 6), (478, 64), (500, SLH + 6), (244, SLH + 6), (226, 60)],
    [(492, 14), (742, 14), (756, 70), (738, SLH + 14), (500, SLH + 14), (478, 64)],
    [(742, 26), (SLW, 34), (SLW, SLH + 34), (738, SLH + 26), (756, 72)],
]
fills = ["#e9e5f6", "#e4dff3", "#ddd7ef", "#d6cfea"]
ico = [("file-spreadsheet", 165), ("database", 425), ("mail", 680), ("warehouse", 910)]
st = "".join(f'<polygon points="{" ".join(f"{x},{y}" for x, y in poly)}" fill="{f}" stroke="#c9c2e0" stroke-width="2"/>'
             for poly, f in zip(stones, fills))
crack = ('<path d="M60 0 L82 30 L70 52 L104 78 L96 120" fill="none" stroke="#e5484d" stroke-width="3.5" stroke-linejoin="round"/>'
         '<path d="M330 6 L318 40 L352 66 L338 96 L360 126" fill="none" stroke="#e5484d" stroke-width="3.5" stroke-linejoin="round"/>'
         '<path d="M352 66 L388 74" fill="none" stroke="#e5484d" stroke-width="2.5"/>'
         '<path d="M600 14 L622 44 L604 82 L632 134" fill="none" stroke="#e5484d" stroke-width="3.5" stroke-linejoin="round"/>'
         '<path d="M860 30 L846 70 L878 102 L866 154" fill="none" stroke="#e5484d" stroke-width="3.5" stroke-linejoin="round"/>'
         '<path d="M846 70 L812 84" fill="none" stroke="#e5484d" stroke-width="2.5"/>')
icons = "".join(f'<g transform="translate({x - 18} {40 + k * 7})" color="#8f86b8">{icon(n, 36, "#8f86b8", 1.6).replace("<svg", "<svg x=\"0\" y=\"0\"")}</g>'
                for k, (n, x) in enumerate(ico))
slab = (f'<svg class="slab" width="{SLW}" height="{SLH + 44}" viewBox="0 0 {SLW} {SLH + 44}">{st}{crack}{icons}'
        f'<rect x="-20" y="{SLH + 18}" width="{SLW + 40}" height="26" fill="#e6e1f3"/>'
        f'<path d="M-20 {SLH + 18} H {SLW + 20}" stroke="#b9b0d6" stroke-width="3"/>'
        + "".join(f'<path d="M{x} {SLH + 42} l14 -18" stroke="#cbc3e2" stroke-width="2"/>' for x in range(-10, SLW + 20, 22))
        + '</svg>')
tags = [("Price sheet", "updated yesterday"), ("ERP sync", "nightly, not run yet"), ("Terms", "renegotiated in an email"), ("Stock", "hours old")]
tg = "".join(f'<div class="tg"><i></i><b>{t}</b><em>{c}</em></div>' for t, c in tags)
P(
    "quote-on-a-cracked-foundation",
    "AI quote generation in B2B",
    "Smart AI on messy data is confidently wrong",
    "The intelligence layer is the easy part. What it stands on decides whether the quote is right.",
    f"""
<div class="col">
<div class="q">
  <div class="qh"><div><div class="lbl" style="color:var(--p700)">{icon("sparkles", 15)} AI-generated quote</div><b>Q-7781 · Delta Fabrication</b></div><div class="spd mono">ready in 4 s</div></div>
  <div class="ql"><span>Hydraulic hose assembly × 120</span><b class="mono">₹1,180</b><i class="x">{icon("triangle-alert", 16)} old price</i></div>
  <div class="ql"><span>Quick coupler × 240</span><b class="mono">₹310</b><i class="x">{icon("triangle-alert", 16)} 0 in stock</i></div>
  <div class="ql"><span>Payment terms</span><b class="mono">Net 60</b><i class="x">{icon("triangle-alert", 16)} now Net 30</i></div>
  <div class="conf"><span>Confidence</span><div class="cb"><i></i></div><b class="mono">96%</b></div>
</div>
{slab}
<div class="tgs">{tg}</div>
</div>
""",
    css="""
.col{position:absolute;left:222px;top:-6px;width:980px;display:flex;flex-direction:column}
.q{position:relative;z-index:2;margin:0 40px;background:#fff;border:2px solid var(--p300);border-radius:22px;padding:20px 26px;box-shadow:0 24px 50px rgba(109,93,246,.16)}
.qh{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:8px}.qh .lbl{display:flex;gap:8px;align-items:center}.qh b{font-size:22px;color:var(--ink)}
.spd{background:var(--green-bg);color:var(--green);border:1px solid var(--green-line);padding:5px 12px;border-radius:8px;font-size:15px}
.ql{display:grid;grid-template-columns:1fr 120px 200px;align-items:center;gap:12px;padding:10px 0;border-top:1px solid #f0eef8;font-size:18px;color:var(--ink)}
.ql b{text-align:right}.x{font-style:normal;display:flex;gap:6px;align-items:center;justify-content:flex-end;color:var(--red);font-size:15px;font-weight:700}
.conf{display:flex;align-items:center;gap:14px;margin-top:10px;font-size:15px;color:var(--mute)}.cb{flex:1;height:10px;border-radius:5px;background:#eef0f5}.cb i{display:block;width:96%;height:100%;border-radius:5px;background:var(--grad)}.conf b{color:var(--ink)}
.slab{display:block;margin-top:-2px;overflow:visible}
.tgs{display:flex;margin-top:4px}
.tg{flex:1;display:flex;flex-direction:column;align-items:center;text-align:center;position:relative;padding-top:14px}
.tg i{position:absolute;top:0;left:50%;width:2px;height:12px;background:#c9c2e0}
.tg b{font-size:17px;color:var(--ink)}.tg em{font-style:normal;font-size:15px;color:var(--red);font-weight:600}
""",
)

# ---------------------------------------------------------------- 1 reality ruler
pins = [("scan-text", "Document parsing", "reads RFQs into structured data", 92, "g", 40),
        ("workflow", "Workflow routing", "useful, often rules wearing an AI label", 66, "a", 250),
        ("puzzle", "Configuration help", "works if rules are structured", 38, "a", 40),
        ("chart-line", "Price optimisation", "needs clean win/loss data most don't have", 14, "r", 250)]
pin_html = ""
for ic, t, s, v, c, top in pins:
    x = int(1424 * v / 100)
    pin_html += f'<div class="pn {c}" style="left:{x}px;top:{top}px"><div class="pc"><span>{icon(ic, 22)}</span><div><b>{t}</b><em>{s}</em></div></div><i class="stem" style="height:{430 - top - 96}px"></i></div>'
ticks = "".join(f'<i style="left:{k * 1424 / 40}px;height:{30 if k % 5 == 0 else 16}px"></i>' for k in range(41))
P(
    "the-reality-ruler",
    "What AI actually does in quoting today",
    "Four claims, measured against what ships",
    "Strip the marketing and AI quoting does four jobs. Only one is proven everywhere.",
    f"""
{pin_html}
<div class="ruler"><div class="tk">{ticks}</div>
  <span class="e l">{icon("cloud", 18)} Mostly aspirational</span><span class="e r">Production-ready {icon("badge-check", 18)}</span></div>
""",
    css="""
.pn{position:absolute;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center}
.pc{display:flex;gap:12px;align-items:center;background:#fff;border:2px solid var(--c);border-radius:18px;padding:14px 18px;width:340px;box-shadow:0 12px 26px rgba(27,19,64,.07)}
.pc span{width:46px;height:46px;border-radius:50%;background:var(--cb);color:var(--c);display:flex;align-items:center;justify-content:center;flex:none}
.pc b{display:block;color:var(--ink);font-size:19px}.pc em{font-style:normal;font-size:15px;color:var(--mute)}
.stem{display:block;width:4px;background:var(--c)}
.pn.g{--c:#12a27e;--cb:#effaf6}.pn.a{--c:#e0a13a;--cb:#fff8eb}.pn.r{--c:#e5484d;--cb:#fff4f4}
.pn:first-child{transform:translateX(-80%)}.pn:last-child .pc{transform:translateX(30%)}
.ruler{position:absolute;left:0;right:0;top:430px;height:70px;border-radius:12px;background:linear-gradient(90deg,#fde2e3,#fff1d6 45%,#dff5ec);border:2px solid #d9d6e8}
.tk{position:absolute;inset:0}.tk i{position:absolute;top:0;width:2px;background:#9aa1b8}
.e{position:absolute;bottom:-36px;display:flex;gap:8px;align-items:center;font-weight:700;font-size:16px}.e.l{left:0;color:var(--red)}.e.r{right:0;color:var(--green)}
""",
)

# ---------------------------------------------------------------- 2 RFQ parsed into structured data
P(
    "rfq-to-structured-lines",
    "Where AI is genuinely proven",
    "A messy RFQ becomes clean quote lines in seconds",
    "Reading PDFs, emails and spreadsheets into structured data is production-ready today, and it saves hours per request.",
    f"""
<div class="mail">
  <div class="mh"><span class="av" style="width:42px;height:42px;background:#f0a93b">RK</span><div><b>Ravi Kulkarni · Delta Fabrication</b><em>Fwd: RE: RE: urgent requirement</em></div></div>
  <p>Hi, pls quote below for our Chakan plant asap.<br>
  <mark class="m1">120 nos</mark> of <mark class="m2">hose assy 1/2" 2-wire, 1.5 m</mark> (same as last time)<br>
  also <mark class="m1">240</mark> <mark class="m2">QC-12 couplers</mark> &amp; <mark class="m1">60 pcs</mark> <mark class="m2">ferrule F-08</mark><br>
  need by <mark class="m3">28th</mark>, deliver to <mark class="m4">Chakan</mark>. our PO no. to follow.<br>Thx, Ravi</p>
  <div class="att">{icon("paperclip", 16)} drawing_rev3.pdf</div>
</div>
<svg class="abs" style="left:640px;top:180px" width="150" height="120" viewBox="0 0 150 120"><path d="M8 60 L130 60" stroke="#8662f2" stroke-width="6" stroke-linecap="round"/><path d="M110 38 L136 60 L110 82" fill="none" stroke="#8662f2" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="ai abs" style="left:675px;top:130px">{icon("scan-text", 26)}</div>
<div class="win tb">
  <div class="wb"><i></i><i></i><i></i><span>Draft quote · extracted</span></div>
  <div style="padding:16px 22px">
    <div class="th"><span>Qty</span><span>Matched SKU</span><span>Match</span></div>
    <div class="tr"><b class="mono q1">120</b><span>HA-12-2W-150 · hose assembly</span><i class="ok">{icon("check", 14, stroke=3)} 98%</i></div>
    <div class="tr"><b class="mono q1">240</b><span>QC-12 · quick coupler</span><i class="ok">{icon("check", 14, stroke=3)} 99%</i></div>
    <div class="tr"><b class="mono q1">60</b><span>F-08 · ferrule</span><i class="ok">{icon("check", 14, stroke=3)} 97%</i></div>
    <div class="meta"><span class="c3">{icon("calendar", 16)} Need by 28 Dec</span><span class="c4">{icon("map-pin", 16)} Chakan plant</span><span class="c5">{icon("user", 16)} Delta Fabrication</span></div>
  </div>
</div>
""",
    css="""
.mail{position:absolute;left:0;top:0;width:640px;height:520px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px 26px;box-shadow:0 14px 30px rgba(27,19,64,.07);transform:rotate(-1.5deg)}
.mh{display:flex;gap:12px;align-items:center;border-bottom:1px solid #f0eef8;padding-bottom:14px;margin-bottom:14px}.mh b{display:block;color:var(--ink);font-size:17px}.mh em{font-style:normal;font-size:14px;color:var(--mute)}
.mail p{font-size:19px;line-height:1.9;color:var(--body)}
mark{padding:1px 4px;border-radius:5px}.m1{background:#ddd5fc;color:#4a3bb5}.m2{background:#dff5ec;color:#0c7a5e}.m3{background:#fff1d6;color:#9a6000}.m4{background:#fde2e3;color:#b4262b}
.att{margin-top:16px;display:flex;gap:8px;align-items:center;font-size:15px;color:var(--mute);background:#f7f6fc;border:1px solid var(--line);border-radius:10px;padding:8px 12px;width:fit-content}
.ai{width:72px;height:72px;border-radius:50%;background:var(--ink);color:var(--p300);display:flex;align-items:center;justify-content:center;box-shadow:0 12px 26px rgba(27,19,64,.25)}
.tb{left:800px;top:20px;width:624px;height:480px}
.th{display:grid;grid-template-columns:80px 1fr 90px;font-size:14px;color:var(--mute);font-weight:600;padding-bottom:8px;border-bottom:2px solid #f0eef8}
.tr{display:grid;grid-template-columns:80px 1fr 90px;align-items:center;padding:16px 0;border-bottom:1px solid #f0eef8;font-size:17px;color:var(--ink)}
.q1{color:#4a3bb5;font-size:19px}.ok{font-style:normal;display:flex;gap:4px;align-items:center;color:var(--green);font-weight:700;font-size:15px}
.meta{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}.meta span{display:flex;gap:6px;align-items:center;font-size:15px;font-weight:600;padding:8px 12px;border-radius:10px}
.c3{background:#fff1d6;color:#9a6000}.c4{background:#fde2e3;color:#b4262b}.c5{background:#f1f2f6;color:#4b5470}
""",
)

# ---------------------------------------------------------------- 3 temple on four pillars
cols = [("package", "Product", "PIM or ERP", "#8662f2"), ("badge-percent", "Pricing", "ERP, spreadsheets, rep memory", "#e5484d"),
        ("warehouse", "Inventory", "WMS, synced hours ago", "#f0a93b"), ("user-round", "Terms", "CRM, ERP, an email thread", "#4b5470")]
pillars = "".join(
    f'<div class="pil" style="left:{150 + i * 300}px"><div class="cap"></div><div class="shaft" style="--c:{c}"><span>{icon(a, 30)}</span><b>{t}</b></div>'
    f'<div class="base"></div><div class="src">{s}</div></div>' for i, (a, t, s, c) in enumerate(cols))
P(
    "four-pillars-of-a-quote",
    "The data problem nobody wants to talk about",
    "Every quote stands on four kinds of data",
    "In most B2B operations each one lives in a different system, on a different update cycle, owned by a different team.",
    f"""
<svg class="abs" style="left:100px;top:0" width="1224" height="110" viewBox="0 0 1224 110"><path d="M20 100 L612 6 L1204 100 Z" fill="#fff" stroke="#c9c6d8" stroke-width="5" stroke-linejoin="round"/>
<text x="612" y="78" text-anchor="middle" font-family="Inter" font-size="30" font-weight="800" fill="#1b1340">An accurate, defensible quote</text></svg>
<div class="beam"></div>
{pillars}
<div class="ground"></div>
""",
    css="""
.beam{position:absolute;left:110px;right:110px;top:104px;height:26px;background:#e8e5f6;border:4px solid #c9c6d8;border-radius:6px}
.pil{position:absolute;top:130px;width:220px;display:flex;flex-direction:column;align-items:center}
.cap{width:220px;height:22px;background:#e8e5f6;border:4px solid #c9c6d8;border-top:none}
.shaft{width:150px;height:250px;background:repeating-linear-gradient(90deg,#fff 0 18px,#f3f1fb 18px 24px);border-left:4px solid #c9c6d8;border-right:4px solid #c9c6d8;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}
.shaft span{width:62px;height:62px;border-radius:50%;background:var(--c);color:#fff;display:flex;align-items:center;justify-content:center}
.shaft b{font-size:19px;color:var(--ink);background:#fff;padding:2px 8px;border-radius:6px}
.base{width:200px;height:20px;background:#e8e5f6;border:4px solid #c9c6d8}
.src{margin-top:16px;font-size:16px;color:var(--mute);text-align:center;width:240px;background:#fff;border:1px dashed #c9c6d8;border-radius:10px;padding:8px 10px}
.ground{position:absolute;left:60px;right:60px;top:422px;height:10px;border-radius:5px;background:#d9d6e8}
""",
)

# ---------------------------------------------------------------- 4 stale snapshot timeline
P(
    "quoting-from-a-stale-snapshot",
    "Why fast isn't the same as right",
    "The AI quoted at 10:15 from a picture taken at 2:00",
    "It can't know the price sheet changed yesterday or the terms changed last week if the sync hasn't caught up.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <line x1="40" y1="250" x2="1384" y2="250" stroke="#c9c6d8" stroke-width="6" stroke-linecap="round"/>
  {''.join(f'<circle cx="{x}" cy="250" r="13" fill="#fff" stroke="{c}" stroke-width="6"/>' for x, c in [(130, "#4b5470"), (480, "#f0a93b"), (820, "#4b5470"), (1190, "#8662f2")])}
  <path d="M820 268 C 820 380, 1040 400, 1150 400" fill="none" stroke="#9aa1b8" stroke-width="4" stroke-dasharray="8 8"/><path d="M1190 266 L 1240 326" stroke="#8662f2" stroke-width="4" stroke-linecap="round"/>
</svg>
<div class="ev" style="left:20px;top:60px"><div class="t mono">Last week</div><b>{icon("handshake", 18)} Terms renegotiated to Net 30</b><span>agreed in an email, CRM not updated</span></div>
<div class="ev a" style="left:360px;top:60px"><div class="t mono">Yesterday 16:00</div><b>{icon("file-spreadsheet", 18)} Price sheet updated</b><span>hose assembly now ₹1,240</span></div>
<div class="ev" style="left:700px;top:290px"><div class="t mono">Today 02:00</div><b>{icon("camera", 18)} Nightly sync snapshot</b><span>the ERP still holds ₹1,180 and Net 60</span></div>
<div class="ev p" style="left:1040px;top:60px"><div class="t mono">Today 10:15</div><b>{icon("sparkles", 18)} AI quote sent</b><span>fast, and built from the 02:00 picture</span></div>
<div class="photo"><div class="ph">{icon("camera", 18)} 02:00 snapshot</div><div class="pr"><span>Hose assembly</span><b class="mono">₹1,180</b></div><div class="pr"><span>Terms</span><b class="mono">Net 60</b></div><div class="wr">{icon("triangle-alert", 16)} wrong at fulfilment</div></div>
""",
    css="""
.ev{position:absolute;width:330px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px;box-shadow:0 10px 24px rgba(27,19,64,.06)}
.ev .t{font-size:14px;color:var(--mute);margin-bottom:6px}.ev b{display:flex;gap:8px;align-items:center;color:var(--ink);font-size:18px}.ev span{display:block;font-size:15px;color:var(--mute);margin-top:4px}
.ev.a{border:2px solid #f3dc9b}.ev.p{border:2px solid var(--p300)}
.photo{position:absolute;left:1150px;top:320px;width:274px;background:#fff;padding:14px 14px 18px;border-radius:6px;box-shadow:0 18px 36px rgba(27,19,64,.16);transform:rotate(4deg);border:1px solid var(--line)}
.ph{display:flex;gap:6px;align-items:center;font-size:14px;color:var(--mute);margin-bottom:8px}
.pr{display:flex;justify-content:space-between;background:#f1f2f6;padding:8px 10px;font-size:15px;color:var(--ink);border-bottom:1px solid #fff;filter:grayscale(1)}
.wr{margin-top:10px;display:flex;gap:6px;align-items:center;font-size:15px;font-weight:700;color:var(--red)}
""",
)

# ---------------------------------------------------------------- 5 maturity mountain
P(
    "the-maturity-mountain",
    "The three levels of AI quoting maturity",
    "Sold the summit, stuck at base camp",
    "Maturity depends less on the AI model and more on the data underneath it.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M0 520 L 380 300 L 520 360 L 860 90 L 960 150 L 1080 40 L 1424 520 Z" fill="#ebe7fd"/>
  <path d="M1080 40 L 1030 110 L 1060 100 L 1080 130 L 1110 96 L 1130 110 Z" fill="#fff"/>
  <path d="M120 500 C 300 470, 360 420, 470 380 S 700 300, 800 220 S 980 120, 1080 46" fill="none" stroke="#8662f2" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round"/>
  <g transform="translate(1080 46)"><line x1="0" y1="0" x2="0" y2="-40" stroke="#1b1340" stroke-width="4"/><path d="M0 -40 L 34 -30 L 0 -20 Z" fill="#12a27e"/></g>
  <g transform="translate(800 222)"><line x1="0" y1="0" x2="0" y2="-34" stroke="#1b1340" stroke-width="4"/><path d="M0 -34 L 28 -26 L 0 -18 Z" fill="#f0a93b"/></g>
  <g transform="translate(250 482)"><path d="M-34 0 L 0 -46 L 34 0 Z" fill="#e5484d"/><path d="M-10 0 L 0 -16 L 10 0 Z" fill="#7a1d20"/></g>
</svg>
<div class="lv l1"><div class="n">Level 1 · base camp</div><b>AI on top of fragmented data</b><span>queries ERP, CRM and spreadsheets at quote time. Faster guessing.</span><div class="tag r">{icon("users", 15)} most implementations are here</div></div>
<div class="lv l2"><div class="n">Level 2</div><b>AI on integrated data</b><span>one layer via middleware, but only as current as the last sync</span></div>
<div class="lv l3"><div class="n">Level 3 · summit</div><b>AI native to the commerce data layer</b><span>pricing, stock, terms and approvals live in the same platform</span><div class="tag g">{icon("megaphone", 15)} what most marketing describes</div></div>
""",
    css="""
.lv{position:absolute;background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px;box-shadow:0 12px 26px rgba(27,19,64,.07)}
.lv .n{font-size:14px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}.lv b{display:block;color:var(--ink);font-size:19px;margin-top:4px}.lv span{display:block;font-size:15px;color:var(--mute);margin-top:4px}
.l1{left:0;top:200px;width:380px}.l2{left:440px;top:90px;width:330px}.l3{left:1110px;top:150px;width:314px}
.tag{margin-top:10px;width:fit-content;display:flex;gap:6px;align-items:center;font-size:14px;font-weight:700;padding:5px 10px;border-radius:8px}
.tag.r{background:var(--red-bg);color:var(--red)}.tag.g{background:var(--green-bg);color:var(--green)}
""",
)

# ---------------------------------------------------------------- 6 explain this price
qs = ["Where does pricing live, and how current is it?", "Does it resolve price, stock and terms at once?",
      "What happens when data is missing?", "Can we audit every price it chose?", "What data must we fix first?"]
P(
    "explain-this-price",
    "What to evaluate when buying AI quoting",
    "Ask the vendor to explain one price, line by line",
    "The questions that matter are about the data architecture, not the model.",
    f"""
<div class="buyer"><span class="av" style="width:64px;height:64px;background:#4b5470">{icon("user-search", 30)}</span><b>Your evaluation team</b></div>
{''.join(f'<div class="qq" style="top:{90 + i * 84}px;transform:rotate({[-1.5, 1, -0.5, 1.5, -1][i]}deg)"><em>{i + 1}</em>{q}</div>' for i, q in enumerate(qs))}
<div class="win qt">
  <div class="wb"><i></i><i></i><i></i><span>Quote Q-7781 · line 1</span></div>
  <div style="padding:18px 22px">
    <div class="line"><span>Hydraulic hose assembly × 120</span><b class="mono">₹1,214</b><em>{icon("info", 16)} Why this price?</em></div>
    <div class="pop">
      <div class="pt">Decision path</div>
      <div class="st"><i>1</i><span>List price ₹1,240</span><code>price book · updated 16:00 yesterday</code></div>
      <div class="st"><i>2</i><span>Tier B contract −2%</span><code>contract C-118 · live</code></div>
      <div class="st"><i>3</i><span>Margin 18.4%, floor 15%</span><code>within approved range</code></div>
      <div class="st"><i>4</i><span>120 in stock, Pune</span><code>inventory · live</code></div>
      <div class="fb">{icon("shield-alert", 18)} If a contract rate is missing: flag for review, never fall back to list price</div>
    </div>
    <div class="line dim"><span>Quick coupler × 240</span><b class="mono">₹305</b><em>{icon("info", 16)} Why this price?</em></div>
  </div>
</div>
""",
    css="""
.buyer{position:absolute;left:0;top:0;display:flex;gap:12px;align-items:center}.buyer b{color:var(--ink);font-size:18px}
.qq{position:absolute;left:30px;width:520px;display:flex;gap:12px;align-items:center;background:#fffdf3;border:1px solid #f0e4b4;border-radius:10px;padding:14px 16px;font-size:17px;color:var(--ink);box-shadow:0 6px 14px rgba(27,19,64,.06)}
.qq em{font-style:normal;width:30px;height:30px;border-radius:50%;background:var(--ink);color:#fff;font-weight:700;font-size:15px;display:flex;align-items:center;justify-content:center;flex:none}
.qt{left:640px;top:0;width:784px;height:520px}
.line{display:grid;grid-template-columns:1fr 120px 170px;align-items:center;gap:10px;padding:12px 14px;background:var(--p50);border:2px solid var(--p300);border-radius:12px;font-size:18px;color:var(--ink)}
.line b{text-align:right}.line em{font-style:normal;display:flex;gap:6px;align-items:center;justify-content:flex-end;color:var(--p700);font-weight:700;font-size:15px}
.line.dim{margin-top:16px;background:#fff;border:1px solid var(--line);color:var(--mute)}
.pop{position:relative;margin:16px 0 0 60px;background:#1b1340;border-radius:16px;padding:18px 20px;color:#fff;box-shadow:0 18px 36px rgba(27,19,64,.3)}
.pop:before{content:"";position:absolute;right:80px;top:-10px;width:20px;height:20px;background:#1b1340;transform:rotate(45deg)}
.pt{font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--p300);margin-bottom:6px}
.st{display:grid;grid-template-columns:30px 1fr auto;align-items:center;gap:10px;padding:9px 0;border-bottom:1px solid rgba(255,255,255,.08);font-size:16px}
.st i{font-style:normal;width:26px;height:26px;border-radius:50%;background:rgba(201,184,250,.18);color:var(--p300);font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center}
.st code{font-family:var(--mono);font-size:13px;color:#b8b3d9}
.fb{margin-top:12px;display:flex;gap:8px;align-items:center;font-size:15px;color:#f8dca4;font-weight:600}
""",
)

# ---------------------------------------------------------------- 7 assemble vs resolve: loose puzzle pieces vs one snapped puzzle
PS = 170  # piece body size
KR = 24   # knob radius


def piece_svg(fill, out=(), hole=()):
    """A real jigsaw outline: knobs on `out` sides, sockets cut into `hole` sides."""
    pad = KR * 2
    w = PS + pad * 2
    x0, y0, x1, y1 = pad, pad, pad + PS, pad + PS
    half = KR * 0.835  # half-chord where the knob circle meets the edge
    def edge(side, ax, ay, bx, by):
        if side not in out and side not in hole:
            return f" L{bx} {by}"
        mx, my = (ax + bx) / 2, (ay + by) / 2
        ux, uy = ((bx - ax) / PS, (by - ay) / PS)
        p1 = (mx - ux * half, my - uy * half)
        p2 = (mx + ux * half, my + uy * half)
        sweep = 1 if side in out else 0
        return f" L{p1[0]:.1f} {p1[1]:.1f} A{KR} {KR} 0 1 {sweep} {p2[0]:.1f} {p2[1]:.1f} L{bx} {by}"
    d = f"M{x0} {y0}" + edge("t", x0, y0, x1, y0) + edge("r", x1, y0, x1, y1) + edge("b", x1, y1, x0, y1) + edge("l", x0, y1, x0, y0) + " Z"
    return (f'<svg class="pz" width="{w}" height="{w}" viewBox="0 0 {w} {w}">'
            f'<path d="{d}" fill="{fill}" stroke="{fill}" stroke-width="8" stroke-linejoin="round"/></svg>')


PIECES = {"product": ("#ddd5fc", "package", "Product", "PIM"), "pricing": ("#fde2e3", "badge-percent", "Pricing", "price sheet"),
          "stock": ("#fff1d6", "warehouse", "Stock", "WMS"), "terms": ("#dcefe8", "file-check", "Terms", "CRM")}


def piece(key, x, y, rot, out, hole, when=None, bad=False):
    fill, ic, t, sys_ = PIECES[key]
    clock = (f'<div class="clk{" bad" if bad else ""}">{icon("clock", 15)} {when}</div>' if when else "")
    return (f'<div class="pc" style="left:{x}px;top:{y}px;transform:rotate({rot}deg)">{piece_svg(fill, out, hole)}'
            f'<div class="pt"><span>{icon(ic, 26)}</span><b>{t}</b><em>{sys_}</em>{clock}</div></div>')


loose = (piece("product", 0, 10, -9, "rb", "", "09:00 today", True)
         + piece("pricing", 300, -10, 7, "b", "l", "yesterday", True)
         + piece("stock", 40, 270, 6, "r", "t", "02:00 sync", True)
         + piece("terms", 330, 250, -6, "", "lt", "last week", True))
G = PS  # snapped pieces sit edge to edge
snapped = (piece("terms", G, G, 0, "", "")
           + piece("stock", 0, G, 0, "r", "")
           + piece("pricing", G, 0, 0, "b", "")
           + piece("product", 0, 0, 0, "rb", ""))
P(
    "jigsaw-loose-or-snapped",
    "Where this connects to platform architecture",
    "Assemble from four systems, or resolve in one",
    "When the platform owns pricing, stock, terms and approvals, the AI reads live data in a single transaction.",
    f"""
<div class="loose">{loose}</div>
<div class="cap l"><b style="color:var(--red)">{icon("puzzle", 18)} Assembled</b>four systems, four snapshots, and they don't fit</div>
<div class="vs">vs</div>
<div class="snap">{snapped}</div>
<div class="cap r"><b style="color:var(--green)">{icon("circle-check", 18)} Resolved in Buyience Nova Core</b>one data layer, everything live at 10:15</div>
""",
    css="""
.pc{position:absolute;width:266px;height:266px}
.pz{position:absolute;left:0;top:0;filter:drop-shadow(0 10px 16px rgba(27,19,64,.10))}
.pt{position:absolute;left:48px;top:48px;width:170px;height:170px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0;padding-top:30px;text-align:center}
.pt span{color:var(--ink);opacity:.75}.pt b{font-size:22px;color:var(--ink)}.pt em{font-style:normal;font-size:15px;color:var(--body)}
.clk{margin-top:6px;display:flex;gap:5px;align-items:center;font-family:var(--mono);font-size:13px;background:#fff;border-radius:999px;padding:3px 10px;color:var(--mute)}
.clk.bad{color:var(--red)}
.loose{position:absolute;left:0;top:-14px;width:620px;height:500px}
.snap{position:absolute;left:900px;top:-40px;width:440px;height:440px}
.live{position:absolute;left:96px;top:430px;width:300px;display:flex;gap:8px;align-items:center;justify-content:center;font-family:var(--mono);font-size:16px;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:999px;padding:6px 14px}
.vs{position:absolute;left:700px;top:200px;width:72px;height:72px;border-radius:50%;background:#fff;border:2px solid var(--line);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px;color:var(--mute)}
.cap{position:absolute;bottom:-6px;font-size:17px;color:var(--mute)}.cap b{display:flex;gap:8px;align-items:center;font-size:19px}
.cap.l{left:0}.cap.r{left:930px}
""",
)

# ---------------------------------------------------------------- 8 readiness gauge
ready = ["Customer pricing is structured, queryable data", "Stock is live across every warehouse", "Configuration rules live in a system",
         "Contract terms are records with an audit trail", "Quotes come out the same whichever rep builds them"]
notyet = ["Pricing lives mostly in spreadsheets", "Customer rates need manual lookups", "Stock is confirmed after the quote goes out",
          "Configuration depends on senior reps", "Quotes went out at prices you couldn't fill"]
ang = -35
nx = 260 + 190 * math.sin(math.radians(ang))
ny = 260 - 190 * math.cos(math.radians(ang))
P(
    "is-your-data-ready",
    "The readiness assessment",
    "Is your data ready for AI quoting?",
    "If the right column sounds like you, the first investment is data infrastructure, not an AI layer.",
    f"""
<div class="list g"><div class="lbl">{icon("circle-check", 16)} Ready signals</div>{''.join(f'<div class="it">{icon("check", 18, stroke=3)}<span>{t}</span></div>' for t in ready)}</div>
<div class="gauge"><svg width="520" height="320" viewBox="0 0 520 320">
  <path d="M60 260 A200 200 0 0 1 193 72" fill="none" stroke="#e5484d" stroke-width="40"/>
  <path d="M193 72 A200 200 0 0 1 327 72" fill="none" stroke="#f0a93b" stroke-width="40"/>
  <path d="M327 72 A200 200 0 0 1 460 260" fill="none" stroke="#12a27e" stroke-width="40"/>
  <line x1="260" y1="260" x2="{nx:.1f}" y2="{ny:.1f}" stroke="#1b1340" stroke-width="10" stroke-linecap="round"/><circle cx="260" cy="260" r="22" fill="#1b1340"/>
  <text x="60" y="305" text-anchor="middle" font-family="Inter" font-size="17" font-weight="700" fill="#e5484d">fix data first</text>
  <text x="460" y="305" text-anchor="middle" font-family="Inter" font-size="17" font-weight="700" fill="#12a27e">AI-ready</text>
</svg><div class="gq">“How clean is the data the AI will use?”</div></div>
<div class="list r"><div class="lbl">{icon("circle-x", 16)} Fix the data first</div>{''.join(f'<div class="it">{icon("x", 18, stroke=3)}<span>{t}</span></div>' for t in notyet)}</div>
""",
    css="""
.list{position:absolute;top:0;width:430px}.list.g{left:0}.list.r{right:0}
.list .lbl{display:flex;gap:8px;align-items:center;margin-bottom:10px}.list.g .lbl{color:var(--green)}.list.r .lbl{color:var(--red)}
.it{display:flex;gap:12px;align-items:center;padding:14px 0;border-bottom:1px dashed var(--line);font-size:18px;color:var(--ink)}
.it svg{flex:none;width:34px;height:34px;padding:8px;border-radius:50%}.list.g .it svg{background:var(--green-bg);color:var(--green)}.list.r .it svg{background:var(--red-bg);color:var(--red)}
.gauge{position:absolute;left:452px;top:60px;width:520px;text-align:center}
.gq{margin-top:20px;font-size:20px;font-weight:700;color:var(--p700)}
""",
)
print("built", len([f for f in os.listdir(D) if f.endswith('.html')]), "slides")
