import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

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


def flow(steps, tone):
    out = ""
    for k, (ic, t, sub) in enumerate(steps):
        if k:
            out += f'<div class="ar3 {tone}">{icon("arrow-right", 22)}</div>'
        out += f'<div class="st4 {tone}"><div class="ic {tone}">{icon(ic, 22)}</div><b>{t}</b><span>{sub}</span></div>'
    return out


# ---------------------------------------------------------------- 0 hero: built for the cart, gifting sells by quote
CART = [("tag", "See the price", "Fixed, same for everyone"), ("shopping-cart", "Add to cart", "One buyer, one login"), ("credit-card", "Pay", "Done in minutes")]
QUOTE = [("message-square", "Brief", "300 gifts, logo, 11 Dec"), ("file-text", "Custom quote", "Volume + client rate"),
         ("handshake", "Negotiate", "Revise twice"), ("circle-check", "Approve", "Client's buyer signs"), ("send", "Order", "300 addresses")]
P(
    "built-for-the-cart",
    "Why corporate gifting companies outgrow Shopify",
    "Built for the cart. Corporate gifting sells by quote.",
    "Consumer checkout is three steps at a fixed price. A corporate gift order is negotiated before it's ever an order.",
    f"""
<div class="ln4 card"><span class="tag sl">{icon("user", 15)} What cart-and-checkout ecommerce is built for</span><div class="fl4">{flow(CART, "sl")}<div class="gd">{icon("circle-check", 18)} Excellent at what it was built for: consumer orders at fixed prices</div></div></div>
<div class="ln4 card b2b"><span class="tag p">{icon("building-2", 15)} How a corporate gifting client buys</span><div class="fl4">{flow(QUOTE, "p")}</div></div>
<div class="gap4"><span class="chip rd">{icon("mail", 15)} Steps 1–4 happen in email, then someone re-keys the result as an order and a discount code</span></div>
""",
    css=SHARED + """
.ln4{position:absolute;left:0;right:0;top:0;height:200px;padding:18px 24px;display:flex;flex-direction:column;gap:14px}
.ln4.b2b{top:224px;border:2px solid var(--p300)}
.fl4{flex:1;display:flex;align-items:center;gap:10px}
.st4{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;width:200px;flex:none}
.st4 b{font-size:18px;color:var(--ink);white-space:nowrap}.st4 span{font-size:14px;color:var(--mute)}
.st4 .ic{width:46px;height:46px}
.b2b .st4{flex:1;width:auto}
.gd{margin-left:auto;display:flex;align-items:center;gap:8px;font-size:16px;font-weight:600;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:12px;padding:12px 16px;max-width:400px}
.ar3{color:#c3c8d6;flex:none}.ar3.p{color:var(--p400)}
.gap4{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:center}.gap4 .chip{font-size:17px;padding:10px 18px}
""",
)

# ---------------------------------------------------------------- 1 needs vs workarounds
ROWS = [
    ("file-text", "A negotiable quote that becomes the order", ["Quote in email or a doc", "Order re-created by hand", "Discount code to match"]),
    ("layers", "Volume breaks plus client-specific rates", ["An app", "A code per client", "Price list kept outside"]),
    ("pen-tool", "Logo, ship-by date, recipient notes on the order", ["Email thread", "Support ticket"]),
    ("building-2", "One company, several contacts, negotiated terms", ["Separate personal logins", "Terms remembered"]),
    ("send", "One order to 300 employee addresses", ["Shipping app", "CSV upload", "Manual double-check"]),
]
rows = ""
for ic, need, wk in ROWS:
    rows += f"""<div class="nr"><div class="nd"><div class="ic p">{icon(ic, 20)}</div><b>{need}</b></div>
<div class="wr2">{icon("wrench", 18)}</div><div class="wk">{"".join(f'<em>{w}</em>' for w in wk)}</div></div>"""
P(
    "needs-vs-workarounds",
    "Where the mismatch first becomes visible",
    "Every B2B need gets its own workaround",
    "What a corporate gifting client needs, and what a cart-and-checkout setup patches it with.",
    f"""
<div class="tb4 card">
  <div class="hd4"><span class="tag p">What the B2B sale needs</span><span></span><span class="tag a">What it's patched with</span></div>
  {rows}
</div>
""",
    css=SHARED + """
.tb4{position:absolute;inset:0;padding:12px 26px;display:flex;flex-direction:column}
.hd4{display:grid;grid-template-columns:600px 60px 1fr;padding:6px 0 10px;border-bottom:1px solid var(--line)}
.nr{flex:1;display:grid;grid-template-columns:600px 60px 1fr;align-items:center;border-bottom:1px solid var(--line)}
.nr:last-child{border-bottom:none}
.nd{display:flex;align-items:center;gap:14px}.nd .ic{width:42px;height:42px}.nd b{font-size:18px;color:var(--ink)}
.wr2{color:var(--amber);display:flex;justify-content:center}
.wk{display:flex;flex-wrap:wrap;gap:8px}
.wk em{font-style:normal;font-size:15px;font-weight:600;color:var(--amber);background:var(--amber-bg);border:1px dashed #e3c06e;border-radius:999px;padding:5px 12px}
""",
)

