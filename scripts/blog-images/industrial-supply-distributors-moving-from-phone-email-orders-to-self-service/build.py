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

SKU = "Bearing 6205-2RS"
QTY = 40


def lane(steps):
    out = ""
    for k, (tm, ic, t, tone) in enumerate(steps):
        if k:
            out += f'<div class="ln0 {tone}"></div>'
        out += f'<div class="st0 {tone}"><span class="mono">{tm}</span><div class="ic {tone}">{icon(ic, 20)}</div><b>{t}</b></div>'
    return out


# ---------------------------------------------------------------- 0 hero: 9 pm shortage, phone vs portal
PHONE = [("9:04 pm", "triangle-alert", "Shortage found", "sl"), ("9:06 pm", "phone-missed", "Voicemail", "rd"), ("8:40 am", "phone", "Callback, read out", "rd"), ("10:15 am", "keyboard", "Re-keyed by sales", "rd"), ("3:00 pm", "truck", "Ships next afternoon", "rd")]
PORTAL = [("9:04 pm", "triangle-alert", "Shortage found", "sl"), ("9:05 pm", "log-in", "Logs in", "g"), ("9:06 pm", "repeat", f"Reorders {QTY} units", "g"), ("9:07 pm", "circle-check", "Account price applied", "g"), ("8:00 am", "truck", "Ships first thing", "g")]
P(
    "routine-reorder-at-9pm",
    "Moving from phone and email orders to self-service",
    "A routine reorder shouldn't wait for office hours",
    f"A maintenance team runs out of a {SKU} at 9 pm. The part is in stock either way.",
    f"""
<div class="lnc card bad0"><span class="tag rd">{icon("phone", 15)} Phone and email only</span><div class="rw0">{lane(PHONE)}</div></div>
<div class="lnc card ok0"><span class="tag g">{icon("monitor-smartphone", 15)} Self-service portal</span><div class="rw0">{lane(PORTAL)}</div></div>
""",
    css=SHARED + """
.lnc{position:absolute;left:0;right:0;height:244px;padding:18px 26px;display:flex;flex-direction:column;gap:14px}
.bad0{top:0;border-left:4px solid var(--red)}.ok0{bottom:0;border-left:4px solid var(--green)}
.rw0{flex:1;display:flex;align-items:flex-start;padding-top:10px}
.st0{width:170px;flex:none;display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center}
.st0 span{font-size:15px;font-weight:700;color:var(--mute)}.st0 b{font-size:16px;color:var(--ink);line-height:1.25}
.st0 .ic{width:52px;height:52px}
.ln0{flex:1;height:3px;margin-top:58px;border-radius:2px;background:#dde1ea}.ln0.rd{background:var(--red-line)}.ln0.g{background:var(--green-line)}
.bad0 .st0:last-child b{color:var(--red)}.ok0 .st0:last-child b{color:var(--green)}
""",
)

