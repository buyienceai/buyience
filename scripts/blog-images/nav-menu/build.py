"""Promo art for the desktop mega-menu feature cards (Platform, Solutions, Integrations).

The card shows the image at roughly 300-420px wide, so everything here is drawn
big: few elements, large icons, labels of 40px and up at 1600x900.

    python3 scripts/blog-images/nav-menu/build.py
    RENDER_OUT=public/nav NODE_PATH=<playwright> node scripts/blog-images/render.cjs nav-menu
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear, icon  # noqa: E402

D = os.path.dirname(os.path.abspath(__file__))
clear(D)

BASE = """
body{width:1600px;height:900px;overflow:hidden;position:relative;padding:0;
background:radial-gradient(1200px 700px at 85% 110%,#e4dafd 0,rgba(228,218,253,0) 60%),linear-gradient(160deg,#fbfaff 0%,#f3efff 100%);font-family:Inter,system-ui,sans-serif;color:var(--ink)}
.blob{position:absolute;border-radius:50%;filter:blur(2px)}
.shadow{box-shadow:0 30px 70px rgba(48,27,140,.16),0 6px 18px rgba(48,27,140,.08)}
"""


def slide(name, body, css):
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../kit.css">
<style>{BASE}{css}</style></head><body>{body}</body></html>"""
    open(os.path.join(D, name + ".html"), "w").write(html)


# ---------------------------------------------------------------- Platform: a live demo call
slide(
    "platform-demo-usd",
    f"""
<div class="win shadow">
  <div class="bar"><i></i><i></i><i></i><span class="live"><b></b>LIVE</span><span class="tm mono">{icon("clock", 30)} 30:00</span></div>
  <div class="screen">
    <div class="q">
      <div class="qh"><span class="k">QUOTE</span><span class="chip p">{icon("sparkles", 26)} AI draft</span></div>
      <div class="ql"><span>Hex bolt M10</span><b class="mono">$0.36</b></div>
      <div class="ql"><span>Washer M10</span><b class="mono">$0.04</b></div>
      <div class="mg"><div class="f"></div><div class="fl"></div></div>
      <div class="ok">{icon("shield-check", 30)} Above margin floor</div>
    </div>
  </div>
</div>
<div class="face f1">{icon("user-round", 70)}</div>
<div class="face f2">{icon("headset", 70)}</div>
<div class="cur">{icon("mouse-pointer-2", 70)}</div>
""",
    """
.win{position:absolute;left:150px;top:110px;width:1060px;height:680px;border-radius:36px;background:#fff;overflow:hidden;border:2px solid #e6e0fb}
.bar{height:96px;display:flex;align-items:center;gap:16px;padding:0 36px;background:#1b1340}
.bar i{width:22px;height:22px;border-radius:50%;background:#4a3f86}
.live{margin-left:24px;display:flex;align-items:center;gap:12px;background:#e5484d;color:#fff;font-weight:800;font-size:30px;letter-spacing:.1em;border-radius:999px;padding:8px 22px}
.live b{width:16px;height:16px;border-radius:50%;background:#fff}
.tm{margin-left:auto;display:flex;align-items:center;gap:12px;color:#fff;font-size:36px;font-weight:600}
.screen{position:absolute;left:0;right:0;top:96px;bottom:0;background:linear-gradient(180deg,#f7f5ff,#efeaff);display:flex;align-items:center;justify-content:center}
.q{width:760px;background:#fff;border-radius:28px;border:2px solid #e6e0fb;padding:34px 40px;box-shadow:0 14px 36px rgba(48,27,140,.10)}
.qh{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}
.qh .k{font-size:28px;font-weight:800;letter-spacing:.16em;color:var(--mute)}
.qh .chip{font-size:28px;padding:10px 20px}
.ql{display:flex;justify-content:space-between;padding:18px 0;border-bottom:2px solid #f0edfb;font-size:40px;font-weight:600;color:var(--ink)}
.mg{position:relative;height:36px;border-radius:18px;background:#ece8fb;margin:34px 0 22px}
.mg .f{position:absolute;left:0;top:0;bottom:0;width:74%;border-radius:18px;background:linear-gradient(90deg,#c9b8fa,#6d5df6)}
.mg .fl{position:absolute;left:56%;top:-12px;bottom:-12px;border-left:5px dashed var(--red)}
.ok{display:flex;align-items:center;gap:14px;color:var(--green);font-size:36px;font-weight:700}
.face{position:absolute;width:190px;height:190px;border-radius:50%;display:flex;align-items:center;justify-content:center;border:10px solid #fff;box-shadow:0 20px 44px rgba(48,27,140,.2)}
.f1{right:150px;top:170px;background:#fde7d2;color:#c2560a}
.f2{right:250px;top:440px;background:#6d5df6;color:#fff}
.cur{position:absolute;left:770px;top:650px;color:#1b1340;filter:drop-shadow(0 6px 10px rgba(0,0,0,.2))}
""",
)

# ---------------------------------------------------------------- Solutions: three businesses, one platform
biz = [
    ("warehouse", "Distributors", "b1"),
    ("store", "Wholesalers", "b2"),
    ("factory", "Manufacturers", "b3"),
]
slide(
    "solutions-who",
    f"""
<svg class="wires" width="1600" height="900" viewBox="0 0 1600 900">
  <path d="M800 260 C 800 420, 310 400, 310 560" stroke="#b39bf7" stroke-width="8" fill="none" stroke-dasharray="18 14"/>
  <path d="M800 260 L 800 560" stroke="#b39bf7" stroke-width="8" fill="none" stroke-dasharray="18 14"/>
  <path d="M800 260 C 800 420, 1290 400, 1290 560" stroke="#b39bf7" stroke-width="8" fill="none" stroke-dasharray="18 14"/>
</svg>
{"".join(f'<div class="biz {c} shadow"><div class="bi">{icon(i, 84)}</div><span>{t}</span></div>' for i, t, c in biz)}
<div class="hub shadow"><div class="hi">{icon("boxes", 80, stroke=1.8)}</div><b>One platform</b></div>
""",
    """
.wires{position:absolute;left:0;top:0}
.biz{position:absolute;top:520px;width:440px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;background:#fff;border:2px solid #e6e0fb;border-radius:34px}
.biz span{font-size:46px;font-weight:800;letter-spacing:-.01em}
.bi{width:130px;height:130px;border-radius:26px;display:flex;align-items:center;justify-content:center}
.b1{left:90px}.b1 .bi{background:#fff1e3;color:#c2560a}
.b2{left:580px}.b2 .bi{background:var(--green-bg);color:var(--green)}
.b3{left:1070px}.b3 .bi{background:#e8f0ff;color:#2f6fe0}
.hub{position:absolute;left:800px;top:250px;transform:translate(-50%,-50%);width:360px;height:360px;border-radius:50%;
background:linear-gradient(145deg,#8b5cf6,#5b3fe0);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;border:14px solid #fff}
.hub b{font-size:44px;font-weight:800}
""",
)

# ---------------------------------------------------------------- Integrations: four plugs into one hub
spokes = [
    ("credit-card", "Payments", "s1", "#fff1e3", "#c2560a"),
    ("truck", "Shipping", "s2", "#e8f0ff", "#2f6fe0"),
    ("megaphone", "Marketing", "s3", "#fdeaf4", "#c0307a"),
    ("search", "SEO", "s4", "#effaf6", "#12a27e"),
]
slide(
    "integrations-hub",
    f"""
<svg class="wires" width="1600" height="900" viewBox="0 0 1600 900">
  <path d="M800 450 C 680 450, 700 200, 590 200" stroke="#b39bf7" stroke-width="9" fill="none"/>
  <path d="M800 450 C 920 450, 900 200, 1010 200" stroke="#b39bf7" stroke-width="9" fill="none"/>
  <path d="M800 450 C 680 450, 700 700, 590 700" stroke="#b39bf7" stroke-width="9" fill="none"/>
  <path d="M800 450 C 920 450, 900 700, 1010 700" stroke="#b39bf7" stroke-width="9" fill="none"/>
</svg>
{"".join(f'<div class="sp {c} shadow"><div class="si" style="background:{bg};color:{fg}">{icon(i, 76)}</div><span>{t}</span><em>{icon("check", 30, stroke=3)}</em></div>' for i, t, c, bg, fg in spokes)}
<div class="hub shadow">{icon("plug-zap", 120, stroke=1.8)}</div>
""",
    """
.wires{position:absolute;left:0;top:0}
.sp{position:absolute;width:520px;display:flex;align-items:center;gap:24px;background:#fff;border:2px solid #e6e0fb;border-radius:30px;padding:24px 28px}
.sp span{font-size:46px;font-weight:800}
.si{width:116px;height:116px;border-radius:24px;display:flex;align-items:center;justify-content:center;flex:none}
.sp em{margin-left:auto;width:54px;height:54px;border-radius:50%;background:var(--green);color:#fff;display:flex;align-items:center;justify-content:center;flex:none}
.s1{left:70px;top:118px}.s2{right:70px;top:118px}.s3{left:70px;top:618px}.s4{right:70px;top:618px}
.hub{position:absolute;left:800px;top:450px;transform:translate(-50%,-50%);width:300px;height:300px;border-radius:50%;
background:linear-gradient(145deg,#8b5cf6,#5b3fe0);color:#fff;display:flex;align-items:center;justify-content:center;border:14px solid #fff}
""",
)
print("built", D)
