/**
 * Render blog infographic slides (scripts/blog-images/<slug>/*.html) to
 * public/blog/<slug>/<name>.webp at 1600×900.
 *
 * Needs Playwright (not a dependency of this repo) and cwebp:
 *   NODE_PATH=/path/to/node_modules/with/playwright node scripts/blog-images/render.cjs <slug> [name…]
 */
const path = require("path");
const fs = require("fs");
const { execFileSync } = require("child_process");
const { chromium } = require("playwright");

(async () => {
  const [slug, ...only] = process.argv.slice(2);
  if (!slug) throw new Error("usage: render.cjs <slug> [name…]");
  const root = path.resolve(__dirname, "../..");
  const srcDir = path.join(__dirname, slug);
  // RENDER_OUT (relative to the repo root) overrides the default public/blog/<slug>.
  const outDir = path.join(root, process.env.RENDER_OUT || path.join("public/blog", slug));
  fs.mkdirSync(outDir, { recursive: true });
  const files = fs
    .readdirSync(srcDir)
    .filter((f) => f.endsWith(".html"))
    .filter((f) => !only.length || only.includes(f.replace(/\.html$/, "")));

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 1 });
  for (const f of files) {
    const name = f.replace(/\.html$/, "");
    await page.goto("file://" + path.join(srcDir, f), { waitUntil: "networkidle" });
    await page.evaluate(() => document.fonts.ready);
    const png = path.join(outDir, name + ".png");
    await page.screenshot({ path: png });
    execFileSync("cwebp", ["-quiet", "-q", "90", png, "-o", path.join(outDir, name + ".webp")]);
    fs.unlinkSync(png);
    console.log("rendered", name);
  }
  await browser.close();
})();