# ---------------------------------------------------------------- 1 why phone/email ordering becomes a bottleneck
ORD = [40, 80, 120, 160, 200]
REPS = [o / 40 for o in ORD]
bars = "".join(f'<div class="cb1"><i class="o" style="height:{o / 200 * 100:.0f}%"><b class="mono">{o}</b></i><i class="p" style="height:{r / 5 * 100:.0f}%"><b class="mono">{r:g}</b></i></div>' for o, r in zip(ORD, REPS))
P(
    "phone-orders-bottleneck",
    "Why phone and email ordering becomes a bottleneck",
    "Every order needs a person",
    "And each manual step adds delay, risk and a chance to get it wrong.",
    f"""
<div class="gr1 card">
  <span class="tag p">{icon("trending-up", 15)} Doesn't scale with headcount</span>
  <div class="lg1"><span><i class="o"></i>Orders a day</span><span><i class="p"></i>Order-desk staff needed</span></div>
  <div class="cbs">{bars}</div>
  <div class="ax1">{"".join(f"<span>Year {k + 1}</span>" for k in range(5))}</div>
</div>
<div class="mk1">
  <div class="mc1 card"><div class="hd1"><div class="ic rd">{icon("ear", 18)}</div><b>Transcription errors</b></div><div class="tx1"><div><span>Customer said</span><b class="mono">40 × 6205-2RS</b></div><div class="bd"><span>Entered</span><b class="mono">14 × 6205-2RS</b></div></div><p class="nt1">Ships 14 · line stops a day later, 26 short</p></div>
  <div class="mc1 card"><div class="hd1"><div class="ic rd">{icon("user-round", 18)}</div><b>Knowledge in one person</b></div><div class="ps1"><div class="av1">RK</div><div><b>Ravi's pricing sheet.xlsx</b><span>Out sick · nobody else has the rates</span></div></div><div class="kn1">{"".join(f'<em>{x}</em>' for x in ["Account rates", "Special discounts", "Delivery notes"])}</div></div>
  <div class="mc1 card"><div class="hd1"><div class="ic rd">{icon("moon", 18)}</div><b>No ordering after hours</b></div><div class="hr1">{"".join(f'<i class="{"on" if 8 <= h < 18 else ""}"></i>' for h in range(24))}</div><div class="hl1"><span>12 am</span><span>Open 8–6</span><span>12 am</span></div><p class="nt1">Shortage at 9 pm · order taken 8:40 am</p></div>
  <div class="mc1 card"><div class="hd1"><div class="ic rd">{icon("hourglass", 18)}</div><b>Slow even when responsive</b></div><div class="tg1">{"".join(f'<em>{x}</em>' for x in ["Hold", "Voicemail", "Reply next day", "Phone tag"])}</div><p class="nt1">A known-SKU reorder online takes about as long as the call takes to connect</p></div>
</div>
""",
    css=SHARED + """
.gr1{position:absolute;left:0;top:0;bottom:0;width:620px;padding:22px 24px;display:flex;flex-direction:column;gap:12px}
.lg1{display:flex;gap:20px}.lg1 span{display:flex;align-items:center;gap:8px;font-size:14px;color:var(--mute)}.lg1 i{width:14px;height:14px;border-radius:4px}
.lg1 i.o,.cb1 i.o{background:var(--p200)}.lg1 i.p,.cb1 i.p{background:var(--red)}
.cbs{flex:1;display:flex;gap:26px;align-items:flex-end;border-bottom:2px solid #dde1ea;padding:0 10px}
.cb1{flex:1;height:100%;display:flex;gap:6px;align-items:flex-end}
.cb1 i{flex:1;position:relative;border-radius:8px 8px 0 0}.cb1 b{position:absolute;top:-24px;left:0;right:0;text-align:center;font-size:14px;color:var(--ink)}
.cbs{padding-top:26px}
.ax1{display:flex;gap:26px;padding:0 10px}.ax1 span{flex:1;text-align:center;font-size:14px;font-weight:600;color:var(--mute)}
.mk1{position:absolute;left:644px;right:0;top:0;bottom:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:16px}
.mc1{padding:16px 18px;display:flex;flex-direction:column;gap:12px}
.hd1{display:flex;align-items:center;gap:10px}.hd1 .ic{width:36px;height:36px;border-radius:10px}.hd1 b{font-size:17px;color:var(--ink)}
.tx1{display:flex;flex-direction:column;gap:8px}.tx1 div{display:flex;justify-content:space-between;align-items:center;background:#f6f7fa;border-radius:10px;padding:8px 12px}
.tx1 span{font-size:13px;color:var(--mute)}.tx1 b{font-size:16px;color:var(--ink)}.tx1 .bd{background:var(--red-bg)}.tx1 .bd b{color:var(--red)}
.ps1{display:flex;align-items:center;gap:12px;background:#f6f7fa;border-radius:12px;padding:12px}
.av1{width:42px;height:42px;border-radius:50%;background:var(--p100);color:var(--p700);font-weight:800;font-size:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ps1 b{display:block;font-size:15px;color:var(--ink)}.ps1 span{font-size:13px;color:var(--red);font-weight:600}
.hr1{display:flex;gap:3px;height:34px}.hr1 i{flex:1;border-radius:4px;background:var(--red-bg);border:1px solid var(--red-line)}.hr1 i.on{background:var(--green-bg);border-color:var(--green-line)}
.hl1{display:flex;justify-content:space-between;font-size:12px;font-weight:600;color:var(--faint)}
.nt1{margin:auto 0 0;font-size:14px;font-weight:600;color:var(--red)}
.kn1{display:flex;flex-wrap:wrap;gap:6px}.kn1 em{font-style:normal;font-size:13px;font-weight:600;color:#4b5470;background:#eef0f5;border-radius:999px;padding:4px 10px}
.tg1{display:flex;flex-wrap:wrap;gap:8px}.tg1 em{font-style:normal;font-size:14px;font-weight:600;color:var(--red);background:var(--red-bg);border:1px solid var(--red-line);border-radius:999px;padding:5px 12px}
""",
    foot="Illustrative example · one order-desk person per 40 orders a day",
)

