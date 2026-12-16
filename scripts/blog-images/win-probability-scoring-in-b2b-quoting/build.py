import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon, page  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = lambda *a, **k: page(D, *a, **k)  # noqa: E731

# Generic "quoting systems" are drawn in neutral slate with no logos; Buyience in purple.
SHARED = """
.ic{width:50px;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic.p{background:var(--p100);color:var(--p700)}.ic.g{background:var(--green-bg);color:var(--green)}
.ic.r{background:var(--red-bg);color:var(--red)}.ic.n{background:#eef0f5;color:#4b5470}.ic.a{background:var(--amber-bg);color:var(--amber)}
.tag{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.tag.n{color:#4b5470}.tag.p{color:var(--p700)}.tag.r{color:var(--red)}.tag.g{color:var(--green)}.tag.a{color:var(--amber)}
.chip.a{background:var(--amber-bg);color:var(--amber);border:1px solid #f3dc9b}
.chip.s{background:#eef0f5;color:#4b5470;border:1px solid #dde1ea}
.win{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;box-shadow:0 14px 34px rgba(27,19,64,.08)}
.wb{display:flex;align-items:center;gap:7px;background:#f1f2f6;padding:12px 16px;font-size:14px;color:var(--mute)}
.wb i{width:11px;height:11px;border-radius:50%;background:#c3c8d6}.wb span{margin-left:10px}
"""

# ---------------------------------------------------------------- 0 hero: a confident 73% under a magnifier
won = [1] * 11 + [0] * 7
dots = "".join(f'<i class="{"wo" if d else "lo"}"></i>' for d in [1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0])
P(
    "a-number-in-a-lab-coat",
    "Win-probability scoring",
    "73% is a strong claim. Can your history back it?",
    "A probability is a frequency. Most B2B segments have too few comparable deals for two digits.",
    f"""
<div class="win q">
  <div class="wb"><i></i><i></i><i></i><span>Quote Q-2291 · Contractor A</span></div>
  <div class="ql">
    <div class="ln"><span>M10 hex bolts × 2,000</span><b class="mono">₹44.60</b></div>
    <div class="ln"><span>Washers × 2,000</span><b class="mono">₹3.10</b></div>
    <div class="ln"><span>Hex nuts × 2,000</span><b class="mono">₹2.40</b></div>
    <div class="ln"><span>Freight</span><b class="mono">₹1,800</b></div>
    <div class="ln"><span>Discount</span><b class="mono">12%</b></div>
  </div>
  <div class="score"><span>Win probability</span><b>73%</b><em>{icon("sparkles", 18)} AI predicted</em></div>
</div>
<div class="lens">
  <svg class="ring" width="420" height="420" viewBox="0 0 420 420"><circle cx="210" cy="210" r="196" fill="#fff" stroke="#4b5470" stroke-width="14"/><line x1="350" y1="350" x2="410" y2="410" stroke="#4b5470" stroke-width="26" stroke-linecap="round"/></svg>
  <div class="in">
    <div class="tag n">{icon("search", 15)} What’s behind it</div>
    <div class="big"><b>18</b><span>comparable<br>past deals</span></div>
    <div class="dots">{dots}</div>
    <div class="lg"><span><i class="wo"></i>won 11</span><span><i class="lo"></i>lost 7</span></div>
    <div class="rng">honest range <b class="mono">≈ 40–80%</b></div>
  </div>
</div>
""",
    css=SHARED + """
.q{position:absolute;left:0;top:0;bottom:0;width:640px}
.ql{padding:12px 24px;display:flex;flex-direction:column;gap:2px}
.ln{display:flex;justify-content:space-between;border-bottom:1px solid var(--line);padding:10px 0;font-size:19px;color:var(--ink)}.ln b{color:var(--ink)}
.score{position:absolute;left:24px;right:24px;bottom:24px;height:170px;border-radius:18px;background:linear-gradient(135deg,#4b5470,#2d3350);color:#fff;padding:20px 26px}
.score span{font-size:15px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;opacity:.75}
.score b{display:block;font-size:96px;line-height:1;font-weight:800;letter-spacing:-.03em}
.score em{position:absolute;right:24px;top:22px;display:flex;gap:6px;align-items:center;font-style:normal;font-size:15px;background:rgba(255,255,255,.14);padding:5px 12px;border-radius:999px}
.lens{position:absolute;left:760px;top:40px;width:420px;height:420px}
.ring{position:absolute;inset:0;overflow:visible;filter:drop-shadow(0 16px 30px rgba(27,19,64,.15))}
.in{position:absolute;left:56px;top:60px;width:308px;display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center}
.big{display:flex;align-items:center;gap:12px}.big b{font-size:72px;line-height:1;font-weight:800;color:var(--red)}.big span{font-size:17px;text-align:left;color:var(--ink);font-weight:600;line-height:1.25}
.dots{display:grid;grid-template-columns:repeat(9,22px);gap:7px}.dots i,.lg i{width:22px;height:22px;border-radius:50%;display:block}
.wo{background:var(--green)}.lo{background:#cfd4e2}
.lg{display:flex;gap:18px;font-size:15px;color:var(--mute)}.lg span{display:flex;gap:6px;align-items:center}.lg i{width:14px;height:14px}
.rng{font-size:16px;color:var(--mute)}.rng b{color:var(--ink);font-size:18px}
""",
)

