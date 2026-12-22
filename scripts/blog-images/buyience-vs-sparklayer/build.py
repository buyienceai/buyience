"""Infographics for /compare/buyience-vs-sparklayer-b2b-layer-or-standalone-b2b-platform.

Hand-built scenes, one picture per idea (see CLAUDE.md "Blog guide images").
Prices and limits come from the page: keep both in sync.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib import clear  # noqa: E402
from scene import *  # noqa: E402,F403

D = os.path.dirname(os.path.abspath(__file__))
clear(D)
P = slides(D)
F = 500

# ---------------------------------------------------------------- 0 hero: trailer or van
car = (f'<path d="M352 420 V344 Q354 326 374 322 L424 316 L470 254 Q478 244 494 244 H586 Q600 244 608 256 L640 318 L668 326 Q684 332 684 350 V420z" fill="{GREEN}"/>'
       + '<path d="M448 316 L486 268 H526 V316z M540 268 H582 L608 316 H540z" fill="#fff"/>' + wheel(430, 424, 42) + wheel(612, 424, 42) + rect(666, 350, 18, 22, "#f5c542", 4))
trailer = rect(40, 296, 250, 118, "#ddd5fc", 8, PURPLE, 5) + line("M290 398 H352", DARK, 9) + wheel(165, 424, 38) + box(58, 238, 54, 56) + box(120, 238, 54, 56, *PAIRS[1]) + box(182, 238, 54, 56, *PAIRS[2])
van = (f'<path d="M836 416 V206 Q836 184 858 184 H1236 Q1252 184 1262 198 L1322 290 L1366 304 Q1384 312 1384 332 V416z" fill="{PURPLE}"/>' + '<path d="M1228 216 L1288 296 H1228z" fill="#fff"/>'
       + rect(862, 212, 336, 128, "#efeaff", 8) + wheel(938, 424, 44) + wheel(1282, 424, 44) + rect(1366, 336, 18, 22, "#f5c542", 4))
P(
    "trailer-or-van",
    "Buyience vs SparkLayer",
    "Hitch a trailer to your car, or drive a van built for trade",
    "SparkLayer adds B2B to the store you already run. Buyience is a separate vehicle, built around quotes.",
    svg(ground(466) + trailer + car + van)
    + T(165, 326, "SparkLayer", 24, 240, "var(--p700)", 800) + T(165, 358, "B2B layer", 19, 240, MUTE, 600) + T(522, 350, "Your store", 23, 200, "#fff", 800)
    + T(1030, 226, "Buyience", 26, 320, "var(--p700)", 800) + T(1030, 264, "Quotes, margin floors<br>and stock on board", 20, 320, INK, 600)
    + T(362, 110, "Keep the car you know", 27, 500, INK, 800) + T(362, 150, "Same theme, checkout and apps", 20, 500, MUTE, 500)
    + T(1110, 74, "Move trade orders across", 27, 520, INK, 800) + T(1110, 114, "More to set up, more control over price", 20, 520, MUTE, 500),
)

# ---------------------------------------------------------------- 1 icing or a cake of its own
def cake(cx, layers, top):
    s, t, y = f'<path d="M{cx - 250} 440 H{cx + 250} Q{cx + 240} 462 {cx + 60} 464 V486 H{cx + 110} V{F} H{cx - 110} V486 H{cx - 60} V464 Q{cx - 240} 462 {cx - 250} 440z" fill="{GREY}"/>', "", 440
    for n, c, e, tc in layers:
        y -= 74
        s += rect(cx - 205, y, 410, 74, c, 8, e, 3)
        t += T(cx, y + (36 if n == "Your apps" else 23), n, 22, 390, tc)
    return s + top(cx, y), t


def icing(cx, y):
    d = f"M{cx - 214} {y + 2} V{y - 58} Q{cx - 214} {y - 78} {cx - 194} {y - 78} H{cx + 194} Q{cx + 214} {y - 78} {cx + 214} {y - 58} V{y + 2}"
    for i in range(9):
        x = cx + 214 - (i + 1) * 428 / 9
        d += f" a{428 / 18:.2f} {16 if i % 2 else 26} 0 0 1 {-428 / 9:.2f} 0"
    return f'<path d="{d}z" fill="{PURPLE}"/>'


def cherry(cx, y):
    return "".join(f'<circle cx="{cx + k * 82}" cy="{y - 17}" r="17" fill="{RED}"/>' + line(f"M{cx + k * 82} {y - 34} q4 -18 16 -24", GREEN, 4) for k in (-2, -1, 0, 1, 2))


a, at = cake(356, [("Your products", "#fbe3cd", ORANGE, INK), ("Your theme and checkout", "#fff3e6", ORANGE, INK), ("Your apps", "#fbe3cd", ORANGE, INK)], icing)
b, bt = cake(1068, [("Cost and margin floor", "#ddd5fc", PURPLE, INK), ("Contract prices", "#efeaff", PURPLE, INK), ("Volume breaks", "#ddd5fc", PURPLE, INK), ("Customer tiers", "#efeaff", PURPLE, INK)], cherry)
P(
    "icing-or-a-cake-of-its-own",
    "Where B2B lives",
    "Icing on your cake, or a cake of its own",
    "With a layer, the store underneath sets some of the limits. With a standalone platform, the pricing rules are the cake.",
    svg(ground(F) + a + b)
    + at + bt + T(356, 160, "SparkLayer", 25, 400, "#fff", 800) + T(356, 40, "One catalogue, retail and trade", 24, 520, INK, 800) + T(356, 76, "The store you run stays the base", 20, 520, MUTE, 500)
    + T(1068, 0, "Buyience", 25, 400, "var(--p700)", 800) + T(1068, 36, "The same rules price quotes and portal orders", 20, 520, MUTE, 500),
)

# ---------------------------------------------------------------- 2 one email, two questions
mail = (f'<g transform="rotate(-1.5 712 250)">' + rect(412, 8, 600, 474, "#fff", 12, DARK, 4) + f'<path d="M412 20 a12 12 0 0 1 12 -12 H1000 a12 12 0 0 1 12 12 V54 H412z" fill="{DARK}"/>' + "".join(f'<circle cx="{436 + i * 22}" cy="31" r="7" fill="{c}"/>' for i, c in enumerate((RED, "#f5c542", GREEN)))
        + rect(440, 176, 250, 36, "#fff1c9", 4) + rect(440, 224, 196, 36, "#fff1c9", 4) + rect(440, 272, 372, 36, "#fbdcdc", 4) + rect(440, 366, 330, 36, "#ddd5fc", 4) + "</g>")
P(
    "one-email-two-questions",
    "One request, followed through both",
    "One ordinary email hides two questions",
    "Both products answer the first one. If the second never comes up in your business, you don’t need to pay for it.",
    svg(mail + line("M330 196 H416 m-13 -11 l13 11 l-13 11", ORANGE, 6) + line("M1094 386 H790 m13 -11 l-13 11 l13 11", PURPLE, 6) + person(92, F, ORANGE, 1.25, "up") + person(1330, F, PURPLE, 1.25, "forward", flip=True))
    + '<div class="ml"><p class="f">From: site contractor</p><p>Hi, can you price these for me?</p><p class="i">600 × M12 bolts</p><p class="i">200 × washers</p><p class="i">1 × stainless grade, not stocked</p><p class="g">Same bolts as last month.</p><p class="i">Can you do a better rate?</p></div>'
    + T(182, 60, "1. How does the buyer ask for a price?", 24, 330, "#b85c14", 800) + T(182, 130, "A basket, a request form<br>and a timeline cover this", 20, 330, MUTE, 500)
    + T(1240, 60, "2. Who decided the new rate, and was it safe?", 24, 330, "var(--p700)", 800) + T(1240, 160, "This needs a price rule, a floor and an approver", 20, 300, MUTE, 500),
    css=".ml{position:absolute;left:444px;top:82px;width:540px;transform:rotate(-1.5deg);font-size:22px;color:var(--ink);font-weight:500}.ml p{margin:0;height:48px;line-height:36px}.ml .f{color:var(--mute);font-size:18px;height:46px}.ml .i{font-weight:700;padding-left:6px}.ml .g{height:46px}",
)

# ---------------------------------------------------------------- 3 the same 120 orders in four plans
Q = 32
jars, jt = "", ""
base = 400
for x, cols, rows, n, name, price, lim, c in [(22, 5, 2, "Starter", "SparkLayer Starter", "$49 a month", "50 orders", ORANGE), (246, 5, 4, "", "SparkLayer Growth", "$149 a month", "100 orders", ORANGE),
                                              (470, 5, 6, "", "SparkLayer Pro", "$299 a month", "150 orders", ORANGE), (704, 20, 10, "", "Buyience Pro", "$179 a month", "1,000 orders", PURPLE)]:
    w, h = cols * Q, rows * Q
    jars += f'<path d="M{x - 10} {base - h - 14} V{base - 6} a14 14 0 0 0 14 14 H{x + w - 4} a14 14 0 0 0 14 -14 V{base - h - 14}" fill="#fff" stroke="{DARK}" stroke-width="6" stroke-linecap="round"/>'
    for k in range(24):
        over = k >= cols * rows
        cy = base - Q / 2 - (k // cols) * Q - (24 if over else 0)
        jars += f'<circle cx="{x + (k % cols + .5) * Q}" cy="{cy}" r="13" fill="{RED if over else c}"/>'
    jt += T(x + w / 2, 424, name, 20, 210, INK, 800) + T(x + w / 2, 452, price, 20, 210, "var(--p700)" if c == PURPLE else "#b85c14", 700) + T(x + w / 2, 480, lim, 18, 210, MUTE, 600)
P(
    "120-orders-in-four-jars",
    "Pricing worked through",
    "Pour 120 orders a month into each plan",
    "At this volume Starter and Growth overflow, so the comparison moves to the two Pro plans.",
    svg(jars) + jt + T(1024, 180, "Room to grow", 26, 500, "var(--p700)", 800) + T(1024, 218, "Below 50 orders a month, SparkLayer costs less", 20, 520, MUTE, 500)
    + T(102, 172, "70 orders over", 19, 180, "var(--red)", 700) + T(326, 172, "20 orders over", 19, 180, "var(--red)", 700),
    foot="Each dot is 5 orders. Buyience shown at the founder price.",
)

# ---------------------------------------------------------------- 4 crash test
wall = "".join(rect(742 + (r % 2) * 24 - 24 + c * 48, 160 + r * 38, 46, 36, "#c9b8fa", 3, PURPLE, 2) for r in range(9) for c in range(2)) + rect(706, 134, 132, 26, PURPLE, 4)
crash = (f'<g transform="translate(-26 38)">' + f'<path d="M330 424 V348 Q332 330 352 326 L402 320 L448 262 Q456 252 472 252 H560 Q574 252 582 264 L612 322 L640 334 Q650 340 646 356 L654 372 L642 390 L650 408 L640 424z" fill="{ORANGE}"/>'
         + '<path d="M426 320 L464 276 H502 V320z M516 276 H556 L580 320 H516z" fill="#fff"/>' + f'<circle cx="546" cy="300" r="16" fill="#f5c542" stroke="{DARK}" stroke-width="3"/>' + line("M530 300 h32 M546 284 v32", DARK, 3) + wheel(408, 424, 38) + wheel(590, 424, 38) + "</g>")
star = "".join(f'<path d="M{x} {y} l{8 * s} {18 * s} l{20 * s} {3 * s} l{-15 * s} {13 * s} l{4 * s} {20 * s} l{-17 * s} {-10 * s} l{-17 * s} {10 * s} l{4 * s} {-20 * s} l{-15 * s} {-13 * s} l{20 * s} {-3 * s}z" fill="#f5c542" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"/>' for x, y, s in ((664, 246, 1.1), (618, 200, .8), (676, 176, .7)))
marks = "".join(rect(20 + i * 84, 488, 42, 14, DARK if i % 2 else "#f5c542") for i in range(10))
P(
    "crash-test-the-price",
    "How to test both in two weeks",
    "Crash-test the price before you buy",
    "Drive a below-cost discount at each product during its trial and watch what stops it.",
    svg(line("M0 502 H860", DARK, 5) + marks + line("M70 330 H230 M40 372 H210 M90 414 H236", GREY, 5, "26 14") + wall + crash + star
        + rect(930, 20, 480, 484, "#fff", 12, DARK, 5) + rect(1090, 0, 160, 44, GREY, 10) + "".join(rect(966, 92 + i * 80, 34, 34, "#fff", 6, PURPLE, 4) + (tick(972, 109 + i * 80, PURPLE) if i < 3 else "") for i in range(5)))
    + T(772, 106, "Margin floor", 20, 170, "var(--p700)", 800) + T(462, 388, "−30%", 26, 120, "#fff", 800) + T(300, 70, "Discount below cost", 26, 420, "#b85c14", 800) + T(300, 108, "Does anything stop it, or does the quote go out?", 20, 460, MUTE, 500)
    + '<div class="cl"><p>Pick five real orders</p><p>Load only what they need</p><p>Have a rep rebuild them</p><p>Try to break the price</p><p>Order as the buyer, on a phone</p></div>',
    css=".cl{position:absolute;left:1020px;top:84px;font-size:23px;font-weight:700;color:var(--ink)}.cl p{margin:0;height:80px;line-height:50px;white-space:nowrap}",
)