# ---------------------------------------------------------------- 2 a choice, not a replacement: route orders by type
ROUT = [("repeat", "Repeat orders, known SKUs", 52), ("book-open", "Standard catalogue items", 16), ("user-plus", "First-time customers", 9), ("pen-tool", "Custom specifications", 8), ("handshake", "Large strategic orders", 7), ("phone", "Customers who prefer to call", 8)]
assert sum(v for *_, v in ROUT) == 100
SELF = sum(v for i, (_, _, v) in enumerate(ROUT) if i < 2)
rows = ""
for k, (ic, t, v) in enumerate(ROUT):
    side = "g" if k < 2 else "p"
    rows += f'<div class="rr2 {side}"><div class="ic {side}">{icon(ic, 18)}</div><b>{t}</b><span class="mono">{v}</span></div>'
wires = ""
for k in range(6):
    y = 34 + k * 70
    ty = 130 if k < 2 else 355
    col = "#9fe0c8" if k < 2 else "#c9b8fa"
    wires += f'<path d="M 0 {y} C 90 {y}, 90 {ty}, 180 {ty}" fill="none" stroke="{col}" stroke-width="{2 + ROUT[k][2] / 12:.1f}" stroke-linecap="round"/>'
P(
    "route-orders-by-type",
    "What self-service should, and shouldn't, replace",
    "Let each order find its channel",
    "Routine reorders go to the portal. Orders that need a conversation still get one.",
    f"""
<div class="in2 card"><span class="tag sl">{icon("inbox", 15)} 100 orders in a typical week</span><div class="rws">{rows}</div></div>
<svg class="wr2" width="180" height="420" viewBox="0 0 180 420">{wires}</svg>
<div class="ch2 card g"><div class="ic g">{icon("monitor-smartphone", 26)}</div><div><b>Self-service portal</b><span>Log in, confirm, check out</span></div><em class="mono">{SELF}</em></div>
<div class="ch2 card p"><div class="ic p">{icon("headset", 26)}</div><div><b>Rep, phone and email</b><span>Time for the orders that need it</span></div><em class="mono">{100 - SELF}</em></div>
""",
    css=SHARED + """
.in2{position:absolute;left:0;top:0;bottom:0;width:560px;padding:18px 22px;display:flex;flex-direction:column;gap:10px}
.rws{flex:1;display:flex;flex-direction:column;justify-content:space-between}
.rr2{display:flex;align-items:center;gap:12px;height:58px;border-radius:12px;padding:0 14px;background:#f6f7fa}
.rr2 .ic{width:36px;height:36px;border-radius:10px}.rr2 b{font-size:17px;color:var(--ink)}.rr2 span{margin-left:auto;font-size:18px;font-weight:700;color:var(--mute)}
.rr2.g{background:var(--green-bg)}
.wr2{position:absolute;left:560px;top:60px}
.ch2{position:absolute;left:760px;right:0;height:200px;padding:24px 28px;display:flex;align-items:center;gap:20px}
.ch2.g{top:20px;border-left:4px solid var(--green)}.ch2.p{bottom:20px;border-left:4px solid var(--p600)}
.ch2 .ic{width:64px;height:64px;border-radius:18px}
.ch2 b{display:block;font-size:24px;color:var(--ink)}.ch2 span{font-size:17px;color:var(--mute)}
.ch2 em{margin-left:auto;font-style:normal;font-size:56px;font-weight:700}.ch2.g em{color:var(--green)}.ch2.p em{color:var(--p700)}
""",
    foot="Illustrative example · orders per 100",
)

