import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# One illustrative order: a consulting firm's year-end gift, 250 engraved steel bottles in gift boxes.
CLIENT = "Halden Consulting"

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


def d(x):
    return x.strftime("%-d %b")


# A gift box drawn as one connected shape: lid sits on the box, ribbon wraps both, bow sits on the lid.
def gift_box(w=220, h=200):
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 220 200">
<rect x="30" y="86" width="160" height="104" rx="10" fill="#ebe7fd" stroke="#6d5df6" stroke-width="4"/>
<rect x="20" y="58" width="180" height="32" rx="8" fill="#ddd5fc" stroke="#6d5df6" stroke-width="4"/>
<rect x="100" y="58" width="20" height="132" fill="#8662f2"/>
<path d="M110 58 C 80 20, 52 40, 74 56 Z" fill="#c9b8fa" stroke="#6d5df6" stroke-width="4" stroke-linejoin="round"/>
<path d="M110 58 C 140 20, 168 40, 146 56 Z" fill="#c9b8fa" stroke="#6d5df6" stroke-width="4" stroke-linejoin="round"/>
<circle cx="110" cy="58" r="9" fill="#6d5df6"/>
</svg>"""


# ---------------------------------------------------------------- 0 hero: one order, many details, scattered
DETAILS = [
    ("pen-tool", "Logo centred, laser engraved", "Email reply #3", 0, 0),
    ("package", "Gift box + insert card", "Call notes", 0, 1),
    ("users", "250 recipients", "Spreadsheet, version 3", 0, 2),
    ("calendar-clock", "Must arrive by 11 Dec", "A note on the order", 1, 0),
    ("stamp", "Proof approved", "“Looks good” on a call", 1, 1),
    ("boxes", "250 bottles in stock?", "Not checked yet", 1, 2),
]
sat = ""
for ic, t, where, side, k in DETAILS:
    sat += f"""<div class="dt card {'rt' if side else 'lt'}" style="top:{k * 178}px"><div class="ic p">{icon(ic, 22)}</div>
<div><b>{t}</b><span>{icon("map-pin", 13)} {where}</span></div></div>"""
wires = ""
for side in (0, 1):
    for k in range(3):
        y = 76 + k * 178
        if side == 0:
            wires += f'<path d="M430 {y} C 520 {y}, 520 262, 600 262" stroke="#c9b8fa" stroke-width="3" fill="none" stroke-dasharray="7 6"/>'
        else:
            wires += f'<path d="M994 {y} C 904 {y}, 904 262, 824 262" stroke="#c9b8fa" stroke-width="3" fill="none" stroke-dasharray="7 6"/>'
P(
    "one-order-many-details",
    "Managing custom and bulk corporate gift orders",
    "One gift order, six details that can go missing",
    "Logo, packaging, recipients, a fixed date, a proof and the stock: each one lives somewhere different.",
    f"""
<svg class="wr" width="1424" height="520" viewBox="0 0 1424 520">{wires}</svg>
{sat}
<div class="ctr card">
  {gift_box(190, 172)}
  <b>{CLIENT}</b>
  <span>Year-end client gift · 250 bottles</span>
</div>
""",
    css=SHARED + """
