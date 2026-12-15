import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.r{background:var(--red-bg);color:var(--red)}.ic.n{background:#eef0f5;color:#4b5470}.ic.s{background:var(--p700);color:#fff}
.ic.o{background:#fff1e3;color:#c2560a}
.tag{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.tag.n{color:#4b5470}.tag.p{color:var(--p700)}.tag.r{color:var(--red)}.tag.g{color:var(--green)}.tag.o{color:#c2560a}
.chip.a{background:#fff4d6;color:var(--amber);border:1px solid #f3dc9b}
.chip.s{background:#eef0f5;color:#4b5470;border:1px solid #dde1ea}
.pin{width:34px;height:34px;border-radius:50%;background:#c847e9;color:#fff;font-weight:800;font-size:16px;display:inline-flex;align-items:center;justify-content:center;flex:none}
.win{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;box-shadow:0 14px 34px rgba(27,19,64,.08)}
.wb{display:flex;align-items:center;gap:7px;background:#f3f1fd;padding:12px 16px;font-size:14px;color:var(--mute)}
.wb i{width:11px;height:11px;border-radius:50%;background:var(--p300)}.wb span{margin-left:10px}
.av{width:44px;height:44px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none;background:#fff1e3;color:#c2560a}
"""

# ---------------------------------------------------------------- 0 hero: five questions on one product page
qs = [
    ("1", "Is this my price?", "q1"),
    ("2", "Can I actually get it?", "q2"),
    ("3", "Will it go through on our terms?", "q3"),
    ("4", "I’ve ordered this before", "q4"),
    ("5", "I need to talk to someone", "q5"),
]
P(
    "five-buyer-questions",
    "What B2B buyers need from a storefront",
    "Five questions every buyer asks when they log in",
    "A storefront wins when it answers all five accurately enough that nobody has to phone you.",
    f"""
<div class="win shop">
  <div class="wb"><i></i><i></i><i></i><span>store · signed in as Contractor B</span><span class="me">{icon("user-round", 15)} Contractor B</span></div>
  <div class="pp">
    <div class="img">{icon("package", 70, stroke=1.6)}</div>
    <div class="info">
      <div class="nm">Hex bolt M10 · zinc</div>
      <div class="pr"><span class="lab">Your price</span><b class="mono">₹36</b><span class="was mono">₹42 list</span><span class="pin s">1</span></div>
      <div class="st"><span class="dot"></span>600 available · 2 warehouses<span class="pin s">2</span></div>
      <div class="tm">{icon("calendar-clock", 16)} On account · Net 30<span class="pin s">3</span></div>
      <div class="btns"><span class="b1">{icon("rotate-ccw", 16)} Reorder last order<span class="pin s">4</span></span><span class="b2">{icon("message-square", 16)} Ask for a quote<span class="pin s">5</span></span></div>
    </div>
  </div>
  <div class="vstrip"><span class="k">Your volume prices</span><span class="v">1–499 <b class="mono">₹36</b></span><span class="v on">500+ <b class="mono">₹34</b></span><span class="v">2,000+ <b class="mono">₹32</b></span></div>
</div>
<div class="qcol">{"".join(f'<div class="q"><span class="pin">{n}</span><span>{t}</span></div>' for n, t, c in qs)}</div>
<div class="buyer"><div class="av">{icon("user-round", 26)}</div></div>
""",
    foot="Illustrative example",
    css=SHARED + """
.shop{position:absolute;left:0;top:0;bottom:0;width:880px}
.me{margin-left:auto!important;display:flex;gap:6px;align-items:center;background:#fff;border-radius:999px;padding:4px 12px;color:var(--ink);font-weight:600}
.pp{display:flex;gap:30px;padding:30px}
.img{width:250px;height:250px;border-radius:20px;background:linear-gradient(145deg,#f3f1fd,#e6defd);color:var(--p600);display:flex;align-items:center;justify-content:center;flex:none}
.info{flex:1;display:flex;flex-direction:column;gap:14px}
.nm{font-size:28px;font-weight:800;color:var(--ink)}
.pr{display:flex;align-items:baseline;gap:12px}.pr .lab{font-size:15px;color:var(--mute)}.pr b{font-size:40px;color:var(--ink)}.pr .was{font-size:17px;color:var(--faint);text-decoration:line-through}
.st,.tm{display:flex;align-items:center;gap:10px;font-size:18px;font-weight:600;color:var(--ink)}
.st .dot{width:12px;height:12px;border-radius:50%;background:var(--green)}.tm svg{color:var(--p700)}
.btns{display:flex;gap:12px;margin-top:6px;flex-wrap:wrap}
.btns span{display:flex;align-items:center;gap:8px;border-radius:12px;padding:12px 16px;font-size:17px;font-weight:700}
.b1{background:var(--p700);color:#fff}.b2{background:#fff;color:var(--ink);border:1px solid var(--line)}
.pin.s{width:26px;height:26px;font-size:13px;margin-left:4px;box-shadow:0 0 0 3px #fff}
.qcol{position:absolute;left:930px;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:space-between}
.q{display:flex;align-items:center;gap:14px;background:#fff;border:1px solid var(--line);border-radius:18px 18px 18px 4px;padding:16px 20px;font-size:20px;font-weight:700;color:var(--ink);box-shadow:0 6px 16px rgba(27,19,64,.05)}
.buyer{display:none}
.vstrip{margin:0 30px;display:flex;gap:12px;align-items:center;border-top:1px solid var(--line);padding-top:20px}
.vstrip .k{font-size:15px;color:var(--mute);font-weight:600;margin-right:6px}
.vstrip .v{border:1px solid var(--line);border-radius:10px;padding:9px 14px;font-size:16px;color:var(--body)}.vstrip .v b{color:var(--ink);margin-left:6px}
.vstrip .v.on{background:var(--green-bg);border-color:var(--green-line);color:var(--green);font-weight:700}.vstrip .v.on b{color:var(--green)}
""",
)

# ---------------------------------------------------------------- 1 what buyers say (Gartner)
P(
    "buyers-want-it-to-agree",
    "Why a B2B storefront is not a smaller B2C shop",
    "Buyers go it alone, if the site matches your reps",
    "Three findings from Gartner’s B2B buyer surveys, across industries.",
    f"""
<div class="card pn">
  <div class="tag p">{icon("user-round-x", 16)} Prefer a rep-free experience</div>
  <div class="bars">
    <div class="bc"><div class="bv" style="height:61%"><b>61%</b></div><span>Jun 2025</span></div>
    <div class="bc"><div class="bv hi" style="height:67%"><b>67%</b></div><span>Mar 2026</span></div>
  </div>
</div>
<div class="card pn mid">
  <div class="tag r">{icon("triangle-alert", 16)} Saw inconsistencies</div>
  <div class="big">69%</div>
  <div class="cap2">of buyers found a supplier’s website disagreed with what its sellers said</div>
  <div class="vs">
    <div class="sv"><span class="k">{icon("globe", 15)} Website</span><b class="mono">₹40</b></div>
    <div class="ne">≠</div>
    <div class="sv"><span class="k">{icon("phone", 15)} Rep</span><b class="mono">₹36</b></div>
  </div>
</div>
<div class="card pn">
  <div class="tag o">{icon("frown", 16)} Purchase regret, rep-free buyers</div>
  <div class="gauge">
    <svg width="320" height="180" viewBox="0 0 320 180">
      <path d="M30 160 A130 130 0 0 1 290 160" stroke="#eceaf8" stroke-width="30" fill="none" stroke-linecap="round"/>
      <path d="M30 160 A130 130 0 0 1 233 54" stroke="#c2560a" stroke-width="30" fill="none" stroke-linecap="round"/>
    </svg>
    <div class="gv">+23%</div>
  </div>
  <div class="gs"><b>higher purchase regret</b> than buyers who involved a sales rep</div>
</div>
""",
    foot="Source: Gartner B2B buyer surveys, June 2025 and March 2026; purchase regret, Gartner 2021",
    css=SHARED + """
.pn{position:absolute;top:0;bottom:0;width:452px;padding:24px 26px;display:flex;flex-direction:column}
.pn:nth-child(1){left:0}.pn.mid{left:486px;border:2px solid var(--red-line)}.pn:nth-child(3){right:0}
.bars{flex:1;display:flex;align-items:flex-end;justify-content:center;gap:50px;padding-top:20px}
.bc{display:flex;flex-direction:column;align-items:center;gap:10px;height:100%;justify-content:flex-end}
.bv{width:120px;border-radius:16px 16px 6px 6px;background:var(--p300);display:flex;justify-content:center;padding-top:14px;max-height:330px}
.bv b{font-size:34px;font-weight:800;color:var(--ink)}.bv.hi{background:linear-gradient(180deg,#8b5cf6,#6d5df6)}.bv.hi b{color:#fff}
.bc span{font-size:17px;color:var(--mute);font-weight:600}
.big{margin-top:18px;font-size:110px;line-height:1;font-weight:800;color:var(--red);letter-spacing:-.03em}
.cap2{margin-top:12px;font-size:19px;color:var(--body);line-height:1.35}
.vs{margin-top:auto;display:flex;align-items:center;gap:12px}
.sv{flex:1;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px}
.sv .k{display:flex;gap:6px;align-items:center;font-size:14px;color:var(--mute);font-weight:600}.sv b{display:block;margin-top:4px;font-size:32px;color:var(--ink)}
.ne{font-size:40px;font-weight:800;color:var(--red)}
.gauge{position:relative;margin:60px auto 0;width:320px;height:180px}
.gv{position:absolute;left:0;right:0;bottom:4px;text-align:center;font-size:56px;font-weight:800;color:#c2560a}
.gs{margin-top:auto;font-size:19px;color:var(--body);text-align:center;line-height:1.35}.gs b{color:var(--ink)}
""",
)

# ---------------------------------------------------------------- 2 is this my price? three logins, three prices
accts = [
    ("Contractor A", "Contractor tier", "40", "#fff1e3", "#c2560a"),
    ("Reseller C", "Reseller tier", "38", "#e8f0ff", "#2f6fe0"),
    ("Contractor B", "Contract price", "36", "var(--p100)", "var(--p700)"),
]
P(
    "same-product-three-prices",
    "“Is this my price?”",
    "Same product, three logins, three correct prices",
    "Each buyer sees the price their own agreement produces, with the volume break before the cart.",
    f"""
<div class="cols">
{"".join(f'''<div class="win acc">
  <div class="wb"><i></i><i></i><i></i><span>store · signed in</span></div>
  <div class="ab">
    <div class="who"><div class="av" style="background:{bg};color:{fg}">{icon("user-round", 22)}</div><div><b>{n}</b><small>{t}</small></div></div>
    <div class="pn">Hex bolt M10 · zinc</div>
    <div class="px mono">₹{p}<small>/ pc</small></div>
    <div class="vb"><div class="vr"><span>1–499</span><b class="mono">₹{p}</b></div><div class="vr on"><span>500+</span><b class="mono">₹{int(p) - 2}</b></div></div>
    <div class="add">{icon("shopping-cart", 16)} Add 500 · ₹{int(p) - 2} each</div>
  </div>
</div>''' for n, t, p, bg, fg in accts)}
</div>
<div class="src">{icon("database", 20)} One set of price rules <span>{icon("arrow-right", 16)}</span> the storefront <span>{icon("plus", 14)}</span> the rep’s phone quote</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.cols{position:absolute;left:0;right:0;top:0;height:420px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.acc:nth-child(3){border:2px solid var(--p300)}
.ab{padding:18px 22px;display:flex;flex-direction:column;gap:12px}
.who{display:flex;gap:12px;align-items:center}.who b{display:block;font-size:19px;color:var(--ink)}.who small{font-size:14px;color:var(--mute)}
.pn{font-size:16px;color:var(--mute);padding-top:8px;border-top:1px solid var(--line)}
.px{font-size:48px;font-weight:700;color:var(--ink);line-height:1}.px small{font-size:18px;color:var(--mute);margin-left:6px;font-family:Inter}
.vb{display:flex;flex-direction:column;gap:6px}
.vr{display:flex;justify-content:space-between;border:1px solid var(--line);border-radius:10px;padding:8px 12px;font-size:16px;color:var(--body)}
.vr.on{background:var(--green-bg);border-color:var(--green-line);color:var(--green);font-weight:700}.vr b{color:inherit}
.add{margin-top:4px;display:flex;justify-content:center;gap:8px;align-items:center;background:var(--p700);color:#fff;border-radius:12px;padding:12px;font-size:17px;font-weight:700}
.src{position:absolute;left:0;right:0;bottom:0;height:74px;display:flex;align-items:center;justify-content:center;gap:14px;background:var(--ink);color:#fff;border-radius:18px;font-size:20px;font-weight:700}
.src span{display:flex;color:#c9b8fa}
""",
)

# ---------------------------------------------------------------- 3 can I actually get it?
P(
    "stock-you-can-rely-on",
    "“Can I actually get it, and when?”",
    "Show stock the buyer can actually have",
    "Stock already promised to someone else isn’t available. Say so before checkout, and say what happens next.",
    f"""
<div class="card wh">
  <div class="tag n">{icon("warehouse", 16)} Behind the number · M10 hex bolt</div>
  <div class="sb">
    <div class="seg av2" style="width:66.7%"><b>600</b><span>available</span></div>
    <div class="seg pr2" style="width:33.3%"><b>300</b><span>promised</span></div>
  </div>
  <div class="lg"><span><i class="a"></i>On hand 900 across 2 warehouses</span><span><i class="p"></i>Reserved for confirmed orders</span></div>
  <div class="wh2">
    <div class="w"><span>{icon("warehouse", 18)} Pune</span><b class="mono">400</b></div>
    <div class="w"><span>{icon("warehouse", 18)} Chennai</span><b class="mono">200</b></div>
  </div>
  <div class="sees"><span class="k">{icon("eye", 15)} Buyer sees</span><span class="pill"><i></i>600 available now</span><span class="fresh">{icon("refresh-cw", 15)} updated 2 minutes ago</span></div>
</div>
<div class="win cart">
  <div class="wb"><i></i><i></i><i></i><span>cart</span></div>
  <div class="cb">
    <div class="line"><span>Hex bolt M10 × <b class="mono">1,000</b></span></div>
    <div class="warn">{icon("triangle-alert", 18)} Only 600 available now</div>
    <div class="opts">
      <div class="o">{icon("package-check", 18)} Ship 600 now, 400 later</div>
      <div class="o">{icon("clock", 18)} Backorder all 1,000</div>
      <div class="o">{icon("message-square", 18)} Talk to us</div>
    </div>
    <div class="eta">{icon("truck", 17)} Next 400 expected in 5 working days</div>
  </div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.wh{position:absolute;left:0;top:0;bottom:0;width:780px;padding:24px 28px}
.sb{margin-top:26px;display:flex;height:96px;border-radius:18px;overflow:hidden}
.seg{display:flex;flex-direction:column;justify-content:center;padding:0 22px;color:#fff}
.seg b{font-size:34px;font-weight:800;line-height:1}.seg span{font-size:16px;margin-top:4px;opacity:.9}
.av2{background:linear-gradient(90deg,#16b98e,#12a27e)}
.pr2{background:repeating-linear-gradient(135deg,#9aa3ba 0 14px,#b4bbcd 14px 28px)}
.lg{margin-top:14px;display:flex;gap:28px;font-size:15px;color:var(--mute)}.lg span{display:flex;gap:8px;align-items:center}
.lg i{width:14px;height:14px;border-radius:4px}.lg .a{background:var(--green)}.lg .p{background:#9aa3ba}
.wh2{margin-top:24px;display:grid;grid-template-columns:1fr 1fr;gap:14px}
.w{display:flex;justify-content:space-between;align-items:center;border:1px solid var(--line);border-radius:14px;padding:16px 18px;font-size:18px;color:var(--ink)}
.w span{display:flex;gap:8px;align-items:center;color:var(--body)}.w span svg{color:#4b5470}.w b{font-size:24px}
.sees{position:absolute;left:28px;right:28px;bottom:24px;display:flex;gap:14px;align-items:center;background:var(--p50);border:1px solid var(--p200);border-radius:14px;padding:14px 16px}
.sees .k{display:flex;gap:6px;align-items:center;font-size:14px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--p700)}
.sees .pill{display:flex;gap:8px;align-items:center;background:#fff;border-radius:999px;padding:7px 14px;font-size:17px;font-weight:700;color:var(--ink)}.sees .pill i{width:11px;height:11px;border-radius:50%;background:var(--green)}
.fresh{display:flex;gap:6px;align-items:center;font-size:15px;font-weight:600;color:var(--green)}
.cart{position:absolute;right:0;top:0;bottom:0;width:600px;border:2px solid var(--p300)}
.cb{padding:24px;display:flex;flex-direction:column;gap:16px}
.line{font-size:22px;color:var(--ink);font-weight:600;padding-bottom:14px;border-bottom:1px solid var(--line)}
.warn{display:flex;gap:10px;align-items:center;background:var(--amber-bg);border:1px solid #f3dc9b;color:var(--amber);border-radius:12px;padding:14px 16px;font-size:19px;font-weight:700}
.opts{display:flex;flex-direction:column;gap:10px}
.o{display:flex;gap:12px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:15px 16px;font-size:18px;font-weight:600;color:var(--ink)}
.eta{display:flex;gap:8px;align-items:center;font-size:16px;color:var(--mute);font-weight:600}.eta svg{color:#4b5470}
.o svg{color:var(--p700)}.o:first-child{border:2px solid var(--p700);background:var(--p50)}
""",
)

# ---------------------------------------------------------------- 4 on our terms: checkout
P(
    "checkout-on-their-terms",
    "“Will this go through on our terms?”",
    "Checkout on account, in their currency",
    "Many business buyers never use a card. They order against terms and a credit limit.",
    f"""
<div class="win co">
  <div class="wb"><i></i><i></i><i></i><span>checkout · Contractor B</span></div>
  <div class="cb">
    <div class="lb">Pay with</div>
    <div class="pm on"><span class="rd"><i></i></span>{icon("calendar-clock", 20)}<b>On account · Net 30</b><span class="chip g">{icon("check", 13)} your terms</span></div>
    <div class="pm"><span class="rd"></span>{icon("credit-card", 20)}<b>Card</b></div>
    <div class="row2">
      <div class="f"><div class="lb">Currency</div><div class="v">{icon("coins", 18)} INR ₹ · as quoted</div></div>
      <div class="f"><div class="lb">PO reference</div><div class="v ph">PO-88213</div></div>
    </div>
    <div class="tot"><span>Order total</span><b class="mono">₹45,000</b><span class="chip g">{icon("check", 13)} within credit limit</span></div>
    <div class="place">{icon("check", 18)} Place order on account</div>
  </div>
</div>
<div class="side">
  <div class="card cl">
    <div class="tag n">{icon("gauge", 16)} Credit limit</div>
    <div class="mt"><div class="u" style="width:58%"></div><div class="n2" style="width:9%"></div></div>
    <div class="ml"><span><i class="u"></i>Used ₹2.9L</span><span><i class="n2"></i>This order ₹0.45L</span><span>Limit ₹5L</span></div>
  </div>
  <div class="card ap">
    <div class="tag a">{icon("users", 16)} Larger accounts may also need</div>
    <div class="al"><span>{icon("file-text", 16)} Their own PO</span><span>{icon("user-check", 16)} Approval chain</span><span>{icon("wallet", 16)} Spend limit per user</span></div>
    <div class="ask">Ask your biggest accounts first, and check the platform supports it.</div>
  </div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.tag.a{color:var(--amber)}
.co{position:absolute;left:0;top:0;bottom:0;width:760px}
.cb{padding:22px 26px;display:flex;flex-direction:column;gap:12px}
.lb{font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--faint)}
.pm{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:14px;padding:15px 16px;font-size:19px;color:var(--ink)}
.pm svg{color:#4b5470}.pm .chip{margin-left:auto;font-size:14px;padding:4px 10px}
.pm.on{border:2px solid var(--p700);background:var(--p50)}.pm.on svg{color:var(--p700)}
.rd{width:22px;height:22px;border-radius:50%;border:2px solid #cfd4e2;display:flex;align-items:center;justify-content:center}
.pm.on .rd{border-color:var(--p700)}.rd i{width:11px;height:11px;border-radius:50%;background:var(--p700)}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:4px}
.f .v{margin-top:6px;display:flex;gap:8px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:12px 14px;font-size:17px;color:var(--ink);font-weight:600}
.f .v svg{color:#4b5470}.f .ph{font-family:var(--mono);font-weight:500}
.tot{display:flex;align-items:center;gap:14px;border-top:1px solid var(--line);padding-top:14px;font-size:17px;color:var(--mute)}.tot b{font-size:24px;color:var(--ink)}.tot .chip{margin-left:auto;font-size:14px;padding:4px 10px}
.place{margin-top:6px;display:flex;justify-content:center;gap:10px;align-items:center;background:var(--p700);color:#fff;border-radius:14px;padding:16px;font-size:19px;font-weight:700}
.side{position:absolute;left:790px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:20px}
.cl{padding:22px 24px}
.mt{margin-top:18px;height:30px;border-radius:15px;background:#eceaf8;display:flex;overflow:hidden}
.mt .u{background:#9aa3ba}.mt .n2{background:var(--p700)}
.ml{margin-top:12px;display:flex;justify-content:space-between;font-size:15px;color:var(--mute)}
.ml span{display:flex;gap:6px;align-items:center}.ml i{width:12px;height:12px;border-radius:3px}.ml i.u{background:#9aa3ba}.ml i.n2{background:var(--p700)}
.ap{flex:1;padding:22px 24px;border:1px solid #f3dc9b;background:linear-gradient(180deg,#fff,#fffaf0)}
.al{margin-top:16px;display:flex;flex-direction:column;gap:10px}
.al span{display:flex;gap:10px;align-items:center;font-size:18px;font-weight:600;color:var(--ink);background:#fff;border:1px dashed #f3dc9b;border-radius:12px;padding:11px 14px}
.al svg{color:var(--amber)}
.ask{margin-top:14px;font-size:16px;color:var(--body)}
""",
)

# ---------------------------------------------------------------- 5 reorder: shortest path
P(
    "reorder-shortest-path",
    "“I’ve ordered this before”",
    "Make reordering the shortest path on the site",
    "Repeating a 12-line order should take a few clicks, at today’s price for the account.",
    f"""
<div class="lane long">
  <div class="tag r">{icon("search", 16)} Through the catalogue</div>
  <div class="steps">
    {"".join(f'<span class="s">{icon("search", 15)} Search</span><span class="s">{icon("plus", 15)} Add</span>' for _ in range(12))}
  </div>
  <div class="note">{icon("repeat", 16)} Find each part again, twelve times, and hope the price is right</div>
  <div class="cnt r">24+ clicks</div>
</div>
<div class="lane short">
  <div class="tag g">{icon("rotate-ccw", 16)} From order history</div>
  <div class="hist">
    <div class="oh"><span class="mono">ORD-1186 · 12 lines</span><span class="m">3 weeks ago</span><span class="rb">{icon("rotate-ccw", 15)} Reorder</span></div>
    <div class="oh dim"><span class="mono">ORD-1142 · 8 lines</span><span class="m">2 months ago</span><span class="rb o">Reorder</span></div>
  </div>
  <div class="flow"><span class="c">1</span>{icon("arrow-right", 18)}<span class="c">2</span>{icon("arrow-right", 18)}<span class="c">3</span><span class="done">{icon("check", 16)} 12 lines in cart · today’s account prices</span></div>
  <div class="cnt g">3 clicks</div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.lane{position:absolute;left:0;right:0;border-radius:22px;padding:20px 24px}
.long{top:0;height:220px;background:#fff;border:2px dashed var(--red-line)}
.short{bottom:0;height:280px;background:linear-gradient(180deg,#fff,#f2fbf7);border:2px solid var(--green-line)}
.steps{margin-top:16px;display:flex;flex-wrap:wrap;gap:7px;max-width:1110px}
.s{display:flex;gap:5px;align-items:center;background:#f6f5fb;border:1px solid var(--line);border-radius:9px;padding:7px 10px;font-size:14px;color:var(--body);font-weight:600}
.note{margin-top:14px;display:flex;gap:8px;align-items:center;font-size:17px;font-weight:600;color:var(--red)}
.more{align-self:center;font-size:17px;font-weight:700;color:var(--red);margin-left:6px}
.cnt{position:absolute;right:24px;top:50%;transform:translateY(-50%);font-size:40px;font-weight:800;letter-spacing:-.02em}
.cnt.r{color:var(--red)}.cnt.g{color:var(--green)}
.hist{margin-top:12px;display:flex;flex-direction:column;gap:10px;max-width:900px}
.oh{display:flex;align-items:center;gap:18px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 18px;font-size:18px;color:var(--ink)}
.oh .m{color:var(--mute);font-size:16px}.oh .rb{margin-left:auto;display:flex;gap:6px;align-items:center;background:var(--p700);color:#fff;border-radius:10px;padding:8px 14px;font-size:16px;font-weight:700}
.oh .rb.o{background:#fff;color:var(--p700);border:1px solid var(--p300)}
.oh.dim{opacity:.7}
.flow{margin-top:14px;display:flex;align-items:center;gap:10px;color:var(--mute)}
.flow .c{width:38px;height:38px;border-radius:50%;background:var(--green);color:#fff;font-weight:800;font-size:17px;display:flex;align-items:center;justify-content:center}
.done{margin-left:10px;display:flex;gap:8px;align-items:center;font-size:18px;font-weight:700;color:var(--green)}
""",
)

# ---------------------------------------------------------------- 6 talk to someone: the handoff
P(
    "handoff-to-a-person",
    "“I need to talk to someone”",
    "Self-service for routine orders, a person for the rest",
    "When an order needs judgment, the quote request carries the items and the account to the rep.",
    f"""
<div class="start card">{icon("shopping-cart", 22)}<b>Buyer’s order</b></div>
<svg class="fk" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M250 260 C 330 260, 330 95, 420 95" stroke="#12a27e" stroke-width="4" fill="none"/>
  <path d="M250 260 C 330 260, 330 380, 420 380" stroke="#6d5df6" stroke-width="4" fill="none"/>
  <path d="M760 380 L 820 380" stroke="#6d5df6" stroke-width="4" fill="none"/>
  <path d="M1110 380 L 1160 380" stroke="#6d5df6" stroke-width="4" fill="none"/>
</svg>
<div class="rt card">
  <div class="tag g">{icon("zap", 16)} Routine</div>
  <div class="rl"><span>Repeat order</span><span>Known price</span><span>In stock</span></div>
  <div class="trail"><span>{icon("shopping-cart", 15)} Cart</span>{icon("arrow-right", 15)}<span>{icon("calendar-clock", 15)} On account</span>{icon("arrow-right", 15)}<span>{icon("package-check", 15)} Order placed</span><em>no call needed</em></div>
  <div class="ck">{icon("check", 18)} Checks out alone</div>
</div>
<div class="cx card">
  <div class="tag p">{icon("brain", 16)} Needs judgment</div>
  <div class="rl"><span>New site</span><span>Unusual quantity</span><span>Substitution</span><span>Price to agree</span></div>
  <div class="qb">{icon("message-square", 16)} Ask for a quote <small>items attached</small></div>
</div>
<div class="rep card">
  <div class="tag n">{icon("headset", 16)} Rep picks it up with</div>
  <div class="ctx"><span>{icon("eye", 15)} What they viewed</span><span>{icon("history", 15)} Account history</span><span>{icon("list", 15)} 4 items</span></div>
</div>
<div class="dsr card">
  <div class="tag p">{icon("messages-square", 16)} Digital Sales Room</div>
  <div class="rv"><span class="mono">v1</span><span class="mono">v2</span><span class="mono on">v3</span></div>
  <div class="bub">{icon("user-check", 14)} ₹34 · owner approved</div>
  <div class="ap">{icon("circle-check-big", 16)} Approved order</div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.start{position:absolute;left:0;top:210px;width:250px;height:100px;display:flex;gap:12px;align-items:center;justify-content:center;font-size:20px;color:var(--ink)}
.start svg{color:var(--p700)}
.fk{position:absolute;left:0;top:0}
.rt{position:absolute;left:420px;top:0;width:1004px;height:190px;padding:20px 24px;border:2px solid var(--green-line);background:linear-gradient(180deg,#fff,#f2fbf7)}
.rl{margin-top:14px;display:flex;gap:10px;flex-wrap:wrap}
.rl span{background:#fff;border:1px solid var(--line);border-radius:10px;padding:8px 14px;font-size:17px;font-weight:600;color:var(--ink)}
.ck{position:absolute;right:24px;top:50%;transform:translateY(-50%);display:flex;gap:10px;align-items:center;background:var(--green);color:#fff;border-radius:14px;padding:16px 22px;font-size:20px;font-weight:700}
.rt .rl{max-width:560px}
.trail{margin-top:20px;display:flex;align-items:center;gap:10px;color:var(--mute)}
.trail span{display:flex;gap:6px;align-items:center;font-size:16px;font-weight:600;color:var(--green)}
.trail em{font-style:normal;margin-left:8px;font-size:15px;color:var(--mute)}
.cx{position:absolute;left:420px;top:230px;width:340px;bottom:0;padding:20px 22px;border:2px solid var(--p300)}
.cx .rl span{font-size:15px;padding:7px 11px}
.qb{position:absolute;left:22px;right:22px;bottom:20px;display:flex;gap:8px;align-items:center;background:var(--p700);color:#fff;border-radius:12px;padding:13px 14px;font-size:17px;font-weight:700}
.qb small{margin-left:auto;font-size:13px;font-weight:600;color:#e6defd}
.rep{position:absolute;left:820px;top:230px;width:290px;bottom:0;padding:20px 22px}
.ctx{margin-top:16px;display:flex;flex-direction:column;gap:10px}
.ctx span{display:flex;gap:8px;align-items:center;border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-size:16px;font-weight:600;color:var(--ink)}.ctx svg{color:#4b5470}
.dsr{position:absolute;left:1160px;right:0;top:230px;bottom:0;padding:20px 20px;background:linear-gradient(180deg,#fff,#f6f3ff);border:2px solid var(--p300)}
.rv{margin-top:18px;display:flex;gap:8px}
.rv span{flex:1;text-align:center;border:1px solid var(--line);border-radius:10px;padding:9px 0;font-size:16px;color:var(--mute);background:#fff}
.rv .on{border:2px solid var(--p700);color:var(--p700);font-weight:700}
.bub{margin-top:14px;white-space:nowrap;display:flex;gap:6px;align-items:center;width:fit-content;background:#fff;border:1px solid var(--line);border-radius:12px;padding:8px 12px;font-size:15px;font-weight:600;color:var(--ink)}
.bub.me{margin-left:auto;margin-top:8px;background:var(--p700);color:#fff;border:0}
.ap{position:absolute;left:20px;right:20px;bottom:20px;display:flex;gap:8px;align-items:center;justify-content:center;background:var(--green);color:#fff;border-radius:12px;padding:13px;font-size:17px;font-weight:700}
""",
)
print("built", D)