# ---------------------------------------------------------------- 3 candidates matrix: frequency x complexity
PTS = [("Repeat order, known SKU", 0.12, 0.9, "g"), ("Standard catalogue item", 0.28, 0.66, "g"), ("Established account, agreed pricing", 0.22, 0.78, "g"), ("First-time customer", 0.56, 0.2, "p"), ("Custom specification", 0.7, 0.32, "p"), ("Negotiated large order", 0.6, 0.08, "p")]
dots = "".join(f'<div class="dt3 {c}" style="left:{x * 100:.0f}%;top:{(1 - y) * 100:.0f}%"><i></i><span>{t}</span></div>' for t, x, y, c in PTS)
P(
    "self-service-candidates",
    "Step 1: identify good self-service candidates",
    "Start where orders are frequent and simple",
    "Repeat, standard and pre-priced orders first. Keep complex and negotiated ones assisted, for now.",
    f"""
<div class="mx3 card">
  <div class="yl3">Order frequency</div><div class="xl3">Complexity, customisation, negotiation</div>
  <div class="pl3">
    <div class="qd3 st"><span>{icon("rocket", 15)} Start self-service here</span></div>
    <div class="qd3 ex"><span>{icon("arrow-up-right", 15)} Expand here later</span></div>
    <div class="qd3 as"><span>{icon("headset", 15)} Keep assisted, for now</span></div>
    {dots}
  </div>
</div>
<div class="rl3 card"><span class="tag g">{icon("circle-check", 15)} Good first candidates</span>
  {"".join(f'<div class="ck3">{icon("check", 16)}<span>{t}</span></div>' for t in ["Main variables are quantity and timing", "No special spec, no negotiation", "Tier and volume pricing already defined"])}
  <span class="tag p" style="margin-top:14px">{icon("headset", 15)} Stay assisted at first</span>
  {"".join(f'<div class="ck3 p">{icon("message-square", 16)}<span>{t}</span></div>' for t in ["Complex first-time orders", "Heavily customised requests", "Anything needing real negotiation"])}
  <div class="ex3"><span>Expand as comfort grows</span><div>{"".join(f'<i class="{c}">{x}</i>' for x, c in [("Now", "g"), ("Next", "m"), ("Later", "p")])}</div></div>
</div>
""",
    css=SHARED + """
.mx3{position:absolute;left:0;top:0;bottom:0;width:900px;padding:22px 28px 44px 64px}
.yl3{position:absolute;left:20px;top:50%;transform:translateY(-50%) rotate(-90deg);transform-origin:center;font-size:14px;font-weight:700;color:var(--mute);white-space:nowrap;margin-left:-50px}
.xl3{position:absolute;bottom:14px;left:64px;right:28px;text-align:center;font-size:14px;font-weight:700;color:var(--mute)}
.pl3{position:relative;height:100%;border-left:2px solid #c3c8d6;border-bottom:2px solid #c3c8d6}
.qd3{position:absolute;border-radius:14px}.qd3 span{position:absolute;top:10px;left:12px;display:flex;align-items:center;gap:6px;font-size:13px;font-weight:700;white-space:nowrap}
.qd3.st{left:2%;top:2%;width:44%;height:48%;background:var(--green-bg);border:1px dashed var(--green-line)}.qd3.st span{color:var(--green)}
.qd3.ex{left:50%;top:2%;width:48%;height:48%;background:#f6f7fa}.qd3.ex span{color:var(--mute)}
.qd3.as{left:50%;top:52%;width:48%;height:46%;background:var(--p50);border:1px dashed var(--p200)}.qd3.as span{color:var(--p700);top:10px;right:12px;left:auto}
.dt3{position:absolute;display:flex;align-items:center;gap:8px;transform:translate(-9px,-9px)}
.dt3 i{width:18px;height:18px;border-radius:50%;border:3px solid #fff;box-shadow:0 1px 4px rgba(27,19,64,.2);flex:none}
.dt3.g i{background:var(--green)}.dt3.p i{background:var(--p600)}
.dt3 span{font-size:15px;font-weight:600;color:var(--ink);background:#fff;border-radius:8px;padding:3px 8px;white-space:nowrap;box-shadow:0 1px 3px rgba(27,19,64,.08)}
.rl3{position:absolute;left:924px;right:0;top:0;bottom:0;padding:20px 22px;display:flex;flex-direction:column;gap:10px}
.ex3{margin-top:auto;display:flex;flex-direction:column;gap:8px}.ex3 span{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint)}
.ex3 div{display:flex;gap:4px}.ex3 i{flex:1;font-style:normal;text-align:center;font-size:14px;font-weight:700;padding:8px 0;border-radius:8px}.ex3 .g{background:var(--green);color:#fff}.ex3 .m{background:var(--green-bg);color:var(--green)}.ex3 .p{background:var(--p50);color:var(--p700)}
.ck3{display:flex;align-items:center;gap:10px;font-size:17px;color:var(--ink)}.ck3 svg{color:var(--green);flex:none}.ck3.p svg{color:var(--p600)}
""",
    foot="Order types from this guide · positions illustrative",
)

# ---------------------------------------------------------------- 4 step 2: live price and stock vs a stale catalogue
BRK = [("1–99", 1690), ("100–499", 1580), ("500+", 1490)]
STK = [("Pune", 1240), ("Chennai", 380)]


def rs(paise):
    return f"₹{paise / 100:,.2f}"


