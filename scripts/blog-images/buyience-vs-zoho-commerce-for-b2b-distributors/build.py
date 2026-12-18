import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# Zoho side is drawn in neutral slate (no third-party branding); Buyience in purple.
SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.r{background:var(--red-bg);color:var(--red)}.ic.n{background:#eef0f5;color:#4b5470}.ic.s{background:var(--p700);color:#fff}
.tag{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.tag.n{color:#4b5470}.tag.p{color:var(--p700)}
.chip.a{background:#fff4d6;color:var(--amber);border:1px solid #f3dc9b}
"""

# ---------------------------------------------------------------- 0 hero: ecosystem vs negotiation
P(
    "ecosystem-vs-negotiation",
    "Buyience vs Zoho Commerce",
    "One Zoho ecosystem, or one quote that gets negotiated",
    "Zoho keeps store, stock and books together. Buyience covers the rounds between first price and agreed price.",
    f"""
<div class="card side zl">
  <div class="tag n">{icon("circle-dot", 18)} Zoho Commerce · connected</div>
  <div class="venn">
    <div class="ci c1"><div>{icon("store", 26)}<b>Commerce</b><span>Store + B2B store</span></div></div>
    <div class="ci c2"><div>{icon("boxes", 26)}<b>Inventory</b><span>Items, stock</span></div></div>
    <div class="ci c3"><div>{icon("book-open", 26)}<b>Books</b><span>Accounts, GST</span></div></div>
    <div class="core">{icon("refresh-cw", 18)} Two-way sync</div>
  </div>
</div>
<div class="vs">vs</div>
<div class="card side bl">
  <div class="tag p">{icon("arrow-down-right", 18)} Buyience · negotiated</div>
  <svg class="zz" width="620" height="420" viewBox="0 0 620 420">
    <defs><linearGradient id="zg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9b8fa"/><stop offset="1" stop-color="#6d5df6"/></linearGradient></defs>
    <path d="M120 40 L500 110 L120 180 L500 250 L310 330" stroke="url(#zg)" stroke-width="4" fill="none" stroke-dasharray="10 8" stroke-linecap="round"/>
    <line x1="40" y1="372" x2="580" y2="372" stroke="#1b1340" stroke-width="3" stroke-dasharray="8 7"/>
  </svg>
  <div class="who w1">{icon("store", 18)} You</div><div class="who w2">Buyer {icon("user-round", 18)}</div>
  <div class="bub b1" style="left:30px;top:96px">Tier price</div>
  <div class="bub b2 by" style="right:30px;top:166px">Asks 8% off</div>
  <div class="bub b3" style="left:30px;top:236px">{icon("user-check", 16)} Approved 5%</div>
  <div class="bub b4 by" style="right:30px;top:306px">Accepts</div>
  <div class="agreed">{icon("package-check", 20)} Agreed order</div>
  <div class="floor">Margin floor</div>
</div>
""",
    foot="As described in each vendor’s own documentation",
    css=SHARED + """
.side{position:absolute;top:0;bottom:0;width:660px;padding:24px 28px;overflow:hidden}
.zl{left:0;background:linear-gradient(180deg,#fff,#f7f8fb)}.bl{right:0;background:linear-gradient(180deg,#fff,#f6f3ff)}
.venn{position:absolute;left:0;right:0;top:56px;bottom:0}
.ci{position:absolute;width:250px;height:250px;border-radius:50%;border:3px solid #cfd4e2;background:rgba(238,240,245,.65);display:flex;padding:40px;color:#4b5470}
.ci>div{display:flex;flex-direction:column;gap:4px;align-items:center;text-align:center}
.ci b{font-size:21px;color:var(--ink);margin-top:6px}.ci span{font-size:15px;color:var(--mute)}
.c1{left:90px;top:10px;align-items:flex-start;justify-content:flex-start}.c1>div{margin:6px 0 0 18px}
.c2{left:320px;top:10px;justify-content:flex-end}.c2>div{margin:6px 18px 0 0}
.c3{left:205px;top:186px;align-items:flex-end;justify-content:center}.c3>div{margin-bottom:4px}
.core{position:absolute;left:330px;top:212px;transform:translate(-50%,-50%);display:flex;gap:8px;align-items:center;background:var(--ink);color:#fff;border-radius:999px;padding:10px 16px;font-size:15px;font-weight:700;white-space:nowrap;box-shadow:0 0 0 6px #f3f4f8}
.vs{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:64px;height:64px;border-radius:50%;background:var(--ink);color:#fff;font-weight:800;font-size:20px;display:flex;align-items:center;justify-content:center;z-index:3;box-shadow:0 0 0 8px var(--bg)}
.zz{position:absolute;left:20px;top:60px}
.who{position:absolute;top:66px;display:flex;gap:8px;align-items:center;font-size:14px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}.w1{left:40px}.w2{right:40px}
.bub{position:absolute;display:flex;gap:8px;align-items:center;background:var(--p700);color:#fff;border-radius:14px;padding:10px 16px;font-size:17px;font-weight:600;box-shadow:0 8px 20px rgba(109,93,246,.2)}
.bub.by{background:#fff;color:var(--ink);border:1px solid var(--line)}
.bub.b3{background:var(--green)}
.agreed{position:absolute;left:50%;top:372px;transform:translate(-50%,-50%);display:flex;gap:10px;align-items:center;background:linear-gradient(135deg,#8b5cf6,#6d5df6);color:#fff;border-radius:14px;padding:12px 20px;font-size:18px;font-weight:700;box-shadow:0 0 0 6px #f6f3ff}
.floor{position:absolute;right:40px;bottom:30px;font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--ink)}
""",
)

# ---------------------------------------------------------------- 1 quote flow: straight line vs loop
P(
    "quote-flow",
    "Where the two differ",
    "Both can quote. What happens after the first price?",
    "Zoho documents request, price, accept or decline. Buyience keeps every round, approval and floor check on the quote.",
    f"""
<div class="card fl">
  <div class="tag n">{icon("circle-dot", 18)} Zoho Commerce · as documented</div>
  <div class="line">
    <div class="st"><div class="ic n">{icon("file-question", 22)}</div><span>Buyer requests a quote</span></div>
    <div class="ar">{icon("arrow-right", 20)}</div>
    <div class="st"><div class="ic n">{icon("pencil", 22)}</div><span>You enter a rate per item</span></div>
    <div class="ar">{icon("arrow-right", 20)}</div>
    <div class="fork">
      <div class="fo ok">{icon("check", 18)} Accept <i>→ draft sales order</i></div>
      <div class="fo no">{icon("x", 18)} Decline <i>→ email or phone</i></div>
    </div>
  </div>
  <div class="gap">{icon("circle-help", 18)}<span>Rounds of negotiation, discount approval and a margin limit aren’t described in Zoho’s quote documentation. Ask Zoho directly.</span></div>
</div>
<div class="card lp">
  <div class="tag p">{icon("arrow-down-right", 18)} Buyience · rounds on one quote</div>
  <svg class="ring" width="380" height="380" viewBox="0 0 380 380">
    <circle cx="190" cy="190" r="140" fill="none" stroke="#ebe7fd" stroke-width="26"/>
    <circle cx="190" cy="190" r="140" fill="none" stroke="#8b5cf6" stroke-width="6" stroke-dasharray="40 18" stroke-linecap="round"/>
  </svg>
  <div class="mid"><b>Rounds</b><span>until agreed</span></div>
  <div class="rn r1"><div class="ic s">{icon("sparkles", 20)}</div>Draft from tier</div>
  <div class="rn r2"><div class="ic p">{icon("messages-square", 20)}</div>Buyer counters</div>
  <div class="rn r3"><div class="ic g">{icon("user-check", 20)}</div>Manager approves</div>
  <div class="rn r4"><div class="ic p">{icon("shield-check", 20)}</div>Floor checked</div>
  <div class="out">{icon("package-check", 20)} Agreed quote becomes the order</div>
</div>
""",
    foot="Based on each vendor’s published documentation",
    css=SHARED + """
.fl{position:absolute;left:0;top:0;bottom:0;width:640px;padding:24px 28px;display:flex;flex-direction:column;background:linear-gradient(180deg,#fff,#f7f8fb)}
.line{flex:1;display:flex;align-items:center;gap:8px}
.st{width:150px;display:flex;flex-direction:column;gap:12px;align-items:flex-start;background:#fff;border:1px solid #dfe3ec;border-radius:16px;padding:16px;font-size:17px;font-weight:600;color:var(--ink);line-height:1.25}
.ar{color:#9aa3ba;flex:none}.gap{display:flex;gap:10px;align-items:flex-start;background:#eef0f5;border-radius:14px;padding:14px 16px;font-size:15px;line-height:1.4;color:#4b5470}.gap svg{flex:none;margin-top:2px}
.fork{display:flex;flex-direction:column;gap:14px;flex:1}
.fo{display:flex;flex-direction:column;gap:4px;border-radius:14px;padding:14px 16px;font-size:18px;font-weight:700}.fo svg{display:inline}
.fo i{font-style:normal;font-size:14px;font-weight:500}
.fo.ok{background:var(--green-bg);color:var(--green);border:1px solid var(--green-line)}
.fo.no{background:#fff;color:var(--mute);border:2px dashed #cfd4e2}
.lp{position:absolute;left:670px;right:0;top:0;bottom:0;padding:24px 28px;background:linear-gradient(180deg,#fff,#f6f3ff)}
.ring{position:absolute;left:50%;top:62px;transform:translateX(-50%)}
.mid{position:absolute;left:50%;top:252px;transform:translate(-50%,-50%);text-align:center;display:flex;flex-direction:column}.mid b{font-size:28px;color:var(--ink)}.mid span{font-size:15px;color:var(--mute)}
.rn{position:absolute;display:flex;gap:10px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:8px 14px 8px 8px;font-size:16px;font-weight:600;color:var(--ink);box-shadow:0 8px 20px rgba(109,93,246,.1);white-space:nowrap}
.rn .ic{width:40px;height:40px;border-radius:12px}
.r1{left:50%;top:56px;transform:translateX(-50%)}.r2{right:24px;top:200px}.r3{left:50%;top:338px;transform:translateX(-50%)}.r4{left:24px;top:200px}
.out{position:absolute;left:28px;right:28px;bottom:22px;display:flex;gap:10px;align-items:center;justify-content:center;background:linear-gradient(135deg,#8b5cf6,#6d5df6);color:#fff;border-radius:14px;padding:13px;font-size:18px;font-weight:700}
""",
)

# ---------------------------------------------------------------- 2 worked example: price over rounds
W, H, L, T = 1150, 300, 130, 110
def px(i):
    return L + i * W / 3.3
def py(p):  # p = price as % of list, 88..101
    return T + (101 - p) / 13 * H
pts = [(0, 100), (1, 92), (2, 95)]
bpath = " ".join(("M" if k == 0 else "L") + f"{px(i):.0f} {py(p):.0f}" for k, (i, p) in enumerate(pts))
P(
    "worked-example",
    "A worked example",
    "2,000 units, six SKUs, from the second warehouse",
    "The contractor wants a better price. Where does the next round happen?",
    f"""
<div class="card ch">
  <svg width="1400" height="474" viewBox="0 0 1400 474" class="pl">
    <line x1="{L}" y1="{py(94)}" x2="{L + W}" y2="{py(94)}" stroke="#1b1340" stroke-width="3" stroke-dasharray="9 8"/>
    <rect x="{L}" y="{py(94)}" width="{W}" height="{T + H - py(94)}" fill="#fdecec" opacity=".7"/>
    <text x="{L + 12}" y="{py(94) + 30}" text-anchor="start" class="fl">Margin floor</text>
    <path d="M{px(0)} {py(100)} L{px(1)} {py(100)}" stroke="#9aa3ba" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M{px(1)} {py(100)} C {px(1) + 120} {py(100)}, {px(1) + 150} {py(99) - 60}, {px(1) + 220} {py(99) - 80}" stroke="#9aa3ba" stroke-width="4" fill="none" stroke-dasharray="6 8"/>
    <path d="{bpath} L{px(3)} {py(95)}" stroke="#6d5df6" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="{px(0)}" cy="{py(100)}" r="10" fill="#6d5df6" stroke="#fff" stroke-width="4"/>
    <circle cx="{px(1)}" cy="{py(92)}" r="10" fill="#e5484d" stroke="#fff" stroke-width="4"/>
    <circle cx="{px(2)}" cy="{py(95)}" r="10" fill="#12a27e" stroke="#fff" stroke-width="4"/>
    <circle cx="{px(3)}" cy="{py(95)}" r="12" fill="#6d5df6" stroke="#fff" stroke-width="4"/>
    {"".join(f'<text x="{px(i)}" y="{T + H + 36}" text-anchor="middle">{t}</text>' for i, t in enumerate(["Round 1", "Round 2", "Round 3", "Agreed"]))}
    <text x="{L - 16}" y="{py(100) + 5}" text-anchor="end">Tier price</text>
  </svg>
  <div class="lb" style="left:{px(0) - 10}px;top:{py(100) - 66}px"><b>Quote at tier price</b><span>Both platforms</span></div>
  <div class="lb r" style="left:{px(1) - 90}px;top:{py(92) + 22}px"><b>Buyer asks 8% off</b><span>Below the floor · flagged</span></div>
  <div class="lb g" style="left:{px(2) + 18}px;top:{py(95) + 18}px"><b>Owner approves 5%</b><span>Stays above the floor</span></div>
  <div class="lb p" style="left:{px(3) - 210}px;top:{py(95) - 84}px"><b>Order, stock reserved</b><span>In the second warehouse</span></div>
  <div class="off" style="left:{px(1) + 226}px;top:{py(99) - 128}px">{icon("phone", 18)} Zoho: next round by email or phone</div>
</div>
<div class="key"><span><i class="z"></i>Zoho Commerce, as documented</span><span><i class="b"></i>Buyience</span></div>
""",
    foot="Illustrative example",
    css=SHARED + """
.ch{position:absolute;inset:0 0 46px 0;padding:0}
.pl text{font:600 16px Inter;fill:#6b6890}.pl text.fl{font-weight:800;fill:#1b1340;font-size:14px;letter-spacing:.08em;text-transform:uppercase}
.lb{position:absolute;display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:12px;padding:9px 14px;box-shadow:0 8px 20px rgba(27,19,64,.07);white-space:nowrap}
.lb b{font-size:16px;color:var(--ink)}.lb span{font-size:13px;color:var(--mute)}
.lb.r{border-color:var(--red-line)}.lb.r b{color:var(--red)}.lb.g{border-color:var(--green-line)}.lb.g b{color:var(--green)}
.lb.p{background:var(--p700);border-color:transparent}.lb.p b{color:#fff}.lb.p span{color:#ddd5fc}
.off{position:absolute;display:flex;gap:8px;align-items:center;background:#fff;border:2px dashed #cfd4e2;border-radius:12px;padding:9px 14px;font-size:15px;font-weight:600;color:var(--mute);white-space:nowrap}
.key{position:absolute;left:0;bottom:0;display:flex;gap:28px;font-size:15px;color:var(--mute)}.key span{display:flex;gap:8px;align-items:center}
.key i{width:26px;height:5px;border-radius:3px}.key i.z{background:#9aa3ba}.key i.b{background:#6d5df6}
""",
)

# ---------------------------------------------------------------- 3 pricing bars
mx = 15000
def bh(v):
    return v / mx * 400
P(
    "pricing",
    "Pricing",
    "On price alone, Zoho Commerce is cheaper",
    "Monthly price for the lowest plan with B2B price lists, against Buyience’s founder and standard prices.",
    f"""
<div class="card bars">
  <div class="grid">{"".join(f'<div class="gl" style="bottom:{bh(v) + 60}px"><span>₹{v // 1000}k</span></div>' for v in (0, 5000, 10000, 15000))}</div>
  <div class="cols">
    <div class="col"><div class="stack"><div class="seg q" style="height:110px"><span>+ Zoho Books, priced separately</span></div><div class="seg z" style="height:{bh(3499)}px"><b>₹3,499</b></div></div><div class="cl"><b>Zoho Commerce Premium</b><span>Billed annually · July 2026 guide</span></div></div>
    <div class="col"><div class="stack"><div class="seg f" style="height:{bh(5999)}px"><b>₹5,999</b></div></div><div class="cl"><b>Buyience founder</b><span>First 50 customers</span></div></div>
    <div class="col"><div class="stack"><div class="seg s" style="height:{bh(14999)}px"><b>₹14,999</b></div></div><div class="cl"><b>Buyience standard</b><span>No per-order fee</span></div></div>
  </div>
</div>
<div class="side">
  <div class="nt"><div class="ic g">{icon("percent", 22)}</div><div><div class="h">0% transaction fee</div><div class="m">On all Zoho paid plans, and on Buyience</div></div></div>
  <div class="nt"><div class="ic n">{icon("layers", 22)}</div><div><div class="h">B2B needs Premium or Plus</div><div class="m">Price lists, credit limits and quote requests</div></div></div>
  <div class="nt"><div class="ic a" style="background:#fff4d6;color:var(--amber)">{icon("circle-alert", 22)}</div><div><div class="h">Check Zoho’s current price</div><div class="m">INR amounts weren’t shown on Zoho’s page on 2 Nov 2026</div></div></div>
</div>
""",
    foot="Zoho Premium price from an Indian pricing guide dated July 2026. Excludes taxes.",
    css=SHARED + """
.bars{position:absolute;left:0;top:0;bottom:0;width:900px;padding:20px 30px}
.grid{position:absolute;inset:0}.gl{position:absolute;left:90px;right:30px;border-top:2px solid #ece9f8}.gl span{position:absolute;left:-60px;top:-11px;font-size:14px;color:var(--faint);font-weight:600}
.cols{position:absolute;left:120px;right:40px;bottom:0;top:20px;display:grid;grid-template-columns:repeat(3,1fr);gap:40px}
.col{display:flex;flex-direction:column;justify-content:flex-end}
.stack{display:flex;flex-direction:column}
.seg{border-radius:14px 14px 0 0;display:flex;align-items:flex-start;justify-content:center;padding-top:12px}.seg b{font-size:24px;color:#fff}
.seg.z{background:linear-gradient(180deg,#8a93ab,#5d6682)}
.seg.q{border:3px dashed #b9bfd0;border-bottom:0;background:repeating-linear-gradient(135deg,#f3f4f8 0 10px,#fff 10px 20px);align-items:center;padding:0 14px;text-align:center}.seg.q span{font-size:14px;font-weight:700;color:#4b5470}
.seg.q+.seg.z{border-radius:0}
.seg.f{background:linear-gradient(180deg,#d77ff0,#c847e9)}.seg.s{background:linear-gradient(180deg,#8b5cf6,#6d5df6)}
.cl{height:60px;padding-top:10px;text-align:center;display:flex;flex-direction:column;border-top:2px solid var(--ink)}.cl b{font-size:16px;color:var(--ink)}.cl span{font-size:13px;color:var(--mute)}
.side{position:absolute;left:930px;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:space-between}
.nt{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px}
.nt .h{font-size:19px}.nt .m{font-size:15px;margin-top:3px;line-height:1.35}
""",
)

# ---------------------------------------------------------------- 4 accounting switchboard
P(
    "accounting-connections",
    "Accounting, GST and your stack",
    "Which books are you already in?",
    "This is the biggest structural difference, and for many Indian businesses it favours Zoho.",
    f"""
<svg class="wires" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M430 82 L 994 82" stroke="#12a27e" stroke-width="6" fill="none"/>
  <path d="M430 452 L 994 452" stroke="#c27803" stroke-width="5" fill="none" stroke-dasharray="14 10"/>
  <path d="M430 440 L 994 98" stroke="#e5484d" stroke-width="3" fill="none" stroke-dasharray="4 9" opacity=".8"/>
</svg>
<div class="src s1"><div class="ic n">{icon("store", 24)}</div><div><div class="h">Zoho Commerce</div><div class="m">Orders, items, customers</div></div><span class="plug"></span></div>
<div class="src s2"><div class="ic s">{icon("arrow-down-right", 24)}</div><div><div class="h">Buyience</div><div class="m">Confirmed orders from quotes</div></div><span class="plug p"></span></div>
<div class="dst d1"><span class="sock"></span><div class="ic n">{icon("book-open", 24)}</div><div><div class="h">Zoho Books</div><div class="m">GST invoicing and filing</div></div></div>
<div class="dst d2"><span class="sock"></span><div class="ic n">{icon("book-open-text", 24)}</div><div><div class="h">Tally or Busy</div><div class="m">Where many distributors keep books</div></div></div>
<div class="lab l1"><span class="chip g">{icon("refresh-cw", 16)} Native, two-way sync</span></div>
<div class="lab l2"><span class="chip r">{icon("x", 16)} No Zoho Books integration</span></div>
<div class="lab l3"><span class="chip a">{icon("hourglass", 16)} Tally sync in development, not live</span></div>
""",
    foot="From Zoho’s documentation and Buyience’s roadmap",
    css=SHARED + """
.wires{position:absolute;inset:0}
.src,.dst{position:absolute;width:430px;display:flex;gap:16px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px;box-shadow:0 8px 22px rgba(27,19,64,.06)}
.src .h,.dst .h{font-size:22px}.src .m,.dst .m{font-size:15px;margin-top:2px}
.s1{left:0;top:30px}.s2{left:0;top:400px;border-color:var(--p300)}.d1{right:0;top:30px}.d2{right:0;top:400px}
.plug,.sock{position:absolute;top:50%;width:18px;height:18px;border-radius:50%;transform:translateY(-50%);background:#fff;border:4px solid #4b5470}
.plug{right:-11px}.plug.p{border-color:var(--p700)}.sock{left:-11px}
.lab{position:absolute;left:712px;transform:translate(-50%,-50%)}.lab .chip{font-size:16px;box-shadow:0 0 0 6px var(--bg);white-space:nowrap}
.l1{top:82px}.l2{top:270px}.l3{top:452px}
""",
)

# ---------------------------------------------------------------- 5 when to choose: balance scale
zl = [
    ("book-open", "Accounts already in Zoho Books"),
    ("shopping-cart", "Catalogue orders at agreed prices"),
    ("store", "B2C and B2B stores, separate domains"),
    ("wallet", "Budget is the deciding factor"),
    ("plug", "Automated accounting today, not Tally"),
]
bl = [
    ("file-text", "Revenue starts as a negotiated quote"),
    ("shield-check", "Discount approvals and a margin floor"),
    ("warehouse", "Stock held at order, across warehouses"),
    ("tags", "Customer pricing across many accounts"),
    ("book-open-text", "Books in Tally or Busy (sync not live yet)"),
]
P(
    "when-to-choose",
    "Which one fits",
    "Weigh it against how you actually sell",
    "If most orders are catalogue reorders, Zoho is likely enough. If most start as a quote, the extra structure matters.",
    f"""
<svg class="scale" width="1424" height="160" viewBox="0 0 1424 160">
  <line x1="350" y1="50" x2="1074" y2="50" stroke="#1b1340" stroke-width="6" stroke-linecap="round"/>
  <path d="M712 50 L 670 130 L 754 130 Z" fill="#1b1340"/>
  <circle cx="712" cy="50" r="12" fill="#fff" stroke="#1b1340" stroke-width="5"/>
  <line x1="350" y1="50" x2="350" y2="120" stroke="#9aa3ba" stroke-width="3"/>
  <line x1="1074" y1="50" x2="1074" y2="120" stroke="#a07cf5" stroke-width="3"/>
</svg>
<div class="pan pl"><div class="ph"><div class="ic n">{icon("circle-dot", 22)}</div><div class="h">Zoho Commerce</div></div><ul>{"".join(f"<li>{icon(i, 17)}<span>{t}</span></li>" for i, t in zl)}</ul></div>
<div class="pan pr"><div class="ph"><div class="ic s">{icon("arrow-down-right", 22)}</div><div class="h">Buyience</div></div><ul>{"".join(f"<li>{icon(i, 17)}<span>{t}</span></li>" for i, t in bl)}</ul></div>
""",
    foot="From the comparison in this guide",
    css=SHARED + """
.scale{position:absolute;left:0;top:-20px}
.pan{position:absolute;top:100px;bottom:0;width:640px;border-radius:22px;padding:20px 24px;background:#fff;border:1px solid var(--line);box-shadow:0 10px 26px rgba(27,19,64,.06)}
.pl{left:30px}.pr{right:30px;border:2px solid var(--p300);background:linear-gradient(180deg,#fff,#f6f3ff)}
.ph{display:flex;gap:12px;align-items:center;margin-bottom:12px}.ph .h{font-size:22px}
ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
li{display:flex;gap:12px;align-items:center;font-size:17px;color:var(--body);border:1px solid var(--line);border-radius:12px;padding:13px 14px;background:#fff}
.pl li svg{color:#4b5470}.pr li svg{color:var(--p700)}
""",
)

# ---------------------------------------------------------------- 6 demo: annotated quote
P(
    "demo-questions",
    "Questions to ask in a demo",
    "Pin five questions to one real quote",
    "Take last month’s quote and ask the vendor to run each part of it live.",
    f"""
<div class="card doc">
  <div class="dh"><div><div class="k">QUOTE</div><div class="h mono">Q-2207 · Contractor</div></div><span class="chip p">{icon("history", 15)} v3</span></div>
  <div class="tr th"><span>Item</span><span>Qty</span><span>Unit</span><span>Stock</span></div>
  <div class="tr"><span>Hex bolt M10 · zinc</span><span class="mono">500</span><span class="mono">agreed</span><span class="ok">{icon("lock", 14)} held</span></div>
  <div class="tr"><span>Washer M10 · zinc</span><span class="mono">500</span><span class="mono">agreed</span><span class="ok">{icon("lock", 14)} held</span></div>
  <div class="tr"><span>Nyloc nut M10</span><span class="mono">300</span><span class="mono">agreed</span><span class="ok">{icon("lock", 14)} held</span></div>
  <div class="tr"><span>Threaded rod M10</span><span class="mono">300</span><span class="mono">agreed</span><span class="ok">{icon("lock", 14)} held</span></div>
  <div class="tr"><span>Anchor bolt M10</span><span class="mono">200</span><span class="mono">agreed</span><span class="ok">{icon("lock", 14)} held</span></div>
  <div class="tr"><span>Flat washer M12</span><span class="mono">200</span><span class="mono">agreed</span><span class="ok">{icon("lock", 14)} held</span></div>
  <div class="disc"><span>Discount requested</span><b class="mono">−8%</b></div>
  <div class="foot2"><span>{icon("book-open", 16)} Sent to accounting</span><span class="mono">—</span></div>
  <span class="pin" style="left:374px;top:88px">1</span>
  <span class="pin" style="left:520px;top:412px">2</span>
  <span class="pin" style="left:520px;top:26px">3</span>
  <span class="pin" style="left:520px;top:150px">4</span>
  <span class="pin" style="left:520px;top:466px">5</span>
</div>
<div class="qs">
  <div class="q"><span class="pin s">1</span><span>Show this customer’s price for this quantity, from their agreement.</span></div>
  <div class="q"><span class="pin s">2</span><span>The buyer asks for 8% off. Who approves it, and what stops it going below cost?</span></div>
  <div class="q"><span class="pin s">3</span><span>Show the history of offers on this quote.</span></div>
  <div class="q"><span class="pin s">4</span><span>Show the stock being held for this order across our locations.</span></div>
  <div class="q"><span class="pin s">5</span><span>Show what reaches our accounting software, and what happens if it fails.</span></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.doc{position:absolute;left:0;top:0;bottom:0;width:560px;padding:24px 26px;transform:rotate(-1.5deg)}
.dh{display:flex;justify-content:space-between;align-items:flex-start;padding-bottom:14px;border-bottom:1px solid var(--line)}.dh .k{font-size:12px;font-weight:700;letter-spacing:.14em;color:var(--mute)}.dh .h{font-size:18px;margin-top:4px}
.tr{display:grid;grid-template-columns:1.8fr .6fr .8fr .8fr;gap:8px;padding:9px 0;border-bottom:1px solid var(--line);font-size:15px;color:var(--ink)}
.th{font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--faint)}
.ok{display:flex;gap:5px;align-items:center;color:var(--green);font-weight:600}
.disc{margin-top:14px;display:flex;justify-content:space-between;align-items:center;background:var(--red-bg);border:1px solid var(--red-line);border-radius:12px;padding:12px 14px;font-size:16px;font-weight:600;color:var(--red)}.disc b{font-size:20px}
.foot2{margin-top:12px;display:flex;justify-content:space-between;align-items:center;border:2px dashed #cfd4e2;border-radius:12px;padding:11px 14px;font-size:15px;color:var(--mute)}.foot2 span:first-child{display:flex;gap:8px;align-items:center}
.pin{position:absolute;width:32px;height:32px;border-radius:50%;background:#c847e9;color:#fff;font-weight:800;font-size:15px;display:inline-flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px #fff;flex:none}
.pin.s{position:static;box-shadow:none}
.qs{position:absolute;left:610px;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:space-between}
.q{display:flex;gap:16px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 20px;font-size:18px;color:var(--ink);font-weight:500;line-height:1.3}
""",
)
print("built", D)
