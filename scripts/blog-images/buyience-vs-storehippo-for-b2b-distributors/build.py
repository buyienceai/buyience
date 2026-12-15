import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# StoreHippo side is drawn in neutral slate (no third-party branding); Buyience in purple.
SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.r{background:var(--red-bg);color:var(--red)}.ic.n{background:#eef0f5;color:#4b5470}.ic.s{background:var(--p700);color:#fff}
.ic.a{background:#fff4d6;color:var(--amber)}
.tag{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.tag.n{color:#4b5470}.tag.p{color:var(--p700)}
.chip.a{background:#fff4d6;color:var(--amber);border:1px solid #f3dc9b}
"""

# ---------------------------------------------------------------- 0 hero: breadth vs depth
sats = [
    ("store", "B2B store"),
    ("users", "Multi-vendor marketplace"),
    ("map-pin", "Sub-stores by location"),
    ("smartphone", "iOS and Android apps"),
    ("shopping-bag", "B2C on the same platform"),
    ("receipt", "GST in the tax engine"),
]
cx, cy, rx, ry = 330, 236, 222, 156
sat_html, sat_lines = "", ""
for i, (ic, t) in enumerate(sats):
    a = math.radians(-90 + i * 60)
    x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
    sat_lines += f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="#cfd4e2" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>'
    sat_html += f'<div class="sat" style="left:{x:.0f}px;top:{y:.0f}px">{icon(ic, 18)}<span>{t}</span></div>'
deep = [
    ("file-question", "Price request"),
    ("sparkles", "Quote drafted from the customer’s tier"),
    ("messages-square", "Counter-offers in a Digital Sales Room"),
    ("user-check", "Owner or manager approves the discount"),
    ("shield-check", "Margin floor holds the line"),
    ("package-check", "Order, with stock reserved"),
]
deep_html = "".join(
    f'<div class="dp" style="margin-left:{i * 26}px"><div class="dn">{icon(ic, 20, "#fff" if i == 5 else "#6d5df6")}</div><span>{t}</span></div>'
    for i, (ic, t) in enumerate(deep)
)
P(
    "breadth-vs-depth",
    "Buyience vs StoreHippo",
    "One goes wide. The other goes deep on the quote.",
    "StoreHippo spans stores, marketplaces and apps. Buyience covers the road from price request to order.",
    f"""
<div class="card side wide">
  <div class="tag n">{icon("layout-grid", 18)} StoreHippo · broad</div>
  <svg class="sl" width="660" height="460" viewBox="0 0 660 460">{sat_lines}</svg>
  <div class="hub">{icon("layout-dashboard", 26)}<b>One dashboard</b></div>
  {sat_html}
</div>
<div class="vs">vs</div>
<div class="card side deepc">
  <div class="tag p">{icon("arrow-down-right", 18)} Buyience · deep</div>
  <div class="stack">{deep_html}</div>
  <div class="dl"><span>Depth on each deal</span></div>
</div>
""",
    foot="As described on each vendor’s own website",
    css=SHARED + """
.side{position:absolute;top:0;bottom:0;padding:24px 28px;overflow:hidden}
.wide{left:0;width:660px;background:linear-gradient(180deg,#fff,#f7f8fb)}
.deepc{right:0;width:660px;background:linear-gradient(180deg,#fff,#f6f3ff)}
.sl{position:absolute;left:0;top:30px}
.hub{position:absolute;left:330px;top:266px;transform:translate(-50%,-50%);width:150px;height:150px;border-radius:50%;background:#eef0f5;border:3px solid #cfd4e2;color:#4b5470;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;font-size:17px;text-align:center}
.hub b{color:var(--ink);font-size:17px}
.sat{position:absolute;transform:translate(-50%,calc(-50% + 30px));display:flex;gap:8px;align-items:center;white-space:nowrap;background:#fff;border:1px solid #dfe3ec;border-radius:999px;padding:10px 16px;font-size:16px;font-weight:600;color:var(--ink);box-shadow:0 6px 16px rgba(27,19,64,.05)}
.sat svg{color:#4b5470}
.vs{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:64px;height:64px;border-radius:50%;background:var(--ink);color:#fff;font-weight:800;font-size:20px;display:flex;align-items:center;justify-content:center;z-index:3;box-shadow:0 0 0 8px var(--bg)}
.stack{margin-top:22px;display:flex;flex-direction:column;gap:10px;position:relative}
.dp{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 16px 10px 10px;font-size:17px;font-weight:600;color:var(--ink);width:fit-content;box-shadow:0 6px 16px rgba(109,93,246,.06)}
.dn{width:42px;height:42px;border-radius:12px;background:var(--p100);display:flex;align-items:center;justify-content:center;flex:none}
.dp:last-child{background:linear-gradient(135deg,#8b5cf6,#6d5df6);color:#fff;border-color:transparent}.dp:last-child .dn{background:rgba(255,255,255,.2)}
.dl{position:absolute;right:30px;top:70px;bottom:28px;width:30px;display:flex;justify-content:center}
.dl:before{content:"";position:absolute;top:0;bottom:16px;width:4px;border-radius:2px;background:linear-gradient(180deg,#ddd5fc,#6d5df6)}
.dl:after{content:"";position:absolute;bottom:0;border:12px solid transparent;border-top:16px solid #6d5df6;border-bottom:0}
.dl span{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%) rotate(90deg);white-space:nowrap;background:#f6f3ff;padding:0 10px;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--p700)}
""",
)

# ---------------------------------------------------------------- 1 quote flow lanes
def lane(nodes, cls):
    out = []
    for i, (ic, t, extra) in enumerate(nodes):
        if i:
            out.append(f'<div class="ar {extra}">{icon("chevron-right", 22)}</div>')
        out.append(f'<div class="nd {extra}"><div class="ic {cls}">{icon(ic, 22)}</div><div class="h">{t}</div></div>')
    return "".join(out)

sh = [
    ("file-question", "Buyer requests a quote", ""),
    ("split", "Routed to the seller", ""),
    ("send", "Seller sends a price", ""),
    ("phone", "Next round by phone or email", "off"),
]
by = [
    ("sparkles", "Drafted from the customer’s tier", ""),
    ("messages-square", "Counter-offers in the deal room", ""),
    ("user-check", "Manager approves the discount", ""),
    ("shield-check", "Margin floor holds", ""),
    ("package-check", "Becomes an order, stock reserved", "end"),
]
P(
    "quote-flow",
    "Where the two differ",
    "A routed request, or a negotiation with guardrails",
    "StoreHippo’s pages describe routing a quote to a seller. Buyience is built for the rounds that come after.",
    f"""
<div class="lane ln">
  <div class="lt"><span class="tag n">{icon("layout-grid", 18)} StoreHippo · as described</span><span class="note">Later rounds, approvals for discounts and margin limits aren’t described on its pages</span></div>
  <div class="row4">{lane(sh, "n")}</div>
</div>
<div class="lane lb">
  <div class="lt"><span class="tag p">{icon("arrow-down-right", 18)} Buyience</span><span class="note p">Every change kept in the price-change history</span></div>
  <div class="row5">{lane(by, "p")}</div>
</div>
""",
    foot="Based on each vendor’s published pages",
    css=SHARED + """
.lane{position:absolute;left:0;right:0;height:244px;border-radius:22px;padding:22px 26px;border:1px solid var(--line);display:flex;flex-direction:column;justify-content:space-between}
.ln{top:0;background:linear-gradient(90deg,#fff,#f6f7fa)}.lb{bottom:0;background:linear-gradient(90deg,#fff,#f5f2ff)}
.lt{display:flex;justify-content:space-between;align-items:center}
.note{font-size:15px;color:var(--mute);display:flex;align-items:center;gap:8px}.note.p{color:var(--p700);font-weight:600}
.row4,.row5{display:flex;align-items:center;gap:10px;margin-bottom:6px}
.nd{flex:1;display:flex;flex-direction:column;gap:12px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px;height:146px}
.nd .h{font-size:18px;line-height:1.25}
.nd.off{background:transparent;border:2px dashed #cfd4e2}.nd.off .h{color:var(--mute)}
.nd.end{background:linear-gradient(135deg,#8b5cf6,#6d5df6);border-color:transparent}.nd.end .h{color:#fff}.nd.end .ic{background:rgba(255,255,255,.2);color:#fff}
.ar{color:#b9bfd0;flex:none}.ar.off{color:#cfd4e2}.lb .ar{color:var(--p400)}
""",
)

# ---------------------------------------------------------------- 2 worked example: deal room + margin meter
P(
    "worked-example",
    "A worked example",
    "The buyer asks for 8% off. What happens next?",
    "In Buyience the counter, the approval and the margin check all happen on the same quote.",
    f"""
<div class="card room">
  <div class="rh"><div class="ic p">{icon("messages-square", 22)}</div><div><div class="h">Deal room · Contractor account</div><div class="m">2,000 units across 6 SKUs · quote v2</div></div><span class="chip p">{icon("history", 15)} 3 revisions</span></div>
  <div class="th">
    <div class="msg me"><div class="av s">R</div><div class="bb"><b>Rep</b> Quote sent at the contractor’s tier price</div></div>
    <div class="msg them"><div class="bb"><b>Buyer</b> Can you do 8% off the whole order?</div><div class="av b">C</div></div>
    <div class="sys r">{icon("shield-alert", 17)} 8% goes below the margin floor · needs approval</div>
    <div class="msg me"><div class="av o">O</div><div class="bb"><b>Owner</b> Approved 5%. Still above the floor.</div></div>
    <div class="sys g">{icon("package-check", 17)} Agreed · order created, stock reserved in the right warehouse</div>
  </div>
</div>
<div class="card meter">
  <div class="h mt">Discount vs margin floor</div>
  <div class="scale">
    <div class="track"><div class="safe"></div><div class="risk"></div></div>
    <div class="floor"><span>Margin floor</span></div>
    <div class="mk ask"><span>8% asked</span></div>
    <div class="mk ok"><span>5% approved</span></div>
    <div class="tk t0">0%</div><div class="tk t10">10%</div>
  </div>
  <div class="leg"><span><i class="s"></i>Room to agree</span><span><i class="r"></i>Below the floor</span></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.room{position:absolute;left:0;top:0;bottom:0;width:900px;padding:22px 26px;display:flex;flex-direction:column}
.rh{display:flex;gap:14px;align-items:center;padding-bottom:16px;border-bottom:1px solid var(--line)}.rh>div:nth-child(2){flex:1}.rh .h{font-size:20px}.rh .m{font-size:15px}
.th{flex:1;display:flex;flex-direction:column;justify-content:space-around;padding-top:10px}
.msg{display:flex;gap:12px;align-items:center}.msg.them{align-self:flex-end}
.av{width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800;font-size:16px;flex:none}
.av.s{background:#8662f2}.av.b{background:#f08c2e}.av.o{background:var(--ink)}
.bb{background:#f3f1fd;border-radius:16px;padding:11px 16px;font-size:17px;color:var(--ink)}.bb b{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin-bottom:2px}
.them .bb{background:#fff1e4}
.sys{align-self:center;display:flex;gap:8px;align-items:center;font-size:15px;font-weight:700;border-radius:999px;padding:8px 16px}
.sys.r{background:var(--red-bg);color:var(--red);border:1px solid var(--red-line)}.sys.g{background:var(--green-bg);color:var(--green);border:1px solid var(--green-line)}
.meter{position:absolute;left:930px;right:0;top:0;bottom:0;padding:24px 26px}
.mt{font-size:20px}
.scale{position:relative;height:330px;margin:34px 0 0 0}
.track{position:absolute;left:40px;top:0;bottom:0;width:26px;border-radius:13px;overflow:hidden;display:flex;flex-direction:column-reverse}
.safe{height:60%;background:linear-gradient(0deg,#ddd5fc,#8b5cf6)}.risk{flex:1;background:repeating-linear-gradient(135deg,#e5484d 0 8px,#f7b4b6 8px 16px)}
.floor{position:absolute;left:28px;right:0;bottom:60%;border-top:3px dashed var(--ink)}
.floor span{position:absolute;right:0;top:-30px;font-size:14px;font-weight:800;color:var(--ink)}
.mk{position:absolute;left:66px;height:0}
.mk:before{content:"";position:absolute;left:0;top:-8px;border:8px solid transparent;border-right:12px solid currentColor;transform:translateX(-12px)}
.mk span{position:absolute;left:12px;top:-17px;white-space:nowrap;font-size:15px;font-weight:700;color:#fff;border-radius:8px;padding:6px 10px}
.mk.ask{bottom:80%;color:var(--red)}.mk.ask span{background:var(--red)}
.mk.ok{bottom:50%;color:var(--green)}.mk.ok span{background:var(--green)}
.tk{position:absolute;left:0;font-size:13px;color:var(--faint);font-family:var(--mono)}.t0{bottom:-6px}.t10{top:-6px}
.leg{display:flex;flex-direction:column;gap:8px;margin-top:22px;font-size:14px;color:var(--mute)}.leg span{display:flex;gap:8px;align-items:center}
.leg i{width:14px;height:14px;border-radius:4px}.leg i.s{background:#a07cf5}.leg i.r{background:#e5484d}
""",
)

# ---------------------------------------------------------------- 3 pricing chart
W, H, L, T = 860, 380, 70, 20  # plot box in svg
def px(v):  # v in lakh, 0..50
    return L + v / 50 * W
def py(c):  # c in rupees, 0..60000
    return T + H - c / 60000 * H
grid = ""
for c in (0, 20000, 40000, 60000):
    grid += f'<line x1="{L}" y1="{py(c)}" x2="{L + W}" y2="{py(c)}" stroke="#ece9f8" stroke-width="2"/>'
    grid += f'<text x="{L - 14}" y="{py(c) + 5}" text-anchor="end">₹{c // 1000}k</text>' if c else f'<text x="{L - 14}" y="{py(c) + 5}" text-anchor="end">0</text>'
for v in (0, 10, 20, 30, 40, 50):
    grid += f'<text x="{px(v)}" y="{T + H + 30}" text-anchor="middle">₹{v}L</text>'
sh_line = f"M{px(0)} {py(30000)} L{px(50)} {py(30000 + 0.005 * 50e5)}"
sh_area = f"M{px(0)} {py(30000)} L{px(50)} {py(55000)} L{px(50)} {py(14999)} L{px(0)} {py(14999)}Z"
P(
    "pricing",
    "Pricing",
    "A per-order fee makes the gap grow with your volume",
    "Monthly cost on published prices, by the value of orders you put through each month.",
    f"""
<div class="card chart">
  <svg width="960" height="440" viewBox="0 0 960 440" class="pl">
    <defs><linearGradient id="gap" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ebe7fd" stop-opacity=".5"/><stop offset="1" stop-color="#ddd5fc"/></linearGradient></defs>
    {grid}
    <path d="{sh_area}" fill="url(#gap)"/>
    <path d="{sh_line}" stroke="#4b5470" stroke-width="5" fill="none" stroke-linecap="round"/>
    <line x1="{px(0)}" y1="{py(14999)}" x2="{px(50)}" y2="{py(14999)}" stroke="#6d5df6" stroke-width="5" stroke-linecap="round"/>
    <line x1="{px(0)}" y1="{py(5999)}" x2="{px(50)}" y2="{py(5999)}" stroke="#c847e9" stroke-width="4" stroke-dasharray="10 9" stroke-linecap="round"/>
    <circle cx="{px(20)}" cy="{py(40000)}" r="8" fill="#4b5470" stroke="#fff" stroke-width="3"/>
    <circle cx="{px(20)}" cy="{py(14999)}" r="8" fill="#6d5df6" stroke="#fff" stroke-width="3"/>
    <line x1="{px(20)}" y1="{py(40000) + 12}" x2="{px(20)}" y2="{py(14999) - 12}" stroke="#8662f2" stroke-width="2" stroke-dasharray="4 5"/>
    <text x="{L + W / 2}" y="{T + H + 62}" text-anchor="middle" class="ax">Order value per month (₹ lakh)</text>
  </svg>
  <div class="pin" style="left:{px(20) + 40}px;top:{py(30000) - 6}px"><b>At ₹20 lakh a month</b><span>₹40,000 vs ₹14,999</span></div>
</div>
<div class="legend">
  <div class="lg"><i style="background:#4b5470"></i><div><div class="h">StoreHippo Enterprise</div><div class="m">₹30,000/month + 0.5% per order</div></div></div>
  <div class="lg"><i style="background:#6d5df6"></i><div><div class="h">Buyience standard</div><div class="m">₹14,999/month, no per-order fee</div></div></div>
  <div class="lg"><i class="dash"></i><div><div class="h">Buyience founder price</div><div class="m">₹5,999/month, first 50 customers</div></div></div>
  <div class="lg big"><div class="ic s">{icon("trending-up", 22)}</div><div><div class="h">At ₹50 lakh a month</div><div class="m">₹55,000 vs ₹14,999</div></div></div>
  <div class="cav">{icon("info", 18)}<span>Not like-for-like: StoreHippo’s price also covers a marketplace, sub-stores and apps.</span></div>
</div>
""",
    foot="Published prices excl. taxes, StoreHippo checked 2 Nov 2026. Fee applied to order value.",
    css=SHARED + """
.chart{position:absolute;left:0;top:0;bottom:0;width:1000px;padding:20px}
.pl text{font:500 15px Inter;fill:#9a97b5}.pl text.ax{font-size:15px;font-weight:600;fill:#6b6890}
.pin{position:absolute;display:flex;flex-direction:column;background:var(--ink);color:#fff;border-radius:12px;padding:10px 14px;font-size:15px}.pin b{font-size:13px;color:#ddd5fc;letter-spacing:.04em}.pin span{font-size:19px;font-weight:700}
.legend{position:absolute;left:1030px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.lg{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 18px}
.lg i{width:28px;height:6px;border-radius:3px;flex:none}.lg i.dash{background:repeating-linear-gradient(90deg,#c847e9 0 8px,transparent 8px 13px)}
.lg.big{background:var(--p50);border-color:var(--p200)}.lg .h{font-size:18px}.lg .m{font-size:14px;margin-top:2px}
.cav{margin-top:auto;display:flex;gap:10px;align-items:flex-start;background:var(--p50);border-radius:14px;padding:14px 16px;font-size:15px;line-height:1.4;color:var(--body)}.cav svg{color:var(--p700);flex:none;margin-top:2px}
""",
)

# ---------------------------------------------------------------- 4 accounting handoff
P(
    "accounting-handoff",
    "Accounting, GST and your systems",
    "How does a confirmed order reach your books?",
    "Many Indian distributors keep their books in Tally or Busy. Ask each vendor to show this part live.",
    f"""
<svg class="wires" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M400 110 C 640 110, 760 230, 1000 240" stroke="#9aa3ba" stroke-width="4" fill="none" stroke-dasharray="12 9"/>
  <path d="M400 410 C 640 410, 760 290, 1000 280" stroke="#a07cf5" stroke-width="4" fill="none" stroke-dasharray="12 9"/>
</svg>
<div class="src s1"><div class="tag n">{icon("layout-grid", 18)} StoreHippo</div><div class="h">ERP, CRM and legacy systems can be connected</div><div class="m">Custom integrations listed on the Platinum plan</div></div>
<div class="src s2"><div class="tag p">{icon("arrow-down-right", 18)} Buyience</div><div class="h">Handles the sales work before the invoice</div><div class="m">Passes confirmed orders on; not accounting software</div></div>
<div class="st t1"><span class="chip a">{icon("circle-help", 16)} Tally not named on the pages we checked</span></div>
<div class="st t2"><span class="chip a">{icon("hourglass", 16)} Direct Tally sync in development, not live</span></div>
<div class="card books">
  <div class="ic n bk">{icon("book-open", 30)}</div>
  <div class="h">Your accounting</div>
  <div class="m">Tally or Busy</div>
  <div class="rows"><div class="lr"><span>Sales order SO-1041</span><b>posted</b></div><div class="lr"><span>Sales order SO-1042</span><b>posted</b></div><div class="lr q"><span>Sales order SO-1043</span><b>?</b></div></div>
  <div class="ask">{icon("message-circle-question", 18)} Ask: which plan, and what happens if it fails?</div>
</div>
""",
    foot="From StoreHippo’s published pages and Buyience’s roadmap",
    css=SHARED + """
.wires{position:absolute;inset:0}
.src{position:absolute;left:0;width:400px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px 24px;display:flex;flex-direction:column;gap:8px;box-shadow:0 8px 22px rgba(27,19,64,.05)}
.src .h{font-size:21px;line-height:1.25;margin-top:4px}.src .m{font-size:15px}
.s1{top:30px}.s2{top:310px;border-color:var(--p300)}
.st{position:absolute;left:700px;transform:translate(-50%,-50%)}.t1{top:168px}.t2{top:352px}.st .chip{font-size:15px;box-shadow:0 0 0 6px var(--bg)}
.books{position:absolute;left:1000px;right:0;top:30px;bottom:30px;padding:26px;display:flex;flex-direction:column;align-items:center;text-align:center}
.bk{width:68px;height:68px;border-radius:18px;margin-bottom:12px}
.books .h{font-size:22px}.books .m{font-size:16px}
.rows{width:100%;display:flex;flex-direction:column;gap:10px;margin:20px 0}.lr{display:flex;justify-content:space-between;font-size:15px;color:var(--body);padding:8px 12px;border-radius:10px;background:#f7f8fb}.lr b{color:var(--green);font-size:13px;text-transform:uppercase;letter-spacing:.06em}.lr.q{background:#fff4d6}.lr.q b{color:var(--amber);font-size:16px}.rows i{display:block;height:10px;border-radius:5px;background:#eef0f5}.rows i:nth-child(2){width:70%}.rows i:nth-child(3){width:85%}
.ask{margin-top:auto;display:flex;gap:8px;align-items:center;font-size:14px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:12px;padding:10px 12px;text-align:left}.ask svg{flex:none}
""",
)

# ---------------------------------------------------------------- 5 when to choose (decision tree)
left = [
    ("users", "A marketplace with other sellers"),
    ("map-pin", "Several storefronts, by region or category"),
    ("smartphone", "Branded iOS and Android apps"),
    ("shopping-bag", "B2C and B2B on one platform"),
    ("receipt", "GST in the storefront tax engine today"),
]
right = [
    ("file-text", "Most revenue starts as a quote"),
    ("shield-check", "Discount approvals and a margin floor"),
    ("warehouse", "Stock held at order, across warehouses"),
    ("tags", "Customer pricing across many accounts"),
    ("percent", "No per-order fee, lower monthly cost"),
]
li = "".join(f'<li>{icon(ic, 18)}<span>{t}</span></li>' for ic, t in left)
ri = "".join(f'<li>{icon(ic, 18)}<span>{t}</span></li>' for ic, t in right)
P(
    "when-to-choose",
    "Which one fits",
    "Start with where your revenue begins",
    "Neither is better in the abstract. Pick the one shaped like your business, now and in two years.",
    f"""
<div class="root">{icon("git-fork", 22)} Where does most of your revenue start?</div>
<svg class="tree" width="1424" height="120" viewBox="0 0 1424 120"><path d="M712 52 V78 M712 78 H350 V120 M712 78 H1074 V120" stroke="#c9b8fa" stroke-width="3" fill="none"/></svg>
<div class="br bl"><span>Across many stores, sellers or apps</span></div>
<div class="br brr"><span>In a quote that gets negotiated</span></div>
<div class="card pick pl"><div class="ph"><div class="ic n">{icon("layout-grid", 24)}</div><div class="h">Choose StoreHippo</div></div><ul>{li}</ul></div>
<div class="card pick pr"><div class="ph"><div class="ic s">{icon("arrow-down-right", 24)}</div><div class="h">Choose Buyience</div></div><ul>{ri}</ul></div>
""",
    foot="From the comparison in this guide",
    css=SHARED + """
.root{position:absolute;left:50%;top:0;transform:translateX(-50%);display:flex;gap:10px;align-items:center;background:var(--ink);color:#fff;border-radius:999px;padding:14px 26px;font-size:20px;font-weight:700;white-space:nowrap}
.tree{position:absolute;left:0;top:0}
.br{position:absolute;top:96px;transform:translateX(-50%);z-index:2}.br span{display:inline-block;background:var(--bg);padding:0 12px;font-size:16px;font-weight:700;color:var(--p700)}
.bl{left:350px}.brr{left:1074px}
.pick{position:absolute;top:130px;bottom:0;width:660px;padding:22px 26px}
.pl{left:20px;background:linear-gradient(180deg,#fff,#f7f8fb)}.pr{right:20px;border:2px solid var(--p300);background:linear-gradient(180deg,#fff,#f6f3ff)}
.ph{display:flex;gap:14px;align-items:center;margin-bottom:12px}.ph .h{font-size:23px}
ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
li{display:flex;gap:12px;align-items:center;font-size:17px;color:var(--body);background:#fff;border:1px solid var(--line);border-radius:12px;padding:9px 14px}
.pl li svg{color:#4b5470}.pr li svg{color:var(--p700)}
""",
)

# ---------------------------------------------------------------- 6 demo scorecard
qs = [
    "Show this customer’s price for this quantity",
    "8% off: who approves, and what stops it below cost?",
    "Show the history of offers on this quote",
    "Show the stock held for this order, by location",
    "Show what reaches our accounting, and failures",
    "What do we pay per month and per order?",
]
rows = "".join(
    f'<div class="qr"><span class="qn">{i + 1}</span><span class="qt">{q}</span><i class="bx"></i><i class="bx"></i></div>'
    for i, q in enumerate(qs)
)
P(
    "demo-scorecard",
    "Questions to ask in a demo",
    "Bring last month’s real quote. Make both run it live.",
    "Six questions, one scorecard. Tick only what you saw working, not what you were told.",
    f"""
<div class="ticket">
  <div class="ic s tk">{icon("file-text", 28)}</div>
  <div class="tl">Bring this</div>
  <div class="h">One real quote from last month</div>
  <div class="m">The hardest one: big quantity, several SKUs, a discount request</div>
  <div class="perf"></div>
  <div class="mini mono"><span>Qty</span><b>2,000</b></div>
  <div class="mini mono"><span>SKUs</span><b>6</b></div>
  <div class="mini mono"><span>Asked</span><b>−8%</b></div>
  <div class="bc"></div>
</div>
<div class="card sheet">
  <div class="qh"><span class="qt">{icon("clipboard-check", 18)} Demo scorecard</span><span class="col">StoreHippo</span><span class="col">Buyience</span></div>
  {rows}
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.ticket{position:absolute;left:0;top:0;bottom:0;width:340px;border-radius:22px;background:linear-gradient(160deg,#8b5cf6,#6d5df6);color:#fff;padding:28px;display:flex;flex-direction:column;gap:10px;box-shadow:0 20px 44px rgba(109,93,246,.3)}
.tk{background:rgba(255,255,255,.2);width:58px;height:58px}.tl{margin-top:8px;font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#ddd5fc}
.ticket .h{color:#fff;font-size:25px;line-height:1.2}.ticket .m{color:#ddd5fc;font-size:16px;line-height:1.35}
.perf{margin:8px -28px;border-top:3px dashed rgba(255,255,255,.35)}
.bc{margin-top:auto;height:54px;border-radius:6px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.85) 0 3px,transparent 3px 7px,rgba(255,255,255,.85) 7px 8px,transparent 8px 12px,rgba(255,255,255,.85) 12px 17px,transparent 17px 20px)}
.mini{display:flex;justify-content:space-between;font-size:16px;color:#ddd5fc}.mini b{color:#fff;font-size:20px}
.sheet{position:absolute;left:370px;right:0;top:0;bottom:0;padding:10px 26px 16px}
.qh,.qr{display:grid;grid-template-columns:44px 1fr 130px 130px;align-items:center;gap:10px}
.qh{padding:14px 0;border-bottom:2px solid var(--line);font-size:14px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.qh .qt{grid-column:1/3;display:flex;gap:8px;align-items:center;color:var(--ink)}.qh .qt svg{color:var(--p700)}
.col{text-align:center}.qh .col:last-child{color:var(--p700)}
.qr{padding:20px 0;border-bottom:1px solid var(--line)}.qr:last-child{border-bottom:0}
.qn{width:32px;height:32px;border-radius:50%;background:var(--p100);color:var(--p700);font-weight:800;font-size:15px;display:flex;align-items:center;justify-content:center}
.qr .qt{font-size:18px;color:var(--ink);font-weight:500}
.bx{justify-self:center;width:28px;height:28px;border-radius:8px;border:2px solid #cfd4e2;background:#fff}
.qr .bx:last-child{border-color:var(--p300)}
""",
)
print("built", D)
