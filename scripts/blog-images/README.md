# Blog guide images

1600×900 infographics for posts on the guide layout. Each post has `scripts/blog-images/<slug>/build.py`, which writes one HTML slide per image using `lib.py` (`page()`, `icon()`) and `kit.css`. Render them to `public/blog/<slug>/<name>.webp`:

```bash
python3 scripts/blog-images/<slug>/build.py
NODE_PATH=<path to a node_modules with playwright> node scripts/blog-images/render.cjs <slug> [name…]
```

## The rule: every image is a finished visual, not text in boxes

Each slide has to show the idea, not list it. A slide that is only headings and sentences in cards is not done.

- **Pick a picture of the idea.** Use a metaphor (an iceberg for hidden costs, a leaking pipe for lost sales, a staircase for effort, a gauge for a self-check), a realistic mock (a quote line, a PO, a chat thread, a cost report, a dashboard, a receipt), or a diagram (a pipeline, a hub with wires, before/after lanes, a fork into options, a stacked bar).
- **Every slide gets real visual weight:** lucide icons (`icon("name")`), SVG shapes or wires, bars or meters, avatars, stamps, chips. Text is labels on the picture, kept short.
- **Fill the stage.** There should be no large empty bands. Centre the content vertically or let the cards stretch. Check every render.
- **Numbers come only from the post.** Mark invented examples with the `Illustrative example` footer. Give a cited statistic its source on the slide. Decorative trend lines need a footer saying so.
- **Use the same system on every post:** the `kit.css` palette (purple accent, green good, red bad, amber warning), Inter and JetBrains Mono, 20px-radius white cards, eyebrow, title and sub on top, and the buyience.com footer.
- **Check before you show it:** render, open every PNG preview and fix overlaps, clipped text, wrapped labels, empty space, half-drawn icons and text touching chart edges.
- **Keep the filenames that `app/blog/data/guides.ts` uses.** `images[0]` is the hero and OG image.

## Currency: US dollars only

Website content shows prices in `$` only, never INR. Older `build.py` files still hold rupee source figures;
`lib.py` converts them (`usd()` with a divisor per post in `USD_DIVISOR`) and adds `-usd` to the file name.
Write new slides in `$` directly.