# ---------------------------------------------------------------- 1 the signals: a quote wired to seven inputs
left = [
    ("percent", "Discount vs this customer’s norm", "12% vs usual 5%"),
    ("shield", "Position against the floor", "2.1 pts of room"),
    ("package-plus", "Order size vs their typical", "3.2× normal"),
    ("calendar-clock", "Recency and cadence", "last order 8 months ago"),
]
right = [
    ("repeat", "Revision count", "round 3"),
    ("timer", "Response latency", "2 days vs usual 6 hrs"),
    ("shapes", "Category pattern", "often shopped around"),
]
lw = "".join(f'<path d="M400 {59 + i * 134} C480 {59 + i * 134} 480 {200 + i * 40} 560 {200 + i * 40}" stroke="#c9b8fa" stroke-width="3" fill="none"/>' for i in range(4))
rw = "".join(f'<path d="M1024 {80 + i * 180} C944 {80 + i * 180} 944 {210 + i * 50} 864 {210 + i * 50}" stroke="#c9b8fa" stroke-width="3" fill="none"/>' for i in range(3))
P(
    "what-drives-the-score",
    "What actually drives it",
    "Seven signals, mostly your own history",
    "The gap between “we compare this quote with past deals” and “our AI predicts” is mostly description.",
    f"""
<svg class="wires" width="1424" height="520" viewBox="0 0 1424 520">{lw}{rw}</svg>
<div class="cl">{"".join(f'<div class="card sg"><div class="ic p">{icon(i, 22)}</div><div><b>{t}</b><span class="mono">{v}</span></div></div>' for i, t, v in left)}</div>
<div class="cr">{"".join(f'<div class="card sg"><div class="ic p">{icon(i, 22)}</div><div><b>{t}</b><span class="mono">{v}</span></div></div>' for i, t, v in right)}</div>
<div class="hub">
  <div class="hq">{icon("file-text", 26)}<b>This quote</b><small>Q-2291 · Contractor A</small></div>
  <div class="vs">{icon("git-compare", 20)} compared with</div>
  <div class="hh">{icon("history", 24)}<b>Your past quotes</b><small>won and lost</small></div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.wires{position:absolute;inset:0}
.cl{position:absolute;left:0;top:0;bottom:0;width:400px;display:flex;flex-direction:column;gap:16px}
.cr{position:absolute;right:0;top:0;bottom:0;width:400px;display:flex;flex-direction:column;gap:20px}
.sg{flex:1;display:flex;gap:14px;align-items:center;padding:0 18px}
.sg b{display:block;font-size:17px;line-height:1.25;color:var(--ink)}.sg span{display:inline-block;margin-top:4px;font-size:14px;color:var(--p700);background:var(--p50);border-radius:8px;padding:2px 8px}
.hub{position:absolute;left:560px;width:304px;top:120px;height:300px;display:flex;flex-direction:column;gap:10px}
.hq,.hh{flex:1;border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center}
.hq{background:#fff;border:2px solid var(--p300);color:var(--p700);box-shadow:0 12px 30px rgba(109,93,246,.15)}
.hh{background:#4b5470;color:#fff}
.hq b,.hh b{font-size:21px}.hq b{color:var(--ink)}.hq small{font-size:14px;color:var(--mute)}.hh small{font-size:14px;opacity:.8}
.vs{display:flex;gap:8px;align-items:center;justify-content:center;font-size:14px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
""",
)