.wr{position:absolute;left:0;top:0}
.dt{position:absolute;width:430px;height:152px;padding:0 22px;display:flex;align-items:center;gap:16px}
.dt.lt{left:0}.dt.rt{right:0}
.dt b{display:block;font-size:19px;color:var(--ink)}.dt span{display:flex;align-items:center;gap:6px;margin-top:6px;font-size:15px;font-weight:600;color:var(--amber)}
.ctr{position:absolute;left:600px;top:72px;width:224px;height:380px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;text-align:center;border:2px solid var(--p300)}
.ctr b{font-size:19px;color:var(--ink);margin-top:8px}.ctr span{font-size:14px;color:var(--mute);padding:0 10px}
""",
)

# ---------------------------------------------------------------- 1 where it goes wrong: a leaking pipe from sale to delivery
LEAKS = [
    ("mail", "Spec in email", "Logo placement never reaches the production file", "250 gifts engraved wrong"),
    ("list-restart", "List changed twice", "Which of three versions is current?", "Gifts sent to people who left"),
    ("message-square", "Informal proof", "No record of which version was approved", "A dispute nobody can settle"),
    ("calendar-x", "Soft ship-by date", "Competes with every other order in the queue", "Arrives after the event"),
    ("package-x", "Stock short", "400 needed, 340 on hand, found at packing", "60 short past the deadline"),
]
pipe = '<rect x="20" y="60" width="1384" height="56" rx="28" fill="#ddd5fc" stroke="#8662f2" stroke-width="3"/>'
for k in range(5):
    x = 132 + k * 290
    pipe += f'<rect x="{x - 14}" y="112" width="28" height="18" rx="4" fill="#8662f2"/>'
    for j, (dy, rr) in enumerate([(150, 9), (180, 7), (204, 5)]):
        pipe += f'<circle cx="{x + (j % 2) * 6 - 3}" cy="{dy}" r="{rr}" fill="#e5484d" opacity="{1 - j * .25}"/>'
lk = "".join(
    f'<div class="lk card" style="left:{k * 290}px"><div class="ic rd">{icon(ic, 22)}</div><b>{t}</b><span>{d2}</span><em>{icon("circle-x", 15)} {c2}</em></div>'
    for k, (ic, t, d2, c2) in enumerate(LEAKS)
)
P(
    "where-gift-orders-leak",
    "Where custom and bulk gift orders actually go wrong",
    "Details leak out between the sale and the delivery",
    "Five places a detail that was agreed gets lost before the gift arrives.",
    f"""
<div class="ends"><span class="chip p">{icon("handshake", 15)} Sale agreed</span><span class="chip g">{icon("gift", 15)} Gift arrives</span></div>
<svg class="pp" width="1424" height="230" viewBox="0 0 1424 230">{pipe}</svg>
{lk}
""",
    css=SHARED + """
.ends{position:absolute;left:0;right:0;top:0;display:flex;justify-content:space-between}
.ends .chip{font-size:17px;padding:8px 16px}
.pp{position:absolute;left:0;top:10px}
.lk{position:absolute;top:240px;width:264px;height:280px;padding:22px 20px;display:flex;flex-direction:column;gap:10px;border-top:4px solid var(--red)}
.lk b{font-size:20px;color:var(--ink);margin-top:6px}.lk span{font-size:16px;line-height:1.4;color:var(--body)}
.lk em{margin-top:auto;display:flex;align-items:center;gap:6px;font-style:normal;font-size:14px;font-weight:700;color:var(--red);background:var(--red-bg);border-radius:10px;padding:8px 10px}
""",
)

# ---------------------------------------------------------------- 2 structured intake: the order isn't complete until every field is
FIELDS = [
    ("boxes", "Product & quantity", "Steel bottle 750 ml · 250 · Black 150 / Silver 100", True),
    ("pen-tool", "Customisation", "logo.svg · centred · laser engraving · Pantone n/a", True),
    ("package", "Packaging", "Gift box, insert card, message: “Thank you for 2026”", True),
    ("users", "Recipients", "Multi-recipient list attached · version 3 · 249 rows", True),
    ("calendar-clock", "Arrive-by date", "11 Dec · HARD (client event)", True),
    ("stamp", "Proof approver", "Not set", False),
]
fl = ""
for ic, t, v, ok in FIELDS:
    fl += f"""<div class="fr {'' if ok else 'miss'}"><div class="ic {'p' if ok else 'rd'}">{icon(ic, 20)}</div>
<div class="fv"><span>{t}</span><b>{v}</b></div>{icon("circle-check", 22, "#12a27e") if ok else icon("circle-alert", 22, "#e5484d")}</div>"""
P(
    "structured-order-intake",
    "Structure order intake so nothing depends on memory",
    "Capture every requirement as a field, not a sentence",
    "Six things every custom gift order must specify before it counts as complete.",
    f"""
<div class="win fm">
  <div class="wb"><i></i><i></i><i></i><span>New gift order · {CLIENT}</span></div>
  <div class="fmb">{fl}</div>
</div>
<div class="sd">
  <div class="gate card"><div class="ic rd">{icon("lock", 24)}</div><b>Can't send to production</b><span>1 required field missing: who signs off on proofs, and by when</span>
    <div class="prg"><div class="pb"><i style="width:83%"></i></div><small>5 of 6 required fields</small></div></div>
  <div class="cmp card">
    <div><em class="mono">2 min</em><span>to fill a field at intake</span></div>
    <div class="vs2">vs</div>
    <div class="bad"><em class="mono">250</em><span>gifts reshipped if it's missed</span></div>
  </div>
