"""Infographics for 'Why manufacturers need a modern B2B ecommerce platform in 2026'.

Hand-built scenes, one picture per idea (see CLAUDE.md "Blog guide images").
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
CITED = "Research figures as quoted in the article"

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


def person(x, y, color, scale=1.0, walk=False):
    """Small SVG figure (head + body)."""
    leg = '<path d="M-7 46 L-14 66 M7 46 L16 64" stroke="#1b1340" stroke-width="5" stroke-linecap="round"/>' if walk else \
        '<path d="M-7 46 L-8 66 M7 46 L8 66" stroke="#1b1340" stroke-width="5" stroke-linecap="round"/>'
    return (f'<g transform="translate({x} {y}) scale({scale})"><circle cx="0" cy="0" r="11" fill="#f1c6a3"/>'
            f'<path d="M-15 48 C-15 22 -9 14 0 14 C9 14 15 22 15 48 Z" fill="{color}"/>{leg}</g>')


# ---------------------------------------------------------------- 0 hero: buyers walking to the easier shop
walkers = "".join(person(470 + i * 82, 330 + (i % 2) * 14, "#a07cf5", 1.0, True) for i in range(4))
stay = "".join(person(130 + (i % 3) * 52, 300 + (i // 3) * 92, "#9aa1b8") for i in range(5))
P(
    "the-quiet-switch",
    "B2B ecommerce for manufacturers",
    "Buyers don't complain. They switch.",
    "44% of B2B buyers will change supplier if the digital buying experience falls short, often without telling you.",
    f"""
<div class="shop old">
  <div class="awn r"></div>
  <div class="sn">Your sales desk</div>
  <div class="door"><div class="sign">{icon("phone", 18)} Call us for pricing</div><div class="hours mono">Mon–Fri 9–5</div><div class="closed">CLOSED</div></div>
</div>
<div class="shop new">
  <div class="awn g"></div>
  <div class="sn">A competitor's portal</div>
  <div class="screen">
    <div class="sr"><span>Your price</span><b class="mono">₹1,240</b></div>
    <div class="sr"><span>In stock</span><b class="mono">340</b></div>
    <div class="btn">{icon("repeat", 16)} Reorder</div>
  </div>
  <div class="open">{icon("moon", 16)} Open 24/7</div>
</div>
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M330 440 C 600 470, 800 470, 1060 430" fill="none" stroke="#c9b8fa" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round"/>
  <path d="M1040 416 L1066 430 L1042 448" fill="none" stroke="#c9b8fa" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  {walkers}
</svg>
<div class="stat"><b>44%</b><span>would switch supplier over a poor digital experience</span></div>
""",
    foot=CITED,
    css="""
