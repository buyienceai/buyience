"""Helpers for blog infographic slides.

Each post has scripts/blog-images/<slug>/build.py that imports this module,
writes one HTML file per slide, then `render.cjs <slug>` turns them into webp.

    python3 scripts/blog-images/<slug>/build.py
    NODE_PATH=<dir with playwright> node scripts/blog-images/render.cjs <slug>
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ICON_DIR = os.path.join(HERE, "..", "..", "node_modules", "lucide-react", "dist", "esm", "icons")


def icon(name, size=24, color="currentColor", stroke=2):
    """Inline SVG for a lucide icon (read from node_modules/lucide-react)."""
    if name == "indian-rupee":  # dollars only, see usd()
        name = "dollar-sign"
    src = open(os.path.join(ICON_DIR, f"{name}.mjs")).read()
    alias = re.search(r"export \{ default \} from '\./([\w-]+)\.mjs'", src)
    if alias and "__iconNode" not in src:  # renamed icons re-export the new name
        return icon(alias.group(1), size, color, stroke)
    body = src.split("__iconNode = [", 1)[1].split("];", 1)[0]
    parts = []
    for tag, attrs in re.findall(r'\[\s*"(\w+)",\s*\{([^}]*)\}\s*\]', body):
        kv = re.findall(r'(\w+):\s*"([^"]*)"', attrs)
        a = " ".join(f'{k}="{v}"' for k, v in kv if k != "key")
        parts.append(f"<{tag} {a}/>")
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
        f'stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round">{"".join(parts)}</svg>'
    )


# Website content shows prices in US dollars only (CEO rule, 22 Dec 2026). The older slides were
# written with rupee examples, so page() converts them. Write new slides in $ and none of this runs.
# The divisor keeps an example realistic: a ₹1,240 box of bolts becomes $12.40. Default is 1 (₹18.40 -> $18.40).
# Amounts in lakh always become thousands: ₹6.2L -> $6.2K.
USD_DIVISOR = {
    **dict.fromkeys(
        [
            "ai-quote-generation-in-b2b-what-is-real-vs-marketing",
            "b2b-corporate-gifting-at-scale-quoting-bulk-pricing-and-order-management",
            "b2b-reordering-is-broken-and-why-that-matters",
            "composable-commerce-for-b2b-a-decision-guide",
            "corporate-gifting-rfps-streamlining-the-quote-to-order-process",
            "cpq-for-manufacturers-ending-the-sku-explosion-spreadsheet-marathon",
            "how-b2b-teams-manage-customer-specific-pricing-at-scale",
            "how-to-quote-custom-branded-corporate-gifts-without-a-spreadsheet",
            "mach-architecture-for-modern-b2b-commerce",
            "managing-custom-and-bulk-orders-for-corporate-gift-programs",
            "nav-menu",
            "what-b2b-buyers-actually-need-from-a-storefront",
            "what-is-b2b-ecommerce-a-complete-guide",
            "what-is-buyience-a-mordern-b2b-commerce-platform",
            "what-is-mach-architecture-a-complete-guide",
            "where-accounting-software-ends-and-sales-software-begins",
            "why-corporate-gifting-companies-outgrow-shopify-and-what-to-use-instead",
            "why-manufacturers-need-a-modern-b2b-ecommerce-platform-in-2026",
            "why-most-b2b-erp-integrations-fail",
            "woocommerce-b2b-quoting-why-request-a-quote-plugins-arent-quoting",
        ],
        100,
    ),
    **dict.fromkeys(
        [
            "how-distributors-can-automate-quote-to-order-processes-2026-playbook",
            "how-to-run-a-b2b-price-negotiation",
            "multi-warehouse-inventory-for-industrial-suppliers-a-practical-guide",
            "supplier-management-for-distributors-what-to-automate-first",
            "win-probability-scoring-in-b2b-quoting",
        ],
        10,
    ),
}


def usd(text, divisor=1):
    """Rewrite rupee amounts in text as US dollars. Raises if an amount would not be exact to the cent."""

    def amount(m, scale=1):
        raw = m.group(1).replace(",", "")
        cents = round(float(raw) * scale * 100 / divisor, 6)
        if cents != int(cents):
            raise ValueError(f"{m.group(0)} / {divisor} is not exact to the cent")
        value = cents / 100
        if (divisor == 1 and "." in raw) or (divisor != 1 and value < 100) or value != int(value):
            return f"${value:,.2f}"
        return f"${value:,.0f}"

    num = r"(\d+(?:,\d+)*(?:\.\d+)?)"
    text = re.sub(r"₹([\d.]+) → ₹([\d.]+) lakh", r"$\1K → $\2K", text)
    text = re.sub(r"₹([\d.]+–)?([\d.]+)\s?(?:lakh|L)\b", r"$\1\2K", text)
    text = re.sub(r"₹(\d+)k\b", lambda m: amount(m, 1000), text)
    text = re.sub(r"₹" + num, amount, text)
    text = text.replace("₹ lakh", "$ thousand").replace("₹ LAKH", "$ THOUSAND").replace("₹", "$")
    text = text.replace("£", "$")
    return re.sub(r"\bINR\b", "USD", text)


def page(out_dir, name, eyebrow, title, sub, stage, foot="Illustrative example", css=""):
    os.makedirs(out_dir, exist_ok=True)
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../kit.css"><style>{css}</style></head>
<body class="slide"><div class="eyebrow">{eyebrow}</div><div class="title">{title}</div><div class="sub">{sub}</div>
<div class="stage">{stage}</div><div class="foot"><span class="l">{foot}</span><span class="r">buyience.com</span></div></body></html>"""
    slug = os.path.basename(os.path.normpath(out_dir))
    converted = usd(html, USD_DIVISOR.get(slug, 1))
    if converted != html:
        name += "-usd"  # new file name, so browsers don't keep the cached rupee image
    open(os.path.join(out_dir, name + ".html"), "w").write(converted)


def clear(out_dir):
    """Remove old slide HTML so renamed slides don't linger."""
    if os.path.isdir(out_dir):
        for f in os.listdir(out_dir):
            if f.endswith(".html"):
                os.remove(os.path.join(out_dir, f))