P(
    "live-price-and-stock",
    "Step 2: make price and availability visible",
    "Show the buyer what they would have phoned to ask",
    "Their price, the quantity available and when it ships. A stale catalogue sends them back to the phone.",
    f"""
<div class="st4 card">
  <span class="tag rd">{icon("file-x", 15)} Static catalogue</span>
  <div class="pdf4"><div class="ic sl">{icon("file-text", 22)}</div><div><b>Price list 2026.pdf</b><span>Updated 3 March</span></div></div>
  <div class="kv4"><span>Price</span><b class="mono"><s>₹18.40</s></b><em class="chip rd">Out of date</em></div>
  <div class="kv4"><span>Stock</span><b>Call to confirm</b></div>
  <div class="kv4"><span>Lead time</span><b>Ask your rep</b></div>
  <div class="bb4"><i>MM</i><p>“Is ₹18.40 still right? And do you have 40 in Pune?”</p></div>
  <p class="bk4">{icon("phone", 16)} Back to the phone, with less trust in the portal</p>
</div>
<div class="win pt4">
  <div class="wb"><i></i><i></i><i></i><span>portal · Acme Plant Services · logged in</span></div>
  <div class="pb4">
    <div class="pr4"><div class="im4">{icon("cog", 40)}</div><div><b>{SKU}</b><span>Deep-groove ball bearing · sealed</span></div><div class="yp4"><span>Your price</span><b class="mono">{rs(BRK[0][1])}</b><em>Tier 2 · Net 30</em></div></div>
    <div class="gd4">
      <div class="bx4"><span class="tg">{icon("layers", 14)} Volume breaks</span>{"".join(f'<div class="vb4"><span>{a}</span><b class="mono">{rs(v)}</b></div>' for a, v in BRK)}<div class="nx4">{icon("arrow-up-right", 14)} Order 100+ and save {rs(BRK[0][1] - BRK[1][1])} a unit</div></div>
      <div class="bx4"><span class="tg">{icon("warehouse", 14)} Live stock</span>{"".join(f'<div class="vb4"><span>{a}</span><b class="mono">{v:,}</b></div>' for a, v in STK)}<div class="vb4"><span>In transit</span><b class="mono">500 · due Fri</b></div><div class="vb4 ok"><span>Ships</span><b>Today, before 4 pm</b></div></div>
    </div>
    <div class="ct4"><div class="qy4"><span>Qty</span><b class="mono">{QTY}</b></div><div class="ad4">{icon("shopping-cart", 18)} Add to order · {rs(BRK[0][1] * QTY)}</div></div>
  </div>
</div>
""",
    css=SHARED + """
.st4{position:absolute;left:0;top:0;bottom:0;width:460px;padding:22px 24px;display:flex;flex-direction:column;gap:14px;border-top:4px solid var(--red)}
.pdf4{display:flex;align-items:center;gap:12px;background:#f6f7fa;border-radius:12px;padding:12px}.pdf4 b{display:block;font-size:17px;color:var(--ink)}.pdf4 span{font-size:14px;color:var(--mute)}
.kv4{display:flex;align-items:center;gap:10px;border-bottom:1px solid var(--line);padding-bottom:10px;font-size:16px}.kv4 span{color:var(--mute);width:90px}.kv4 b{color:var(--ink)}.kv4 s{color:var(--faint)}
.kv4 .chip{font-style:normal;font-size:13px;padding:3px 10px;margin-left:auto}
.bb4{margin-top:auto;display:flex;gap:10px;align-items:flex-start}.bb4 i{width:32px;height:32px;border-radius:50%;background:#fdeaf3;color:#c2417b;font-style:normal;font-size:12px;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}
.bb4 p{margin:0;font-size:15px;color:var(--body);background:#f6f7fa;border-radius:12px;padding:10px 12px}
.bk4{margin:0 0 0;display:flex;align-items:center;gap:8px;font-size:15px;font-weight:700;color:var(--red)}
.pt4{position:absolute;left:488px;right:0;top:0;bottom:0;display:flex;flex-direction:column}
.pb4{flex:1;padding:16px 22px;display:flex;flex-direction:column;gap:14px}
.pr4{display:flex;align-items:center;gap:16px}.im4{width:74px;height:74px;border-radius:16px;background:#f1f2f6;color:#4b5470;display:flex;align-items:center;justify-content:center}
.pr4 b{display:block;font-size:22px;color:var(--ink)}.pr4 span{font-size:15px;color:var(--mute)}
.yp4{margin-left:auto;text-align:right;display:flex;flex-direction:column;gap:2px}.yp4 span{font-size:13px}.yp4 b{font-size:30px;color:var(--p700)}.yp4 em{font-style:normal;font-size:13px;font-weight:600;color:var(--p700)}
.gd4{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:14px}
.bx4{border:1px solid var(--line);border-radius:14px;padding:12px 16px;display:flex;flex-direction:column;gap:6px}
.tg{display:flex;align-items:center;gap:6px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--faint)}
.vb4{display:flex;justify-content:space-between;font-size:16px;color:var(--body);border-bottom:1px solid var(--line);padding:5px 0}.vb4:last-child{border-bottom:none}.vb4 b{color:var(--ink)}
.vb4.ok b{color:var(--green)}
.nx4{margin-top:auto;display:flex;align-items:center;gap:6px;font-size:14px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:8px;padding:6px 10px}
.ct4{display:flex;gap:12px}.qy4{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:12px;padding:0 16px}.qy4 span{font-size:14px;color:var(--mute)}.qy4 b{font-size:18px;color:var(--ink)}
.ad4{flex:1;display:flex;align-items:center;justify-content:center;gap:8px;background:var(--p600);color:#fff;font-size:17px;font-weight:700;border-radius:12px;padding:13px}
""",
)

