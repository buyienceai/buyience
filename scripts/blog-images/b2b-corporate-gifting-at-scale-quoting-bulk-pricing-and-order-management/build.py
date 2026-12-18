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

# Shared illustrative numbers
QTY = 500
TIERS = [(50, 249, 1400), (250, 999, 1250), (1000, None, 1100)]
CLIENT_OFF = 4  # % contract rate for a repeat account
BASE = 1250
assert next(p for lo, hi, p in TIERS if lo <= QTY and (hi is None or QTY <= hi)) == BASE
CLIENT = round(BASE * (100 - CLIENT_OFF) / 100)
assert CLIENT == 1200
CUSTOM = [("Logo application", 45), ("Custom packaging", 60), ("Personalised card", 25)]
UNIT = BASE + sum(v for _, v in CUSTOM)
assert UNIT == 1380


def inr(v):
    s = str(v)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    return f"₹{s}"


assert inr(677500) == "₹6,77,500" and inr(1250) == "₹1,250"


# ---------------------------------------------------------------- 0 hero: one order fans out to 500 addresses
COLS, ROWS = 20, 25
assert COLS * ROWS == QTY
SP = 19
GY = 40
GX = 1000 - (COLS - 1) * SP
dots = ""
pal = ["#8662f2", "#a07cf5", "#c9b8fa", "#6d5df6", "#b39bf7"]
for r in range(ROWS):
    for c in range(COLS):
        dots += f'<circle cx="{GX + c * SP}" cy="{GY + r * SP}" r="6" fill="{pal[(r * 7 + c * 3) % 5]}"/>'
wires = ""
for k in range(ROWS):
    y = GY + k * SP
    wires += f'<path d="M 330 268 C 470 268, 480 {y}, {GX - 14} {y}" fill="none" stroke="#c9b8fa" stroke-width="1.6" opacity=".85"/>'