.shop{position:absolute;top:30px;width:330px;height:470px;border-radius:16px 16px 6px 6px;background:#fff;border:1px solid var(--line);box-shadow:0 18px 40px rgba(27,19,64,.08);overflow:hidden}
.shop.old{left:0}.shop.new{right:0}
.awn{height:54px;background:repeating-linear-gradient(90deg,var(--c1) 0 40px,#fff 40px 80px);border-bottom:4px solid var(--c1)}
.awn.r{--c1:#c9c6d8}.awn.g{--c1:#8662f2}
.sn{text-align:center;font-weight:700;color:var(--ink);font-size:20px;margin:14px 0}
.door{margin:0 auto;width:200px;height:320px;border:6px solid #c9c6d8;border-bottom:none;border-radius:100px 100px 0 0;background:#f3f2f8;position:relative}
.sign{position:absolute;left:-20px;right:-20px;top:70px;background:#fff;border:2px solid #9aa1b8;border-radius:8px;padding:8px 10px;font-weight:700;font-size:15px;color:#4b5470;display:flex;gap:6px;align-items:center;justify-content:center;transform:rotate(-4deg)}
.hours{position:absolute;left:0;right:0;top:136px;text-align:center;font-size:14px;color:var(--mute)}
.closed{position:absolute;left:30px;right:30px;top:200px;text-align:center;font-weight:800;letter-spacing:.2em;color:#fff;background:#9aa1b8;border-radius:8px;padding:8px 0;font-size:18px}
.screen{margin:0 24px;background:#1b1340;border-radius:14px;padding:18px 18px}
.sr{display:flex;justify-content:space-between;color:#cfc8f5;font-size:16px;padding:8px 0;border-bottom:1px solid rgba(255,255,255,.1)}.sr b{color:#fff}
.btn{margin-top:14px;background:var(--p600);color:#fff;font-weight:700;border-radius:10px;padding:10px;text-align:center;display:flex;gap:8px;justify-content:center;align-items:center}
.open{margin:22px auto 0;width:fit-content;display:flex;gap:8px;align-items:center;font-weight:700;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:999px;padding:6px 14px}
.stat{position:absolute;left:470px;top:40px;width:480px;text-align:center}
.stat b{display:block;font-size:120px;font-weight:800;line-height:1;letter-spacing:-.04em;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.stat span{display:block;margin-top:8px;font-size:20px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 1 jars: digital share of revenue + staircase
def jar(pct, label, color):
    h = int(300 * pct / 100)
    coins = "".join(f'<i style="bottom:{6 + k * 16}px;left:{20 + (k % 3) * 8}px"></i>' for k in range(h // 16))
    return f"""<div class="jar"><div class="lid"></div><div class="glass"><div class="fill" style="height:{h}px;background:{color}">{coins}</div>
<div class="pc">{pct}%</div></div><div class="jl">{label}</div></div>"""


steps = [("2024", "$2.297T", 200), ("", "", 250), ("", "", 300), ("2028", "$3T+", 360)]
P(
    "digital-is-the-main-channel",
    "The market has already moved",
    "Digital is now the biggest channel, not a side door",
    "More than half of US B2B revenue comes through digital channels, and the total keeps climbing.",
    f"""
<div class="jars">{jar(45, "2023", "linear-gradient(180deg,#ddd5fc,#c9b8fa)")}{jar(56, "Now", "linear-gradient(180deg,#a07cf5,#6d5df6)")}
  <svg class="abs" style="left:200px;top:120px" width="90" height="60" viewBox="0 0 90 60"><path d="M6 40 C 30 6, 60 6, 84 30" fill="none" stroke="#12a27e" stroke-width="4" stroke-linecap="round"/><path d="M70 26 L85 31 L80 16" fill="none" stroke="#12a27e" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <div class="jcap"><b>Share of US B2B revenue</b><span>from digital channels</span></div>
</div>
<div class="stairs">
  {''.join(f'<div class="stp" style="height:{h}px"><b class="mono">{v}</b><span>{y}</span></div>' for y, v, h in steps)}
  <svg class="abs climber" width="70" height="90" viewBox="-35 -14 70 90">{person(0, 0, "#12a27e", 1.0, True)}</svg>
  <div class="scap"><b>US B2B ecommerce site sales</b><span>+10.5% in 2024, projected past $3T by 2028</span></div>
</div>
<div class="mfg">
  <div class="pie"><svg width="150" height="150" viewBox="0 0 40 40"><circle cx="20" cy="20" r="20" fill="#eef0f5"/><circle cx="20" cy="20" r="10" fill="none" stroke="#f0a93b" stroke-width="20" stroke-dasharray="15.71 62.83" transform="rotate(-90 20 20)"/></svg>{icon("factory", 30, "#fff")}</div>
  <b>≈ 1 in 4</b><span>B2B ecommerce revenue dollars went to manufacturing in 2025</span>
</div>
""",
    foot=CITED,
    css="""
.jars{position:absolute;left:0;top:0;width:500px;height:520px}
.jar{position:absolute;bottom:60px;width:200px;display:flex;flex-direction:column;align-items:center}
.jar:nth-child(1){left:0}.jar:nth-child(2){left:290px}
.lid{width:130px;height:22px;border-radius:8px;background:#9aa1b8;margin-bottom:-4px;z-index:1}
.glass{position:relative;width:180px;height:320px;border:5px solid #c9c6d8;border-radius:24px 24px 34px 34px;background:rgba(255,255,255,.7);overflow:hidden}
.fill{position:absolute;left:0;right:0;bottom:0}
.fill i{position:absolute;width:120px;height:12px;border-radius:50%;border:2px solid rgba(255,255,255,.55)}
.pc{position:absolute;left:0;right:0;top:24px;text-align:center;font-size:44px;font-weight:800;color:var(--ink)}
.jl{margin-top:10px;font-size:18px;font-weight:700;color:var(--mute)}
.jcap{position:absolute;left:0;right:0;bottom:0;text-align:center}.jcap b{color:var(--ink);font-size:18px}.jcap span{font-size:16px;color:var(--mute);margin-left:6px}
.stairs{position:absolute;left:560px;top:0;width:500px;height:520px;display:flex;align-items:flex-end;gap:0;padding-bottom:60px}
.stp{flex:1;background:linear-gradient(180deg,#bfe8d9,#dff5ec);border-top:6px solid var(--green);display:flex;flex-direction:column;justify-content:flex-start;align-items:center;padding-top:14px}
.stp b{font-size:24px;color:var(--ink)}.stp span{font-size:15px;color:var(--mute)}
.climber{left:300px;top:60px}
.scap{position:absolute;left:0;right:0;bottom:0;text-align:center}.scap b{color:var(--ink);font-size:18px;display:block}.scap span{font-size:15px;color:var(--mute)}
.mfg{position:absolute;right:0;top:40px;width:300px;background:#fff;border:1px solid var(--line);border-radius:24px;padding:26px;text-align:center;box-shadow:0 14px 30px rgba(27,19,64,.06)}
.pie{position:relative;width:150px;height:150px;margin:0 auto 14px}.pie>svg:last-child{position:absolute;left:84px;top:30px}
.mfg b{display:block;font-size:34px;font-weight:800;color:var(--ink)}.mfg span{display:block;font-size:16px;color:var(--mute);margin-top:6px}
""",
)

# ---------------------------------------------------------------- 2 starting line: 4 of 5 unprepared
runners = [("coffee", "still on spreadsheets", False), ("phone", "orders by phone", False), ("ready", "", True),
           ("mail", "quotes by email", False), ("clock", "“next year”", False)]
lanes = ""
for i, (ic, cap, ready) in enumerate(runners):
    x = 60 + i * 270
    if ready:
        fig = (f'<g transform="translate({x + 100} 255) scale(1.6) translate(0 -20)"><circle cx="18" cy="-6" r="16" fill="#f1c6a3"/>'
               f'<path d="M-30 40 C -10 6, 20 4, 36 10 L 20 40 Z" fill="#12a27e"/>'
               f'<path d="M-30 40 L-56 70 M 20 40 L 46 70" stroke="#1b1340" stroke-width="7" stroke-linecap="round"/>'
               f'<path d="M30 14 L 52 50" stroke="#1b1340" stroke-width="6" stroke-linecap="round"/></g>')
    else:
        fig = person(x + 115, 180, "#c9c6d8", 2.4)
    lanes += fig
    lanes += f'<rect x="{x}" y="340" width="230" height="10" rx="5" fill="{"#12a27e" if ready else "#d9d6e8"}"/>'
cards = "".join(
    f'<div class="rc {"go" if r else ""}" style="left:{60 + i * 270 - 10}px">{icon("zap" if r else ic, 20)}<span>{"Ready to sell online" if r else c}</span></div>'
    for i, (ic, c, r) in enumerate(runners))
P(
    "four-in-five-arent-ready",
    "The opening most manufacturers miss",
    "Four in five sellers aren't ready. That's your head start.",
    "Just 20% of B2B sellers say they feel prepared for the future of digital selling.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <rect x="0" y="352" width="1424" height="120" rx="20" fill="#ebe7fd"/>
  {''.join(f'<line x1="{30 + i * 270}" y1="352" x2="{30 + i * 270}" y2="472" stroke="#fff" stroke-width="4"/>' for i in range(6))}
  <rect x="0" y="352" width="1424" height="12" fill="#fff" opacity=".8"/>
  {lanes}
</svg>
{cards}
<div class="big"><b>20%</b><span>feel prepared</span></div>
""",
    foot=CITED,
    css="""
.rc{position:absolute;top:400px;width:250px;display:flex;align-items:center;justify-content:center;gap:8px;font-size:16px;font-weight:600;color:var(--mute)}
.rc.go{color:var(--green);font-weight:800}
.big{position:absolute;right:0;top:0;text-align:right}.big b{display:block;font-size:96px;font-weight:800;color:var(--green);line-height:1;letter-spacing:-.04em}
.big span{font-size:18px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 3 the shortlist clipboard
P(
    "the-shortlist-before-the-call",
    "They've decided before they call",
    "Off the shortlist means out of the deal",
    "Buyers finish 60%+ of the journey before contacting anyone, then buy from their shortlist 85–95% of the time.",
    f"""
<div class="journey">
  <div class="lbl" style="color:var(--mute)">The buying journey</div>
  <div class="track"><div class="done"><span>{icon("search", 18)} research</span><span>{icon("bot", 18)} AI comparisons</span><span>{icon("star", 18)} reviews</span></div>
  <div class="call">{icon("phone-call", 20)}<em>first call to a vendor</em></div></div>
  <div class="ticks"><span>0%</span><span style="left:62%">60%+</span><span style="left:100%">100%</span></div>
  <div class="you">{icon("eye-off", 18)} If your prices and specs aren't online, you're invisible here</div>
</div>
<div class="clip">
  <div class="clamp"></div>
  <div class="ch lbl">Shortlist · hydraulic fittings</div>
  <div class="li"><i>{icon("check", 16, stroke=3)}</i><span>Supplier A</span><em>prices online</em></div>
  <div class="li"><i>{icon("check", 16, stroke=3)}</i><span>Supplier B</span><em>self-serve portal</em></div>
  <div class="li"><i>{icon("check", 16, stroke=3)}</i><span>Supplier C</span><em>live stock</em></div>
  <div class="li"><i>{icon("check", 16, stroke=3)}</i><span>Supplier D</span><em>reorder in a click</em></div>
  <div class="li x"><i>{icon("x", 16, stroke=3)}</i><span>You</span><em>“call for a quote”</em></div>
  <div class="hand mono">85–95% buy from this list</div>
</div>
""",
    foot=CITED,
    css="""
.journey{position:absolute;left:0;top:110px;width:780px}
.track{position:relative;margin-top:18px;height:120px;border-radius:60px;background:#eef0f5;overflow:visible}
.done{position:absolute;left:0;top:0;bottom:0;width:62%;border-radius:60px;background:linear-gradient(90deg,#ddd5fc,#a07cf5);display:flex;align-items:center;justify-content:space-around;padding:0 20px}
.done span{display:flex;gap:6px;align-items:center;color:#fff;font-weight:700;font-size:16px;background:rgba(27,19,64,.25);padding:6px 12px;border-radius:999px}
.call{position:absolute;left:62%;top:-56px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center}
.call svg{background:var(--ink);color:#fff;border-radius:50%;padding:12px;width:52px;height:52px}
.call em{font-style:normal;font-size:14px;color:var(--ink);font-weight:700;margin-top:-90px;white-space:nowrap;order:-1}
.ticks{position:relative;height:30px;margin-top:40px;font-size:15px;color:var(--mute)}.ticks span{position:absolute;transform:translateX(-50%)}.ticks span:first-child{transform:none}
.you{margin-top:40px;display:flex;align-items:center;gap:10px;font-size:18px;color:var(--red);font-weight:600;background:var(--red-bg);border:1px solid var(--red-line);border-radius:14px;padding:14px 18px;width:fit-content}
.clip{position:absolute;right:30px;top:-10px;width:470px;height:520px;background:#fff;border:10px solid #c8a77c;border-radius:20px;padding:44px 32px 20px;box-shadow:0 22px 46px rgba(27,19,64,.14);transform:rotate(2.5deg)}
.clamp{position:absolute;left:50%;top:-26px;transform:translateX(-50%);width:150px;height:44px;border-radius:10px;background:#9aa1b8;box-shadow:inset 0 -6px 0 #7d849c}
.ch{color:var(--mute);margin-bottom:12px}
.li{display:grid;grid-template-columns:34px 1fr auto;align-items:center;gap:12px;padding:13px 0;border-bottom:2px solid #f0eef8;font-size:20px;color:var(--ink);font-weight:600}
.li i{width:30px;height:30px;border-radius:50%;background:var(--green);color:#fff;display:flex;align-items:center;justify-content:center}
.li em{font-style:normal;font-size:15px;color:var(--mute);font-weight:400}
.li.x{color:var(--faint);text-decoration:line-through;text-decoration-color:var(--red);text-decoration-thickness:3px}.li.x i{background:var(--red)}
.hand{margin-top:18px;font-size:17px;color:var(--p700);transform:rotate(-2deg)}
""",
)

# ---------------------------------------------------------------- 4 a $50k self-serve checkout
P(
    "big-orders-without-a-call",
    "They want to buy big without talking to you",
    "A $50,000 order, placed without a phone call",
    "97% of B2B buyers say they'd self-serve purchases over $50,000. Some already place $500,000 orders that way.",
    f"""
<div class="win co">
  <div class="wb"><i></i><i></i><i></i><span>Checkout · Plant 2 maintenance order</span></div>
  <div style="padding:18px 24px">
    <div class="ln"><span>CNC spindle motor · 7.5 kW</span><b class="mono">2 × $12,400</b></div>
    <div class="ln"><span>Linear guide rail set</span><b class="mono">6 × $2,150</b></div>
    <div class="ln"><span>Servo drive</span><b class="mono">4 × $3,900</b></div>
    <div class="ln"><span>Contract discount</span><b class="mono g">−4%</b></div>
    <div class="ln"><span>Terms</span><b class="mono">Net 30</b></div>
    <div class="tot"><span>Total</span><b class="mono">$51,168</b></div>
    <div class="place">{icon("shopping-cart", 22)} Place order</div>
  </div>
  <div class="cursor">{icon("mouse-pointer-2", 40, "#1b1340")}</div>
</div>
<div class="phone"><svg width="200" height="260" viewBox="0 0 200 260"><rect x="40" y="30" width="120" height="210" rx="20" fill="#fff" stroke="#c9c6d8" stroke-width="6"/><rect x="56" y="56" width="88" height="140" rx="6" fill="#f3f2f8"/><circle cx="100" cy="216" r="9" fill="#c9c6d8"/>
  <path d="M20 70 Q 6 90 20 110 M8 60 Q -12 90 8 120" fill="none" stroke="#c9c6d8" stroke-width="4" stroke-linecap="round"/></svg>
  <div class="ph">{icon("phone-off", 18)} Sales line: no call needed</div></div>
<div class="facts">
  <div class="f"><b>97%</b><span>would self-serve purchases over $50,000</span></div>
  <div class="f"><b>68%</b><span>of millennial buyers prefer self-service research to a rep</span></div>
</div>
""",
    foot=CITED + " · illustrative order",
    css="""
.co{left:0;top:0;width:620px;height:520px}
.ln{display:flex;justify-content:space-between;padding:11px 0;border-bottom:1px solid #f0eef8;font-size:17px;color:var(--body)}.ln b{color:var(--ink);font-size:16px}.ln b.g{color:var(--green)}
.tot{display:flex;justify-content:space-between;align-items:baseline;margin-top:14px}.tot span{font-size:18px;color:var(--mute)}.tot b{font-size:40px;color:var(--ink);font-weight:600}
.place{margin-top:16px;background:var(--p600);color:#fff;border-radius:14px;padding:16px;font-size:20px;font-weight:700;display:flex;gap:10px;justify-content:center;align-items:center;box-shadow:0 10px 24px rgba(109,93,246,.35)}
.cursor{position:absolute;left:350px;top:440px}
.phone{position:absolute;left:680px;top:60px;text-align:center}
.ph{margin-top:-4px;display:flex;gap:8px;align-items:center;justify-content:center;font-size:15px;color:var(--mute);font-weight:600}
.facts{position:absolute;right:0;top:20px;width:420px;display:flex;flex-direction:column;gap:20px}
.f{background:#fff;border:1px solid var(--line);border-radius:22px;padding:22px 26px}
.f b{display:block;font-size:64px;font-weight:800;line-height:1;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.f span{display:block;margin-top:8px;font-size:17px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 5 their price, their stock: annotated product page
P(
    "their-price-their-stock-their-terms",
    "What buyers expect when they log in",
    "Their price, their stock, their terms, without asking",
    "Contract pricing, live availability and one-click reorder on the product page itself.",
    f"""
<div class="win pp">
  <div class="wb"><i></i><i></i><i></i><span>Logged in as Kaveri Pumps · Buyer</span></div>
  <div class="pb">
    <div class="img">{icon("cog", 90, "#c9b8fa", 1.4)}</div>
    <div class="inf">
      <div class="nm">Mechanical seal kit · MS-40</div>
      <div class="pr"><b class="mono">₹2,860</b><s class="mono">₹3,250</s><span class="tag p">your contract price</span></div>
      <div class="vb"><span>50+ <b class="mono">₹2,740</b></span><span>200+ <b class="mono">₹2,610</b></span></div>
      <div class="st">{icon("circle-check", 18)} 340 in stock · Pune warehouse</div>
      <div class="tm">{icon("calendar", 18)} Net 30 on your account</div>
      <div class="row" style="gap:10px;margin-top:14px"><div class="b1">{icon("repeat", 18)} Reorder last order</div><div class="b2">Add to cart</div></div>
    </div>
  </div>
  <div class="tabs"><span>{icon("history", 16)} Order history</span><span>{icon("file-down", 16)} Invoices</span><span>{icon("truck", 16)} Delivery tracking</span><span>{icon("moon", 16)} 24/7</span></div>
</div>
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M760 132 C 830 132, 850 90, 930 80" fill="none" stroke="#8662f2" stroke-width="3" stroke-dasharray="6 7"/>
  <path d="M700 268 C 800 268, 840 250, 930 240" fill="none" stroke="#12a27e" stroke-width="3" stroke-dasharray="6 7"/>
  <path d="M640 398 C 780 400, 840 410, 930 400" fill="none" stroke="#f0a93b" stroke-width="3" stroke-dasharray="6 7"/>
</svg>
<div class="note" style="top:40px">{icon("badge-percent", 22, "#6d5df6")}<div><b>Their contract and volume prices</b><span>no “ask sales” step</span></div></div>
<div class="note" style="top:200px">{icon("warehouse", 22, "#12a27e")}<div><b>Real-time inventory</b><span>known before they order</span></div></div>
<div class="note" style="top:360px">{icon("repeat", 22, "#c27803")}<div><b>One-click reorder</b><span>repeat purchases drive most B2B revenue</span></div></div>
""",
    css="""
.pp{left:0;top:0;width:760px;height:520px}
.pb{display:flex;gap:26px;padding:26px}
.img{width:230px;height:300px;border-radius:16px;background:var(--p50);display:flex;align-items:center;justify-content:center;flex:none}
.inf{flex:1}.nm{font-size:24px;font-weight:700;color:var(--ink)}
.pr{display:flex;align-items:baseline;gap:12px;margin-top:14px}.pr b{font-size:36px;color:var(--ink);font-weight:600}.pr s{color:var(--faint);font-size:18px}
.tag{font-size:13px;font-weight:700;padding:4px 10px;border-radius:8px}.tag.p{background:var(--p100);color:var(--p700)}
.vb{display:flex;gap:10px;margin-top:12px}.vb span{font-size:15px;color:var(--mute);background:#f7f6fc;border:1px solid var(--line);border-radius:10px;padding:6px 10px}.vb b{color:var(--ink)}
.st{margin-top:16px;display:flex;gap:8px;align-items:center;color:var(--green);font-weight:600;font-size:17px}
.tm{margin-top:10px;display:flex;gap:8px;align-items:center;color:var(--body);font-size:17px}
.b1{background:var(--p600);color:#fff;border-radius:12px;padding:12px 16px;font-weight:700;display:flex;gap:8px;align-items:center;font-size:16px}
.b2{border:1px solid var(--line);border-radius:12px;padding:12px 16px;font-weight:600;color:var(--ink);font-size:16px}
.tabs{display:flex;gap:10px;padding:0 26px}.tabs span{flex:1;display:flex;gap:6px;align-items:center;justify-content:center;font-size:15px;color:var(--body);background:#f7f6fc;border:1px solid var(--line);border-radius:10px;padding:10px 0}
.note{position:absolute;left:940px;width:484px;display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 20px;box-shadow:0 10px 24px rgba(27,19,64,.05)}
.note b{display:block;font-size:19px;color:var(--ink)}.note span{font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 6 data on islands
isl = [("mail", "Email", "customer history", 40, 30), ("file-spreadsheet", "Spreadsheets", "pricing", 520, 0),
       ("receipt", "Accounting", "orders", 60, 330), ("warehouse", "Another system", "inventory", 540, 340)]
islands = "".join(
    f'<div class="isl" style="left:{x}px;top:{y}px"><svg width="300" height="150" viewBox="0 0 300 150"><ellipse cx="150" cy="104" rx="146" ry="40" fill="#c6ecdf"/><ellipse cx="150" cy="92" rx="132" ry="36" fill="#e8f7f0"/></svg>'
    f'<div class="ii"><span>{icon(a, 26)}</span><b>{b}</b><em>{c}</em></div></div>' for a, b, c, x, y in isl)
P(
    "data-on-four-islands",
    "Why the old setup fails",
    "Four systems and nobody has the full picture",
    "History in email, prices in spreadsheets, orders in accounting, stock somewhere else. Every question waits.",
    f"""
<div class="sea"></div>
{islands}
<svg class="abs" style="left:0;top:0" width="900" height="520" viewBox="0 0 900 520">
  <path d="M300 120 L 470 230" stroke="#9aa1b8" stroke-width="4" stroke-dasharray="14 12"/><path d="M640 160 L 520 250" stroke="#9aa1b8" stroke-width="4" stroke-dasharray="14 12"/>
  <path d="M310 410 L 440 330" stroke="#9aa1b8" stroke-width="4" stroke-dasharray="14 12"/><path d="M640 400 L 540 330" stroke="#9aa1b8" stroke-width="4" stroke-dasharray="14 12"/>
</svg>
<div class="rep"><span class="av" style="width:74px;height:74px;background:#8662f2">{icon("headset", 34)}</span><div class="bubble" style="left:-40px;top:86px;width:230px;text-align:center">“Let me check and get back to you.”</div></div>
<div class="side">
  <div class="sq"><div class="lbl" style="color:var(--red)">{icon("timer", 16)} A quote today</div><b class="mono">2–3 days</b><span>history, stock, price rules, a calculation, an email, then back-and-forth</span></div>
  <div class="sq"><div class="lbl" style="color:var(--amber)">{icon("scale", 16)} Pricing by feel</div><span>one rep gives margin away, another prices too high and loses</span></div>
</div>
""",
    css="""
.sea{position:absolute;left:0;top:20px;width:900px;height:480px;border-radius:40px;background:repeating-linear-gradient(170deg,#f1f0fb 0 26px,#eceaf8 26px 30px)}
.isl{position:absolute;width:300px;height:170px}.isl>svg{position:absolute;left:0;top:20px}
.ii{position:absolute;left:0;right:0;top:34px;display:flex;flex-direction:column;align-items:center}
.ii span{width:56px;height:56px;border-radius:16px;background:#fff;color:#4b5470;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 18px rgba(27,19,64,.1)}
.ii b{margin-top:6px;color:var(--ink);font-size:18px}.ii em{font-style:normal;font-size:15px;color:var(--mute)}
.rep{position:absolute;left:418px;top:200px}
.side{position:absolute;right:0;top:20px;width:470px;display:flex;flex-direction:column;gap:20px}
.sq{background:#fff;border:1px solid var(--line);border-radius:22px;padding:22px 24px}
.sq .lbl{display:flex;gap:8px;align-items:center}.sq b{display:block;font-size:44px;color:var(--red);font-weight:600;margin-top:6px}.sq span{display:block;font-size:17px;color:var(--mute);margin-top:6px}
""",
)

# ---------------------------------------------------------------- 7 the AI chat that leaves you out
P(
    "ai-builds-the-shortlist",
    "AI is now part of the buying decision",
    "The buyer asks an AI. Can it find your prices?",
    "Buyers use AI to compare vendors and draft RFPs. Clear, extractable pricing and specs are how you get named.",
    f"""
<div class="win ch">
  <div class="wb"><i></i><i></i><i></i><span>AI assistant</span></div>
  <div style="padding:22px 24px">
    <div class="q">Compare suppliers for 40 mm mechanical seals with delivery to Pune in under a week.</div>
    <div class="a">
      <div class="ah">{icon("sparkles", 18)} Three suppliers publish prices and stock:</div>
      <div class="ar"><b>Supplier A</b><span>₹2,860 · 340 in stock · Net 30</span></div>
      <div class="ar"><b>Supplier B</b><span>₹2,940 · ships in 3 days</span></div>
      <div class="ar"><b>Supplier C</b><span>₹3,010 · live portal</span></div>
      <div class="miss">{icon("circle-help", 16)} 1 supplier found, no public pricing: not compared</div>
    </div>
  </div>
</div>
<div class="gauges">
  {''.join(f'<div class="g"><svg width="170" height="100" viewBox="0 0 170 100"><path d="M15 90 A70 70 0 0 1 155 90" fill="none" stroke="#eef0f5" stroke-width="18" stroke-linecap="round"/><path d="M15 90 A70 70 0 0 1 155 90" fill="none" stroke="{c}" stroke-width="18" stroke-linecap="round" stroke-dasharray="{220 * v / 100} 300"/></svg><b>{v}%</b><span>{t}</span></div>' for v, t, c in [(89, "of B2B buyers use generative AI for research", "#8662f2"), (95, "say AI is at least a consideration in the purchase", "#a07cf5"), (62, "are mandated or pushed to pick solutions with AI", "#c847e9")])}
</div>
""",
    foot=CITED + " · illustrative chat",
    css="""
.ch{left:0;top:0;width:720px;height:520px}
.q{margin-left:auto;width:fit-content;max-width:520px;background:var(--p600);color:#fff;border-radius:18px 18px 4px 18px;padding:14px 18px;font-size:18px}
.a{margin-top:20px;background:#f7f6fc;border:1px solid var(--line);border-radius:18px 18px 18px 4px;padding:16px 20px}
.ah{display:flex;gap:8px;align-items:center;font-weight:700;color:var(--p700);font-size:17px;margin-bottom:6px}
.ar{display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px dashed var(--line);font-size:17px}.ar b{color:var(--ink)}.ar span{color:var(--mute);font-family:var(--mono);font-size:15px}
.miss{margin-top:12px;display:flex;gap:8px;align-items:center;color:var(--red);font-size:16px;font-weight:600}
.gauges{position:absolute;right:0;top:0;width:640px;height:520px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.g{background:#fff;border:1px solid var(--line);border-radius:22px;padding:20px;display:flex;flex-direction:column;align-items:center;text-align:center}
.g:first-child{grid-column:1/3;flex-direction:row;gap:26px;text-align:left}
.g b{font-size:44px;font-weight:800;color:var(--ink);margin-top:-30px}.g:first-child b{margin-top:0}
.g span{font-size:16px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 8 factory hub
mods = [("sparkles", "AI Quote Engine", "price in under 2 hours, never below your floor", 0, 10),
        ("messages-square", "Digital Sales Room", "counter-offers and terms, same day", 0, 200),
        ("store", "B2B storefront", "their prices, 24/7, even at midnight", 0, 390),
        ("warehouse", "Orders & inventory", "in stock, shipped, running low", 1070, 60),
        ("bell-ring", "Smart automation", "follow-ups and expiring-quote alerts", 1070, 300)]
mc = "".join(f'<div class="md" style="left:{x}px;top:{y}px"><span>{icon(a, 24)}</span><div><b>{b}</b><em>{c}</em></div></div>' for a, b, c, x, y in mods)
P(
    "one-platform-around-the-factory",
    "Buyience Nova Core for manufacturers",
    "Quoting, selling and stock, wired into one platform",
    "Each piece answers a gap above: slow quotes, guessed prices, scattered data and buyers who want self-service.",
    f"""
<svg class="abs" style="left:0;top:0" width="1424" height="520" viewBox="0 0 1424 520">
  {''.join(f'<path d="M{sx} {sy} C {cx} {sy}, {cx} 260, {ex} 260" fill="none" stroke="#c9b8fa" stroke-width="5"/>' for sx, sy, cx, ex in [(350, 55, 470, 560), (350, 245, 470, 560), (350, 435, 470, 560), (1070, 105, 960, 870), (1070, 345, 960, 870)])}
</svg>
<div class="fac">
  <svg width="320" height="300" viewBox="0 0 320 300">
    <rect x="200" y="20" width="36" height="110" fill="#9aa1b8"/><rect x="250" y="50" width="30" height="80" fill="#b5bacb"/>
    <circle cx="220" cy="8" r="12" fill="#e8e5f6"/><circle cx="238" cy="-4" r="9" fill="#efedf9"/>
    <path d="M20 130 L90 90 L90 130 L160 90 L160 130 L230 90 L230 130 L300 130 L300 280 L20 280 Z" fill="#6d5df6"/>
    {''.join(f'<rect x="{44 + k * 64}" y="170" width="40" height="40" rx="6" fill="#ddd5fc"/>' for k in range(4))}
    <rect x="130" y="220" width="60" height="60" rx="6" fill="#1b1340"/>
  </svg>
  <div class="fl">Your manufacturing business</div>
  <div class="setup">{icon("timer", 16)} store ready in under 10 minutes</div>
</div>
{mc}
""",
    foot="Turnaround as stated by Buyience in the article",
    css="""
.fac{position:absolute;left:552px;top:40px;width:320px;text-align:center}
.fl{margin-top:8px;font-weight:700;color:var(--ink);font-size:19px}
.setup{margin:12px auto 0;width:fit-content;display:flex;gap:8px;align-items:center;font-size:15px;font-weight:700;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);padding:6px 14px;border-radius:999px}
.md{position:absolute;width:354px;display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:20px;padding:18px 20px;box-shadow:0 12px 26px rgba(27,19,64,.06)}
.md span{width:50px;height:50px;border-radius:50%;background:var(--p100);color:var(--p700);display:flex;align-items:center;justify-content:center;flex:none}
.md b{display:block;color:var(--ink);font-size:19px}.md em{font-style:normal;font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 9 hourglass: the cost of waiting
sand_top = "M60 40 L260 40 C 260 120, 190 150, 168 200 L152 200 C 130 150, 60 120, 60 40 Z"
P(
    "the-cost-of-waiting",
    "The cost of waiting",
    "Every quarter you wait, the gap gets more expensive",
    "The easiest supplier to buy from wins. Waiting quietly costs you in four ways.",
    f"""
<div class="hg">
<svg width="320" height="520" viewBox="0 0 320 520">
  <rect x="30" y="6" width="260" height="22" rx="8" fill="#1b1340"/><rect x="30" y="492" width="260" height="22" rx="8" fill="#1b1340"/>
  <path d="M60 28 C 60 150, 150 210, 150 260 C 150 310, 60 370, 60 492 L260 492 C 260 370, 170 310, 170 260 C 170 210, 260 150, 260 28 Z" fill="rgba(255,255,255,.8)" stroke="#c9c6d8" stroke-width="6"/>
  <path d="M86 120 C 120 170, 150 200, 156 250 L164 250 C 170 200, 200 170, 234 120 Z" fill="#f0a93b"/>
  <rect x="157" y="250" width="6" height="200" fill="#f0a93b"/>
  <path d="M70 488 C 100 420, 140 400, 160 392 C 180 400, 220 420, 250 488 Z" fill="#f0a93b"/>
</svg></div>
<div class="costs">
  <div class="cs" style="left:0;top:40px">{icon("hourglass", 24)}<div><b>Slower sales cycles</b><span>customers wait for answers to simple questions</span></div></div>
  <div class="cs" style="left:0;top:220px">{icon("trending-up", 24)}<div><b>Rising cost of sales</b><span>reps burn hours on quoting and order tracking</span></div></div>
  <div class="cs" style="left:940px;top:40px">{icon("circle-x", 24)}<div><b>Lost deals</b><span>to competitors who made buying easier</span></div></div>
  <div class="cs" style="left:940px;top:220px">{icon("user-minus", 24)}<div><b>Quiet customer loss</b><span>accounts switch without telling you why</span></div></div>
</div>
<div class="start">“You don't have to start perfectly. But in 2026, you do have to start.”</div>
""",
    css="""
.hg{position:absolute;left:552px;top:0}
.costs{position:absolute;inset:0}
.cs{position:absolute;width:484px;display:flex;gap:18px;align-items:center;padding:10px 0;color:var(--amber)}
.cs svg{flex:none;width:64px;height:64px;padding:18px;border-radius:50%;background:var(--amber-bg);border:2px solid #f3dc9b}
.cs:nth-child(n+3){flex-direction:row-reverse;text-align:right}.cs b{display:block;color:var(--ink);font-size:21px}.cs span{font-size:17px;color:var(--mute)}
.start{position:absolute;left:0;width:460px;top:420px;font-size:20px;font-weight:600;color:var(--p700);line-height:1.4}
""",
)
print("built", len([f for f in os.listdir(D) if f.endswith('.html')]), "slides")