# ---------------------------------------------------------------- 5 step 3: same SKU, different logged-in prices and terms
ACC = [("user-round", "Guest", "Public list price", 2200, "Card at checkout", "sl"), ("building-2", "Acme Plant Services", "Tier 2", 1690, "Net 30", "p"), ("factory", "Rao Engineering", "Annual contract", 1540, "Net 60", "g")]
acc = ""
for k, (ic, n, tier, pr, term, c) in enumerate(ACC):
    acc += f'<div class="ac5 card {c}"><div class="ic {c}">{icon(ic, 22)}</div><div class="nm5"><b>{n}</b><span>{tier}</span></div><div class="pv5"><b class="mono">{rs(pr)}</b><em>{term}</em></div></div>'
wires = "".join(f'<path d="M 0 210 C 70 210, 70 {50 + k * 160}, 140 {50 + k * 160}" fill="none" stroke="#c9b8fa" stroke-width="3"/>' for k in range(3))
P(
    "same-sku-different-prices",
    "Step 3: preserve account pricing and terms",
    "One product, a different price for each account",
    "Logged-in buyers see their negotiated tier and terms, the norm in distribution and rare in consumer checkout tools.",
    f"""
<div class="pd5 card"><div class="im5">{icon("cog", 64)}</div><b>{SKU}</b><span>Same SKU, same stock</span></div>
<svg class="wr5" width="140" height="420" viewBox="0 0 140 420" style="top:50px">{wires}</svg>
<div class="acs">{acc}</div>
""",
    css=SHARED + """
.pd5{position:absolute;left:0;top:70px;bottom:70px;width:380px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px}
.im5{width:130px;height:130px;border-radius:28px;background:#f1f2f6;color:#4b5470;display:flex;align-items:center;justify-content:center}
.pd5 b{font-size:24px;color:var(--ink)}.pd5 span{font-size:16px;color:var(--mute)}
.wr5{position:absolute;left:380px}
.acs{position:absolute;left:520px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:18px}
.ac5{flex:1;display:flex;align-items:center;gap:18px;padding:0 26px}
.ac5.p{border-left:4px solid var(--p600)}.ac5.g{border-left:4px solid var(--green)}.ac5.sl{border-left:4px solid #c3c8d6}
.ac5 .ic{width:54px;height:54px}
.nm5 b{display:block;font-size:22px;color:var(--ink)}.nm5 span{font-size:16px;color:var(--mute)}
.pv5{margin-left:auto;display:flex;align-items:center;gap:18px}.pv5 b{font-size:30px;color:var(--ink)}
.pv5 em{font-style:normal;font-size:15px;font-weight:700;border-radius:999px;padding:6px 14px;background:#eef0f5;color:#4b5470;min-width:130px;text-align:center}
.ac5.p .pv5 em{background:var(--p100);color:var(--p700)}.ac5.g .pv5 em{background:var(--green-bg);color:var(--green)}
""",
)

