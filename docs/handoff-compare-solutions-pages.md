# Handoff: Compare, Alternatives and Solutions pages

Started 16 Dec 2026. Read this before you add or change any page under `/compare`, `/alternatives` or `/solutions`.

## Where the brief comes from

Management shared five documents (in Basecamp):

| Document | What it is for |
|---|---|
| Buyience_Page_Architecture_Plan.xlsx | Which pages to build. Sheet "3. Phase 1 Build" lists the first ~30 URLs with target queries and linking rules |
| Buyience_Compare_Section_Draft1.docx | Ready copy for /compare and its children, plus the conversion spec for the Zoho and StoreHippo pages (section 7) and a build checklist (section 8) |
| Buyience_Solutions_Industry_Pages_Draft1.docx | Ready copy for /solutions and its industry children |
| Buyience_Competitive_Landscape.xlsx | Research on 22 competitors: prices, strengths, where we lose |
| Buyience_Blog_Content_Tracker_FIXED.xlsx | The blog tracker. Update its Live Link and slug columns when a post moves |

The plan sheet talks about weeks and phases. Ignore that. Management has set the whole job at about two weeks, and the team decides the order.

## Done (10 pages)

| URL | Source | Notes |
|---|---|---|
| /compare | Hub. Was the blog post "Best B2B commerce platforms for SMB distributors" | 301 from the old /blog URL. Added category groups, "When Buyience is not the right choice", and links to every child |
| /compare/buyience-vs-shopify-plus | Moved from /blog (tracker #15) | 301 from the old URL. Content unchanged |
| /compare/buyience-vs-bigcommerce | Moved from /blog (tracker #17) | 301 from the old URL. Content unchanged |
| /compare/buyience-vs-sparklayer | Compare draft, page 2 | Links across to the SparkLayer alternative |
| /compare/buyience-vs-zoey | Compare draft, page 3 | |
| /compare/buyience-vs-turis | Compare draft, page 4 | |
| /compare/buyience-vs-cloudfy | Compare draft, page 5 | |
| /solutions | Hub rewrite from the Solutions draft | New H1, intro, meta, FAQ. Added Packaging and Manufacturers cards |
| /solutions/manufacturers | Solutions draft, page 4 | |
| /alternatives/sparklayer-alternative | No draft. Written from the competitive research | Get marketing to review it |

Nav links: "Compare platforms" under Resources → Learn, and "Manufacturers" under Solutions → By industry (`components/navConfig.ts`).

## How the pages are built

Adding a compare, alternative or solutions page takes two steps and no new components:

1. **Write the copy** in `content/<section>/<slug>.mdx`. Sections are `compare`, `alternatives` and `solutions`.
2. **Register it** in `lib/content-pages/registry.ts`: slug, meta title, description, H1, dek, card blurb, author, `publishedAt`, `updatedAt` and an optional cover.

That's it. The routes (`app/compare/[slug]`, `app/alternatives/[slug]`), the sitemap, breadcrumbs, FAQ schema, dates and the "More comparisons" cards all read from the registry. Solutions children are the exception: each needs a small route file, like `app/solutions/manufacturers/page.tsx`.

Rules for the MDX:

- **Tables** are raw HTML inside `<div className="blog-table-wrap">`. Copy one from an existing page. Never use an image of a table.
- **FAQ**: a `## FAQ` heading with `### Question` items. It becomes the accordion and the FAQ schema automatically.
- **Notes to the team** go in an MDX comment at the top of the file: `{/* VERIFY: ... */}`. They never render. Never put a comment inside an FAQ answer, because it will show as text.
- **Page structure**, as the drafts ask: answer first, the at-a-glance table, then "Where <competitor> is the better choice" **before** the case for Buyience, pricing, then the FAQ.
- **When you change a page**, bump `updatedAt` in the registry. It shows on the page and feeds the sitemap.
- **Moving a page off /blog**: `git mv` the MDX file, remove its entry from `app/blog/data/posts.ts` and `app/blog/lib/posts.ts`, add a `permanent: true` redirect in `next.config.ts`, and fix internal links to the old URL (`grep -rn "/blog/<old-slug>" content app components lib`).

The `/compare` hub itself is `app/compare/page.tsx` with copy in `content/compare/index.mdx`.

## Still to do

From the plan's Phase 1 list:

**Compare**
- [ ] **Zoho and StoreHippo comparisons.** These are already live as blog posts: `/blog/buyience-vs-zoho-commerce-for-b2b-distributors` and `/blog/buyience-vs-storehippo-for-b2b-distributors`. Move them to `/compare/buyience-vs-zoho-commerce` and `/compare/buyience-vs-storehippo` with a 301, the same way as Shopify Plus. Then apply the Compare draft's section 7 conversion spec: answer first, at-a-glance table, concessions under their own heading. Don't rewrite the argument.

**Alternatives**
- [ ] /alternatives hub page. Until it exists, the alternative page's back link goes to /compare.
- [ ] /alternatives/storehippo-alternative, zoho-commerce-alternative, zoey-alternative and cloudfy-alternative. There is no draft copy. Use the SparkLayer alternative as the pattern and the competitive research for facts.

**Solutions (industry pages)**
- [ ] /solutions/fasteners-and-mro and /solutions/corporate-gifting. Copy is in the Solutions draft, pages 2 and 3. Older pages already exist at `/mro-solutions` and `/corporate-gifting`. **Decide first:** either move the draft copy to the new URLs and 301 the old ones, or put the draft copy on the existing pages. Don't run two versions.
- [ ] The draft advises against a separate /solutions/industrial-distribution page. Electrical and plumbing, and chemicals and lubricants, have no copy yet.

**Other**
- [ ] /b2b-ecommerce-platform-india, the India pillar. The plan calls it the highest-leverage single page. No copy yet.
- [ ] /integrations hub rewrite (make every logo a link, group by type), then one page per **shipped** integration (Shopify, WooCommerce, Stripe, …). Get the live list from product first. /integrations/tally is on hold until the sync ships.
- [ ] /pricing/b2b-ecommerce-platform-cost-comparison.
- [ ] Update the content tracker: Live Link for #15, #16 and #17, slugs for N5 and N6, and rows for the new compare pages.

## Open questions (don't publish to live until these are answered)

- **Tally.** The drafts say "syncs with Tally". The research says the sync is about 70% done. The pages keep the draft wording while management decides. This affects Zoey, Turis, Cloudfy and the Solutions FAQ. Every affected file has a VERIFY note at the top.
- **Storefront.** The current wording on both SparkLayer pages: WooCommerce users keep their store through the plugin, and everyone else gets the Buyience storefront. Check with product whether the Shopify app also lets Shopify merchants keep their store. If it does, change "Only on WooCommerce" on both SparkLayer pages.
- **Prices.** Re-check every competitor price on publish day, and bump `updatedAt`. Buyience's own prices must match `/pricing`, and the INR banner showing against USD plans on `/pricing` needs fixing first. Both drafts call this a blocker.
- **Rows left out.** Table rows the drafts couldn't confirm were left out (Zoey storefronts, Turis multi-warehouse, Cloudfy CPQ). Add them back once confirmed.
- **CPQ scope.** Confirm what the CPQ configurator covers. The Manufacturers page only says it exists.
- **Images.** The seven new pages have no images. If you add some, follow `scripts/blog-images/README.md`: finished visuals, never text cards.

Search the repo for every open item: `grep -rn "VERIFY" content/compare content/alternatives content/solutions`.

## Checking your work

- Run `npx tsc --noEmit` and `npx eslint <changed files>`.
- Run `npm run dev` and open each page. Check that the tables, FAQ accordion and cards render, and that no `VERIFY` or `{/*` text shows.
- Check that each old /blog URL redirects to its new page.
- Check that alternating section backgrounds still alternate on /solutions (see `AGENTS.md`).
