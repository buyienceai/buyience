import itertools
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# One illustrative pump used on every slide (the post's 4 × 3 × 5 × 2 × 8 = 960).
# Constraints (from the post's examples): motor above 5.5 kW needs seal B,
# bronze body excludes ports 6 and 7 (80, 100 mm), semi-open impeller needs a port of 40 mm or more.
# Note: never name a class .l or .r here (the footer uses them).
BODY = ["Cast iron", "Ductile iron", "Bronze", "Stainless 316"]
IMP = ["Closed", "Semi-open", "Vortex"]
MOTOR = [1.5, 3, 5.5, 7.5, 11]
SEAL = ["A · single", "B · double"]
PORT = [25, 32, 40, 50, 65, 80, 100, 125]


def ok(b, i, m, s, p):
    if m > 5.5 and s == 0:
        return False
    if b == 2 and p in (80, 100):
        return False
    if i == 1 and p < 40:
        return False
    return True


TOTAL = 4 * 3 * 5 * 2 * 8
VALID = sum(ok(b, i, m, s, p) for b, i, m, s, p in itertools.product(range(4), range(3), MOTOR, range(2), PORT))
assert TOTAL == 960 and VALID == 656

SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.rd{background:var(--red-bg);color:var(--red)}.ic.n{background:#eef0f5;color:#4b5470}.ic.a{background:var(--amber-bg);color:var(--amber)}
.tag{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.tag.n{color:#4b5470}.tag.p{color:var(--p700)}.tag.rd{color:var(--red)}.tag.g{color:var(--green)}.tag.a{color:var(--amber)}
.chip.a{background:var(--amber-bg);color:var(--amber);border:1px solid #f3dc9b}
.chip.s{background:#eef0f5;color:#4b5470;border:1px solid #dde1ea}
.win{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;box-shadow:0 14px 34px rgba(27,19,64,.08)}
.wb{display:flex;align-items:center;gap:7px;background:#f1f2f6;padding:12px 16px;font-size:14px;color:var(--mute)}
.wb i{width:11px;height:11px;border-radius:50%;background:#c3c8d6}.wb span{margin-left:10px}
.wb.xl{background:#e9f3ec;color:#2f6b45}
"""

# ---------------------------------------------------------------- 0 hero: 960 spreadsheet rows vs five option groups and rules
codes = []
for b, i, m, s, p in itertools.islice(itertools.product(range(4), range(3), MOTOR, range(2), PORT), 0, 400, 37):
    codes.append((f"PMP-{'CDBS'[b]}{'CSV'[i]}-{m:g}-{'AB'[s]}-{p}", ok(b, i, m, s, p)))
rows = "".join(
    f'<div class="sr{" bad" if not v else ""}"><span class="mono">{c}</span><span class="mono">₹{40_000 + n * 2_350:,}</span>'
    f'<span>{icon("circle-help", 16) if not v else ""}</span></div>'
    for n, (c, v) in enumerate(codes[:10])
)
groups = [("Body", 4), ("Impeller", 3), ("Motor", 5), ("Seal", 2), ("Port", 8)]
P(
    "rules-not-rows",
    "CPQ for manufacturers",
    "Store the rules, not 960 rows",
    "Five option groups, a few constraints and pricing rules produce any valid pump on demand.",
    f"""
<div class="win sheet">
  <div class="wb xl"><i></i><i></i><i></i><span>{icon("sheet", 15)}</span><span>pump_options_matrix_v7_FINAL.xlsx</span></div>
  <div class="sh"><span>Variant SKU</span><span>Price</span><span></span></div>
  {rows}
  <div class="fade"></div>
  <div class="cnt"><b class="mono">row 10 of 960</b><span>{icon("circle-help", 15)} can these be built?</span></div>
</div>
<div class="arrow">{icon("arrow-right", 40, "#6d5df6", 2.5)}</div>
<div class="card rules">
  <span class="tag p">{icon("sliders-horizontal", 15)} CPQ model</span>
  <div class="grp">{"".join(f'<div class="g"><b>{n}</b><span class="mono">{k}</span><div class="dots">{"".join("<i></i>" for _ in range(k))}</div></div>' for n, k in groups)}</div>
  <div class="rl">
    <div class="rr">{icon("link", 16)}<span class="mono">motor &gt; 5.5 kW → seal B</span></div>
    <div class="rr">{icon("ban", 16)}<span class="mono">bronze ✕ port 80, 100</span></div>
    <div class="rr">{icon("link", 16)}<span class="mono">semi-open impeller → port ≥ 40</span></div>
    <div class="rr">{icon("indian-rupee", 16)}<span class="mono">base + option premiums</span></div>
  </div>
  <div class="out">
    <div class="oi">{icon("circle-check", 26, "#12a27e")}</div>
    <div><b class="mono">PMP-SV-7.5-B-65</b><small>Stainless · vortex · 7.5 kW · seal B · 65 mm</small></div>
    <div class="op"><b class="mono">₹80,200</b><small>valid, priced</small></div>
  </div>
</div>
""",
    css=SHARED + """
.sheet{position:absolute;left:0;top:0;bottom:0;width:640px}
.sh,.sr{display:grid;grid-template-columns:1fr 130px 30px;gap:10px;padding:0 20px;align-items:center}
.sh{height:40px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--faint);border-bottom:1px solid var(--line);background:#fafbfd}
.sr{height:36px;font-size:16px;color:var(--body);border-bottom:1px solid #f0eff7}
.sr span:nth-child(2){text-align:right;color:var(--mute)}
.sr.bad{background:var(--red-bg)}.sr.bad span:first-child{color:var(--red)}.sr.bad svg{color:var(--red)}
.fade{position:absolute;left:0;right:0;bottom:56px;height:140px;background:linear-gradient(180deg,rgba(255,255,255,0),#fff)}
.cnt{position:absolute;left:0;right:0;bottom:0;height:56px;display:flex;justify-content:space-between;align-items:center;padding:0 20px;border-top:1px solid var(--line);font-size:15px;color:var(--red);font-weight:600;background:#fff}
.cnt b{color:var(--ink);font-size:17px}.cnt span{display:flex;gap:6px;align-items:center}
.arrow{position:absolute;left:660px;top:236px;width:64px;height:64px;border-radius:50%;background:var(--p100);display:flex;align-items:center;justify-content:center}
.rules{position:absolute;right:0;top:0;bottom:0;width:680px;padding:24px 28px;border:2px solid var(--p300)}
.grp{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:16px}
.g{background:var(--p50);border:1px solid var(--p200);border-radius:14px;padding:12px 12px 14px}
.g b{display:block;font-size:16px;color:var(--ink)}.g span{font-size:26px;font-weight:700;color:var(--p700)}
.dots{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}.dots i{width:12px;height:12px;border-radius:4px;background:var(--p400)}
.rl{display:flex;flex-direction:column;gap:8px;margin-top:16px}
.rr{display:flex;gap:10px;align-items:center;font-size:16px;color:var(--ink);background:#f6f7fa;border:1px solid #e3e6ee;border-radius:10px;padding:7px 14px}
.rr svg{color:var(--p700)}
.out{position:absolute;left:28px;right:28px;bottom:24px;display:flex;align-items:center;gap:14px;background:var(--green-bg);border:2px solid var(--green-line);border-radius:16px;padding:14px 18px}
.out b{display:block;font-size:19px;color:var(--ink)}.out small{font-size:14px;color:var(--mute)}
.op{margin-left:auto;text-align:right}.op b{color:var(--green);font-size:24px}
""",
)

# ---------------------------------------------------------------- 1 variants multiply: 4 × 3 × 5 × 2 × 8 = 960, one more group → 3,840
cols = [
    ("Body", BODY, "box"),
    ("Impeller", IMP, "fan"),
    ("Motor", [f"{m:g} kW" for m in MOTOR], "zap"),
    ("Seal", ["A", "B"], "circle-dot"),
    ("Port", [f"{p} mm" for p in PORT], "circle"),
]
mult = '<div class="x">×</div>'.join(
    f'<div class="oc{" wide" if n == "Port" else ""}"><div class="oh">{icon(ic, 16)} {n}<b class="mono">{len(o)}</b></div>'
    + "".join(f'<span class="op">{v}</span>' for v in o)
    + "</div>"
    for n, o, ic in cols
)
W = 990
bars = [
    ("If options added up", "4 + 3 + 5 + 2 + 8", 22, "n"),
    ("They multiply", "4 × 3 × 5 × 2 × 8", 960, "p"),
    ("Add one group of 4", "960 × 4", 3840, "rd"),
]
P(
    "variants-multiply",
    "Why SKU explosion resists catalogue management",
    "Options multiply. They don't add up.",
    "One pump with five option groups is 960 variants. One more group of four makes it 3,840.",
    f"""
<div class="mx">{mult}<div class="x">=</div><div class="tot"><b class="mono">960</b><small>variants</small></div></div>
<div class="card bars">
  {"".join(f'<div class="br"><div class="bl"><b>{t}</b><small class="mono">{f}</small></div><div class="bt"><div class="bf {c}" style="width:{max(6, round(v / 3840 * W))}px"></div><span class="mono bv {c}">{v:,}</span></div></div>' for t, f, v, c in bars)}
</div>
""",
    css=SHARED + """
.mx{position:absolute;left:0;right:0;top:0;height:262px;display:flex;align-items:flex-start;gap:10px}
.oc{flex:1;display:flex;flex-direction:column;gap:6px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 12px;height:262px}
.oh{display:flex;align-items:center;gap:6px;font-size:15px;font-weight:700;color:var(--ink);margin-bottom:3px}.oh svg{color:var(--p700)}
.oh b{margin-left:auto;background:var(--p100);color:var(--p700);border-radius:8px;padding:0 8px;font-size:15px}
.op{font-size:15px;color:var(--body);background:var(--p50);border:1px solid var(--p100);border-radius:8px;height:38px;display:flex;align-items:center;padding:0 10px;white-space:nowrap}
.oc.wide{flex:1.5;display:grid;grid-template-columns:1fr 1fr;align-content:start}.oc.wide .oh{grid-column:1/3}
.x{font-size:34px;font-weight:700;color:var(--p400);align-self:center}
.tot{width:190px;height:262px;border-radius:16px;background:var(--p700);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;flex:none}
.tot b{font-size:62px;line-height:1}.tot small{font-size:18px;opacity:.85}
.bars{position:absolute;left:0;right:0;bottom:0;height:226px;padding:22px 28px;display:flex;flex-direction:column;justify-content:space-between}
.br{display:flex;align-items:center;gap:18px}
.bl{width:236px;flex:none}.bl b{display:block;font-size:18px;color:var(--ink)}.bl small{font-size:14px;color:var(--mute)}
.bt{flex:1;display:flex;align-items:center;gap:12px}
.bf{height:34px;border-radius:8px}.bf.n{background:#c3c8d6}.bf.p{background:var(--p500)}.bf.rd{background:var(--red)}
.bv{font-size:24px;font-weight:700}.bv.n{color:#4b5470}.bv.p{color:var(--p700)}.bv.rd{color:var(--red)}
""",
)

# ---------------------------------------------------------------- 2 most combinations are invalid: three constraint grids
def grid(rows, cols, bad, rl, cl):
    head = '<div class="gc"></div>' + "".join(f'<div class="gc h">{c}</div>' for c in cl)
    body = ""
    for r in range(rows):
        body += f'<div class="gc rh">{rl[r]}</div>'
        for c in range(cols):
            x = (r, c) in bad
            body += f'<div class="gc {"no" if x else "yes"}">{icon("x", 16) if x else ""}</div>'
    return f'<div class="gr" style="grid-template-columns:118px repeat({cols},1fr)">{head}{body}</div>'


g1 = grid(2, 5, {(0, 3), (0, 4)}, ["Seal A", "Seal B"], [f"{m:g}" for m in MOTOR])
g2 = grid(4, 8, {(2, 5), (2, 6)}, ["Cast iron", "Ductile", "Bronze", "Stainless"], [str(p) for p in PORT])
g3 = grid(3, 8, {(1, 0), (1, 1)}, ["Closed", "Semi-open", "Vortex"], [str(p) for p in PORT])
P(
    "most-combinations-invalid",
    "Why SKU explosion resists catalogue management",
    "Many of the 960 can't be built",
    "Three constraints alone rule out a third. A flat SKU list can't say which, and real lines have dozens.",
    f"""
<div class="card cg a1"><div class="ch">{icon("zap", 16)} Motor kW × seal<span class="rule mono">above 5.5 kW needs seal B</span></div>{g1}</div>
<div class="card cg a2"><div class="ch">{icon("box", 16)} Body × port mm<span class="rule mono">bronze excludes 80, 100</span></div>{g2}</div>
<div class="card cg a3"><div class="ch">{icon("fan", 16)} Impeller × port mm<span class="rule mono">semi-open needs ≥ 40</span></div>{g3}</div>
<div class="card res">
  <div class="rn"><small>On paper</small><b class="mono">960</b></div>
  <div class="rbar"><div class="rv" style="width:{VALID / TOTAL * 100:.1f}%"></div><div class="ri" style="width:{(TOTAL - VALID) / TOTAL * 100:.1f}%"></div></div>
  <div class="rleg"><span class="gv">{icon("circle-check", 18)} <b class="mono">{VALID}</b> buildable</span><span class="iv">{icon("circle-x", 18)} <b class="mono">{TOTAL - VALID}</b> invalid · {round((TOTAL - VALID) / TOTAL * 100)}%</span></div>
  <div class="who">{icon("brain", 18)} Today these rules live in one engineer's head and a spreadsheet margin.</div>
</div>
""",
    css=SHARED + """
.cg{position:absolute;padding:16px 18px}
.a1{left:0;top:0;width:520px;height:160px}.a2{left:0;top:178px;width:520px;height:342px}
.a3{left:540px;top:0;right:0;height:250px}
.ch{display:flex;align-items:center;gap:8px;font-size:16px;font-weight:700;color:var(--ink);margin-bottom:10px}.ch svg{color:var(--p700)}
.rule{margin-left:auto;font-size:12px;font-weight:600;color:var(--red);background:var(--red-bg);border-radius:6px;padding:2px 8px}
.gr{display:grid;gap:4px}
.gc{height:30px;border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:13px}
.a2 .gc{height:52px}.a3 .gc{height:44px}
.gc.h{height:20px;color:var(--mute);font-family:var(--mono)}
.gc.rh{justify-content:flex-start;color:var(--body);font-size:14px}
.gc.yes{background:var(--green-bg);border:1px solid var(--green-line)}
.gc.no{background:var(--red-bg);border:1.5px solid var(--red);color:var(--red)}
.res{position:absolute;left:540px;right:0;top:270px;bottom:0;padding:22px 26px;display:flex;flex-direction:column;gap:14px;border:2px solid var(--p300)}
.rn{display:flex;align-items:baseline;gap:12px}.rn small{font-size:16px;color:var(--mute)}.rn b{font-size:30px;color:var(--ink)}
.rbar{display:flex;height:34px;border-radius:9px;overflow:hidden}
.rv{background:var(--green)}.ri{background:repeating-linear-gradient(135deg,var(--red) 0 8px,#f07e81 8px 16px)}
.rleg{display:flex;justify-content:space-between;font-size:17px}.rleg span{display:flex;gap:7px;align-items:center}
.gv{color:var(--green)}.iv{color:var(--red)}.rleg b{font-size:20px}
.who{display:flex;gap:10px;align-items:center;font-size:16px;color:var(--amber);background:var(--amber-bg);border-radius:10px;padding:10px 14px;margin-top:auto}
""",
    foot="Illustrative example: one pump, three of its constraints",
)

# ---------------------------------------------------------------- 3 the spreadsheet marathon and what it costs
steps = [
    ("Look up base price", "₹42,000", "", 3),
    ("Add stainless premium", "+₹14,500", "", 3),
    ("Check vortex fits 7.5 kW", "ask engineering", "w", 9),
    ("Add 65 mm port", "+₹1,300", "", 2),
    ("Motor, seal, total, retype", "₹78,400", "x", 3),
]
costs = [
    ("timer", "Slow", "20 min a quote, longer for the best-margin products", "a"),
    ("copy", "Pricing drifts", "Three saved copies, three stainless premiums", "a"),
    ("factory", "Invalid builds reach the factory", "Found in planning, after the customer agreed", "rd"),
    ("user-round", "Knowledge sits with one person", "Complex quotes wait when they're away", "a"),
    ("calendar-clock", "Lead times guessed", "Promised dates come from memory", "a"),
]
P(
    "spreadsheet-marathon",
    "The actual cost of the spreadsheet approach",
    "Twenty minutes, one quote, five risks",
    "Every configured quote is built by hand from an options matrix, and the costs compound.",
    f"""
<div class="cp c3"><span class="mono">matrix_v5 copy.xlsx</span><b class="mono">stainless +₹11,800</b></div>
<div class="cp c2"><span class="mono">matrix_v6 (rep laptop).xlsx</span><b class="mono">stainless +₹12,900</b></div>
<div class="win sheet">
  <div class="wb xl"><i></i><i></i><i></i><span>{icon("sheet", 15)}</span><span>pump_options_matrix_v7_FINAL.xlsx</span><span class="tm">{icon("timer", 15)} 20:00</span></div>
  {"".join(f'<div class="st {c}"><span class="sn mono">{n + 1}</span><span>{t}</span><b class="mono">{v}</b><small class="mono">{mn} min</small></div>' for n, (t, v, c, mn) in enumerate(steps))}
  <div class="miss">{icon("triangle-alert", 17)} Missed: stainless + seal B adds ₹1,800. Quote goes out at ₹78,400, not ₹80,200.</div>
</div>
<div class="costs">
  {"".join(f'<div class="card cr{" hot" if c == "rd" else ""}"><div class="ic {c}">{icon(i, 22)}</div><div><b>{t}</b><small>{s}</small></div></div>' for i, t, s, c in costs)}
</div>
""",
    css=SHARED + """
.sheet{position:absolute;left:28px;top:60px;bottom:0;width:720px;z-index:3}
.cp{position:absolute;width:720px;height:60px;border-radius:16px;background:#f3f4f7;border:1px solid #dde1ea;display:flex;justify-content:space-between;align-items:flex-start;padding:8px 18px;font-size:13px;color:var(--mute)}
.cp b{color:#4b5470}.c3{left:0;top:0;z-index:1;opacity:.8}.c2{left:14px;top:28px;z-index:2;background:#f7f8fa}
.tm{margin-left:auto !important;display:flex;gap:6px;align-items:center;font-weight:700;color:var(--amber)}
.st{display:grid;grid-template-columns:36px 1fr 150px 64px;gap:10px;align-items:center;height:68px;padding:0 20px;border-bottom:1px solid #f0eff7;font-size:17px;color:var(--ink)}
.st b{text-align:right;color:var(--ink);font-size:17px}.st small{text-align:right;color:var(--faint);font-size:14px}
.sn{width:28px;height:28px;border-radius:8px;background:#eef0f5;color:#4b5470;display:flex;align-items:center;justify-content:center;font-size:14px}
.st.w b{color:var(--amber);font-size:15px}.st.w small{color:var(--amber);font-weight:700}
.st.x{background:#fafbfd}
.miss{position:absolute;left:16px;right:16px;bottom:16px;display:flex;gap:10px;align-items:center;font-size:15px;font-weight:600;color:var(--red);background:var(--red-bg);border:1px solid var(--red-line);border-radius:12px;padding:10px 14px}
.costs{position:absolute;right:0;top:0;bottom:0;width:620px;display:flex;flex-direction:column;justify-content:space-between}
.cr{height:92px;display:flex;gap:16px;align-items:center;padding:0 22px}
.cr b{display:block;font-size:19px;color:var(--ink)}.cr small{font-size:15px;color:var(--mute)}
.cr.hot{border:2px solid var(--red-line);background:#fffafa}
""",
)

# ---------------------------------------------------------------- 4 what CPQ stores: three rule sets feeding a configurator
sel = [
    ("Body", "Stainless 316", "+₹14,500", ""),
    ("Impeller", "Vortex", "+₹2,600", ""),
    ("Motor", "7.5 kW", "+₹12,400", ""),
    ("Seal", "B · double", "+₹5,600", "lock"),
    ("Port", "65 mm", "+₹1,300", ""),
]
P(
    "what-cpq-stores",
    "What CPQ actually does differently",
    "Rules in, a valid quote out",
    "Option groups, constraint rules and pricing rules feed a configurator that won't build anything invalid.",
    f"""
<div class="src">
  <div class="card rs"><div class="ic p">{icon("layers", 22)}</div><div><b>Option groups</b><small class="mono">Body 4 · Impeller 3 · Motor 5<br>Seal 2 · Port 8</small></div></div>
  <div class="card rs"><div class="ic p">{icon("link", 22)}</div><div><b>Constraint rules</b><small class="mono">motor &gt; 5.5 kW → seal B<br>bronze ✕ port 80, 100</small></div></div>
  <div class="card rs"><div class="ic p">{icon("indian-rupee", 22)}</div><div><b>Pricing rules</b><small class="mono">base ₹42,000 + premiums<br>stainless + seal B → +₹1,800</small></div></div>
</div>
<svg class="wires" width="200" height="520" viewBox="0 0 200 520">
  <path d="M0 80 C100 80 100 260 200 260" stroke="#c9b8fa" stroke-width="3" fill="none"/>
  <path d="M0 260 H200" stroke="#c9b8fa" stroke-width="3" fill="none"/>
  <path d="M0 440 C100 440 100 260 200 260" stroke="#c9b8fa" stroke-width="3" fill="none"/>
  <circle cx="200" cy="260" r="7" fill="#6d5df6"/>
</svg>
<div class="win cfg">
  <div class="wb"><i></i><i></i><i></i><span>Configure · Process pump PMP</span><span class="vb">{icon("shield-check", 15)} Validation on</span></div>
  <div class="body">
    <div class="opts">
      {"".join(f'<div class="o"><span class="on">{n}</span><span class="ov">{v}</span><span class="mono pr">{p}</span></div>' for n, v, p, k in sel)}
      <div class="lk">{icon("lock", 15)} Seal A unavailable: required B above 5.5 kW</div>
    </div>
    <div class="sum">
      <div class="sr"><span>Base</span><b class="mono">₹42,000</b></div>
      <div class="sr"><span>Options</span><b class="mono">₹36,400</b></div>
      <div class="sr rl">{icon("link", 14)}<span>Stainless + seal B</span><b class="mono">₹1,800</b></div>
      <div class="tot"><span>Unit price</span><b class="mono">₹80,200</b></div>
      <div class="ok">{icon("circle-check", 17)} Valid configuration</div>
      <div class="cq">{icon("file-text", 17)} Create quote</div>
    </div>
  </div>
</div>
""",
    css=SHARED + """
.src{position:absolute;left:0;top:0;bottom:0;width:440px;display:flex;flex-direction:column;justify-content:space-between}
.rs{height:156px;display:flex;gap:16px;align-items:center;padding:0 22px}
.rs b{display:block;font-size:21px;color:var(--ink);margin-bottom:6px}.rs small{font-size:14px;line-height:1.55;color:var(--body)}
.wires{position:absolute;left:440px;top:0}
.cfg{position:absolute;left:640px;right:0;top:0;bottom:0;border:2px solid var(--p300)}
.vb{margin-left:auto !important;display:flex;gap:6px;align-items:center;font-weight:700;color:var(--green)}
.body{display:grid;grid-template-columns:1fr 290px;gap:18px;padding:18px}
.o{display:grid;grid-template-columns:96px 1fr 96px;align-items:center;height:66px;border:1px solid var(--line);border-radius:12px;padding:0 14px;margin-bottom:8px;font-size:17px}
.on{font-size:14px;color:var(--mute)}.ov{font-weight:600;color:var(--ink)}.pr{text-align:right;color:var(--p700);font-size:15px}
.o:nth-child(4){border:2px solid var(--p300);background:var(--p50)}
.lk{display:flex;gap:8px;align-items:center;font-size:14px;font-weight:600;color:var(--mute);background:#f3f4f7;border:1px dashed #c3c8d6;border-radius:10px;padding:8px 12px}
.sum{background:#fafbfd;border:1px solid var(--line);border-radius:16px;padding:16px 18px;display:flex;flex-direction:column;gap:10px}
.sr{display:flex;align-items:center;gap:6px;font-size:16px;color:var(--mute)}.sr b{margin-left:auto;color:var(--ink)}
.sr.rl{color:var(--p700)}
.tot{border-top:1px solid var(--line);padding-top:12px;display:flex;justify-content:space-between;align-items:baseline;font-size:16px;color:var(--ink);font-weight:600}
.tot b{font-size:28px;color:var(--ink)}
.cq{display:flex;gap:8px;align-items:center;justify-content:center;font-size:16px;font-weight:700;color:#fff;background:var(--p700);border-radius:10px;padding:11px 12px}
.ok{margin-top:auto;display:flex;gap:8px;align-items:center;font-size:16px;font-weight:700;color:var(--green);background:var(--green-bg);border:1px solid var(--green-line);border-radius:10px;padding:10px 12px}
""",
)

# ---------------------------------------------------------------- 5 maintain 17 things, not 1,024 rows
def block(n, cls):
    return f'<div class="blk {cls}">{"<i></i>" * n}</div>'


rules17 = [("g", f"Group {k + 1}") for k in range(5)] + [("c", f"C{k + 1}") for k in range(12)]
P(
    "maintain-rules-not-rows",
    "What CPQ actually does differently",
    "1,024 rows to maintain, or 17 things",
    "Five option groups of four is 1,024 rows. As rules, it's five groups and a dozen constraints.",
    f"""
<div class="card side rw">
  <div class="sh"><span class="tag n">{icon("table", 15)} Store rows</span><b class="mono big n">1,024 → 4,096</b></div>
  <div class="blks">{block(1024, "now")}{block(1024, "add")}{block(1024, "add")}{block(1024, "add")}</div>
  <div class="cap"><span><i class="sw now"></i>5 groups of 4 options</span><span><i class="sw add"></i>after a sixth group: × 4</span></div>
</div>
<div class="card side ru">
  <div class="sh"><span class="tag p">{icon("list-checks", 15)} Store rules</span><b class="mono big p">17 → 18</b></div>
  <div class="tiles">
    {"".join(f'<div class="t {k}">{icon("layers" if k == "g" else "link", 24)}<span class="mono">{t}</span></div>' for k, t in rules17)}
    <div class="t new">{icon("plus", 18)}<span class="mono">Group 6</span></div>
  </div>
  <div class="cap"><span><i class="sw g"></i>5 option groups</span><span><i class="sw c"></i>12 constraints</span><span><i class="sw nw"></i>sixth group adds 1</span></div>
</div>
""",
    css=SHARED + """
.side{position:absolute;top:0;bottom:0;width:690px;padding:22px 26px;display:flex;flex-direction:column}
.rw{left:0}.ru{right:0;border:2px solid var(--p300)}
.sh{display:flex;justify-content:space-between;align-items:center}
.big{font-size:30px;font-weight:700}.big.n{color:var(--red)}.big.p{color:var(--p700)}
.blks{flex:1;display:grid;grid-template-columns:repeat(2,176px);gap:14px;margin:18px 0 14px;align-content:center;justify-content:center}
.blk{display:grid;grid-template-columns:repeat(32,1fr);gap:1px;aspect-ratio:1}
.blk i{background:#9aa0b8;border-radius:1px}
.blk.add i{background:#f3b4b6}
.tiles{flex:1;display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin:18px 0 14px;align-content:center}
.t{height:100px;border-radius:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;font-size:14px}
.t.g{background:var(--p100);color:var(--p700);border:1px solid var(--p200)}
.t.c{background:#f6f7fa;color:#4b5470;border:1px solid #e3e6ee}
.t.new{background:#fff;color:var(--green);border:2px dashed var(--green)}
.cap{display:flex;gap:22px;font-size:15px;color:var(--mute)}.cap span{display:flex;gap:8px;align-items:center}
.sw{width:14px;height:14px;border-radius:4px;display:inline-block}
.sw.now{background:#9aa0b8}.sw.add{background:#f3b4b6}.sw.g{background:var(--p300)}.sw.c{background:#dde1ea}.sw.nw{border:2px dashed var(--green)}
""",
    foot="Illustrative example: counts from the post",
)

# ---------------------------------------------------------------- 6 distributor vs manufacturer: where the complexity sits
P(
    "manufacturers-vs-distributors",
    "Why this matters more for manufacturers",
    "The quote is also a build instruction",
    "A distributor prices a fixed product. A manufacturer's quote tells the factory what to make.",
    f"""
<div class="lane dl">
  <div class="lh"><span class="tag n">{icon("warehouse", 15)} Distributor</span><small>complexity in pricing</small></div>
  <div class="flow">
    <div class="box n"><div class="ic n">{icon("package", 22)}</div><div><b>Fixed product</b><small class="mono">M10 hex bolt, zinc</small></div></div>
    <div class="ar">{icon("arrow-right", 26, "#9aa0b8")}</div>
    <div class="layers"><span class="chip s">Customer tier</span><span class="chip s">Volume break</span><span class="chip s">Contract rate</span></div>
    <div class="ar">{icon("arrow-right", 26, "#9aa0b8")}</div>
    <div class="box n"><div class="ic n">{icon("receipt", 22)}</div><div><b>Price</b><small>wrong = mispriced deal</small></div></div>
  </div>
</div>
<div class="lane ml">
  <div class="lh"><span class="tag p">{icon("factory", 15)} Manufacturer</span><small>complexity in the product definition</small></div>
  <div class="flow">
    <div class="box p spec"><div class="ic p">{icon("sliders-horizontal", 22)}</div><div><b>Specification</b><small class="mono">SS · vortex · 7.5 kW · B · 65</small></div></div>
    <div class="ar">{icon("arrow-right", 26, "#6d5df6")}</div>
    <div class="box p"><div class="ic p">{icon("file-text", 22)}</div><div><b>Quote</b><small>one document, two jobs</small></div></div>
    <svg class="fork" width="90" height="140" viewBox="0 0 90 140"><path d="M0 70 C45 70 45 18 90 18 M0 70 C45 70 45 122 90 122" stroke="#c9b8fa" stroke-width="3" fill="none"/></svg>
    <div class="two">
      <div class="box g"><div class="ic g">{icon("handshake", 20)}</div><div><b>Commercial</b><small class="mono">₹80,200 a unit to the customer</small></div></div>
      <div class="box a"><div class="ic a">{icon("wrench", 20)}</div><div><b>Manufacturing</b><small>build spec, cost and lead time for the factory</small></div></div>
    </div>
  </div>
  <div class="warn">{icon("triangle-alert", 16)} A wrong configuration commits the factory to something it may not be able to build at the assumed cost</div>
</div>
""",
    css=SHARED + """
.lane{position:absolute;left:0;right:0;border-radius:24px;padding:18px 26px}
.dl{top:0;height:170px;background:#f6f7fa;border:1px solid #dde1ea}
.ml{bottom:0;height:330px;background:#fff;border:2px solid var(--p300);box-shadow:0 14px 34px rgba(109,93,246,.1)}
.lh{display:flex;gap:14px;align-items:baseline}.lh small{font-size:15px;color:var(--mute)}
.flow{display:flex;align-items:center;gap:16px;margin-top:16px}
.dl .flow{justify-content:space-between}.dl .box{min-width:300px}.dl .chip{font-size:18px;padding:10px 18px}
.box{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 18px;min-width:250px}
.box b{display:block;font-size:19px;color:var(--ink)}.box small{font-size:14px;color:var(--mute)}
.box.p{border-color:var(--p200)}.spec{min-width:330px}
.box.g{border:1px solid var(--green-line);background:var(--green-bg);width:560px}
.box.a{border:1px solid #f3dc9b;background:var(--amber-bg);width:560px}
.layers{display:flex;gap:8px}
.ar{display:flex}
.two{display:flex;flex-direction:column;gap:18px}
.fork{flex:none;margin:0 -16px}
.warn{position:absolute;left:26px;right:26px;bottom:16px;display:flex;gap:10px;align-items:center;font-size:15px;font-weight:600;color:var(--red);background:var(--red-bg);border:1px solid var(--red-line);border-radius:12px;padding:10px 14px}
""",
)

# ---------------------------------------------------------------- 7 what to model first: six steps, one family
st = [
    ("layers", "One product family", "Most quoted, not most complex", '<span class="chip p">Process pumps</span>'),
    ("brain", "Constraints first", "Write down what's in people's heads", '<span class="chip s mono">3 rules found</span>'),
    ("indian-rupee", "Pricing as rules", "Base plus modifiers, combos explicit", '<span class="chip s mono">+₹1,800 combo</span>'),
    ("history", "Check 20 real quotes", "Rebuild last quarter's quotes", '<div class="mini">' + "".join(f'<i class="{c}"></i>' for c in ["m"] * 16 + ["b"] * 3 + ["v"]) + '</div><div class="lg"><span><i class="m"></i>16 match</span><span><i class="b"></i>3 model bugs</span><span><i class="v"></i>1 priced inconsistently</span></div>'),
    ("calendar-clock", "Lead time in the model", "Dates from the configuration", '<span class="chip s mono">11 kW · B → 6 wk</span>'),
    ("copy-plus", "Expand family by family", "Each one faster than the last", '<div class="fam"><i></i><i></i><i class="nx"></i></div>'),
]
P(
    "model-one-family-first",
    "What to model first",
    "Prove it on one family, then expand",
    "Big-bang CPQ projects stall. A family at a time pays off from the first one.",
    f"""
<div class="steps">
  {"".join(f'<div class="card stp" style="height:{250 + k * 54}px"><div class="top"><span class="num">{k + 1}</span><div class="ic p">{icon(i, 22)}</div></div><b>{t}</b><small>{d}</small><div class="ex">{x}</div></div>' for k, (i, t, d, x) in enumerate(st))}
</div>
""",
    css=SHARED + """
.steps{position:absolute;left:0;right:0;bottom:0;display:flex;align-items:flex-end;gap:16px}
.stp{flex:1;display:flex;flex-direction:column;gap:8px;padding:20px 18px}
.stp:nth-child(1){border:2px solid var(--p300)}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px}
.stp b{font-size:20px;line-height:1.2;color:var(--ink)}.stp small{font-size:15px;line-height:1.4;color:var(--mute)}
.ex{margin-top:auto}.ex .chip{font-size:14px}
.mini{display:grid;grid-template-columns:repeat(5,1fr);gap:5px}
.mini i,.lg i{height:18px;border-radius:4px;display:block}
.mini i.m,.lg i.m{background:var(--green)}.mini i.b,.lg i.b{background:var(--red)}.mini i.v,.lg i.v{background:var(--amber)}
.lg{display:flex;flex-direction:column;gap:3px;margin-top:10px;font-size:13px;color:var(--mute)}.lg span{display:flex;gap:7px;align-items:center}.lg i{width:12px;height:12px}
.fam{display:flex;gap:8px}.fam i{width:52px;height:52px;border-radius:10px;background:var(--p300)}.fam i.nx{background:#fff;border:2px dashed var(--p400)}
""",
)

# ---------------------------------------------------------------- 8 the hard part: getting constraints out of heads
said = ["“Never that impeller with the 11 kW.”", "“Bronze? Not with the big flanges.”", "“Over 5.5 you need the double seal.”", "“The 11 kW ones take longer, always.”"]
P(
    "constraints-out-of-heads",
    "The thing people underestimate",
    "The hard part is getting rules out of heads",
    "Experienced staff know the constraints without thinking of them as knowledge. Extraction takes sessions.",
    f"""
<div class="card who">
  <div class="av">{icon("hard-hat", 40, "#4b5470")}</div>
  <b>Senior applications engineer</b><small>18 years on this pump line</small>
  {"".join(f'<div class="bub">{q}</div>' for q in said)}
  <div class="nd">{icon("file-x", 16)} None of it written down</div>
</div>
<div class="mid">
  {"".join(f'<div class="ses"><div class="ic {c}">{icon(i, 20)}</div><div><b>{t}</b><small>{s}</small></div></div>' for i, t, s, c in [("users", "Sessions", "walk through real quotes", "p"), ("monitor-cog", "Prototype", "build it in the configurator", "p"), ("message-square-x", "“No, that's not right”", "a wrong build surfaces a rule", "a")])}
</div>
<div class="win doc">
  <div class="wb"><i></i><i></i><i></i><span>constraint-model · process pumps</span></div>
  <div class="code mono">
    <div><em>IF</em> motor &gt; 5.5 kW <em>THEN</em> seal = B</div>
    <div><em>IF</em> body = bronze <em>EXCLUDE</em> port 80, 100</div>
    <div><em>IF</em> impeller = semi-open <em>REQUIRE</em> port ≥ 40</div>
    <div class="nw"><em>IF</em> stainless <em>AND</em> seal B <em>ADD</em> ₹1,800</div>
    <div class="lt"><em>IF</em> motor = 11 kW <em>LEAD</em> 6 weeks</div>
    <div class="more">+ 7 more from sessions 2 and 3</div>
  </div>
  <div class="asset">{icon("gem", 18)} Documented: an asset that outlives the project</div>
</div>
""",
    css=SHARED + """
.who{position:absolute;left:0;top:0;bottom:0;width:430px;padding:22px 24px;display:flex;flex-direction:column;gap:6px;background:#f6f7fa;border:1px solid #dde1ea}
.av{width:72px;height:72px;border-radius:50%;background:#e3e6ee;display:flex;align-items:center;justify-content:center;margin-bottom:6px}
.nd{margin-top:auto;display:flex;gap:8px;align-items:center;font-size:15px;font-weight:600;color:var(--amber);background:var(--amber-bg);border-radius:10px;padding:9px 12px}
.who b{font-size:20px;color:var(--ink)}.who small{font-size:15px;color:var(--mute);margin-bottom:8px}
.bub{position:relative;background:#fff;border:1px solid #dde1ea;border-radius:14px 14px 14px 4px;padding:10px 14px;font-size:16px;font-style:italic;color:var(--body);margin-top:8px}
.mid{position:absolute;left:460px;top:0;bottom:0;width:370px;display:flex;flex-direction:column;justify-content:center;gap:18px}
.mid:before{content:"";position:absolute;left:24px;top:40px;bottom:40px;width:3px;background:var(--p200)}
.ses{position:relative;display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 18px;box-shadow:0 8px 24px rgba(27,19,64,.04)}
.ses b{display:block;font-size:18px;color:var(--ink)}.ses small{font-size:14px;color:var(--mute)}
.doc{position:absolute;right:0;top:0;bottom:0;width:564px;border:2px solid var(--p300)}
.code{padding:18px 20px;display:flex;flex-direction:column;gap:10px;font-size:17px;color:var(--ink)}
.code div{background:var(--p50);border:1px solid var(--p200);border-radius:10px;padding:12px 14px}
.code em{font-style:normal;font-weight:700;color:var(--p700)}
.code .lt{background:var(--amber-bg);border-color:#f3dc9b}.code .lt em{color:var(--amber)}
.code .more{background:none;border:1px dashed var(--p300);color:var(--mute);font-size:15px}
.code .nw{background:var(--green-bg);border-color:var(--green-line)}.code .nw em{color:var(--green)}
.asset{position:absolute;left:20px;right:20px;bottom:18px;display:flex;gap:10px;align-items:center;font-size:16px;font-weight:700;color:var(--p700);background:var(--p100);border-radius:12px;padding:12px 16px}
""",
)