# ---------------------------------------------------------------- 6 step 4: gradual rollout in waves
WAVES = [("Wave 1", "High-frequency, simple reorderers", "Months 1–3", 22), ("Wave 2", "More order types and accounts", "Months 4–6", 41), ("Wave 3", "Wider rollout where adoption grew", "Months 7–9", 58)]
NACC = [18, 45, 120]
CW, CH = 820, 340
pts = [(0, 0)] + [((k + 1) / 3, v) for k, (*_, v) in enumerate(WAVES)]
poly = " ".join(f"{x * (CW - 40) + 20:.0f},{CH - 20 - v / 70 * (CH - 40):.0f}" for x, v in pts)
marks = "".join(f'<circle cx="{x * (CW - 40) + 20:.0f}" cy="{CH - 20 - v / 70 * (CH - 40):.0f}" r="8" fill="#12a27e" stroke="#fff" stroke-width="3"/><text x="{x * (CW - 40) + 6:.0f}" y="{CH - 36 - v / 70 * (CH - 40):.0f}" font-size="18" font-weight="700" fill="#12a27e" font-family="JetBrains Mono" text-anchor="end">{v}%</text>' for x, v in pts[1:])
P(
    "gradual-rollout",
    "Step 4: roll out gradually",
    "Add self-service in waves, and let adoption decide",
    "Start with the accounts that gain most. Keep phone and email open. Expand only where usage grows.",
    f"""
<div class="ch6 card">
  <span class="tag g">{icon("trending-up", 15)} Routine reorders placed online</span>
  <svg width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}" style="margin-top:10px"><polyline points="{poly}" fill="none" stroke="#12a27e" stroke-width="4" stroke-linejoin="round"/>{marks}<line x1="20" x2="{CW - 20}" y1="{CH - 20}" y2="{CH - 20}" stroke="#c3c8d6" stroke-width="2"/></svg>
  <div class="mx6">{"".join(f"<span>{m}</span>" for m in ["Launch", "Month 3", "Month 6", "Month 9"])}</div>
  <div class="kp6">{icon("phone", 16)} Phone and email stay open the whole time</div>
</div>
<div class="wvs">{"".join(f'<div class="wv6 card"><div class="hd6"><em>{w}</em><span>{m}</span></div><b>{d}</b><em class="na6">{icon("building-2", 14)} {NACC[k]} accounts invited</em><div class="gt6">{icon("git-branch", 15)} {"Adoption growing? Then expand" if k < 2 else "Keep expanding order types"}</div></div>' for k, (w, d, m, _) in enumerate(WAVES))}</div>
""",
    css=SHARED + """
.ch6{position:absolute;left:0;top:0;bottom:0;width:868px;padding:20px 24px;display:flex;flex-direction:column}
.mx6{display:flex;justify-content:space-between;padding:0 4px;font-size:14px;font-weight:600;color:var(--mute)}
.kp6{margin-top:auto;display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:10px;padding:10px 14px}
.wvs{position:absolute;left:892px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:14px}
.wv6{flex:1;padding:14px 18px;display:flex;flex-direction:column;gap:6px;border-left:4px solid var(--green)}
.hd6{display:flex;justify-content:space-between;align-items:center}.hd6 em{font-style:normal;font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--green)}.hd6 span{font-size:13px;color:var(--faint);font-weight:600}
.wv6 b{font-size:18px;color:var(--ink)}
.na6{font-style:normal;display:flex;align-items:center;gap:6px;font-size:14px;font-weight:600;color:var(--green);background:var(--green-bg);border-radius:999px;padding:3px 10px;width:fit-content}
.gt6{margin-top:auto;display:flex;align-items:center;gap:6px;font-size:14px;font-weight:600;color:var(--mute)}
""",
    foot="Illustrative rollout and adoption",
)

# ---------------------------------------------------------------- 7 step 5: rep time shifts to the orders that need it
CATS = [("Routine reorders", "#c3c8d6"), ("New accounts", "#8662f2"), ("Complex specifications", "#6d5df6"), ("Large strategic orders", "#c847e9"), ("Customers who prefer to call", "#b39bf7")]
BEF = [60, 10, 12, 10, 8]
AFT = [15, 25, 24, 22, 14]
assert sum(BEF) == 100 and sum(AFT) == 100


def stack(vals):
    return "".join(f'<i style="flex:{v};background:{c}">{f"<b>{v}%</b>" if v >= 10 else ""}</i>' for v, (_, c) in zip(vals, CATS))


P(
    "rep-time-shifts",
    "Step 5: keep the relationship for what needs it",
    "Same team, time spent where a conversation matters",
    "Self-service takes the routine reorders. Reps spend the freed hours on new, complex and strategic accounts.",
    f"""
<div class="sb7 card">
  <div class="lg7">{"".join(f'<span><i style="background:{c}"></i>{n}</span>' for n, c in CATS)}</div>
  <div class="br7"><span>{icon("phone", 16)} Before self-service</span><div class="bar">{stack(BEF)}</div></div>
  <div class="br7"><span>{icon("monitor-smartphone", 16)} After</span><div class="bar">{stack(AFT)}</div></div>
  <div class="dl7">{"".join(f'<div><span>{n}</span><b class="mono {"dn" if a < b else "up"}">{"+" if a > b else "−"}{abs(a - b)} pts</b></div>' for (n, _), b, a in zip(CATS, BEF, AFT))}</div>
</div>
""",
    css=SHARED + """
.sb7{position:absolute;inset:0;padding:24px 30px;display:flex;flex-direction:column;gap:22px}
.lg7{display:flex;flex-wrap:wrap;gap:22px}.lg7 span{display:flex;align-items:center;gap:8px;font-size:15px;color:var(--mute)}.lg7 i{width:14px;height:14px;border-radius:4px}
.br7{display:flex;flex-direction:column;gap:8px}.br7>span{display:flex;align-items:center;gap:8px;font-size:16px;font-weight:700;color:var(--ink)}
.bar{display:flex;height:104px;border-radius:14px;overflow:hidden;gap:3px}
.bar i{display:flex;align-items:center;justify-content:center;font-style:normal}.bar b{font-size:18px;color:#fff}
.bar i:first-child b{color:#4b5470}
.dl7{margin-top:auto;display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.dl7 div{background:#f6f7fa;border-radius:12px;padding:10px 14px;display:flex;flex-direction:column;gap:4px}.dl7 span{font-size:13px;color:var(--mute)}
.dl7 b{font-size:20px}.dl7 .up{color:var(--green)}.dl7 .dn{color:var(--mute)}
""",
    foot="Illustrative split of rep time",
)

