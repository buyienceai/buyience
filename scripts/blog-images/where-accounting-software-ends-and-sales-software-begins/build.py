import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# Accounting software (Tally, Busy) is drawn in neutral slate with no branding; sales software in purple.
SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.r{background:var(--red-bg);color:var(--red)}.ic.n{background:#eef0f5;color:#4b5470}.ic.s{background:var(--p700);color:#fff}
.ic.sn{background:#4b5470;color:#fff}
.tag{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.tag.n{color:#4b5470}.tag.p{color:var(--p700)}.tag.r{color:var(--red)}.tag.g{color:var(--green)}
.chip.a{background:#fff4d6;color:var(--amber);border:1px solid #f3dc9b}
.chip.s{background:#eef0f5;color:#4b5470;border:1px solid #dde1ea}
.pin{width:32px;height:32px;border-radius:50%;background:#c847e9;color:#fff;font-weight:800;font-size:15px;display:inline-flex;align-items:center;justify-content:center;flex:none}
"""

# ---------------------------------------------------------------- 0 hero: before and after the invoice
stations = [
    ("tag", "Price"),
    ("file-text", "Quote"),
    ("messages-square", "Negotiate"),
    ("shield-check", "Approve"),
    ("package-check", "Hold stock"),
    ("store", "Buyer orders"),
]
P(
    "before-and-after-the-invoice",
    "Accounting software vs sales software",
    "Sales software wins the deal. Accounting records it.",
    "The work before the invoice is sales. Everything after it belongs in your books.",
    f"""
<div class="card sales">
  <div class="tag p">{icon("arrow-down-right", 18)} Before the invoice · sales software</div>
  <div class="track">
    <div class="line"></div>
    {"".join(f'<div class="st"><div class="dot">{icon(i, 26)}</div><span>{t}</span></div>' for i, t in stations)}
  </div>
  <div class="chat">
    <div class="b by">{icon("user-round", 16)} Can you do 8% off?</div>
    <div class="b you">{icon("user-check", 16)} Owner approved 5% · above margin floor</div>
    <div class="b by ok">{icon("check", 16)} Accepted. Please confirm.</div>
  </div>
</div>
<div class="gate">
  <div class="gl"></div>
  <div class="gp">{icon("circle-check-big", 20)}<span>Order<br>confirmed</span></div>
  <div class="ga">{icon("arrow-right", 30)}</div>
</div>
<div class="card books">
  <div class="tag n">{icon("book-open", 18)} After the invoice · Tally or Busy</div>
  <div class="ledger">
    <div class="lh"><span class="k">SALES VOUCHER</span><span class="mono m">INV-0418</span></div>
    {"".join(f'<div class="lr"><span>{icon(i, 17)} {t}</span><b>{icon("check", 16)}</b></div>' for i, t in [("receipt-text", "Invoice"), ("landmark", "GST and e-invoice"), ("book-open-text", "Customer ledger"), ("boxes", "Stock out"), ("wallet", "Receivable")])}
    <div class="stamp">Recorded</div>
  </div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.sales{position:absolute;left:0;top:0;bottom:0;width:860px;padding:24px 28px;background:linear-gradient(180deg,#fff,#f6f3ff);border:2px solid var(--p200)}
.track{position:relative;margin-top:34px;display:flex;justify-content:space-between;padding:0 6px}
.line{position:absolute;left:46px;right:46px;top:34px;border-top:4px dashed var(--p300)}
.st{position:relative;display:flex;flex-direction:column;align-items:center;gap:10px;width:110px}
.st .dot{width:72px;height:72px;border-radius:50%;background:var(--p700);color:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 7px #f3f0ff,0 10px 22px rgba(109,93,246,.25)}
.st span{font-size:17px;font-weight:700;color:var(--ink);white-space:nowrap}
.chat{position:absolute;left:28px;right:28px;top:200px;bottom:26px;display:flex;flex-direction:column;justify-content:space-between;border-top:1px solid var(--p200);padding-top:22px}
.b{width:fit-content;display:flex;gap:10px;align-items:center;border-radius:16px;padding:13px 18px;font-size:19px;font-weight:600}
.b.by{background:#fff;color:var(--ink);border:1px solid var(--line);box-shadow:0 4px 12px rgba(27,19,64,.05)}
.b.you{align-self:flex-end;background:var(--p700);color:#fff}
.b.ok{border-color:var(--green-line);color:var(--green)}
.gate{position:absolute;left:860px;width:130px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}
.gl{position:absolute;left:50%;top:0;bottom:0;border-left:3px dashed #1b1340;opacity:.25}
.gp{position:relative;display:flex;flex-direction:column;align-items:center;gap:6px;background:var(--ink);color:#fff;border-radius:16px;padding:14px 12px;font-size:15px;font-weight:700;text-align:center;line-height:1.2;box-shadow:0 0 0 8px var(--bg)}
.ga{position:relative;color:var(--ink);background:var(--bg);padding:4px}
.books{position:absolute;right:0;top:0;bottom:0;width:434px;padding:24px 26px;background:linear-gradient(180deg,#fff,#f6f7fa)}
.ledger{position:relative;margin-top:20px;border:1px solid #dde1ea;border-radius:16px;background:#fff;padding:16px 18px;box-shadow:0 10px 24px rgba(27,19,64,.06)}
.lh{display:flex;justify-content:space-between;align-items:center;padding-bottom:10px;border-bottom:2px solid #1b1340}
.lh .k{font-size:13px;font-weight:800;letter-spacing:.14em;color:#4b5470}.lh .m{font-size:14px}
.lr{display:flex;justify-content:space-between;align-items:center;padding:19px 0;border-bottom:1px solid #eceef4;font-size:17px;color:var(--ink);font-weight:500}
.lr span{display:flex;gap:10px;align-items:center}.lr span svg{color:#4b5470}
.lr b{width:26px;height:26px;border-radius:50%;background:var(--green-bg);color:var(--green);display:flex;align-items:center;justify-content:center}
.lr:last-of-type{border-bottom:0}
.stamp{position:absolute;right:20px;bottom:-24px;transform:rotate(-8deg);border:3px solid var(--green);color:var(--green);background:#fff;border-radius:10px;padding:4px 14px;font-size:18px;font-weight:800;letter-spacing:.12em;text-transform:uppercase}
""",
)

# ---------------------------------------------------------------- 1 "we already quote in Tally"
P(
    "price-decided-elsewhere",
    "“We already use Tally for quotes”",
    "The price is decided somewhere else, then typed in",
    "What “we quote in Tally” usually means: the accounting software records a price someone already chose.",
    f"""
<div class="src s1">
  <div class="tag n">{icon("message-circle", 16)} WhatsApp thread</div>
  <div class="wa">
    <div class="w l">Same rate as last time for 500 pcs?</div>
    <div class="w r">Yes, ₹42 a piece</div>
  </div>
</div>
<div class="src s2">
  <div class="tag n">{icon("sheet", 16)} Rep’s Excel sheet</div>
  <div class="xl">
    <div class="xr xh"><span>Customer</span><span>Item</span><span>Rate</span></div>
    <div class="xr"><span>Contractor A</span><span>M10 bolt</span><span>0.40</span></div>
    <div class="xr hi"><span>Contractor B</span><span>M10 bolt</span><span>0.42</span></div>
    <div class="xr"><span>Reseller C</span><span>M10 bolt</span><span>0.38</span></div>
  </div>
</div>
<div class="src s3">
  <div class="tag n">{icon("brain", 16)} A rep’s memory</div>
  <div class="think">{icon("user-round", 40)}<div class="tb">“I think we agreed 0.42 last year…”</div></div>
</div>
<svg class="wires" width="1424" height="520" viewBox="0 0 1424 520">
  <defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#9aa3ba"/></marker></defs>
  <path d="M470 80 C 640 80, 660 250, 860 255" stroke="#9aa3ba" stroke-width="3" fill="none" stroke-dasharray="8 7" marker-end="url(#ah)"/>
  <path d="M470 260 L 860 260" stroke="#9aa3ba" stroke-width="3" fill="none" stroke-dasharray="8 7" marker-end="url(#ah)"/>
  <path d="M470 440 C 640 440, 660 270, 860 265" stroke="#9aa3ba" stroke-width="3" fill="none" stroke-dasharray="8 7" marker-end="url(#ah)"/>
</svg>
<div class="retype"><span class="chip a">{icon("keyboard", 16)} Typed in again</span></div>
<div class="card acc">
  <div class="ah"><div class="ic sn">{icon("book-open", 24)}</div><div><div class="h">Accounting software</div><div class="m">Sales order · proforma invoice</div></div></div>
  <div class="form">
    <div class="fr"><span>Party</span><b>Contractor B</b></div>
    <div class="fr"><span>Item</span><b>M10 hex bolt × 500</b></div>
    <div class="fr typed"><span>Rate</span><b class="mono">0.42<i></i></b></div>
    <div class="fr"><span>Checked against agreement</span><b class="dash">—</b></div>
    <div class="fr"><span>Discount approved by</span><b class="dash">—</b></div>
  </div>
  <div class="out"><span class="chip s">{icon("file-text", 15)} Proforma.pdf</span><span class="arrow">{icon("send", 16)} emailed to buyer</span></div>
  <div class="note">{icon("info", 16)} Records the price. Doesn’t decide it.</div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.src{position:absolute;left:0;width:470px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px;box-shadow:0 6px 18px rgba(27,19,64,.05)}
.s1{top:0;height:150px}.s2{top:166px;height:190px}.s3{top:372px;height:148px}
.wa{margin-top:12px;display:flex;flex-direction:column;gap:8px}
.w{width:fit-content;max-width:330px;border-radius:12px;padding:8px 12px;font-size:16px;color:var(--ink)}
.w.l{background:#f1f2f6}.w.r{align-self:flex-end;background:#dcf5e7;font-weight:600}
.xl{margin-top:10px;border:1px solid #dde1ea;border-radius:8px;overflow:hidden}
.xr{display:grid;grid-template-columns:1.4fr 1.1fr .6fr;font-size:14px;color:var(--ink)}
.xr span{padding:5px 10px;border-right:1px solid #e5e8ef;border-bottom:1px solid #e5e8ef}
.xr span:last-child{border-right:0;text-align:right;font-family:var(--mono)}
.xh{background:#f1f2f6;font-weight:700;color:#4b5470;font-size:13px}
.xr.hi span{background:#fff4d6;font-weight:700}
.think{margin-top:14px;display:flex;gap:16px;align-items:center;color:#4b5470}
.think svg{background:#eef0f5;border-radius:50%;padding:10px;width:64px;height:64px;flex:none}
.tb{position:relative;background:#f1f2f6;border-radius:18px;padding:12px 16px;font-size:17px;font-style:italic;color:var(--ink)}
.wires{position:absolute;left:0;top:0}
.retype{position:absolute;left:672px;top:260px;transform:translate(-50%,-50%)}.retype .chip{font-size:16px;box-shadow:0 0 0 6px var(--bg);white-space:nowrap}
.acc{position:absolute;right:0;top:0;bottom:0;width:540px;padding:24px 26px;background:linear-gradient(180deg,#fff,#f6f7fa)}
.ah{display:flex;gap:14px;align-items:center}.ah .h{font-size:22px}.ah .m{font-size:15px}
.form{margin-top:20px;border:1px solid #dde1ea;border-radius:14px;overflow:hidden}
.fr{display:flex;justify-content:space-between;align-items:center;padding:13px 16px;border-bottom:1px solid #eceef4;font-size:17px}
.fr:last-child{border-bottom:0}.fr span{color:var(--mute)}.fr b{color:var(--ink)}
.fr .dash{color:var(--faint)}.fr.typed{background:#fffbea}.fr.typed b{font-size:20px;display:flex;align-items:center}
.fr.typed i{display:inline-block;width:2px;height:22px;background:var(--ink);margin-left:3px}
.out{margin-top:18px;display:flex;gap:12px;align-items:center}.out .arrow{display:flex;gap:6px;align-items:center;font-size:15px;color:var(--mute)}
.note{position:absolute;left:26px;right:26px;bottom:22px;display:flex;gap:10px;align-items:center;background:#eef0f5;border-radius:12px;padding:12px 14px;font-size:17px;font-weight:600;color:#4b5470}
""",
)

# ---------------------------------------------------------------- 2 built around the voucher
P(
    "built-around-the-voucher",
    "What Tally and Busy are built to do",
    "Built around the voucher: a correct record of a sale",
    "Quotes and orders can sit in the software, but nothing reaches the books until a sales voucher exists.",
    f"""
<div class="pre">
  <div class="tag n">{icon("files", 16)} Can be held</div>
  <div class="slip sl1">{icon("file-text", 20)} Quotation</div>
  <div class="slip sl2">{icon("clipboard-list", 20)} Sales order</div>
  <div class="slip sl3">{icon("truck", 20)} Delivery note</div>
  <div class="nb">{icon("ban", 15)} No effect on accounts or stock yet</div>
</div>
<svg class="w" width="1424" height="520" viewBox="0 0 1424 520">
  <defs><marker id="a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#4b5470"/></marker></defs>
  <path d="M370 250 L 470 250" stroke="#4b5470" stroke-width="4" fill="none" marker-end="url(#a2)"/>
  <path d="M950 250 C 990 250, 990 70, 1040 70" stroke="#12a27e" stroke-width="3" fill="none"/>
  <path d="M950 250 C 990 250, 990 190, 1040 190" stroke="#12a27e" stroke-width="3" fill="none"/>
  <path d="M950 250 C 990 250, 990 310, 1040 310" stroke="#12a27e" stroke-width="3" fill="none"/>
  <path d="M950 250 C 990 250, 990 430, 1040 430" stroke="#12a27e" stroke-width="3" fill="none"/>
</svg>
<div class="card vch">
  <div class="vh"><div><div class="k">SALES VOUCHER</div><div class="h mono">No. 2026-0418</div></div><span class="chip g">{icon("shield-check", 15)} Compliant</span></div>
  <div class="vr"><span>Party ledger</span><b>Contractor B</b></div>
  <div class="vr"><span>M10 hex bolt × 500</span><b class="mono">21,000.00</b></div>
  <div class="vr"><span>Place of supply</span><b>Maharashtra</b></div>
  <div class="vr"><span>CGST 9%</span><b class="mono">1,890.00</b></div>
  <div class="vr"><span>SGST 9%</span><b class="mono">1,890.00</b></div>
  <div class="vr tot"><span>Total</span><b class="mono">24,780.00</b></div>
  <div class="sig"><span class="sl"></span><span>Authorised signatory</span></div>
</div>
<div class="post">
  {"".join(f'<div class="po"><div class="ic g">{icon(i, 22)}</div><span>{t}</span></div>' for i, t in [("book-open-text", "Ledger posted"), ("landmark", "GST recorded"), ("boxes", "Stock moved"), ("wallet", "Receivable raised")])}
</div>
""",
    foot="Based on TallyPrime and BUSY documentation · figures illustrative",
    css=SHARED + """
.pre{position:absolute;left:0;top:0;bottom:0;width:370px;border:2px dashed #cfd4e2;border-radius:20px;padding:20px 22px;background:#fbfbfd}
.slip{position:absolute;left:22px;right:22px;display:flex;gap:12px;align-items:center;background:#fff;border:1px solid #dde1ea;border-radius:14px;padding:16px 18px;font-size:19px;font-weight:600;color:var(--ink);box-shadow:0 6px 14px rgba(27,19,64,.05)}
.slip svg{color:#4b5470}
.sl1{top:72px;transform:rotate(-2deg)}.sl2{top:186px;transform:rotate(1.5deg)}.sl3{top:300px;transform:rotate(-1deg)}
.nb{position:absolute;left:22px;right:22px;bottom:22px;display:flex;gap:8px;align-items:center;justify-content:center;background:#eef0f5;color:#4b5470;border-radius:12px;padding:12px;font-size:16px;font-weight:600}
.w{position:absolute;left:0;top:0}
.vch{position:absolute;left:480px;top:0;bottom:0;width:470px;padding:22px 24px;border:2px solid #1b1340;box-shadow:0 16px 36px rgba(27,19,64,.12)}
.vh{display:flex;justify-content:space-between;align-items:flex-start;padding-bottom:14px;border-bottom:2px solid #1b1340}
.vh .k{font-size:13px;font-weight:800;letter-spacing:.14em;color:#4b5470}.vh .h{font-size:20px;margin-top:4px}
.vr{display:flex;justify-content:space-between;align-items:center;padding:13px 0;border-bottom:1px solid #eceef4;font-size:17px}
.vr span{color:var(--mute)}.vr b{color:var(--ink);font-size:18px}
.vr.tot{border-bottom:0;border-top:2px solid #1b1340;margin-top:6px}.vr.tot span{color:var(--ink);font-weight:800}.vr.tot b{font-size:22px}
.sig{margin-top:18px;display:flex;flex-direction:column;align-items:flex-end;gap:6px;font-size:13px;color:var(--mute)}.sig .sl{width:180px;border-top:1px dashed #9aa3ba}
.post{position:absolute;left:1040px;right:0;top:0;bottom:0;display:flex;flex-direction:column;justify-content:space-between;padding:32px 0}
.po{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--green-line);border-radius:16px;padding:12px 16px;font-size:18px;font-weight:700;color:var(--ink);transform:translateY(-50%)}
.po:first-child{margin-top:38px}.po:last-child{margin-bottom:-38px}
""",
)

# ---------------------------------------------------------------- 3 six jobs before the invoice
P(
    "sales-work-before-the-invoice",
    "Where the sales work actually happens",
    "Six jobs happen before an invoice exists",
    "None of them is what accounting software is designed for.",
    f"""
<div class="grid">
  <div class="card j">
    <div class="jh"><span class="pin">1</span><b>Deciding the price</b></div>
    <div class="tiers">
      <div class="tr"><span>Contractor tier</span><b class="mono">₹40</b></div>
      <div class="tr on"><span>Contract price</span><b class="mono">₹36</b></div>
      <div class="tr"><span>500+ break</span><b class="mono">₹38</b></div>
    </div>
    <div class="cap">This customer, this quantity, today</div>
  </div>
  <div class="card j">
    <div class="jh"><span class="pin">2</span><b>Getting the quote out</b></div>
    <div class="race">
      <div class="rr"><span>Supplier A</span><div class="bw"><i style="width:34%"></i><em class="g" style="left:calc(34% + 8px)">{icon("trophy", 13)} first, won</em></div></div>
      <div class="rr"><span>Supplier B</span><div class="bw"><i style="width:58%"></i></div></div>
      <div class="rr you"><span>You</span><div class="bw"><i style="width:84%"></i><em class="r" style="left:calc(84% + 8px)">late</em></div></div>
    </div>
    <div class="cap">A slow answer loses before prices are compared</div>
  </div>
  <div class="card j">
    <div class="jh"><span class="pin">3</span><b>Protecting margin</b></div>
    <div class="neg">
      <div class="nb">{icon("user-round", 15)} 8% off?</div>
      <div class="bar"><div class="fill"></div><div class="fl"></div><span class="flt">floor</span></div>
    </div>
    <div class="cap">Who approves it, and how low can it go?</div>
  </div>
  <div class="card j">
    <div class="jh"><span class="pin">4</span><b>Committing stock</b></div>
    <div class="stk">
      <div class="bx">{icon("package", 30)}{icon("package", 30)}{icon("package", 30)}</div>
      <div class="cl"><span class="chip g">{icon("lock", 14)} 500 held · Fri</span><span class="chip r">{icon("x", 14)} promised twice</span></div>
    </div>
    <div class="cap">Hold it the moment you promise it</div>
  </div>
  <div class="card j">
    <div class="jh"><span class="pin">5</span><b>Letting buyers order</b></div>
    <div class="portal">
      <div class="pb"><i></i><i></i><i></i><span>portal · your account</span></div>
      <div class="pr"><span>M10 hex bolt</span><b class="mono">₹36</b><em>{icon("rotate-ccw", 13)} Reorder</em></div>
    </div>
    <div class="cap">Their prices and stock, without a phone call</div>
  </div>
  <div class="card j">
    <div class="jh"><span class="pin">6</span><b>Following up</b></div>
    <div class="pipe">
      <div class="pq"><span class="mono">Q-1042</span><span class="chip a">{icon("clock", 13)} expires in 2 days</span></div>
      <div class="pq"><span class="mono">Q-1039</span><span class="chip s">{icon("moon", 13)} quiet 9 days</span></div>
    </div>
    <div class="cap">A pipeline, not a ledger</div>
  </div>
</div>
<div class="end">
  <div class="el"></div>
  <div class="eg">{icon("receipt-text", 26)}<span>Invoice</span><small>then the books</small></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.grid{position:absolute;left:0;top:0;bottom:0;right:190px;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:18px}
.j{padding:18px 20px;display:flex;flex-direction:column;gap:16px}
.cap{margin-top:auto;padding-top:12px;border-top:1px solid var(--line);font-size:15px;color:var(--mute)}
.jh{display:flex;gap:12px;align-items:center}.jh b{font-size:18px;color:var(--ink);line-height:1.2}
.tiers{display:flex;flex-direction:column;gap:6px}
.tr{display:flex;justify-content:space-between;border:1px solid var(--line);border-radius:10px;padding:6px 12px;font-size:15px;color:var(--body)}
.tr.on{border:2px solid var(--p700);background:var(--p50);color:var(--ink);font-weight:700}.tr b{color:var(--ink)}
.race{display:flex;flex-direction:column;gap:14px;margin-top:6px}
.rr{display:grid;grid-template-columns:92px 1fr;align-items:center;gap:10px;font-size:15px;color:var(--mute)}
.bw{position:relative;height:18px}
.rr i{display:block;height:18px;border-radius:9px;background:#dde1ea}
.rr.you span{color:var(--ink);font-weight:700}.rr.you i{background:var(--p400)}
.rr em{position:absolute;top:50%;transform:translateY(-50%);font-style:normal;font-size:12px;font-weight:700;border-radius:999px;padding:2px 8px;display:flex;gap:4px;align-items:center;white-space:nowrap}
.rr em.g{background:var(--green-bg);color:var(--green)}
.rr em.r{background:var(--red-bg);color:var(--red)}
.neg{display:flex;flex-direction:column;gap:14px}
.nb{width:fit-content;display:flex;gap:8px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:12px;padding:8px 12px;font-size:16px;font-weight:600;color:var(--ink)}
.bar{position:relative;height:26px;border-radius:13px;background:#eceaf8}
.fill{position:absolute;left:0;top:0;bottom:0;width:72%;border-radius:13px;background:linear-gradient(90deg,#c9b8fa,#6d5df6)}
.fl{position:absolute;left:58%;top:-8px;bottom:-8px;border-left:3px dashed var(--red)}
.flt{position:absolute;left:58%;top:32px;transform:translateX(-50%);font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--red)}
.stk{display:flex;flex-direction:column;gap:12px}
.bx{display:flex;gap:6px;color:var(--amber)}.bx svg{background:var(--amber-bg);border-radius:10px;padding:8px;width:48px;height:48px}
.cl{display:flex;gap:8px;flex-wrap:wrap}.cl .chip{font-size:14px;padding:5px 10px}
.portal{border:1px solid var(--line);border-radius:12px;overflow:hidden}
.pb{display:flex;gap:5px;align-items:center;background:#f3f1fd;padding:7px 10px;font-size:12px;color:var(--mute)}
.pb i{width:8px;height:8px;border-radius:50%;background:var(--p300)}.pb span{margin-left:6px}
.pr{display:flex;align-items:center;gap:10px;padding:10px 12px;font-size:15px;color:var(--ink)}
.pr b{margin-left:auto}.pr em{font-style:normal;display:flex;gap:4px;align-items:center;background:var(--p700);color:#fff;border-radius:8px;padding:5px 9px;font-size:13px;font-weight:700}
.pipe{display:flex;flex-direction:column;gap:8px}
.pq{display:flex;justify-content:space-between;align-items:center;border:1px solid var(--line);border-radius:10px;padding:7px 10px;font-size:15px;color:var(--ink)}
.pq .chip{font-size:13px;padding:4px 9px}
.end{position:absolute;right:0;top:0;bottom:0;width:170px;display:flex;align-items:center;justify-content:center}
.el{position:absolute;left:0;top:0;bottom:0;border-left:3px dashed #1b1340;opacity:.25}
.eg{position:relative;display:flex;flex-direction:column;align-items:center;gap:8px;background:#fff;border:2px solid #4b5470;color:#4b5470;border-radius:18px;padding:20px 18px;text-align:center}
.eg span{font-size:20px;font-weight:800;color:var(--ink)}.eg small{font-size:14px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 4 who owns what
sales_owns = [
    ("tags", "Price agreements and tiers"),
    ("file-text", "Quotes, revisions, offer history"),
    ("shield-check", "Discount approvals, margin floors"),
    ("package-check", "Stock promised to an order*"),
    ("store", "Buyer self-service ordering"),
]
acc_owns = [
    ("receipt-text", "Invoice, GST, e-invoicing"),
    ("book-open-text", "Ledgers and receivables"),
    ("hand-coins", "Collections"),
]
P(
    "who-owns-what",
    "Which system should own this?",
    "Every piece of data gets exactly one owner",
    "Sales owns it until the order is confirmed. Accounting owns it from the invoice on.",
    f"""
<div class="bin bs">
  <div class="bh"><div class="ic s">{icon("arrow-down-right", 22)}</div><div class="h">Sales software owns</div></div>
  <div class="tok">{"".join(f'<div class="t">{icon(i, 18)}<span>{t}</span></div>' for i, t in sales_owns)}</div>
  <div class="fn">* shared with inventory</div>
</div>
<div class="mid">
  <div class="mq">{icon("file-text", 18)} Quote</div>
  <div class="mv"></div>
  <div class="mg">{icon("circle-check-big", 18)} Order confirmed</div>
  <div class="mv g"></div>
  <div class="mi">{icon("receipt-text", 18)} Invoice</div>
  <div class="bridge">
    <div class="br">{icon("calendar-clock", 20)}<b>Payment terms</b></div>
    <div class="bl"><span class="p">Agreed in sales</span>{icon("arrow-right", 15)}<span class="n">tracked in accounting</span></div>
  </div>
</div>
<div class="bin ba">
  <div class="bh"><div class="ic sn">{icon("book-open", 22)}</div><div class="h">Accounting owns</div></div>
  <div class="tok">{"".join(f'<div class="t">{icon(i, 18)}<span>{t}</span></div>' for i, t in acc_owns)}</div>
  <div class="dup">
    <div class="tag r">{icon("triangle-alert", 15)} Two owners = errors</div>
    <div class="dp"><span class="chip s">{icon("book-open", 14)} Tally · ₹42</span><span class="ne">≠</span><span class="chip s">{icon("sheet", 14)} rep’s sheet · ₹45</span></div>
    <div class="dq">Customer price kept in two places. Which one does the rep quote?</div>
  </div>
</div>
""",
    foot="From the ownership table in this guide · prices illustrative",
    css=SHARED + """
.bin{position:absolute;top:0;bottom:0;border-radius:22px;padding:22px 24px;box-shadow:0 10px 26px rgba(27,19,64,.06)}
.bs{left:0;width:560px;background:linear-gradient(180deg,#fff,#f6f3ff);border:2px solid var(--p300)}
.ba{right:0;width:520px;background:linear-gradient(180deg,#fff,#f6f7fa);border:2px solid #cfd4e2}
.bh{display:flex;gap:12px;align-items:center;margin-bottom:16px}.bh .h{font-size:22px}
.tok{display:flex;flex-direction:column;gap:10px}
.t{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:12px;padding:13px 16px;font-size:18px;font-weight:600;color:var(--ink)}
.bs .t svg{color:var(--p700)}.ba .t svg{color:#4b5470}
.fn{position:absolute;left:24px;bottom:16px;font-size:14px;color:var(--mute)}
.mid{position:absolute;left:580px;width:304px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center}
.mq,.mg,.mi{display:flex;gap:8px;align-items:center;border-radius:999px;padding:10px 18px;font-size:17px;font-weight:700}
.mq{background:var(--p100);color:var(--p700)}.mg{background:var(--ink);color:#fff}.mi{background:#eef0f5;color:#4b5470;border:1px solid #dde1ea}
.mv{width:0;height:60px;border-left:4px dashed var(--p300)}.mv.g{border-color:#9aa3ba}
.bridge{position:relative;margin-top:auto;width:100%;display:flex;flex-direction:column;align-items:center;gap:10px;padding-bottom:18px}
.bridge:before{content:"";position:absolute;left:-20px;right:-20px;top:28px;border-top:4px solid;border-image:linear-gradient(90deg,#a07cf5,#9aa3ba) 1}
.br{position:relative;display:flex;gap:10px;align-items:center;background:var(--ink);color:#fff;border-radius:14px;padding:16px 20px;font-size:19px;box-shadow:0 0 0 6px var(--bg)}
.bl{display:flex;flex-direction:column;align-items:center;gap:4px;font-size:15px;font-weight:600;text-align:center}
.bl svg{transform:rotate(90deg);color:var(--mute)}.bl .p{color:var(--p700)}.bl .n{color:#4b5470}
.dup{position:absolute;left:24px;right:24px;bottom:22px;border:1px solid var(--red-line);background:var(--red-bg);border-radius:14px;padding:14px 16px;display:flex;flex-direction:column;gap:10px}
.dp{display:flex;gap:10px;align-items:center}.dp .chip{font-size:15px;background:#fff}
.ne{font-size:26px;font-weight:800;color:var(--red)}
.dq{font-size:16px;color:var(--ink);font-weight:500}
.dup{padding:18px!important;gap:12px!important}
""",
)

# ---------------------------------------------------------------- 5 replace vs put in front
P(
    "keep-your-books-fix-the-sale",
    "Why “replace Tally” is the wrong question",
    "Fix the sale in front of your books, not inside them",
    "Slow quotes and margin leakage happen before the invoice. Replacing the books doesn’t reach them.",
    f"""
<div class="fork">
  <div class="start">{icon("search", 18)} “Tally alternative for sales”</div>
</div>
<svg class="fw" width="1424" height="520" viewBox="0 0 1424 520">
  <path d="M712 52 C 712 90, 360 70, 360 120" stroke="#e5484d" stroke-width="4" fill="none" stroke-dasharray="10 8"/>
  <path d="M712 52 C 712 90, 1064 70, 1064 120" stroke="#6d5df6" stroke-width="4" fill="none"/>
</svg>
<div class="card opt oa">
  <div class="tag r">{icon("x", 16)} Replace Tally</div>
  <div class="move">
    <div class="truck">{icon("truck", 34)}</div>
    <div class="crates">
      <span>{icon("book-open-text", 15)} Years of ledgers</span>
      <span>{icon("landmark", 15)} GST filings</span>
      <span>{icon("history", 15)} Audit trail</span>
      <span>{icon("user-round", 15)} Your CA’s workflow</span>
    </div>
  </div>
  <div class="why">
    <div class="wy"><span class="pin">1</span>Your accounts team and CA already work there</div>
    <div class="wy"><span class="pin">2</span>Books must stay stable; sales keeps changing</div>
    <div class="wy"><span class="pin">3</span>The slow quotes aren’t in the books</div>
  </div>
  <div class="res bad">
    <div class="rh">Still broken after the move</div>
    <div class="rl"><span>{icon("x", 14)} Slow quotes</span><span>{icon("x", 14)} Inconsistent prices</span><span>{icon("x", 14)} Margin leakage</span></div>
  </div>
</div>
<div class="card opt ob">
  <div class="tag p">{icon("check", 16)} Keep Tally, add sales software in front</div>
  <div class="stack">
    <div class="ly ls">{icon("arrow-down-right", 18)}<b>Sales software</b><span>prices · quotes · approvals · stock · portal</span></div>
    <div class="hand">{icon("arrow-down", 18)} confirmed order, once</div>
    <div class="ly la">{icon("book-open", 18)}<b>Tally or Busy</b><span>unchanged</span></div>
  </div>
  <div class="speed">
    <div class="sp"><span class="chip p">{icon("refresh-cw", 14)} Sales changes often</span><small>new tiers, new quote steps, new buyers</small></div>
    <div class="sp"><span class="chip s">{icon("lock", 14)} Books stay stable</span><small>GST, audit trail, ledgers untouched</small></div>
  </div>
  <div class="res good">
    <div class="rh">Fixed where the problem starts</div>
    <div class="rl"><span>{icon("check", 14)} Faster quotes</span><span>{icon("check", 14)} One price per customer</span><span>{icon("check", 14)} Margin floor</span></div>
  </div>
</div>
""",
    foot="From the reasoning in this guide",
    css=SHARED + """
.fork{position:absolute;left:0;right:0;top:0;display:flex;justify-content:center}
.start{display:flex;gap:10px;align-items:center;background:var(--ink);color:#fff;border-radius:999px;padding:12px 22px;font-size:18px;font-weight:700;position:relative;z-index:2}
.fw{position:absolute;left:0;top:0}
.opt{position:absolute;top:120px;bottom:0;width:660px;padding:20px 24px}
.oa{left:30px;border:2px dashed var(--red-line);background:linear-gradient(180deg,#fff,#fff8f8)}
.ob{right:30px;border:2px solid var(--p300);background:linear-gradient(180deg,#fff,#f6f3ff)}
.move{margin-top:12px;display:flex;gap:16px;align-items:center}
.truck{width:74px;height:74px;border-radius:18px;background:#eef0f5;color:#4b5470;display:flex;align-items:center;justify-content:center;flex:none}
.crates{display:grid;grid-template-columns:1fr 1fr;gap:8px;flex:1}
.crates span{display:flex;gap:7px;align-items:center;background:#fff;border:1px solid #dde1ea;border-radius:10px;padding:8px 10px;font-size:15px;font-weight:600;color:var(--ink);white-space:nowrap}
.crates svg{color:#4b5470}
.res{position:absolute;left:24px;right:24px;bottom:20px;border-radius:14px;padding:12px 14px}
.res.bad{background:var(--red-bg);border:1px solid var(--red-line)}.res.good{background:var(--green-bg);border:1px solid var(--green-line)}
.rh{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase}.bad .rh{color:var(--red)}.good .rh{color:var(--green)}
.rl{margin-top:8px;display:flex;gap:16px;font-size:16px;font-weight:700;color:var(--ink)}
.rl span{display:flex;gap:5px;align-items:center}.bad .rl svg{color:var(--red)}.good .rl svg{color:var(--green)}
.why{margin-top:16px;display:flex;flex-direction:column;gap:8px}
.wy{display:flex;gap:12px;align-items:center;font-size:16px;font-weight:600;color:var(--ink)}.wy .pin{width:26px;height:26px;font-size:13px;background:var(--red)}
.speed{margin-top:16px;display:flex;flex-direction:column;gap:8px}
.sp{display:flex;gap:12px;align-items:center}.sp .chip{font-size:14px;padding:5px 11px;min-width:200px}.sp small{font-size:15px;color:var(--mute)}
.stack{margin-top:14px;display:flex;flex-direction:column;align-items:stretch;gap:4px}
.ly{display:flex;gap:10px;align-items:center;border-radius:12px;padding:12px 14px;font-size:17px}
.ly span{margin-left:auto;font-size:14px}
.ls{background:var(--p700);color:#fff}.ls span{color:#e6defd}
.la{background:#eef0f5;color:#4b5470;border:1px solid #dde1ea}.la b{color:var(--ink)}
.hand{align-self:center;display:flex;gap:6px;align-items:center;font-size:14px;font-weight:600;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 6 clean handoff
P(
    "clean-handoff",
    "How the handoff should work",
    "A clean handoff: one way, once, and loud when it fails",
    "Four rules that stop the connection creating the double entry it was meant to remove.",
    f"""
<div class="card sys ss">
  <div class="tag p">{icon("arrow-down-right", 16)} Sales software</div>
  <div class="doc">
    <div class="dh"><span class="k">CONFIRMED ORDER</span><span class="chip g">{icon("check", 13)} accepted</span></div>
    <div class="dr"><span>Customer</span><b class="mono code">CUST-014</b></div>
    <div class="dr"><span>Item</span><b class="mono code">FST-M10-ZN</b></div>
    <div class="dr"><span>Agreed price</span><b class="mono">₹42</b></div>
  </div>
  <div class="ev">{icon("send", 14)} Sent to accounting · 10:02</div>
</div>
<div class="pipe">
  <div class="tube"><i></i></div>
  <div class="rule r1"><span class="pin">1</span><div><b>One direction</b><small>{icon("arrow-right", 13)} orders go in; books never overwrite sales</small></div></div>
  <div class="rule r2"><span class="pin">2</span><div><b>One place raises the invoice</b><small>here, or there. Never both.</small></div></div>
</div>
<div class="card sys sa">
  <div class="tag n">{icon("book-open", 16)} Accounting software</div>
  <div class="doc">
    <div class="dh"><span class="k">INVOICE</span><span class="chip s">raised once</span></div>
    <div class="dr"><span>Ledger</span><b class="mono code">CUST-014</b></div>
    <div class="dr"><span>Stock item</span><b class="mono code">FST-M10-ZN</b></div>
    <div class="dr"><span>Rate</span><b class="mono">₹42</b></div>
  </div>
  <div class="ev">{icon("check", 14)} Received · 10:02 · not retyped</div>
</div>
<div class="bottom">
  <div class="rule r3"><span class="pin">3</span><div><b>Codes match in both</b><small><span class="m1 mono">CUST-014</span> = <span class="m1 mono">CUST-014</span> · no manual matching</small></div></div>
  <div class="rule r4 alert"><span class="pin">4</span><div><b>Failures show the same day</b><small class="al">{icon("bell-ring", 14)} 1 order didn’t sync · today 11:40 · Retry</small></div></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.sys{position:absolute;top:0;width:420px;height:360px;padding:20px 22px}
.ss{left:0;background:linear-gradient(180deg,#fff,#f6f3ff);border:2px solid var(--p300)}
.sa{right:0;background:linear-gradient(180deg,#fff,#f6f7fa)}
.doc{margin-top:14px;border:1px solid var(--line);border-radius:14px;background:#fff;padding:6px 16px 8px}
.dh{display:flex;justify-content:space-between;align-items:center;padding:8px 0 10px;border-bottom:1px solid var(--line)}
.dh .k{font-size:12px;font-weight:800;letter-spacing:.14em;color:var(--mute)}.dh .chip{font-size:13px;padding:4px 9px}
.dr{display:flex;justify-content:space-between;align-items:center;padding:13px 0;border-bottom:1px solid #f0eef8;font-size:16px}
.dr:last-child{border-bottom:0}.dr span{color:var(--mute)}.dr b{color:var(--ink);font-size:16px}
.code{background:var(--green-bg);color:var(--green)!important;border-radius:6px;padding:2px 8px}
.ev{margin-top:12px;display:flex;gap:7px;align-items:center;font-size:14px;font-weight:600;color:var(--green)}
.pipe{position:absolute;left:420px;right:420px;top:0;height:360px}
.tube{position:absolute;left:-6px;right:-6px;top:165px;height:30px;background:#eceaf8;border-radius:15px;overflow:hidden}
.tube i{position:absolute;inset:0;background:repeating-linear-gradient(90deg,#6d5df6 0 40px,#a07cf5 40px 56px);opacity:.85}
.tube:after{content:"";position:absolute;right:6px;top:50%;transform:translateY(-50%);border-left:16px solid #fff;border-top:10px solid transparent;border-bottom:10px solid transparent}
.rule{display:flex;gap:12px;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px;box-shadow:0 6px 16px rgba(27,19,64,.05)}
.rule b{display:block;font-size:17px;color:var(--ink)}.rule small{display:flex;gap:5px;align-items:center;flex-wrap:wrap;margin-top:3px;font-size:14px;color:var(--mute)}
.pipe .rule{position:absolute;left:30px;right:30px}
.r1{top:28px}.r2{top:240px}
.bottom{position:absolute;left:0;right:0;bottom:0;height:130px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.bottom .rule{padding:22px 22px;align-items:center}.bottom .rule b{font-size:20px}.bottom .rule small{font-size:16px;margin-top:6px}
.m1{background:var(--green-bg);color:var(--green);border-radius:6px;padding:1px 7px;font-weight:600}
.alert{border-color:var(--red-line);background:var(--red-bg)}
.al{color:var(--red)!important;font-weight:700}
""",
)
print("built", D)