# ---------------------------------------------------------------- 2 overhead compounds with account count
CAP = 20  # hours a week the team can absorb


def hours(n):
    return 0.4 * n + 0.006 * n * n


N = list(range(5, 61, 5))
H = [hours(n) for n in N]
assert round(hours(10), 1) == 4.6 and round(hours(50)) == 35
cross = next(n for n in range(1, 80) if hours(n) > CAP)
assert cross == 34
CW, CH, B, L = 900, 450, 390, 60
sx = (CW - L - 20) / 60
sy = (B - 20) / 45
pts = " ".join(f"{L + n * sx:.1f},{B - hours(n) * sy:.1f}" for n in range(0, 61, 2))
g = f'<rect x="{L + cross * sx:.1f}" y="20" width="{(60 - cross) * sx:.1f}" height="{B - 20}" fill="#fff4f4"/>'
g += f'<line x1="{L}" x2="{CW - 20}" y1="{B - CAP * sy:.1f}" y2="{B - CAP * sy:.1f}" stroke="#1b1340" stroke-width="2.5" stroke-dasharray="8 6"/>'
g += f'<polyline points="{pts}" fill="none" stroke="#e5484d" stroke-width="4" stroke-linejoin="round"/>'
for n in (10, 50):
    g += f'<circle cx="{L + n * sx:.1f}" cy="{B - hours(n) * sy:.1f}" r="8" fill="#e5484d" stroke="#fff" stroke-width="3"/>'
g += f'<line x1="{L}" x2="{CW - 20}" y1="{B}" y2="{B}" stroke="#c3c8d6" stroke-width="2"/>'
for n in (0, 10, 20, 30, 40, 50, 60):
    g += f'<text x="{L + n * sx:.1f}" y="{B + 26}" text-anchor="middle" font-size="14" font-weight="600" fill="#9a97b5" font-family="JetBrains Mono">{n}</text>'
for h in (10, 20, 30, 40):
    g += f'<text x="{L - 12}" y="{B - h * sy + 5:.1f}" text-anchor="end" font-size="14" font-weight="600" fill="#9a97b5" font-family="JetBrains Mono">{h}h</text>'
