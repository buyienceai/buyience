import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# One illustrative deal throughout: quote Q-3107 for Kaveri Tools, line 2 = 600 × M12 hex bolt.
# Cost ₹3.30, margin floor 15% → floor price ₹3.88. Rounds: ₹4.10 → counter ₹3.70 → ₹3.95 → ₹3.90 accepted.
COST, FLOOR = 3.30, 0.15
FLOOR_PRICE = round(COST / (1 - FLOOR), 2)
M = lambda p: (p - COST) / p * 100  # noqa: E731
assert FLOOR_PRICE == 3.88 and round(M(3.90), 1) == 15.4 and round(M(3.70), 1) == 10.8 and round(M(3.95), 1) == 16.5 and round(M(4.10), 1) == 19.5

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
.av{width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:800;flex:none;color:#fff}
.av.b{background:#e0793a}.av.sv{background:var(--p700)}.av.g2{background:#3b9c86}.av.y{background:#c28a12}
"""

# ---------------------------------------------------------------- 0 hero: the deal moves from an inbox into one room
scatter = [
    ("mail", "RE: RE: FW: Quote", 10, 46, -4),
    ("file-text", "Quote_rev2.pdf", 170, 124, 5),
    ("file-text", "Quote_rev4_FINAL.pdf", 0, 204, -3),
    ("phone", "Call: \"we'll absorb freight\"", 120, 286, 4),
    ("message-square", "Text: can you do 3.70?", 10, 368, -5),
    ("file-text", "Specs_v1.pdf", 210, 450, 3),
]
sc = "".join(
    f'<div class="bit" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{icon(i, 18)}<span>{t}</span></div>' for i, t, x, y, r in scatter
)
funnel = "".join(
    f'<path d="M{x + 250} {y + 22} C520 {y + 22} 470 260 560 260" stroke="#c9b8fa" stroke-width="2.5" fill="none" stroke-dasharray="6 6"/>'
    for _, _, x, y, _ in scatter
)
P(
    "one-room-not-an-inbox",
    "Digital sales room (DSR)",
    "The deal lives in one room, not an inbox",
    "One current quote, one negotiation history, both sides looking at the same thing.",
    f"""
<span class="tag rd" style="position:absolute;left:0;top:-6px">{icon("inbox", 15)} Before: scattered across</span>
{sc}
<svg class="fn" width="600" height="520" viewBox="0 0 600 520">{funnel}<circle cx="560" cy="260" r="8" fill="#6d5df6"/></svg>
<div class="room win">
  <div class="wb"><i></i><i></i><i></i><span>Deal room · Kaveri Tools · Q-3107</span><em class="live">{icon("radio", 13)} Both online</em></div>
  <div class="rb">
    <div class="ppl"><div class="pp"><div class="av sv">AR</div><small>Seller</small></div><div class="pp"><div class="av b">MK</div><small>Buyer</small></div></div>
    <div class="cur"><span class="cv">{icon("badge-check", 16)} Current version · Rev 4</span>
      <div class="ln"><b>600 × M12 hex bolt</b><span class="mono">₹3.90</span></div>
      <div class="ln"><b>Freight</b><span>Absorbed by seller</span></div>
      <div class="ln"><b>Payment terms</b><span>Net 45</span></div>
    </div>
    <div class="hist">{icon("history", 15)} Rev 1 → Rev 4 kept, each with its reason</div>
  </div>
</div>
""",
    css=SHARED + """
.bit{position:absolute;width:250px;height:44px;display:flex;align-items:center;gap:9px;background:#fff;border:1px solid #dde1ea;border-radius:10px;padding:0 12px;font-size:15px;color:#4b5470;box-shadow:0 4px 10px rgba(27,19,64,.06);white-space:nowrap}
.bit span{color:var(--ink);font-weight:600;overflow:hidden;text-overflow:ellipsis}
.fn{position:absolute;left:0;top:0}
.room{position:absolute;left:600px;right:0;top:0;bottom:0;border:2px solid var(--p300)}
.live{margin-left:auto;font-style:normal;display:flex;gap:5px;align-items:center;font-size:13px;font-weight:700;color:var(--green)}
.rb{padding:20px 24px;display:flex;flex-direction:column;gap:16px;height:calc(100% - 42px)}
.ppl{display:flex;gap:18px}
.pp{display:flex;align-items:center;gap:10px}.pp small{font-size:15px;color:var(--mute);font-weight:600}
.cur{flex:1;border:2px solid var(--p200);border-radius:16px;padding:14px 18px;display:flex;flex-direction:column;gap:10px;background:var(--p50)}
.cv{display:flex;gap:6px;align-items:center;font-size:14px;font-weight:700;color:var(--p700)}
.ln{flex:1;display:flex;align-items:center;justify-content:space-between;background:#fff;border:1px solid var(--line);border-radius:12px;padding:0 16px}
.ln b{font-size:18px;color:var(--ink)}.ln span{font-size:18px;font-weight:700;color:var(--ink)}
.hist{display:flex;gap:8px;align-items:center;font-size:15px;font-weight:600;color:#4b5470}
""",
)

# ---------------------------------------------------------------- 1 the scattered deal: four failures in an inbox
mails = [
    ("MK", "b", "Mohan K · Kaveri Tools", "Going with the rev 2 price, ₹4.10?", "Mon", "version"),
    ("AR", "sv", "Anil R · You", "Attached rev 4, ₹3.95 with freight", "Tue", ""),
    ("MK", "b", "Mohan K · Kaveri Tools", "Re: as agreed on the call…", "Wed", "concession"),
    ("AR", "sv", "Anil R · You", "Following up on the quote", "Thu", "stall"),
    ("PS", "g2", "Priya S · You (covering)", "Fwd: can anyone find the latest?", "+6 days", "rebuild"),
]
rows = "".join(
    f'<div class="ml"><div class="av {c}">{a}</div><div class="mt"><b>{n}</b><span>{t}</span></div><small>{d}</small>{f"<i class=dotc></i>" if k else ""}</div>'
    for a, c, n, t, d, k in mails
)
fails = [
    ("files", "Version confusion", "Buyer cites rev 2 while the seller works from rev 4"),
    ("phone-off", "Lost concession", "Freight absorbed on a call; nobody wrote it down"),
    ("hourglass", "Invisible stall", "Quiet for days: comparing, waiting on approval or gone?"),
    ("user-x", "Rebuild cost", "Rep on leave; the history is someone's inbox"),
]
fc = "".join(
    f'<div class="fl"><div class="ic rd">{icon(i, 22)}</div><div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in fails
)
P(
    "the-scattered-deal",
    "What problem a DSR solves",
    "Four ways an emailed deal goes wrong",
    "A quote, revisions, a call, a counter and new terms, spread across threads and attachments.",
    f"""
<div class="win ib">
  <div class="wb"><i></i><i></i><i></i><span>Inbox · Quote for Kaveri Tools (14)</span></div>
  {rows}
</div>
<svg class="lk" width="120" height="520" viewBox="0 0 120 520">
  {"".join(f'<path d="M0 {y1} C60 {y1} 60 {y2} 120 {y2}" stroke="#f3a5a8" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/>' for y1, y2 in [(89, 60), (279, 193), (374, 326), (469, 459)])}
</svg>
<div class="fs">{fc}</div>
""",
    css=SHARED + """
.ib{position:absolute;left:0;top:0;bottom:0;width:640px}
.ml{position:relative;height:95px;display:flex;align-items:center;gap:14px;padding:0 20px;border-bottom:1px solid #f0eff7}
.mt{flex:1;display:flex;flex-direction:column;min-width:0}
.mt b{font-size:16px;color:var(--ink)}.mt span{font-size:15px;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ml small{font-size:13px;color:var(--faint);white-space:nowrap}
.dotc{position:absolute;right:-7px;top:40px;width:14px;height:14px;border-radius:50%;background:var(--red);border:3px solid #fff}
.lk{position:absolute;left:640px;top:0}
.fs{position:absolute;left:760px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:12px}
.fl{flex:1;display:flex;align-items:center;gap:16px;background:#fff;border:1px solid var(--red-line);border-radius:16px;padding:0 20px}
.fl b{display:block;font-size:19px;color:var(--ink)}.fl span{font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 2 how it works: six steps
steps = [
    ("folder-plus", "Seller opens a room", "Tied to the customer and the quote, at their pricing"),
    ("link", "Buyer opens a link", "No install, no new account"),
    ("messages-square", "Both work in it", "Questions, counters and answers in one place"),
    ("layers", "Versions are kept", "Rev 1 to Rev 4, nothing overwritten"),
    ("activity", "Seller sees signals", "What got attention, who it was shared with"),
    ("handshake", "Agreement recorded", "Accepted terms are the ones in the room"),
]
mocks = [
    f'<div class="mk"><div class="ic p">{icon("door-open", 24)}</div><span class="mono">Q-3107</span><em>Kaveri Tools</em><i class="pc2">Tier B pricing applied</i></div>',
    f'<div class="mk"><div class="ic sl">{icon("globe", 24)}</div><span class="mono">dsr.link/k3107</span><em>Opens in any browser</em><i class="pc2">No login</i></div>',
    '<div class="mk bub"><i class="bl">Lead time for 600?</i><i class="br">520 in Pune, ships Fri</i><i class="bl">Can you do ₹3.70?</i><i class="br">₹3.95 + freight</i></div>',
    '<div class="mk stk"><i>Rev 1</i><i>Rev 2</i><i>Rev 3</i><i class="on">Rev 4</i></div>',
    '<div class="mk sig2"><div class="sig"><i style="height:30%"></i><i style="height:100%"></i><i style="height:45%"></i><i style="height:20%"></i></div><em>Line 1 viewed 19×</em></div>',
    f'<div class="mk ok"><div class="ic g">{icon("check-circle-2", 24)}</div><b>Accepted · Rev 4</b><em>₹3.90 · Net 45</em></div>',
]
st = "".join(
    f'<div class="sp" style="left:{k * 240}px"><div class="nb">{k + 1}</div><div class="ic {"g" if k == 5 else "p"}">{icon(i, 24)}</div><b>{t}</b><span>{d}</span>{mk}</div>'
    for k, ((i, t, d), mk) in enumerate(zip(steps, mocks))
)
P(
    "how-a-deal-room-works",
    "How a digital sales room works",
    "From a link to a recorded agreement",
    "Six steps, both parties in the same space the whole way.",
    f"""
<div class="rail"></div>
{st}
""",
    css=SHARED + """
.rail{position:absolute;left:100px;right:100px;top:22px;height:4px;background:linear-gradient(90deg,var(--p300),var(--p600));border-radius:2px}
.sp{position:absolute;top:0;width:224px;height:520px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px}
.nb{width:48px;height:48px;border-radius:50%;background:#fff;border:4px solid var(--p600);color:var(--p700);font-weight:800;font-size:20px;display:flex;align-items:center;justify-content:center;position:relative;z-index:1}
.sp .ic{margin-top:8px}
.sp b{font-size:19px;color:var(--ink);line-height:1.25}
.sp>span{font-size:15px;color:var(--mute);line-height:1.4;min-height:64px}
.mk{margin-top:6px;width:100%;flex:1;background:#fff;border:1px solid var(--line);border-radius:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:12px;box-shadow:0 8px 20px rgba(27,19,64,.05)}
.mk .mono{font-size:16px;font-weight:600;color:var(--p700)}.mk em{font-style:normal;font-size:14px;color:var(--mute)}
.bub{gap:10px}.bub i{font-style:normal;font-size:14px;font-weight:600;border-radius:10px;padding:6px 10px;white-space:nowrap}
.bub .bl{align-self:flex-start;background:#fdeee4;color:#b45a1f}.bub .br{align-self:flex-end;background:var(--p100);color:var(--p700)}
.stk{gap:8px}.stk i{font-style:normal;width:80%;font-size:14px;padding:6px 0 !important;font-weight:600;color:var(--mute);border:1px solid var(--line);border-radius:8px;padding:3px 0}
.stk i.on{color:#fff;background:var(--p600);border-color:var(--p600)}
.pc2{font-style:normal;font-size:13px;font-weight:700;color:var(--green);background:var(--green-bg);border-radius:999px;padding:3px 10px}
.mk .mono{font-size:18px !important}
.sig2{gap:10px}.sig{flex:1;width:100%;display:flex;align-items:flex-end;gap:12px;padding:0 10px}.sig i{flex:1;background:var(--p300);border-radius:6px 6px 0 0}.sig i:nth-child(2){background:var(--p600)}
.ok{background:var(--green-bg);border-color:var(--green-line)}.ok b{font-size:16px;color:var(--green)}.ok em{text-align:center}
""",
)

# ---------------------------------------------------------------- 3 same room, two views
lines = [("M12 × 50 hex bolt", 600, 3.90, "520 · Pune", 19), ("M12 nyloc nut", 600, 1.20, "1,400 · Pune", 2), ("M12 flat washer", 1200, 0.40, "3,000 · Nashik", 1)]
margins = [M(3.90), 31.0, 27.5]


def qline(n, q, p, stock, views, seller, mg):
    extra = ""
    if seller:
        ok = mg >= 15
        extra = f'<span class="mg {"ok" if ok else "bad"}">{mg:.1f}%</span><span class="vw">{icon("eye", 14)} {views}×</span>'
    return f'<div class="qln"><b>{n}</b><span class="mono qq">{q:,}</span><span class="mono pr">₹{p:.2f}</span><span class="stk2">{stock}</span>{extra}</div>'


buyer_rows = "".join(qline(n, q, p, s, v, False, 0) for n, q, p, s, v in lines)
seller_rows = "".join(qline(n, q, p, s, v, True, mg) for (n, q, p, s, v), mg in zip(lines, margins))
P(
    "same-room-two-views",
    "Key features",
    "Same quote, two views",
    "The buyer sees pricing, stock and documents. Margin and attention stay on the seller's side.",
    f"""
<div class="win vb">
  <div class="wb"><i></i><i></i><i></i><span>Buyer view · Kaveri Tools</span></div>
  <div class="hdr"><span>Item</span><span>Qty</span><span>Price</span><span>Available</span></div>
  {buyer_rows}
  <div class="docs">{"".join(f'<span>{icon("file-text", 14)} {d}</span>' for d in ["Spec sheet", "CoC certificate", "Drawing"])}</div>
</div>
<div class="win vs">
  <div class="wb"><i></i><i></i><i></i><span>Seller view · same room</span><em class="only">{icon("lock", 13)} Seller only</em></div>
  <div class="hdr sh"><span>Item</span><span>Qty</span><span>Price</span><span>Available</span><span>Margin</span><span>Views</span></div>
  {seller_rows}
  <div class="fl2">{icon("shield-check", 16)} Floor 15% · line 1 sits at {M(3.90):.1f}%, ₹0.02 above the floor price</div>
</div>
""",
    css=SHARED + """
.vb{position:absolute;left:0;top:0;bottom:0;width:600px}
.vs{position:absolute;right:0;top:0;bottom:0;width:790px;border:2px solid var(--p300)}
.only{margin-left:auto;font-style:normal;display:flex;gap:5px;align-items:center;font-size:12px;font-weight:700;color:var(--p700);background:var(--p100);border-radius:999px;padding:2px 10px}
.hdr,.qln{display:grid;grid-template-columns:1fr 70px 90px 130px;gap:12px;align-items:center;padding:0 20px}
.sh,.vs .qln{grid-template-columns:1fr 70px 86px 126px 84px 70px}
.hdr{height:46px;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint);border-bottom:1px solid var(--line)}
.qln{height:110px;border-bottom:1px solid #f0eff7}
.qln b{font-size:17px;color:var(--ink)}.qq{font-size:16px;color:var(--mute)}.pr{font-size:18px;font-weight:700;color:var(--ink)}
.stk2{font-size:14px;font-weight:600;color:var(--green);background:var(--green-bg);border-radius:999px;padding:3px 10px;width:fit-content;white-space:nowrap}
.mg{font:700 15px var(--mono);border-radius:8px;padding:4px 8px;width:fit-content}.mg.ok{color:var(--green);background:var(--green-bg)}.mg.bad{color:var(--red);background:var(--red-bg)}
.vw{display:flex;gap:4px;align-items:center;font-size:14px;font-weight:600;color:var(--mute)}
.vs .qln:nth-of-type(1) .vw{color:#e0793a}
.docs{display:flex;gap:10px;padding:18px 20px;flex-wrap:wrap}
.docs span{display:flex;gap:6px;align-items:center;font-size:14px;font-weight:600;color:#4b5470;background:#f3f4f7;border:1px solid #dde1ea;border-radius:10px;padding:8px 12px}
.fl2{margin:18px 20px;display:flex;gap:8px;align-items:center;font-size:15px;font-weight:600;color:var(--p700);background:var(--p50);border:1px solid var(--p200);border-radius:12px;padding:10px 14px}
""".replace(".vs .qln:nth-of-type(1) .vw", ".vs .qln:first-of-type .vw"),
)

# ---------------------------------------------------------------- 4 versioned negotiation history
revs = [
    ("Rev 1", "AR", "sv", "₹4.10", f"{M(4.10):.1f}%", "Opening quote at tier and volume pricing", "", "g"),
    ("Rev 2", "MK", "b", "₹3.70", f"{M(3.70):.1f}%", "Buyer counter: competitor quoted lower", "Below floor · routed for approval", "rd"),
    ("Rev 3", "AR", "sv", "₹3.95", f"{M(3.95):.1f}%", "Declined ₹3.70; offered freight instead", "Freight absorbed", "g"),
    ("Rev 4", "MK", "b", "₹3.90", f"{M(3.90):.1f}%", "Agreed with Net 45 payment terms", "Accepted", "g"),
]
LO, HI = 3.5, 4.3


def meter(pr):
    fx = (FLOOR_PRICE - LO) / (HI - LO) * 100
    px = (pr - LO) / (HI - LO) * 100
    c = "var(--green)" if pr >= FLOOR_PRICE else "var(--red)"
    return f'<div class="mtr"><i class="bz" style="width:{fx:.1f}%"></i><b class="fk" style="left:{fx:.1f}%"></b><b class="dt" style="left:{px:.1f}%;background:{c}"></b><small style="left:{fx:.1f}%">floor ₹{FLOOR_PRICE:.2f}</small></div>'


rv = "".join(
    f'<div class="rv{" last" if k == 3 else ""}"><div class="rh"><span class="mono rn">{r}</span><div class="av {c}">{a}</div></div>'
    f'<div class="rp mono">{p}</div><div class="rm {mc}">{mg} margin</div><p>{why}</p>{meter(float(p[1:]))}{f"<em class={mc}>{note}</em>" if note else ""}</div>'
    for k, (r, a, c, p, mg, why, note, mc) in enumerate(revs)
)
P(
    "every-revision-kept",
    "Full negotiation history",
    "Six months later, the answer still exists",
    "600 × M12 hex bolt: every offer and counter kept with its reason.",
    f"""
<div class="track2"></div>
{rv}
<div class="later card">{icon("calendar-clock", 22)}<div><b>"Why is our bolt price ₹3.90?"</b><span>Asked in June. Rev 3 and Rev 4 answer it: freight and Net 45 traded for price.</span></div></div>
""",
    css=SHARED + """
.track2{position:absolute;left:40px;right:40px;top:160px;height:4px;background:var(--p200)}
.rv{position:relative;float:left;width:338px;height:360px;margin-right:24px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 20px;display:flex;flex-direction:column;gap:8px;box-shadow:0 8px 20px rgba(27,19,64,.05)}
.rv.last{margin-right:0;border:2px solid var(--green)}
.rh{display:flex;align-items:center;justify-content:space-between}
.rn{font-size:16px;font-weight:700;color:var(--p700);background:var(--p100);border-radius:999px;padding:3px 12px}
.rp{font-size:40px;font-weight:700;color:var(--ink);margin-top:6px}
.rm{font-size:15px;font-weight:700;width:fit-content;border-radius:8px;padding:2px 8px}.rm.g{color:var(--green);background:var(--green-bg)}.rm.rd{color:var(--red);background:var(--red-bg)}
.rv p{font-size:16px;color:var(--body);line-height:1.4}
.mtr{position:relative;height:10px;border-radius:5px;background:var(--green-bg);margin:14px 0 26px}
.mtr .bz{position:absolute;left:0;top:0;bottom:0;background:var(--red-bg);border-radius:5px 0 0 5px}
.mtr .fk{position:absolute;top:-6px;width:3px;height:22px;margin-left:-1px;background:var(--ink)}
.mtr .dt{position:absolute;top:-5px;width:20px;height:20px;margin-left:-10px;border-radius:50%;border:3px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.2)}
.mtr small{position:absolute;top:16px;transform:translateX(-50%);font-size:12px;color:var(--mute);white-space:nowrap}
.rv em{margin-top:auto;font-style:normal;font-size:14px;font-weight:700;border-radius:10px;padding:8px 12px}
.rv em.rd{color:var(--red);background:var(--red-bg);border:1px solid var(--red-line)}.rv em.g{color:var(--green);background:var(--green-bg);border:1px solid var(--green-line)}
.later{position:absolute;left:0;right:0;bottom:0;height:120px;display:flex;align-items:center;gap:18px;padding:0 26px;color:var(--p700)}
.later b{display:block;font-size:20px;color:var(--ink)}.later span{font-size:16px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 5 multi-stakeholder room
people = [
    ("MK", "b", "Mohan K", "Purchasing manager", "Negotiates price and terms", 40),
    ("SV", "g2", "Suresh V", "Maintenance lead", "Confirms the specification", 200),
    ("NJ", "y", "Neha J", "Finance", "Approves Net 45", 360),
]
pp = "".join(
    f'<div class="per" style="top:{y}px"><div class="av {c}" style="width:52px;height:52px;font-size:17px">{a}</div><div><b>{n}</b><span>{r}</span><small>{d}</small></div></div>'
    for a, c, n, r, d, y in people
)
wire = "".join(
    f'<path d="M380 {y + 60} C460 {y + 60} 440 260 520 260" stroke="#e8a06c" stroke-width="3" fill="none"/>' for *_, y in people
) + '<path d="M904 260 C960 260 960 260 1010 260" stroke="#a07cf5" stroke-width="3" fill="none"/>'
docs = [("file-text", "Spec sheet · M12 8.8"), ("award", "Certificate of conformance"), ("ruler", "Drawing · flange kit"), ("truck", "Lead time · 520 in Pune")]
P(
    "bring-the-buying-group-in",
    "Multi-stakeholder access",
    "Bring the whole buying group into one room",
    "No forwarding a chain of attachments and hoping the right version travels.",
    f"""
<svg class="wz" width="1424" height="520" viewBox="0 0 1424 520">{wire}</svg>
<span class="tag" style="position:absolute;left:0;top:0;color:#c0601f">{icon("building-2", 15)} Kaveri Tools</span>
{pp}
<div class="core win">
  <div class="wb"><i></i><i></i><i></i><span>Deal room · Q-3107</span></div>
  <div class="cb2">
    <div class="ln2"><b>600 × M12 hex bolt</b><span class="mono">₹3.90</span></div>
    <div class="ln2"><b>Payment terms</b><span>Net 45</span></div>
    <div class="who">{"".join(f'<div class="av {c}">{a}</div>' for a, c, *_ in people)}<div class="av sv">AR</div><span>4 people, 1 current version</span></div>
  </div>
</div>
<div class="dk">
  <span class="tag p">{icon("paperclip", 15)} Documents live with the quote</span>
  {"".join(f'<div class="dc">{icon(i, 18)}<span>{t}</span></div>' for i, t in docs)}
</div>
""",
    css=SHARED + """
.wz{position:absolute;inset:0}
.per{position:absolute;left:0;width:380px;height:120px;background:#fff;border:2px solid #f3c9a8;border-radius:18px;display:flex;align-items:center;gap:16px;padding:0 20px}
.per b{display:block;font-size:19px;color:var(--ink)}.per span{display:block;font-size:15px;font-weight:600;color:#c0601f}.per small{font-size:14px;color:var(--mute)}
.core{position:absolute;left:520px;width:384px;top:110px;height:300px;border:2px solid var(--p300)}
.cb2{padding:16px 18px;display:flex;flex-direction:column;gap:10px;height:calc(100% - 42px)}
.ln2{flex:1;display:flex;align-items:center;justify-content:space-between;border:1px solid var(--line);border-radius:12px;padding:0 14px}
.ln2 b{font-size:16px;color:var(--ink)}.ln2 span{font-size:17px;font-weight:700;color:var(--ink)}
.who{display:flex;align-items:center}.who .av{width:34px;height:34px;font-size:12px;margin-right:-8px;border:2px solid #fff}
.who span{margin-left:18px;font-size:14px;font-weight:600;color:var(--mute)}
.dk{position:absolute;left:1010px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:10px}
.dc{flex:1;display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:0 16px;color:var(--p700)}
.dc span{font-size:16px;font-weight:600;color:var(--ink)}
""",
)

# ---------------------------------------------------------------- 6 SaaS vs distribution deal shapes
reorders = "".join(
    f'<div class="ro" style="left:{40 + k * 108}px;height:{h}px"><i class="lk2" style="height:{d}px"></i></div>'
    for k, (h, d) in ((k, (h, d * 2)) for k, (h, d) in enumerate([(70, 6), (52, 4), (86, 8), (60, 5), (74, 7), (48, 4), (90, 9), (66, 6), (56, 5), (80, 7), (62, 6), (72, 7)]))
)
P(
    "deal-shapes-differ",
    "DSRs in distribution vs SaaS",
    "A different deal shape needs different features",
    "SaaS rooms are built for one big deal. Distribution runs many small, fast, line-level ones.",
    f"""
<div class="lane card">
  <span class="tag sl">{icon("cloud", 15)} SaaS sales</span>
  <div class="tl"><div class="big"><b>1 deal · one product, tiered plans</b><span>Seats, term, discount</span></div><div class="axis"><span>Week 1</span><span>Month 3: signed</span></div></div>
  <div class="ch"><span class="chip sl">Committee and demos</span><span class="chip sl">Annual renewal</span><span class="chip sl">Risk: losing one big deal</span></div>
</div>
<div class="lane card dist">
  <div class="lh"><span class="tag p">{icon("truck", 15)} B2B distribution</span><span class="lg"><i></i> a small concession on each deal <b class="m3">Month 3: 12 reorders</b></span></div>
  <div class="tl">{reorders}<div class="axis"><span>Week 1</span><span>Month 3: 12 reorders</span></div></div>
  <div class="ch"><span class="chip p">Line-level negotiation</span><span class="chip p">Hours, not weeks</span><span class="chip p">Live stock in the room</span><span class="chip rd">Risk: margin leaking across many deals</span></div>
</div>
""",
    css=SHARED + """
.lane{position:absolute;left:0;right:0;height:250px;padding:18px 24px;display:flex;flex-direction:column;gap:10px}
.lane:first-child{top:0}.dist{bottom:0;border:2px solid var(--p300)}
.tl{position:relative;flex:1;border-bottom:2px solid #dde1ea;margin-bottom:24px}
.axis{position:absolute;left:0;right:0;bottom:-26px;display:flex;justify-content:space-between;font-size:13px;color:var(--faint)}
.big{position:absolute;left:0;right:0;bottom:0;height:90px;background:#eef0f5;border:2px solid #c3c8d6;border-radius:12px 12px 0 0;display:flex;align-items:center;gap:20px;padding:0 20px}
.big b{font-size:19px;color:#3b4363}.big span{font-size:16px;color:var(--mute)}
.ro{position:absolute;bottom:0;width:84px;background:var(--p100);border:2px solid var(--p300);border-bottom:0;border-radius:10px 10px 0 0}
.lk2{position:absolute;top:100%;margin-top:4px;left:50%;width:8px;margin-left:-4px;background:var(--red);border-radius:0 0 4px 4px}
.lh{display:flex;justify-content:space-between;align-items:center}.lg{display:flex;gap:8px;align-items:center;font-size:14px;font-weight:600;color:var(--red)}.lg i{width:8px;height:14px;background:var(--red);border-radius:0 0 4px 4px}
.dist .axis{display:none}.m3{margin-left:18px;font-weight:600;color:var(--faint)}
.ch{display:flex;gap:10px;flex-wrap:nowrap}.ch .chip{font-size:15px;white-space:nowrap}
""",
)

# ---------------------------------------------------------------- 7 what a DSR is not: capability grid
caps = ["Live customer pricing", "Negotiation in place", "Versioned terms", "Engagement signals", "Both sides present"]
tools = [
    ("folder", "Shared folder", [0, 0, 0, 0, 1]),
    ("file-signature", "Proposal tool", [0, 0, 0, 1, 0]),
    ("contact", "CRM", [0, 0, 0, 0, 0]),
    ("door-open", "Digital sales room", [1, 1, 1, 1, 1]),
]
head = "".join(f"<span>{c}</span>" for c in caps)
grid = "".join(
    f'<div class="tr2{" hot" if k == 3 else ""}"><div class="tn">{icon(i, 20)}<b>{t}</b></div>'
    + "".join(f'<span class="cv2 {"y" if v else "x"}">{icon("check" if v else "minus", 18)}</span>' for v in vals)
    + "</div>"
    for k, (i, t, vals) in enumerate(tools)
)
P(
    "what-a-dsr-is-not",
    "What a digital sales room is not",
    "Lookalikes that stop short of a deal room",
    "A folder shares files, a proposal tool sends, a CRM records. A room is where the deal happens.",
    f"""
<div class="gw card">
  <div class="th"><span></span>{head}</div>
  {grid}
</div>
<div class="note2">{icon("user-round-check", 18)} Not a replacement for the rep: it removes the admin around them</div>
""",
    css=SHARED + """
.gw{position:absolute;left:0;right:0;top:0;bottom:70px;padding:8px 24px;display:flex;flex-direction:column}
.th,.tr2{display:grid;grid-template-columns:300px repeat(5,1fr);align-items:center;gap:8px}
.th{height:62px;border-bottom:1px solid var(--line)}
.th span{font-size:15px;font-weight:700;color:var(--mute);text-align:center;line-height:1.25}
.tr2{flex:1;border-bottom:1px solid #f0eff7;border-radius:14px}
.tr2:last-child{border-bottom:0}
.tr2.hot{background:var(--p50);border:2px solid var(--p300)}
.tn{display:flex;gap:12px;align-items:center;color:#4b5470;padding-left:12px}.tn b{font-size:19px;color:var(--ink)}
.hot .tn{color:var(--p700)}
.cv2{justify-self:center;width:38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.cv2.y{background:var(--green-bg);color:var(--green);border:2px solid var(--green-line)}.cv2.x{background:#f3f4f7;color:#b7bdcf}
.note2{position:absolute;left:0;right:0;bottom:0;height:52px;display:flex;gap:10px;align-items:center;justify-content:center;font-size:17px;font-weight:600;color:#4b5470;background:#fff;border:1px solid var(--line);border-radius:14px}
.note2 svg{color:var(--p700)}
""",
)

# ---------------------------------------------------------------- 8 implementation: route deals, set the floor first
P(
    "reserve-the-room",
    "Implementation considerations",
    "Reserve the room for real negotiation",
    "Routine reorders go to self-service. Set the margin floor before the first room opens.",
    f"""
<div class="src card"><div class="ic p">{icon("inbox", 24)}</div><b>Incoming requests</b><em class="mono">140</em><span>this week</span></div>
<svg class="sp2" width="400" height="520" viewBox="0 0 400 520">
  <path d="M0 260 C160 260 180 110 380 110" stroke="#c3c8d6" stroke-width="34" fill="none" opacity=".6"/>
  <path d="M0 260 C160 260 180 390 380 390" stroke="#b39bf7" stroke-width="14" fill="none" opacity=".75"/>
</svg>
<div class="dst card">
  <div class="ic sl">{icon("shopping-cart", 24)}</div>
  <div><b>Self-service storefront</b><span>Known SKUs, contract prices, reorder in a click</span></div>
  <em class="mono">118</em>
</div>
<div class="dst card room2">
  <div class="ic p">{icon("door-open", 24)}</div>
  <div><b>Digital sales room</b><span>Multi-line, counters, terms in play</span></div>
  <em class="mono">22</em>
</div>
<div class="pre card">
  <span class="tag a">{icon("list-checks", 15)} Before the first room opens</span>
  {"".join(f'<div class="pc">{icon("check", 16)}<span>{t}</span></div>' for t in ["Margin floor set per category", "Live pricing and stock connected", "Buyer opens a link, no account", "Seller-only fields decided"])}
</div>
""",
    css=SHARED + """
.src{position:absolute;left:0;top:145px;width:240px;height:230px;padding:20px;display:flex;flex-direction:column;justify-content:center;gap:8px}
.src b{font-size:19px;color:var(--ink)}.src em{font-style:normal;font-size:34px;font-weight:700;color:var(--ink);line-height:1}.src span{font-size:15px;color:var(--mute)}
.sp2{position:absolute;left:240px;top:0}
.dst{position:absolute;left:620px;width:400px;height:150px;padding:0 22px;display:flex;align-items:center;gap:16px}
.dst:nth-of-type(2){top:35px}.room2{top:315px;border:2px solid var(--p300)}
.dst b{display:block;font-size:19px;color:var(--ink)}.dst span{font-size:15px;color:var(--mute)}
.dst em{margin-left:auto;font-style:normal;font-size:30px;font-weight:700;color:var(--ink)}
.room2 em{color:var(--p700)}
.pre{position:absolute;right:0;top:0;bottom:0;width:360px;padding:22px;display:flex;flex-direction:column;gap:10px}
.pc{flex:1;display:flex;gap:10px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:0 14px;color:var(--green)}
.pc span{font-size:16px;font-weight:600;color:var(--ink)}
""".replace(".dst:nth-of-type(2){top:35px}", ".dst{top:35px}"),
)

# ---------------------------------------------------------------- 9 Buyience Nova Core DSR
P(
    "nova-core-deal-room",
    "The digital sales room in Buyience Nova Core",
    "Negotiate per line, with the floor in view",
    "Customer pricing, live stock and margin on every line; accepted terms convert straight to an order.",
    f"""
<div class="win nv">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · Deal room · Kaveri Tools · Q-3107 · Rev 2</span><em class="live">{icon("radio", 13)} Buyer viewing</em></div>
  <div class="nb2">
    <div class="ql2"><div class="it"><b>600 × M12 hex bolt</b><small>Tier B + 500-unit break</small></div><div class="cnt"><span class="bc">Counter ₹3.70</span><span class="mono">{M(3.70):.1f}%</span></div><span class="stk2">{icon("warehouse", 13)} 520 Pune · 80 Nashik</span></div>
    <div class="flr">
      <div class="bar"><i class="z" style="width:{(FLOOR_PRICE - 3.5) / 0.7 * 100:.1f}%"></i><b class="fm" style="left:{(FLOOR_PRICE - 3.5) / 0.7 * 100:.1f}%"><span>Floor ₹{FLOOR_PRICE:.2f}</span></b><b class="pm bad" style="left:{(3.70 - 3.5) / 0.7 * 100:.1f}%"><span>₹3.70</span></b><b class="pm" style="left:{(3.95 - 3.5) / 0.7 * 100:.1f}%"><span>₹3.95</span></b></div>
    </div>
    <div class="acts"><span class="chip rd">{icon("shield-alert", 15)} Below floor · approval routed to Ravi · 4 min</span><span class="chip p">{icon("reply", 15)} Counter ₹3.95 + freight</span></div>
    <div class="ql2 sm2"><div class="it"><b>600 × M12 nyloc nut</b></div><span class="mono pz">₹1.20</span><span class="mono ok2">31.0%</span><span class="stk2">{icon("warehouse", 13)} 1,400 Pune</span></div>
    <div class="ql2 sm2"><div class="it"><b>1,200 × M12 flat washer</b></div><span class="mono pz">₹0.40</span><span class="mono ok2">27.5%</span><span class="stk2">{icon("warehouse", 13)} 3,000 Nashik</span></div>
  </div>
</div>
<div class="side2">
  <div class="sd card"><span class="tag p">{icon("history", 15)} History</span><div class="hv">{"".join(f'<i class="{c}">{r}</i>' for r, c in [("Rev 1 · ₹4.10 · seller", ""), ("Rev 2 · ₹3.70 · buyer counter", "on"), ("Rev 3 · drafting…", "dr")])}</div></div>
  <div class="sd card"><span class="tag g">{icon("file-check-2", 15)} On acceptance</span><b>Order SO-5512</b><small>Created from the room, no re-keying</small><div class="ord"><span>3 lines</span><span>Net 45</span><span class="mono">₹3,540</span></div></div>
</div>
""",
    css=SHARED + """
.nv{position:absolute;left:0;top:0;bottom:0;width:980px;border:2px solid var(--p300)}
.live{margin-left:auto;font-style:normal;display:flex;gap:5px;align-items:center;font-size:13px;font-weight:700;color:#e0793a}
.nb2{padding:20px 24px;display:flex;flex-direction:column;justify-content:space-between;gap:12px;height:calc(100% - 42px)}
.ql2{display:flex;align-items:center;gap:18px;border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.it{flex:1}.it b{display:block;font-size:19px;color:var(--ink)}.it small{font-size:14px;color:var(--mute)}
.cnt{display:flex;flex-direction:column;align-items:flex-end;gap:2px}
.bc{font-size:15px;font-weight:700;color:#b45a1f;background:#fdeee4;border-radius:8px;padding:3px 10px}
.cnt .mono{font-size:15px;font-weight:700;color:var(--red)}
.stk2{display:flex;gap:5px;align-items:center;font-size:14px;font-weight:600;color:var(--green);background:var(--green-bg);border-radius:999px;padding:4px 10px;white-space:nowrap}
.flr{height:96px;display:flex;align-items:center;padding:0 30px}
.sm2{padding:12px 18px}.sm2 .it b{font-size:17px}.pz{font-size:17px;font-weight:700;color:var(--ink)}.ok2{font-size:15px;font-weight:700;color:var(--green);background:var(--green-bg);border-radius:8px;padding:3px 8px}
.bar{position:relative;width:100%;height:16px;border-radius:8px;background:linear-gradient(90deg,#fde3e4,#e6f7f0 60%)}
.bar .z{position:absolute;left:0;top:0;bottom:0;background:repeating-linear-gradient(135deg,#f8c9cb 0 8px,#fde3e4 8px 16px);border-radius:8px 0 0 8px}
.bar b{position:absolute;top:-10px;width:4px;height:36px;margin-left:-2px;border-radius:2px}
.fm{background:var(--ink)}.fm span{position:absolute;top:-30px;left:50%;transform:translateX(-50%);white-space:nowrap;font-size:14px;font-weight:700;color:var(--ink)}
.pm{background:var(--green)}.pm.bad{background:var(--red)}
.pm span{position:absolute;top:42px;left:50%;transform:translateX(-50%);white-space:nowrap;font:700 15px var(--mono);color:var(--green)}.pm.bad span{color:var(--red)}
.acts{display:flex;gap:12px}.acts .chip{font-size:15px;white-space:nowrap}
.side2{position:absolute;right:0;top:0;bottom:0;width:410px;display:flex;flex-direction:column;gap:14px}
.sd{flex:1;padding:20px 22px;display:flex;flex-direction:column;gap:10px;justify-content:center}
.sd b{font-size:24px;color:var(--ink)}.sd small{font-size:15px;color:var(--mute)}
.hv{display:flex;flex-direction:column;gap:6px}.hv i{font:600 15px var(--mono);font-style:normal;color:var(--mute);border:1px solid var(--line);border-radius:10px;padding:8px 12px}
.hv i.dr{border-style:dashed;color:var(--faint)}
.ord{display:flex;gap:8px}.ord span{font-size:14px;font-weight:600;color:var(--ink);background:#f3f4f7;border-radius:8px;padding:5px 10px}
.hv i.on{color:#b45a1f;border-color:#f3c9a8;background:#fdeee4}
""",
)