# ---------------------------------------------------------------- 2 why a single percentage misleads: interval bars
def ci(p, n):
    h = 1.96 * math.sqrt(p * (1 - p) / n)
    return max(0, p - h), min(1, p + h)


Y = lambda v: 20 + (1 - v) / 0.6 * 380  # noqa: E731  (40%..100% over 380px)
groups = [("20 comparable deals", 20, 150), ("2,000 comparable deals", 2000, 520)]
bars = ""
for label, n, gx in groups:
    for k, (p, col) in enumerate([(0.71, "#4b5470"), (0.76, "#6d5df6")]):
        x = gx + k * 90
        lo, hi = ci(p, n)
        bars += f'<rect x="{x - 26}" y="{Y(hi):.0f}" width="52" height="{Y(lo) - Y(hi):.0f}" rx="10" fill="{col}" opacity=".16"/>'
        bars += f'<line x1="{x}" y1="{Y(hi):.0f}" x2="{x}" y2="{Y(lo):.0f}" stroke="{col}" stroke-width="4"/>'
        bars += f'<line x1="{x - 14}" y1="{Y(hi):.0f}" x2="{x + 14}" y2="{Y(hi):.0f}" stroke="{col}" stroke-width="4"/><line x1="{x - 14}" y1="{Y(lo):.0f}" x2="{x + 14}" y2="{Y(lo):.0f}" stroke="{col}" stroke-width="4"/>'
        bars += f'<circle cx="{x}" cy="{Y(p):.0f}" r="10" fill="{col}" stroke="#fff" stroke-width="3"/>'
        bars += f'<text x="{x + 20}" y="{Y(p) + 6:.0f}" font-size="18" font-weight="700" fill="{col}" font-family="JetBrains Mono">{int(p * 100)}%</text>'
    bars += f'<text x="{gx + 45}" y="438" text-anchor="middle" font-size="17" font-weight="700" fill="#1b1340" font-family="Inter">{label}</text>'
