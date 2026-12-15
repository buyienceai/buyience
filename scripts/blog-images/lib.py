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


def page(out_dir, name, eyebrow, title, sub, stage, foot="Illustrative example", css=""):
    os.makedirs(out_dir, exist_ok=True)
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../kit.css"><style>{css}</style></head>
<body class="slide"><div class="eyebrow">{eyebrow}</div><div class="title">{title}</div><div class="sub">{sub}</div>
<div class="stage">{stage}</div><div class="foot"><span class="l">{foot}</span><span class="r">buyience.com</span></div></body></html>"""
    open(os.path.join(out_dir, name + ".html"), "w").write(html)


def clear(out_dir):
    """Remove old slide HTML so renamed slides don't linger."""
    if os.path.isdir(out_dir):
        for f in os.listdir(out_dir):
            if f.endswith(".html"):
                os.remove(os.path.join(out_dir, f))
