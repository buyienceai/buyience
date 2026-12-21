@AGENTS.md

## Blog guide images: keep them creative (fixed rule)

Applies to every infographic in `public/blog/<slug>/`, built from `scripts/blog-images/<slug>/`. The full how-to is in `scripts/blog-images/README.md`. This section is the creative direction, and it overrides any habit of building slides like app UI.

**Why this rule exists.** The first 15 redesigned posts had real pictures of the idea: a seesaw loaded with stacked costs, a magnifying glass over a "73%" score, two reps promising the same 300 units, an engineer's quotes turning into rules. Posts 16–30 slid into a generic AI-UI look: rows of identical white cards with a coloured stripe on one side, chips, monospace numbers and progress bars. They look like a SaaS dashboard, not an illustration. Don't go back to that.

### Never use these (they read as "Claude UI")
- Cards with a coloured stripe or thick border on one side (`border-left`/`border-top` accent, a coloured top edge on a rounded card).
- A row of 2–4 identical cards, each with eyebrow, title, a big mono number and a progress bar. At most one card grid per post, and only when the slide truly compares like with like.
- An icon in a rounded square tile at the top-left of every card.
- Pills and chips as the main content. Chips are small labels on a picture, never the picture.
- A slide that would say the same thing as a bullet list if you removed the boxes.

### Do this instead
- **One picture per slide**, chosen for that idea:
  - a physical metaphor: seesaw, iceberg, leaking pipe, funnel, staircase, bridge, gauge, scale, magnifier, conveyor belt, maze, road with forks, stacked crates, a shelf;
  - a realistic artefact: an email thread, a WhatsApp chat, a PDF quote, a PO, an invoice, a sticky note, a spreadsheet with a wrong cell circled, a stamped document;
  - a scene with people: avatars of a rep, a buyer and a manager, with speech bubbles and arrows between them.
- **Draw with SVG:** shapes, curved wires and arrows, rotation and tilt, overlapping layers, perspective. Every early post had 170–430 SVG elements across its slides, while the later card-grid posts had almost none. Aim for the early range.
- **Vary the layout across a post.** No two slides in a post share the same skeleton. Mix left/right splits, a centred hero object, a full-width diagram and an annotated mock.
- **Hand-build each slide** in its own HTML or build-function block, the way the first 15 posts did. Don't feed every slide through one generic card helper.
- **Keep the brand system:** the `kit.css` palette (purple accent, green good, red bad, amber warning), Inter and JetBrains Mono, the eyebrow, title and sub on top, the buyience.com footer, the `Illustrative example` footer for invented numbers.

### Self-check before showing a slide
1. Cover the title. Can you still tell what the idea is from the picture? If not, redo it.
2. Could this be a screenshot of a SaaS dashboard? If yes, redo it.
3. Is there any one-side-coloured card, or a row of identical cards? Remove it.
4. Does the post have at least 3 metaphor or scene slides and at least 2 realistic artefacts? If not, rework slides until it does.

### Recheck every image for spacing and overlaps (mandatory)

Spacing mistakes have reached stage again and again, each one caught by a reviewer instead of by us. After building or changing any slide, render it and look at the actual PNG before committing. Don't trust the code or the coordinates. Fix every item below, then re-render and look again:

1. **Fill the frame.** The drawing should use the whole stage (1424×520). No empty band over about 80px above, below or beside it. If there's a gap, scale the drawing up or move it to the centre. Don't just shift a small drawing down.
2. **Nothing touches by accident.** Outlines, dashed boxes, labels and shapes keep a clear, even gap from their neighbours (at least 8–10px, the same on every side). Something may only touch when it's meant to be physically joined, such as a peg on a line or feet on the ground.
3. **No overlaps.** Text never sits on top of decoration (seeds, lines, icons, other text). A lens, arrow or pointer never cuts through a label it isn't pointing at.
4. **Nothing clipped.** No head, link, label or shape is cut off by the stage edge or by its own box. Text never spills out of a screen, tag or bubble.
5. **Nothing floating.** Every label sits beside, under or on the thing it names. Every part is held up by something: a pole, a string, a desk or the ground.
6. **Balanced and aligned.** Rows of things line up. Labels are centred on what they label. Symmetric objects really are symmetric, for example a lettuce edge that doesn't stick out on one side.
7. **One-line title.** The subtitle fits in one or two lines and doesn't crowd the stage.

When you redraw an image that has already been pushed, give the slide a new name, remove the old `.webp` and update its `src` in `guides.ts`. Otherwise browsers and Vercel keep showing the cached old image.

**Good references:** `when-to-replace-your-legacy-b2b-ecommerce-platform/stay-or-replace-seesaw`, `win-probability-scoring-in-b2b-quoting/a-number-in-a-lab-coat`, `inventory-visibility-problems-that-kill-b2b-sales/double-promise`, `cpq-for-manufacturers-ending-the-sku-explosion-spreadsheet-marathon/constraints-out-of-heads`.
**Don't copy:** `volume-discount-structures-that-actually-protect-your-margin/tier-and-volume-rule` (three stripe-topped cards with progress bars).