ATTR = [("pen-tool", "Branding per client", "Logo centred on the lid"), ("layers", "Price by quantity + client", f"{QTY} boxes · tier {inr(BASE)}"), ("calendar-check", "Lands on a fixed date", "Arrive by 11 Dec"), ("map-pin", "Hundreds of addresses", f"{QTY} recipients, 38 cities")]
attrs = "".join(f'<div class="at0"><div class="ic p">{icon(i, 20)}</div><div><b>{t}</b><span>{s}</span></div></div>' for i, t, s in ATTR)
P(
    "one-order-five-hundred-addresses",
    "Corporate gifting at scale",
    "One gift order is a small distribution run",
    "Custom branding, tiered pricing, a fixed date and hundreds of addresses, on every order.",
    f"""
<div class="lk0 card">
  <span class="tag sl">{icon("eye", 15)} From the outside</span>
  <div class="bx0">{icon("gift", 64)}</div>
  <b>Pick an item, add a logo, ship it</b>
  <div class="one0"><span>{icon("package", 16)} 1 box</span>{icon("arrow-right", 16)}<span>{icon("map-pin", 16)} 1 address</span></div>
</div>
<div class="ac0 card">
  <span class="tag p">{icon("network", 15)} What actually ships</span>
  <svg class="sv0" width="1040" height="520" viewBox="0 0 1040 520" style="position:absolute;left:0;top:0">{wires}{dots}</svg>
  <div class="od0"><div class="ic p">{icon("package", 22)}</div><div><b>Order SO-1207</b><span>{QTY} gift boxes · one client</span></div></div>
  <div class="ats">{attrs}</div>
  <div class="cnt0"><b class="mono">{QTY}</b><span>individual shipments</span></div>
</div>
""",
    css=SHARED + """
.lk0{position:absolute;left:0;top:0;bottom:0;width:360px;padding:22px 24px;display:flex;flex-direction:column;align-items:center;gap:18px}
.lk0 .tag{align-self:flex-start}
.bx0{margin-top:60px;width:150px;height:150px;border-radius:28px;background:#f1f2f6;color:#4b5470;display:flex;align-items:center;justify-content:center}
.lk0 b{font-size:20px;color:var(--ink);text-align:center}
.one0{display:flex;align-items:center;gap:10px;color:var(--faint)}.one0 span{display:flex;align-items:center;gap:6px;font-size:15px;font-weight:600;color:#4b5470;background:#f1f2f6;border-radius:999px;padding:6px 12px}
.ac0{position:absolute;left:384px;right:0;top:0;bottom:0;padding:22px 24px;overflow:hidden}
.ac0 .tag{position:relative}
.od0{position:absolute;left:24px;top:64px;width:300px;display:flex;align-items:center;gap:12px;background:var(--p50);border:1px solid var(--p200);border-radius:14px;padding:12px 14px}
.od0 b{display:block;font-size:18px;color:var(--ink)}.od0 span{font-size:14px;color:var(--mute)}
.ats{position:absolute;left:24px;top:150px;width:300px;display:flex;flex-direction:column;gap:10px}
.at0{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:8px 12px}
.at0 .ic{width:38px;height:38px;border-radius:10px}
.at0 b{display:block;font-size:15px;color:var(--ink)}.at0 span{font-size:13px;color:var(--mute)}
.cnt0{position:absolute;left:24px;bottom:14px;display:flex;align-items:baseline;gap:8px;background:#fff;padding:4px 10px;border-radius:10px}
.cnt0 b{font-size:26px;color:var(--p700)}.cnt0 span{font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 1 where operations break, along the order journey
STAGES = [("message-square", "Brief"), ("file-text", "Quote"), ("clipboard-check", "Order"), ("package", "Fulfil"), ("truck", "Deliver")]
track = "".join(f'<div class="sg1"><div class="ic sl">{icon(i, 20)}</div><b>{t}</b></div>' for k, (i, t) in enumerate(STAGES))
BRK = [
    (1, "Quote too slow", '<div class="mb1">' + "".join(f'<div class="rw1"><span>{a}</span><b class="mono">{b} h</b></div>' for a, b in [("Pull pricing", 16), ("Check stock, lead times", 20), ("Format proposal", 24)]) + '<div class="bar1"><i style="width:80%"><u>Decision window · 48 h</u></i></div><div class="bar1 bd"><i style="width:100%"><u>Quote ready · 60 h</u></i></div></div>', "Deal goes to the faster supplier"),
    (1, "Prices drift", f'<div class="pr1"><div><span>Client A · 480 · Rep 1</span><b class="mono">{inr(1190)}</b></div><div><span>Client B · 500 · Rep 2</span><b class="mono">{inr(1340)}</b></div><div><span>Client C · 450 · Rep 1</span><b class="mono">{inr(1260)}</b></div><p>{inr(150)} spread for the same box</p></div>', "Same quantity, worked out twice"),
    (2, "Specs get lost", '<div class="em1"><div><span>Brief · 500 boxes</span></div><div><span>Re: quote v2</span></div><div class="hl"><span>Re: Re: quote v2</span><i>“…logo centred on the lid, not the corner”</i></div></div><div class="od1"><span>Order SO-1207</span><b>Logo placement: —</b></div>', "Never reaches the order"),
    (3, "Shipping jams", '<div class="sh1">' + "".join(f'<i class="{"x" if k in (3, 9) else ""}"></i>' for k in range(48)) + "</div>", "500 rows tracked in a spreadsheet"),
    (4, "Peak season hits", '<div class="pk1">' + "".join(f'<i style="height:{h}%"></i>' for h in (14, 14, 22, 16, 14, 14, 14, 20, 20, 40, 82, 82)) + '</div><div class="mo1">' + "".join(f"<span>{m}</span>" for m in "JFMAMJJASOND") + "</div>", "Everything above, at once"),
]
brks = ""
for k, (at, t, mock, sub) in enumerate(BRK):
    brks += f'<div class="bk1 card"><div class="hd1"><span class="nb1">{k + 1}</span><b>{t}</b><em>{STAGES[at][1]}</em></div>{mock}<span class="sb1">{sub}</span></div>'
P(
    "where-gifting-operations-break",
    "Where corporate gifting operations break",
    "Five places a growing gifting business strains",
    "Each one is manageable at a few dozen clients. They show up together as volume grows.",
    f"""
<div class="tr1 card"><div class="ln1"></div>{track}</div>
<div class="bks">{brks}</div>
""",
    css=SHARED + """
.tr1{position:absolute;left:0;right:0;top:0;height:110px;padding:0 100px;display:flex;justify-content:space-between;align-items:center}
.ln1{position:absolute;left:130px;right:130px;top:41px;height:3px;background:#dde1ea}
.sg1{position:relative;display:flex;flex-direction:column;align-items:center;gap:6px;width:70px}
.sg1 .ic{width:46px;height:46px;border:3px solid #fff}.sg1 b{font-size:16px;color:var(--ink)}
.bks{position:absolute;left:0;right:0;top:132px;bottom:0;display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
.bk1{padding:16px 16px;display:flex;flex-direction:column;gap:12px;border-top:4px solid var(--red)}
.hd1{display:flex;align-items:center;gap:8px}.hd1 b{font-size:17px;color:var(--ink)}
.nb1{width:26px;height:26px;border-radius:8px;background:var(--red-bg);color:var(--red);font-size:14px;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}
.hd1 em{margin-left:auto;font-style:normal;font-size:12px;font-weight:700;color:var(--faint);text-transform:uppercase;letter-spacing:.06em}
.sb1{margin-top:auto;font-size:14px;font-weight:600;color:var(--red)}
.mb1{display:flex;flex-direction:column;gap:8px}
.rw1{display:flex;justify-content:space-between;font-size:14px;color:var(--mute);border-bottom:1px solid var(--line);padding-bottom:6px}.rw1 b{color:var(--ink)}
.bar1{height:30px;margin-top:4px}.bar1 i{display:flex;align-items:center;height:100%;background:var(--green-bg);border:1px solid var(--green-line);border-radius:8px;padding-left:10px}
.bar1 i{font-style:normal}.bar1 u{text-decoration:none;font-size:13px;font-weight:700;color:var(--green);white-space:nowrap}
.bar1.bd i{background:var(--red-bg);border-color:var(--red-line)}.bar1.bd u{color:var(--red)}
.pr1{display:flex;flex-direction:column;gap:8px}.pr1 div{display:flex;justify-content:space-between;align-items:center;background:#f6f7fa;border-radius:10px;padding:8px 10px}
.pr1 span{font-size:13px;color:var(--mute)}.pr1 b{font-size:16px;color:var(--ink)}
.pr1 p{margin:4px 0 0;font-size:14px;font-weight:700;color:var(--red);background:var(--red-bg);border-radius:8px;padding:6px 10px;text-align:center}
.em1{display:flex;flex-direction:column;gap:6px}.em1 div{background:#f6f7fa;border-radius:10px;padding:8px 10px;display:flex;flex-direction:column;gap:4px}
.em1 span{font-size:13px;font-weight:700;color:var(--mute)}.em1 i{font-size:14px;color:var(--body)}.em1 .hl{background:var(--amber-bg);border:1px dashed #e3c06e}
.od1{border:1px solid var(--line);border-radius:10px;padding:8px 10px;display:flex;flex-direction:column;gap:2px}.od1 span{font-size:13px;color:var(--mute)}.od1 b{font-size:15px;color:var(--red)}
.sh1{display:grid;grid-template-columns:repeat(6,1fr);gap:5px}.sh1 i{height:18px;border-radius:4px;background:#eef0f5}.sh1 i.x{background:var(--red-bg);border:1px solid var(--red-line)}
.mo1{display:flex;gap:4px;margin-top:-6px}.mo1 span{flex:1;text-align:center;font-size:11px;font-weight:700;color:var(--faint)}
.pk1{height:190px;display:flex;align-items:flex-end;gap:4px;border-bottom:2px solid #dde1ea}.pk1 i{flex:1;background:#dde1ea;border-radius:3px 3px 0 0}.pk1 i:nth-child(n+11){background:var(--red)}
""",
)

# ---------------------------------------------------------------- 2 quantity tiers + client rate, before/after consistency
PMAX = 1450
cols = ""
for lo, hi, pr in TIERS:
    rng = f"{lo}–{hi}" if hi else f"{lo:,}+"
    mid = lo == 250
    pin = f'<div class="pin2">{icon("map-pin", 15)} {QTY} boxes</div>' if mid else ""
    cl = f'<div class="cl2" style="bottom:{(CLIENT - 900) / (PMAX - 900) * 100:.1f}%"><span>Repeat client · −{CLIENT_OFF}% · {inr(CLIENT)}</span></div>' if mid else ""
    cols += f'<div class="tc2 {"on" if mid else ""}"><div class="bw2">{pin}<div class="br2" style="height:{(pr - 900) / (PMAX - 900) * 100:.1f}%"><b class="mono">{inr(pr)}</b></div>{cl}</div><span>{rng} units</span></div>'
BEFORE = [("Client A", 480, 1190), ("Client B", 500, 1340), ("Client C", 450, 1260)]
AFTER = [("Client A", 480, BASE, "Tier"), ("Client B", 500, CLIENT, "Tier + contract"), ("Client C", 450, BASE, "Tier")]
spread = max(p for *_, p in BEFORE) - min(p for *_, p in BEFORE)
assert spread == 150
bf = "".join(f'<div class="rw2"><span>{c} · {q}</span><b class="mono">{inr(p)}</b></div>' for c, q, p in BEFORE)
af = "".join(f'<div class="rw2"><span>{c} · {q}</span><em>{w}</em><b class="mono">{inr(p)}</b></div>' for c, q, p, w in AFTER)
P(
    "quantity-tiers-and-client-rates",
    "Building a quoting process that scales",
    "Tiers set in advance, client rates on top",
    "A price for 50, a better one for 250, better still for 1,000+, then the contract rate for repeat accounts.",
    f"""
<div class="ch2 card">
  <span class="tag p">{icon("layers", 15)} Gift box · price per unit</span>
  <div class="tcs">{cols}</div>
</div>
<div class="cm2">
  <div class="bx2 card bad"><span class="tag rd">{icon("calculator", 15)} Worked out by hand</span>{bf}<p class="sp2">{inr(spread)} apart for the same box</p></div>
  <div class="bx2 card ok"><span class="tag g">{icon("circle-check", 15)} From the tier table</span>{af}<p class="ok2">Any difference comes from a contract</p></div>
</div>
""",
    css=SHARED + """
.ch2{position:absolute;left:0;top:0;bottom:0;width:740px;padding:22px 24px;display:flex;flex-direction:column}
.tcs{flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:16px}
.tc2{display:flex;flex-direction:column;gap:10px}.tc2>span{text-align:center;font-size:16px;font-weight:600;color:var(--mute)}
.bw2{flex:1;position:relative;display:flex;flex-direction:column;justify-content:flex-end;border-bottom:2px solid #dde1ea}
.br2{background:var(--p100);border-radius:12px 12px 0 0;display:flex;justify-content:center;align-items:flex-end;padding-bottom:16px}.br2 b{font-size:22px;color:var(--p700)}
.tc2.on .br2{background:var(--p600)}.tc2.on .br2 b{color:#fff}
.pin2{position:absolute;top:0;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:6px;font-size:15px;font-weight:700;color:var(--p700);background:var(--p50);border:1px solid var(--p200);border-radius:999px;padding:5px 12px;white-space:nowrap}
.cl2{position:absolute;left:-10px;right:-10px;border-top:3px dashed var(--green)}
.cl2 span{position:absolute;left:50%;top:8px;transform:translateX(-50%);font-size:13px;font-weight:700;color:var(--green);background:#fff;border:1px solid var(--green-line);border-radius:8px;padding:3px 8px;white-space:nowrap}
.cm2{position:absolute;left:764px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:18px}
.bx2{flex:1;padding:18px 22px;display:flex;flex-direction:column;gap:8px}
.bx2.bad{border-top:4px solid var(--red)}.bx2.ok{border-top:4px solid var(--green)}
.rw2{display:flex;align-items:center;gap:10px;font-size:16px;color:var(--body);border-bottom:1px solid var(--line);padding:5px 0}
.rw2 b{margin-left:auto;font-size:17px;color:var(--ink)}.rw2 em{font-style:normal;font-size:13px;font-weight:600;color:var(--mute);background:#f1f2f6;border-radius:999px;padding:2px 10px}
.sp2,.ok2{margin:auto 0 0;font-size:15px;font-weight:700}.sp2{color:var(--red)}.ok2{color:var(--green)}
""",
)

# ---------------------------------------------------------------- 3 price customisation as separate lines
DROP = "Personalised card"
NEW_UNIT = UNIT - dict(CUSTOM)[DROP]
assert NEW_UNIT == 1355
lines = f'<div class="ln3 base"><span>{icon("gift", 16)} Gift box · tier 250–999</span><b class="mono">{inr(BASE)}</b></div>'
for n, v in CUSTOM:
    lines += f'<div class="ln3 {"off" if n == DROP else ""}"><span>{icon("plus", 16)} {n}</span><i class="tg3"></i><b class="mono">{inr(v)}</b></div>'
segs = f'<i style="flex:{BASE};background:var(--p300)"></i>' + "".join(f'<i style="flex:{v};background:{c}" class="{"off" if n == DROP else ""}"></i>' for (n, v), c in zip(CUSTOM, ["#8662f2", "#6d5df6", "#c847e9"]))
P(
    "price-customisation-separately",
    "Separate base pricing from customisation",
    "Price the logo, packaging and card as their own lines",
    "When the client changes one requirement, one line changes. Nothing has to be worked back out.",
    f"""
<div class="bl3 card">
  <span class="tag a">{icon("circle-help", 15)} One blended number</span>
  <div class="qq3"><span>Branded gift box</span><b class="mono">{QTY} × {inr(UNIT)}</b></div>
  <div class="msg3 cl"><i>CL</i><p>Can we drop the personalised card? What's the new price?</p></div>
  <div class="msg3 rp"><i>RP</i><p>Let me check how we got to {inr(UNIT)}…</p></div>
  <div class="eq3"><b class="mono">{inr(UNIT)}</b><span>=</span>{"".join('<i>?</i>' for _ in range(4))}</div>
  <div class="tl3"><div><span>Client asks</span><b>Mon 10:00</b></div><i></i><div><span>New price sent</span><b>Tue 16:00</b></div></div>
  <div class="hk3">{icon("hourglass", 16)} Re-derived by hand, a day later</div>
</div>
<div class="win it3">
  <div class="wb"><i></i><i></i><i></i><span>Quote Q-2210 · {QTY} units</span></div>
  <div class="bd3">
    {lines}
    <div class="sg3">{segs}</div>
    <div class="lg3">{"".join(f'<span><i style="background:{c}"></i>{n}</span>' for n, c in [("Base", "var(--p300)"), ("Logo", "#8662f2"), ("Packaging", "#6d5df6"), ("Card", "#c847e9")])}</div>
    <div class="ev3">{icon("message-square", 16)} Client drops the personalised card: one line switched off, total updates</div>
    <div class="tt3"><div><span>Was</span><b class="mono">{inr(UNIT)}</b></div>{icon("arrow-right", 20)}<div class="nw"><span>Now, per unit</span><b class="mono">{inr(NEW_UNIT)}</b></div><div class="nw"><span>Order total</span><b class="mono">{inr(NEW_UNIT * QTY)}</b></div></div>
  </div>
</div>
""",
    css=SHARED + """
.bl3{position:absolute;left:0;top:0;bottom:0;width:520px;padding:22px 24px;display:flex;flex-direction:column;gap:14px;border-top:4px solid var(--amber)}
.qq3{display:flex;justify-content:space-between;align-items:center;background:#f6f7fa;border-radius:12px;padding:14px 16px}.qq3 span{font-size:18px;color:var(--ink)}.qq3 b{font-size:20px;color:var(--ink)}
.msg3{display:flex;gap:10px;align-items:flex-start}.msg3 i{width:32px;height:32px;border-radius:50%;flex:none;font-style:normal;font-size:12px;font-weight:800;display:flex;align-items:center;justify-content:center}
.msg3 p{margin:0;font-size:15px;color:var(--body);background:#f6f7fa;border-radius:12px;padding:10px 12px}
.msg3.cl i{background:#fdeaf3;color:#c2417b}.msg3.rp i{background:var(--p100);color:var(--p700)}.msg3.rp p{background:var(--amber-bg)}
.tl3{margin-top:auto;display:flex;align-items:center;gap:10px}.tl3 div{display:flex;flex-direction:column;gap:2px;background:#f6f7fa;border-radius:10px;padding:8px 12px}.tl3 span{font-size:13px;color:var(--mute)}.tl3 b{font-size:16px;color:var(--ink)}
.tl3 i{flex:1;height:0;border-top:2px dashed #e3c06e}
.hk3{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:700;color:var(--amber)}
.it3{position:absolute;left:546px;right:0;top:0;bottom:0;display:flex;flex-direction:column}
.bd3{flex:1;padding:16px 24px;display:flex;flex-direction:column;gap:10px}
.ln3{display:flex;align-items:center;gap:12px;font-size:17px;color:var(--ink);border-bottom:1px solid var(--line);padding:6px 0}
.ln3 span{display:flex;align-items:center;gap:8px}.ln3 span svg{color:var(--p600)}.ln3 b{margin-left:auto;font-size:18px}
.ln3.base{font-weight:700}
.tg3{margin-left:auto;width:38px;height:22px;border-radius:999px;background:var(--p600);position:relative}.tg3::after{content:"";position:absolute;right:3px;top:3px;width:16px;height:16px;border-radius:50%;background:#fff}
.ln3 .tg3+b{margin-left:0;min-width:70px;text-align:right}
.ln3.off{color:var(--faint)}.ln3.off b{text-decoration:line-through}.ln3.off .tg3{background:#dde1ea}.ln3.off .tg3::after{right:auto;left:3px}
.lg3{display:flex;gap:16px}.lg3 span{display:flex;align-items:center;gap:6px;font-size:13px;color:var(--mute)}.lg3 i{width:12px;height:12px;border-radius:3px}
.ev3{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:var(--p700);background:var(--p50);border-radius:10px;padding:8px 12px;width:fit-content}
.eq3{display:flex;align-items:center;gap:8px;color:var(--faint)}.eq3 b{font-size:20px;color:var(--ink)}.eq3 i{font-style:normal;width:46px;height:40px;border:2px dashed #e3c06e;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:800;color:var(--amber)}
.sg3{display:flex;height:22px;border-radius:8px;overflow:hidden;gap:2px;margin-top:4px}.sg3 i.off{opacity:.18}
.tt3{margin-top:auto;display:flex;align-items:center;gap:16px;color:var(--faint)}
.tt3 div{display:flex;flex-direction:column;gap:2px;background:#f6f7fa;border-radius:12px;padding:10px 16px}.tt3 span{font-size:13px;color:var(--mute)}
.tt3 b{font-size:20px;color:var(--faint);text-decoration:line-through}.tt3 .nw{background:var(--green-bg);border:1px solid var(--green-line)}.tt3 .nw b{color:var(--green);text-decoration:none}
""",
    foot="Illustrative example · prices per unit",
)

# ---------------------------------------------------------------- 4 spec travels quote -> order -> pick list
SPEC = [("pen-tool", "Logo", "Centred on the lid"), ("calendar-check", "Ship by", "4 Dec · arrive by 11 Dec"), ("users", "Recipients", f"List v2 · {QTY}"), ("triangle-alert", "Exceptions", "3 removed · 2 addresses fixed")]
spec = "".join(f'<div class="sp4"><span>{icon(i, 15)} {a}</span><b>{b}</b></div>' for i, a, b in SPEC)
PAN = [
    ("file-text", "Quote Q-2210", "Sales", f'<div class="tp4"><span>Gift box + 3 customisation lines</span><em class="chip g">Accepted</em></div>'),
    ("clipboard-check", "Order SO-1207", "Operations", '<div class="tp4"><span>Created from the quote, nothing re-typed</span><em class="chip p">Confirmed</em></div>'),
    ("package", "Pick & pack list", "Warehouse", f'<div class="tp4"><span>Pack {QTY} · check lid logo</span><em class="chip a">Ready 1 Dec</em></div>'),
]
pans = ""
for k, (i, t, who, top) in enumerate(PAN):
    if k:
        pans += f'<div class="ar4">{icon("arrow-right", 24)}</div>'
    pans += f'<div class="win pn4"><div class="wb"><i></i><i></i><i></i><span>{t}</span></div><div class="pb4"><span class="tag sl">{icon(i, 14)} {who}</span>{top}<div class="spc">{spec}</div></div></div>'
P(
    "spec-travels-to-fulfilment",
    "Handling custom and bulk orders without losing details",
    "The same spec, from quote to packing table",
    "Customisation, ship-by date and recipient exceptions are fields that travel with the order, not an email to re-read.",
    f'<div class="pns">{pans}</div><div class="ok4">{icon("circle-check", 18)} Recipient exceptions settled at intake, before anything ships</div>',
    css=SHARED + """
.pns{position:absolute;left:0;right:0;top:0;bottom:64px;display:flex;align-items:stretch;gap:10px}
.pn4{flex:1;display:flex;flex-direction:column}.ar4{display:flex;align-items:center;color:var(--p400)}
.pb4{flex:1;padding:14px 18px;display:flex;flex-direction:column;gap:10px}
.tp4{display:flex;flex-direction:column;gap:8px}.tp4 span{font-size:16px;color:var(--body)}.tp4 .chip{font-style:normal;font-size:14px;padding:4px 10px}
.spc{margin-top:auto;border-left:4px solid var(--p600);background:var(--p50);border-radius:0 12px 12px 0;padding:6px 14px}
.sp4{display:flex;flex-direction:column;gap:2px;padding:7px 0;border-bottom:1px solid var(--p100)}.sp4:last-child{border-bottom:none}
.sp4 span{display:flex;align-items:center;gap:6px;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--p700)}.sp4 b{font-size:16px;color:var(--ink)}
.ok4{position:absolute;left:0;right:0;bottom:0;height:48px;display:flex;align-items:center;justify-content:center;gap:8px;font-size:17px;font-weight:600;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:12px}
""",
)

# ---------------------------------------------------------------- 5 seasonal concentration vs a flat average
SHARE = [4, 4, 7, 5, 4, 4, 4, 6, 6, 12, 22, 22]
assert sum(SHARE) == 100
PEAK = SHARE[10] + SHARE[11]
AVG = 100 / 12
bars = ""
for k, (m, v) in enumerate(zip("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), SHARE)):
    bars += f'<div class="mb5 {"pk" if k >= 10 else ""}"><b class="mono">{v}%</b><i style="height:{v / 25 * 100:.1f}%"></i><span>{m}</span></div>'
P(
    "seasonal-concentration",
    "Plan inventory against the season",
    "Plan for the peak, not the average",
    f"When {PEAK}% of the year's orders land in about eight weeks, a flat monthly plan runs short exactly when it matters.",
    f"""
<div class="ch5 card">
  <span class="tag p">{icon("chart-column", 15)} Share of annual gift orders by month</span>
  <div class="pl5">
    <div class="win5"><span>{icon("snowflake", 14)} Year-end window · {PEAK}%</span></div>
    <div class="av5" style="bottom:calc(34px + {AVG / 25:.4f} * (100% - 34px))"><span>Flat average · {AVG:.1f}% a month</span></div>
    {bars}
  </div>
</div>
<div class="pn5">
  <div class="card bad5"><span class="tag rd">{icon("circle-x", 15)} Flat plan</span><div class="cmp5"><div><span>November plan</span><b class="mono">{AVG:.1f}%</b></div><div><span>November demand</span><b class="mono">{SHARE[10]}%</b></div></div><div class="mc5">{"".join(f'<div><i style="height:{v / 25 * 100:.0f}%"></i><span>{m}</span></div>' for m, v in zip(("Oct", "Nov", "Dec"), SHARE[9:]))}<u style="bottom:calc(18px + {AVG / 25:.3f} * (100% - 18px))"></u></div><p>Stock and packers sized for a normal month</p></div>
  <div class="card ok5"><span class="tag g">{icon("circle-check", 15)} Seasonal plan</span><div class="cmp5"><div><span>Stock built by</span><b>End of Oct</b></div><div><span>Extra packers</span><b>Nov–Dec</b></div></div><div class="mc5 ok">{"".join(f'<div><i style="height:{v / 25 * 100:.0f}%"></i><b style="bottom:calc(18px + {v / 25:.3f} * (100% - 18px))"></b><span>{m}</span></div>' for m, v in zip(("Oct", "Nov", "Dec"), SHARE[9:]))}</div><p>Inventory and staffing follow the curve</p></div>
</div>
""",
    css=SHARED + """
.ch5{position:absolute;left:0;top:0;bottom:0;width:900px;padding:22px 24px;display:flex;flex-direction:column}
.pl5{flex:1;position:relative;display:flex;gap:12px;margin-top:44px}
.mb5{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px;position:relative}
.mb5 i{width:100%;background:#dde1ea;border-radius:8px 8px 0 0;max-height:calc(100% - 60px)}.mb5.pk i{background:var(--p600)}
.mb5 b{font-size:14px;color:var(--mute);background:#fff;padding:0 4px;border-radius:4px;position:relative;z-index:3}.mb5.pk b{color:var(--p700);font-size:16px}
.mb5 span{height:22px;font-size:14px;font-weight:600;color:var(--mute)}
.win5{position:absolute;right:-6px;top:-6px;bottom:28px;width:calc(2 * (100% - 132px) / 12 + 24px);background:var(--p50);border:1px dashed var(--p300);border-radius:12px}
.win5 span{position:absolute;top:-30px;right:0;display:flex;align-items:center;gap:6px;font-size:13px;font-weight:700;color:var(--p700);white-space:nowrap}
.av5{position:absolute;left:0;right:0;border-top:2px dashed var(--ink);z-index:2}
.av5 span{position:absolute;left:300px;top:-28px;font-size:13px;font-weight:700;color:var(--ink);background:#fff;padding:2px 6px;border-radius:6px}
.pn5{position:absolute;left:924px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:18px}
.pn5>div{flex:1;padding:16px 20px;display:flex;flex-direction:column;gap:10px}
.bad5{border-top:4px solid var(--red)}.ok5{border-top:4px solid var(--green)}
.cmp5{display:grid;grid-template-columns:1fr 1fr;gap:10px}.cmp5 div{background:#f6f7fa;border-radius:10px;padding:6px 12px;display:flex;flex-direction:column;gap:2px}
.cmp5 span{font-size:13px;color:var(--mute)}.cmp5 b{font-size:20px;color:var(--ink)}.bad5 .cmp5 div:last-child b{color:var(--red)}
.mc5{flex:none;height:66px;position:relative;display:flex;gap:10px}
.mc5 div{flex:1;position:relative;display:flex;flex-direction:column;justify-content:flex-end}
.mc5 i{display:block;background:#dde1ea;border-radius:6px 6px 0 0;max-height:calc(100% - 18px)}.mc5 span{height:18px;text-align:center;font-size:12px;font-weight:600;color:var(--mute)}
.mc5 u{position:absolute;left:0;right:0;border-top:2px dashed var(--red)}
.mc5 div b{position:absolute;left:-4px;right:-4px;border-top:2px dashed var(--green)}
.pn5 p{margin:0;font-size:15px;color:var(--body)}
""",
    foot="Illustrative split of annual volume",
)

# ---------------------------------------------------------------- 6 reserve stock while quoting (available to promise)
ON_HAND, QA, QB = 800, 500, 400
ATP = ON_HAND - QA
SHORT = QA + QB - ON_HAND
assert ATP == 300 and SHORT == 100
SC6 = 1000 / (ON_HAND + SHORT + 20)
P(
    "reserve-stock-while-quoting",
    "Track available-to-promise as you quote",
    "A quote in negotiation should hold its stock",
    "Otherwise a second large quote promises the same bottles, and both clients say yes.",
    f"""
<div class="rw6 card bad">
  <div class="hd6"><span class="tag rd">{icon("circle-x", 15)} Stock counted only after confirmation</span><em class="chip rd">{SHORT} short in December</em></div>
  <div class="trk6"><div class="oh6" style="width:{ON_HAND * SC6:.0f}px"><span>{ON_HAND} on hand</span></div>
    <div class="sg6 a" style="left:0;width:{QA * SC6:.0f}px;top:52px"><b>Quote A · Halden · {QA}</b><span>negotiating, not held</span></div>
    <div class="sg6 b" style="left:{QA * SC6 - 0:.0f}px;width:{QB * SC6:.0f}px;top:52px"><b>Quote B · Corvel · {QB}</b><span>saw {ON_HAND} available</span></div>
    <div class="ov6" style="left:{ON_HAND * SC6:.0f}px;width:{SHORT * SC6:.0f}px"><b>{SHORT} over</b></div>
    <div class="fl6 bd" style="left:{(ON_HAND + SHORT) * SC6 + 24:.0f}px">{icon("triangle-alert", 16)} Both say yes: {QA + QB} promised against {ON_HAND}</div>
  </div>
</div>
<div class="rw6 card ok">
  <div class="hd6"><span class="tag g">{icon("circle-check", 15)} Stock held while quoting</span><em class="chip g">Flagged before quoting</em></div>
  <div class="trk6"><div class="oh6" style="width:{ON_HAND * SC6:.0f}px"><span>{ON_HAND} on hand</span></div>
    <div class="sg6 hold" style="left:0;width:{QA * SC6:.0f}px;top:52px"><b>Quote A · {QA} held</b><span>soft reservation</span></div>
    <div class="sg6 atp" style="left:{QA * SC6:.0f}px;width:{ATP * SC6:.0f}px;top:52px"><b>{ATP} available to promise</b><span>what Quote B sees</span></div>
    <div class="fl6" style="left:{ON_HAND * SC6 + 24:.0f}px">{icon("flag", 16)} Quote B needs {QB}: offer {ATP} now, {SHORT} after restock</div>
  </div>
</div>
""",
    css=SHARED + """
.rw6{position:absolute;left:0;right:0;height:242px;padding:18px 24px}
.rw6.bad{top:0;border-left:4px solid var(--red)}.rw6.ok{bottom:0;border-left:4px solid var(--green)}
.hd6{display:flex;align-items:center;gap:14px}.hd6 .chip{font-style:normal;font-size:14px;padding:4px 12px}
.trk6{position:relative;margin-top:16px;height:150px}
.oh6{position:absolute;left:0;top:0;height:40px;border:2px solid #c3c8d6;border-radius:10px;background:#f6f7fa;display:flex;align-items:center;padding-left:12px}
.oh6 span{font-size:15px;font-weight:700;color:#4b5470}
.sg6{position:absolute;height:84px;border-radius:12px;padding:10px 14px;display:flex;flex-direction:column;gap:4px;box-sizing:border-box;border:2px solid transparent}
.sg6 b{font-size:16px;color:var(--ink)}.sg6 span{font-size:14px;color:var(--mute)}
.sg6.a{background:var(--p100)}.sg6.b{background:#fdeaf3;border-left:2px solid #fff}
.sg6.hold{background:repeating-linear-gradient(135deg,var(--p100) 0 10px,#f3f1fd 10px 20px);border-color:var(--p300)}
.sg6.atp{background:var(--green-bg);border-color:var(--green-line)}
.ov6{position:absolute;top:52px;height:84px;border:2px dashed var(--red);border-radius:12px;background:var(--red-bg)}
.ov6 b{position:absolute;left:0;right:0;bottom:10px;text-align:center;font-size:14px;color:var(--red)}
.fl6.bd{color:var(--red);background:var(--red-bg);border-color:var(--red-line)}
.fl6{position:absolute;top:60px;right:0;display:flex;align-items:flex-start;gap:8px;font-size:15px;font-weight:600;color:var(--amber);background:var(--amber-bg);border:1px solid #f3dc9b;border-radius:12px;padding:10px 12px}
""",
)

# ---------------------------------------------------------------- 7 multi-recipient fulfilment board
DELIV, TRANS, UNDEL = 471, 23, 6
assert DELIV + TRANS + UNDEL == QTY
KPI = [("map-pin-check", "Addresses validated", f"{QTY}", "4 fixed at intake", "p"), ("circle-check", "Delivered", f"{DELIV}", f"{DELIV / QTY:.0%} of recipients", "g"), ("truck", "In transit", f"{TRANS}", "Tracked one by one", "sl"), ("rotate-ccw", "Undeliverable", f"{UNDEL}", "In the re-ship queue", "rd")]
kpis = "".join(f'<div class="kp7"><div class="ic {c}">{icon(i, 20)}</div><div><span>{a}</span><b class="mono">{b}</b><em>{s}</em></div></div>' for i, a, b, s, c in KPI)
REC = [("Ananya R.", "Pune", "BLR-58213", "Delivered", "g"), ("Karan M.", "Delhi", "DEL-77104", "Delivered", "g"), ("Sara T.", "Kochi", "BLR-58260", "In transit", "sl"), ("Vikram S.", "Jaipur", "DEL-77132", "Moved office", "rd"), ("Meera P.", "Mumbai", "BLR-58301", "Delivered", "g")]
rec = "".join(f'<div class="tr7"><b>{n}</b><span>{c}</span><span class="mono">{t}</span><em class="chip {k}">{s}</em></div>' for n, c, t, s, k in REC)
P(
    "multi-recipient-fulfilment",
    "Multi-recipient shipping is its own workflow",
    "One order, 500 parcels, each tracked",
    "Validate addresses up front, track every recipient and run undeliverables as a defined re-ship process.",
    f"""
<div class="win bd7">
  <div class="wb"><i></i><i></i><i></i><span>Order SO-1207 · {QTY} recipients · arrive by 11 Dec</span></div>
  <div class="bb7">
    <div class="kps">{kpis}</div>
    <div class="pg7"><i style="flex:{DELIV};background:var(--green)"></i><i style="flex:{TRANS};background:#9aa3bb"></i><i style="flex:{UNDEL};background:var(--red)"></i></div>
    <div class="tb7"><div class="th7"><span>Recipient</span><span>City</span><span>Tracking</span><span>Status</span></div>{rec}</div>
  </div>
</div>
""",
    css=SHARED + """
.bd7{position:absolute;inset:0;display:flex;flex-direction:column}
.bb7{flex:1;padding:16px 24px;display:flex;flex-direction:column;gap:14px}
.kps{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.kp7{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:14px;padding:12px 14px}
.kp7 .ic{width:42px;height:42px;border-radius:12px}
.kp7 span{display:block;font-size:13px;color:var(--mute)}.kp7 b{display:block;font-size:26px;color:var(--ink);line-height:1.15}.kp7 em{font-style:normal;font-size:13px;color:var(--faint)}
.pg7{display:flex;height:12px;border-radius:999px;overflow:hidden;gap:2px}
.tb7{flex:1;display:flex;flex-direction:column}
.th7,.tr7{display:grid;grid-template-columns:1.2fr 1fr 1.2fr 1fr;align-items:center;padding:0 6px}
.th7{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint);padding-bottom:6px;border-bottom:1px solid var(--line)}
.tr7{flex:1;border-bottom:1px solid var(--line);font-size:15px;color:var(--body)}.tr7:last-child{border-bottom:none}.tr7 b{color:var(--ink)}
.tr7 .chip{font-style:normal;font-size:13px;padding:3px 10px}
""",
)

# ---------------------------------------------------------------- 8 Nova Core: one system quote to delivery
QL = [("Gift box · 250–999 tier, Halden contract −4%", CLIENT)] + CUSTOM
unit8 = sum(v for _, v in QL)
assert unit8 == 1330
ql = "".join(f'<div class="ql8"><span>{n}</span><b class="mono">{QTY} × {inr(v)}</b></div>' for n, v in QL)
P(
    "nova-core-quote-to-delivery",
    "How Nova Core supports corporate gifting",
    "One system from quote to the last parcel",
    "Tiers, client rates and customisation lines price themselves. Stock, spec and recipients carry through to fulfilment.",
    f"""
<div class="win qt8">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · CPQ · Quote Q-2210 · Halden</span></div>
  <div class="qb8">
    <div class="au8">{icon("sparkles", 15)} Tier, client rate and customisation applied automatically</div>
    <div class="ti8">{"".join(f'<span class="{"on" if lo == 250 else ""}">{lo}–{hi} · {inr(pr)}</span>' if hi else f'<span>{lo:,}+ · {inr(pr)}</span>' for lo, hi, pr in TIERS)}</div>
    {ql}
    <div class="at8">{icon("warehouse", 16)} 580 available to promise · Bengaluru 320 · Delhi 260</div>
    <div class="tt8"><span>Per unit {inr(unit8)}</span><b class="mono">{inr(unit8 * QTY)}</b></div>
  </div>
</div>
<div class="ar8">{icon("arrow-right", 26)}</div>
<div class="win od8">
  <div class="wb"><i></i><i></i><i></i><span>Order SO-1207</span></div>
  <div class="ob8">
    {"".join(f'<div class="kv8"><span>{a}</span><b>{b}</b></div>' for a, b in [("Ship by", "4 Dec · arrive by 11 Dec"), ("Logo", "Centred on the lid"), ("Recipients", f"List v2 · {QTY}"), ("Packaging", "Custom box + personalised card"), ("Exceptions", "3 removed · 2 addresses fixed"), ("Fulfilment", "Multi-recipient")])}
    <div class="pg8"><div><span>Delivered</span><b class="mono">{DELIV} / {QTY}</b></div><div class="bar8"><i style="width:{DELIV / QTY * 100:.1f}%"></i></div></div>
  </div>
</div>
""",
    css=SHARED + """
.qt8{position:absolute;left:0;top:0;bottom:0;width:820px;display:flex;flex-direction:column}
.qb8{flex:1;padding:16px 24px;display:flex;flex-direction:column;gap:9px}
.au8{font-style:normal;display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:#a0359c;background:#fbeefb;border:1px solid #f1cdf0;border-radius:10px;padding:8px 12px;width:fit-content}
.ti8{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.ti8 span{text-align:center;font-size:14px;font-weight:600;color:var(--mute);background:#f6f7fa;border-radius:8px;padding:6px 0}.ti8 .on{background:var(--p600);color:#fff}
.ql8{display:flex;justify-content:space-between;font-size:17px;color:var(--ink);border-bottom:1px solid var(--line);padding:6px 0}.ql8 b{font-size:17px}
.at8{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:10px;padding:8px 12px;width:fit-content}
.tt8{margin-top:auto;display:flex;justify-content:space-between;align-items:baseline;border-top:2px solid var(--ink);padding-top:10px}.tt8 span{font-size:16px;color:var(--mute)}.tt8 b{font-size:26px;color:var(--ink)}
.ar8{position:absolute;left:832px;top:236px;color:var(--p400)}
.od8{position:absolute;left:876px;right:0;top:0;bottom:0;display:flex;flex-direction:column}
.ob8{flex:1;padding:12px 22px;display:flex;flex-direction:column;gap:7px}
.kv8{display:flex;flex-direction:column;gap:1px;border-bottom:1px solid var(--line);padding-bottom:6px}.kv8 span{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint)}.kv8 b{font-size:17px;color:var(--ink)}
.pg8{margin-top:auto;display:flex;flex-direction:column;gap:6px}.pg8>div:first-child{display:flex;justify-content:space-between;font-size:15px;color:var(--mute)}.pg8 b{color:var(--green)}
.bar8{height:12px;border-radius:999px;background:#eef0f5;overflow:hidden}.bar8 i{display:block;height:100%;background:var(--green)}
""",
)
