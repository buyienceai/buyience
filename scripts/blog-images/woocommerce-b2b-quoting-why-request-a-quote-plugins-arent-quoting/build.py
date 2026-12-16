import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# Third-party plugins and the WooCommerce store are drawn in neutral slate with no logos; Buyience in purple.
SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.r{background:var(--red-bg);color:var(--red)}.ic.n{background:#eef0f5;color:#4b5470}.ic.s{background:var(--p700);color:#fff}
.tag{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.tag.n{color:#4b5470}.tag.p{color:var(--p700)}.tag.r{color:var(--red)}.tag.g{color:var(--green)}
.chip.a{background:#fff4d6;color:var(--amber);border:1px solid #f3dc9b}
.chip.s{background:#eef0f5;color:#4b5470;border:1px solid #dde1ea}
.win{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;box-shadow:0 14px 34px rgba(27,19,64,.08)}
.wb{display:flex;align-items:center;gap:7px;background:#f1f2f6;padding:12px 16px;font-size:14px;color:var(--mute)}
.wb i{width:11px;height:11px;border-radius:50%;background:#c3c8d6}.wb span{margin-left:10px}
.blank{display:inline-flex;align-items:center;gap:8px;border:2px dashed var(--red);border-radius:10px;padding:6px 14px;color:var(--red);font-family:var(--mono);font-weight:600;background:var(--red-bg)}
"""

# ---------------------------------------------------------------- 0 hero: inbox before, dashboard after, same blank price
P(
    "tidier-inbox",
    "WooCommerce B2B quoting",
    "A quote plugin gives you a tidier inbox, not a price",
    "The request arrives structured. Someone still has to work out the number by hand.",
    f"""
<div class="win side l">
  <div class="wb"><i></i><i></i><i></i><span>Before · email inbox</span></div>
  <div class="mail">
    <div class="ml un">{icon("mail", 18)}<b>Re: price for bolts??</b><span>contact form</span></div>
    <div class="ml">{icon("mail", 18)}<b>Quote pls — 2,000 M10</b><span>forwarded</span></div>
    <div class="ml">{icon("mail", 18)}<b>Fwd: Fwd: trade price</b><span>3 replies</span></div>
    <div class="ml un">{icon("mail", 18)}<b>Urgent: need rates today</b><span>WhatsApp too</span></div>
    <div class="ml">{icon("mail", 18)}<b>RFQ attached (PDF)</b><span>1 attachment</span></div>
  </div>
  <div class="px"><span>Price</span><span class="blank">₹ __ {icon("pencil", 15)}</span><small>typed by hand</small></div>
</div>
<div class="arr">{icon("puzzle", 26)}<span>add a quote<br>plugin</span>{icon("arrow-right", 26)}</div>
<div class="win side r">
  <div class="wb"><i></i><i></i><i></i><span>After · quote requests dashboard</span></div>
  <div class="tbl">
    <div class="tr th"><span>Request</span><span>Buyer</span><span>Items</span><span>Status</span></div>
    <div class="tr"><span class="mono">#1042</span><span>Contractor B</span><span>6</span><span class="chip a">needs price</span></div>
    <div class="tr"><span class="mono">#1041</span><span>Reseller C</span><span>3</span><span class="chip a">needs price</span></div>
    <div class="tr"><span class="mono">#1040</span><span>Contractor A</span><span>12</span><span class="chip a">needs price</span></div>
    <div class="tr"><span class="mono">#1039</span><span>Reseller D</span><span>4</span><span class="chip a">needs price</span></div>
    <div class="tr"><span class="mono">#1038</span><span>Contractor E</span><span>9</span><span class="chip a">needs price</span></div>
  </div>
  <div class="px"><span>Price</span><span class="blank">₹ __ {icon("pencil", 15)}</span><small>still typed by hand</small></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.side{position:absolute;top:0;bottom:0;width:600px}.side.l{left:0}.side.r{right:0;border:2px solid #cfd4e2}
.mail{padding:18px 22px;display:flex;flex-direction:column;gap:10px}
.ml{display:grid;grid-template-columns:24px 1fr auto;gap:12px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:14px 16px;font-size:17px;color:var(--ink)}
.ml svg{color:#4b5470}.ml span{font-size:14px;color:var(--mute)}.ml.un b{font-weight:800}
.tbl{padding:14px 22px}
.tr{display:grid;grid-template-columns:.8fr 1.4fr .5fr 1.1fr;gap:10px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line);font-size:17px;color:var(--ink)}
.th{font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--faint)}.tr .chip{font-size:13px;padding:4px 10px}
.px{position:absolute;left:22px;right:22px;bottom:22px;display:flex;align-items:center;gap:14px;background:#fff8f8;border:1px solid var(--red-line);border-radius:14px;padding:16px 18px;font-size:18px;font-weight:700;color:var(--ink)}
.px .blank{font-size:22px}.px small{margin-left:auto;font-size:16px;color:var(--red);font-weight:700}
.arr{position:absolute;left:600px;right:600px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;color:#4b5470;text-align:center}
.arr span{font-size:15px;font-weight:700;line-height:1.25}
""",
)

# ---------------------------------------------------------------- 1 the plugin stack: a wobbly tower
blocks = [
    ("tags", "Wholesale pricing", "v3.2", "Vendor A", "-3deg", "0px"),
    ("file-question", "Request a quote", "v2.8", "Vendor B", "2deg", "60px"),
    ("user-check", "Registration approval", "v1.9", "Vendor C", "-1.5deg", "-30px"),
    ("hash", "Minimum order qty", "v4.0", "Vendor D", "2.5deg", "40px"),
    ("calendar-clock", "Payment terms · Net 30", "v1.4", "Vendor B", "-2deg", "-10px"),
    ("list", "Wholesale order form", "v2.1", "Vendor E", "1.5deg", "50px"),
]
P(
    "plugin-stack",
    "The stack that results",
    "Six plugins, five vendors, and nobody owns the price",
    "Each one works. None of them knows what the others decided about the customer.",
    f"""
<div class="tower">
  {"".join(f'<div class="blk" style="transform:translateX({x}) rotate({r})"><span class="bi">{icon(i, 22)}</span><b>{t}</b><span class="vd">{v}</span><span class="vr mono">{ver}</span>{icon("settings", 18)}</div>' for i, t, ver, v, r, x in reversed(blocks))}
  <div class="base">WooCommerce store</div>
</div>
<div class="notes">
  <div class="card nt"><span class="pn">1</span><div><b>Wholesale plugin knows the tier</b><small>{icon("arrow-right", 13)} the quote plugin doesn’t necessarily apply it</small></div></div>
  <div class="card nt"><span class="pn">2</span><div><b>MOQ meets a tiered price break</b><small>{icon("triangle-alert", 13)} may or may not interact correctly</small></div></div>
  <div class="card nt"><span class="pn">3</span><div><b>Six settings screens, six update cycles</b><small>{icon("refresh-cw", 13)} each with its own idea of a customer</small></div></div>
</div>
""",
    foot="Illustrative example · vendors and versions are placeholders",
    css=SHARED + """
.tower{position:absolute;left:40px;top:0;bottom:0;width:640px;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px}
.blk{width:560px;display:flex;align-items:center;gap:12px;background:#fff;border:2px solid #cfd4e2;border-radius:14px;padding:11px 16px;font-size:18px;color:var(--ink);box-shadow:0 6px 14px rgba(27,19,64,.07)}
.blk .bi{width:38px;height:38px;border-radius:10px;background:#eef0f5;color:#4b5470;display:flex;align-items:center;justify-content:center;flex:none}
.blk .vd{margin-left:auto;font-size:13px;color:var(--mute);background:#f4f5f8;border-radius:999px;padding:3px 10px}
.blk .vr{font-size:13px;color:var(--faint)}.blk>svg{color:#9aa3ba}
.base{margin-top:8px;width:620px;text-align:center;background:#4b5470;color:#fff;border-radius:14px;padding:14px;font-size:18px;font-weight:700}
.notes{position:absolute;left:740px;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:18px}
.nt{display:flex;gap:16px;align-items:flex-start;padding:20px 22px}
.nt b{display:block;font-size:20px;color:var(--ink)}.nt small{display:flex;gap:6px;align-items:center;margin-top:6px;font-size:16px;color:var(--red);font-weight:600}
.pn{width:34px;height:34px;border-radius:50%;background:var(--red);color:#fff;font-weight:800;font-size:16px;display:flex;align-items:center;justify-content:center;flex:none}
""",
)

# ---------------------------------------------------------------- 2 capture vs pricing: the sequence
P(
    "capture-is-not-quoting",
    "The specific gap",
    "Capture is automated. Pricing is not.",
    "The plugin moves the request along. The step that decides the price is still a person.",
    f"""
<div class="seq">
  <div class="st a"><div class="ic g">{icon("send", 24)}</div><b>Buyer submits</b><span>quote list or form</span></div>
  <div class="ar">{icon("arrow-right", 22)}</div>
  <div class="st a"><div class="ic g">{icon("inbox", 24)}</div><b>Lands in admin</b><span>structured request</span></div>
  <div class="ar">{icon("arrow-right", 22)}</div>
  <div class="st m"><div class="ic r">{icon("user-round", 24)}</div><b>Rep sets price</b><span>by hand</span></div>
  <div class="ar">{icon("arrow-right", 22)}</div>
  <div class="st a"><div class="ic g">{icon("mail", 24)}</div><b>Quote emailed</b><span>with accept link</span></div>
  <div class="ar">{icon("arrow-right", 22)}</div>
  <div class="st a"><div class="ic g">{icon("shopping-bag", 24)}</div><b>Becomes order</b><span>on better plugins</span></div>
</div>
<div class="legend"><span><i class="g"></i>Automated by the plugin</span><span><i class="r"></i>Still manual</span></div>
<div class="card zoom">
  <div class="zh"><div class="tag r">{icon("search", 16)} Inside “Rep sets price”</div><span class="m">5 manual checks for every line</span></div>
  <div class="cl">
    {"".join(f'<div class="c"><span class="n">{n}</span>{icon(i, 18)}<span>{t}</span><em>{icon("map-pin", 13)} {w}</em></div>' for n, i, t, w in [("1", "tags", "Look up this customer’s tier", "wholesale plugin"), ("2", "layers", "Check for a volume break", "price sheet"), ("3", "receipt-text", "Confirm current cost", "supplier email"), ("4", "percent", "Judge whether the margin is OK", "the rep’s head"), ("5", "keyboard", "Type the number in", "quote screen")])}
  </div>
</div>
""",
    foot="Based on how request-a-quote plugins describe their own workflow",
    css=SHARED + """
.seq{position:absolute;left:0;right:0;top:0;height:200px;display:flex;align-items:stretch;gap:8px}
.st{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;background:#fff;border:1px solid var(--green-line);border-radius:18px;text-align:center}
.st b{font-size:18px;color:var(--ink)}.st span{font-size:14px;color:var(--mute)}
.st.m{border:2px solid var(--red);background:var(--red-bg);box-shadow:0 0 0 6px #fff0f0}
.ar{display:flex;align-items:center;color:var(--faint)}
.legend{position:absolute;left:0;top:216px;display:flex;gap:26px;font-size:15px;color:var(--mute)}
.legend span{display:flex;gap:8px;align-items:center}.legend i{width:14px;height:14px;border-radius:4px}.legend .g{background:var(--green)}.legend .r{background:var(--red)}
.zoom{position:absolute;left:0;right:0;top:260px;bottom:0;padding:20px 24px;border:2px solid var(--red-line)}
.zoom:before{content:"";position:absolute;left:50%;top:-50px;height:48px;border-left:3px dashed var(--red)}
.zoom .zh{display:flex;justify-content:space-between;align-items:center}.zh .m{font-size:16px}
.cl{margin-top:18px;display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.c{display:flex;flex-direction:column;gap:10px;background:#fff;border:1px solid var(--red-line);border-radius:14px;padding:16px;font-size:16px;font-weight:600;color:var(--ink);line-height:1.3}
.c svg{color:var(--red)}
.c em{margin-top:auto;font-style:normal;display:flex;gap:5px;align-items:center;font-size:14px;font-weight:600;color:var(--mute);border-top:1px solid var(--red-line);padding-top:10px}.c em svg{color:var(--mute)}
.cl{height:172px}
.c .n{width:28px;height:28px;border-radius:50%;background:var(--red);color:#fff;font-size:14px;font-weight:800;display:flex;align-items:center;justify-content:center}
""",
)

# ---------------------------------------------------------------- 3 why it gets worse
P(
    "worse-as-b2b-grows",
    "Why this gets worse rather than better",
    "Three things break as quote volume grows",
    "Manual pricing scales with staff time, drifts between people, and hides margin.",
    f"""
<div class="card pn">
  <div class="tag n">{icon("clock", 16)} Hours scale with quotes</div>
  <svg class="ln" width="400" height="300" viewBox="0 0 400 230" preserveAspectRatio="none">
    <line x1="40" y1="200" x2="390" y2="200" stroke="#e8e5f6" stroke-width="2"/>
    <line x1="40" y1="10" x2="40" y2="200" stroke="#e8e5f6" stroke-width="2"/>
    <path d="M40 190 L 390 30" stroke="#e5484d" stroke-width="5" fill="none" stroke-linecap="round"/>
    <circle cx="75" cy="174" r="8" fill="#e5484d"/><circle cx="390" cy="30" r="8" fill="#e5484d"/>
  </svg>
  <div class="ax"><span>quotes a month →</span></div>
  <div class="pt p1">10 · an afternoon</div><div class="pt p2">2× quotes ≈ 2× hours</div>
</div>
<div class="card pn">
  <div class="tag n">{icon("users", 16)} Prices drift between people</div>
  <div class="two">
    <div class="q"><div class="who">{icon("user-round", 18)} Rep 1</div><div class="it">Contractor B · M10</div><b class="mono">₹42</b></div>
    <div class="q"><div class="who">{icon("user-round", 18)} Rep 2</div><div class="it">Contractor B · M10</div><b class="mono">₹38</b></div>
  </div>
  <div class="bb">{icon("message-circle", 16)} “Last month it was ₹38?”</div>
  <div class="sm">Same customer, same item, same month</div>
</div>
<div class="card pn">
  <div class="tag n">{icon("eye-off", 16)} Margin is invisible</div>
  <div class="two v">
    <div class="q2"><span>Quote #1040</span><b class="mono">₹36</b><span class="ok">{icon("check", 14)} sent</span></div>
    <div class="q2"><span>Quote #1041</span><b class="mono">₹31</b><span class="ok">{icon("check", 14)} sent</span><em>below cost</em></div>
  </div>
  <div class="nf"><span>{icon("shield-off", 16)} Margin floor check</span><b>not in the quote screen</b></div>
  <div class="sm">Both look equally confident when they go out</div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.pn{position:absolute;top:0;bottom:0;width:452px;padding:24px 26px}
.pn:nth-child(1){left:0}.pn:nth-child(2){left:486px}.pn:nth-child(3){right:0}
.ln{position:absolute;left:20px;top:80px}
.ax{position:absolute;right:30px;top:368px;font-size:15px;color:var(--mute)}
.pt{position:absolute;font-size:16px;font-weight:700;border-radius:999px;padding:6px 12px;background:#fff;border:1px solid var(--red-line);color:var(--red)}
.p1{left:56px;top:362px}.p2{right:24px;top:70px}
.two{margin-top:28px;display:flex;flex-direction:column;gap:14px}
.q{display:grid;grid-template-columns:1fr auto;grid-template-rows:auto auto;gap:4px 10px;border:1px solid var(--line);border-radius:14px;padding:14px 18px}
.q .who{display:flex;gap:6px;align-items:center;font-size:16px;font-weight:700;color:var(--ink)}.q .who svg{color:#4b5470}
.q .it{grid-row:2;font-size:15px;color:var(--mute)}.q b{grid-row:1/3;grid-column:2;align-self:center;font-size:36px;color:var(--ink)}
.q:last-child b{color:var(--red)}
.sm{position:absolute;left:26px;right:26px;bottom:24px;font-size:17px;color:var(--body);font-weight:600;text-align:center;border-top:1px solid var(--line);padding-top:16px}
.bb{margin-top:20px;display:flex;gap:8px;align-items:center;width:fit-content;background:#fff4f4;border:1px solid var(--red-line);border-radius:14px 14px 14px 4px;padding:12px 16px;font-size:17px;font-weight:600;color:var(--ink)}.bb svg{color:var(--red)}
.nf{margin-top:30px;display:flex;flex-direction:column;gap:6px;border:2px dashed #cfd4e2;border-radius:14px;padding:14px 16px}.nf span{display:flex;gap:8px;align-items:center;font-size:15px;color:var(--mute);font-weight:600}.nf b{font-size:17px;color:var(--ink)}
.q2{position:relative;display:flex;align-items:center;gap:14px;border:1px solid var(--line);border-radius:14px;padding:18px;font-size:16px;color:var(--mute)}
.q2 b{font-size:30px;color:var(--ink)}.q2 .ok{margin-left:auto;display:flex;gap:4px;align-items:center;color:var(--green);font-weight:700}
.q2 em{position:absolute;right:14px;bottom:-14px;font-style:normal;font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--red);background:#fff;border:1px dashed var(--red);border-radius:8px;padding:2px 8px;opacity:.55}
""",
)

# ---------------------------------------------------------------- 4 lookup vs calculation: a dial
P(
    "lookup-or-calculation",
    "When the plugin stack is genuinely fine",
    "Plugins work while price is a lookup",
    "They stop working when the price becomes a calculation. Find where your store sits.",
    f"""
<div class="card dial">
  <svg width="620" height="340" viewBox="0 0 620 340">
    <defs><linearGradient id="dg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#12a27e"/><stop offset=".5" stop-color="#e2b23c"/><stop offset="1" stop-color="#e5484d"/></linearGradient></defs>
    <path d="M70 300 A240 240 0 0 1 550 300" stroke="url(#dg)" stroke-width="44" fill="none" stroke-linecap="round"/>
    <line x1="310" y1="300" x2="455" y2="140" stroke="#1b1340" stroke-width="10" stroke-linecap="round"/>
    <circle cx="310" cy="300" r="22" fill="#1b1340"/>
  </svg>
  <div class="dl l">Lookup</div><div class="dr r">Calculation</div>
</div>
<div class="card col fine">
  <div class="tag g">{icon("check", 16)} Plugins are fine if</div>
  <ul>
    <li>{icon("tag", 17)} One trade price per product</li>
    <li>{icon("percent", 17)} Or a flat % off for all trade</li>
    <li>{icon("calendar", 17)} Quote requests are occasional</li>
    <li>{icon("brain", 17)} Whoever prices knows the number</li>
    <li>{icon("pie-chart", 17)} B2B is a small share of revenue</li>
  </ul>
  <div class="vd">{icon("thumbs-up", 18)} Stay as you are</div>
</div>
<div class="card col rules">
  <div class="tag r">{icon("calculator", 16)} Move it into a system if</div>
  <div class="eq">
    <span>{icon("tags", 16)} Tier</span><i>×</i><span>{icon("layers", 16)} Quantity</span><i>×</i><span>{icon("file-signature", 16)} Contract</span><i>×</i><span>{icon("megaphone", 16)} Promotion</span>
  </div>
  <div class="res">= this customer’s price</div>
  <div class="warn">{icon("triangle-alert", 16)} Another plugin is one more place for the logic to live</div>
</div>
""",
    foot="From the criteria in this guide",
    css=SHARED + """
.dial{position:absolute;left:0;top:0;bottom:0;width:660px;display:flex;align-items:center;justify-content:center;padding-top:20px}
.dl,.dr{position:absolute;bottom:40px;font-size:20px;font-weight:800}.dl{left:50px;color:var(--green)}.dr{right:50px;color:var(--red)}
.col{position:absolute;top:0;width:360px;padding:22px 22px}
.fine{left:690px;bottom:0;border:2px solid var(--green-line);background:linear-gradient(180deg,#fff,#f2fbf7)}
.rules{right:0;bottom:0;border:2px solid var(--red-line);background:linear-gradient(180deg,#fff,#fff8f8)}
ul{list-style:none;margin:16px 0 0;padding:0;display:flex;flex-direction:column;gap:10px}
li{display:flex;gap:10px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 12px;font-size:16px;font-weight:600;color:var(--ink)}
li svg{color:var(--green);flex:none}
.vd{position:absolute;left:22px;right:22px;bottom:20px;display:flex;gap:10px;align-items:center;justify-content:center;background:var(--green);color:#fff;border-radius:12px;padding:12px;font-size:17px;font-weight:700}
.eq{margin-top:18px;display:flex;flex-direction:column;align-items:stretch;gap:4px}
.eq span{display:flex;gap:10px;align-items:center;background:#fff;border:1px solid var(--red-line);border-radius:12px;padding:11px 14px;font-size:17px;font-weight:700;color:var(--ink)}
.eq span svg{color:var(--red)}
.eq i{font-style:normal;text-align:center;font-size:18px;font-weight:800;color:var(--red);line-height:1}
.res{margin-top:10px;text-align:center;background:var(--ink);color:#fff;border-radius:12px;padding:12px;font-size:17px;font-weight:700}
.warn{position:absolute;left:22px;right:22px;bottom:20px;display:flex;gap:8px;align-items:flex-start;font-size:14px;font-weight:600;color:var(--red);line-height:1.3}
.warn svg{flex:none;margin-top:1px}
""",
)

# ---------------------------------------------------------------- 5 keep the storefront, swap the layer underneath
P(
    "keep-the-storefront",
    "What changes the calculation",
    "Keep the storefront. Replace the layer underneath.",
    "Your theme, content and SEO stay where they are. Pricing and quoting move to a system built for them.",
    f"""
<div class="front">
  <div class="fh">{icon("store", 22)}<b>WooCommerce storefront</b><span class="chip g">{icon("check", 13)} unchanged</span></div>
  <div class="fp"><span>{icon("palette", 16)} Theme</span><span>{icon("file-text", 16)} Content</span><span>{icon("search", 16)} SEO</span><span>{icon("shopping-cart", 16)} Cart and checkout</span></div>
</div>
<div class="layers">
  <div class="old">
    <div class="tag n">{icon("puzzle", 16)} Before · pricing in plugins</div>
    <div class="pg">{"".join(f'<span>{icon("puzzle", 14)} {t}</span>' for t in ["Wholesale", "Quotes", "MOQ", "Terms", "Approval"])}</div>
    <div class="cr"><span class="k">Customer record</span>{"".join(icon("user-round", 34) for _ in range(5))}<b class="bad">× 5 copies</b></div>
    <div class="x">{icon("x", 18)} logic spread over 5 plugins</div>
  </div>
  <div class="swap">{icon("arrow-right-left", 30)}</div>
  <div class="new">
    <div class="tag p">{icon("cpu", 16)} After · one quoting layer</div>
    <div class="pg n">{"".join(f'<span>{icon(i, 14)} {t}</span>' for i, t in [("tags", "Tiers"), ("layers", "Volume breaks"), ("file-signature", "Contract rates"), ("shield-check", "Margin floor"), ("package-check", "Quote → order")])}</div>
    <div class="cr g"><span class="k">Customer record</span>{icon("user-round", 34)}<b class="good">× 1, shared</b></div>
    <div class="ok">{icon("check", 18)} rules resolve automatically</div>
  </div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.front{position:absolute;left:0;right:0;top:0;height:150px;background:#fff;border:2px solid #cfd4e2;border-radius:22px;padding:22px 26px}
.fh{display:flex;gap:12px;align-items:center;color:#4b5470}.fh b{font-size:24px;color:var(--ink)}.fh .chip{margin-left:auto;font-size:15px}
.fp{margin-top:18px;display:flex;gap:12px}
.fp span{display:flex;gap:8px;align-items:center;background:#f4f5f8;border-radius:12px;padding:12px 18px;font-size:18px;font-weight:600;color:var(--ink)}.fp svg{color:#4b5470}
.layers{position:absolute;left:0;right:0;top:176px;bottom:0;display:flex;gap:20px;align-items:stretch}
.old,.new{flex:1;border-radius:22px;padding:22px 24px;display:flex;flex-direction:column}
.old{border:2px dashed #cfd4e2;background:#fbfbfd;opacity:.9}
.new{border:2px solid var(--p300);background:linear-gradient(180deg,#fff,#f6f3ff)}
.pg{margin-top:16px;display:flex;flex-wrap:wrap;gap:8px}
.pg span{display:flex;gap:6px;align-items:center;background:#fff;border:1px solid #dde1ea;border-radius:10px;padding:12px 14px;font-size:18px;font-weight:600;color:#4b5470;transform:rotate(-1deg)}
.pg span:nth-child(even){transform:rotate(1.5deg)}
.pg.n span{transform:none;border-color:var(--p200);color:var(--ink)}.pg.n svg{color:var(--p700)}
.x,.ok{margin-top:auto;display:flex;gap:8px;align-items:center;font-size:17px;font-weight:700}
.x{color:var(--red)}.ok{color:var(--green)}
.cr{margin-top:34px;display:flex;align-items:center;gap:8px;color:var(--red)}.cr.g{color:var(--p700)}
.cr .k{font-size:14px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin-right:8px}
.cr b{margin-left:8px;font-size:17px}.cr .bad{color:var(--red)}.cr .good{color:var(--p700)}
.swap{align-self:center;width:72px;height:72px;border-radius:50%;background:var(--ink);color:#fff;display:flex;align-items:center;justify-content:center;flex:none}
""",
)

# ---------------------------------------------------------------- 6 where Buyience fits: request to order
P(
    "price-resolved-before-send",
    "Where Buyience fits",
    "The request arrives. The price is already worked out.",
    "With the WordPress plugin, a WooCommerce quote request is priced in Nova Core before anyone sends it.",
    f"""
<div class="win req">
  <div class="wb"><i></i><i></i><i></i><span>WooCommerce · quote request</span></div>
  <div class="rb"><div class="rl"><span>Contractor B</span></div><div class="rl"><span>Hex bolt M10</span><b class="mono">× 2,000</b></div><div class="rl"><span>Washer M10</span><b class="mono">× 2,000</b></div>
  <div class="rq">{icon("clock", 14)} Requested from product page · 10:02</div><span class="chip p">{icon("sparkles", 13)} priced automatically</span></div>
</div>
<div class="pipe"><span>{icon("plug", 16)} WP plugin</span></div>
<div class="card core">
  <div class="tag p">{icon("cpu", 16)} Nova Core resolves</div>
  <div class="rv">
    <div class="rw"><span>{icon("tags", 16)} Contractor tier</span><b class="mono">₹40</b></div>
    <div class="rw"><span>{icon("layers", 16)} 2,000+ break</span><b class="mono">₹37</b></div>
    <div class="rw on"><span>{icon("file-signature", 16)} Contract rate</span><b class="mono">₹36</b></div>
  </div>
  <div class="mg"><span>Current cost ₹30</span><span>Margin <b>17%</b></span></div>
  <div class="fl">{icon("shield-check", 18)} Above margin floor · checked before sending</div>
</div>
<div class="pipe p2"><span>{icon("send", 18)} sent</span></div>
<div class="card out">
  <div class="tag g">{icon("circle-check-big", 16)} Accepted</div>
  <div class="ob"><span class="mono">QUOTE Q-2207</span><b class="mono">₹36 / pc</b></div>
  <div class="na">{icon("user-check", 16)} Approval not needed<br><small>above the floor</small></div>
  <div class="ord">{icon("package-check", 18)} Order created<br><small>no retyping</small></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.req{position:absolute;left:0;top:60px;width:340px;bottom:60px}
.rb{padding:16px 18px;display:flex;flex-direction:column;gap:10px}
.rl{display:flex;justify-content:space-between;border:1px solid var(--line);border-radius:12px;padding:12px 14px;font-size:17px;color:var(--ink);font-weight:600}
.rl:first-child{background:#f4f5f8}
.rq{display:flex;gap:6px;align-items:center;font-size:14px;color:var(--mute);margin-top:6px}.rb .chip{font-size:14px;padding:5px 11px}
.pipe{position:absolute;left:340px;width:130px;top:50%;transform:translateY(-50%);height:8px;background:linear-gradient(90deg,#9aa3ba,#a07cf5);border-radius:4px}
.pipe span{position:absolute;left:50%;top:-46px;transform:translateX(-50%);white-space:nowrap;display:flex;gap:6px;align-items:center;font-size:14px;font-weight:700;color:var(--p700);background:var(--bg);padding:4px 8px}
.pipe.p2{left:960px;width:90px;background:linear-gradient(90deg,#a07cf5,#12a27e)}.pipe.p2 span{color:var(--green)}
.core{position:absolute;left:470px;width:490px;top:0;bottom:0;padding:24px 26px;border:2px solid var(--p300);background:linear-gradient(180deg,#fff,#f6f3ff)}
.rv{margin-top:18px;display:flex;flex-direction:column;gap:10px}
.rw{display:flex;justify-content:space-between;align-items:center;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px;font-size:18px;color:var(--ink)}
.rw span{display:flex;gap:8px;align-items:center}.rw span svg{color:var(--p700)}.rw b{font-size:22px;color:var(--faint);text-decoration:line-through}
.rw.on{border:2px solid var(--p700)}.rw.on b{color:var(--ink);text-decoration:none}
.mg{margin-top:12px;display:flex;justify-content:space-between;font-size:16px;color:var(--mute);padding:0 4px}.mg b{color:var(--green)}
.fl{position:absolute;left:26px;right:26px;bottom:24px;display:flex;gap:10px;align-items:center;background:var(--green-bg);border:1px solid var(--green-line);color:var(--green);border-radius:12px;padding:14px 16px;font-size:17px;font-weight:700}
.out{position:absolute;right:0;width:374px;top:60px;bottom:60px;padding:22px 24px;border:2px solid var(--green-line)}
.ob{margin-top:16px;display:flex;flex-direction:column;gap:6px;border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.ob span{font-size:13px;color:var(--mute);letter-spacing:.06em}.ob b{font-size:30px;color:var(--ink)}
.na{margin-top:14px;display:flex;flex-wrap:wrap;gap:4px 8px;align-items:center;font-size:16px;font-weight:600;color:var(--ink)}.na small{width:100%;padding-left:24px;font-size:14px;color:var(--mute);font-weight:500}.na svg{color:var(--green)}
.ord{position:absolute;left:24px;right:24px;bottom:22px;display:flex;flex-direction:column;align-items:center;gap:4px;background:var(--green);color:#fff;border-radius:14px;padding:14px;font-size:18px;font-weight:700;text-align:center}
.ord small{font-size:14px;font-weight:600;opacity:.9}
.ord svg{margin-bottom:2px}
""",
)
print("built", D)
