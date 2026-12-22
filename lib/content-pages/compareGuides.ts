import type { BlogGuide, GuideImage } from "@/app/blog/data/guides";

/**
 * Guide-layout data for the /compare/[slug] pages, which share the blog article
 * template (app/blog/components/guide). Titles, dates and the dek live in
 * registry.ts, body copy in content/compare/<slug>.mdx, and image sources in
 * scripts/blog-images/<image folder>/build.py. `images[0]` is the hero.
 */
export type CompareGuide = Pick<BlogGuide, "keywords" | "toc" | "sideCta" | "cta"> & { images: GuideImage[] };

const SIDE_CTA: CompareGuide["sideCta"] = {
  title: "Try it with your own prices",
  text: "14-day free trial. No credit card required.",
  label: "Start free trial",
  href: "https://app.buyience.com/register",
};

const CTA: CompareGuide["cta"] = {
  title: "See it on your own catalogue",
  text: "Load your products and send your first quote. 14-day free trial, no card required.",
  primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
  secondary: { label: "Request a demo", href: "/request-a-demo" },
};

export const compareGuides: Record<string, CompareGuide> = {
  "buyience-vs-sparklayer-b2b-layer-or-standalone-b2b-platform": {
    keywords: ["Buyience vs SparkLayer", "SparkLayer comparison", "SparkLayer pricing", "B2B ecommerce platform comparison", "B2B quoting software"],
    images: [
      {
        src: "/blog/buyience-vs-sparklayer/trailer-or-van.webp",
        name: "SparkLayer as a trailer, Buyience as a van",
        alt: "A green car labelled your store tows a SparkLayer trailer of boxes, beside a purple Buyience van carrying quotes, margin floors and stock",
      },
      {
        src: "/blog/buyience-vs-sparklayer/icing-or-a-cake-of-its-own.webp",
        name: "Icing on your cake, or a cake of its own",
        alt: "A cake made of your products, theme and apps with SparkLayer as the icing, beside a Buyience cake whose layers are margin floor, contract prices, volume breaks and customer tiers",
        caption: "SparkLayer sits on top of the store you run. In Buyience the pricing rules are the base.",
      },
      {
        src: "/blog/buyience-vs-sparklayer/one-email-two-questions.webp",
        name: "One email, two questions",
        alt: "An email asking for bolts, washers and a better rate, with one arrow asking how the buyer requests a price and another asking who decided the new rate and whether it was safe",
        caption: "Both products handle the request. The second question is about control.",
      },
      {
        src: "/blog/buyience-vs-sparklayer/120-orders-in-four-jars.webp",
        name: "120 orders a month in four plans",
        alt: "120 orders overflow SparkLayer Starter and Growth, fit SparkLayer Pro at $299 a month and barely fill Buyience Pro at $179 a month",
        caption: "Each dot is five orders. At 120 a month the comparison is between the two Pro plans.",
      },
      {
        src: "/blog/buyience-vs-sparklayer/crash-test-the-price.webp",
        name: "Crash-test the price",
        alt: "A car marked minus 30 percent crashes into a brick wall labelled margin floor, beside a clipboard with five trial tests",
        caption: "Discount a line below cost in each trial and see what stops it.",
      },
    ],
    toc: [
      { id: "at-a-glance", label: "At a glance" },
      { id: "where-b2b-lives", label: "Where B2B lives" },
      { id: "one-request", label: "One request, both ways" },
      { id: "quoting", label: "Quoting compared" },
      { id: "pricing", label: "Pricing worked through" },
      { id: "sparklayer-better", label: "When SparkLayer wins" },
      { id: "buyience-better", label: "When Buyience wins" },
      { id: "test-both", label: "Test both in two weeks" },
      { id: "moving", label: "If you move" },
      { id: "faq", label: "FAQ" },
    ],
    sideCta: SIDE_CTA,
    cta: CTA,
  },
  "buyience-vs-zoey-for-b2b-distributors-pricing-field-sales-and-quoting-compared": {
    keywords: ["Buyience vs Zoey", "Zoey comparison", "Zoey pricing", "B2B ecommerce platform comparison", "B2B quoting software"],
    images: [
      {
        src: "/blog/buyience-vs-zoey/field-or-desk.webp",
        name: "Field sales or desk sales",
        alt: "A rep in a yard with no signal saves an order on a phone for Zoey, beside a rep at a desk building a quote on screen for Buyience",
      },
      {
        src: "/blog/buyience-vs-zoey/count-the-dead-spots.webp",
        name: "Count the stops with no signal",
        alt: "A route map with ten order pins, four of them inside dark no-signal areas and six with a connection",
        caption: "If most stops are in the dark areas, Zoey is the better buy.",
      },
      {
        src: "/blog/buyience-vs-zoey/check-the-person-or-the-price.webp",
        name: "Check the person or check the price",
        alt: "A staff-only gate with a list of who may edit prices, beside a height ruler with a $47 floor that passes a $52 price and stops a $44 price",
        caption: "Permissions trust people. A floor checks the price, whoever types it.",
      },
      {
        src: "/blog/buyience-vs-zoey/steps-up-to-quoting.webp",
        name: "Steps up to quoting, drawn to price",
        alt: "Zoey's steps at $600, $1,400 and $2,200 a month with a quotes flag on the third, beside Buyience's low steps at $99 and $179 with a quotes flag on the first",
        caption: "Zoey's sales quotes start on Pro. Buyience includes them on both published plans.",
      },
      {
        src: "/blog/buyience-vs-zoey/moving-day.webp",
        name: "What moves and what doesn't",
        alt: "A Buyience van loaded with customers, products, price tiers, contracts and open quotes, with boxes for offline orders and CRM records left on the pavement",
        caption: "List what you would lose before you list what you would gain.",
      },
    ],
    toc: [
      { id: "at-a-glance", label: "At a glance" },
      { id: "field-sales", label: "Field sales decides it" },
      { id: "quoting", label: "Quoting and approvals" },
      { id: "pricing", label: "Pricing worked through" },
      { id: "zoey-better", label: "When Zoey wins" },
      { id: "buyience-better", label: "When Buyience wins" },
      { id: "switching", label: "What a switch looks like" },
      { id: "demo-questions", label: "Questions for each demo" },
      { id: "faq", label: "FAQ" },
    ],
    sideCta: SIDE_CTA,
    cta: CTA,
  },
  "buyience-vs-turis-wholesale-ordering-or-industrial-quoting": {
    keywords: ["Buyience vs Turis", "Turis comparison", "Turis pricing", "B2B ecommerce platform comparison", "B2B quoting software"],
    images: [
      {
        src: "/blog/buyience-vs-turis/lookbook-or-parts-list.webp",
        name: "A lookbook or a parts list",
        alt: "An open lookbook of shirts for a Turis range order, beside a clipboard with a handwritten parts list for Buyience to price",
      },
      {
        src: "/blog/buyience-vs-turis/size-grid-or-bolt-drawers.webp",
        name: "A size grid or a wall of drawers",
        alt: "One shirt style in four colours and four sizes, beside a cabinet of 72 small drawers of similar bolts with one marked M8 by 40, zinc",
        caption: "A range needs pictures and size grids. A parts catalogue needs search by number.",
      },
      {
        src: "/blog/buyience-vs-turis/one-bad-apple.webp",
        name: "One losing line in a healthy quote",
        alt: "A crate of twenty apples with a 24 percent total margin, where a magnifying glass finds one rotten apple: line 14, sold 6 percent below cost",
        caption: "A healthy total can hide a line sold below cost.",
      },
      {
        src: "/blog/buyience-vs-turis/taxi-meter-or-travel-pass.webp",
        name: "A meter or a travel pass",
        alt: "A Turis taxi with a meter reading $1,010 a month, beside a Buyience Pro bus at $179 a month whatever the orders are worth",
        caption: "The same business on both: $120,000 of orders a month and three reps who quote.",
      },
      {
        src: "/blog/buyience-vs-turis/the-busiest-pile-isnt-the-best-paid.webp",
        name: "Orders against profit",
        alt: "Three order types on a table with paper piles for order count and coin stacks for profit: reorders are the busiest, and parts orders have the tallest coins",
        caption: "Label last month's orders, then add up the gross profit for each type.",
      },
    ],
    toc: [
      { id: "at-a-glance", label: "At a glance" },
      { id: "two-kinds", label: "Two kinds of order" },
      { id: "quoting", label: "Quoting and margin" },
      { id: "catalogue", label: "Catalogue shape" },
      { id: "pricing", label: "Pricing worked through" },
      { id: "turis-better", label: "When Turis wins" },
      { id: "buyience-better", label: "When Buyience wins" },
      { id: "decide", label: "Decide with your orders" },
      { id: "moving", label: "Moving between them" },
      { id: "faq", label: "FAQ" },
    ],
    sideCta: SIDE_CTA,
    cta: CTA,
  },
  "buyience-vs-cloudfy-which-b2b-ecommerce-platform-fits-your-company-size": {
    keywords: ["Buyience vs Cloudfy", "Cloudfy comparison", "Cloudfy pricing", "B2B ecommerce platform comparison", "B2B quoting software"],
    images: [
      {
        src: "/blog/buyience-vs-cloudfy/mains-or-generator.webp",
        name: "Mains power or a generator",
        alt: "A Cloudfy shop powered by an ERP power station through a pylon, beside a Buyience shop powered by its own generator of tiers, floors and contracts",
      },
      {
        src: "/blog/buyience-vs-cloudfy/ask-three-people.webp",
        name: "Ask three people for one price",
        alt: "Sales says $4.20, accounts says $4.35 and the warehouse says ask Priya, while Priya wonders",
        caption: "Three different answers mean there is no source of truth to connect to yet.",
      },
      {
        src: "/blog/buyience-vs-cloudfy/building-site-or-flat-pack.webp",
        name: "A building site or a flat-pack",
        alt: "Builders and a crane for Cloudfy's project, beside one person assembling shelves for Buyience, both standing on a foundation of clean prices and clean product data",
        caption: "The effort differs. The hard part underneath is the same.",
      },
      {
        src: "/blog/buyience-vs-cloudfy/a-quote-with-blanks.webp",
        name: "Five blanks to fill in",
        alt: "A quote request to Cloudfy with five blank lines, beside three Buyience price tags at $99, $179 and $249 a month",
        caption: "Ask for each part on its own line, then compare the same scope.",
      },
      {
        src: "/blog/buyience-vs-cloudfy/when-the-bridge-breaks.webp",
        name: "When the bridge breaks",
        alt: "An order truck stranded on a broken bridge between a storefront and the ERP or accounts building",
        caption: "The failed link is the best question to ask in a demo.",
      },
    ],
    toc: [
      { id: "at-a-glance", label: "At a glance" },
      { id: "who-owns-the-price", label: "Who owns the price" },
      { id: "implementation", label: "What setup involves" },
      { id: "quoting", label: "Quoting and margin" },
      { id: "pricing", label: "Pricing" },
      { id: "size-and-setup", label: "Your size and set-up" },
      { id: "cloudfy-better", label: "When Cloudfy wins" },
      { id: "buyience-better", label: "When Buyience wins" },
      { id: "test", label: "A test that settles it" },
      { id: "faq", label: "FAQ" },
    ],
    sideCta: SIDE_CTA,
    cta: CTA,
  },
  "buyience-vs-shopify-plus-for-b2b-which-fits-wholesale-distributors": {
    keywords: ["Buyience vs Shopify Plus", "Shopify Plus comparison", "Shopify Plus pricing", "B2B ecommerce platform comparison", "B2B quoting software"],
    images: [
      {
        src: "/blog/buyience-vs-shopify-plus/off-the-rack-or-made-to-measure.webp",
        name: "Off the rack or made to measure",
        alt: "Buyers choose jackets with set prices from a rack for Shopify Plus, beside a tailor measuring a customer by tier, volume and contract for Buyience",
      },
      {
        src: "/blog/buyience-vs-shopify-plus/one-stockroom-two-counters.webp",
        name: "One stockroom behind two counters",
        alt: "One shared stockroom serves a retail counter, where shoppers pay at checkout, and a trade counter with agreed prices and Net 30 terms",
        caption: "Selling retail and trade from one stock count is Shopify's strongest advantage.",
      },
      {
        src: "/blog/buyience-vs-shopify-plus/main-line-and-side-road.webp",
        name: "A quoted deal leaves the main line",
        alt: "A train runs along rails from catalogue to cart, checkout and order, while quoted orders take a side road through email, a phone call and a spreadsheet before rejoining as an order",
        caption: "Orders at a known price stay on the rails. Quoted ones travel by email, phone and spreadsheet.",
      },
      {
        src: "/blog/buyience-vs-shopify-plus/what-each-side-weighs.webp",
        name: "Where each platform puts its weight",
        alt: "A level balance: Shopify Plus holds retail and wholesale, apps and partners, and track record, and Buyience holds quotes, live negotiation and a margin floor per line",
        caption: "The table below has the detail behind each weight.",
      },
      {
        src: "/blog/buyience-vs-shopify-plus/two-piles-of-orders.webp",
        name: "Two piles of orders",
        alt: "A person at a desk sorts last quarter’s orders into two piles, ordered at a known price and quoted then discussed",
        caption: "Compare the gross profit in each pile as well as the number of orders.",
      },
      {
        src: "/blog/buyience-vs-shopify-plus/thirty-five-lines.webp",
        name: "35 lines in three lanes",
        alt: "A parts list of 35 lines splits into three lanes: 20 regular items pass straight through, 10 get a volume break and 5 stop at a barrier for a decision",
        caption: "Five lines out of 35 need a person to decide the price.",
      },
    ],
    toc: [
      { id: "what-changed", label: "What changed in 2026" },
      { id: "shopify-better", label: "When Shopify Plus wins" },
      { id: "where-it-breaks", label: "Where the fit breaks down" },
      { id: "side-by-side", label: "Side by side" },
      { id: "deciding-question", label: "The deciding question" },
      { id: "pricing", label: "Pricing worked through" },
      { id: "one-order", label: "One order, both ways" },
      { id: "test-the-fit", label: "Test the fit" },
      { id: "limits", label: "What we don't do well" },
      { id: "faq", label: "FAQ" },
    ],
    sideCta: SIDE_CTA,
    cta: CTA,
  },
  "buyience-vs-bigcommerce-b2b-edition-a-side-by-side-comparison": {
    keywords: ["Buyience vs BigCommerce B2B Edition", "BigCommerce B2B Edition comparison", "BigCommerce B2B Edition pricing", "B2B ecommerce platform comparison", "B2B quoting software"],
    images: [
      {
        src: "/blog/buyience-vs-bigcommerce-b2b-edition/container-ship-and-tug.webp",
        name: "A container ship and a harbour tug",
        alt: "A container ship for BigCommerce B2B Edition carrying eight labelled containers, beside a small Buyience tug for live negotiation and margin floors",
      },
      {
        src: "/blog/buyience-vs-bigcommerce-b2b-edition/one-trunk-four-shops.webp",
        name: "Four shopfronts from one backend",
        alt: "A tree with one backend as its trunk and four shops on its branches: a brand store, a consumer store, a regional store and a trade portal",
        caption: "Several storefronts from one backend is something Buyience does not offer.",
      },
      {
        src: "/blog/buyience-vs-bigcommerce-b2b-edition/b2b-on-the-top-floor.webp",
        name: "B2B Edition sits above the standard plans",
        alt: "A building where the lift stops at the Scale floor: Core is $39, Growth $105 and Scale $399 a month, and B2B Edition is on a locked top floor priced by quote",
        caption: "Core, Growth and Scale have public prices. B2B Edition is priced by quote.",
      },
      {
        src: "/blog/buyience-vs-bigcommerce-b2b-edition/chess-by-post.webp",
        name: "Chess by post or across one board",
        alt: "Two players sending moves by post on two boards that no longer match, beside two players at one shared board with every price move listed",
        caption: "Email keeps two copies of the deal. A shared workspace keeps one.",
      },
      {
        src: "/blog/buyience-vs-bigcommerce-b2b-edition/scanner-before-the-quote-leaves.webp",
        name: "Every line scanned before sending",
        alt: "Quote lines pass through a scanner like luggage: fittings above their floor go to the buyer, and valves at $46.00 against a $47.00 floor go to an approver first",
        caption: "A line below its floor goes to an approver before the buyer sees it.",
      },
      {
        src: "/blog/buyience-vs-bigcommerce-b2b-edition/quote-check-up.webp",
        name: "Take the temperature of your quotes",
        alt: "Four thermometers reading 20 quotes: when few were revised or closed below target margin, structured quoting is enough, and when many were, look hard at negotiation and margin control",
        caption: "Count quotes revised more than once and quotes closed below target margin.",
      },
    ],
    toc: [
      { id: "what-it-is", label: "What B2B Edition is" },
      { id: "bigcommerce-stronger", label: "Where it's stronger" },
      { id: "cost", label: "The cost question" },
      { id: "difference", label: "The real difference" },
      { id: "pricing", label: "Pricing worked through" },
      { id: "one-negotiation", label: "One negotiation, both ways" },
      { id: "test-plan", label: "A short test plan" },
      { id: "side-by-side", label: "Side by side" },
      { id: "decide", label: "How to decide" },
      { id: "faq", label: "FAQ" },
    ],
    sideCta: SIDE_CTA,
    cta: CTA,
  },
};