grid = "".join(f'<line x1="70" y1="{Y(v):.0f}" x2="800" y2="{Y(v):.0f}" stroke="#eeeaf8"/><text x="58" y="{Y(v) + 5:.0f}" text-anchor="end" font-size="14" fill="#9a97b5" font-family="Inter">{int(v * 100)}%</text>' for v in (0.4, 0.6, 0.8, 1.0))
P(
    "71-vs-76-is-noise",
    "Why one percentage misleads",
    "At twenty deals, 71% and 76% are the same number",
    "Two significant figures imply a precision that thin history cannot provide.",
    f"""
<div class="card chart">
  <svg width="820" height="450" viewBox="0 0 820 450">{grid}{bars}
    <text x="240" y="{Y(0.98):.0f}" text-anchor="middle" font-size="15" font-weight="700" fill="#e5484d" font-family="Inter">ranges overlap</text>
    <text x="610" y="{Y(0.86):.0f}" text-anchor="middle" font-size="15" font-weight="700" fill="#12a27e" font-family="Inter">ranges separate</text>
  </svg>
</div>
<div class="probs">
  {"".join(f'<div class="card pb"><div class="ic {c}">{icon(i, 22)}</div><div><b>{t}</b><small>{s}</small></div></div>' for c, i, t, s in [("r", "circle-help", "It can’t be checked", "calibration needs a large scored sample"), ("r", "target", "It implies false precision", "71 vs 76 is noise at this volume"), ("a", "anchor", "It gets anchored on", "more persuasive than its evidence"), ("a", "message-square", "It skips the useful question", "a bare score never prompts “why?”")])}
</div>
""",
    foot="Illustrative: 95% intervals for a simple proportion at each sample size",
    css=SHARED + """
.chart{position:absolute;left:0;top:0;bottom:0;width:880px;padding:20px 20px 0 10px}
.probs{position:absolute;left:910px;right:0;top:0;bottom:0;display:flex;flex-direction:column;gap:12px}
.pb{flex:1;display:flex;gap:14px;align-items:center;padding:0 18px}
.pb b{display:block;font-size:18px;color:var(--ink)}.pb small{font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 3 three honest outputs by history depth
P(
    "three-honest-outputs",
    "Tiers, direction and reasoning",
    "Show what the history can support, and no more",
    "A range when history is rich, direction when it is thin, and only the inputs on a cold start.",
    f"""
<div class="tri">
  <div class="win col">
    <div class="wb"><i></i><i></i><i></i><span>Rich history</span></div>
    <div class="meter"><span>comparable deals</span><div class="bar"><i style="width:92%"></i></div><b class="mono">140</b></div>
    <div class="out">
      <div class="tag g">{icon("chart-line", 15)} Show a range</div>
      <div class="band"><div class="trk"><i style="left:58%;width:22%"></i></div><div class="ax"><span>0%</span><span>50%</span><span>100%</span></div></div>
      <b class="say">Likely to close</b>
      <small>In line with similar accepted quotes</small>
      <div class="rw g">{icon("check", 18)}<span>Discount in line with this customer’s usual</span></div>
      <div class="rw g">{icon("history", 18)}<span>96 of 140 similar quotes were accepted</span></div>
    </div>
  </div>
  <div class="win col">
    <div class="wb"><i></i><i></i><i></i><span>Thin history</span></div>
    <div class="meter"><span>comparable deals</span><div class="bar"><i style="width:30%"></i></div><b class="mono">7</b></div>
    <div class="out">
      <div class="tag a">{icon("arrow-up-right", 15)} Show direction</div>
      <div class="rw">{icon("arrow-up", 18)}<span>Discount deeper than this customer usually needs</span></div>
      <div class="rw">{icon("git-compare", 18)}<span>Similar quotes at this depth went both ways</span></div>
      <div class="wl"><i class="wo"></i><i class="wo"></i><i class="wo"></i><i class="wo"></i><i class="lo"></i><i class="lo"></i><i class="lo"></i><small>4 won · 3 lost</small></div>
    </div>
  </div>
  <div class="win col">
    <div class="wb"><i></i><i></i><i></i><span>Cold start</span></div>
    <div class="meter"><span>comparable deals</span><div class="bar"><i style="width:0%"></i></div><b class="mono">0</b></div>
    <div class="out">
      <div class="tag n">{icon("list", 15)} Show the inputs, no score</div>
      <div class="rw n">{icon("user-plus", 18)}<span>First quote for this account</span></div>
      <div class="rw n">{icon("percent", 18)}<span>Discount 9% against a 22% floor</span></div>
      <div class="rw n">{icon("package", 18)}<span>Order size: no baseline yet</span></div>
      <div class="ns"><s>73%</s><span>no number it can’t stand behind</span></div>
    </div>
  </div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.tri{position:absolute;inset:0;display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.col{display:flex;flex-direction:column}
.meter{display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:center;padding:14px 20px;border-bottom:1px solid var(--line);font-size:14px;color:var(--mute)}
.meter .bar{height:10px;border-radius:6px;background:#eef0f5;overflow:hidden}.meter .bar i{display:block;height:100%;background:var(--p600)}
.meter b{font-size:18px;color:var(--ink)}
.out{flex:1;padding:18px 20px;display:flex;flex-direction:column;gap:12px}
.band .trk{position:relative;height:30px;border-radius:999px;background:#f0f1f5}
.band .trk i{position:absolute;top:0;bottom:0;border-radius:999px;background:linear-gradient(90deg,#5fd0b0,#12a27e)}
.band .ax{display:flex;justify-content:space-between;font-size:13px;color:var(--faint);margin-top:4px}
.say{font-size:26px;line-height:1.1;color:var(--green)}.out small{font-size:15px;color:var(--mute)}
.rw{display:flex;gap:10px;align-items:flex-start;font-size:16px;line-height:1.35;color:var(--ink);border:1px solid #f3dc9b;background:var(--amber-bg);border-radius:12px;padding:10px 12px}
.rw svg{color:var(--amber);flex:none;margin-top:1px}
.rw.g{border-color:var(--green-line);background:var(--green-bg)}.rw.g svg{color:var(--green)}.rw.n{border-color:#dde1ea;background:#f6f7fa}.rw.n svg{color:#4b5470}
.wl{display:flex;gap:6px;align-items:center;margin-top:auto}.wl i{width:18px;height:18px;border-radius:50%}.wl small{margin-left:8px}
.wo{background:var(--green)}.lo{background:#cfd4e2}
.ns{margin-top:auto;display:flex;gap:14px;align-items:center;border:2px dashed #cfd4e2;border-radius:14px;padding:12px 16px}
.ns s{font-size:34px;font-weight:800;color:#c3c8d6}.ns span{font-size:15px;color:var(--mute)}
""",
)

# ---------------------------------------------------------------- 4 compare two versions: the seesaw of odds and margin
P(
    "compare-two-versions",
    "How a rep should use it",
    "Compare two versions of the quote, not two numbers",
    "Odds and margin move in opposite directions. The floor is a hard line; the score is an estimate.",
    f"""
<div class="card ver a">
  <div class="tag n">Version A</div>
  <div class="vr"><span>Discount</span><b class="mono">6%</b></div>
  <div class="vr"><span>Odds</span><b class="o">{icon("minus", 18)} even</b></div>
  <div class="vr"><span>Margin</span><b class="mono g">24%</b></div>
</div>
<div class="saw">
  <svg width="460" height="300" viewBox="0 0 460 300">
    <line x1="20" y1="240" x2="440" y2="240" stroke="#e5484d" stroke-width="3" stroke-dasharray="8 7"/>
    <text x="440" y="268" text-anchor="end" font-size="15" font-weight="700" fill="#e5484d" font-family="Inter">margin floor 22% · hard line</text>
    <path d="M230 150 L200 232 H260 Z" fill="#4b5470"/>
    <g transform="rotate(11 230 150)">
      <rect x="40" y="138" width="380" height="16" rx="8" fill="#6d5df6"/>
      <rect x="40" y="70" width="120" height="66" rx="14" fill="#fff" stroke="#12a27e" stroke-width="3"/>
      <text x="100" y="98" text-anchor="middle" font-size="15" font-weight="700" fill="#12a27e" font-family="Inter">ODDS</text>
      <text x="100" y="124" text-anchor="middle" font-size="19" font-weight="800" fill="#1b1340" font-family="Inter">a bit higher</text>
      <rect x="300" y="70" width="120" height="66" rx="14" fill="#fff" stroke="#c27803" stroke-width="3"/>
      <text x="360" y="98" text-anchor="middle" font-size="15" font-weight="700" fill="#c27803" font-family="Inter">MARGIN</text>
      <text x="360" y="124" text-anchor="middle" font-size="19" font-weight="800" fill="#1b1340" font-family="Inter">−3 pts</text>
    </g>
  </svg>
  <div class="cap">another 3% off: what does it buy?</div>
</div>
<div class="card ver b">
  <div class="tag p">Version B</div>
  <div class="vr"><span>Discount</span><b class="mono">9%</b></div>
  <div class="vr"><span>Odds</span><b class="o up">{icon("arrow-up", 18)} a bit higher</b></div>
  <div class="vr"><span>Margin</span><b class="mono am">21%</b><em class="chip r">{icon("lock", 13)} below floor</em></div>
</div>
<div class="ovr">
  <div class="ic p">{icon("user-round", 22)}</div>
  <div><b>Rep override, reason captured</b><small>“Their procurement contact is new and asked for a quick yes on Version A.”</small></div>
  <span class="chip p">{icon("notebook-pen", 14)} feeds better scoring</span>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.ver{position:absolute;top:0;width:420px;height:370px;padding:22px 24px;display:flex;flex-direction:column;gap:12px}
.ver.a{left:0;border:2px solid #cfd4e2}.ver.b{right:0;border:2px solid var(--p300)}
.vr{flex:1;display:flex;justify-content:space-between;align-items:center;border:1px solid var(--line);border-radius:14px;padding:0 18px;font-size:17px;color:var(--mute);gap:10px}
.vr b{font-size:26px;color:var(--ink);display:flex;gap:6px;align-items:center}.vr b.o{font-size:20px}.vr b.up{color:var(--green)}
.vr b.g{color:var(--green)}.vr b.am{color:var(--red);margin-left:auto}.vr .chip{font-size:13px}
.saw{position:absolute;left:482px;width:460px;top:10px;height:360px;display:flex;flex-direction:column;align-items:center}
.cap{font-size:17px;font-weight:700;color:var(--mute)}
.ovr{position:absolute;left:0;right:0;bottom:0;height:118px;display:flex;gap:16px;align-items:center;padding:0 24px;background:var(--p50);border:1px solid var(--p200);border-radius:20px}
.ovr b{display:block;font-size:19px;color:var(--ink)}.ovr small{font-size:16px;color:var(--body)}.ovr .chip{margin-left:auto;font-size:14px;white-space:nowrap}
""",
)

# ---------------------------------------------------------------- 5 questions for the vendor: an evaluation clipboard
qs = [
    ("What inputs drive it?", "Names each signal", "“The AI learns”"),
    ("What happens on a new customer?", "Shows the inputs, no score", "73% on day one"),
    ("Can a rep see why it scored that way?", "Reasoning on every quote", "Just the number"),
    ("How is it calibrated, on what sample?", "Sample, segments, timeframe", "“94% accurate”"),
    ("Smallest history before a score shows?", "A set threshold", "No threshold"),
]
P(
    "questions-for-the-vendor",
    "Evaluating quoting software",
    "Five questions that separate a system from a slide",
    "Press hardest on calibration: a precise accuracy figure needs a sample, a segment and a timeframe.",
    f"""
<div class="clip">
  <div class="clamp"></div>
  <div class="hd"><span>Question</span><span class="g">{icon("circle-check", 16)} Substantive answer</span><span class="r">{icon("circle-x", 16)} Confident answer</span></div>
  {"".join(f'<div class="qr {"hot" if n == 3 else ""}"><span class="qn">{n + 1}</span><b>{q}</b><span class="ga">{g}</span><span class="ra">{r}</span></div>' for n, (q, g, r) in enumerate(qs))}
  <div class="stamp">press on #4</div>
</div>
""",
    foot="Based on the questions in this article",
    css=SHARED + """
.clip{position:absolute;left:60px;right:60px;top:14px;bottom:0;background:#fff;border:2px solid #d9d4f0;border-radius:22px;padding:30px 30px 20px;display:flex;flex-direction:column;gap:8px;box-shadow:0 18px 40px rgba(27,19,64,.08)}
.clamp{position:absolute;left:50%;top:-22px;width:200px;height:38px;margin-left:-100px;border-radius:10px;background:linear-gradient(180deg,#8a91a8,#4b5470)}
.hd,.qr{display:grid;grid-template-columns:44px 1.4fr 1fr 1fr;gap:14px;align-items:center}
.hd{font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--faint);padding:0 12px 4px}
.hd span:first-child{grid-column:1/3}.hd .g{color:var(--green);display:flex;gap:6px;align-items:center}.hd .r{color:var(--red);display:flex;gap:6px;align-items:center}
.qr{flex:1;border:1px solid var(--line);border-radius:14px;padding:0 12px}
.qr.hot{border:2px solid var(--p300);background:var(--p50)}
.qn{width:32px;height:32px;border-radius:50%;background:var(--p100);color:var(--p700);font-weight:800;display:flex;align-items:center;justify-content:center}
.qr b{font-size:18px;color:var(--ink)}
.ga,.ra{font-size:16px;border-radius:10px;padding:6px 12px;width:fit-content}
.ga{background:var(--green-bg);color:var(--green);border:1px solid var(--green-line)}
.ra{background:var(--red-bg);color:var(--red);border:1px solid var(--red-line)}
.stamp{position:absolute;right:-24px;top:-14px;transform:rotate(8deg);border:4px solid var(--p700);color:var(--p700);font-weight:800;font-size:20px;letter-spacing:.1em;text-transform:uppercase;padding:6px 14px;border-radius:10px;background:#fff}
""",
)

# ---------------------------------------------------------------- 6 Buyience: odds and margin together on a counter-offer
opts = [
    ("Hold at suggested price", "₹43.20", "even", "a", "24.1%", False),
    ("Meet halfway, with Net 30", "₹42.10", "likely", "g", "22.4%", False),
    ("Match their counter", "₹41.00", "very likely", "g", "20.6%", True),
]
P(
    "odds-and-margin-together",
    "How Buyience approaches it",
    "Odds and margin side by side on a counter-offer",
    "The reasoning is visible, and the margin floor is a hard limit that the score never overrides.",
    f"""
<div class="win app">
  <div class="wb"><i></i><i></i><i></i><span>Buyience · Counter-offer on Q-2291</span></div>
  <div class="top">
    <div class="bc"><span>Buyer countered</span><b class="mono">₹41.00</b></div>
    <div class="bc p"><span>{icon("sparkles", 14)} Suggested price</span><b class="mono">₹43.20</b></div>
    <div class="bc r"><span>{icon("lock", 14)} Margin floor</span><b class="mono">22%</b></div>
  </div>
  <div class="th"><span>Option</span><span>Price</span><span>Win probability</span><span>Margin</span></div>
  {"".join(f'<div class="op {"blk" if bad else ""}"><b>{n}</b><span class="mono">{p}</span><span class="chip {c}">{o}</span><span class="mg mono">{m}{"<em>" + icon("lock", 13) + " below floor</em>" if bad else ""}</span></div>' for n, p, o, c, m, bad in opts)}
</div>
<div class="card why">
  <div class="tag p">{icon("brain", 16)} Why it scored this way</div>
  {"".join(f'<div class="wr">{icon(i, 18)}<span>{t}</span></div>' for i, t in [("percent", "Discount 2 pts deeper than this customer’s usual"), ("repeat", "Third revision on this quote"), ("calendar-clock", "Ordered 3 weeks ago, on schedule"), ("history", "Similar accepted quotes in this category")])}
  <div class="nb">{icon("shield-check", 18)} Built on your own quote history</div>
</div>
""",
    foot="Illustrative example",
    css=SHARED + """
.app{position:absolute;left:0;top:0;bottom:0;width:900px;border:2px solid var(--p200)}
.top{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:16px 20px}
.bc{border:1px solid #dde1ea;background:#f6f7fa;border-radius:14px;padding:10px 16px}
.bc span{display:flex;gap:6px;align-items:center;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.bc b{font-size:28px;color:var(--ink)}.bc.p{border-color:var(--p200);background:var(--p50)}.bc.p b{color:var(--p700)}
.bc.r{border-color:var(--red-line);background:var(--red-bg)}.bc.r b{color:var(--red)}
.th,.op{display:grid;grid-template-columns:1.7fr .8fr 1fr 1.1fr;gap:12px;align-items:center;padding:0 20px}
.th{font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--faint);padding-bottom:6px}
.op{height:100px;margin:0 20px 10px;padding:0 16px;border:1px solid var(--line);border-radius:14px;font-size:18px;color:var(--ink)}
.op b{font-size:18px}.op .chip{font-size:14px}
.mg{display:flex;gap:8px;align-items:center;font-size:18px;color:var(--green);font-weight:600}
.blk{background:repeating-linear-gradient(135deg,#fff 0 10px,#fff7f7 10px 20px);border-color:var(--red-line)}
.blk .mg{color:var(--red)}.mg em{font-style:normal;font-family:Inter;font-size:13px;display:flex;gap:4px;align-items:center;background:var(--red-bg);border:1px solid var(--red-line);border-radius:999px;padding:3px 8px}
.why{position:absolute;left:930px;right:0;top:0;bottom:0;padding:20px 22px;display:flex;flex-direction:column;gap:10px;border:2px solid var(--p200)}
.wr{flex:1;display:flex;gap:10px;align-items:center;font-size:16px;line-height:1.3;color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:0 12px}
.wr svg{color:var(--p700);flex:none}
.nb{display:flex;gap:8px;align-items:center;font-size:15px;font-weight:700;color:var(--green)}
""",
)