CODES_10, CODES_50 = 10 * 4, 50 * 4
P(
    "overhead-compounds",
    "What this actually costs, in practice",
    "Manageable at ten accounts. Unmanageable at fifty.",
    "Every new B2B account adds codes, price lists and custom requirements to keep by hand.",
    f"""
<div class="ch4 card">
  <span class="tag p">{icon("clock", 15)} Hours a week spent on workarounds</span>
  <svg class="cht" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}">{g}</svg>
  <div class="xl">Active B2B accounts</div>
  <div class="cpl" style="top:{B - CAP * sy + 28:.0f}px">Team capacity · {CAP} h</div>
  <div class="pt1" style="left:{L + 10 * sx + 20:.0f}px;top:{B - hours(10) * sy - 8:.0f}px">10 accounts · {hours(10):.1f} h</div>
  <div class="pt1" style="left:{L + 50 * sx - 210:.0f}px;top:{B - hours(50) * sy - 18:.0f}px">50 accounts · {hours(50):.0f} h</div>
</div>
<div class="cds">
  <div class="cd card"><span class="tag sl">{icon("ticket", 15)} 10 accounts</span><div class="grid">{"".join('<i></i>' for _ in range(CODES_10))}</div><b class="mono">{CODES_10} discount codes</b></div>
  <div class="cd card bad"><span class="tag rd">{icon("ticket", 15)} 50 accounts</span><div class="grid sm">{"".join('<i></i>' for _ in range(CODES_50))}</div><b class="mono">{CODES_50} discount codes</b></div>
</div>
""",
    css=SHARED + """
.ch4{position:absolute;left:0;top:0;bottom:0;width:940px;padding:18px 20px}
.ch4 .cht{position:absolute;left:20px;top:56px}
.xl{position:absolute;left:0;right:0;bottom:8px;text-align:center;font-size:14px;font-weight:600;color:var(--mute)}
.cpl{position:absolute;left:96px;font-size:15px;font-weight:700;color:var(--ink)}
.pt1{position:absolute;font-size:15px;font-weight:700;color:var(--red);background:#fff;border:1px solid var(--red-line);border-radius:8px;padding:3px 10px;white-space:nowrap}
.cds{position:absolute;left:964px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.cd{flex:1;padding:16px 20px;display:flex;flex-direction:column;gap:10px}
.cd.bad{border:2px solid var(--red-line)}
.grid{flex:1;display:grid;grid-template-columns:repeat(10,1fr);gap:5px;align-content:start}
.grid i{height:16px;border-radius:4px;background:var(--amber-bg);border:1px solid #f3dc9b}
.grid.sm{grid-template-columns:repeat(20,1fr);gap:3px}.grid.sm i{height:8px;border-radius:2px;background:#fde3e4;border-color:var(--red-line)}
.cd b{font-size:18px;color:var(--ink)}.cd.bad b{color:var(--red)}
""",
    foot="Illustrative model · about 4 codes or price-list entries per account",
)

# ---------------------------------------------------------------- 3 quote turnaround vs the client's decision window
STEPS = [("Read brief, check stock by hand", 0.5), ("Work out volume + client rate", 0.75), ("Mockup and customisation costs", 1.0), ("Email quote, wait, revise", 1.0)]
TOTAL = sum(v for _, v in STEPS)
WINDOW = 2.0
assert TOTAL == 3.25
DW = 1300
sc = DW / 4.0
blocks = ""
x = 0
for k, (t, v) in enumerate(STEPS):
    w = v * sc
    blocks += f'<div class="sb {"late" if x + w > WINDOW * sc else ""}" style="left:{x:.0f}px;width:{w - 6:.0f}px"><b class="mono">{v:g} d</b><span>{t}</span></div>'
    x += w