</div>
""",
    css=SHARED + """
.fm{position:absolute;left:0;top:0;bottom:0;width:900px;display:flex;flex-direction:column}
.fmb{flex:1;padding:10px 22px;display:flex;flex-direction:column}
.fr{flex:1;display:flex;align-items:center;gap:16px;border-bottom:1px solid var(--line)}
.fr:last-child{border-bottom:none}
.fr.miss{background:var(--red-bg);margin:6px -10px 0;padding:0 10px;border-radius:12px;border:1px dashed var(--red)}
.fv{flex:1;display:flex;flex-direction:column}.fv span{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--faint)}.fv b{font-size:17px;color:var(--ink)}
.fr.miss .fv b{color:var(--red)}
.sd{position:absolute;left:928px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:16px}
.gate{flex:1.2;padding:24px;display:flex;flex-direction:column;gap:10px;border:2px solid var(--red-line)}
.gate b{font-size:22px;color:var(--ink);margin-top:6px}.gate span{font-size:16px;line-height:1.4;color:var(--body)}
.prg{margin-top:auto;display:flex;flex-direction:column;gap:6px}.pb{height:12px;border-radius:999px;background:#eef0f5;overflow:hidden}.pb i{display:block;height:100%;background:var(--amber);border-radius:999px}.prg small{font-size:14px;font-weight:700;color:var(--amber)}
.cmp{flex:1;padding:20px 24px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.cmp div{display:flex;flex-direction:column}.cmp em{font-style:normal;font-size:34px;font-weight:700;color:var(--green)}.cmp .bad em{color:var(--red)}
.cmp span{font-size:14px;color:var(--mute);max-width:150px}
.vs2{font-size:16px;font-weight:800;color:var(--faint)}
""",
)

# ---------------------------------------------------------------- 3 recipient list as versioned data with a lock date
CH = [["Pune office · 92", "Bengaluru office · 88", "Home addresses · 70"], ["+ New hire, Delhi"], ["− 2 people who left", "✎ 3 PIN codes fixed"]]
V = [("v1", date(2026, 10, 2), 250, "Sent by client", "3 addresses fail validation"),
     ("v2", date(2026, 10, 9), 251, "+1 new hire", "Validated"),
     ("v3", date(2026, 10, 14), 249, "−2 left · 3 addresses fixed", "All 249 valid")]
assert V[1][2] == V[0][2] + 1 and V[2][2] == V[1][2] - 2
LOCK = date(2026, 10, 16)
vs = ""
for k, (v, dt, n, ch, val) in enumerate(V):
    cur = k == 2
    vs += f"""<div class="vc card {'cur' if cur else 'old'}">
<div class="vh"><b class="mono">{v}</b><span class="mono">{d(dt)}</span>{'<em class="chip g">Current</em>' if cur else '<em class="chip sl">Superseded</em>'}</div>
<div class="vn"><b class="mono">{n}</b><span>recipients</span></div>
<div class="vch">{ch}</div>
<div class="crs">{"".join(f'<span>{x}</span>' for x in CH[k])}</div>
<div class="vv {'ok' if 'valid' in val.lower() and 'fail' not in val else 'bad'}">{icon("map-pin", 14)} {val}</div></div>"""
P(
    "recipient-list-versions",
    "Handle recipient lists as versioned data",
    "One current list, a lock date, and checked addresses",
    "Recipient lists change. Keep every version on the order, validate on arrival, and lock before production.",
    f"""
<div class="vs">{vs}
  <div class="lockc card"><div class="ic a">{icon("lock", 24)}</div><b>List locked</b><span class="mono">{d(LOCK)}</span><small>Production starts from v3</small></div>
</div>
<div class="ex2 card">
  <span class="tag a">{icon("alert-triangle", 15)} After the lock · 21 Oct</span>
  <b>Client adds 4 recipients</b>
  <div class="exr"><span>Handled as an exception</span><b>+4 gifts · ₹2,600 · ships 2 days after the main run</b></div>
  <div class="exr"><span>Undeliverable or recipient left</span><b>Return to client office, agreed at confirmation</b></div>
</div>
""",
    css=SHARED + """
.vs{position:absolute;left:0;right:0;top:0;height:334px;display:grid;grid-template-columns:1fr 1fr 1fr 250px;gap:16px}
.vc{padding:18px 20px;display:flex;flex-direction:column;gap:10px}
.vc.old{opacity:.8}.vc.cur{border:2px solid var(--green-line)}
.vh{display:flex;align-items:center;gap:10px}.vh b{font-size:22px;color:var(--ink)}.vh span{font-size:15px;color:var(--mute)}.vh .chip{margin-left:auto;font-style:normal;font-size:13px;padding:3px 10px}
.vn{display:flex;align-items:baseline;gap:8px}.vn b{font-size:44px;color:var(--ink);line-height:1}.vn span{font-size:16px;color:var(--mute)}
.vc.old .vn b{text-decoration:line-through;text-decoration-color:#c3c8d6}
.vch{font-size:16px;color:var(--body)}
.crs{display:flex;flex-direction:column;gap:6px}.crs span{font-size:14px;font-weight:600;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:5px 10px;width:fit-content}
.vv{margin-top:auto;display:flex;align-items:center;gap:6px;font-size:15px;font-weight:700;border-radius:10px;padding:8px 12px}
.vv.ok{background:var(--green-bg);color:var(--green)}.vv.bad{background:var(--red-bg);color:var(--red)}
.lockc{padding:20px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;text-align:center;background:var(--amber-bg);border:2px solid #f3dc9b}
.lockc b{font-size:20px;color:var(--ink);margin-top:6px}.lockc span{font-size:22px;font-weight:700;color:var(--amber)}.lockc small{font-size:14px;color:var(--mute)}
.ex2{position:absolute;left:0;right:0;bottom:0;height:168px;padding:16px 24px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:auto 1fr;column-gap:20px;row-gap:10px}
.ex2 .tag{grid-column:1/3}
.ex2>b{display:none}
.exr{border:1px solid var(--line);border-radius:14px;padding:14px 18px;display:flex;flex-direction:column;justify-content:center;gap:4px}
.exr span{font-size:14px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--faint)}.exr b{font-size:18px;color:var(--ink)}
""",
)

# ---------------------------------------------------------------- 4 proofing: recorded approval tied to a version
def bottle(logo_x, logo_y, approved=False, faded=False, big=False):
    name = f'<text x="75" y="{logo_y + 56}" text-anchor="middle" font-size="{13 if big else 9}" font-weight="800" letter-spacing="1" fill="#4b5470" font-family="Inter">HALDEN</text>'
    op = ".55" if faded else "1"
    return f"""<svg width="150" height="230" viewBox="0 0 150 230" opacity="{op}">
<rect x="55" y="6" width="40" height="26" rx="6" fill="#4b5470"/>
<path d="M50 32 L100 32 L112 62 L112 214 Q112 224 102 224 L48 224 Q38 224 38 214 L38 62 Z" fill="#e7e9f0" stroke="#4b5470" stroke-width="3"/>
<circle cx="{logo_x + 17}" cy="{logo_y + 17}" r="17" fill="{'#12a27e' if approved else '#8662f2'}"/>
<text x="{logo_x + 17}" y="{logo_y + 24}" text-anchor="middle" font-size="20" font-weight="800" fill="#fff" font-family="Inter">H</text>{name}
</svg>"""


PR = [
    ("v1", "Logo top corner", bottle(46, 74, faded=True), "Superseded", "sl", "2 Oct"),
    ("v2", "Logo centred", bottle(58, 120, approved=True), "Approved", "g", "8 Oct"),
    ("v3", "Logo centred, larger name", bottle(58, 120, big=True), "Needs new approval", "a", "15 Oct"),
]
pr = ""
for v, t, art, st, tone, dt in PR:
    pr += f"""<div class="pf card {tone}"><div class="ph"><b class="mono">{v}</b><span class="chip {tone}">{st}</span></div>
<div class="art">{art}</div><b class="pt">{t}</b><span class="mono pd">Proof sent {dt}</span></div>"""
P(
    "recorded-proof-approval",
    "Build proofing into the order, with recorded approval",
    "Approve a version, not a conversation",
    "Each proof is a numbered version. Production runs only from the one with a recorded sign-off.",
    f"""
<div class="pfs">{pr}</div>
<div class="rec card">
  <span class="tag g">{icon("stamp", 15)} Approval record</span>
  <div class="rr"><span>Version</span><b class="mono">v2</b></div>
  <div class="rr"><span>Approved by</span><b>R. Mehta, Head of People</b></div>
  <div class="rr"><span>When</span><b class="mono">9 Oct, 16:02</b></div>
  <div class="rr"><span>Change after approval</span><b>New version, new sign-off</b></div>
  <div class="trl">
    <div><span class="mono">v1 · 2 Oct</span><em class="chip sl">Changes requested</em></div>
    <div><span class="mono">v2 · 8 Oct</span><em class="chip g">Approved 9 Oct</em></div>
    <div><span class="mono">v3 · 15 Oct</span><em class="chip a">Awaiting sign-off</em></div>
  </div>
  <div class="no">{icon("message-square-x", 18)} “I thought we agreed the other one” has nothing to argue about</div>
</div>
""",
    css=SHARED + """
.pfs{position:absolute;left:0;top:0;bottom:0;width:900px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.pf{padding:18px;display:flex;flex-direction:column;align-items:center;gap:8px}
.pf.g{border:2px solid var(--green-line)}.pf.a{border:2px solid #f3dc9b}
.ph{align-self:stretch;display:flex;justify-content:space-between;align-items:center}.ph b{font-size:22px;color:var(--ink)}.ph .chip{font-size:13px;padding:3px 10px}
.art{flex:1;display:flex;align-items:center}
.pt{font-size:17px;color:var(--ink);text-align:center}.pd{font-size:14px;color:var(--mute)}
.rec{position:absolute;right:0;top:0;bottom:0;width:500px;padding:24px;display:flex;flex-direction:column;gap:12px}
.rr{display:flex;justify-content:space-between;gap:12px;font-size:17px;border-bottom:1px solid var(--line);padding-bottom:12px}.rr span{color:var(--mute)}.rr b{color:var(--ink);text-align:right}
.trl{display:flex;flex-direction:column;gap:8px;background:var(--bg);border-radius:12px;padding:12px 14px}.trl div{display:flex;justify-content:space-between;align-items:center;font-size:15px;color:var(--ink)}.trl .chip{font-style:normal;font-size:13px;padding:3px 10px}
.no{margin-top:auto;display:flex;align-items:center;gap:10px;font-size:16px;font-weight:600;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:12px;padding:12px 14px}
""",
)

# ---------------------------------------------------------------- 5 availability vs the deadline, at quoting
NEED, ATP = 400, 340
SHORT = NEED - ATP
QUOTE_DAY = date(2026, 10, 20)
LEAD, CUSTOM, SHIP = 28, 10, 3
ARRIVE_BY = date(2026, 12, 11)
supplier_in = QUOTE_DAY + timedelta(days=LEAD)
done = supplier_in + timedelta(days=CUSTOM)
lands = done + timedelta(days=SHIP)
assert SHORT == 60 and d(supplier_in) == "17 Nov" and d(lands) == "30 Nov" and lands < ARRIVE_BY
# a second scenario where the same check fails: quoting three weeks later
LATE_Q = date(2026, 11, 10)
late_lands = LATE_Q + timedelta(days=LEAD + CUSTOM + SHIP)
assert d(late_lands) == "21 Dec" and late_lands > ARRIVE_BY
T0 = date(2026, 10, 20)
TS = (date(2026, 12, 24) - T0).days
TW = 880


def tx(dt):
    return (dt - T0).days / TS * TW


def lane(start, label):
    s = tx(start)
    a = tx(start + timedelta(days=LEAD))
    b = tx(start + timedelta(days=LEAD + CUSTOM))
    c = tx(start + timedelta(days=LEAD + CUSTOM + SHIP))
    return (f'<div class="sg2 sup" style="left:{s:.0f}px;width:{a - s:.0f}px">Supplier {LEAD} d</div>'
            f'<div class="sg2 cus" style="left:{a:.0f}px;width:{b - a:.0f}px">Engrave {CUSTOM} d</div>'
            f'<div class="sg2 shp" style="left:{b:.0f}px;width:{c - b:.0f}px"></div>'
            f'<div class="lnd" style="left:{c + 8:.0f}px">{label} {d(start + timedelta(days=LEAD + CUSTOM + SHIP))}</div>')


P(
    "check-stock-against-the-date",
    "Check availability against the deadline at quoting",
    "Ask “in time?”, not just “in stock?”",
    f"A {NEED}-bottle order with {ATP} available to promise. Whether the other {SHORT} arrive in time depends on when you check.",
    f"""
<div class="atp card">
  <span class="tag p">{icon("boxes", 15)} At quoting</span>
  <div class="bb2"><div class="have" style="width:{ATP / NEED * 100:.0f}%"><b class="mono">{ATP}</b><span>available to promise</span></div><div class="need"><b class="mono">{SHORT}</b><span>short</span></div></div>
  <div class="rsv">{icon("lock", 15)} {ATP} reserved for this quote, so a second quote can't promise them too</div>
</div>
<div class="tlc card">
  <div class="tlh"><span class="tag sl">{icon("calendar-range", 15)} Can the {SHORT} arrive in time?</span><span class="dl">{icon("flag", 15)} Arrive by {d(ARRIVE_BY)}</span></div>
  <div class="tla">
    <div class="ddl" style="left:{tx(ARRIVE_BY):.0f}px"></div>
    <div class="row3"><span class="rl3 ok">{icon("circle-check", 16)} Checked at quoting, {d(QUOTE_DAY)}</span><div class="trk">{lane(QUOTE_DAY, "lands")}</div></div>
    <div class="row3"><span class="rl3 bad">{icon("circle-x", 16)} Found at packing, {d(LATE_Q)}</span><div class="trk">{lane(LATE_Q, "lands")}</div></div>
  </div>
  <div class="opt2"><span>Options while the client is still deciding:</span><em>{icon("repeat", 14)} Swap to the 600 ml bottle, 520 in stock</em><em>{icon("split", 14)} Ship {ATP} now, {SHORT} later</em></div>
</div>
""",
    css=SHARED + """
.atp{position:absolute;left:0;right:0;top:0;height:170px;padding:20px 24px;display:flex;flex-direction:column;gap:12px}
.bb2{display:flex;height:60px;border-radius:12px;overflow:hidden}
.have{background:var(--green-bg);border:2px solid var(--green-line);border-radius:12px 0 0 12px;display:flex;align-items:center;gap:10px;padding:0 18px}
.need{flex:1;background:repeating-linear-gradient(45deg,#fde3e4 0 10px,#fff4f4 10px 20px);border:2px dashed var(--red);border-radius:0 12px 12px 0;display:flex;align-items:center;gap:10px;padding:0 18px}
.have b{font-size:26px;color:var(--green)}.need b{font-size:26px;color:var(--red)}.bb2 span{font-size:15px;font-weight:600;color:var(--body)}
.rsv{display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600;color:var(--p700)}
.tlc{position:absolute;left:0;right:0;top:190px;bottom:0;padding:18px 24px;display:flex;flex-direction:column;gap:10px}
.tlh{display:flex;justify-content:space-between;align-items:center}
.dl{display:flex;align-items:center;gap:6px;font-size:16px;font-weight:700;color:var(--red)}
.tla{position:relative;flex:1;display:flex;flex-direction:column;justify-content:center;gap:16px}
.row3{display:grid;grid-template-columns:310px 1fr;align-items:center}
.rl3{display:flex;align-items:center;gap:8px;font-size:16px;font-weight:700}.rl3.ok{color:var(--green)}.rl3.bad{color:var(--red)}
.trk{position:relative;height:40px;width:""" + str(TW) + """px}
.sg2{position:absolute;top:0;height:40px;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:700;white-space:nowrap}
.sg2.sup{background:var(--p100);color:var(--p700);border-radius:10px 0 0 10px}.sg2.cus{background:var(--p200);color:var(--p700)}.sg2.shp{background:var(--p400);border-radius:0 10px 10px 0}
.lnd{position:absolute;top:9px;font-size:15px;font-weight:700;color:var(--ink);white-space:nowrap}
.ddl{position:absolute;top:-6px;bottom:-6px;margin-left:310px;border-left:3px dashed var(--red)}
.opt2{display:flex;align-items:center;gap:10px;font-size:15px;color:var(--mute)}
.opt2 em{display:flex;align-items:center;gap:6px;font-style:normal;font-weight:700;color:var(--p700);background:var(--p50);border-radius:999px;padding:6px 12px}
""",
    foot=f"Illustrative example · supplier lead time {LEAD} days, engraving {CUSTOM} days, shipping {SHIP} days",
)

# ---------------------------------------------------------------- 6 sequence backward: the real finalise-by date
EVENT = date(2026, 12, 11)
BW = [("Shipping transit", 3, "truck"), ("Production & engraving", 12, "factory"), ("Proofing & approval", 5, "stamp")]
cur = EVENT
marks = [("Arrive by", EVENT)]
for t, n, _ in BW:
    cur -= timedelta(days=n)
    marks.append((t, cur))
FINAL = cur
CLIENT_GUESS = EVENT - timedelta(days=14)
assert d(FINAL) == "21 Nov" and d(CLIENT_GUESS) == "27 Nov"
total = sum(n for _, n, _ in BW)
BWW = 1360
blocks = ""
x = BWW
for t, n, ic in BW:
    w = n / (total + 4) * BWW
    x -= w
    blocks += f'<div class="bk2" style="left:{x:.0f}px;width:{w - 6:.0f}px"><span>{icon(ic, 18)} {t}</span><b class="mono">{n} days</b></div>'
def bx(dt):
    return BWW - (EVENT - dt).days / (total + 4) * BWW


RULER = "".join(f'<div class="tk2" style="left:{bx(EVENT - timedelta(days=k)):.0f}px"><span class="mono">{d(EVENT - timedelta(days=k))}</span></div>' for k in (0, 7, 21))
P(
    "finalise-by-date",
    "Sequence production backward from the arrival date",
    "The real deadline is weeks before the event",
    f"Arrive by {d(EVENT)}, minus transit, production and proofing: final details are due {d(FINAL)}.",
    f"""
<div class="bwc card">
  <div class="bks">{blocks}
    <div class="evt">{icon("flag", 16)} Event · {d(EVENT)}</div>
    <div class="fin" style="left:{x - 6:.0f}px">{icon("lock", 16)} Final details due · {d(FINAL)}</div>
    {RULER}
    <div class="cg" style="left:{bx(CLIENT_GUESS):.0f}px"><div class="cgl"><span>{icon("user", 14)} Client assumes {d(CLIENT_GUESS)}</span><em>{(CLIENT_GUESS - FINAL).days} days too late</em></div></div>
  </div>
</div>
<div class="em card">
  <span class="tag p">{icon("mail", 15)} Order confirmation · sent with the quote</span>
  <p>Your gifts arrive by <b>{d(EVENT)}</b>. To hold that date we need the <b>final recipient list and proof sign-off by {d(FINAL)}</b>. Changes after that move the delivery date.</p>
</div>
""",
    css=SHARED + """
.bwc{position:absolute;left:0;right:0;top:0;height:330px;padding:22px 32px}
.tk2{position:absolute;top:150px;height:14px;border-left:2px solid #c3c8d6}.tk2 span{position:absolute;top:16px;left:0;transform:translateX(-50%);font-size:13px;font-weight:600;color:var(--faint);white-space:nowrap}
.cg{position:absolute;top:30px;height:200px;border-left:3px dashed var(--amber)}
.cgl{position:absolute;top:150px;left:10px;display:flex;align-items:center;gap:10px;white-space:nowrap}.cgl span{display:flex;align-items:center;gap:6px;font-size:15px;font-weight:700;color:var(--amber)}.cgl em{font-style:normal;font-size:14px;font-weight:700;color:var(--red);background:var(--red-bg);border-radius:999px;padding:3px 10px}
.bks{position:relative;height:240px;margin-top:40px}
.bk2{position:absolute;top:30px;height:110px;border-radius:14px;background:var(--p100);border:2px solid var(--p300);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}
.bk2 span{display:flex;align-items:center;gap:6px;font-size:16px;font-weight:700;color:var(--p700);white-space:nowrap}.bk2 b{font-size:20px;color:var(--ink)}
.evt{position:absolute;right:0;top:-32px;display:flex;align-items:center;gap:6px;font-size:17px;font-weight:700;color:var(--green)}
.fin{position:absolute;top:-32px;transform:translateX(-100%);display:flex;align-items:center;gap:6px;font-size:17px;font-weight:700;color:var(--red);white-space:nowrap;padding-right:10px;border-right:3px solid var(--red);height:176px;align-items:flex-start}
.guess{position:absolute;left:32px;top:200px;display:flex;align-items:center;gap:14px;font-size:16px}
.guess span{display:flex;align-items:center;gap:6px;color:var(--mute);font-weight:600}.guess b{color:var(--ink)}.guess em{font-style:normal;font-weight:700;color:var(--red);background:var(--red-bg);border-radius:999px;padding:3px 12px}
.em{position:absolute;left:0;right:0;bottom:0;height:170px;padding:22px 28px;display:flex;flex-direction:column;gap:10px;border-left:6px solid var(--p600)}
.em p{font-size:21px;line-height:1.5;color:var(--body)}.em p b{color:var(--ink)}
""",
)

# ---------------------------------------------------------------- 7 Nova Core: structured line config carried to the order
P(
    "nova-core-gift-order",
    "How Nova Core supports custom and bulk gift orders",
    "The spec travels with the order, not in an email",
    "Custom options captured as line-item data on the quote, live stock at quoting, and the order record keeps it all.",
    f"""
<div class="win qx">
  <div class="wb"><i></i><i></i><i></i><span>Nova Core · CPQ · Quote Q-6127 · {CLIENT}</span></div>
  <div class="qxb">
    <div class="ln2"><b>Steel bottle 750 ml</b><span class="mono">250</span></div>
    <div class="cfg">
      <div><span>Variant split</span><b>Black 150 · Silver 100</b></div>
      <div><span>Customisation</span><b>Laser engraving · logo centred</b></div>
      <div><span>Packaging</span><b>Gift box + insert card</b></div>
    </div>
    <div class="ln2 sm"><b>Printed insert card</b><span class="mono">250</span></div>
    <div class="cfg"><div><span>Message</span><b>“Thank you for 2026”</b></div></div>
    <div class="stk">{icon("warehouse", 16)} Available to promise now: <b class="mono">Bengaluru 180 · Delhi 160</b><span class="chip g">340 ≥ 250 needed</span></div>
  </div>
</div>
<svg class="ar2" width="70" height="520" viewBox="0 0 70 520"><path d="M0 260 L52 260" stroke="#6d5df6" stroke-width="4"/><path d="M50 248 L66 260 L50 272 Z" fill="#6d5df6"/><circle cx="4" cy="260" r="7" fill="#6d5df6"/></svg>
<div class="od2 card">
  <span class="tag p">{icon("clipboard-list", 15)} Order SO-9944 · for fulfilment</span>
  <div class="of"><span>Ship-by</span><b>8 Dec · hard date</b></div>
  <div class="of"><span>Recipients</span><b>249 · list v3 attached</b></div>
  <div class="of"><span>Customisation</span><b>Laser · logo centred</b></div>
  <div class="of"><span>Packaging</span><b>Gift box + insert card</b></div>
  <div class="of"><span>Arrive-by</span><b>11 Dec · client event</b></div>
  <div class="of"><span>Ships from</span><b>Bengaluru 180 · Delhi 70</b></div>
  <div class="ok3">{icon("circle-check", 18)} Whoever fulfils it sees what was agreed</div>
</div>
""",
    css=SHARED + """
.qx{position:absolute;left:0;top:0;bottom:0;width:790px;display:flex;flex-direction:column}
.qxb{flex:1;padding:20px 24px;display:flex;flex-direction:column;gap:14px}
.ln2.sm b,.ln2.sm span{font-size:18px}
.ln2{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid var(--line);padding-bottom:12px}.ln2 b{font-size:22px;color:var(--ink)}.ln2 span{font-size:22px;font-weight:700;color:var(--ink)}
.cfg{display:flex;flex-direction:column;gap:10px;border-left:3px solid var(--p300);padding-left:16px}
.cfg div{display:grid;grid-template-columns:170px 1fr;align-items:center;font-size:17px}.cfg span{color:var(--mute)}.cfg b{color:var(--ink);background:var(--p50);border-radius:8px;padding:8px 12px}
.stk{margin-top:auto;display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:16px;color:var(--body);background:var(--green-bg);border:1px solid var(--green-line);border-radius:12px;padding:12px 14px}.stk b{color:var(--green)}.stk .chip{margin-left:auto;font-size:13px;padding:3px 10px}
.ar2{position:absolute;left:800px;top:0}
.od2{position:absolute;right:0;top:0;bottom:0;width:550px;padding:24px;display:flex;flex-direction:column;gap:12px;border:2px solid var(--p300)}
.of{display:flex;justify-content:space-between;font-size:17px;border-bottom:1px solid var(--line);padding:6px 0 12px}.of span{color:var(--mute)}.of b{color:var(--ink)}
.ok3{margin-top:auto;display:flex;align-items:center;gap:10px;font-size:16px;font-weight:600;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:12px;padding:12px 14px}
""",
)