# ---------------------------------------------------------------- 8 Nova Core: portal + quote engine + DSR -> one order list
ORDS = [("SO-4471", "Acme Plant Services", "Portal", "g", "40 × 6205-2RS"), ("SO-4472", "Rao Engineering", "Quote", "p", "Custom kit · 12 lines"), ("SO-4473", "Kiran Fabricators", "Portal", "g", "200 × M10 hex bolt"), ("SO-4474", "Delta Pumps", "Sales room", "a", "Annual supply order")]
P(
    "nova-core-two-paths",
    "How Nova Core supports this transition",
    "Two ways to order, one platform behind them",
    "A portal with account pricing and live stock, plus the AI Quote Engine and Digital Sales Room for complex deals.",
    f"""
<div class="win pp8">
  <div class="wb"><i></i><i></i><i></i><span>Self-service portal · Acme Plant Services</span></div>
  <div class="ib8">
    <div class="ln8"><span>{SKU}</span><b class="mono">{rs(BRK[0][1])}</b></div>
    <div class="ch8">{"".join(f'<em class="chip {c}">{x}</em>' for x, c in [("Tier 2 price", "p"), ("Net 30", "p"), ("1,620 in stock", "g")])}</div>
    <div class="hs8">{icon("history", 15)} Last ordered {QTY} on 12 Nov · same price, no call</div>
    <div class="bt8">{icon("repeat", 16)} Reorder {QTY}</div>
  </div>
</div>
<div class="win qq8">
  <div class="wb"><i></i><i></i><i></i><span>AI Quote Engine · Digital Sales Room</span></div>
  <div class="ib8">
    <div class="ln8"><span>Custom kit · 12 lines</span><b>Rao Engineering</b></div>
    <div class="ch8">{"".join(f'<em class="chip {c}">{x}</em>' for x, c in [("Negotiated", "a"), ("Rep assisted", "p")])}</div>
    <div class="hs8">{icon("users", 15)} Shared in a sales room with 3 buyer contacts</div>
  </div>
</div>
<div class="ar8 a1">{icon("arrow-right", 26)}</div><div class="ar8 a2">{icon("arrow-right", 26)}</div>
<div class="win om8">
  <div class="wb"><i></i><i></i><i></i><span>Order management · one list</span></div>
  <div class="ob8">{"".join(f'<div class="or8"><b class="mono">{o}</b><span>{c}<small>{d}</small></span><em class="chip {t}">{ch}</em></div>' for o, c, ch, t, d in ORDS)}</div>
</div>
""",
    css=SHARED + """
.pp8,.qq8{position:absolute;left:0;width:620px;display:flex;flex-direction:column}
.pp8{top:0;height:282px}.qq8{bottom:0;height:218px}
.ib8{flex:1;padding:16px 22px;display:flex;flex-direction:column;gap:12px}
.ln8{display:flex;justify-content:space-between;align-items:center;font-size:19px;color:var(--ink);border-bottom:1px solid var(--line);padding-bottom:10px}.ln8 b{font-size:20px}
.ch8{display:flex;gap:8px}.ch8 .chip{font-style:normal;font-size:14px;padding:4px 12px}
.hs8{display:flex;align-items:center;gap:8px;font-size:15px;color:var(--mute)}
.bt8{margin-top:auto;display:flex;align-items:center;justify-content:center;gap:8px;background:var(--p600);color:#fff;font-size:17px;font-weight:700;border-radius:12px;padding:12px}
.ar8{position:absolute;left:640px;color:var(--p400)}.ar8.a1{top:128px}.ar8.a2{bottom:96px}
.om8{position:absolute;left:690px;right:0;top:0;bottom:0;display:flex;flex-direction:column}
.ob8{flex:1;padding:8px 22px;display:flex;flex-direction:column}
.or8{flex:1;display:flex;align-items:center;gap:16px;border-bottom:1px solid var(--line)}.or8:last-child{border-bottom:none}
.or8 b{font-size:16px;color:var(--ink);width:80px}.or8 span{display:flex;flex-direction:column;font-size:17px;color:var(--ink)}.or8 small{font-size:14px;color:var(--mute)}
.or8 .chip{margin-left:auto;font-style:normal;font-size:14px;padding:4px 12px}
""",
)