days = "".join(f'<div class="dt4" style="left:{k * sc:.0f}px"><span>{n}</span></div>' for k, n in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri"]))
P(
    "quote-turnaround",
    "The clearest signal",
    "When the quote takes longer than the decision",
    f"The client needs pricing within {WINDOW:g} days. The manual route takes three and a quarter.",
    f"""
<div class="tq card">
  <div class="dys">{days}</div>
  <div class="win5" style="width:{WINDOW * sc:.0f}px"><span>{icon("hourglass", 15)} Client's decision window · {WINDOW:g} days</span></div>
  <div class="sbs">{blocks}</div>
  <div class="dd" style="left:{WINDOW * sc:.0f}px"><em>{icon("flag", 15)} Client decides Wed</em></div>
  <div class="qs" style="left:{TOTAL * sc:.0f}px"><em>{icon("send", 15)} Quote sent Thu</em></div>
</div>
<div class="ot4">
  <div class="o card bad"><div class="ic rd">{icon("circle-x", 22)}</div><div><b>Lost to a faster supplier</b><span>The price was fine. It arrived a day after the decision.</span></div></div>
  <div class="o card ok"><div class="ic g">{icon("zap", 22)}</div><div><b>Quote built where the order lives</b><span>Stock, tiers and client rate resolve as the quote is built.</span></div></div>
</div>
""",
    css=SHARED + """
.tq{position:absolute;left:0;right:0;top:0;height:330px;padding:20px 62px}
.dys{position:absolute;left:62px;top:20px;width:""" + str(DW) + """px;height:290px}
.dt4{position:absolute;top:0;height:290px;border-left:1px dashed #e3e1f1}.dt4 span{position:absolute;left:8px;top:0;font-size:14px;font-weight:700;color:var(--faint)}
.win5{position:absolute;left:62px;top:52px;height:240px;background:var(--green-bg);border:2px solid var(--green-line);border-radius:14px}
.win5 span{position:absolute;left:14px;top:10px;display:flex;align-items:center;gap:6px;font-size:15px;font-weight:700;color:var(--green)}
.sbs{position:absolute;left:62px;top:120px;width:""" + str(DW) + """px;height:110px}
.sb{position:absolute;top:0;height:110px;border-radius:12px;background:var(--p100);border:2px solid var(--p300);padding:12px 14px;display:flex;flex-direction:column;gap:4px}
.sb.late{background:var(--red-bg);border-color:var(--red-line)}
.sb b{font-size:20px;color:var(--ink)}.sb span{font-size:14px;line-height:1.3;color:var(--body)}
.dd,.qs{position:absolute;top:52px;height:258px;margin-left:62px}
.dd{border-left:3px solid var(--green)}.qs{border-left:3px solid var(--red)}
.dd em,.qs em{position:absolute;bottom:0;left:8px;display:flex;align-items:center;gap:6px;font-style:normal;font-size:15px;font-weight:700;white-space:nowrap}
.dd em{color:var(--green)}.qs em{color:var(--red)}
.ot4{position:absolute;left:0;right:0;bottom:0;height:166px;display:grid;grid-template-columns:1fr 1fr;gap:18px}
.o{display:flex;align-items:center;gap:16px;padding:0 24px}.o b{display:block;font-size:20px;color:var(--ink)}.o span{font-size:16px;color:var(--mute)}
.o.bad{border:2px solid var(--red-line)}.o.ok{border:2px solid var(--green-line)}
""",
)

# ---------------------------------------------------------------- 4 what a B2B-native platform provides (modules) + 5 keep the storefront (layers)
MODS = [
    ("file-text", "Quoting that becomes the order", "Quantity, customisation lines, client pricing"),
    ("layers", "Native tiered & volume pricing", "Breaks and client rates resolve automatically"),
    ("clipboard-list", "Structured order fields", "Logo placement, ship-by, recipient notes"),
    ("building-2", "Company accounts", "Several contacts, history, negotiated terms"),
    ("send", "Multi-recipient fulfilment", "Hundreds of addresses on one order"),
    ("plug", "Headless, API-first", "Keep the storefront you've designed"),
]
REPL = [["Quote in email", "Re-keyed order"], ["A code per client", "Outside price list"], ["Email thread", "Support ticket"], ["Personal logins", "Terms remembered"], ["Shipping app", "CSV upload"], ["Rebuilt frontend"]]
mods = "".join(
    f'<div class="md card"><div class="ic p">{icon(ic, 24)}</div><b>{t}</b><span>{s}</span><div class="rp"><small>Replaces</small>{"".join(f'<del>{w}</del>' for w in rp)}</div><em>{icon("circle-check", 14)} Native</em></div>' for (ic, t, s), rp in zip(MODS, REPL)
)
P(
    "b2b-native-checklist",
    "What to look for in a B2B-native alternative",
    "Six things to check before you switch",
    "Not a more complex setup of the same tool: a platform built around how B2B gifting sales work.",
    f'<div class="mds">{mods}</div>',
    css=SHARED + """
.mds{position:absolute;inset:0;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:18px}
.md{padding:22px 24px;display:flex;flex-direction:column;gap:8px}
.md b{font-size:20px;color:var(--ink);margin-top:8px}.md span{font-size:16px;color:var(--mute)}
.rp{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:6px}.rp small{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint)}
.rp del{font-size:13px;font-weight:600;color:var(--amber);background:var(--amber-bg);border:1px dashed #e3c06e;border-radius:999px;padding:3px 10px;text-decoration-color:#c0841a}
.md em{margin-top:auto;display:flex;align-items:center;gap:6px;font-style:normal;font-size:14px;font-weight:700;color:var(--green);background:var(--green-bg);border-radius:999px;padding:5px 12px;width:fit-content}
""",
    foot="Checklist from this guide",
)

P(
    "keep-the-storefront",
    "Room to keep what works",
    "Keep the storefront. Replace what's underneath.",
    "A headless, API-first B2B platform plugs in under your existing design instead of starting the frontend again.",
    f"""
<div class="lyr top">
  <div class="sfm">
    <div class="sfh"><b>halden<em>gifts</em></b><span>Shop</span><span>Corporate</span><span>Stories</span><i>{icon("shopping-bag", 18)}</i></div>
    <div class="sfx"><div class="hero5"><b>Gifts people keep</b><span>Engraved, boxed, delivered to every desk</span><em>Request a corporate quote</em></div>
    <div class="tiles">{"".join(f'<div class="tl5"><i></i><span>{n}</span></div>' for n in ["Steel bottle", "Desk hamper", "Notebook set"])}</div></div>
  </div>
  <div class="lb5 keep">{icon("palette", 18)} Your storefront design · kept</div>
</div>
<div class="api">{"".join(f'<span class="mono">{e}</span>' for e in ["GET /quotes", "POST /orders", "GET /prices?account=", "POST /recipients"])}<div class="lb5 mid">{icon("plug", 18)} API</div></div>
<div class="lyr bot">
  <div class="eng">{"".join(f'<div class="eb"><div class="ic p">{icon(ic, 20)}</div><b>{t}</b></div>' for ic, t, _ in MODS[:5])}</div>
  <div class="lb5 new">{icon("settings", 18)} B2B commerce engine · new</div>
</div>
""",
    css=SHARED + """
.lyr{position:absolute;left:0;right:0;border-radius:20px}
.lyr.top{top:0;height:230px;background:#fff;border:1px solid var(--line);box-shadow:0 14px 34px rgba(27,19,64,.08);overflow:hidden;padding:0 300px 0 0}
.sfm{height:100%;display:flex;flex-direction:column}
.sfh{display:flex;align-items:center;gap:26px;padding:14px 24px;border-bottom:1px solid var(--line);font-size:15px;color:var(--mute)}
.sfh b{font-size:20px;color:var(--ink);margin-right:20px}.sfh b em{font-style:normal;color:var(--p700)}.sfh i{margin-left:auto;color:var(--ink)}
.sfx{flex:1;display:flex;gap:18px;padding:16px 24px}
.hero5{flex:1.1;border-radius:14px;background:linear-gradient(135deg,#ebe7fd,#f9f8fe);padding:16px 18px;display:flex;flex-direction:column;gap:4px}
.hero5 b{font-size:24px;color:var(--ink)}.hero5 span{font-size:14px;color:var(--mute)}
.hero5 em{margin-top:auto;font-style:normal;font-size:14px;font-weight:700;color:#fff;background:var(--p700);border-radius:10px;padding:8px 12px;width:fit-content}
.tiles{flex:1.4;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.tl5{border:1px solid var(--line);border-radius:12px;padding:8px;display:flex;flex-direction:column;gap:6px}.tl5 i{flex:1;border-radius:8px;background:#f1f2f6}.tl5 span{font-size:13px;font-weight:600;color:var(--ink)}
.lb5{position:absolute;right:24px;top:50%;transform:translateY(-50%);display:flex;align-items:center;gap:8px;font-size:18px;font-weight:700;border-radius:12px;padding:12px 16px;width:250px}
.lb5.keep{background:var(--green-bg);color:var(--green);border:1px solid var(--green-line)}
.lb5.mid{background:#fff;color:var(--p700);border:1px solid var(--p200);width:auto}
.lb5.new{background:var(--p700);color:#fff}
.api{position:absolute;left:0;right:0;top:250px;height:60px;border:2px dashed var(--p300);border-radius:14px;display:flex;align-items:center;gap:14px;padding:0 24px;background:var(--p50)}
.api span{font-size:14px;color:var(--p700);background:#fff;border:1px solid var(--p200);border-radius:8px;padding:5px 10px}
.lyr.bot{top:330px;bottom:0;background:var(--p100);border:2px solid var(--p300);padding:0 300px 0 24px;display:flex;align-items:center}
.eng{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;width:100%}
.eb{background:#fff;border-radius:12px;padding:14px;display:flex;flex-direction:column;gap:8px}.eb .ic{width:40px;height:40px}.eb b{font-size:15px;line-height:1.3;color:var(--ink)}
""",
)

# ---------------------------------------------------------------- 6 migrate without disrupting clients (phases on a gifting year)
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
PH = [
    ("database", "Catalogue and order history", "Reporting and account history intact; clients see no change", 1, 3, "p"),
    ("file-text", "Quoting on the new system", "Team learns it on lower-stakes work", 3, 5, "p"),
    ("truck", "Orders and fulfilment cut over", "Clients switch once the team is fluent", 5, 7, "g"),
    ("snowflake", "Peak season: no platform changes", "", 9, 12, "rd"),
]
GW2 = 1180
mw = GW2 / 12
bars = ""
for k, (ic, t, sub, a, b, tone) in enumerate(PH):
    bars += f"""<div class="gr2" style="top:{60 + k * 100}px"><div class="gb {tone}" style="left:{a * mw:.0f}px;width:{(b - a) * mw - 6:.0f}px">{icon(ic, 18)}<b>{t}</b></div>
{f'<span class="gs" style="left:{b * mw + 10:.0f}px">{sub}</span>' if sub else ''}</div>"""
P(
    "migrate-without-disruption",
    "Making the switch without disrupting clients",
    "Migrate in the quiet months, one layer at a time",
    "Data first, quoting next, orders last, and nothing at all in the run-up to year-end.",
    f"""
<div class="gt card">
  <div class="mh">{"".join(f'<span style="left:{k * mw:.0f}px;width:{mw:.0f}px">{m}</span>' for k, m in enumerate(MON))}</div>
  <div class="pk" style="left:{9 * mw:.0f}px;width:{3 * mw:.0f}px"></div>
  {bars}
</div>
""",
    css=SHARED + """
.gt{position:absolute;inset:0;padding:20px 122px 20px 122px}
.mh{position:absolute;left:122px;top:18px;width:""" + str(GW2) + """px;height:30px}
.mh span{position:absolute;top:0;text-align:center;font-size:15px;font-weight:700;color:var(--faint);border-left:1px dashed #e3e1f1;height:470px}
.pk{position:absolute;top:50px;bottom:16px;margin-left:122px;background:repeating-linear-gradient(45deg,#fff4f4 0 12px,#fff 12px 24px);border-radius:12px}
.gr2{position:absolute;left:122px;width:""" + str(GW2) + """px;height:76px}
.gb{position:absolute;top:0;height:76px;border-radius:14px;display:flex;align-items:center;gap:10px;padding:0 16px;font-size:16px}
.gb b{font-size:16px;line-height:1.25}
.gb.p{background:var(--p100);color:var(--p700);border:2px solid var(--p300)}.gb.g{background:var(--green-bg);color:var(--green);border:2px solid var(--green-line)}
.gb.rd{background:var(--red-bg);color:var(--red);border:2px solid var(--red-line)}
.gb b{color:var(--ink)}.gb.rd b{color:var(--red)}
.gs{position:absolute;top:0;height:76px;display:flex;align-items:center;font-size:15px;color:var(--mute);width:420px}
""",
    foot="Illustrative plan · Oct–Dec peak",
)

# ---------------------------------------------------------------- 7 Nova Core: account-based quote to multi-recipient order, headless
P(
    "nova-core-gifting",
    "How Nova Core fits",
    "B2B engine under the storefront you have",
    "Quoting, tiered pricing, CPQ and account-based, multi-recipient orders, all reachable by API.",
    f"""
<div class="acc card">
  <span class="tag p">{icon("building-2", 15)} Account</span>
  <b>Halden Consulting</b>
  <div class="ppl">{"".join(f'<div><i>{x}</i><span>{y}</span></div>' for x, y in [("RM", "People team · approves"), ("AK", "Procurement · orders"), ("SJ", "Office manager · orders"), ("PD", "Finance · invoices")])}</div>
  <div class="hs5"><small>Order history</small>{"".join(f'<div><span>{a}</span><b class="mono">{b}</b></div>' for a, b in [("Year-end gifts", "180"), ("Onboarding kits", "40"), ("Offsite hampers", "65")])}</div>
  <div class="kv5"><span>Pricing</span><b>Gifting tier 2 + client rate</b></div>
  <div class="kv5"><span>Terms</span><b>Net 30</b></div>
</div>
<div class="win qb5">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · Quote Q-6127 → Order SO-9944</span></div>
  <div class="qbb">
    <div class="ql5"><span>Steel bottle 750 ml · engraved · gift box</span><b class="mono">250 × ₹1,180</b></div>
    <div class="tr5">{icon("layers", 15)} Volume break at 200 and client rate applied, no discount code</div>
    <div class="ql5"><span>Printed insert card</span><b class="mono">250 × ₹22</b></div>
    <div class="st5">
      <div><span>Quote</span><em class="chip g">Accepted by AK</em></div>
      <div><span>Order</span><em class="chip p">Created from the quote</em></div>
      <div><span>Recipients</span><em class="chip p">249 addresses · list v3</em></div>
    </div>
    <div class="pk5">{"".join(f'<div><span class="mono">{m}</span><b>{x}</b></div>' for m, x in [("Breaks", "1–199 · 200+"), ("Lines", "2 · engraving + insert"), ("Ship-by", "Set on the order")])}</div>
    <div class="api5">{icon("plug", 15)} Same quote and order available to your storefront over the API</div>
  </div>
</div>
""",
    css=SHARED + """
.acc{position:absolute;left:0;top:0;bottom:0;width:440px;padding:22px 24px;display:flex;flex-direction:column;gap:12px}
.acc>b{font-size:24px;color:var(--ink)}
.ppl{display:flex;flex-direction:column;gap:8px}
.ppl div{display:flex;align-items:center;gap:12px;font-size:15px;color:var(--body)}
.ppl i{width:34px;height:34px;border-radius:50%;background:var(--p100);color:var(--p700);font-style:normal;font-size:13px;font-weight:800;display:flex;align-items:center;justify-content:center}
.kv5{display:flex;justify-content:space-between;font-size:16px;border-top:1px solid var(--line);padding-top:10px}.kv5 span{color:var(--mute)}.kv5 b{color:var(--ink)}
.hs5{margin-top:auto;display:flex;flex-direction:column;gap:6px}.hs5 small{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint)}.hs5 div{display:flex;justify-content:space-between;font-size:15px;color:var(--body)}.hs5 b{color:var(--ink)}
.qb5{position:absolute;left:470px;right:0;top:0;bottom:0;display:flex;flex-direction:column}
.qbb{flex:1;padding:18px 24px;display:flex;flex-direction:column;gap:12px}
.ql5{display:flex;justify-content:space-between;font-size:18px;border-bottom:1px solid var(--line);padding-bottom:10px}.ql5 span{color:var(--ink)}.ql5 b{color:var(--ink)}
.tr5{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:10px;padding:8px 12px;width:fit-content}
.pk5{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:auto;margin-bottom:auto}.pk5 div{background:var(--p50);border-radius:12px;padding:12px 14px;display:flex;flex-direction:column;gap:4px}.pk5 span{font-size:13px;color:var(--mute)}.pk5 b{font-size:17px;color:var(--ink)}
.st5{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.st5 div{border:1px solid var(--line);border-radius:12px;padding:12px 14px;display:flex;flex-direction:column;gap:6px}.st5 span{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint)}
.st5 .chip{font-style:normal;font-size:14px;padding:4px 10px}
.api5{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:12px;padding:12px 14px}
""",
)
