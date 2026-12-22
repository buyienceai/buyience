/**
 * Posts that use the long-form "guide" article layout (sticky table of
 * contents, key takeaways, captioned infographics, inline CTAs, FAQ and full
 * JSON-LD). A post opts in by having an entry here; every other post keeps the
 * standard article layout. Body copy stays in content/blog/<slug>.mdx.
 */

export type GuideImage = {
  /** Served path, e.g. /blog/<slug>/two-layers.webp */
  src: string;
  /** Short name used in ImageObject.name */
  name: string;
  alt: string;
  caption?: string;
  width?: number;
  height?: number;
};

export type GuideTocItem = {
  /** Matches the `id` on the heading in the MDX body. */
  id: string;
  label: string;
};

export type GuideHowToStep = {
  /** Section id in the MDX body (step-1 …). */
  id: string;
  name: string;
  text: string;
  /** Index into `images` for the step's figure. */
  image?: number;
};

export type GuideTerm = {
  id: string;
  name: string;
  description: string;
};

export type BlogGuide = {
  /** <title> and og:title; the H1 stays the post title. */
  seoTitle: string;
  metaDescription: string;
  /** Hero subtitle (replaces the excerpt on the article page). */
  dek: string;
  updatedAt: string;
  articleSection: string;
  tags: string[];
  keywords: string[];
  audience: string;
  wordCount: number;
  /** ISO 8601 duration, e.g. PT9M */
  timeRequired: string;
  /** images[0] is the hero image and og:image. */
  images: GuideImage[];
  toc: GuideTocItem[];
  sideCta: { title: string; text: string; label: string; href: string };
  cta: {
    title: string;
    text: string;
    primary: { label: string; href: string };
    secondary?: { label: string; href: string };
  };
  howTo?: {
    name: string;
    description: string;
    totalTime?: string;
    supply?: string[];
    tool?: string[];
    steps: GuideHowToStep[];
  };
  glossary?: { name: string; terms: GuideTerm[]; about?: string[]; mentions?: string[] };
  /** Mentioned product for JSON-LD. */
  product?: { name: string; url: string; description: string };
};

const TIERED = "tiered-pricing-for-fastener-and-mro-distributors-a-practical-setup-guide";
const TIERED_IMG = `/blog/${TIERED}`;


const ORDER_ENTRY = "the-hidden-cost-of-manual-order-entry-in-wholesale-distribution";
const ORDER_ENTRY_IMG = `/blog/${ORDER_ENTRY}`;

const orderEntryGuide: BlogGuide = {
  seoTitle: "The Hidden Cost of Manual Order Entry for Distributors | Buyience",
  metaDescription:
    "Typing is one step of eight. Work out what manual order entry really costs: six cost buckets, a one-week tracking model, and what to automate first.",
  dek: "Typing is only one of eight steps. Here is where the rest of the time goes, the six places the cost lands, and a one-week model to work out your own number.",
  updatedAt: "2026-12-22",
  articleSection: "Order Management",
  tags: ["Order entry", "Wholesale distribution", "Order automation"],
  keywords: [
    "manual order entry",
    "cost of manual order entry",
    "order entry automation",
    "wholesale order management",
    "B2B order entry",
    "purchase order processing",
    "order errors",
    "buyer portal",
    "quote to order",
    "distributor operations",
  ],
  audience: "Wholesale and industrial distributors, operations managers, inside sales leaders",
  wordCount: 2050,
  timeRequired: "PT10M",
  images: [
    {
      src: `${ORDER_ENTRY_IMG}/eight-steps.webp`,
      name: "Typing is one step out of eight",
      alt: "Eight steps to process one emailed purchase order, from reading and interpreting it to fixing what went wrong, with keying the order as only step six",
    },
    {
      src: `${ORDER_ENTRY_IMG}/why-it-stays-hidden-usd.webp`,
      name: "Why the cost of manual order entry stays hidden",
      alt: "Three reasons the cost stays hidden: it is spread across people, it looks like normal work, and the worst costs are indirect",
      caption: "The cost is spread across people and coded as something else, so it rarely appears as order entry.",
    },
    {
      src: `${ORDER_ENTRY_IMG}/six-cost-buckets.webp`,
      name: "Six cost buckets of manual order entry",
      alt: "Six cost buckets: entry labour and errors are easy to see; delay, capacity ceiling, key-person risk and lost selling time are hidden",
      caption: "Entry labour and errors are easy to see. Delay, the capacity ceiling, key-person risk and lost selling time hold most of the cost.",
    },
    {
      src: `${ORDER_ENTRY_IMG}/signs-cost-is-too-high.webp`,
      name: "Signs the cost of manual order entry is too high",
      alt: "Six warning signs that manual order entry costs too much; three or more means it is worth running the one-week tracking",
      caption: "If three or more of these are true, run the one-week tracking this month.",
    },
    {
      src: `${ORDER_ENTRY_IMG}/one-week-model-usd.webp`,
      name: "One-week model for the cost of manual order entry",
      alt: "Illustration: 150 manual orders at 12 minutes plus 8 corrections at 45 minutes is 36 hours a week, close to one full-time person",
      caption: "An illustration, not a benchmark: 36 hours a week before freight, credit notes or lost selling time.",
    },
    {
      src: `${ORDER_ENTRY_IMG}/what-to-automate-first.webp`,
      name: "What to automate first",
      alt: "Order sources from easiest to hardest to automate: repeat orders, orders from quotes, complex orders, then emailed and PDF purchase orders",
      caption: "Start with repeat orders and leave emailed PDF purchase orders until last.",
    },
    {
      src: `${ORDER_ENTRY_IMG}/where-buyience-fits.webp`,
      name: "Where Buyience removes re-keying",
      alt: "Buyience removes re-keying for buyer portal orders and accepted quotes; emailed or PDF purchase orders are still entered by hand",
      caption: "Orders that start in Buyience are never re-keyed. Emailed and PDF purchase orders still are.",
    },
  ],
  toc: [
    { id: "why-hidden", label: "Why the cost stays hidden" },
    { id: "where-time-goes", label: "Where the time goes" },
    { id: "six-buckets", label: "The six cost buckets" },
    { id: "signs", label: "Signs it's too high" },
    { id: "your-number", label: "Work out your number" },
    { id: "automate-first", label: "What to automate first" },
    { id: "buyience", label: "Where Buyience fits" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Stop re-keying repeat orders",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Start with your own numbers",
    text: "Run the one-week tracking, then move one repeat account onto the buyer portal. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to work out the cost of manual order entry",
    description: "A one-week tracking model to put a number on manual order entry in a wholesale business.",
    totalTime: "P7D",
    supply: ["One week of incoming orders", "Loaded hourly cost of the people entering orders"],
    steps: [
      {
        id: "your-number",
        name: "Count orders by source",
        text: "For one week, record how each order arrived: email or PDF, phone, WhatsApp, portal, EDI, or a converted quote.",
      },
      {
        id: "your-number",
        name: "Time a sample",
        text: "For about 20 manually entered orders, note the time from opening the order to sending the confirmation, and the number of lines.",
      },
      {
        id: "your-number",
        name: "Track corrections",
        text: "Count orders that needed a correction after confirmation and roughly how long each correction took across everyone involved.",
      },
      {
        id: "your-number",
        name: "Put it together",
        text: "Add entry hours and rework hours, multiply by the loaded hourly cost, and add direct error costs such as return freight and credit notes.",
        image: 4,
      },
      {
        id: "your-number",
        name: "Add the buckets you cannot time",
        text: "Write down what happened in the week because of delay, key-person dependency and lost selling time.",
      },
    ],
  },
  glossary: {
    name: "Order entry terms for distributors",
    about: ["manual-order-entry"],
    mentions: ["loaded-hourly-cost", "buyer-portal", "quote-to-order"],
    terms: [
      {
        id: "manual-order-entry",
        name: "Manual order entry",
        description:
          "Reading, interpreting, pricing, checking and keying a customer order by hand into the system that holds orders.",
      },
      {
        id: "loaded-hourly-cost",
        name: "Loaded hourly cost",
        description: "An employee's hourly pay plus employment costs such as taxes, benefits and overheads.",
      },
      {
        id: "buyer-portal",
        name: "Buyer portal",
        description: "A self-service site where B2B customers place orders themselves at their agreed prices.",
      },
      {
        id: "quote-to-order",
        name: "Quote-to-order conversion",
        description: "Turning an accepted quote into an order without entering it again.",
      },
    ],
  },
  product: {
    name: "Nova Core",
    url: "/order-management",
    description:
      "B2B commerce platform with a buyer portal, quote-to-order conversion, multi-warehouse stock reservation and account payment terms.",
  },
};

const INVENTORY = "inventory-visibility-problems-that-kill-b2b-sales";
const INVENTORY_IMG = `/blog/${INVENTORY}`;

const inventoryGuide: BlogGuide = {
  seoTitle: "Inventory Visibility Problems That Kill B2B Sales | Buyience",
  metaDescription:
    "Poor stock visibility slows quotes, breaks promises and sends buyers elsewhere. Six sales-side inventory problems, four measures and the fix.",
  dek: "When reps can't see what is genuinely available, quotes slow down, promises break and buyers quietly order elsewhere. Six problems, four ways to measure them, and the fix.",
  updatedAt: "2026-12-15",
  articleSection: "Inventory",
  tags: ["Inventory visibility", "B2B sales", "Stock reservation"],
  keywords: [
    "inventory visibility",
    "stock visibility B2B",
    "inventory visibility problems",
    "stock reservation",
    "available to promise",
    "B2B quoting stock",
    "backorders",
    "short shipments",
    "multi-warehouse inventory",
    "buyer portal stock levels",
  ],
  audience: "B2B distributors, sales leaders, inside sales and operations managers",
  wordCount: 2150,
  timeRequired: "PT11M",
  images: [
    {
      src: `${INVENTORY_IMG}/six-problems.webp`,
      name: "Six ways poor stock visibility costs sales",
      alt: "Six inventory visibility problems: quoting blind, slow stock checks, buyers who can't see stock, stock promised twice, stock you can't sell and silent backorders",
    },
    {
      src: `${INVENTORY_IMG}/warehouse-vs-sales.webp`,
      name: "Why stock visibility is a sales problem",
      alt: "The warehouse asks whether the system matches the shelf; sales asks whether you can supply it and when. 28% of surveyed buyers said inaccurate stock put them off ordering",
      caption:
        "The warehouse measures accuracy; sales needs an answer while the buyer decides. The 28% figure is from a vendor survey (Sana Commerce 2025 B2B Buyer Report).",
    },
    {
      src: `${INVENTORY_IMG}/quoting-blind.webp`,
      name: "Quoting blind",
      alt: "A quote for 2,000 units is accepted, then only 1,200 are available, leaving three bad options: ship short, delay or re-quote",
      caption: "A quote built from a price list is a promise made without checking. The figures are illustrative.",
    },
    {
      src: `${INVENTORY_IMG}/double-promise.webp`,
      name: "The same stock promised twice",
      alt: "Without reservation two reps both confirm the same 300 units; with reservation at confirmation the second rep sees zero and offers a date",
      caption: "Reserving stock when the order is confirmed stops two reps selling the same units.",
    },
    {
      src: `${INVENTORY_IMG}/state-availability.webp`,
      name: "How to state availability in a quote",
      alt: "A quote line showing 1,200 available now from Warehouse B, 800 expected on the 14th, a 7-day hold, and the buyer's options to ship partial, wait or substitute",
      caption: "Give a quantity, a location, what is expected, and how long the figure holds. The example is illustrative.",
    },
    {
      src: `${INVENTORY_IMG}/four-measures.webp`,
      name: "Four measures of inventory visibility cost",
      alt: "Four measures: short-ship rate, quote retractions, time to confirm availability and portal-to-phone ratio, with what each reveals",
      caption: "Track these four for a month to see which problem costs you most.",
    },
    {
      src: `${INVENTORY_IMG}/where-buyience-fits.webp`,
      name: "Where Buyience fits",
      alt: "Quotes, the buyer portal, orders and purchase orders all working from one live stock figure across warehouses, reserved at order",
      caption: "In Buyience, quotes, the buyer portal and orders read the same stock, reserved when an order is placed.",
    },
  ],
  toc: [
    { id: "sales-problem", label: "Why it's a sales problem" },
    { id: "problem-1", label: "1 · Quoting blind" },
    { id: "problem-2", label: "2 · “Let me check”" },
    { id: "problem-3", label: "3 · Buyers can't see stock" },
    { id: "problem-4", label: "4 · Promised twice" },
    { id: "problem-5", label: "5 · Stock you can't sell" },
    { id: "problem-6", label: "6 · Silent backorders" },
    { id: "state-availability", label: "Stating availability" },
    { id: "measuring", label: "Measuring the cost" },
    { id: "diagnostic", label: "Quick diagnostic" },
    { id: "buyience", label: "Where Buyience fits" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "See stock next to price",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "See stock and price in one place",
    text: "Set up a second warehouse and watch stock reserved the moment an order is placed. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to state stock availability in a B2B quote",
    description: "Five habits that make availability on a quote something a buyer can plan around.",
    steps: [
      {
        id: "state-availability",
        name: "Give a quantity, not a yes",
        text: "State the quantity available now and the quantity due in, with the date.",
        image: 4,
      },
      {
        id: "state-availability",
        name: "Say where it ships from",
        text: "Name the warehouse when location affects delivery time.",
      },
      {
        id: "state-availability",
        name: "Separate now from expected",
        text: "Show incoming stock as a forecast, apart from what is on hand.",
      },
      {
        id: "state-availability",
        name: "Give the figure a shelf life",
        text: "Say how long the availability holds, or hold the stock for the quote's validity.",
      },
      {
        id: "state-availability",
        name: "Offer options when stock is short",
        text: "Let the buyer choose to ship what is available, wait for the full quantity, or substitute.",
      },
    ],
  },
  glossary: {
    name: "Inventory visibility terms",
    about: ["inventory-visibility"],
    mentions: ["stock-reservation", "short-ship-rate", "backorder"],
    terms: [
      {
        id: "inventory-visibility",
        name: "Inventory visibility",
        description:
          "The people quoting and the buyers ordering can see accurate, current availability, including stock already promised and stock expected in.",
      },
      {
        id: "stock-reservation",
        name: "Stock reservation",
        description:
          "Holding the quantity an order needs when it is confirmed, so it stops showing as available to others.",
      },
      {
        id: "short-ship-rate",
        name: "Short-ship rate",
        description: "The share of confirmed orders shipped with less than the agreed quantity.",
      },
      {
        id: "backorder",
        name: "Backorder",
        description: "The part of an order that cannot be filled from current stock and ships later.",
      },
    ],
  },
  product: {
    name: "Nova Core",
    url: "/inventory-management",
    description:
      "B2B commerce platform with multi-warehouse inventory, stock reserved at order, purchase orders linked to incoming stock, quoting and a buyer portal.",
  },
};

const STOREHIPPO = "buyience-vs-storehippo-for-b2b-distributors";
const STOREHIPPO_IMG = `/blog/${STOREHIPPO}`;

const storehippoGuide: BlogGuide = {
  seoTitle: "Buyience vs StoreHippo for B2B Distributors (2026) | Buyience",
  metaDescription:
    "Buyience vs StoreHippo: marketplace and app breadth versus quoting, negotiation and margin floors. Features, published pricing and when each fits.",
  dek: "StoreHippo covers marketplaces, sub-stores and mobile apps. Buyience goes deep on the quote: drafting, negotiation, discount approvals and a margin floor. Here is how they compare, and when each is the better choice.",
  updatedAt: "2026-12-22",
  articleSection: "Comparisons",
  tags: ["Comparison", "StoreHippo", "B2B quoting"],
  keywords: [
    "Buyience vs StoreHippo",
    "StoreHippo alternative",
    "StoreHippo B2B",
    "StoreHippo pricing",
    "B2B ecommerce platform India",
    "B2B quoting software",
    "discount approval",
    "margin floor",
    "digital sales room",
    "Tally integration",
  ],
  audience: "B2B distributors and wholesalers in India comparing ecommerce and quoting platforms",
  wordCount: 2020,
  timeRequired: "PT12M",
  images: [
    {
      src: `${STOREHIPPO_IMG}/breadth-vs-depth.webp`,
      name: "Buyience vs StoreHippo: breadth versus depth",
      alt: "StoreHippo's one dashboard spanning a B2B store, marketplace, sub-stores, mobile apps, B2C and GST, beside Buyience's path from price request to approved quote and reserved order",
    },
    {
      src: `${STOREHIPPO_IMG}/quote-flow.webp`,
      name: "Quote flow: routed request versus negotiation",
      alt: "StoreHippo routes a buyer's quote request to a seller who responds; Buyience drafts from the customer's tier, takes counter-offers in a deal room, gets manager approval and enforces a margin floor",
      caption: "StoreHippo's pages describe routing a request to a seller; later rounds aren't described. Buyience keeps every round on the quote.",
    },
    {
      src: `${STOREHIPPO_IMG}/worked-example.webp`,
      name: "Worked example: 8% off a 2,000-unit quote",
      alt: "A deal room where a buyer asks for 8% off, the system flags it below the margin floor, and the owner approves 5% instead",
      caption: "The counter, the approval and the margin check happen on the same quote. The figures are illustrative.",
    },
    {
      src: `${STOREHIPPO_IMG}/pricing-usd.webp`,
      name: "Monthly cost by order value",
      alt: "Line chart of monthly cost: StoreHippo Enterprise rises from $499 with a 0.5% per-order fee, Buyience stays flat at $249 standard or $99 founder price",
      caption: "Published prices, excluding taxes, with StoreHippo's fee applied to order value. StoreHippo's price also covers features Buyience doesn't offer.",
    },
    {
      src: `${STOREHIPPO_IMG}/accounting-handoff.webp`,
      name: "How confirmed orders reach Tally or Busy",
      alt: "StoreHippo connects ERP and CRM systems but doesn't name Tally on the pages checked; Buyience sends invoices and payments one way to Tally Prime",
      caption: "Ask each vendor to show a confirmed order reaching your books, and on which plan.",
    },
    {
      src: `${STOREHIPPO_IMG}/when-to-choose.webp`,
      name: "When to choose StoreHippo or Buyience",
      alt: "Decision tree: revenue across many stores, sellers or apps points to StoreHippo; revenue that starts in a negotiated quote points to Buyience",
      caption: "Start with where your revenue begins, now and in two years.",
    },
    {
      src: `${STOREHIPPO_IMG}/demo-scorecard.webp`,
      name: "Demo scorecard",
      alt: "A demo scorecard with six questions to run against a real quote, with a column to tick for each vendor",
      caption: "Tick only what you saw working in the demo.",
    },
  ],
  toc: [
    { id: "short-version", label: "The short version" },
    { id: "storehippo-strengths", label: "What StoreHippo does well" },
    { id: "quoting", label: "Quoting and negotiation" },
    { id: "pricing", label: "Pricing" },
    { id: "accounting", label: "Accounting and GST" },
    { id: "when-storehippo", label: "When StoreHippo fits" },
    { id: "when-buyience", label: "When Buyience fits" },
    { id: "demo-questions", label: "Demo questions" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Run a real quote through it",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Run your hardest quote through Buyience",
    text: "Put last month's toughest quote through drafting, negotiation and approval. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to compare B2B platforms in a demo",
    description: "Run one real quote from last month through each vendor's demo and check six things.",
    steps: [
      { id: "demo-questions", name: "Show the customer's price", text: "Ask for this customer's price for this quantity, from their agreement.", image: 6 },
      { id: "demo-questions", name: "Test a discount request", text: "Ask who approves 8% off and what stops the price going below cost." },
      { id: "demo-questions", name: "Show the offer history", text: "Ask to see every offer made on the quote." },
      { id: "demo-questions", name: "Show stock held for the order", text: "Ask to see the stock reserved for the order across your locations." },
      { id: "demo-questions", name: "Show the accounting handoff", text: "Ask what reaches your accounting software and what happens if it fails." },
      { id: "demo-questions", name: "Get the full cost", text: "Ask what you will pay per month and per order at your current volume." },
    ],
  },
  glossary: {
    name: "B2B platform comparison terms",
    about: ["digital-sales-room", "margin-floor"],
    mentions: ["rfq", "sub-store"],
    terms: [
      {
        id: "digital-sales-room",
        name: "Digital Sales Room",
        description: "A shared space where buyer and seller see the same quote, its revisions and its approvals.",
      },
      {
        id: "margin-floor",
        name: "Margin floor",
        description: "The lowest margin a quote may go to; prices below it are blocked or need approval.",
      },
      {
        id: "rfq",
        name: "Request for quote (RFQ)",
        description: "A buyer's request for a price on a product or quantity, answered by the seller.",
      },
      {
        id: "sub-store",
        name: "Sub-store",
        description: "A separate storefront, for example by region or category, with its own products and payment options.",
      },
    ],
  },
  product: {
    name: "Nova Core",
    url: "/nova-core",
    description:
      "B2B quoting and commerce platform with AI-assisted quote drafting, a Digital Sales Room, discount approvals, margin floor enforcement and multi-warehouse stock.",
  },
};

const ZOHO = "buyience-vs-zoho-commerce-for-b2b-distributors";
const ZOHO_IMG = `/blog/${ZOHO}`;

const zohoGuide: BlogGuide = {
  seoTitle: "Buyience vs Zoho Commerce for B2B Distributors (2026) | Buyience",
  metaDescription:
    "Buyience vs Zoho Commerce: catalogue B2B with Zoho Books versus quote-led selling with negotiation, discount approvals and margin floors. Pricing and fit.",
  dek: "Zoho Commerce suits catalogue B2B orders with your books in Zoho. Buyience is built for distributors whose revenue starts as a quote: account pricing, negotiation, discount approvals and a margin floor. Here is how they compare.",
  updatedAt: "2026-12-22",
  articleSection: "Comparisons",
  tags: ["Comparison", "Zoho Commerce", "B2B quoting"],
  keywords: [
    "Buyience vs Zoho Commerce",
    "Zoho Commerce alternative",
    "Zoho Commerce B2B",
    "Zoho Commerce pricing",
    "Zoho Commerce quote request",
    "B2B quoting software",
    "discount approval",
    "margin floor",
    "digital sales room",
    "Zoho Books integration",
    "Tally integration",
  ],
  audience: "B2B distributors and wholesalers in India comparing ecommerce and quoting platforms",
  wordCount: 2100,
  timeRequired: "PT12M",
  images: [
    {
      src: `${ZOHO_IMG}/ecosystem-vs-negotiation.webp`,
      name: "Buyience vs Zoho Commerce: ecosystem versus negotiation",
      alt: "Zoho Commerce, Zoho Inventory and Zoho Books overlapping with two-way sync, beside a Buyience negotiation going from tier price to an approved discount above the margin floor",
    },
    {
      src: `${ZOHO_IMG}/quote-flow.webp`,
      name: "Quote flow: request and respond versus rounds on one quote",
      alt: "Zoho's documented quote flow of request, rate, then accept or decline, beside Buyience's loop of drafting, buyer counters, manager approval and floor check until agreed",
      caption: "Zoho's quote documentation covers request, price, accept or decline. In Buyience every round stays on the quote.",
    },
    {
      src: `${ZOHO_IMG}/worked-example.webp`,
      name: "Worked example: a 2,000-unit quote across six SKUs",
      alt: "Price over negotiation rounds: the buyer asks 8% off below the margin floor, the owner approves 5% above it, and the order reserves stock in the second warehouse",
      caption: "In Zoho, as documented, the next round happens by email or phone. The figures are illustrative.",
    },
    {
      src: `${ZOHO_IMG}/pricing-usd.webp`,
      name: "Monthly price comparison",
      alt: "Bar chart: Zoho Commerce Premium at $79 a month billed annually plus Zoho Books priced separately, Buyience founder price $99 and standard price $249",
      caption: "Zoho's Premium price is from an Indian pricing guide dated July 2026. Check Zoho's current figure before you compare.",
    },
    {
      src: `${ZOHO_IMG}/accounting-connections.webp`,
      name: "Accounting connections",
      alt: "Zoho Commerce syncs two ways with Zoho Books; Buyience has no Zoho Books integration and syncs one way to Tally Prime",
      caption: "If your books are in Zoho Books, Zoho's native sync is a real advantage.",
    },
    {
      src: `${ZOHO_IMG}/when-to-choose.webp`,
      name: "When to choose Zoho Commerce or Buyience",
      alt: "A balance scale weighing five reasons to choose Zoho Commerce against five reasons to choose Buyience",
      caption: "Weigh it against how you actually sell today.",
    },
    {
      src: `${ZOHO_IMG}/demo-questions.webp`,
      name: "Five demo questions pinned to one quote",
      alt: "A six-line quote with five numbered pins for price, discount approval, offer history, held stock and the accounting handoff",
      caption: "Ask the vendor to run each part of a real quote live.",
    },
  ],
  toc: [
    { id: "short-version", label: "The short version" },
    { id: "zoho-strengths", label: "What Zoho does well" },
    { id: "quoting", label: "Quoting and negotiation" },
    { id: "pricing", label: "Pricing" },
    { id: "accounting", label: "Accounting and GST" },
    { id: "when-zoho", label: "When Zoho fits" },
    { id: "when-buyience", label: "When Buyience fits" },
    { id: "demo-questions", label: "Demo questions" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Run a real quote through it",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Run your hardest quote through Buyience",
    text: "Put last month's toughest quote through drafting, negotiation and approval. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to compare B2B platforms in a demo",
    description: "Run one real quote from last month through each vendor's demo and check five things.",
    steps: [
      { id: "demo-questions", name: "Show the customer's price", text: "Ask for this customer's price for this quantity, from their agreement.", image: 6 },
      { id: "demo-questions", name: "Test a discount request", text: "Ask who approves 8% off and what stops the price going below cost." },
      { id: "demo-questions", name: "Show the offer history", text: "Ask to see every offer made on the quote." },
      { id: "demo-questions", name: "Show stock held for the order", text: "Ask to see the stock reserved for the order across your locations." },
      { id: "demo-questions", name: "Show the accounting handoff", text: "Ask what reaches your accounting software and what happens if it fails." },
    ],
  },
  glossary: {
    name: "B2B platform comparison terms",
    about: ["digital-sales-room", "margin-floor"],
    mentions: ["price-list", "credit-limit"],
    terms: [
      {
        id: "digital-sales-room",
        name: "Digital Sales Room",
        description: "A shared space where buyer and seller see the same quote, its revisions and its approvals.",
      },
      {
        id: "margin-floor",
        name: "Margin floor",
        description: "The lowest margin a quote may go to; prices below it are blocked or need approval.",
      },
      {
        id: "price-list",
        name: "Price list",
        description: "A set of customer-specific prices, as a percentage discount or volume tiers, shown when that customer logs in.",
      },
      {
        id: "credit-limit",
        name: "Credit limit",
        description: "The most a B2B customer can owe on account before new orders are held.",
      },
    ],
  },
  product: {
    name: "Nova Core",
    url: "/nova-core",
    description:
      "B2B quoting and commerce platform with AI-assisted quote drafting, a Digital Sales Room, discount approvals, margin floor enforcement and multi-warehouse stock.",
  },
};

const ACCOUNTING = "where-accounting-software-ends-and-sales-software-begins";
const ACCOUNTING_IMG = `/blog/${ACCOUNTING}`;

const accountingGuide: BlogGuide = {
  seoTitle: "Tally Alternative for Sales? Where Accounting Ends and Sales Begins | Buyience",
  metaDescription:
    "Tally and Busy record a sale after it happens. Pricing, quoting, negotiation and buyer ordering come first. Who owns what, and how the handoff should work.",
  dek: "Tally and Busy record a sale correctly once it has happened. Pricing, quoting, negotiation and buyer ordering happen before the invoice. Here is who should own what, and how to hand the order over cleanly.",
  updatedAt: "2026-12-22",
  articleSection: "Sales Operations",
  tags: ["Tally", "Accounting software", "B2B sales software"],
  keywords: [
    "Tally alternative for sales",
    "Busy accounting software",
    "TallyPrime quotation",
    "accounting software vs sales software",
    "sales software for distributors",
    "B2B quoting software",
    "Tally integration",
    "customer-specific pricing",
    "margin floor",
    "order to invoice handoff",
  ],
  audience: "Indian B2B distributors and wholesalers running their books in Tally or Busy",
  wordCount: 2150,
  timeRequired: "PT11M",
  images: [
    {
      src: `${ACCOUNTING_IMG}/before-and-after-the-invoice.webp`,
      name: "Before and after the invoice",
      alt: "Sales software covers price, quote, negotiation, approval, held stock and buyer orders up to the confirmed order; Tally or Busy then records the invoice, GST, ledger, stock and receivable",
    },
    {
      src: `${ACCOUNTING_IMG}/price-decided-elsewhere-usd.webp`,
      name: "The price is decided somewhere else, then typed in",
      alt: "A WhatsApp thread, a rep's Excel sheet and a rep's memory each feed a price that is typed again into the accounting software's sales order, with no agreement check or discount approval",
      caption: "“We quote in Tally” usually means the price was decided elsewhere and retyped.",
    },
    {
      src: `${ACCOUNTING_IMG}/built-around-the-voucher.webp`,
      name: "Built around the voucher",
      alt: "Quotations, sales orders and delivery notes have no effect on accounts or stock until a sales voucher posts the ledger, GST, stock movement and receivable",
      caption: "Both products can hold a quote or an order. What they are built around is the voucher.",
    },
    {
      src: `${ACCOUNTING_IMG}/sales-work-before-the-invoice-usd.webp`,
      name: "Six jobs before the invoice",
      alt: "Six sales jobs before an invoice: deciding the price, getting the quote out, protecting margin, committing stock, letting buyers order and following up",
      caption: "Every one of these happens before an invoice exists.",
    },
    {
      src: `${ACCOUNTING_IMG}/who-owns-what-usd.webp`,
      name: "Which system owns what",
      alt: "Sales software owns price agreements, quotes, discount approvals, promised stock and buyer ordering; accounting owns invoices, GST, ledgers and collections; payment terms are agreed in sales and tracked in accounting",
      caption: "When the same data has two owners, such as a price in Tally and in a rep's sheet, errors follow.",
    },
    {
      src: `${ACCOUNTING_IMG}/keep-your-books-fix-the-sale.webp`,
      name: "Replace Tally, or put sales software in front of it",
      alt: "Replacing Tally moves ledgers, GST filings and the audit trail but leaves slow quotes and margin leakage; keeping Tally with sales software in front fixes them where they start",
      caption: "The problems you want to fix happen before the invoice.",
    },
    {
      src: `${ACCOUNTING_IMG}/clean-handoff-usd.webp`,
      name: "A clean handoff",
      alt: "A confirmed order flows one way from sales software to an invoice in accounting with matching customer and item codes, raised once, and a sync failure flagged the same day",
      caption: "One direction, one invoice, matching codes and visible failures.",
    },
  ],
  toc: [
    { id: "tally-for-quotes", label: "“We quote in Tally”" },
    { id: "built-for", label: "What Tally and Busy do" },
    { id: "sales-work", label: "Where sales work happens" },
    { id: "ownership", label: "Who owns what" },
    { id: "replace-tally", label: "Replace Tally?" },
    { id: "handoff", label: "The handoff" },
    { id: "buyience", label: "Where Buyience fits" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Keep your books. Fix the sale.",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Keep your books. Fix the sale.",
    text: "Set up your price tiers and a test quote, or book a demo and we will walk through how Buyience works alongside your accounting software. 14 days, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to hand confirmed orders from sales software to accounting",
    description: "Four rules for a clean handoff between sales software and Tally or Busy.",
    steps: [
      { id: "handoff", name: "Send data one way", text: "Confirmed sales flow from sales software to accounting; financial records never overwrite sales data.", image: 6 },
      { id: "handoff", name: "Raise each invoice in one place", text: "Decide whether the invoice is raised in the sales system or in accounting, and never in both." },
      { id: "handoff", name: "Match customer and item codes", text: "Use the same customer names and item codes in both systems so syncing needs no manual matching." },
      { id: "handoff", name: "Make failures visible", text: "Make sure someone knows the same day when a record does not sync, not at month-end." },
    ],
  },
  glossary: {
    name: "Accounting and sales software terms",
    about: ["sales-voucher", "margin-floor"],
    mentions: ["proforma-invoice", "customer-specific-pricing"],
    terms: [
      {
        id: "sales-voucher",
        name: "Sales voucher",
        description: "The accounting entry that records a completed sale and posts it to the ledger, GST and stock.",
      },
      {
        id: "margin-floor",
        name: "Margin floor",
        description: "The lowest margin a quote may go to; prices below it are blocked or need approval.",
      },
      {
        id: "proforma-invoice",
        name: "Proforma invoice",
        description: "A preliminary invoice sent before a sale is final, often used as a quote.",
      },
      {
        id: "customer-specific-pricing",
        name: "Customer-specific pricing",
        description: "Prices set per customer or customer group through tiers, contract prices and volume breaks.",
      },
    ],
  },
  product: {
    name: "Nova Core",
    url: "/nova-core",
    description:
      "B2B sales software for distributors with customer price tiers, AI-assisted quote drafting, a Digital Sales Room, discount approvals, margin floor enforcement and multi-warehouse stock.",
  },
};

const STOREFRONT = "what-b2b-buyers-actually-need-from-a-storefront";
const STOREFRONT_IMG = `/blog/${STOREFRONT}`;

const storefrontGuide: BlogGuide = {
  seoTitle: "What B2B Buyers Need From a Storefront: 5 Questions | Buyience",
  metaDescription:
    "A B2B storefront wins on accuracy: the buyer's own price, real stock, their payment terms, fast reordering and a route to a person. Plus a five-row audit.",
  dek: "B2B buyers judge a storefront on whether they can trust it enough to order without calling you. Here are the five questions it has to answer, and how to audit yours in an afternoon.",
  updatedAt: "2026-12-22",
  articleSection: "B2B Storefront",
  tags: ["B2B storefront", "Self-service ordering", "Buyer portal"],
  keywords: [
    "B2B storefront",
    "what B2B buyers want",
    "B2B buyer portal",
    "B2B self-service ordering",
    "B2B ecommerce features",
    "customer-specific pricing",
    "B2B reorder",
    "net 30 terms checkout",
    "request a quote",
    "digital sales room",
  ],
  audience: "B2B distributors and wholesalers planning or improving a buyer storefront",
  wordCount: 2150,
  timeRequired: "PT11M",
  images: [
    {
      src: `${STOREFRONT_IMG}/five-buyer-questions-usd.webp`,
      name: "Five questions every B2B buyer asks",
      alt: "A signed-in product page showing the buyer's own price, available stock, Net 30 terms, a reorder button and an ask-for-a-quote button, pinned to five buyer questions",
    },
    {
      src: `${STOREFRONT_IMG}/buyers-want-it-to-agree-usd.webp`,
      name: "What B2B buyer surveys found",
      alt: "Gartner findings: 61% of B2B buyers preferred a rep-free experience in June 2025 and 67% in March 2026; 69% saw a website disagree with sellers; rep-free buyers had 23% higher purchase regret",
      caption: "Gartner surveys of B2B buyers across industries, not distributors specifically.",
    },
    {
      src: `${STOREFRONT_IMG}/same-product-three-prices-usd.webp`,
      name: "Same product, three accounts, three prices",
      alt: "Three signed-in buyers see the same bolt at $0.40, $0.38 and $0.36 from their own agreements, each with a 500+ volume break, all from one set of price rules",
      caption: "Log in as three accounts and check each price against what a rep would quote today.",
    },
    {
      src: `${STOREFRONT_IMG}/stock-you-can-rely-on.webp`,
      name: "Stock the buyer can actually have",
      alt: "900 on hand with 300 promised leaves 600 available; a cart for 1,000 warns that only 600 are available and offers partial shipment, backorder or a conversation",
      caption: "Stock already promised to another order is not available stock.",
    },
    {
      src: `${STOREFRONT_IMG}/checkout-on-their-terms-usd.webp`,
      name: "Checkout on the buyer's terms",
      alt: "A checkout with On account · Net 30 selected, USD currency, a PO reference and a credit limit meter, beside the PO, approval chain and spend limits larger accounts may need",
      caption: "Ask your largest accounts what their purchasing team requires before assuming a simple checkout will do.",
    },
    {
      src: `${STOREFRONT_IMG}/reorder-shortest-path.webp`,
      name: "Reordering as the shortest path",
      alt: "Rebuilding a 12-line order through the catalogue takes 24 or more clicks; reordering it from order history takes three, at today's account prices",
      caption: "Reordering should be the shortest path on the site, not buried under the catalogue.",
    },
    {
      src: `${STOREFRONT_IMG}/handoff-to-a-person-usd.webp`,
      name: "Self-service, with a handoff to a person",
      alt: "Routine orders check out alone; orders that need judgment become a quote request with items attached, which a rep picks up with context and agrees in a Digital Sales Room",
      caption: "Self-service for routine orders, an easy handoff to a person for everything else.",
    },
  ],
  toc: [
    { id: "not-b2c", label: "Not a smaller B2C shop" },
    { id: "my-price", label: "“Is this my price?”" },
    { id: "availability", label: "“Can I get it?”" },
    { id: "terms", label: "“On our terms?”" },
    { id: "reorder", label: "“Ordered this before”" },
    { id: "talk", label: "“Talk to someone”" },
    { id: "audit", label: "Audit your storefront" },
    { id: "buyience", label: "Where Buyience fits" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "See what your buyers would see",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "See what your buyers would see",
    text: "Start a 14-day free trial and set up a test account with your own price tiers, or book a demo and we will walk through the storefront with your catalogue.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to audit a B2B storefront",
    description: "Five checks, one per buyer question, that you can run in an afternoon.",
    steps: [
      { id: "audit", name: "Check account prices", text: "Log in as three accounts with different agreements and confirm prices match what a rep would quote today.", image: 2 },
      { id: "audit", name: "Check stock", text: "Compare storefront stock to the warehouse for five SKUs; stock already promised should not show as available.", image: 3 },
      { id: "audit", name: "Check terms at checkout", text: "Place a test order as an on-account customer and confirm it completes on their terms and in their currency.", image: 4 },
      { id: "audit", name: "Check reordering", text: "Repeat a past order with ten or more lines and confirm it takes a few clicks at current account prices.", image: 5 },
      { id: "audit", name: "Check the handoff", text: "Request a quote from a product page and confirm it reaches a person with the items and account attached.", image: 6 },
    ],
  },
  glossary: {
    name: "B2B storefront terms",
    about: ["b2b-storefront", "volume-break"],
    mentions: ["digital-sales-room", "payment-terms"],
    terms: [
      {
        id: "b2b-storefront",
        name: "B2B storefront",
        description: "An online ordering site for business customers that shows each signed-in buyer their own prices, stock and terms.",
      },
      {
        id: "volume-break",
        name: "Volume break",
        description: "A quantity at which the unit price drops, such as a lower price at 500 units or more.",
      },
      {
        id: "digital-sales-room",
        name: "Digital Sales Room",
        description: "A shared space where buyer and seller see the same quote, its revisions and its approvals.",
      },
      {
        id: "payment-terms",
        name: "Payment terms",
        description: "The credit agreed with a customer, such as Net 30, letting them order on account and pay later.",
      },
    ],
  },
  product: {
    name: "Buyience B2B Storefront",
    url: "/b2b-storefront",
    description:
      "Buyer portal with account-specific prices from customer groups and tiers, order history, multi-warehouse stock reserved at order, Net 30/60/90 terms and multi-currency.",
  },
};

const SUPPLIER = "supplier-management-for-distributors-what-to-automate-first";
const SUPPLIER_IMG = `/blog/${SUPPLIER}`;

const supplierGuide: BlogGuide = {
  seoTitle: "Supplier Management for Distributors: What to Automate First | Buyience",
  metaDescription:
    "Supplier management produces the cost data every price depends on. Automate supplier records, POs, receiving and cost-to-pricing before lead times and reorder points.",
  dek: "Supplier management is usually automated last because no customer sees it. It is upstream of every price you set. Here is the order that works, what each step needs, and what to leave manual.",
  updatedAt: "2026-12-22",
  articleSection: "Operations",
  tags: ["Supplier management", "Purchasing", "Inventory"],
  keywords: [
    "supplier management for distributors",
    "supplier management automation",
    "purchase order automation",
    "three-way matching",
    "receiving reconciliation",
    "landed cost",
    "lead time variability",
    "reorder point",
    "supplier performance",
    "margin floor",
  ],
  audience: "Distributor owners, purchasing and operations managers",
  wordCount: 1900,
  timeRequired: "PT12M",
  images: [
    {
      src: `${SUPPLIER_IMG}/upstream-of-every-price-usd.webp`,
      name: "Upstream of every price",
      alt: "A supplier invoice at $3.82 is typed into the cost field as $3.62, the margin floor is computed on it, and a quote shows a healthy 18.5% margin while the real margin is 14.0%",
    },
    {
      src: `${SUPPLIER_IMG}/dependency-order.webp`,
      name: "Automate in dependency order",
      alt: "A staircase of seven steps, from supplier records to supplier performance, each producing the data the next needs, with a crossed-out shortcut that starts with reorder points",
      caption: "Each step produces the data the next one needs.",
    },
    {
      src: `${SUPPLIER_IMG}/one-supplier-record-usd.webp`,
      name: "One supplier record",
      alt: "Supplier data scattered across an accounting system, an inbox, a spreadsheet and one person's memory merges into a single record with price, minimum order, quoted lead time, terms and an owner",
      caption: "Every later step reads from this record. Illustrative example.",
    },
    {
      src: `${SUPPLIER_IMG}/three-way-match-usd.webp`,
      name: "Three-way match",
      alt: "A purchase order for 5,000 at $3.69, goods received of 4,800 and an invoice for 5,000 at $3.82; the short delivery and price change are flagged, stock updates to 4,800 and the invoice is held",
      caption: "Discrepancies get flagged instead of absorbed. Illustrative example.",
    },
    {
      src: `${SUPPLIER_IMG}/cost-into-the-floor-usd.webp`,
      name: "Cost into the margin floor",
      alt: "Connected: a PO received at $3.82 updates landed cost and a $4.39 floor that blocks a $4.30 quote. Stale: a 74-day-old $3.69 cost gives a $4.24 floor that approves it at an 11.2% real margin",
      caption: "Connect receiving to cost, and cost to the floor. Illustrative example.",
    },
    {
      src: `${SUPPLIER_IMG}/plan-around-the-spread.webp`,
      name: "Plan around the spread",
      alt: "Delivery times for two suppliers against a 10-day quoted lead time: Supplier A averages 14 days with a 12 to 16 range, Supplier B 12 days with a 7 to 25 range, and Supplier B needs far more safety stock",
      caption: "Variability, not a long average, sets the safety stock. Illustrative example.",
    },
    {
      src: `${SUPPLIER_IMG}/supplier-scorecard.webp`,
      name: "Supplier scorecard",
      alt: "Four suppliers ranked by on-time rate, fill rate, price trend and discrepancies, with the last eleven deliveries from one supplier averaging nine days late and a single-source warning",
      caption: "Renewals change when you can quote your own records. Illustrative example.",
    },
  ],
  toc: [
    { id: "sequence", label: "Why sequence matters" },
    { id: "step-1", label: "1. Supplier records" },
    { id: "step-2", label: "2. Purchase orders" },
    { id: "step-3", label: "3. Receiving" },
    { id: "step-4", label: "4. Cost into pricing" },
    { id: "step-5", label: "5. Measured lead times" },
    { id: "step-6", label: "6. Reorder points" },
    { id: "step-7", label: "7. Supplier performance" },
    { id: "not-yet", label: "What not to automate" },
    { id: "buyience", label: "How Nova Core handles it" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Price on the cost you actually pay",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Close the loop from purchase to price",
    text: "Supplier records, purchase orders and receiving on the same platform as your margin floors. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to automate supplier management in the right order",
    description: "Seven steps for distributors, each producing the data the next one needs.",
    steps: [
      { id: "step-1", name: "Consolidate supplier records", text: "Keep one record per supplier and product with price, minimum order quantity, quoted lead time, terms and an owner.", image: 2 },
      { id: "step-2", name: "Generate purchase orders", text: "Create POs from the data that triggered them, with an approval threshold and a record of who raised and approved each one." },
      { id: "step-3", name: "Reconcile receiving", text: "Match the PO, goods received and the supplier invoice, update stock on receipt and flag price or quantity differences.", image: 3 },
      { id: "step-4", name: "Feed cost into pricing", text: "Let a received PO update landed cost, and let that cost recalculate the margin floor used in quoting.", image: 4 },
      { id: "step-5", name: "Measure lead times", text: "Record promised against actual delivery dates per supplier and product, and look at the spread, not just the average." },
      { id: "step-6", name: "Set reorder points", text: "Calculate reorder points per location from measured usage and measured lead-time variability.", image: 5 },
      { id: "step-7", name: "Track supplier performance", text: "Rank suppliers on on-time delivery, fill rate, price stability and discrepancies from your own records.", image: 6 },
    ],
  },
  glossary: {
    name: "Supplier management terms",
    about: ["three-way-match", "landed-cost"],
    mentions: ["reorder-point", "safety-stock", "margin-floor"],
    terms: [
      {
        id: "three-way-match",
        name: "Three-way match",
        description: "Comparing the purchase order, the goods received and the supplier invoice for quantity and price.",
      },
      {
        id: "landed-cost",
        name: "Landed cost",
        description: "The full cost of a product delivered to your warehouse, including purchase price, freight and duties.",
      },
      {
        id: "reorder-point",
        name: "Reorder point",
        description: "The stock level that triggers a new order: usage over the lead time plus safety stock.",
      },
      {
        id: "safety-stock",
        name: "Safety stock",
        description: "Extra stock held to cover variability in demand and supplier lead time.",
      },
      {
        id: "margin-floor",
        name: "Margin floor",
        description: "The lowest margin a quote may go to; prices below it are blocked or need approval.",
      },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/nova-core",
    description:
      "Supplier management, purchase orders and the PO-to-stock link on the same platform as pricing, margin floors and quoting, so cost captured at receiving is the cost the floor is computed against.",
  },
};

const SEASONAL = "seasonal-demand-spikes-inventory-planning-for-corporate-gifting-brands";
const SEASONAL_IMG = `/blog/${SEASONAL}`;

const seasonalGuide: BlogGuide = {
  seoTitle: "Seasonal Demand Spikes: Inventory Planning for Corporate Gifting | Buyience",
  metaDescription:
    "Plan corporate gifting inventory for the peak, not the average: measure last peak, schedule back through supplier lead times, pre-commit blanks, plan capacity and check the forecast early.",
  dek: "Corporate gifting volume lands in a few weeks a year, so averages mislead. How to measure your peak, commit stock before the orders exist, plan capacity and fix systems in the off-season.",
  updatedAt: "2026-12-22",
  articleSection: "B2B",
  tags: ["Corporate gifting", "Inventory planning", "Seasonality"],
  keywords: [
    "seasonal demand planning",
    "corporate gifting inventory",
    "peak season planning",
    "backward scheduling",
    "supplier lead time",
    "pre-commit inventory",
    "blank stock",
    "capacity planning",
    "forecast checkpoint",
    "available to promise",
  ],
  audience: "Corporate gifting brands, operations and inventory planners",
  wordCount: 1620,
  timeRequired: "PT8M",
  images: [
    {
      src: `${SEASONAL_IMG}/peak-not-average.webp`,
      name: "Plan for the weeks that happen, not the average",
      alt: "A gifting brand's year as 52 weekly bars: a flat quiet base, a small March bump and an eight-week October–November peak holding 58% of the year's units, with the busiest week at 3,600 units, 5.5 times the 657-unit average that only 3 weeks land near",
    },
    {
      src: `${SEASONAL_IMG}/averages-mislead.webp`,
      name: "Capacity set to the average fails twice",
      alt: "Weekly demand against capacity fixed at the 657-unit average: grey idle capacity from January to September and 14,486 units of orders above capacity during the October–November peak",
      caption: "Peak-week capacity is the real constraint. Illustrative example.",
    },
    {
      src: `${SEASONAL_IMG}/know-your-peak-usd.webp`,
      name: "Measure the peak from last year's data",
      alt: "Four peak measures: 58% of annual units in the top 8 weeks, 53% of orders placed within three weeks of the arrive-by date, 38 orders worth $14.2K declined, late or rushed at a loss, and 6 of 140 SKUs carrying 58% of peak units",
      caption: "Four numbers from your own history. Illustrative example.",
    },
    {
      src: `${SEASONAL_IMG}/plan-backward-from-arrival.webp`,
      name: "The stock decision comes before the orders do",
      alt: "Counting back from an 11 December event through 3 days of transit, 18 days of production, 6 days of proofing to orders finalising on 14 November, and 8 weeks of supplier lead time to a 19 September stock commitment, when only 9% of the season's orders have been placed",
      caption: "Schedule back through supplier lead time. Illustrative example.",
    },
    {
      src: `${SEASONAL_IMG}/commit-or-keep-flexible.webp`,
      name: "Commit to blanks, not to bets",
      alt: "Commit early for long lead times, consistent top sellers, bases shared across configurations and custom supplier runs; keep flexible for short lead times, unproven items, uncontracted single-client programmes and high obsolescence risk. A blank bottle can serve three programmes; a decorated one serves one",
      caption: "Pre-commit base stock where it's justified. Illustrative example.",
    },
    {
      src: `${SEASONAL_IMG}/capacity-not-inventory.webp`,
      name: "Stock is the widest pipe. The narrowest sets the week.",
      alt: "A peak week of 3,600 units ordered flowing through stock on hand at 6,000 a week, quoting at 3,000, decoration at 2,400 and packing and shipping at 2,800, so only 2,400 ship and 1,200 units a week are over the decoration ceiling",
      caption: "Plan quoting, decoration, shipping and staffing as well as stock. Illustrative example.",
    },
    {
      src: `${SEASONAL_IMG}/checkpoint-before-lead-time.webp`,
      name: "Check the forecast while a reorder can still arrive",
      alt: "Cumulative orders running 22% above forecast: a checkpoint in week 32 lets an 8-week reorder land in week 40, before the peak, while a checkpoint in week 43 confirms the shortfall with a reorder landing in week 51, after the peak",
      caption: "Set the checkpoint by supplier lead time. Illustrative example.",
    },
    {
      src: `${SEASONAL_IMG}/fix-it-in-the-off-season.webp`,
      name: "Fix it in February, not in October",
      alt: "A gifting year as a ring: review the peak in January, change systems February to June, run them live in July and August, commit stock in September, and freeze changes through the October to December peak",
      caption: "Change systems in the slow months. Illustrative example.",
    },
    {
      src: `${SEASONAL_IMG}/nova-core-peak-planning.webp`,
      name: "Quote at peak against stock you can actually promise",
      alt: "Nova Core available-to-promise across Bengaluru and Delhi warehouses beside an AI Quote Engine quote for 2,400 steel bottles flagged as 340 short of the 2,060 available, with options to transfer from an inbound PO or split delivery and a 7-day hold on the available stock",
      caption: "How Nova Core supports seasonal planning. Illustrative example.",
    },
  ],
  toc: [
    { id: "averages", label: "Why averages mislead" },
    { id: "peak", label: "1. Measure your peak" },
    { id: "backward", label: "2. Work backward" },
    { id: "commit", label: "3. Commit vs flexible" },
    { id: "capacity", label: "4. Plan capacity" },
    { id: "checkpoint", label: "5. Forecast checkpoint" },
    { id: "off-season", label: "6. Off-season work" },
    { id: "nova-core", label: "How Nova Core helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Quote peak against real stock",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Get through peak on stock you can promise",
    text: "Live available-to-promise across warehouses and AI-priced quotes flagged against it before they're confirmed. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to plan inventory for seasonal demand spikes in corporate gifting",
    description: "Measure the peak, schedule backward, choose what to pre-commit, plan capacity, set a forecast checkpoint and change systems off-season.",
    steps: [
      { id: "peak", name: "Measure last year's peak", text: "Find the top-8-week share, order-to-deadline timing, what you turned away and which SKUs concentrate.", image: 2 },
      { id: "backward", name: "Work backward from arrival dates", text: "Count back through transit, production, proofing, order finalisation and supplier lead time.", image: 3 },
      { id: "commit", name: "Separate committed from flexible stock", text: "Pre-commit long-lead, proven and shared base stock as blanks; keep the rest flexible.", image: 4 },
      { id: "capacity", name: "Plan capacity", text: "Size quoting, decoration, fulfilment and staffing for the peak week.", image: 5 },
      { id: "checkpoint", name: "Set a forecast checkpoint", text: "Compare orders to forecast early enough that a reorder can still clear supplier lead time.", image: 6 },
      { id: "off-season", name: "Change systems off-season", text: "Review after peak, change systems in the slow months and freeze changes before peak.", image: 7 },
    ],
  },
  glossary: {
    name: "Seasonal planning terms",
    about: ["peak-capacity", "backward-scheduling"],
    mentions: ["supplier-lead-time", "available-to-promise", "blank-stock"],
    terms: [
      { id: "peak-capacity", name: "Peak-week capacity", description: "The most you can quote, produce, customise and ship in your busiest single week." },
      { id: "backward-scheduling", name: "Backward scheduling", description: "Planning from a fixed arrival date back through each step to find the latest start dates." },
      { id: "supplier-lead-time", name: "Supplier lead time", description: "Time from placing a supplier order to having the stock available." },
      { id: "available-to-promise", name: "Available to promise (ATP)", description: "Stock on hand and inbound that isn't already reserved and can be committed to a new order." },
      { id: "blank-stock", name: "Blank stock", description: "Undecorated base products that can still be customised for any client programme." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/inventory-management",
    description:
      "Multi-warehouse inventory with real-time available-to-promise, large quotes flagged against stock before confirmation, and the AI Quote Engine taking manual pricing out of peak-week quoting.",
  },
};

const GIFT_QUOTE = "how-to-quote-custom-branded-corporate-gifts-without-a-spreadsheet";
const GIFT_QUOTE_IMG = `/blog/${GIFT_QUOTE}`;

const giftQuoteGuide: BlogGuide = {
  seoTitle: "How to Quote Custom-Branded Corporate Gifts Without a Spreadsheet | Buyience",
  metaDescription:
    "Quote custom-branded gifts as a configuration: separate setup from per-unit costs, write decoration and variant-split rules once, quote the date, and check margin on the full cost.",
  dek: "A custom gift quote is a configuration, not a price lookup. How to turn setup fees, decoration, variant splits, lead time and margin into rules so every quote prices itself.",
  updatedAt: "2026-12-22",
  articleSection: "B2B",
  tags: ["Corporate gifting", "CPQ", "Quoting"],
  keywords: [
    "custom branded gifts quote",
    "corporate gift quoting",
    "promotional products pricing",
    "setup fees",
    "decoration pricing",
    "screen print setup cost",
    "variant split pricing",
    "quantity breaks",
    "CPQ for gifting",
    "margin floor",
  ],
  audience: "Corporate gifting and promotional products businesses, sales reps and quoting teams",
  wordCount: 1800,
  timeRequired: "PT8M",
  images: [
    {
      src: `${GIFT_QUOTE_IMG}/one-sentence-eight-variables-usd.webp`,
      name: "One sentence, eight variables that interact",
      alt: "Three branded bottles in blue, white and black connected to eight variables: base product, decoration method, imprint colours, locations, setup fees, variant split, packaging and turnaround, resolving a request for 400 bottles into a configured quote of $1,233.33 at $3.08 a unit",
    },
    {
      src: `${GIFT_QUOTE_IMG}/relationships-live-in-a-head-usd.webp`,
      name: "The numbers fit in cells. The rules don't.",
      alt: "A bottle quote spreadsheet with rows for three bottle colours, screen print and gift box, beside the rules it can't hold: setup scales with colours times locations, per-colour cost depends on the method, breaks on total or per variant, and minimums per variant",
      caption: "The relationships live with whoever builds the quote. Illustrative example.",
    },
    {
      src: `${GIFT_QUOTE_IMG}/fixed-vs-per-unit-usd.webp`,
      name: "Setup is paid once. Spread it, don't blend it.",
      alt: "Per-unit cost of a bottle at 50, 100, 200, 400 and 600 units, falling from $2.67 to $2.12 as $30.00 of setup is spread from $0.60 to $0.05 a unit, beside a quote kept as a fixed setup component and a $2.07 per-unit component",
      caption: "Keep fixed and per-unit costs as separate components. Illustrative example.",
    },
    {
      src: `${GIFT_QUOTE_IMG}/decoration-rule-set-usd.webp`,
      name: "Pick the options. The rules resolve the cost.",
      alt: "A rep selects screen print, 2 colours, 1 location and three bottle colours; screen print rules fire for setup per colour per location, a repeat setup for white bottles, a run cost per colour per unit and a minimum order check, giving $108 of decoration for 400",
      caption: "Define each decoration method once. Illustrative example.",
    },
    {
      src: `${GIFT_QUOTE_IMG}/variant-split-rules-usd.webp`,
      name: "400 bottles, three colours: which break applies?",
      alt: "400 bottles split 150 blue, 150 white and 100 black, with three rule questions: the break on the total gives $1.60 a bottle while per variant gives $1.72 and $48.00 more, a 100-per-colour minimum that black just meets, and a contrast ink on white that repeats $30.00 of setup",
      caption: "Answer split questions once, as rules. Illustrative example.",
    },
    {
      src: `${GIFT_QUOTE_IMG}/lead-time-in-the-quote.webp`,
      name: "A date is part of the price",
      alt: "A production timeline working back from an event in week 5: 40 black bottles inbound, proof approval, screen printing, gift boxing and delivery on day 28, beside available-to-promise stock for blue, white and black bottles and standard or rush tiers with a 15% surcharge",
      caption: "Quote turnaround against stock you can promise. Illustrative example.",
    },
    {
      src: `${GIFT_QUOTE_IMG}/revisions-are-one-input-usd.webp`,
      name: "Change one input. Everything that depends on it moves.",
      alt: "Changing the quantity from 400 to 600 bottles moves the bottle break from $1.60 to $1.52, setup per unit from $0.15 to $0.10, the print run, gift boxes and total cost to $1,254, and the unit price at 28% margin from $3.08 to $2.90",
      caption: "A revision is one edit, not a rebuild. Illustrative example.",
    },
    {
      src: `${GIFT_QUOTE_IMG}/margin-below-the-floor-usd.webp`,
      name: "Three small favours, one quote below the floor",
      alt: "A margin waterfall from 28.0% quoted to 24.3% with setup absorbed, 22.2% with $0.08 off per unit and 18.7% with a free box upgrade, below a 20% floor, so the quote is routed to the sales manager for approval before it is sent",
      caption: "Check the floor on the fully configured cost. Illustrative example.",
    },
    {
      src: `${GIFT_QUOTE_IMG}/nova-core-configured-gift-quote-usd.webp`,
      name: "Configured once, produced as quoted",
      alt: "A Nova Core CPQ quote for 400 bottles with bottle, print run, setup and gift box lines totalling $1,233.33 at 28.0% margin above a 20% floor, carried to a production order with the same 150 blue, 150 white and 100 black split, 2-colour logo, contrast ink on white and gift box",
      caption: "How Nova Core handles custom gift quoting. Illustrative example.",
    },
  ],
  toc: [
    { id: "why-spreadsheets", label: "Why spreadsheets struggle" },
    { id: "fixed-vs-unit", label: "Fixed vs per-unit costs" },
    { id: "decoration-rules", label: "Decoration as rules" },
    { id: "variant-splits", label: "Variant splits" },
    { id: "lead-time", label: "Lead time in the quote" },
    { id: "revisions", label: "Cheap revisions" },
    { id: "margin", label: "Margin visibility" },
    { id: "nova-core", label: "How Nova Core helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Quote configurations, not cells",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Let every custom quote price itself",
    text: "Decoration, setup, variant splits, turnaround and margin floors as rules, carried from quote to order. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to quote custom-branded corporate gifts without a spreadsheet",
    description: "Separate cost types, encode decoration and split rules, quote the date, make revisions one input, and check margin on the full configuration.",
    steps: [
      { id: "fixed-vs-unit", name: "Separate fixed and per-unit costs", text: "Keep setup and origination apart from product, run and packaging costs so quantity changes are adjustments.", image: 2 },
      { id: "decoration-rules", name: "Model decoration as rules", text: "For each method define setup basis, repeats, run cost, breaks, minimums and extra-cost triggers.", image: 3 },
      { id: "variant-splits", name: "Write variant-split rules", text: "Decide whether breaks apply to the total or per variant, the minimum per variant, and when setup repeats.", image: 4 },
      { id: "lead-time", name: "Quote lead time with the price", text: "Price turnaround tiers explicitly against available-to-promise stock.", image: 5 },
      { id: "revisions", name: "Make revisions one input", text: "Let quantity or spec changes recalculate every dependent cost together.", image: 6 },
      { id: "margin", name: "Check margin on the configured cost", text: "Apply the margin floor to the full configured cost and route anything below it for approval before sending.", image: 7 },
    ],
  },
  glossary: {
    name: "Custom gift quoting terms",
    about: ["cpq", "setup-fee"],
    mentions: ["quantity-break", "variant-split", "available-to-promise", "margin-floor"],
    terms: [
      { id: "cpq", name: "CPQ (configure, price, quote)", description: "Software that prices a quote from configuration choices and rules instead of a manual calculation." },
      { id: "setup-fee", name: "Setup fee", description: "A fixed cost per order, such as a screen or digitised file, usually per colour per location." },
      { id: "quantity-break", name: "Quantity break", description: "A quantity range with its own unit price." },
      { id: "variant-split", name: "Variant split", description: "One order divided across colours, sizes or other variants of the same product." },
      { id: "available-to-promise", name: "Available to promise", description: "Stock that can actually be committed to a new order by a given date." },
      { id: "margin-floor", name: "Margin floor", description: "The minimum margin a quote may go out at without approval." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/cpq-configurator",
    description:
      "CPQ that resolves decoration, setup, variant splits, packaging and turnaround from rules, keeps fixed and per-unit costs separate, checks margin floors on the configured cost, and carries the configuration to the order.",
  },
};

const GIFT_RFP = "corporate-gifting-rfps-streamlining-the-quote-to-order-process";
const GIFT_RFP_IMG = `/blog/${GIFT_RFP}`;

const giftRfpGuide: BlogGuide = {
  seoTitle: "Corporate Gifting RFPs: From Quote to First Order | Buyience",
  metaDescription:
    "How to win and run corporate gifting RFPs: qualify before you respond, build answers from components, price the programme, reprice scenarios fast and hand over cleanly.",
  dek: "Gifting RFPs are won on qualification, speed and structure, and lost in the gap after the award. How to bid less, price programmes properly and get from award to first order cleanly.",
  updatedAt: "2026-12-22",
  articleSection: "B2B",
  tags: ["Corporate gifting", "RFPs", "Programme pricing"],
  keywords: [
    "corporate gifting RFP",
    "gifting RFP response",
    "bid no bid",
    "RFP response library",
    "programme pricing",
    "volume bands",
    "corporate gifting programme",
    "quote to order",
    "gifting rate card",
    "B2B ordering portal",
  ],
  audience: "Corporate gifting and promotional products businesses, sales and bid teams",
  wordCount: 1840,
  timeRequired: "PT8M",
  images: [
    {
      src: `${GIFT_RFP_IMG}/rfp-to-repeat-orders.webp`,
      name: "Won on speed and structure, kept after the award",
      alt: "An RFP for an employee recognition programme across 6 offices at about 5,000 units a year, leading through five stages, qualify, respond, reprice, hand over and reorder, to a live programme where the client's own people place orders",
    },
    {
      src: `${GIFT_RFP_IMG}/qualify-before-you-respond.webp`,
      name: "The most valuable RFP decision is no",
      alt: "A bid/no-bid scorecard with five questions: an incumbent for six years, a cold start, embroidery-heavy requirements, acceptable volume at banded pricing and a missing mandatory certification, stamped no bid with 40 hours kept",
      caption: "Qualify on day one. Illustrative example.",
    },
    {
      src: `${GIFT_RFP_IMG}/build-from-components.webp`,
      name: "Assemble the answer, then tailor what scores",
      alt: "A response library of capability statements, process, compliance documents, cleared case examples and a stale pricing framework feeding a response where library sections are drafted and the programme and pricing sections are written for this RFP",
      caption: "Keep the library current; tailor where the client scores. Illustrative example.",
    },
    {
      src: `${GIFT_RFP_IMG}/price-the-programme-usd.webp`,
      name: "A forecast isn't a commitment. Price like it.",
      alt: "A forecast of 5,000 units arriving as 2,000: one $4.80 rate drops margin from 14.6% to 5.2% and gross profit to $500, while volume bands price 2,000 units at $5.30 for 14.2% margin and $1,500, beside programme costs, a rate card and a 5% review trigger",
      caption: "Volume bands, separate programme costs, a rate card and a review trigger. Illustrative example.",
    },
    {
      src: `${GIFT_RFP_IMG}/reprice-the-same-day-usd.webp`,
      name: "Shortlisted. Now reprice it by tonight.",
      alt: "An evaluator asks on Monday for 3,000 units with a bamboo bottle in two colours; the change reprices to $5.12 from a $5.00 band, minus $0.18 and plus $0.30, in 40 minutes, while a bidder rebuilding a spreadsheet returns on Thursday after the Wednesday shortlist call",
      caption: "A revised scenario is a configuration change. Illustrative example.",
    },
    {
      src: `${GIFT_RFP_IMG}/award-to-first-order.webp`,
      name: "The writer hands over. The runner inherits it.",
      alt: "A handover pack from bid writer to programme manager carrying every commitment, pricing as rules, client requirements and named contacts, above a timeline of award, kickoff, first proof approved and first delivery",
      caption: "Kick off before the first order is in production. Illustrative example.",
    },
    {
      src: `${GIFT_RFP_IMG}/ordering-mechanism-usd.webp`,
      name: "Let the client order without asking for a quote",
      alt: "Office managers ordering up to $500, an HR lead up to $2,000 and larger orders routed to finance, connected to a programme portal showing programme prices where a 120-unit order of $614.40 is routed to the HR lead, beside quarterly spend reporting by office",
      caption: "Set orderers, limits and pricing before volume arrives. Illustrative example.",
    },
    {
      src: `${GIFT_RFP_IMG}/nova-core-gifting-programme-usd.webp`,
      name: "One programme, priced by rules end to end",
      alt: "Nova Core programme rules with three volume bands, a per-colour print charge, a rush surcharge and a review trigger, feeding CPQ scenario repricing from $4.80 to $5.12 during evaluation and the same programme price in the client portal after award",
      caption: "How Nova Core supports gifting programmes. Illustrative example.",
    },
  ],
  toc: [
    { id: "qualify", label: "Qualify first" },
    { id: "components", label: "Build from components" },
    { id: "programme-pricing", label: "Price the programme" },
    { id: "respond-fast", label: "Respond fast" },
    { id: "award-to-order", label: "Award to first order" },
    { id: "ordering", label: "Set up ordering" },
    { id: "nova-core", label: "How Nova Core helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Price programmes by rules",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Win the RFP, then run the programme",
    text: "Rule-driven scenario repricing during evaluation and programme pricing in a client portal after award. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to streamline a corporate gifting RFP from quote to order",
    description: "Qualify, respond from components, price the programme, reprice fast, then hand over and set up ordering.",
    steps: [
      { id: "qualify", name: "Qualify before responding", text: "Check for an incumbent, a prior relationship, capability fit, volume and margin, and every mandatory compliance item.", image: 1 },
      { id: "components", name: "Respond from reusable components", text: "Draft from a current library of capability, process, compliance, case and pricing components, then tailor what the client scores.", image: 2 },
      { id: "programme-pricing", name: "Price the programme", text: "Use volume bands, show programme costs separately, add a rate card and a review trigger.", image: 3 },
      { id: "respond-fast", name: "Reprice scenarios the same day", text: "Treat revised quantities, products and colours as configuration changes, not new quotes.", image: 4 },
      { id: "award-to-order", name: "Run a kickoff before the first order", text: "Transfer commitments, pricing rules, client requirements and contacts to the programme team.", image: 5 },
      { id: "ordering", name: "Set up the ordering mechanism", text: "Define authorised orderers and limits and give them a portal with programme pricing applied.", image: 6 },
    ],
  },
  glossary: {
    name: "Gifting RFP terms",
    about: ["rfp", "programme-pricing"],
    mentions: ["bid-no-bid", "volume-band", "rate-card"],
    terms: [
      { id: "rfp", name: "Request for proposal (RFP)", description: "A formal competitive tender with requirements, a deadline and a scoring process." },
      { id: "bid-no-bid", name: "Bid/no-bid decision", description: "Deciding whether an RFP is worth the cost of responding before any response work starts." },
      { id: "programme-pricing", name: "Programme pricing", description: "Pricing for a run of orders over months or years rather than a single transaction." },
      { id: "volume-band", name: "Volume band", description: "A quantity range with its own unit price, so the price follows the volume that actually arrives." },
      { id: "rate-card", name: "Rate card", description: "Pre-agreed prices for foreseeable variations such as rush turnaround or extra decoration." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/cpq-configurator",
    description:
      "CPQ with rule-driven repricing for scenario changes, programme pricing stored as structured rules, and a self-service portal where authorised client contacts order at programme prices.",
  },
};

const DSR = "digital-sales-room-dsr";
const DSR_IMG = `/blog/${DSR}`;

const dsrGuide: BlogGuide = {
  seoTitle: "Digital Sales Room (DSR): What It Is and How It Works in B2B | Buyience",
  metaDescription:
    "What a digital sales room is, how it works in B2B distribution, the features that matter, how it differs from a shared folder or proposal tool, and how to roll one out.",
  dek: "A digital sales room is one shared space where seller and buyer review a quote, negotiate and agree. Here is how it works, which features matter in distribution, and how to roll one out.",
  updatedAt: "2026-12-22",
  articleSection: "Product information",
  tags: ["Digital sales room", "B2B negotiation", "Quoting"],
  keywords: [
    "digital sales room",
    "DSR",
    "what is a digital sales room",
    "digital deal room",
    "virtual deal room",
    "B2B quote negotiation",
    "buyer portal",
    "deal workspace",
    "sales room for distributors",
    "negotiation history",
  ],
  audience: "Distributor and wholesaler sales leaders, reps and owners",
  wordCount: 2400,
  timeRequired: "PT11M",
  images: [
    {
      src: `${DSR_IMG}/one-room-not-an-inbox-usd.webp`,
      name: "The deal lives in one room, not an inbox",
      alt: "Email threads, two PDF revisions, a phone call, a text and a spec sheet funnelling into one deal room where seller and buyer both see the current version: 600 M12 hex bolts at $3.90, freight absorbed and Net 45",
    },
    {
      src: `${DSR_IMG}/the-scattered-deal-usd.webp`,
      name: "Four ways an emailed deal goes wrong",
      alt: "An inbox thread for one quote linked to four failures: version confusion between rev 2 and rev 4, a freight concession lost on a call, a deal gone quiet for days, and a covering rep rebuilding the history from an inbox",
      caption: "The scattered deal. Illustrative example.",
    },
    {
      src: `${DSR_IMG}/every-revision-kept-usd.webp`,
      name: "Six months later, the answer still exists",
      alt: "Four kept revisions of a bolt price: $4.10 at 19.5% margin, a $3.70 buyer counter at 10.8% below the $3.88 floor routed for approval, $3.95 with freight absorbed, and $3.90 at 15.4% accepted with Net 45 terms",
      caption: "One negotiation history instead of correspondence about the deal. Illustrative example.",
    },
    {
      src: `${DSR_IMG}/how-a-deal-room-works-usd.webp`,
      name: "From a link to a recorded agreement",
      alt: "Six steps: the seller opens a room at customer pricing, the buyer opens a link with no login, both trade questions and counters, versions are kept, the seller sees engagement signals, and the agreement is recorded in the room",
      caption: "How a digital sales room works. Illustrative example.",
    },
    {
      src: `${DSR_IMG}/same-room-two-views-usd.webp`,
      name: "Same quote, two views",
      alt: "The buyer view of a three-line quote shows price, stock by warehouse and documents; the seller view of the same quote adds margin per line against a 15% floor and how often each line was viewed",
      caption: "Margin position stays on the seller's side. Illustrative example.",
    },
    {
      src: `${DSR_IMG}/bring-the-buying-group-in-usd.webp`,
      name: "Bring the whole buying group into one room",
      alt: "A purchasing manager, a maintenance lead and a finance contact connected to one deal room, with the spec sheet, certificate of conformance, drawing and lead time kept with the quote",
      caption: "Multi-stakeholder access. Illustrative example.",
    },
    {
      src: `${DSR_IMG}/deal-shapes-differ.webp`,
      name: "A different deal shape needs different features",
      alt: "SaaS sales shown as one large deal over three months, against B2B distribution shown as twelve small reorders in the same period, each with a small concession that leaks margin",
      caption: "Distribution needs line-level negotiation, speed and live stock. Illustrative example.",
    },
    {
      src: `${DSR_IMG}/what-a-dsr-is-not.webp`,
      name: "Lookalikes that stop short of a deal room",
      alt: "A capability grid comparing a shared folder, a proposal tool, a CRM and a digital sales room on live customer pricing, negotiation in place, versioned terms, engagement signals and both sides present; only the digital sales room has all five",
    },
    {
      src: `${DSR_IMG}/reserve-the-room.webp`,
      name: "Reserve the room for real negotiation",
      alt: "140 incoming requests split into 118 routine reorders sent to a self-service storefront and 22 negotiated deals sent to a digital sales room, beside a pre-launch checklist: margin floor set, live pricing and stock connected, link access with no account, seller-only fields decided",
      caption: "Implementation considerations. Illustrative example.",
    },
    {
      src: `${DSR_IMG}/nova-core-deal-room-usd.webp`,
      name: "Negotiate per line, with the floor in view",
      alt: "A Nova Core deal room where a $3.70 counter on a bolt line sits below the $3.88 margin floor and is routed for approval in 4 minutes, other lines show margin and warehouse stock, history shows each revision, and acceptance creates order SO-5512",
      caption: "The digital sales room in Buyience Nova Core. Illustrative example.",
    },
  ],
  toc: [
    { id: "what-is", label: "What is a DSR?" },
    { id: "synonyms", label: "Synonyms" },
    { id: "problem", label: "The problem it solves" },
    { id: "how-it-works", label: "How it works" },
    { id: "features", label: "Key features" },
    { id: "vs-saas", label: "Distribution vs SaaS" },
    { id: "what-it-is-not", label: "What it is not" },
    { id: "who-benefits", label: "Who benefits" },
    { id: "implementation", label: "Implementation" },
    { id: "faq", label: "FAQ" },
    { id: "buyience", label: "DSR in Nova Core" },
    { id: "related", label: "Related terms" },
  ],
  sideCta: {
    title: "Negotiate in one room",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Move your next negotiation out of the inbox",
    text: "Line-level negotiation with live pricing, live stock, margin floors and full history, converting straight to an order. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to roll out a digital sales room",
    description: "Prepare pricing and the margin floor, then use the room only for deals that involve real negotiation.",
    steps: [
      { id: "implementation", name: "Reserve the room for negotiated deals", text: "Keep routine reorders in self-service and open rooms only where back-and-forth is real.", image: 8 },
      { id: "implementation", name: "Make access effortless for the buyer", text: "Let the buyer open a link and understand the quote without creating an account." },
      { id: "implementation", name: "Connect real pricing and inventory", text: "Show the customer's live pricing and stock so the room is never authoritative and wrong." },
      { id: "implementation", name: "Decide what buyers see", text: "Keep margin position and other seller-only fields out of the buyer view.", image: 4 },
      { id: "implementation", name: "Set the margin floor before rollout", text: "Enforce a floor and route anything below it for approval from within the room.", image: 9 },
    ],
  },
  glossary: {
    name: "Digital sales room terms",
    about: ["digital-sales-room"],
    mentions: ["virtual-data-room", "margin-floor", "engagement-signals"],
    terms: [
      {
        id: "digital-sales-room",
        name: "Digital sales room (DSR)",
        description: "A secure shared workspace where a seller and buyer review a quote, negotiate and reach agreement in one place, with a record of everything that happened.",
      },
      {
        id: "virtual-data-room",
        name: "Virtual data room (VDR)",
        description: "A secure document repository used for due diligence in M&A and financing, not for active sales negotiation.",
      },
      {
        id: "margin-floor",
        name: "Margin floor",
        description: "The lowest margin a quote line may go to; prices below it need approval.",
      },
      {
        id: "engagement-signals",
        name: "Engagement signals",
        description: "What the buyer looked at in the room, for how long, and whether they returned or shared it.",
      },
    ],
  },
  product: {
    name: "Buyience Nova Core Digital Sales Room",
    url: "/digital-sales-room",
    description:
      "Deal room for distribution: line-level negotiation on multi-SKU quotes, customer pricing from tier and volume rules, margin floor visibility for the seller, live inventory, per-revision history and direct conversion to an order.",
  },
};

const HEADLESS = "headless-b2b-commerce-vs-traditional-platforms-whats-the-real-difference";
const HEADLESS_IMG = `/blog/${HEADLESS}`;

const headlessGuide: BlogGuide = {
  seoTitle: "Headless vs Traditional B2B Commerce: The Real Difference | Buyience",
  metaDescription:
    "Headless vs traditional B2B commerce explained: what the architecture means, what headless really costs to maintain, and when SMB distributors should choose each.",
  dek: "Headless separates the storefront from the backend; traditional ships them together. The real question is who builds and maintains the front end, and what that costs after launch.",
  updatedAt: "2026-12-22",
  articleSection: "Technology",
  tags: ["Headless commerce", "B2B platforms", "Architecture"],
  keywords: [
    "headless B2B commerce",
    "headless vs traditional commerce",
    "headless commerce cost",
    "monolithic commerce platform",
    "decoupled storefront",
    "composable commerce",
    "MACH architecture",
    "API-first commerce",
    "B2B storefront",
    "B2B platform choice",
  ],
  audience: "Distributor owners, ecommerce leads and IT managers choosing a B2B platform",
  wordCount: 1780,
  timeRequired: "PT10M",
  images: [
    {
      src: `${HEADLESS_IMG}/who-owns-the-storefront.webp`,
      name: "Same backend. The question is who builds the front.",
      alt: "Traditional commerce shows the storefront and backend as one vendor system the vendor maintains; headless shows a commerce backend whose APIs feed web, mobile app, field sales and partner portal front ends your team maintains, with the question of who maintains the storefront in two years between them",
    },
    {
      src: `${HEADLESS_IMG}/a-spectrum-not-two-camps.webp`,
      name: "A position on a spectrum, not one of two camps",
      alt: "Four architectures on a spectrum: traditional, decoupled front end with an integrated backend, headless, and composable or MACH with the backend split into services; the decoupled front end is marked as where a lot of mid-market B2B lands",
      caption: "More separation means more freedom and more to build and maintain.",
    },
    {
      src: `${HEADLESS_IMG}/one-backend-many-surfaces.webp`,
      name: "One backend, every surface you sell through",
      alt: "A commerce backend exposing catalogue, prices, orders and inventory APIs to a web storefront, mobile app, field sales tool, partner portal and procurement punchout, each on its own release version",
      caption: "What headless genuinely gives you: multi-surface delivery and independent releases. Illustrative example.",
    },
    {
      src: `${HEADLESS_IMG}/you-own-the-front-end.webp`,
      name: "The APIs are the tip. The storefront is yours.",
      alt: "An iceberg where the vendor's APIs are the tip and below the waterline sit category pages, search, faceted navigation, cart, checkout, accounts, SEO, structured data, accessibility, image optimisation, internationalisation, dependency patches, framework upgrades and performance regressions, beside a list of five vendors to call when checkout breaks",
      caption: "Everything a traditional platform ships built becomes your backlog.",
    },
    {
      src: `${HEADLESS_IMG}/cost-profiles-differ-in-shape-usd.webp`,
      name: "The build gets quoted. The upkeep usually doesn't.",
      alt: "Cumulative three-year cost in $ thousand: traditional reaches $44K, headless as quoted reaches $66K, and headless actual reaches $117K once front-end maintenance and a month-18 rebuild after the original developer leaves are included",
      caption: "Headless carries two ongoing costs, not one. Illustrative example.",
    },
    {
      src: `${HEADLESS_IMG}/who-should-choose-which.webp`,
      name: "Capacity and surfaces decide it, not fashion",
      alt: "A grid of front-end engineering capacity against the number of surfaces you deliver to, recommending traditional for little capacity and one storefront, lightly decoupled or API-first in the middle and headless for an in-house team with several surfaces; most SMB distributors sit at traditional",
      caption: "Where most SMB distributors sit: no front-end developer, one web storefront.",
    },
    {
      src: `${HEADLESS_IMG}/four-questions-not-architecture.webp`,
      name: "Four questions, none of them about architecture",
      alt: "A decision worksheet for an example distributor answering who maintains the storefront, what theming can't do, how many surfaces and the launch deadline, scoring 0 of 4 for headless and concluding start integrated and decouple later",
      caption: "Answer them for your own business before anyone draws a diagram. Illustrative example.",
    },
    {
      src: `${HEADLESS_IMG}/storefront-on-a-cracked-foundation.webp`,
      name: "A beautiful front on a spreadsheet foundation",
      alt: "A new headless storefront built on cracked foundations of pricing in a spreadsheet, quotes built by hand and stock checked by asking, beside bars showing pricing accuracy, quote speed, inventory visibility and negotiation weigh far more than storefront rendering",
      caption: "Deals turn on pricing, quote speed and stock. Illustrative weights.",
    },
    {
      src: `${HEADLESS_IMG}/start-integrated-decouple-later-usd.webp`,
      name: "Start with the storefront, keep the APIs open",
      alt: "Nova Core's API-first backend powering a ready B2B storefront on day one, with a dashed slot for a later mobile app, field sales tool or custom front end built against the same APIs",
      caption: "Start without front-end engineering; decouple later if the need is real.",
    },
  ],
  toc: [
    { id: "actual-difference", label: "The actual difference" },
    { id: "what-headless-gives", label: "What headless gives you" },
    { id: "what-it-costs", label: "What it costs" },
    { id: "where-costs-land", label: "Where the costs land" },
    { id: "who-chooses", label: "Who should choose which" },
    { id: "decide", label: "How to decide" },
    { id: "what-matters-more", label: "What matters more" },
    { id: "buyience", label: "Where Buyience sits" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Storefront included, APIs open",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Launch without a front-end team",
    text: "A ready B2B storefront on an API-first backend, so you can decouple later only if you need to. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to choose between headless and traditional B2B commerce",
    description: "Four questions that decide the architecture without an architecture debate.",
    steps: [
      { id: "decide", name: "Name who maintains the storefront in two years", text: "If you can't name a person or a retained agency with budget, headless is a risk without a mitigation.", image: 6 },
      { id: "decide", name: "List what your theming specifically can't do", text: "Concrete blocked requirements are a case for decoupling; general dissatisfaction with appearance is a redesign." },
      { id: "decide", name: "Count the surfaces you deliver to", text: "One web storefront is a weak case for headless; web, app, field tool and partner portal is a strong one.", image: 5 },
      { id: "decide", name: "Set a realistic launch deadline", text: "A deadline inside three months with a small team constrains the decision on its own." },
    ],
  },
  glossary: {
    name: "Commerce architecture terms",
    about: ["headless-commerce", "traditional-commerce"],
    mentions: ["decoupled-front-end", "composable-commerce", "api-first"],
    terms: [
      {
        id: "headless-commerce",
        name: "Headless commerce",
        description: "An architecture where the storefront is built separately and consumes the commerce backend through APIs.",
      },
      {
        id: "traditional-commerce",
        name: "Traditional (monolithic) commerce platform",
        description: "A platform that ships the storefront and the commerce backend together as one connected system from one vendor.",
      },
      {
        id: "decoupled-front-end",
        name: "Decoupled front end",
        description: "A custom storefront built against APIs while the backend components stay integrated.",
      },
      {
        id: "composable-commerce",
        name: "Composable commerce",
        description: "An approach that also splits the backend into independently replaceable services; MACH is one version of it.",
      },
      {
        id: "api-first",
        name: "API-first",
        description: "A platform whose commerce, pricing and order logic are all exposed through APIs, whether or not it ships a default storefront.",
      },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/nova-core",
    description:
      "API-first B2B commerce backend for commerce, pricing, quoting and orders that ships a usable B2B storefront, so distributors can start without front-end engineering and decouple later.",
  },
};

const S2Q = "spreadsheet-to-quote-why-manual-b2b-quoting-is-costing-you-deals";
const S2Q_IMG = `/blog/${S2Q}`;

const s2qGuide: BlogGuide = {
  seoTitle: "Spreadsheet-to-Quote: Why Manual B2B Quoting Is Costing You Deals | Buyience",
  metaDescription:
    "Manual B2B quoting loses deals the CRM blames on price. Where the time goes in a spreadsheet quote, how margin leaks alongside, what to fix first and how to measure it.",
  dek: "No CRM lists the spreadsheet as a loss reason. Here is where a manual quote loses time, how it leaks margin, why working faster doesn't fix it, and the five fixes in order of return.",
  updatedAt: "2026-12-22",
  articleSection: "Quoting",
  tags: ["B2B quoting", "Quote turnaround", "Margin"],
  keywords: [
    "manual B2B quoting",
    "spreadsheet quoting",
    "quote turnaround time",
    "B2B quote process",
    "quoting margin leakage",
    "discount drift",
    "quote approval bottleneck",
    "automated pricing rules",
    "quote automation",
    "distributor quoting",
  ],
  audience: "Distributor owners, sales leaders and pricing managers",
  wordCount: 1750,
  timeRequired: "PT10M",
  images: [
    {
      src: `${S2Q_IMG}/the-reason-field.webp`,
      name: "The spreadsheet is never in the reason field",
      alt: "A CRM list of four lost deals logged as lost to competitor, price and went quiet, each wired to what actually happened: a day-3 quote, a two-month-old cost sheet, an 18-hour approval wait and a stalled stock check",
    },
    {
      src: `${S2Q_IMG}/better-quote-too-late-usd.webp`,
      name: "The best price, two days too late",
      alt: "A 72-hour timeline for a 400-unit request: Supplier A quotes $18.40 at 4 hours, Supplier B $18.10 at 20 hours and wins when the buyer orders at 30 hours, and your $17.60 quote arrives at 62 hours; the CRM records lost to competitor",
      caption: "Better pricing that arrives late is not better pricing. Illustrative example.",
    },
    {
      src: `${S2Q_IMG}/two-reps-two-prices-usd.webp`,
      name: "Same customer, same part, two prices",
      alt: "Two reps pricing 600 M12 bolts for the same customer from a $4.46 list price: one misses the volume break and quotes $4.10, the other applies an expired contract rate and quotes $3.72, while the rule gives $3.90",
      caption: "Pricing by interpretation gives different answers. Illustrative example.",
    },
    {
      src: `${S2Q_IMG}/five-stages-mostly-waiting.webp`,
      name: "Four hours of work, a day of waiting",
      alt: "A Gantt chart of five quoting stages totalling 29.5 hours: the request waits 5 hours, pricing takes 2.5, the stock check 3, approval 18 and the document 1, with only 4 hours of actual work",
      caption: "Most of the time is waiting, not work. Illustrative example.",
    },
    {
      src: `${S2Q_IMG}/margin-leaks-usd.webp`,
      name: "A spreadsheet holds numbers. It enforces nothing.",
      alt: "A margin pipe leaking from 21.5% intended to 19.8% achieved through three holes: a stale cost sheet 8% below today's cost, a one-off 5% discount that becomes expected, and a quote at 14.8% hiding a line at −2.1%",
      caption: "Three leaks that pass through unchecked. Illustrative example.",
    },
    {
      src: `${S2Q_IMG}/work-faster-backfires.webp`,
      name: "Pushing harder shrinks the work, not the wait",
      alt: "Quote time falls only from 29.5 to 28.3 hours when work is done 30% faster because 25.5 hours of waiting is unchanged, while errors rise from 2 to 5 per 100 quotes",
      caption: "Speed pressure on a manual process adds errors. Illustrative example.",
    },
    {
      src: `${S2Q_IMG}/fix-in-order.webp`,
      name: "Five fixes, in order of return",
      alt: "Five fixes in order: pricing rules, a margin floor before sending, real-time inventory, approval thresholds and document generation, cutting request-to-quote time from 29.5 to 5.1 hours",
      caption: "Remove the structural waits. Illustrative example.",
    },
    {
      src: `${S2Q_IMG}/measure-three-numbers.webp`,
      name: "Three numbers from records you already have",
      alt: "Three measurements: a turnaround histogram with a 20-hour median and 41% over a day, revisions per quote averaging 2.1, and 21.5% intended against 19.8% achieved margin, a 1.7-point drift",
      caption: "Measure before you fix. Illustrative example.",
    },
    {
      src: `${S2Q_IMG}/connected-quoting-usd.webp`,
      name: "Pricing, stock, margin and approval on one quote",
      alt: "A Nova Core quote built in 6 minutes where each line shows its pricing rule, warehouse stock and margin, a line below the 15% floor is routed and approved in 4 minutes, and the PDF is generated from the data",
      caption: "Every check on one quote. Illustrative example.",
    },
  ],
  toc: [
    { id: "lose-without-knowing", label: "The deal you lose unknowingly" },
    { id: "five-stages", label: "Five stages where it leaks" },
    { id: "margin-leak", label: "The margin leak" },
    { id: "work-faster", label: "Why working faster fails" },
    { id: "fix-first", label: "What to fix first" },
    { id: "measure", label: "Measure what it costs" },
    { id: "buyience", label: "Where Buyience fits" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Quotes that price themselves",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Stop losing deals to the spreadsheet",
    text: "Line-level pricing rules, live inventory, margin floors and approval routing on every quote. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to fix manual B2B quoting",
    description: "Measure the problem, then remove the structural delays in order of return.",
    steps: [
      { id: "measure", name: "Measure turnaround, revisions and margin drift", text: "Clock from request received, count revisions per quote and compare achieved line margin with intended margin.", image: 7 },
      { id: "fix-first", name: "Make pricing resolve itself", text: "Encode tier, volume and contract pricing as rules the system applies.", image: 6 },
      { id: "fix-first", name: "Enforce a margin floor before sending", text: "Check every line against the floor and route anything below it for approval." },
      { id: "fix-first", name: "Give reps real-time inventory", text: "Show available-to-promise stock by warehouse inside the quote." },
      { id: "fix-first", name: "Set approval thresholds", text: "Let standard pricing go out without approval and route only genuine exceptions automatically." },
      { id: "fix-first", name: "Generate the document from the data", text: "Produce the quote document instantly from structured pricing, quantities and terms." },
    ],
  },
  glossary: {
    name: "Quoting terms",
    about: ["quote-turnaround-time"],
    mentions: ["discount-drift", "available-to-promise", "margin-floor"],
    terms: [
      {
        id: "quote-turnaround-time",
        name: "Quote turnaround time",
        description: "The time from a quote request being received to the quote being delivered to the buyer.",
      },
      {
        id: "discount-drift",
        name: "Discount drift",
        description: "When a one-off discount becomes a customer's expected price because later quotes match it.",
      },
      {
        id: "available-to-promise",
        name: "Available-to-promise",
        description: "Stock that can be committed to a new order after existing commitments are taken out.",
      },
      {
        id: "margin-floor",
        name: "Margin floor",
        description: "The lowest margin a quote line may go to; prices below it are blocked or need approval.",
      },
    ],
  },
  product: {
    name: "Buyience Nova Core AI Quote Engine",
    url: "/ai-quote-engine",
    description:
      "Resolves tier, volume and contract pricing at line level, pulls real-time inventory across warehouses, enforces margin floors before sending and generates the quote document from the data.",
  },
};

const LEGACY = "when-to-replace-your-legacy-b2b-ecommerce-platform";
const LEGACY_IMG = `/blog/${LEGACY}`;

const legacyGuide: BlogGuide = {
  seoTitle: "When to Replace Your Legacy B2B Ecommerce Platform | Buyience",
  metaDescription:
    "Six signals that justify replacing a legacy B2B ecommerce platform, three triggers that usually don't, and how to price staying, moving and a partial move.",
  dek: "Old or frustrating isn't the test. Replace a B2B platform when it blocks revenue or costs more to work around than to replace. Six signals that justify it, three that don't, and how to compare staying, moving and moving one layer.",
  updatedAt: "2026-12-22",
  articleSection: "B2B Platforms",
  tags: ["Replatforming", "B2B ecommerce", "Platform evaluation"],
  keywords: [
    "replace legacy B2B ecommerce platform",
    "B2B replatforming",
    "when to replatform",
    "legacy platform signals",
    "B2B platform evaluation",
    "integration cost",
    "cost of staying vs replacing",
    "partial replatform",
    "pricing and quoting layer",
    "B2B buyer expectations",
  ],
  audience: "Distributor and manufacturer owners, ecommerce and IT leads",
  wordCount: 1750,
  timeRequired: "PT11M",
  images: [
    {
      src: `${LEGACY_IMG}/stay-or-replace-seesaw.webp`,
      name: "Not old. Is it in the way?",
      alt: "A seesaw tipped down by the yearly cost of working around a platform, stacked as lost revenue, workaround dev time, manual labour, integration upkeep and errors, against the one-off cost of replacing it: implementation, data migration and training",
    },
    {
      src: `${LEGACY_IMG}/decisions-made-elsewhere-usd.webp`,
      name: "The platform only records the outcome",
      alt: "A quote-to-cash map where request, price, quote, approval and invoice happen in email, spreadsheets, documents and the ERP, with only the order inside the platform, beside a rate spreadsheet with a stale tier rate, a hand-typed contract price and an untraceable discount",
      caption: "Signals 1 and 2: workarounds running the process and pricing outside the system. Illustrative example.",
    },
    {
      src: `${LEGACY_IMG}/old-vs-unsupportable.webp`,
      name: "Age isn't the problem. Support is.",
      alt: "A ten-year-old platform passing four support checks beside a three-year-old platform failing them: end of life announced, one developer who knows it, security patches stopped and the ERP connector dropped",
      caption: "Signal 3: unsupportable, not just old. Illustrative example.",
    },
    {
      src: `${LEGACY_IMG}/integration-cost-crossover-usd.webp`,
      name: "The year the upkeep costs more than moving",
      alt: "Stacked bars of yearly integration upkeep rising from $3.2K to $9.4K over five years, crossing a $7.0K line for a modern platform with migration included in year four",
      caption: "Signal 4: integration cost passing platform cost. Illustrative example.",
    },
    {
      src: `${LEGACY_IMG}/buyer-requests-pattern.webp`,
      name: "Not one request. A pattern.",
      alt: "A year of account requests for self-service ordering, visible account pricing, real-time stock, order history and reorder lists that the platform can only meet with custom builds while competitors offer them, and three accounts lost for capability reasons",
      caption: "Signal 5: buyer expectations you structurally can't meet. Illustrative example.",
    },
    {
      src: `${LEGACY_IMG}/vendor-roadmap-diverged.webp`,
      name: "Their roadmap no longer includes you",
      alt: "A road forking as the vendor heads upmarket with five quarters of releases that do nothing for a mid-market distributor, while customer price lists, quote requests and bulk upload sit in maintenance mode",
      caption: "Signal 6: the vendor's direction diverging from yours. Illustrative example.",
    },
    {
      src: `${LEGACY_IMG}/three-false-alarms.webp`,
      name: "Three alarms that rarely justify a replatform",
      alt: "Three alarm cards stamped usually not: a dated look that a redesign fixes for a fraction of the cost, one person out of eight who hates the platform, and a competitor's replatform under different constraints",
    },
    {
      src: `${LEGACY_IMG}/stay-vs-move-cost-usd.webp`,
      name: "Price staying, moving, and moving part",
      alt: "Stacked cost bars: staying at $55K a year including $20K estimated lost revenue, a full replatform at $58K in year one including $12K contingency, and a partial move of the pricing and quoting layer at $21K",
      caption: "Annualise staying, add contingency to moving, and price the partial option. Illustrative example.",
    },
    {
      src: `${LEGACY_IMG}/replace-one-layer-usd.webp`,
      name: "Replacement isn't all or nothing",
      alt: "An existing storefront and ERP kept in place with a new pricing and quoting layer between them over an API, above three paths compared by cost, risk and time: keep the platform, replace pricing and quoting, or a full replatform",
      caption: "Replace the layer that's the constraint. Illustrative example.",
    },
    {
      src: `${LEGACY_IMG}/before-you-commit.webp`,
      name: "Five questions before you sign",
      alt: "A vendor evaluation scorecard for three shortlisted platforms across five questions: pricing model, data migration, realistic timeline, integration detail and a smaller first step, each with an action to take",
      caption: "Test with your own pricing and data. Illustrative example.",
    },
  ],
  toc: [
    { id: "six-signals", label: "Six signals that justify it" },
    { id: "wrong-triggers", label: "Three triggers that usually don't" },
    { id: "decide", label: "How to decide" },
    { id: "before-committing", label: "Check before committing" },
    { id: "buyience", label: "Where Buyience fits" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Fix quoting without a full replatform",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Replace the layer that's holding you back",
    text: "Tier, volume and contract pricing per line, quoting with margin floors and live negotiation, beside the storefront you already run. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to decide whether to replace a legacy B2B platform",
    description: "Five steps from the signals to a costed decision.",
    steps: [
      { id: "six-signals", name: "Check the six signals", text: "Map quote-to-cash, then check pricing, supportability, integration cost, buyer requests and the vendor roadmap.", image: 1 },
      { id: "wrong-triggers", name: "Set aside the weak triggers", text: "A dated look, one person's dislike or a competitor's replatform isn't a business case on its own." },
      { id: "decide", name: "Price staying, moving and a partial move", text: "Annualise the cost of staying, add contingency to the move, and cost replacing only the layer that's the constraint.", image: 7 },
      { id: "decide", name: "Time it for a seasonal trough", text: "Plan any migration for your quietest period, never approaching a peak." },
      { id: "before-committing", name: "Test vendors with your own data", text: "Run your real pricing, get the data migration map, call references, confirm sync fields and ask for a smaller first step.", image: 9 },
    ],
  },
  glossary: {
    name: "Replatforming terms",
    about: ["replatforming"],
    mentions: ["system-of-record", "end-of-life", "decoupled-front-end"],
    terms: [
      {
        id: "replatforming",
        name: "Replatforming",
        description: "Moving an ecommerce operation from one platform to another, including data, integrations and processes.",
      },
      {
        id: "system-of-record",
        name: "System of record",
        description: "The system that stores the official record of a transaction, even if the decisions were made elsewhere.",
      },
      {
        id: "end-of-life",
        name: "End of life",
        description: "The date after which a vendor stops supporting, patching or updating a product version.",
      },
      {
        id: "decoupled-front-end",
        name: "Decoupled front end",
        description: "A storefront built separately from the commerce back end, so it can be redesigned without replacing the platform.",
      },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/nova-core",
    description:
      "Tier, volume and contract pricing resolved per line, quoting with margin floors and live negotiation, with an API-first architecture that can sit alongside an existing storefront.",
  },
};

const CPQ = "cpq-for-manufacturers-ending-the-sku-explosion-spreadsheet-marathon";
const CPQ_IMG = `/blog/${CPQ}`;

const cpqGuide: BlogGuide = {
  seoTitle: "CPQ for Manufacturers: Ending the SKU Explosion Spreadsheet Marathon | Buyience",
  metaDescription:
    "SKU explosion is arithmetic, not catalogue hygiene. How CPQ replaces thousands of variant rows with option groups, constraint rules and pricing rules, and what to model first.",
  dek: "Five option groups make 960 variants, many of which can't be built. CPQ stores the rules instead of the rows, so a valid, priced configuration is generated on demand. Here is how it works and where to start.",
  updatedAt: "2026-12-22",
  articleSection: "CPQ & Configuration",
  tags: ["CPQ", "Manufacturing", "Product configuration"],
  keywords: [
    "CPQ for manufacturers",
    "SKU explosion",
    "configure price quote",
    "product configurator",
    "constraint rules",
    "option groups",
    "configure-to-order",
    "pricing rules",
    "variant management",
    "manufacturing quoting",
  ],
  audience: "Manufacturers' sales, product and engineering leads",
  wordCount: 1900,
  timeRequired: "PT10M",
  images: [
    {
      src: `${CPQ_IMG}/rules-not-rows-usd.webp`,
      name: "Store the rules, not 960 rows",
      alt: "A spreadsheet of pump variant SKUs at row 10 of 960 with one row flagged as possibly unbuildable, beside a CPQ model of five option groups, three constraint rules and a pricing rule that produces one valid configuration priced at $802",
    },
    {
      src: `${CPQ_IMG}/variants-multiply.webp`,
      name: "Options multiply. They don't add up.",
      alt: "Pump option groups of 4 bodies, 3 impellers, 5 motors, 2 seals and 8 ports multiplied into 960 variants, with bars comparing 22 if options added up, 960 as they multiply and 3,840 after one more group of four",
      caption: "Variant count is the product of the option counts. Illustrative example.",
    },
    {
      src: `${CPQ_IMG}/most-combinations-invalid.webp`,
      name: "Many of the 960 can't be built",
      alt: "Three compatibility grids for motor and seal, body and port, and impeller and port with invalid cells crossed out; three constraints leave 656 of 960 variants buildable and rule out 304",
      caption: "Three constraints alone remove a third of the list. Illustrative example.",
    },
    {
      src: `${CPQ_IMG}/spreadsheet-marathon-usd.webp`,
      name: "Twenty minutes, one quote, five risks",
      alt: "A rep builds a pump quote by hand in a spreadsheet over 20 minutes, with two older copies showing different stainless premiums and a missed $18.00 combination surcharge; beside it five risks: slow quoting, pricing drift, invalid builds reaching the factory, knowledge in one person and guessed lead times",
      caption: "Every configured quote built by hand. Illustrative example.",
    },
    {
      src: `${CPQ_IMG}/what-cpq-stores-usd.webp`,
      name: "Rules in, a valid quote out",
      alt: "Option groups, constraint rules and pricing rules wired into a configurator where seal A is locked above 5.5 kW and the configuration prices at $802 from base, options and a combination rule",
      caption: "The configurator enforces the constraints at the point of selection. Illustrative example.",
    },
    {
      src: `${CPQ_IMG}/maintain-rules-not-rows.webp`,
      name: "1,024 rows to maintain, or 17 things",
      alt: "A block of 1,024 rows growing to 4,096 after a sixth option group, beside 17 rule tiles of five option groups and twelve constraints that grow to 18",
      caption: "Adding an option group adds one rule instead of multiplying the list.",
    },
    {
      src: `${CPQ_IMG}/manufacturers-vs-distributors-usd.webp`,
      name: "The quote is also a build instruction",
      alt: "A distributor lane where a fixed product passes through customer tier, volume break and contract rate to a price, above a manufacturer lane where a specification becomes a quote that is both a commercial offer and a manufacturing instruction",
      caption: "For a manufacturer, a wrong configuration is an operational problem. Illustrative example.",
    },
    {
      src: `${CPQ_IMG}/model-one-family-first-usd.webp`,
      name: "Prove it on one family, then expand",
      alt: "Six rising steps: one product family, constraints first, pricing as rules, checking 20 real quotes where 16 match, 3 show model bugs and 1 was priced inconsistently, lead time in the model, then expanding family by family",
      caption: "Validate against real quotes before expanding. Illustrative example.",
    },
    {
      src: `${CPQ_IMG}/constraints-out-of-heads-usd.webp`,
      name: "The hard part is getting rules out of heads",
      alt: "A senior engineer's unwritten rules of thumb pass through sessions, prototypes and corrections into a written constraint model of explicit IF-THEN rules",
      caption: "A documented constraint model is an asset in its own right. Illustrative example.",
    },
  ],
  toc: [
    { id: "why-explosion", label: "Why SKU explosion resists tidying" },
    { id: "cost", label: "The cost of the spreadsheet" },
    { id: "what-cpq-does", label: "What CPQ does differently" },
    { id: "manufacturers", label: "Why manufacturers need it more" },
    { id: "model-first", label: "What to model first" },
    { id: "underestimate", label: "The part people underestimate" },
    { id: "buyience", label: "How Nova Core does it" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Quote configured products in minutes",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Store the rules, not the rows",
    text: "Option groups, constraint rules and pricing rules that generate a valid, priced configuration and carry it to the order. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to start a CPQ model for a manufactured product line",
    description: "Six steps from one product family to the full catalogue.",
    steps: [
      { id: "model-first", name: "Start with one product family", text: "Pick the most frequently quoted family, not the most complex one." },
      { id: "underestimate", name: "Capture the constraints before the pricing", text: "Sit with whoever knows which combinations are valid and write the rules down.", image: 8 },
      { id: "model-first", name: "Model pricing as rules", text: "Base price plus option modifiers, with any combination surcharge written as its own rule." },
      { id: "model-first", name: "Validate against historical quotes", text: "Rebuild twenty real quotes from the last quarter in the configurator and investigate every difference.", image: 7 },
      { id: "model-first", name: "Add lead time to the model", text: "If configuration affects manufacturing time, quote dates from the configuration rather than an estimate." },
      { id: "model-first", name: "Expand one family at a time", text: "Each new family goes faster because the modelling patterns are established." },
    ],
  },
  glossary: {
    name: "CPQ terms",
    about: ["cpq", "sku-explosion"],
    mentions: ["option-group", "constraint-rule", "configure-to-order"],
    terms: [
      {
        id: "cpq",
        name: "CPQ (configure, price, quote)",
        description: "Software that builds a valid product configuration from rules, prices it and produces the quote.",
      },
      {
        id: "sku-explosion",
        name: "SKU explosion",
        description: "The multiplying number of variants when a configurable product has several option groups.",
      },
      {
        id: "option-group",
        name: "Option group",
        description: "One dimension of choice in a configurable product, such as body material or motor rating, with its available options.",
      },
      {
        id: "constraint-rule",
        name: "Constraint rule",
        description: "A rule that says which option combinations are valid, such as a motor rating that requires a particular seal.",
      },
      {
        id: "configure-to-order",
        name: "Configure-to-order",
        description: "Making a product to a customer's chosen configuration from a defined set of options.",
      },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/cpq-configurator",
    description:
      "A CPQ configurator that stores products as option groups with constraint and pricing rules, blocks invalid combinations, and carries the accepted configuration through to the order without re-entry.",
  },
};

const MARGIN = "margin-guardrails-how-real-time-margin-protection-works-in-b2b-quoting";
const MARGIN_IMG = `/blog/${MARGIN}`;

const marginGuide: BlogGuide = {
  seoTitle: "Margin Guardrails: How Real-Time Margin Protection Works in B2B Quoting | Buyience",
  metaDescription:
    "A margin floor only protects you if the cost basis is right, it checks every line and a breach routes for approval. How real-time margin protection works in B2B quoting.",
  dek: "A margin policy tells you what you lost a month later. A margin floor stops it while the price can still change. Here is what makes a floor protect anything: the cost basis, line-level checks, approval routing and the audit trail.",
  updatedAt: "2026-12-22",
  articleSection: "Pricing & Margin",
  tags: ["Margin floor", "B2B quoting", "Pricing"],
  keywords: [
    "margin guardrails",
    "margin floor",
    "real-time margin protection",
    "B2B quoting",
    "minimum margin",
    "cost basis",
    "landed cost",
    "replacement cost",
    "line-level margin",
    "discount approval",
    "price audit trail",
  ],
  audience: "Distributor owners, pricing managers and sales leaders",
  wordCount: 2000,
  timeRequired: "PT11M",
  images: [
    {
      src: `${MARGIN_IMG}/before-the-quote-is-sent-usd.webp`,
      name: "A policy tells you what you lost. A floor stops it.",
      alt: "Two timelines: under a margin policy a $45.50 price is sent, won and invoiced before a month-end review finds a 12.1% margin against a 15% policy; under a margin floor the same price is stopped at the price step and routed for approval",
    },
    {
      src: `${MARGIN_IMG}/three-parts-of-a-floor-usd.webp`,
      name: "Three decisions inside one floor",
      alt: "A price ruler with a $40.00 cost basis, a $47.06 floor price at a 15% minimum margin and a rep's $45.50 proposal below it, over three cards: cost basis, threshold and behaviour at breach",
      caption: "Cost basis, threshold and what happens at breach. Illustrative example.",
    },
    {
      src: `${MARGIN_IMG}/four-costs-four-floors-usd.webp`,
      name: "Same item, four costs, four floors",
      alt: "A year of rising cost for one item: replacement cost climbs to $44.00, weighted average lags at $41.20, last purchase dips to $38.50 on one cheap lot and standard cost stays at $36.00; a $48.00 quote passes a 15% floor on two of them and fails on the other two",
      caption: "In a rising-cost category, the wrong cost basis approves losing quotes. Illustrative example.",
    },
    {
      src: `${MARGIN_IMG}/landed-and-current-usd.webp`,
      name: "Landed and current cost",
      alt: "A $44.00 unit cost gives a $51.76 floor, while the $51.00 landed cost with freight, duty and handling gives $60.00, $8.24 higher; beside it a quote shows above floor on a cost last updated 157 days ago, but 3.8% margin on today's landed cost",
      caption: "Leave out freight or let the cost go stale and the floor is too low. Illustrative example.",
    },
    {
      src: `${MARGIN_IMG}/check-every-line-usd.webp`,
      name: "Check every line",
      alt: "A four-line quote with a 15.2% blended margin that clears a 15% floor, while the stainless anchor line sells at −6.3%, a $6,000 loss; a line-level check flags line 2",
      caption: "A healthy total can hide a loss-making line. Illustrative example.",
    },
    {
      src: `${MARGIN_IMG}/warn-block-or-route-usd.webp`,
      name: "Warn, block or route for approval",
      alt: "Three responses to a below-floor line: a soft warning dismissed 41 times a month, a hard block that pushes the quote into email with no record, and a routed approval a sales manager approves in 4 minutes with the reason recorded",
      caption: "Routed approval keeps the exception and the record. Illustrative example.",
    },
    {
      src: `${MARGIN_IMG}/every-change-leaves-a-trail-usd.webp`,
      name: "Every price change leaves a trail",
      alt: "A price-change history with time, rep, line, price, floor check and reason, beside overrides by category over 30 days where stainless anchors have 9 and every other category 2 or fewer",
      caption: "A pattern of overrides is information about the floor. Illustrative example.",
    },
    {
      src: `${MARGIN_IMG}/start-with-one-category-usd.webp`,
      name: "Start with one category",
      alt: "Five steps: pick the highest-volume category, establish a $51.00 landed cost, set an 18% floor below most achieved margins, run observe mode as weekly would-have-breached quotes fall from 38 to 7, then turn on approvals and expand",
      caption: "Calibrate in observe mode before anything is blocked. Illustrative example.",
    },
  ],
  toc: [
    { id: "what-is", label: "What a margin floor is" },
    { id: "cost-basis", label: "The cost basis" },
    { id: "line-level", label: "Line level, not quote level" },
    { id: "breach", label: "At the moment of breach" },
    { id: "audit", label: "The audit trail" },
    { id: "decisions", label: "Decisions to make" },
    { id: "first-floor", label: "Your first floor" },
    { id: "buyience", label: "How Nova Core does it" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Floors on every line, before it's sent",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Protect margin while the price can still change",
    text: "Line-level margin floors, approval routing and a price-change history on every plan. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to set your first margin floor",
    description: "Four steps to a calibrated floor on one category before expanding.",
    steps: [
      { id: "first-floor", name: "Pick your highest-volume category", text: "Start with the category where getting the floor right changes the most money, not the most complex one." },
      { id: "cost-basis", name: "Establish true landed cost", text: "Include freight, duty and handling, decide which cost basis you use and how often it refreshes.", image: 3 },
      { id: "first-floor", name: "Set the floor from history", text: "Base the floor on margins you have actually achieved on that category over the last year, not an aspirational target." },
      { id: "first-floor", name: "Observe, then route approvals", text: "Log which quotes would have breached without blocking anything, then turn on approval routing and expand category by category.", image: 7 },
    ],
  },
  glossary: {
    name: "Margin guardrail terms",
    about: ["margin-floor", "line-level-enforcement"],
    mentions: ["landed-cost", "replacement-cost", "weighted-average-cost"],
    terms: [
      {
        id: "margin-floor",
        name: "Margin floor",
        description: "The lowest margin a quote line may go to; prices below it are blocked or need approval.",
      },
      {
        id: "line-level-enforcement",
        name: "Line-level enforcement",
        description: "Checking the margin floor on every quote line rather than on the blended margin of the whole quote.",
      },
      {
        id: "landed-cost",
        name: "Landed cost",
        description: "The full cost of a product delivered to your warehouse, including purchase price, freight and duties.",
      },
      {
        id: "replacement-cost",
        name: "Replacement cost",
        description: "What it would cost to buy the item again today, from current supplier pricing.",
      },
      {
        id: "weighted-average-cost",
        name: "Weighted average cost",
        description: "The average cost of stock on hand, blended across purchases; it lags behind rising costs.",
      },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/nova-core",
    description:
      "Line-level margin floors, below-floor approval routing and a margin-floor audit log on every plan, with approvals also available inside the Digital Sales Room.",
  },
};

const WINPROB = "win-probability-scoring-in-b2b-quoting";
const WINPROB_IMG = `/blog/${WINPROB}`;

const winProbabilityGuide: BlogGuide = {
  seoTitle: "Win-Probability Scoring in B2B Quoting: What 73% Means | Buyience",
  metaDescription:
    "Win-probability scores look precise and often aren't. What drives the number, why a single percentage misleads on thin data, and how reps should use it.",
  dek: "A quoting system that shows 73% is making a strong claim. Here is what drives the number, why a single percentage misleads when history is thin, what to show instead, and what to ask a vendor.",
  updatedAt: "2026-12-22",
  articleSection: "AI Quoting",
  tags: ["Win probability", "AI quoting", "Sales forecasting"],
  keywords: [
    "win probability scoring",
    "B2B win probability",
    "quote win rate",
    "AI quote scoring",
    "deal scoring",
    "calibration",
    "false precision",
    "cold start",
    "margin floor",
    "AI quote engine",
  ],
  audience: "B2B sales leaders, reps and buyers evaluating AI quoting software",
  wordCount: 1850,
  timeRequired: "PT10M",
  images: [
    {
      src: `${WINPROB_IMG}/a-number-in-a-lab-coat-usd.webp`,
      name: "73% is a strong claim",
      alt: "A quote showing an AI-predicted 73% win probability, with a magnifier revealing it rests on only 18 comparable past deals, 11 won and 7 lost",
    },
    {
      src: `${WINPROB_IMG}/what-drives-the-score.webp`,
      name: "What drives a win-probability score",
      alt: "A quote compared with past quotes through seven signals: discount against the customer's norm, position against the floor, order size, recency, revision count, response latency and category pattern",
      caption: "Most of it is retrieval and comparison with your own history.",
    },
    {
      src: `${WINPROB_IMG}/71-vs-76-is-noise.webp`,
      name: "71% and 76% at twenty deals",
      alt: "Interval bars: at 20 comparable deals the ranges around 71% and 76% overlap almost entirely; at 2,000 deals they separate; plus four problems with a single percentage",
      caption: "Illustrative 95% intervals. With thin history, the difference between two scores is noise.",
    },
    {
      src: `${WINPROB_IMG}/three-honest-outputs.webp`,
      name: "Three honest outputs",
      alt: "Rich history shows a range and likely to close; thin history shows direction and similar quotes that went both ways; a cold start shows the inputs with no score",
      caption: "A range, a direction or the inputs, depending on how much comparable history exists.",
    },
    {
      src: `${WINPROB_IMG}/compare-two-versions.webp`,
      name: "Compare two versions of the quote",
      alt: "Version A at 6% discount and 24% margin versus Version B at 9% discount, slightly higher odds and 21% margin below the 22% floor, with a seesaw between odds and margin and a rep override reason captured",
      caption: "Relative movement between two versions is more trustworthy than either number alone.",
    },
    {
      src: `${WINPROB_IMG}/questions-for-the-vendor.webp`,
      name: "Questions for a vendor",
      alt: "An evaluation clipboard of five questions about a win-probability feature, with substantive answers beside confident ones, and calibration marked as the one to press on",
      caption: "A precise accuracy figure with no sample, segment or timeframe is marketing.",
    },
    {
      src: `${WINPROB_IMG}/odds-and-margin-together-usd.webp`,
      name: "Odds and margin on a counter-offer",
      alt: "A Buyience counter-offer screen with the buyer's counter, a suggested price and the margin floor, three options with win probability and margin, one blocked below the floor, and the reasoning behind the score",
      caption: "The score never overrides the floor, and the reasoning is visible.",
    },
  ],
  toc: [
    { id: "drivers", label: "What drives the score" },
    { id: "single-number", label: "Why one percentage misleads" },
    { id: "tiers", label: "Tiers, direction and reasoning" },
    { id: "use", label: "How a rep should use it" },
    { id: "vendor", label: "What to ask a vendor" },
    { id: "buyience", label: "How Buyience approaches it" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "See odds and margin together",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Win probability you can question",
    text: "See the score, the suggested price and the resulting margin side by side, with the floor always enforced. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Win-probability scoring terms",
    about: ["win-probability", "calibration"],
    mentions: ["false-precision", "cold-start", "margin-floor"],
    terms: [
      {
        id: "win-probability",
        name: "Win probability",
        description: "An estimate of how likely a quote is to convert, based on how it compares with past quotes.",
      },
      {
        id: "calibration",
        name: "Calibration",
        description: "A model is calibrated if, across all quotes it scored at 70%, roughly 70% actually closed.",
      },
      {
        id: "false-precision",
        name: "False precision",
        description: "Showing a number with more exactness than the data behind it supports, such as 73% from twenty deals.",
      },
      {
        id: "cold-start",
        name: "Cold start",
        description: "A new customer or category with no comparable history, where a score cannot be supported.",
      },
      {
        id: "margin-floor",
        name: "Margin floor",
        description: "The lowest margin a quote may go to; prices below it are blocked or need approval.",
      },
    ],
  },
  product: {
    name: "Buyience AI Quote Engine",
    url: "/ai-quote-engine",
    description:
      "Shows win probability beside a suggested price, negotiation options and the resulting margin on a counter-offer, built on your own quote history with visible reasoning and an enforced margin floor.",
  },
};

const NEGOTIATION = "how-to-run-a-b2b-price-negotiation";
const NEGOTIATION_IMG = `/blog/${NEGOTIATION}`;

const negotiationGuide: BlogGuide = {
  seoTitle: "How to Run a B2B Price Negotiation: A Distributor's Playbook | Buyience",
  metaDescription:
    "A distributor's playbook for B2B price negotiation: prepare your floor, opening and walk-away, trade non-price terms, concede with discipline and record the outcome.",
  dek: "Your buyer negotiates for a living and your rep fits it in between orders. Here is how to close that gap: three numbers before the call, what to trade instead of price, how to concede, and what to record afterwards.",
  updatedAt: "2026-12-22",
  articleSection: "Pricing & Margin",
  tags: ["Price negotiation", "B2B sales", "Margin protection"],
  keywords: [
    "B2B price negotiation",
    "price negotiation for distributors",
    "how to negotiate price B2B",
    "concession strategy",
    "margin floor",
    "walk-away price",
    "procurement negotiation",
    "competitor is cheaper",
    "payment terms negotiation",
    "volume commitment",
  ],
  audience: "Distributor sales reps, sales managers and owners who negotiate price with procurement teams",
  wordCount: 1750,
  timeRequired: "PT10M",
  images: [
    {
      src: `${NEGOTIATION_IMG}/two-sides-of-the-table-usd.webp`,
      name: "A trained buyer across from a part-time negotiator",
      alt: "A prepared procurement manager with a playbook, savings scorecard and notes of past prices faces a rep fitting a price call between other tasks, knowing only the list price, not the floor or history",
    },
    {
      src: `${NEGOTIATION_IMG}/three-numbers-usd.webp`,
      name: "Three numbers before the conversation",
      alt: "A price ruler with an opening of $4.80, room to concede, a floor of $4.24 from landed cost and a walk-away of $4.12, beside the account's 12-month price history",
      caption: "Know the floor before the call, not after. Illustrative numbers.",
    },
    {
      src: `${NEGOTIATION_IMG}/trade-something-other-than-price.webp`,
      name: "Price is one lever of eight",
      alt: "A mixing desk with the price fader locked and seven other levers: payment terms, volume commitment, order consolidation, lead time, delivery schedule, product mix and packaging",
      caption: "Most of these cost you less than margin does. Every concession should buy something back.",
    },
    {
      src: `${NEGOTIATION_IMG}/concession-discipline.webp`,
      name: "Concessions that shrink read as a limit",
      alt: "Concessions of 4%, 3%, 3% and 2.5% read as an endless ladder; 4%, 1.5% and 0.5% read as approaching the floor; a conditional reply keeps the trade visible",
      caption: "Decreasing increments, never two in a row, and a condition on every move.",
    },
    {
      src: `${NEGOTIATION_IMG}/competitor-is-cheaper.webp`,
      name: "Handling “your competitor is cheaper”",
      alt: "A decision flow: check the rival quote for the same specification, quantity, lead time, terms and freight; if not comparable it resolves without a price move; if comparable, match conditionally above the floor or let it go below it",
      caption: "Comparability first, then the floor. Prefer a conditional match to an outright one.",
    },
    {
      src: `${NEGOTIATION_IMG}/rounds-three-and-four-usd.webp`,
      name: "Rounds three and four",
      alt: "Price falls from $4.80 to $4.24 over four rounds as pressure on the rep rises; in round four the buyer asks $4.15 and the floor holds",
      caption: "The floor exists for the moment judgement is least reliable. Illustrative numbers.",
    },
    {
      src: `${NEGOTIATION_IMG}/record-what-happened-usd.webp`,
      name: "Record what happened",
      alt: "A negotiation record with the agreed price, what it was traded for, who approved the exception and why, and its three uses: next quarter's question, a ratchet check and a clean handover",
      caption: "Buyers keep records. Sellers who don't negotiate at a permanent disadvantage.",
    },
  ],
  toc: [
    { id: "prepare", label: "Prepare three numbers" },
    { id: "trade", label: "Trade something other than price" },
    { id: "concessions", label: "Concession discipline" },
    { id: "competitor", label: "“Your competitor is cheaper”" },
    { id: "rounds", label: "What the rounds tell you" },
    { id: "record", label: "Capture what happened" },
    { id: "tooling", label: "Where tooling helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Negotiate with the floor in view",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "See margin and approvals in a live negotiation",
    text: "Live margin, the account's price history and in-room discount approval in the Digital Sales Room. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to run a B2B price negotiation",
    description: "A distributor's playbook for protecting margin when a procurement buyer pushes on price.",
    steps: [
      {
        id: "prepare",
        name: "Prepare three numbers",
        text: "Before the call, set the floor from landed cost, an opening with room above it and a walk-away for the relationship, and check the account's pricing history.",
        image: 1,
      },
      {
        id: "trade",
        name: "Trade something other than price",
        text: "Offer payment terms, volume commitments, consolidation, lead time, delivery scheduling, product mix or packaging so every concession buys something.",
        image: 2,
      },
      {
        id: "concessions",
        name: "Concede with discipline",
        text: "Concede in decreasing steps, never twice without the buyer moving, and always attach a condition.",
        image: 3,
      },
      {
        id: "competitor",
        name: "Check a cheaper competitor quote",
        text: "Confirm specification, quantity, lead time, terms and freight match, then decide against your floor and prefer a conditional match.",
        image: 4,
      },
      {
        id: "record",
        name: "Record the outcome",
        text: "Save the agreed price, what was traded for it, who approved any exception and why.",
        image: 6,
      },
    ],
  },
  glossary: {
    name: "B2B price negotiation terms",
    about: ["price-floor", "walk-away-point"],
    mentions: ["concession", "landed-cost"],
    terms: [
      {
        id: "price-floor",
        name: "Price floor",
        description: "The price below which a deal stops being worth doing, calculated from landed cost and a minimum margin.",
      },
      {
        id: "walk-away-point",
        name: "Walk-away point",
        description: "The point at which you would rather lose the account than continue; it is about the relationship, not one transaction.",
      },
      {
        id: "concession",
        name: "Concession",
        description: "A move toward the buyer's position, such as a lower price or better terms, ideally given in exchange for something.",
      },
      {
        id: "landed-cost",
        name: "Landed cost",
        description: "The full cost of a product delivered to your warehouse, including purchase price, freight and duties.",
      },
    ],
  },
  product: {
    name: "Buyience Digital Sales Room",
    url: "/digital-sales-room",
    description:
      "A shared quote space where reps negotiate with live margin visibility, bring in a manager to approve a discount without leaving the room, and keep the price-change history automatically.",
  },
};

const WOO = "woocommerce-b2b-quoting-why-request-a-quote-plugins-arent-quoting";
const WOO_IMG = `/blog/${WOO}`;

const wooGuide: BlogGuide = {
  seoTitle: "WooCommerce B2B Quoting: Why Quote Plugins Aren't Quoting | Buyience",
  metaDescription:
    "WooCommerce request-a-quote plugins capture requests but leave pricing manual. Why that gets worse as B2B grows, when plugins are enough, and what to change.",
  dek: "Request-a-quote plugins give WooCommerce stores a tidier inbox, but someone still prices every quote by hand. Here is why that gets worse as B2B grows, when plugins are enough, and how to fix it without replatforming.",
  updatedAt: "2026-12-22",
  articleSection: "WooCommerce",
  tags: ["WooCommerce", "B2B quoting", "Request a quote"],
  keywords: [
    "WooCommerce B2B quoting",
    "WooCommerce request a quote plugin",
    "WooCommerce B2B",
    "WooCommerce wholesale pricing",
    "WooCommerce customer-specific pricing",
    "B2B quote automation",
    "manual quoting",
    "margin floor",
    "WordPress B2B plugin",
    "quote to order",
  ],
  audience: "WooCommerce merchants selling to business buyers who price quotes by hand",
  wordCount: 1650,
  timeRequired: "PT10M",
  images: [
    {
      src: `${WOO_IMG}/tidier-inbox-usd.webp`,
      name: "A tidier inbox, not a price",
      alt: "An email inbox of quote requests beside a quote-plugin dashboard of requests marked needs price; in both, the price field is still typed by hand",
    },
    {
      src: `${WOO_IMG}/plugin-stack.webp`,
      name: "The WooCommerce B2B plugin stack",
      alt: "A wobbly tower of six plugins from five vendors (wholesale pricing, request a quote, registration approval, minimum order quantity, payment terms, order form) on a WooCommerce store",
      caption: "Each plugin works. None of them knows what the others decided about the customer.",
    },
    {
      src: `${WOO_IMG}/capture-is-not-quoting.webp`,
      name: "Capture is automated, pricing is not",
      alt: "A quote plugin automates buyer submission, admin intake, emailing and order conversion, but the rep sets the price by hand after five manual checks drawn from different places",
      caption: "The plugin replaces an inbox with a dashboard. The pricing step is still a person.",
    },
    {
      src: `${WOO_IMG}/worse-as-b2b-grows-usd.webp`,
      name: "Three things break as quote volume grows",
      alt: "Pricing hours rise in line with quote volume, two reps quote the same customer $0.42 and $0.38, and a below-cost quote goes out looking as confident as a correct one",
      caption: "Manual pricing scales with staff time, drifts between people and hides margin.",
    },
    {
      src: `${WOO_IMG}/lookup-or-calculation.webp`,
      name: "Lookup or calculation",
      alt: "A dial from lookup to calculation: plugins are fine for one trade price, occasional quotes and small catalogues; tier times quantity times contract times promotion belongs in a system",
      caption: "The stack stops being adequate when pricing stops being a lookup and becomes a calculation.",
    },
    {
      src: `${WOO_IMG}/keep-the-storefront.webp`,
      name: "Keep the storefront, replace the layer underneath",
      alt: "The WooCommerce storefront's theme, content, SEO and checkout stay unchanged while pricing moves from five plugins with five customer records to one quoting layer",
      caption: "A smaller project than replatforming, and it leaves your theme, content and SEO alone.",
    },
    {
      src: `${WOO_IMG}/price-resolved-before-send-usd.webp`,
      name: "The price resolved before the quote is sent",
      alt: "A WooCommerce quote request passes through the WordPress plugin to Nova Core, which resolves tier, volume break and contract rate above the margin floor, then becomes an order without retyping",
      caption: "Customer tier, volume breaks and contract rates resolve automatically, and the floor is checked before sending.",
    },
  ],
  toc: [
    { id: "gaps", label: "What WooCommerce leaves out" },
    { id: "stack", label: "The plugin stack" },
    { id: "capture", label: "Capture is not quoting" },
    { id: "worse", label: "Why it gets worse" },
    { id: "when-fine", label: "When plugins are fine" },
    { id: "calculation", label: "What changes it" },
    { id: "buyience", label: "Where Buyience fits" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Stop pricing quotes by hand",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Running B2B on WooCommerce?",
    text: "Keep your storefront and let tiers, volume breaks and margin floors price each quote. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "WooCommerce B2B quoting terms",
    about: ["request-a-quote", "margin-floor"],
    mentions: ["volume-break", "minimum-order-quantity"],
    terms: [
      {
        id: "request-a-quote",
        name: "Request a quote",
        description: "A flow where a buyer asks for a price instead of checking out; in WooCommerce it comes from a plugin.",
      },
      {
        id: "margin-floor",
        name: "Margin floor",
        description: "The lowest margin a quote may go to; prices below it are blocked or need approval.",
      },
      {
        id: "volume-break",
        name: "Volume break",
        description: "A quantity at which the unit price drops, such as a lower price at 2,000 units or more.",
      },
      {
        id: "minimum-order-quantity",
        name: "Minimum order quantity",
        description: "The smallest quantity a buyer may order of an item.",
      },
    ],
  },
  product: {
    name: "Buyience WordPress plugin",
    url: "/wordpress-plugin-buyience-novacore-b2b-quote-engine",
    description:
      "Connects a WooCommerce storefront to Nova Core so customer tiers, volume breaks and contract rates resolve automatically, margin floors are enforced before sending, and accepted quotes become orders.",
  },
};

const MULTIWH = "multi-warehouse-inventory-for-industrial-suppliers-a-practical-guide";
const MULTIWH_IMG = `/blog/${MULTIWH}`;

const multiWarehouseGuide: BlogGuide = {
  seoTitle: "Multi-Warehouse Inventory for Industrial Suppliers: A Practical Guide | Buyience",
  metaDescription:
    "Run inventory across several warehouses without overselling: define available to promise, set fulfilment rules, quote from live stock, track transfers and set reorder points per location.",
  dek: "A second warehouse turns one stock number into a question of where and as of when. How fastener and MRO suppliers keep multi-location counts trustworthy, from available-to-promise to per-warehouse reorder points.",
  updatedAt: "2026-12-22",
  articleSection: "B2B",
  tags: ["Multi-warehouse inventory", "Industrial distribution", "Available to promise"],
  keywords: [
    "multi-warehouse inventory",
    "multi-location inventory management",
    "available to promise",
    "inventory synchronisation",
    "overselling",
    "fulfilment rules",
    "warehouse transfers",
    "in-transit inventory",
    "reorder point per warehouse",
    "industrial supplier inventory",
  ],
  audience: "Fastener, MRO and industrial supply distributors, operations and inventory managers",
  wordCount: 1550,
  timeRequired: "PT8M",
  images: [
    {
      src: `${MULTIWH_IMG}/fifty-units-where.webp`,
      name: "50 in stock: where, and as of when?",
      alt: "A storefront shows 50 M10 hex bolt boxes in stock by adding up last counts from three warehouses: Pune has 30 counted with 12 allocated, Chennai 20 at a sync four hours old with 9 sold since, and Delhi an empty shelf with 15 inbound, so only 29 are actually free to promise",
    },
    {
      src: `${MULTIWH_IMG}/four-ways-it-breaks.webp`,
      name: "Four ways multi-warehouse stock goes wrong",
      alt: "Four failures when counts lag: overselling a 40-box order from a warehouse with 11 free, a phantom stockout where 15 boxes sit on the Delhi shelf but the system shows 0, three warehouse spreadsheets reconciled by hand, and an order shipped 2,150 km from Delhi instead of 840 km from Pune",
      caption: "Synchronisation, not storage, is the problem. Illustrative example.",
    },
    {
      src: `${MULTIWH_IMG}/what-available-means.webp`,
      name: "On hand is not the number to sell from",
      alt: "Waterfall from 200 boxes on hand, minus 60 allocated to open orders, 15 on quality hold and returns and 25 of safety stock, to 100 available to promise; an on-hand view would quote 200 and an allocations-only view 140, with 40 inbound boxes not counted until received",
      caption: "Define available per location. Illustrative example.",
    },
    {
      src: `${MULTIWH_IMG}/fulfilment-rules-usd.webp`,
      name: "Every order runs the same rules",
      alt: "Order SO-2291 for 120 boxes to Bengaluru runs four rules in order: no customer override, Chennai at 340 km has only 80 free, Pune at 840 km has 150 free, and splitting costs $295 against $210 from Pune, so it ships from Pune",
      caption: "One consistent rule set, applied automatically. Illustrative example.",
    },
    {
      src: `${MULTIWH_IMG}/quote-on-live-stock.webp`,
      name: "Quote from live stock, not this morning's export",
      alt: "A quote built at 14:32 from a 09:00 export promises 120 bolts next day from Pune's 140, but two orders have since taken 78, leaving 62 and a 58-box shortfall; the same quote on live available to promise ships 62 from Pune and 58 from Chennai",
      caption: "Sales and quoting need the live number too. Illustrative example.",
    },
    {
      src: `${MULTIWH_IMG}/in-transit-is-its-own-state.webp`,
      name: "Stock on a truck belongs to neither warehouse",
      alt: "Moving 100 boxes from Pune to Chennai in four stages: Pune's available drops from 300 to 200 when the transfer starts, 100 show as in transit on the road and on the dock, and Chennai rises from 40 to 140 only once the boxes are received and counted; the network total stays 340",
      caption: "Track transfers as their own state. Illustrative example.",
    },
    {
      src: `${MULTIWH_IMG}/reorder-per-location.webp`,
      name: "One reorder point is wrong for at least one warehouse",
      alt: "Three stock tanks for the same SKU: Pune selling 420 a week needs a reorder point of 1,020, Chennai at 180 a week needs 450 and Delhi at 60 a week needs 220, so a company-wide 500 reorders Pune too late and makes Delhi carry 280 boxes it does not need",
      caption: "Reorder point = weekly demand × lead time + safety stock, per location. Illustrative example.",
    },
    {
      src: `${MULTIWH_IMG}/works-small-breaks-at-scale.webp`,
      name: "Workarounds that crack as you grow",
      alt: "A spreadsheet per warehouse with mismatched master counts, a storefront showing one total with no location, and a phone request left waiting two hours: each works at one warehouse and 300 SKUs and breaks at three warehouses and 4,000 SKUs",
      caption: "Fine at small scale, a liability at three sites. Illustrative example.",
    },
    {
      src: `${MULTIWH_IMG}/nova-core-live-stock.webp`,
      name: "One live count, straight into quotes",
      alt: "Nova Core inventory for M10 hex bolts across Pune, Chennai and Delhi showing on hand, allocated, in transit and 275 available to promise, feeding a quote for 120 from Pune, a storefront showing 275 in stock, and a purchase order of 100 receiving at Chennai",
      caption: "How Nova Core handles multi-warehouse stock. Illustrative example.",
    },
  ],
  toc: [
    { id: "why", label: "Why it gets complicated" },
    { id: "available", label: "1. Define available" },
    { id: "fulfillment", label: "2. Fulfilment logic" },
    { id: "visibility", label: "3. Live stock in quoting" },
    { id: "transfers", label: "4. Transfers" },
    { id: "reorder", label: "5. Reorder per location" },
    { id: "breakdown", label: "Where it breaks down" },
    { id: "nova-core", label: "How Nova Core helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Quote from live stock",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "One live stock count across every warehouse",
    text: "Available-to-promise inventory by location, flowing straight into quotes and your storefront. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to set up multi-warehouse inventory for an industrial supplier",
    description: "Define available stock, set fulfilment rules, show live stock in quoting, track transfers and set reorder points per warehouse.",
    steps: [
      { id: "available", name: "Define what available means", text: "Subtract allocated, held and safety stock from on-hand, and count in-transit stock only once received.", image: 2 },
      { id: "fulfillment", name: "Set fulfilment logic per warehouse", text: "Combine proximity, stock level, cost and overrides into one rule set applied to every order.", image: 3 },
      { id: "visibility", name: "Put live stock into quoting and sales", text: "Show available-to-promise by location at the moment a quote is built.", image: 4 },
      { id: "transfers", name: "Track transfers as their own state", text: "Deduct from the origin when a transfer starts and add to the destination once it is received and counted.", image: 5 },
      { id: "reorder", name: "Set reorder points per location", text: "Size reorder points and safety stock from each warehouse's demand and lead time, and revisit them.", image: 6 },
    ],
  },
  glossary: {
    name: "Multi-warehouse inventory terms",
    about: ["available-to-promise", "in-transit"],
    mentions: ["allocated-stock", "safety-stock", "reorder-point"],
    terms: [
      { id: "available-to-promise", name: "Available to promise (ATP)", description: "Stock at a location that is not allocated, held or reserved as safety stock and can be committed to a new order." },
      { id: "in-transit", name: "In-transit inventory", description: "Stock moving between warehouses: already deducted from the origin and not yet received and counted at the destination." },
      { id: "allocated-stock", name: "Allocated stock", description: "Units on the shelf that are already committed to unfulfilled orders." },
      { id: "safety-stock", name: "Safety stock", description: "A buffer the business has decided not to sell below, to absorb demand and lead-time swings." },
      { id: "reorder-point", name: "Reorder point", description: "The stock level that triggers a replenishment order, typically demand during lead time plus safety stock." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/inventory-management",
    description:
      "Multi-warehouse inventory with live available-to-promise stock by location, flowing into quoting and the customer storefront, alongside order tracking and supplier management.",
  },
};

const NETTERMS = "net-30-60-90-terms-in-industrial-distribution-what-actually-works";
const NETTERMS_IMG = `/blog/${NETTERMS}`;

const netTermsGuide: BlogGuide = {
  seoTitle: "Net 30/60/90 Terms in Industrial Distribution: What Works | Buyience",
  metaDescription:
    "Net 30, 60 and 90 terms explained for fastener and MRO distributors: why growth can outrun cash, how to build a credit policy, separate credit from sales and review terms over time.",
  dek: "Every invoice on terms is a short-term loan to your customer. How fastener and MRO distributors set Net 30/60/90 by policy, keep credit out of the sales negotiation and stop terms drifting.",
  updatedAt: "2026-12-22",
  articleSection: "B2B",
  tags: ["Payment terms", "Industrial distribution", "Cash flow"],
  keywords: [
    "net 30 terms",
    "net 60 net 90",
    "payment terms for distributors",
    "trade credit",
    "credit policy",
    "cash conversion cycle",
    "working capital",
    "fastener distribution",
    "MRO distribution",
    "accounts receivable",
  ],
  audience: "Fastener, MRO and industrial distributors, finance, credit and sales leaders",
  wordCount: 1690,
  timeRequired: "PT8M",
  images: [
    {
      src: `${NETTERMS_IMG}/every-invoice-is-a-loan-usd.webp`,
      name: "Every invoice on terms is a short-term loan",
      alt: "A $4.8K Net 60 invoice stamped as a 60-day loan at 0% interest beside a timeline: stock paid for on 24 February, shipped and invoiced on 6 March, due on 5 May and paid 11 days late on 16 May, leaving the distributor's cash out for 81 days",
    },
    {
      src: `${NETTERMS_IMG}/what-net-terms-mean.webp`,
      name: "The clock starts at the invoice, not the order",
      alt: "Calendar from March to June: an order placed 2 March, shipped 5 March and invoiced 6 March is due 5 April on Net 30, 5 May on Net 60 and 4 June on Net 90, with a note that invoicing late adds the delay to every term",
      caption: "Terms count from the invoice date. Illustrative example.",
    },
    {
      src: `${NETTERMS_IMG}/growth-outpaces-cash-usd.webp`,
      name: "Profitable on paper, short of cash in the bank",
      alt: "Twelve months of a distributor at 22% gross margin: monthly revenue grows from $40K to $61.6K and monthly profit from $2.8K to $7.5K, while cash falls from $30K to $3.7K as Net 60 and Net 90 grow from 10% to 65% of sales",
      caption: "Growth can outrun the cash conversion cycle. Illustrative model.",
    },
    {
      src: `${NETTERMS_IMG}/terms-ladder.webp`,
      name: "Terms are earned, one step at a time",
      alt: "A staircase from prepay for new accounts, to Net 30 after six months paid on time and a credit check, Net 60 after twelve months and steady volume, and Net 90 with finance approval and six-monthly review, with a review trigger that dropped one late-paying account from Net 60 to prepay",
      caption: "Tier terms to written criteria. Illustrative policy.",
    },
    {
      src: `${NETTERMS_IMG}/sales-vs-credit.webp`,
      name: "When reps set terms, the hardest negotiator wins",
      alt: "Five accounts compared: when reps set terms, an account paying 21 days late holds Net 90 and an on-time payer sits on Net 30; when the credit policy sets them, the late payer drops to Net 30 and the on-time payer earns Net 60",
      caption: "Keep the credit decision out of the negotiation. Illustrative example.",
    },
    {
      src: `${NETTERMS_IMG}/terms-on-every-document-usd.webp`,
      name: "Terms live on the customer, not in someone's memory",
      alt: "A customer record with price tier, credit limit and Net 30 payment terms feeding a quote, an order and an invoice that each show Net 30, with the invoice due 5 April",
      caption: "Track terms with every order and show them at every stage. Illustrative example.",
    },
    {
      src: `${NETTERMS_IMG}/review-triggers.webp`,
      name: "Watch the drift, not just the default",
      alt: "Days to pay across twelve invoices for one Net 30 account, drifting from 24 days to 41, beside four review triggers: paying at the edge of terms, asking for longer terms after a large order, terms agreed verbally outside the credit process, and terms not reviewed in 12 to 18 months",
      caption: "Signals that call for a review. Illustrative example.",
    },
    {
      src: `${NETTERMS_IMG}/terms-in-three-places-usd.webp`,
      name: "Three places, three versions of the same terms",
      alt: "Accounting shows terms tightened to Net 30 after three late payments, a sales spreadsheet still says Net 60, and collections cannot see a $9K order in negotiation, so reps quote old terms, a late payer keeps generous terms and cash forecasting is a guess",
      caption: "What breaks when terms live outside the order system. Illustrative example.",
    },
    {
      src: `${NETTERMS_IMG}/nova-core-terms-usd.webp`,
      name: "What a customer pays, and when, in one place",
      alt: "Nova Core customer record with Tier B pricing, Net 30 selected from prepay, Net 30, Net 60 and Net 90, and orders carrying Net 30, feeding a new quote that applies Tier B and Net 30 from the account",
      caption: "How Nova Core handles payment terms. Illustrative example.",
    },
  ],
  toc: [
    { id: "meaning", label: "What Net 30/60/90 means" },
    { id: "why", label: "Why it matters in distribution" },
    { id: "policy", label: "A terms policy that holds" },
    { id: "when", label: "When to extend terms" },
    { id: "disconnected", label: "Disconnected terms" },
    { id: "nova-core", label: "How Nova Core helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Terms on every quote",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Manage what customers pay, and when, in one place",
    text: "Net 30/60/90 on the same customer record as tiered pricing, carried onto every quote and order. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to build a payment terms policy for an industrial distributor",
    description: "Tier terms by credit policy, separate credit from sales, track terms with every order, review them and show them to the customer.",
    steps: [
      { id: "tier", name: "Tier terms to a defined credit policy", text: "Start new accounts on short terms or prepayment and move them up against written criteria.", image: 3 },
      { id: "separate", name: "Separate the sales decision from the credit decision", text: "Let credit, not the rep closing the deal, decide who qualifies for longer terms.", image: 4 },
      { id: "track", name: "Track terms alongside every order", text: "Keep terms on the customer record that quoting and orders already use.", image: 5 },
      { id: "review", name: "Build in a review trigger", text: "Review terms against payment history and tighten them when reliability drops.", image: 6 },
      { id: "visible", name: "Make terms visible at every stage", text: "State the terms on every quote and invoice instead of relying on an old conversation.", image: 5 },
    ],
  },
  glossary: {
    name: "Payment terms glossary",
    about: ["net-terms", "trade-credit"],
    mentions: ["cash-conversion-cycle", "credit-policy", "accounts-receivable"],
    terms: [
      { id: "net-terms", name: "Net 30/60/90", description: "Payment due 30, 60 or 90 days after the invoice date." },
      { id: "trade-credit", name: "Trade credit", description: "Letting a business customer receive goods now and pay later on agreed terms." },
      { id: "cash-conversion-cycle", name: "Cash conversion cycle", description: "The time between paying for stock and collecting cash from the customer who bought it." },
      { id: "credit-policy", name: "Credit policy", description: "Written criteria that decide which customers get which payment terms, and when terms change." },
      { id: "accounts-receivable", name: "Accounts receivable", description: "Money customers owe for goods already invoiced." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/order-management",
    description:
      "Net 30/60/90 payment terms built into order management and tied to the same customer record as tiered pricing and quoting, with real-time order tracking.",
  },
};

const GIFT_ORDERS = "managing-custom-and-bulk-orders-for-corporate-gift-programs";
const GIFT_ORDERS_IMG = `/blog/${GIFT_ORDERS}`;

const giftOrdersGuide: BlogGuide = {
  seoTitle: "Managing Custom and Bulk Corporate Gift Orders | Buyience",
  metaDescription:
    "Stop custom gift order details getting lost: structured intake, versioned recipient lists, recorded proof approval, stock checked against the deadline at quoting, and backward scheduling.",
  dek: "A bulk gift order is a logo, packaging, a recipient list, a fixed date, a proof and the stock, and every one can go missing between sale and delivery. How to keep them all on the order.",
  updatedAt: "2026-12-22",
  articleSection: "B2B",
  tags: ["Corporate gifting", "Order management", "Custom orders"],
  keywords: [
    "corporate gift orders",
    "bulk gift orders",
    "custom gift order management",
    "multi-recipient orders",
    "recipient list management",
    "proof approval",
    "order intake",
    "available to promise",
    "backward scheduling",
    "corporate gifting operations",
  ],
  audience: "Corporate gifting companies, operations and account managers",
  wordCount: 1530,
  timeRequired: "PT8M",
  images: [
    {
      src: `${GIFT_ORDERS_IMG}/one-order-many-details.webp`,
      name: "One gift order, six details that can go missing",
      alt: "A gift box for a 250-bottle year-end client order wired to six details and where each one lives: logo placement in an email reply, packaging in call notes, 250 recipients in a third spreadsheet version, the arrive-by date in a note, proof approval given on a call, and stock not yet checked",
    },
    {
      src: `${GIFT_ORDERS_IMG}/where-gift-orders-leak.webp`,
      name: "Details leak out between the sale and the delivery",
      alt: "A pipe from sale agreed to gift arrives leaking at five points: specs in email, a recipient list changed twice, informal proofing, a soft ship-by date and a stock shortfall, each with its consequence, from 250 gifts engraved wrong to 60 bottles short past the deadline",
      caption: "Five places custom gift orders go wrong. Illustrative example.",
    },
    {
      src: `${GIFT_ORDERS_IMG}/structured-order-intake.webp`,
      name: "Capture every requirement as a field",
      alt: "A gift order intake form with product and quantity, customisation, packaging, recipients, a hard arrive-by date and proof approver; the approver is missing, so the order cannot go to production with five of six required fields complete",
      caption: "Structure intake so nothing depends on memory. Illustrative example.",
    },
    {
      src: `${GIFT_ORDERS_IMG}/recipient-list-versions-usd.webp`,
      name: "One current list, a lock date, and checked addresses",
      alt: "Recipient list versions: v1 with 250 names and 3 addresses failing validation, v2 with 251 after a new hire, and current v3 with 249 after two leavers and three fixed PIN codes, locked on 16 October; four names added after the lock are handled as an exception with a cost and later ship date",
      caption: "Treat recipient lists as versioned data. Illustrative example.",
    },
    {
      src: `${GIFT_ORDERS_IMG}/recorded-proof-approval.webp`,
      name: "Approve a version, not a conversation",
      alt: "Three bottle proofs: v1 with the logo in the corner superseded, v2 with the logo centred approved by a named client contact on 9 October, and v3 with a larger name needing new approval, beside the approval record and trail",
      caption: "Record approval against a specific proof version. Illustrative example.",
    },
    {
      src: `${GIFT_ORDERS_IMG}/check-stock-against-the-date.webp`,
      name: "Ask whether it arrives in time, not just whether it's in stock",
      alt: "A 400-bottle order with 340 available to promise and 60 short: checked at quoting on 20 October, the shortfall lands on 30 November after 28 days of supplier lead time and 10 days of engraving, before the 11 December deadline; found at packing on 10 November it lands on 21 December, too late",
      caption: "Check availability against the deadline at quoting. Illustrative example.",
    },
    {
      src: `${GIFT_ORDERS_IMG}/finalise-by-date.webp`,
      name: "The real deadline is weeks before the event",
      alt: "Counting back from an 11 December event through 3 days of transit, 12 days of production and engraving and 5 days of proofing to final details due on 21 November, six days earlier than the client's assumed 27 November, with the date stated in the order confirmation",
      caption: "Schedule backward and tell the client when details are due. Illustrative example.",
    },
    {
      src: `${GIFT_ORDERS_IMG}/nova-core-gift-order.webp`,
      name: "The spec travels with the order",
      alt: "A Nova Core CPQ quote line for 250 steel bottles with variant split, laser engraving with the logo centred, gift box packaging and a printed insert card, showing 340 available to promise across Bengaluru and Delhi, carried to an order record with the ship-by date, recipient list v3, customisation and packaging",
      caption: "How Nova Core supports custom and bulk gift orders. Illustrative example.",
    },
  ],
  toc: [
    { id: "wrong", label: "Where orders go wrong" },
    { id: "intake", label: "Structured intake" },
    { id: "recipients", label: "Recipient lists" },
    { id: "proofing", label: "Recorded proofing" },
    { id: "availability", label: "Stock vs deadline" },
    { id: "backward", label: "Schedule backward" },
    { id: "nova-core", label: "How Nova Core helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Keep gift specs on the order",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Run custom gift orders without relying on memory",
    text: "Custom options as line-item data, live stock at quoting, and ship-by dates and recipients kept on the order. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to manage custom and bulk corporate gift orders",
    description: "Structure intake, version recipient lists, record proof approval, check stock against the deadline and schedule backward from the arrival date.",
    steps: [
      { id: "intake", name: "Structure order intake", text: "Capture product, customisation, packaging, recipients, the hard date and the approver as required fields.", image: 2 },
      { id: "recipients", name: "Version recipient lists", text: "Keep one current list on the order, validate addresses on arrival and set a list-lock date.", image: 3 },
      { id: "proofing", name: "Record proof approval", text: "Tie a named client approval to a specific proof version before production.", image: 4 },
      { id: "availability", name: "Check stock against the deadline at quoting", text: "Confirm available-to-promise stock and supplier lead time against the client's hard date.", image: 5 },
      { id: "backward", name: "Schedule backward from arrival", text: "Subtract transit, production and proofing from the arrive-by date and tell the client when details are due.", image: 6 },
    ],
  },
  glossary: {
    name: "Gift order terms",
    about: ["multi-recipient-order", "proof-approval"],
    mentions: ["list-lock", "available-to-promise", "arrive-by-date"],
    terms: [
      { id: "multi-recipient-order", name: "Multi-recipient order", description: "One order shipped to many individual recipients from a supplied list." },
      { id: "proof-approval", name: "Proof approval", description: "A recorded client sign-off on a specific version of the customised design before production." },
      { id: "list-lock", name: "List-lock date", description: "The date after which recipient list changes are handled as exceptions with cost and schedule impact." },
      { id: "available-to-promise", name: "Available to promise (ATP)", description: "Stock not already committed to other orders that can be promised to a new one." },
      { id: "arrive-by-date", name: "Arrive-by date", description: "A fixed delivery deadline, usually tied to a client event, treated as a hard constraint." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/order-management",
    description:
      "CPQ that captures custom configuration as structured line-item data, multi-warehouse available-to-promise stock at quoting, and order management that keeps ship-by dates, recipients and specifications on the order.",
  },
};

const OUTGROW = "why-corporate-gifting-companies-outgrow-shopify-and-what-to-use-instead";
const OUTGROW_IMG = `/blog/${OUTGROW}`;

const outgrowShopifyGuide: BlogGuide = {
  seoTitle: "Why Corporate Gifting Companies Outgrow Shopify | Buyience",
  metaDescription:
    "Why corporate gifting companies outgrow Shopify as B2B accounts grow: quoting, tiered client pricing, custom order details, company accounts and multi-recipient shipping, and what to use instead.",
  dek: "Shopify is built for one buyer paying a fixed price. Corporate gifting sells by negotiated quote to companies, and every gap gets a workaround that grows with each new account.",
  updatedAt: "2026-12-22",
  articleSection: "B2B",
  tags: ["Corporate gifting", "Shopify", "B2B platforms"],
  keywords: [
    "corporate gifting Shopify",
    "outgrow Shopify",
    "Shopify alternative for B2B",
    "B2B gifting platform",
    "custom quotes",
    "tiered pricing",
    "multi-recipient orders",
    "headless commerce",
    "API-first B2B",
    "Shopify migration",
  ],
  audience: "Corporate gifting companies, founders and operations leads",
  wordCount: 1600,
  timeRequired: "PT8M",
  images: [
    {
      src: `${OUTGROW_IMG}/built-for-the-cart.webp`,
      name: "Built for the cart. Corporate gifting sells by quote.",
      alt: "Consumer checkout in three steps (see the price, add to cart, pay) beside a corporate gifting purchase in five (brief for 300 gifts, custom quote, negotiate, approve, order to 300 addresses), with steps one to four happening in email before the order and a discount code are re-keyed",
    },
    {
      src: `${OUTGROW_IMG}/needs-vs-workarounds.webp`,
      name: "Every B2B need gets its own workaround",
      alt: "Five B2B gifting needs, from a negotiable quote that becomes the order to one order shipped to 300 employee addresses, each patched with workarounds such as email quotes, a discount code per client, support tickets, personal logins and CSV uploads",
      caption: "Where the mismatch first becomes visible.",
    },
    {
      src: `${OUTGROW_IMG}/quote-turnaround.webp`,
      name: "When the quote takes longer than the decision",
      alt: "A Monday-to-Friday timeline where manual quoting takes 3.25 days (half a day reading the brief, three quarters working out pricing, a day on mockups and a day of email back and forth) against a 2-day client decision window, so the quote goes out Thursday after the client decided Wednesday",
      caption: "The clearest signal the mismatch has become a cost. Illustrative example.",
    },
    {
      src: `${OUTGROW_IMG}/overhead-compounds.webp`,
      name: "Manageable at ten accounts. Unmanageable at fifty.",
      alt: "A curve of weekly workaround hours by active B2B accounts, about 4.6 hours at 10 accounts and 35 at 50, crossing a 20-hour team capacity line at 34 accounts, beside 40 discount codes at 10 accounts and 200 at 50",
      caption: "Overhead grows faster than the account count. Illustrative model.",
    },
    {
      src: `${OUTGROW_IMG}/b2b-native-checklist.webp`,
      name: "Six things to check before you switch",
      alt: "Six native capabilities and the workarounds each replaces: quoting that becomes the order, tiered and volume pricing, structured order fields, company accounts, multi-recipient fulfilment, and a headless API that keeps the storefront",
      caption: "What to look for in a B2B-native alternative.",
    },
    {
      src: `${OUTGROW_IMG}/keep-the-storefront.webp`,
      name: "Keep the storefront. Replace what's underneath.",
      alt: "A gifting brand's existing storefront kept on top, connected through an API layer to a new B2B commerce engine with quoting, tiered pricing, structured order fields, company accounts and multi-recipient fulfilment",
      caption: "Headless, API-first architecture keeps a customised frontend. Illustrative example.",
    },
    {
      src: `${OUTGROW_IMG}/migrate-without-disruption.webp`,
      name: "Migrate in the quiet months, one layer at a time",
      alt: "A year plan: catalogue and order history move in February and March, quoting runs on the new system in April and May, orders and fulfilment cut over in June and July, and October to December peak season has no platform changes",
      caption: "Making the switch without disrupting clients. Illustrative plan.",
    },
    {
      src: `${OUTGROW_IMG}/nova-core-gifting-usd.webp`,
      name: "B2B engine under the storefront you have",
      alt: "A Nova Core company account with four contacts, order history, tiered pricing and Net 30 terms, beside a quote for 250 engraved steel bottles with a volume break and client rate applied, accepted and turned into an order for 249 recipient addresses, available to the storefront over the API",
      caption: "How Nova Core fits. Illustrative example.",
    },
  ],
  toc: [
    { id: "mismatch", label: "Where it shows" },
    { id: "cost", label: "What it costs" },
    { id: "look-for", label: "What to look for" },
    { id: "switch", label: "Making the switch" },
    { id: "nova-core", label: "How Nova Core fits" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Quote and order in one place",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Put B2B infrastructure under your storefront",
    text: "Quoting, tiered and client pricing, and multi-recipient orders, all reachable by API. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "B2B gifting platform terms",
    about: ["headless-commerce", "multi-recipient-order"],
    mentions: ["tiered-pricing", "cpq", "account-based-selling"],
    terms: [
      { id: "headless-commerce", name: "Headless commerce", description: "A setup where the storefront frontend is separate from the commerce engine and talks to it through an API." },
      { id: "multi-recipient-order", name: "Multi-recipient order", description: "One order shipped to many individual recipients from a supplied list." },
      { id: "tiered-pricing", name: "Tiered pricing", description: "Unit prices that change at set quantity breaks, often combined with client-specific rates." },
      { id: "cpq", name: "CPQ", description: "Configure, price, quote: building a priced quote for a custom configuration of products and options." },
      { id: "account-based-selling", name: "Account-based selling", description: "Selling to a company account with several contacts, shared history and negotiated terms." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/nova-core",
    description:
      "Headless, API-first B2B commerce with quoting, tiered and bulk pricing, CPQ for custom orders and account-based, multi-recipient order management.",
  },
};

const GIFT_SCALE = "b2b-corporate-gifting-at-scale-quoting-bulk-pricing-and-order-management";
const GIFT_SCALE_IMG = `/blog/${GIFT_SCALE}`;

const giftScaleGuide: BlogGuide = {
  seoTitle: "B2B Corporate Gifting at Scale: Quoting, Bulk Pricing and Orders | Buyience",
  metaDescription:
    "How corporate gifting companies scale: quantity tiers and client rates, customisation priced as separate lines, specs carried to fulfilment, seasonal stock planning, available-to-promise and multi-recipient shipping.",
  dek: "Past a few dozen clients, corporate gifting runs like a distribution operation. How to quote fast and consistently, keep custom details on the order, and ship to hundreds of addresses through the year-end peak.",
  updatedAt: "2026-12-22",
  articleSection: "B2B",
  tags: ["Corporate gifting", "Quoting", "Order management"],
  keywords: [
    "corporate gifting at scale",
    "corporate gifting software",
    "bulk gift pricing",
    "quantity price tiers",
    "client-specific pricing",
    "customisation pricing",
    "multi-recipient orders",
    "available to promise",
    "seasonal inventory planning",
    "corporate gift quoting",
  ],
  audience: "Corporate gifting companies, founders, sales and operations leads",
  wordCount: 1650,
  timeRequired: "PT8M",
  images: [
    {
      src: `${GIFT_SCALE_IMG}/one-order-five-hundred-addresses-usd.webp`,
      name: "One gift order is a small distribution run",
      alt: "From the outside a gift order looks like one box to one address; in practice order SO-1207 for 500 gift boxes carries branding per client, a quantity tier price, an 11 December arrival date and 500 recipients, fanning out to 500 individual shipments",
    },
    {
      src: `${GIFT_SCALE_IMG}/where-gifting-operations-break-usd.webp`,
      name: "Five places a growing gifting business strains",
      alt: "Along the brief, quote, order, fulfil and deliver journey: a 60-hour quote against a 48-hour decision window, three clients priced $1.50 apart for the same box, a logo instruction left in an email reply, 500 recipients tracked in a spreadsheet, and a November–December spike",
      caption: "Where corporate gifting operations break. Illustrative example.",
    },
    {
      src: `${GIFT_SCALE_IMG}/quantity-tiers-and-client-rates-usd.webp`,
      name: "Tiers set in advance, client rates on top",
      alt: "A gift box priced $14.00 for 50–249 units, $12.50 for 250–999 and $11.00 for 1,000+, with a 500-box order in the middle tier and a repeat client's 4% contract rate at $12.00; prices worked out by hand differ by $1.50 for the same box, while tier-table prices differ only by contract",
      caption: "Set bulk tiers in advance and layer client rates on top. Illustrative example.",
    },
    {
      src: `${GIFT_SCALE_IMG}/price-customisation-separately-usd.webp`,
      name: "Price the logo, packaging and card as their own lines",
      alt: "A blended $13.80 per-unit quote that has to be re-derived by hand when the client drops the personalised card, beside an itemised quote of $12.50 base, $0.45 logo, $0.60 packaging and $0.25 card where switching off the card line updates the unit price to $13.55 and the total to $6,775",
      caption: "Separate base pricing from customisation costs. Illustrative example.",
    },
    {
      src: `${GIFT_SCALE_IMG}/spec-travels-to-fulfilment.webp`,
      name: "The same spec, from quote to packing table",
      alt: "Quote, order and pick-and-pack list each carrying the same fields: logo centred on the lid, ship by 4 December to arrive by 11 December, recipient list v2 with 500 names, and exceptions of 3 removed and 2 addresses fixed at intake",
      caption: "Custom specifications travel from quote to fulfilment. Illustrative example.",
    },
    {
      src: `${GIFT_SCALE_IMG}/seasonal-concentration.webp`,
      name: "Plan for the peak, not the average",
      alt: "Monthly share of annual gift orders with November and December at 22% each, 44% of the year against a flat average of 8.3% a month; a flat plan covers 8.3% in November against 22% demand, while a seasonal plan builds stock by end of October and adds packers for November and December",
      caption: "Plan inventory against seasonal patterns. Illustrative split.",
    },
    {
      src: `${GIFT_SCALE_IMG}/reserve-stock-while-quoting.webp`,
      name: "A quote in negotiation should hold its stock",
      alt: "With 800 bottles on hand, a 500-unit quote in negotiation that holds no stock lets a second 400-unit quote see 800 available, so 900 are promised and 100 are short; with a soft reservation the second quote sees 300 available to promise and is flagged to offer 300 now and 100 after restock",
      caption: "Track available-to-promise as bulk orders are quoted. Illustrative example.",
    },
    {
      src: `${GIFT_SCALE_IMG}/multi-recipient-fulfilment.webp`,
      name: "One order, 500 parcels, each tracked",
      alt: "A multi-recipient order board for 500 recipients: all addresses validated with 4 fixed at intake, 471 delivered, 23 in transit and 6 undeliverable in a re-ship queue, with per-recipient tracking rows",
      caption: "Treat multi-recipient shipping as its own workflow. Illustrative example.",
    },
    {
      src: `${GIFT_SCALE_IMG}/nova-core-quote-to-delivery-usd.webp`,
      name: "One system from quote to the last parcel",
      alt: "A Nova Core CPQ quote for 500 gift boxes with the 250–999 tier and a 4% client contract rate, logo, packaging and card lines, 580 available to promise across Bengaluru and Delhi and a $6,650 total, carried to an order with ship-by date, logo, recipients, packaging, exceptions and 471 of 500 delivered",
      caption: "How Nova Core supports corporate gifting operations. Illustrative example.",
    },
  ],
  toc: [
    { id: "break", label: "Where operations break" },
    { id: "quoting", label: "Quoting that scales" },
    { id: "custom", label: "Custom and bulk orders" },
    { id: "inventory", label: "Inventory and fulfilment" },
    { id: "tools", label: "Where tools fall short" },
    { id: "nova-core", label: "How Nova Core helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Quote gift orders in minutes",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Run corporate gifting from quote to delivery",
    text: "Tiered and client pricing, customisation lines, live stock and multi-recipient orders in one system. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Corporate gifting terms",
    about: ["quantity-tier", "multi-recipient-order"],
    mentions: ["client-specific-pricing", "available-to-promise", "customisation-line"],
    terms: [
      { id: "quantity-tier", name: "Quantity tier", description: "A defined quantity range with its own unit price, such as 50–249, 250–999 and 1,000+ units." },
      { id: "multi-recipient-order", name: "Multi-recipient order", description: "One order shipped to many individual recipients from a supplied list." },
      { id: "client-specific-pricing", name: "Client-specific pricing", description: "A negotiated rate for a repeat account, layered on top of the quantity tier." },
      { id: "available-to-promise", name: "Available to promise (ATP)", description: "Stock not already committed or reserved for open quotes and orders that can be promised to a new one." },
      { id: "customisation-line", name: "Customisation line", description: "A separately priced quote line for logo application, packaging or personalisation." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/nova-core",
    description:
      "CPQ and the AI Quote Engine for bulk quantity pricing, customisation lines and client-specific rates, with multi-warehouse inventory and order management for custom requirements and multi-recipient fulfilment.",
  },
};

const SELFSERVE = "industrial-supply-distributors-moving-from-phone-email-orders-to-self-service";
const SELFSERVE_IMG = `/blog/${SELFSERVE}`;

const selfServiceGuide: BlogGuide = {
  seoTitle: "Moving Industrial Distributors from Phone Orders to Self-Service | Buyience",
  metaDescription:
    "How industrial and fastener distributors add self-service ordering without losing relationships: which orders to move first, live account pricing and stock, a gradual rollout and where rep time goes.",
  dek: "Not every reorder needs a phone call. How to give repeat buyers a fast self-service path, with their own price and live stock, while keeping conversations for the orders that need them.",
  updatedAt: "2026-12-22",
  articleSection: "B2B",
  tags: ["Self-service ordering", "Industrial distribution", "Customer portal"],
  keywords: [
    "self-service ordering",
    "B2B customer portal",
    "industrial supply distributor",
    "phone and email orders",
    "repeat orders",
    "account-specific pricing",
    "real-time inventory",
    "B2B reordering",
    "self-service rollout",
    "fastener distributor",
  ],
  audience: "Industrial supply, fastener and MRO distributors, sales and operations leads",
  wordCount: 1660,
  timeRequired: "PT8M",
  images: [
    {
      src: `${SELFSERVE_IMG}/routine-reorder-at-9pm.webp`,
      name: "A routine reorder shouldn't wait for office hours",
      alt: "A bearing shortage found at 9:04 pm: by phone it goes to voicemail, is read out on an 8:40 am callback, re-keyed at 10:15 and ships the next afternoon; through a self-service portal the buyer logs in, reorders 40 at their account price by 9:07 pm and it ships first thing",
    },
    {
      src: `${SELFSERVE_IMG}/phone-orders-bottleneck.webp`,
      name: "Every order needs a person",
      alt: "Orders a day growing from 40 to 200 over five years with order-desk staff growing from 1 to 5, beside four problems: a 40-unit order entered as 14, pricing kept in one rep's spreadsheet, no ordering outside 8 to 6, and hold, voicemail and phone tag",
      caption: "Why phone and email ordering becomes a bottleneck. Illustrative example.",
    },
    {
      src: `${SELFSERVE_IMG}/route-orders-by-type.webp`,
      name: "Let each order find its channel",
      alt: "Of 100 orders in a week, 52 repeat orders of known SKUs and 16 standard catalogue items flow to a self-service portal, while first-time customers, custom specifications, large strategic orders and customers who prefer to call, 32 in all, go to reps by phone and email",
      caption: "Self-service is a choice, not a replacement. Illustrative example.",
    },
    {
      src: `${SELFSERVE_IMG}/self-service-candidates.webp`,
      name: "Start where orders are frequent and simple",
      alt: "A frequency-by-complexity matrix with repeat orders of known SKUs, established accounts with agreed pricing and standard catalogue items in the start-here zone, and first-time customers, custom specifications and negotiated large orders kept assisted for now",
      caption: "Step 1: identify good self-service candidates.",
    },
    {
      src: `${SELFSERVE_IMG}/live-price-and-stock-usd.webp`,
      name: "Show the buyer what they would have phoned to ask",
      alt: "A static March price list with an out-of-date price and 'call to confirm' stock, beside a portal view of a bearing showing the buyer's tier 2 price, volume breaks, live stock in Pune and Chennai, stock in transit, same-day shipping and a reorder button",
      caption: "Step 2: make pricing and availability visible. Illustrative example.",
    },
    {
      src: `${SELFSERVE_IMG}/same-sku-different-prices-usd.webp`,
      name: "One product, a different price for each account",
      alt: "The same bearing shown at $22.00 to a guest paying by card, $16.90 on Net 30 to a tier 2 account and $15.40 on Net 60 to an annual-contract account",
      caption: "Step 3: preserve account-specific pricing and terms. Illustrative example.",
    },
    {
      src: `${SELFSERVE_IMG}/gradual-rollout.webp`,
      name: "Add self-service in waves, and let adoption decide",
      alt: "Routine reorders placed online rising to 22%, 41% and 58% across three rollout waves inviting 18, 45 and 120 accounts, each wave expanding only if adoption grows, with phone and email open throughout",
      caption: "Step 4: roll out gradually. Illustrative rollout.",
    },
    {
      src: `${SELFSERVE_IMG}/rep-time-shifts.webp`,
      name: "Same team, time spent where a conversation matters",
      alt: "Rep time before self-service, 60% on routine reorders, and after, 15%, with time on new accounts, complex specifications, large strategic orders and customers who prefer to call all rising",
      caption: "Step 5: keep the relationship for what needs it. Illustrative split.",
    },
    {
      src: `${SELFSERVE_IMG}/nova-core-two-paths-usd.webp`,
      name: "Two ways to order, one platform behind them",
      alt: "A Nova Core self-service portal reorder at tier 2 price with live stock, and a custom kit negotiated through the AI Quote Engine and Digital Sales Room, both landing in one order management list tagged by channel",
      caption: "How Nova Core supports the transition. Illustrative example.",
    },
  ],
  toc: [
    { id: "bottleneck", label: "Why it's a bottleneck" },
    { id: "replace", label: "What to replace" },
    { id: "candidates", label: "1. Pick candidates" },
    { id: "visibility", label: "2. Show price and stock" },
    { id: "account-pricing", label: "3. Account pricing" },
    { id: "rollout", label: "4. Roll out gradually" },
    { id: "relationship", label: "5. Keep the relationship" },
    { id: "nova-core", label: "How Nova Core helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Let repeat buyers reorder online",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Add self-service without losing the relationship",
    text: "Account pricing, live stock and reorders in a portal, with quoting for complex orders on the same platform. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to move from phone and email orders to self-service",
    description: "Pick the right orders, show live account pricing and stock, roll out gradually and refocus rep time.",
    steps: [
      { id: "candidates", name: "Identify self-service candidates", text: "Start with repeat orders of known SKUs, standard catalogue items and accounts with agreed pricing.", image: 3 },
      { id: "visibility", name: "Show pricing and availability", text: "Give buyers their current price, available stock and lead time without a phone call.", image: 4 },
      { id: "account-pricing", name: "Preserve account pricing and terms", text: "Show each logged-in buyer their own tier, volume breaks and payment terms.", image: 5 },
      { id: "rollout", name: "Roll out gradually", text: "Start with high-frequency, low-complexity accounts, keep phone and email open and expand where adoption grows.", image: 6 },
      { id: "relationship", name: "Keep the relationship for what needs it", text: "Move rep time to new accounts, complex specifications and large strategic orders.", image: 7 },
    ],
  },
  glossary: {
    name: "Self-service ordering terms",
    about: ["self-service-portal", "account-specific-pricing"],
    mentions: ["repeat-order", "assisted-ordering", "real-time-inventory"],
    terms: [
      { id: "self-service-portal", name: "Self-service portal", description: "A logged-in site where B2B buyers check prices and stock and place orders without contacting a rep." },
      { id: "account-specific-pricing", name: "Account-specific pricing", description: "Prices and terms that depend on the logged-in customer's tier, volume breaks or contract." },
      { id: "repeat-order", name: "Repeat order", description: "A reorder of a SKU the customer has bought before, where quantity and timing are the main variables." },
      { id: "assisted-ordering", name: "Assisted ordering", description: "Orders placed with a rep's help by phone, email or quote, for complex or negotiated purchases." },
      { id: "real-time-inventory", name: "Real-time inventory", description: "Stock levels updated as orders and receipts happen, shown per warehouse." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/nova-core",
    description:
      "A self-service customer portal with account-specific pricing and live inventory, alongside the AI Quote Engine and Digital Sales Room, sharing one order management system.",
  },
};

const REPEAT = "how-to-price-fasteners-and-mro-parts-for-repeat-b2b-buyers";
const REPEAT_IMG = `/blog/${REPEAT}`;

const repeatPricingGuide: BlogGuide = {
  seoTitle: "How to Price Fasteners and MRO Parts for Repeat B2B Buyers | Buyience",
  metaDescription:
    "Repeat-buyer pricing for fastener and MRO distributors: price what the relationship is worth, build tiers with volume breaks on top, scope standing agreements and stop margin drift.",
  dek: "Repeat business deserves a pricing policy, not a habit. How to build tiers, standing prices and reviews that reward real relationship value without letting prices drift.",
  updatedAt: "2026-12-22",
  articleSection: "Pricing & Margin",
  tags: ["Repeat-buyer pricing", "Fastener distribution", "Margin control"],
  keywords: [
    "repeat buyer pricing",
    "MRO pricing",
    "fastener pricing",
    "customer tier pricing",
    "volume breaks",
    "standing price agreement",
    "price drift",
    "margin floor",
    "B2B loyalty discount",
    "pricing review",
  ],
  audience: "Fastener, bearing and MRO distributors, pricing and sales leads",
  wordCount: 1600,
  timeRequired: "PT8M",
  images: [
    {
      src: `${REPEAT_IMG}/repeat-pricing-by-habit-usd.webp`,
      name: "Repeat business deserves a pricing policy, not a habit",
      alt: "Twelve monthly reorders of 200 Bearing 6205-2RS by one customer, handled by three reps, with the price charged sliding from the $16.42 Tier 2 price to $15.00 by December, $1.42 a unit below tier",
    },
    {
      src: `${REPEAT_IMG}/what-repeat-is-worth.webp`,
      name: "Price the value, not the years",
      alt: "A crossed-out 'loyal for years, give them 10%' beside four measurable values of a repeat customer: lower acquisition cost, predictable demand, lower credit risk from a payment history, and consolidated shipments",
      caption: "Separate what a repeat relationship is actually worth. Illustrative example.",
    },
    {
      src: `${REPEAT_IMG}/tiers-from-criteria-usd.webp`,
      name: "Tiers move on numbers, not feelings",
      alt: "Standard, Tier 2 at 4% off and Tier 3 at 7% off defined by 12-month volume, orders a year, payment history and relationship length, with a review moving one customer up, one down and leaving one unchanged",
      caption: "Build repeat pricing as tiers. Illustrative criteria and discounts.",
    },
    {
      src: `${REPEAT_IMG}/tier-and-volume-layers-usd.webp`,
      name: "Tier sets the baseline. Volume breaks still apply on top.",
      alt: "A tier-by-volume price grid for a bearing listed at $18.00, where two Tier 2 customers pay $16.42 at 100 to 499 units and $15.55 at 500 or more, the $0.87 gap coming from the volume break",
      caption: "Combine tier pricing with volume breaks. Illustrative example.",
    },
    {
      src: `${REPEAT_IMG}/standing-agreement-scope-usd.webp`,
      name: "A standing price for the pattern, and only the pattern",
      alt: "A standing agreement of $15.90 for 150 to 250 bearings a month covering twelve monthly orders of 200, while a different product and a one-off order of 900 fall outside it and are priced through tier and volume pricing",
      caption: "Keep standing agreements scoped. Illustrative example.",
    },
    {
      src: `${REPEAT_IMG}/standing-price-needs-review-usd.webp`,
      name: "A price locked a year ago can end up below cost",
      alt: "A standing price fixed at $15.90 while landed cost rises from $13.20 to $16.08 over twelve months, margin falling from 17% to 8% at the six-month review and to minus 1% if never reviewed",
      caption: "Build in a review for standing agreements. Illustrative cost trend.",
    },
    {
      src: `${REPEAT_IMG}/exceptions-become-baseline-usd.webp`,
      name: "One-time exceptions quietly become the price",
      alt: "A Tier 2 price of $16.42 stepping down through a goodwill price, a matched price and an unapproved 'bit better' price to an effective $15.60 that nobody decided, below a $15.80 margin floor, beside guards: a floor, approval below tier and review of what is charged",
      caption: "Avoid the drift that erodes margin. Illustrative example.",
    },
    {
      src: `${REPEAT_IMG}/annual-pricing-review-usd.webp`,
      name: "Review tiers and real prices at least once a year",
      alt: "An annual review table comparing tier price with average price charged, 12-month volume and payments for five customers, with decisions to reset one to tier price, move one up, move one down and leave two unchanged",
      caption: "Renewing and reviewing repeat-buyer pricing. Illustrative review.",
    },
    {
      src: `${REPEAT_IMG}/nova-core-repeat-pricing-usd.webp`,
      name: "The right repeat price on every line, every time",
      alt: "A Nova Core quote line resolving list price, Tier 2, a volume break and a standing agreement to $15.90 with a margin floor check, beside price history flagging one customer's drift",
      caption: "How Nova Core supports repeat-buyer pricing. Illustrative example.",
    },
  ],
  toc: [
    { id: "value", label: "What repeat is worth" },
    { id: "tiers", label: "Build tiers" },
    { id: "recurring", label: "Recurring orders" },
    { id: "drift", label: "Avoid drift" },
    { id: "review", label: "Review pricing" },
    { id: "nova-core", label: "How Nova Core helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Price repeat buyers consistently",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Turn repeat pricing into a policy",
    text: "Tier, volume and standing prices resolved on every quote line, with margin floors and price tracking. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Repeat-buyer pricing terms",
    about: ["customer-tier", "standing-price-agreement"],
    mentions: ["volume-break", "margin-floor", "effective-price"],
    terms: [
      { id: "customer-tier", name: "Customer tier", description: "A pricing level assigned from measurable criteria such as 12-month volume, order frequency, payment history and tenure." },
      { id: "standing-price-agreement", name: "Standing price agreement", description: "A pre-agreed price for a specific recurring SKU and quantity pattern, reviewed on a set schedule." },
      { id: "volume-break", name: "Volume break", description: "A lower unit price that applies once an order reaches a quantity threshold." },
      { id: "margin-floor", name: "Margin floor", description: "The minimum margin any price or exception has to clear before it can be offered." },
      { id: "effective-price", name: "Effective price", description: "What a customer is actually charged in practice, as opposed to the price set by policy." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/pricing-and-margin-control",
    description:
      "Resolves customer-tier pricing, volume breaks and standing rates on each quote line, enforces margin floors and tracks every price charged.",
  },
};

const TURNAROUND = "quote-turnaround-time-the-metric-fastener-distributors-ignore";
const TURNAROUND_IMG = `/blog/${TURNAROUND}`;

const turnaroundGuide: BlogGuide = {
  seoTitle: "Quote Turnaround Time: The Metric Fastener Distributors Ignore | Buyience",
  metaDescription:
    "Why quote turnaround time drives win rate in fastener and MRO distribution, how to measure it properly, what benchmark to set, where the time goes and what actually shortens it.",
  dek: "Buyers often order from the first credible quote. How to measure turnaround from request to inbox, set targets by complexity and remove the waits that make up most of the time.",
  updatedAt: "2026-12-22",
  articleSection: "Quoting",
  tags: ["Quote turnaround", "Fastener distribution", "Sales metrics"],
  keywords: [
    "quote turnaround time",
    "quote response time",
    "fastener distributor",
    "MRO quoting",
    "win rate",
    "RFQ response",
    "quoting benchmark",
    "quote approval",
    "automated pricing",
    "AI quote engine",
  ],
  audience: "Fastener, industrial supply and MRO distributors, sales and operations leads",
  wordCount: 1680,
  timeRequired: "PT8M",
  images: [
    {
      src: `${TURNAROUND_IMG}/first-credible-quote-wins-usd.webp`,
      name: "The first credible quote usually wins",
      alt: "One RFQ for 2,000 M12 hex bolts sent to three suppliers: Supplier A quotes $6.85 in 2.5 hours and gets the order at 14:20, while a $6.78 quote at 16:52 and a $6.62 quote three days later both arrive after the PO",
    },
    {
      src: `${TURNAROUND_IMG}/win-rate-by-turnaround.webp`,
      name: "Turnaround time is an input into win rate",
      alt: "Share of quotes won falling from 46% for quotes sent within 4 hours to 6% for quotes taking 4 or more days, beside a waiting production line, a part available from three suppliers and the first credible quote",
      caption: "Why quote speed matters in fastener and MRO distribution. Illustrative win rates.",
    },
    {
      src: `${TURNAROUND_IMG}/start-and-stop-the-clock.webp`,
      name: "Start the clock at the request. Stop it at the buyer.",
      alt: "A quote timeline from request received at 09:12 to quote delivered at 16:52: the rep's 1 hour 20 minutes of drafting compared with the buyer's 7 hours 40 minute wait",
      caption: "How to measure quote turnaround time. Illustrative quote.",
    },
    {
      src: `${TURNAROUND_IMG}/distribution-not-average.webp`,
      name: "An average can look fine while a quarter of buyers wait",
      alt: "A histogram of 40 quotes where the 17.8-hour average looks under a day and the median is 5 hours, but 10 quotes, 25%, took longer than the 24-hour target",
      caption: "Track the distribution, not just the mean. Illustrative month of quotes.",
    },
    {
      src: `${TURNAROUND_IMG}/benchmark-by-complexity.webp`,
      name: "Set your own targets, one per kind of quote",
      alt: "Internal targets of same day for simple quotes, 24 hours for standard multi-line quotes and 72 hours for complex or custom quotes, with each segment's median and share missing target",
      caption: "What a reasonable benchmark looks like. Illustrative targets and results.",
    },
    {
      src: `${TURNAROUND_IMG}/where-the-time-goes.webp`,
      name: "No step looks broken. Together they take a working day.",
      alt: "One 7 hour 40 minute quote broken into 2 hours 18 minutes in the inbox, 45 minutes checking pricing, 35 minutes checking stock, 3 hours 5 minutes waiting for approval and 57 minutes formatting and sending",
      caption: "Where the time actually goes. Illustrative quote.",
    },
    {
      src: `${TURNAROUND_IMG}/what-moves-the-needle.webp`,
      name: "Take the manual steps out, not the effort",
      alt: "The same quote before and after automating pricing, live stock, approvals within pricing rules and quote formatting, falling from 7 hours 40 minutes to 2 hours 21 minutes with inbox waiting left untouched",
      caption: "What actually moves the needle. Illustrative example.",
    },
    {
      src: `${TURNAROUND_IMG}/review-turnaround-regularly.webp`,
      name: "Left alone, turnaround drifts back",
      alt: "Median time to quote falling from about 7.5 hours to 2.3 hours after fixes in April, drifting back to 4.6 hours by October while nobody reviewed it, then recovering when a monthly review restarts",
      caption: "Measure and review it regularly. Illustrative trend.",
    },
    {
      src: `${TURNAROUND_IMG}/nova-core-quote-in-seconds-usd.webp`,
      name: "A complete quote while the buyer is still deciding",
      alt: "A Nova Core AI Quote Engine quote for bolts, nuts and washers with tier, volume and contract prices resolved per line, stock checked across two warehouses and the margin floor passed with no approval needed",
      caption: "How Nova Core helps. Illustrative example.",
    },
  ],
  toc: [
    { id: "speed", label: "Why speed matters" },
    { id: "measure", label: "How to measure it" },
    { id: "benchmark", label: "Set a benchmark" },
    { id: "time", label: "Where time goes" },
    { id: "needle", label: "What moves the needle" },
    { id: "nova-core", label: "How Nova Core helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Quote while the buyer is still deciding",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Cut quote turnaround without asking reps to rush",
    text: "Automatic pricing, live stock, rule-based approvals and instant quote documents. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Quote turnaround terms",
    about: ["quote-turnaround-time", "turnaround-benchmark"],
    mentions: ["median-turnaround", "approval-threshold", "rfq"],
    terms: [
      { id: "quote-turnaround-time", name: "Quote turnaround time", description: "The time from a customer's quote request being received to the quote being delivered to them." },
      { id: "turnaround-benchmark", name: "Turnaround benchmark", description: "An internal target window for delivering quotes, set separately for simple and complex requests." },
      { id: "median-turnaround", name: "Median turnaround", description: "The middle quote's turnaround time, less distorted by a few very fast or very slow quotes than the average." },
      { id: "approval-threshold", name: "Approval threshold", description: "The pricing rule a quote must stay within to go out without a manager's sign-off." },
      { id: "rfq", name: "RFQ", description: "Request for quotation: a buyer's request for price and availability, often sent to several suppliers at once." },
    ],
  },
  product: {
    name: "Buyience AI Quote Engine",
    url: "/ai-quote-engine",
    description:
      "Resolves tiered, volume and contract pricing per line, pulls live inventory across warehouses, routes only genuine exceptions for approval and generates the formatted quote in seconds.",
  },
};

const VOLDISC = "volume-discount-structures-that-actually-protect-your-margin";
const VOLDISC_IMG = `/blog/${VOLDISC}`;

const volumeDiscountGuide: BlogGuide = {
  seoTitle: "Volume Discount Structures That Protect Your Margin | Buyience",
  metaDescription:
    "A six-step guide for fastener and MRO distributors: set the margin floor, model real cost-to-serve savings, place break points on real order sizes, define tier stacking, add negotiation guardrails and review against costs.",
  dek: "A discount that looks reasonable on a price sheet can still lose money. How to size volume breaks against real costs and keep them intact through negotiations.",
  updatedAt: "2026-12-22",
  articleSection: "Pricing & Margin",
  tags: ["Volume discounts", "Margin floor", "Fastener distribution"],
  keywords: [
    "volume discount structure",
    "volume break pricing",
    "margin floor",
    "cost to serve",
    "landed cost",
    "break points",
    "tiered pricing",
    "discount stacking",
    "discount approval",
    "MRO pricing",
  ],
  audience: "Fastener, industrial supply and MRO distributors, pricing and sales leads",
  wordCount: 1690,
  timeRequired: "PT8M",
  images: [
    {
      src: `${VOLDISC_IMG}/round-number-discount-usd.webp`,
      name: "A discount that sounds right can still lose money",
      alt: "A price sheet offering 10% off 1,000 or more bolts at $9.00, below the $9.15 margin floor price for a 1,000-unit order that costs $8.05 a bolt to serve, giving a 10.6% margin against a 12% floor",
    },
    {
      src: `${VOLDISC_IMG}/volume-saves-some-costs-usd.webp`,
      name: "Volume cuts some costs, not all of them",
      alt: "Cost to serve per bolt falling from $8.65 on a 250-unit order to $8.05 on a 1,000-unit order as freight and fixed order costs shrink while base cost stays at $7.50, a $0.60 saving against a $1.00 discount",
      caption: "The mistake most volume discount structures make. Illustrative example.",
    },
    {
      src: `${VOLDISC_IMG}/margin-floor-build-up-usd.webp`,
      name: "Build the floor first. Then set the breaks.",
      alt: "A floor price of $9.15 built from $7.50 base cost, $0.40 freight and handling, $0.15 fixed order costs and $1.10 minimum margin, beside minimum margins set by product category",
      caption: "Step 1: Know your true margin floor. Illustrative costs.",
    },
    {
      src: `${VOLDISC_IMG}/supportable-discount-by-sku.webp`,
      name: "Each SKU supports its own discount curve",
      alt: "The deepest discount that clears a 12% floor rising from 1.7% to 9.4% with order size for a bolt with high fixed per-order costs, but only from 1.5% to 3.0% for a stainless bolt with mostly per-unit costs, against one flat curve for all SKUs",
      caption: "Step 2: Model what volume actually saves you. Illustrative costs.",
    },
    {
      src: `${VOLDISC_IMG}/breaks-around-real-orders.webp`,
      name: "Put the breaks where orders actually cluster",
      alt: "A histogram of 196 orders by size where a break at 100 is reached by 96% of orders, a break at 2,500 by 3%, and breaks at 500 and 1,000 by 43% and 24%",
      caption: "Step 3: Set break points around real order-size patterns. Illustrative order history.",
    },
    {
      src: `${VOLDISC_IMG}/tier-and-volume-rule-usd.webp`,
      name: "Write the stacking rule down before a rep improvises it",
      alt: "A Preferred-tier customer ordering 1,000 bolts priced three ways: stacking both discounts gives $9.02 below the floor, better of the two gives $9.40, and a combined ceiling stops at the $9.15 floor",
      caption: "Step 4: Decide how volume breaks interact with customer tiers. Illustrative example.",
    },
    {
      src: `${VOLDISC_IMG}/negotiation-guardrail-usd.webp`,
      name: "Below the floor, the quote waits for approval",
      alt: "A buyer's request for 12% off, $8.80 against a $9.15 floor, routed to the sales manager for approval, beside exception requests by break point showing 11 of 14 granted at the 1,000+ break",
      caption: "Step 5: Build in negotiation guardrails. Illustrative example.",
    },
    {
      src: `${VOLDISC_IMG}/review-against-cost-data-usd.webp`,
      name: "A break set once slips under the floor",
      alt: "A $9.40 break price held for three years while cost to serve rises from $8.05 to $8.55 and the floor price from $9.15 to $9.72, margin falling from 14.4% to 9.0%",
      caption: "Step 6: Revisit the structure against real cost data. Illustrative cost trend.",
    },
    {
      src: `${VOLDISC_IMG}/paper-vs-quoted.webp`,
      name: "The sheet says 6%. The quotes say something else.",
      alt: "Discounts actually quoted on thirty 1,000-plus orders spread from 6% to 14%, with 10 below the 8.5% floor and 3 agreed by phone and never recorded",
      caption: "Where this breaks down without a system. Illustrative quarter.",
    },
    {
      src: `${VOLDISC_IMG}/nova-core-floor-on-every-line-usd.webp`,
      name: "The floor follows every quote line",
      alt: "A Nova Core quote line applying a 6% volume break under a better-of tier rule, with a negotiated $8.80 request below the $9.15 floor routed for approval, beside a Digital Sales Room conversation holding $9.40",
      caption: "How Nova Core handles this. Illustrative example.",
    },
  ],
  toc: [
    { id: "mistake", label: "The common mistake" },
    { id: "floor", label: "1. Margin floor" },
    { id: "savings", label: "2. Model savings" },
    { id: "break-points", label: "3. Break points" },
    { id: "tiers", label: "4. Tier interaction" },
    { id: "guardrails", label: "5. Guardrails" },
    { id: "review", label: "6. Review costs" },
    { id: "breaks-down", label: "Without a system" },
    { id: "nova-core", label: "How Nova Core helps" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Enforce margin floors on every quote",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Keep volume discounts above the floor",
    text: "Line-level margin floors across volume breaks, tiers and negotiated exceptions, with approval routing. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  howTo: {
    name: "How to build a volume discount structure that protects margin",
    description: "Set the floor, model savings, place breaks on real order sizes, define tier stacking, add guardrails and review against costs.",
    steps: [
      { id: "floor", name: "Know your true margin floor", text: "Include landed cost, fixed costs that don't scale down and your minimum healthy margin, per category.", image: 2 },
      { id: "savings", name: "Model what volume actually saves", text: "Quantify freight, picking and fixed per-order savings at each order size, SKU by SKU.", image: 3 },
      { id: "break-points", name: "Set break points on real order sizes", text: "Place breaks where orders cluster so they reward larger commitments without lowering the base price.", image: 4 },
      { id: "tiers", name: "Decide how breaks and tiers combine", text: "Choose stacking, better-of or a combined ceiling, and write it down.", image: 5 },
      { id: "guardrails", name: "Build in negotiation guardrails", text: "Route anything below the floor for approval and track exceptions by break point.", image: 6 },
      { id: "review", name: "Review against current costs", text: "Revisit breaks and depths at least annually, or when freight or supplier costs move.", image: 7 },
    ],
  },
  glossary: {
    name: "Volume discount terms",
    about: ["volume-break", "margin-floor"],
    mentions: ["cost-to-serve", "landed-cost", "discount-stacking"],
    terms: [
      { id: "volume-break", name: "Volume break", description: "A quantity threshold at which a lower unit price applies." },
      { id: "margin-floor", name: "Margin floor", description: "The minimum margin a price must clear, below which a discount needs approval." },
      { id: "cost-to-serve", name: "Cost to serve", description: "The full cost of fulfilling an order per unit, including freight, handling and per-order costs." },
      { id: "landed-cost", name: "Landed cost", description: "The unit cost from the supplier plus freight and handling to get it into stock." },
      { id: "discount-stacking", name: "Discount stacking", description: "Applying a customer-tier discount and a volume discount together on the same line." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/pricing-and-margin-control",
    description:
      "Enforces margin floors on every quote line across volume breaks, customer tiers and negotiated exceptions, routes below-floor quotes for approval and shows deal position live in the Digital Sales Room.",
  },
};

const MANUAL_MARGIN = "how-fastener-distributors-can-stop-losing-margin-on-manual-quotes";
const MANUAL_MARGIN_IMG = `/blog/${MANUAL_MARGIN}`;

const manualMarginGuide: BlogGuide = {
  seoTitle: "How Fastener Distributors Can Stop Losing Margin on Manual Quotes | Buyience",
  metaDescription:
    "Where manual quoting leaks margin for fastener and MRO distributors, a five-question self-audit, why generic tools struggle, and what a governed quoting process looks like.",
  dek: "Manual quoting doesn't fail loudly. How stale prices, inconsistent discounts and an invisible floor drain margin, and how a governed quoting process stops it.",
  updatedAt: "2026-12-22",
  articleSection: "Pricing & Margin",
  tags: ["Margin protection", "Fastener distribution", "Quoting"],
  keywords: [
    "fastener distributor quoting",
    "manual quotes",
    "margin leakage",
    "margin floor",
    "MRO pricing",
    "tiered pricing",
    "contract pricing",
    "quote approval workflow",
    "price history",
    "AI quote engine",
  ],
  audience: "Fastener, industrial supply and MRO distributors, owners and sales leads",
  wordCount: 1760,
  timeRequired: "PT9M",
  images: [
    {
      src: `${MANUAL_MARGIN_IMG}/margin-leaks-quote-by-quote.webp`,
      name: "Manual quoting doesn't fail loudly. It leaks.",
      alt: "A quarter's gross margin falling from an intended 22.0% to 18.0% through stale list prices, inconsistent discounting and deals below the floor, beside quotes lost to faster competitors",
    },
    {
      src: `${MANUAL_MARGIN_IMG}/two-reps-two-prices-usd.webp`,
      name: "Same customer, same bolt, same month, two prices",
      alt: "Against a current Tier 2 price of $5.60 and a $5.34 floor, one rep quotes $5.40 from last quarter's price sheet and another quotes $5.05 after an unrecorded 10% discount, a 6.9% margin below the 12% floor",
      caption: "Where the margin actually leaks. Illustrative example.",
    },
    {
      src: `${MANUAL_MARGIN_IMG}/quote-time-opportunity-cost.webp`,
      name: "Five hours to quote twelve lines",
      alt: "A 12-line quote built by hand at 25 minutes a line, sent at 14:30 while a competitor's quote arrived at 11:00, with the per-line steps of checking cost, applying the tier, adjusting for volume, formatting and sending",
      caption: "Time cost that becomes an opportunity cost. Illustrative example.",
    },
    {
      src: `${MANUAL_MARGIN_IMG}/quote-self-audit.webp`,
      name: "Pull your last 25 quotes and check",
      alt: "An audit of 25 quotes: 17 used consistent pricing logic, 14 used current cost data, 4 of 11 below-tier discounts had a recorded approval and 21 stayed above the floor, with a median build time of 2 hours 40 minutes",
      caption: "A quick self-audit. Illustrative audit.",
    },
    {
      src: `${MANUAL_MARGIN_IMG}/line-level-pricing-usd.webp`,
      name: "One blanket discount can't price a fastener order",
      alt: "Three lines on one order priced by a generic 8% blanket discount, which goes below the floor on one line, gives away margin on another and ignores a contract rate, compared with prices resolved per line",
      caption: "Why fastener distribution is a hard case for generic tools. Illustrative example.",
    },
    {
      src: `${MANUAL_MARGIN_IMG}/built-for-fastener-complexity.webp`,
      name: "Thousands of variants, and approvals in minutes",
      alt: "One hex bolt family multiplying to 6,720 SKUs across diameters, lengths, materials, finishes and grades, beside an exception approval taking 2 days by email and 20 minutes when routed in the quote",
      caption: "What handling complexity well requires. Illustrative catalogue and timings.",
    },
    {
      src: `${MANUAL_MARGIN_IMG}/governed-quote-flow-usd.webp`,
      name: "From a manual task to a governed process",
      alt: "A governed quoting flow from one price book through automatic pricing rules and a system-enforced floor to a sent quote and a saved record, contrasted with spreadsheets, recalculation and floors found after shipping",
      caption: "What a structured quoting process looks like. Illustrative example.",
    },
    {
      src: `${MANUAL_MARGIN_IMG}/quote-price-history-usd.webp`,
      name: "Price questions answered in seconds",
      alt: "Six months of prices quoted to one customer for a bolt, each with its reason and who set it, letting a rep explain a $0.15 increase from a zinc surcharge within seconds",
      caption: "A record of what was actually quoted. Illustrative example.",
    },
    {
      src: `${MANUAL_MARGIN_IMG}/nova-core-governed-quoting-usd.webp`,
      name: "Governed pricing on every quote, from one platform",
      alt: "A Nova Core AI Quote Engine quote with tier, volume-break and contract lines all above the floor, beside Buyience product benchmarks of 80 to 90% faster quoting and 95%+ pricing accuracy and modules for inventory, portal, net terms and the Digital Sales Room",
      caption: "What Buyience does for fastener and MRO distributors. Illustrative quote.",
    },
  ],
  toc: [
    { id: "leaks", label: "Where margin leaks" },
    { id: "self-audit", label: "Self-audit" },
    { id: "generic-tools", label: "Why generic tools fall short" },
    { id: "structured", label: "A structured process" },
    { id: "nova-core", label: "What Buyience does" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Stop margin leaking from quotes",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Turn quoting into a governed process",
    text: "Line-level tier, volume and contract pricing, a system-enforced margin floor and a full quote history. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Quoting and margin terms",
    about: ["margin-leakage", "governed-quoting"],
    mentions: ["margin-floor", "line-level-pricing", "price-book"],
    terms: [
      { id: "margin-leakage", name: "Margin leakage", description: "Margin lost through small, repeated gaps between intended pricing and what is actually quoted." },
      { id: "governed-quoting", name: "Governed quoting", description: "A quoting process where pricing rules, margin floors and approvals are applied by the system and every quote is recorded." },
      { id: "margin-floor", name: "Margin floor", description: "The minimum margin a quote line must clear before it can be sent without approval." },
      { id: "line-level-pricing", name: "Line-level pricing", description: "Resolving each quote line's price on its own from customer, volume and contract rules." },
      { id: "price-book", name: "Price book", description: "The single, current source of list prices and costs used by every quote." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/pricing-and-margin-control",
    description:
      "The AI Quote Engine resolves customer-specific, tiered, volume and contract pricing per line with margin protection on every quote, alongside multi-warehouse inventory, a self-service portal, net terms and the Digital Sales Room.",
  },
};

const Q2O = "how-distributors-can-automate-quote-to-order-processes-2026-playbook";
const Q2O_IMG = `/blog/${Q2O}`;

const quoteToOrderGuide: BlogGuide = {
  seoTitle: "How Distributors Can Automate Quote-to-Order (2026 Playbook) | Buyience",
  metaDescription:
    "What manual quote-to-order work really costs distributors, why the chain of handoffs resists manual fixes, and what end-to-end automation from inbox to ERP looks like.",
  dek: "Where the quote-to-order gap drains hours, margin and deals, why it's hard to fix by hand, and how to automate it from inbound request to booked order.",
  updatedAt: "2026-12-22",
  articleSection: "Order Management",
  tags: ["Quote-to-order", "Order automation", "Distribution"],
  keywords: [
    "quote-to-order automation",
    "quote to order process",
    "manual order entry",
    "order processing automation",
    "straight-through processing",
    "approval routing",
    "AI quote generation",
    "distributor order entry",
    "ERP order entry",
    "CSR productivity",
  ],
  audience: "Wholesale and industrial distributors, owners, sales and customer service leads",
  wordCount: 2050,
  timeRequired: "PT11M",
  images: [
    {
      src: `${Q2O_IMG}/agreed-but-still-typing.webp`,
      name: "The order is agreed. Someone is still typing it.",
      alt: "An agreed 100-line purchase order from a plumbing customer being retyped by one person into an ERP sales order, 38 lines in after an hour and a half",
    },
    {
      src: `${Q2O_IMG}/where-the-day-goes.webp`,
      name: "Most of the working day goes on typing",
      alt: "Two clock faces: an inside sales rep spending up to 80% of the day quoting and a customer service rep spending at least half the day on order entry and quoting, beside the work they were hired for",
      caption: "Your salespeople aren't selling. Industry estimates as quoted in the article.",
    },
    {
      src: `${Q2O_IMG}/the-receipt-for-one-order.webp`,
      name: "The receipt nobody prints for a typed order",
      alt: "A receipt for manually entering one 100-line PO: 60–90 minutes, $30–100 of labour, 1–2% of entries mistyped at about $75 per error, beside 1 in 20 POs matching first time and 39 in 100 invoices containing errors",
      caption: "Every order carries a real cost. Industry estimates as quoted in the article.",
    },
    {
      src: `${Q2O_IMG}/first-answer-wins.webp`,
      name: "The contractor buys from whoever answers first",
      alt: "A 150-line RFQ racing down two lanes: a competitor's quote reaching the contractor in minutes while your rep is still retyping line 41, and the contractor saying they already ordered elsewhere",
      caption: "Speed decides who wins the deal. Illustrative example.",
    },
    {
      src: `${Q2O_IMG}/you-cant-hire-your-way-out.webp`,
      name: "Another CSR for every volume jump stops working",
      alt: "Five years of rising order volume, each year needing another CSR desk while the stack of margin left per order shrinks, with 40+ minutes of loaded labour per extra order",
      caption: "The math that used to work is broken. Illustrative example.",
    },
    {
      src: `${Q2O_IMG}/seven-handoffs.webp`,
      name: "Seven handoffs before an order is booked",
      alt: "A winding road with seven stops from request to ERP: match part numbers, look up contract price, confirm stock, check configuration, chase approval and key into the ERP, with hazards for wrong parts, stalls and competitors",
      caption: "Why the process is hard to fix by hand. Illustrative example.",
    },
    {
      src: `${Q2O_IMG}/the-sorting-machine.webp`,
      name: "Clean orders flow through. People see exceptions.",
      alt: "Email, PDF, spreadsheet, portal and phone requests feeding a quote-to-order engine that captures, prices and routes them, sending clean orders straight to the ERP and only exceptions to a person",
      caption: "End-to-end automation. Benchmarks as quoted in the article.",
    },
    {
      src: `${Q2O_IMG}/one-line-from-request-to-delivery-usd.webp`,
      name: "One line from request to delivery",
      alt: "A metro map of Buyience: AI Quote Engine with win probability and a margin floor, Digital Sales Room negotiation, order booked without re-keying, orders and inventory, a 24/7 storefront branch and automated follow-ups",
      caption: "Buyience for distributors. Illustrative example.",
    },
    {
      src: `${Q2O_IMG}/days-not-months.webp`,
      name: "From signup to selling in days, not months",
      alt: "Nine month pages of a traditional B2B software project with consultants beside one week with Buyience: sign up with a store ready in under 10 minutes, import products, then selling",
      caption: "Handling the 'huge project' objection. Illustrative example.",
    },
  ],
  toc: [
    { id: "real-cost", label: "The real cost" },
    { id: "why-hard", label: "Why it's hard to fix" },
    { id: "end-to-end", label: "End-to-end automation" },
    { id: "buyience", label: "How Buyience does it" },
    { id: "objection", label: "Is it a huge project?" },
    { id: "bottom-line", label: "The bottom line" },
  ],
  sideCta: {
    title: "Stop retyping agreed orders",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Automate quote-to-order end to end",
    text: "Capture any format, price on your rules, route approvals and book clean orders with no one typing. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Quote-to-order terms",
    about: ["quote-to-order", "straight-through-processing"],
    mentions: ["approval-routing", "order-entry", "exception-handling"],
    terms: [
      { id: "quote-to-order", name: "Quote-to-order", description: "Every step from a customer's price request to a booked order in the ERP." },
      { id: "straight-through-processing", name: "Straight-through processing", description: "Orders that pass every rule and post to the ERP with no one typing or reviewing them." },
      { id: "approval-routing", name: "Approval routing", description: "Sending discounts or margins past set thresholds to the right approver automatically, with a logged decision." },
      { id: "order-entry", name: "Manual order entry", description: "Re-keying an order from an email, PDF or call into the ERP by hand." },
      { id: "exception-handling", name: "Exception handling", description: "People reviewing only the orders a system flags, such as missing fields or price mismatches." },
    ],
  },
  product: {
    name: "Buyience",
    url: "/ai-quote-engine",
    description:
      "AI Quote Engine, Digital Sales Room, B2B storefront, order and inventory management and smart automation on one platform, carrying a request from quote to booked order.",
  },
};

const MFG2026 = "why-manufacturers-need-a-modern-b2b-ecommerce-platform-in-2026";
const MFG2026_IMG = `/blog/${MFG2026}`;

const manufacturers2026Guide: BlogGuide = {
  seoTitle: "Why Manufacturers Need a Modern B2B Ecommerce Platform in 2026 | Buyience",
  metaDescription:
    "How B2B buying moved online, what manufacturer buyers now expect from a supplier's portal, why quoting by email loses deals, and what a modern B2B ecommerce platform does.",
  dek: "Buyers now research, shortlist and order online. What they expect from manufacturers, where the old setup fails, and how to close the gap in weeks.",
  updatedAt: "2026-12-22",
  articleSection: "B2B Platforms",
  tags: ["B2B ecommerce", "Manufacturers", "Self-service"],
  keywords: [
    "B2B ecommerce for manufacturers",
    "manufacturer ecommerce platform",
    "B2B buyer expectations",
    "self-service B2B ordering",
    "customer-specific pricing",
    "B2B storefront",
    "AI quote engine",
    "digital sales room",
    "B2B ecommerce 2026",
    "manufacturer digital sales",
  ],
  audience: "Small and mid-sized manufacturers, owners, sales and operations leads",
  wordCount: 2200,
  timeRequired: "PT11M",
  images: [
    {
      src: `${MFG2026_IMG}/the-quiet-switch-usd.webp`,
      name: "Buyers don't complain. They switch.",
      alt: "Buyers walking from a closed sales desk that says call us for pricing to a competitor's 24/7 portal showing their price, stock and a reorder button, with 44% of buyers willing to switch over a poor digital experience",
    },
    {
      src: `${MFG2026_IMG}/digital-is-the-main-channel.webp`,
      name: "Digital is now the biggest channel, not a side door",
      alt: "Two jars showing digital channels rising from 45% to 56% of US B2B revenue, a staircase of US B2B ecommerce sales from $2.297 trillion in 2024 to over $3 trillion by 2028, and manufacturing taking about one in four B2B ecommerce dollars",
      caption: "The market has already moved. Research figures as quoted in the article.",
    },
    {
      src: `${MFG2026_IMG}/four-in-five-arent-ready.webp`,
      name: "Four in five sellers aren't ready. That's your head start.",
      alt: "Five sellers on a starting line where only one is in position to sell online and the others are still on spreadsheets, phone orders, email quotes or waiting until next year, with 20% feeling prepared",
      caption: "The opening most manufacturers miss. Research figures as quoted in the article.",
    },
    {
      src: `${MFG2026_IMG}/the-shortlist-before-the-call.webp`,
      name: "Off the shortlist means out of the deal",
      alt: "A buying journey 60% complete before the first call to a vendor, beside a buyer's clipboard shortlist of four suppliers with online prices and portals and a crossed-out supplier that only says call for a quote",
      caption: "They've decided before they call. Research figures as quoted in the article.",
    },
    {
      src: `${MFG2026_IMG}/big-orders-without-a-call.webp`,
      name: "A $50,000 order, placed without a phone call",
      alt: "A self-service checkout for a $51,168 maintenance order with contract discount and Net 30 terms, a silent sales phone, and figures showing 97% of buyers would self-serve purchases over $50,000",
      caption: "They want to buy big without talking to you. Research figures as quoted in the article.",
    },
    {
      src: `${MFG2026_IMG}/their-price-their-stock-their-terms-usd.webp`,
      name: "Their price, their stock, their terms, without asking",
      alt: "A logged-in buyer's product page showing their contract and volume prices, 340 in stock at a named warehouse, Net 30 terms, one-click reorder, order history, invoices and delivery tracking",
      caption: "What buyers expect when they log in. Illustrative example.",
    },
    {
      src: `${MFG2026_IMG}/data-on-four-islands.webp`,
      name: "Four systems and nobody has the full picture",
      alt: "Customer history in email, pricing in spreadsheets, orders in accounting and inventory in another system shown as separate islands around a rep saying let me check and get back to you, beside 2–3 day quotes and pricing by feel",
      caption: "Why the old setup fails. Illustrative example.",
    },
    {
      src: `${MFG2026_IMG}/ai-builds-the-shortlist-usd.webp`,
      name: "The buyer asks an AI. Can it find your prices?",
      alt: "An AI assistant comparing three suppliers that publish prices and stock while skipping one with no public pricing, beside 89% of buyers using generative AI for research, 95% considering AI in the purchase and 62% pushed to pick AI solutions",
      caption: "AI is part of the buying decision. Research figures as quoted in the article.",
    },
    {
      src: `${MFG2026_IMG}/one-platform-around-the-factory.webp`,
      name: "Quoting, selling and stock, wired into one platform",
      alt: "A manufacturing business connected to Buyience Nova Core modules: AI Quote Engine, Digital Sales Room, B2B storefront, orders and inventory, and smart automation, with a store ready in under 10 minutes",
      caption: "Buyience Nova Core for manufacturers. Turnaround as stated by Buyience in the article.",
    },
    {
      src: `${MFG2026_IMG}/the-cost-of-waiting.webp`,
      name: "Every quarter you wait, the gap gets more expensive",
      alt: "An hourglass running down beside four costs of waiting: slower sales cycles, rising cost of sales, lost deals and customers who switch without saying why",
      caption: "The cost of waiting. Illustrative example.",
    },
  ],
  toc: [
    { id: "market", label: "The market has moved" },
    { id: "buyers", label: "Why buyers changed" },
    { id: "modern", label: "What modern means" },
    { id: "ai", label: "AI in the buying decision" },
    { id: "buyience", label: "How Buyience does it" },
    { id: "implementation", label: "Implementation time" },
    { id: "cost-of-waiting", label: "The cost of waiting" },
  ],
  sideCta: {
    title: "Be the easiest supplier to buy from",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Give your buyers a modern way to order",
    text: "Contract prices, live stock, AI-priced quotes and a 24/7 storefront on one platform. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "B2B ecommerce terms",
    about: ["b2b-ecommerce", "self-service-ordering"],
    mentions: ["customer-specific-pricing", "buying-committee", "shortlist"],
    terms: [
      { id: "b2b-ecommerce", name: "B2B ecommerce", description: "Selling to business buyers through an online storefront or portal instead of only by phone, email or reps." },
      { id: "self-service-ordering", name: "Self-service ordering", description: "Buyers finding products, seeing their prices and placing or repeating orders without contacting sales." },
      { id: "customer-specific-pricing", name: "Customer-specific pricing", description: "Each account's contract, tier and volume prices shown to that buyer when they log in." },
      { id: "buying-committee", name: "Buying committee", description: "The group of people at a customer who research, approve and place a purchase." },
      { id: "shortlist", name: "Vendor shortlist", description: "The few suppliers a buyer compares before contacting anyone, and usually buys from." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/nova-core",
    description:
      "An AI-powered B2B sales platform bringing quoting, negotiation, a self-service storefront, ordering and inventory into one place for small and mid-sized manufacturers.",
  },
};

const AIQ_REAL = "ai-quote-generation-in-b2b-what-is-real-vs-marketing";
const AIQ_REAL_IMG = `/blog/${AIQ_REAL}`;

const aiQuoteRealityGuide: BlogGuide = {
  seoTitle: "AI Quote Generation in B2B: What's Real vs Marketing | Buyience",
  metaDescription:
    "Which AI quoting capabilities are production-ready, why data quality matters more than the model, the three maturity levels, and what to ask vendors before you buy.",
  dek: "Document parsing is real; price optimisation is mostly aspirational. Why the data layer decides whether AI quotes are right, and how to evaluate vendors.",
  updatedAt: "2026-12-22",
  articleSection: "AI Quoting",
  tags: ["AI quoting", "Data quality", "Buying guide"],
  keywords: [
    "AI quote generation",
    "AI quoting software",
    "B2B quoting AI",
    "AI CPQ",
    "RFQ parsing",
    "price optimisation",
    "quoting data quality",
    "AI quoting maturity",
    "evaluate AI quoting software",
    "commerce data layer",
  ],
  audience: "B2B sales, commercial operations and IT leaders evaluating AI quoting software",
  wordCount: 2300,
  timeRequired: "PT12M",
  images: [
    {
      src: `${AIQ_REAL_IMG}/quote-on-a-cracked-foundation-usd.webp`,
      name: "Smart AI on messy data is confidently wrong",
      alt: "A polished AI-generated quote ready in 4 seconds with 96% confidence, showing an old price, an out-of-stock line and outdated payment terms, resting on a cracked, sinking stone foundation whose four stones are a price sheet updated yesterday, an ERP sync not run yet, terms renegotiated in an email and hours-old stock",
    },
    {
      src: `${AIQ_REAL_IMG}/the-reality-ruler.webp`,
      name: "Four claims, measured against what ships",
      alt: "A ruler from mostly aspirational to production-ready with four AI quoting claims pinned on it: price optimisation near aspirational, configuration help and workflow routing in the middle, and document parsing near production-ready",
      caption: "What AI actually does in quoting today. Illustrative positioning.",
    },
    {
      src: `${AIQ_REAL_IMG}/rfq-to-structured-lines.webp`,
      name: "A messy RFQ becomes clean quote lines in seconds",
      alt: "An informal forwarded RFQ email with highlighted quantities, products, a need-by date and delivery site turned into a draft quote with matched SKUs and match confidence",
      caption: "Document parsing is where AI is proven. Illustrative example.",
    },
    {
      src: `${AIQ_REAL_IMG}/four-pillars-of-a-quote.webp`,
      name: "Every quote stands on four kinds of data",
      alt: "A quote drawn as a temple roof on four pillars, product, pricing, inventory and terms, each sitting on a different system: PIM or ERP, spreadsheets and rep memory, a WMS synced hours ago, and CRM or an email thread",
      caption: "The data problem nobody wants to talk about. Illustrative example.",
    },
    {
      src: `${AIQ_REAL_IMG}/quoting-from-a-stale-snapshot-usd.webp`,
      name: "The AI quoted at 10:15 from a picture taken at 2:00",
      alt: "A timeline where terms change last week and the price sheet changes yesterday, but the 02:00 nightly sync still holds the old price and terms, so the 10:15 AI quote uses a stale snapshot that is wrong at fulfilment",
      caption: "Why fast isn't the same as right. Illustrative example.",
    },
    {
      src: `${AIQ_REAL_IMG}/the-maturity-mountain.webp`,
      name: "Sold the summit, stuck at base camp",
      alt: "A mountain with three camps: Level 1 AI on fragmented data at base camp where most implementations are, Level 2 AI on integrated data limited by sync lag, and Level 3 AI native to the commerce data layer at the summit that marketing describes",
      caption: "The three levels of AI quoting maturity. Illustrative example.",
    },
    {
      src: `${AIQ_REAL_IMG}/explain-this-price-usd.webp`,
      name: "Ask the vendor to explain one price, line by line",
      alt: "Five evaluation questions beside a quote line whose decision path shows the list price source, contract tier, margin against floor, live stock and a rule to flag missing contract rates instead of falling back to list price",
      caption: "What to evaluate when buying AI quoting. Illustrative example.",
    },
    {
      src: `${AIQ_REAL_IMG}/jigsaw-loose-or-snapped.webp`,
      name: "Assemble from four systems, or resolve in one",
      alt: "Four loose jigsaw pieces for product, pricing, stock and terms, each from a different system with a different timestamp, beside the same four pieces snapped together in Buyience Nova Core with everything live at 10:15",
      caption: "Where this connects to platform architecture. Illustrative example.",
    },
    {
      src: `${AIQ_REAL_IMG}/is-your-data-ready.webp`,
      name: "Is your data ready for AI quoting?",
      alt: "A readiness gauge between fix data first and AI-ready, with five ready signals such as structured customer pricing and live stock on one side and five warning signs such as spreadsheet pricing and stock confirmed after quoting on the other",
      caption: "The readiness assessment. Illustrative example.",
    },
  ],
  toc: [
    { id: "what-ai-does", label: "What AI actually does" },
    { id: "data-problem", label: "The data problem" },
    { id: "maturity", label: "Three maturity levels" },
    { id: "evaluate", label: "What to evaluate" },
    { id: "architecture", label: "Platform architecture" },
    { id: "readiness", label: "Readiness check" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Quote from live data, not snapshots",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "AI quoting that resolves against live data",
    text: "Customer pricing, multi-warehouse stock, contract terms and approvals in one platform, with every quoted price traceable. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "AI quoting terms",
    about: ["ai-quoting", "commerce-data-layer"],
    mentions: ["document-parsing", "sync-latency", "fallback-behaviour"],
    terms: [
      { id: "ai-quoting", name: "AI quoting", description: "Using AI to parse requests, suggest configurations or prices and route quotes for approval." },
      { id: "commerce-data-layer", name: "Commerce data layer", description: "One platform that owns pricing, inventory, customer terms and approval rules as live, structured data." },
      { id: "document-parsing", name: "Document parsing", description: "Reading RFQs from emails, PDFs and spreadsheets into structured products, quantities and dates." },
      { id: "sync-latency", name: "Sync latency", description: "The gap between a change in a source system and when a connected system sees it." },
      { id: "fallback-behaviour", name: "Fallback behaviour", description: "What a quoting system does when data is missing: guess, flag for review or block the quote." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/ai-quote-engine",
    description:
      "The AI Quote Engine resolves quotes against native, real-time customer pricing, multi-warehouse inventory, contract terms and approval rules in a single transaction.",
  },
};

const COMPOSABLE_DG = "composable-commerce-for-b2b-a-decision-guide";
const COMPOSABLE_DG_IMG = `/blog/${COMPOSABLE_DG}`;

const composableDecisionGuide: BlogGuide = {
  seoTitle: "Composable Commerce for B2B: A Decision Guide (2026) | Buyience",
  metaDescription:
    "Why B2B composability has to reach the workflow layer, where composable stacks break down for quoting, pricing and approvals, and a framework for choosing one.",
  dek: "Composing services is the easy part. In B2B, the quote still moves between them by hand unless the workflow itself is composed.",
  updatedAt: "2026-12-22",
  articleSection: "B2B Platforms",
  tags: ["Composable commerce", "MACH", "Decision guide"],
  keywords: [
    "composable commerce B2B",
    "composable commerce decision guide",
    "MACH architecture B2B",
    "workflow composability",
    "headless vs composable commerce",
    "B2B commerce architecture",
    "composable quoting",
    "orchestration cost",
    "composable commerce readiness",
    "B2B approval workflows",
  ],
  audience: "B2B ecommerce, IT and commercial operations leaders choosing a composable commerce stack",
  wordCount: 2450,
  timeRequired: "PT12M",
  images: [
    {
      src: `${COMPOSABLE_DG_IMG}/rep-walking-between-services-usd.webp`,
      name: "Modular services, a rep running between them",
      alt: "Five modular service blocks, pricing, catalog, inventory, approvals and terms, each with a working API, joined only by dotted lines to a road, where a sales rep walks from stop to stop carrying a quote that is still being assembled by hand",
    },
    {
      src: `${COMPOSABLE_DG_IMG}/checkout-or-negotiation-table.webp`,
      name: "B2C is a checkout. B2B is a negotiation.",
      alt: "A straight B2C path of browse, cart and checkout beside a negotiation table where buyer and seller pass quote versions, configuration options, Net 45 terms, an approval and stock from two warehouses back and forth",
      caption: "Why B2B composability is different. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_DG_IMG}/floors-without-stairs.webp`,
      name: "Most stacks build the floors and skip the stairs",
      alt: "A building cross-section with an infrastructure foundation, two floors of service rooms such as pricing, catalog, inventory and approvals, and dashed missing stairs on the side labelled workflows, with a rep stuck on one floor holding a quote",
      caption: "Infrastructure, services and workflows. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_DG_IMG}/a-price-without-context-usd.webp`,
      name: "The pricing service doesn't know who's asking",
      alt: "A vending machine labelled pricing service dispensing a list-price ticket while a rep asks about this customer, surrounded by sticky notes for the contract tier, stock in two warehouses, the margin floor and agreed payment terms",
      caption: "Pricing that's composable but not contextual. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_DG_IMG}/approval-without-the-reasons-usd.webp`,
      name: "The approver gets the quote, not the reasons",
      alt: "A phone approval request for a quote at 18% off with unanswered questions about the reason, stock, margin and customer history, beside a chat thread where finance and the rep take two days to gather that context",
      caption: "Approvals that are composable but not connected. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_DG_IMG}/the-revision-loop.webp`,
      name: "Checking stock after the quote sends it round again",
      alt: "A loop from quote built to sent for approval, approved, stock checked, allocation changed and revise, with the quote on its third version in the middle and the order only reached after leaving the loop",
      caption: "Inventory checked after the quote. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_DG_IMG}/connection-is-not-composition.webp`,
      name: "Connection is not composition",
      alt: "A switchboard where pricing, stock, terms, approvals, CRM and ERP are tangled together by cables, beside a musical score where pricing, stock, terms and approvals each play their note in the same beat",
      caption: "Integration vs workflow composability. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_DG_IMG}/the-orchestration-iceberg.webp`,
      name: "Licence savings float. Orchestration sits underneath.",
      alt: "An iceberg with licence savings above the waterline and, below it, middleware between pricing and stock, sync jobs and retries, approval glue in email and Slack, rework when a pricing rule changes and months of build before a quote works",
      caption: "Total cost of orchestration. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_DG_IMG}/deployed-separately-resolved-together.webp`,
      name: "Deployed separately, resolved together",
      alt: "Four meshing gears for pricing, stock, terms and approvals inside one Buyience Nova Core housing connected to a storefront and an ERP, producing a quote resolved in one transaction with customer price, stock, terms and margin",
      caption: "Where this connects to platform architecture. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_DG_IMG}/blueprint-or-napkin.webp`,
      name: "Compose from a blueprint, not a napkin",
      alt: "A blueprint of a documented workflow from request to price, stock, approval and order with four ready signals, beside a napkin sketch of tangled lines with four not-ready signs such as steps that vary by rep",
      caption: "The readiness assessment. Illustrative example.",
    },
  ],
  toc: [
    { id: "why-different", label: "Why B2B is different" },
    { id: "three-layers", label: "Three composability layers" },
    { id: "breakdown", label: "Where it breaks down" },
    { id: "framework", label: "Decision framework" },
    { id: "architecture", label: "Platform architecture" },
    { id: "readiness", label: "Readiness check" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Compose the workflow, not just the services",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "B2B workflows that resolve in one transaction",
    text: "API-addressable pricing, multi-warehouse inventory, customer terms and approvals on one data layer, ready for any frontend or ERP. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Composable commerce terms",
    about: ["composable-commerce", "workflow-composability"],
    mentions: ["mach", "orchestration", "co-resolution"],
    terms: [
      { id: "composable-commerce", name: "Composable commerce", description: "Building commerce from independent, API-connected services instead of one monolithic platform." },
      { id: "workflow-composability", name: "Workflow composability", description: "Being able to configure the sequence, logic and data flow of a commercial workflow, not just the services it calls." },
      { id: "mach", name: "MACH", description: "Microservices, API-first, cloud-native and headless: the principles behind composable commerce." },
      { id: "orchestration", name: "Orchestration", description: "The work of making separately deployed services behave as one coherent business process." },
      { id: "co-resolution", name: "Co-resolution", description: "Evaluating pricing, inventory, customer terms and approval rules together in one transaction." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/platform-overview",
    description:
      "Nova Core keeps pricing, real-time multi-warehouse inventory, customer-specific terms and workflow-based approvals on a unified data layer, with every service available through APIs.",
  },
};

const UCP_READY = "the-universal-commerce-protocol-is-here.-most-b2b-platforms-aren-t-ready-for-it";
const UCP_READY_IMG = `/blog/${UCP_READY}`;

const ucpReadinessGuide: BlogGuide = {
  seoTitle: "The Universal Commerce Protocol Is Here. Is Your B2B Platform Ready? | Buyience",
  metaDescription:
    "What Google and Shopify's Universal Commerce Protocol asks of a B2B backend: API pricing, real-time available-to-promise stock, quoting as a workflow and structured product data.",
  dek: "UCP gives AI agents a shared way to discover, price, quote and order. Most B2B backends can't yet answer what those agents ask.",
  updatedAt: "2026-12-22",
  articleSection: "Agentic Commerce",
  tags: ["Agentic commerce", "UCP", "Platform readiness"],
  keywords: [
    "Universal Commerce Protocol",
    "UCP B2B",
    "agentic commerce B2B",
    "agent-ready commerce platform",
    "AI procurement agents",
    "MCP A2A AP2",
    "available to promise inventory",
    "API-first pricing",
    "MACH architecture agentic commerce",
    "B2B quoting workflow",
  ],
  audience: "B2B wholesalers, distributors and manufacturers assessing platform readiness for AI agent buying",
  wordCount: 2650,
  timeRequired: "PT13M",
  images: [
    {
      src: `${UCP_READY_IMG}/the-verbs-and-the-sentences.webp`,
      name: "UCP defines the verbs. You write the sentences.",
      alt: "An AI agent with word magnets for the protocol verbs discover, price, quote and order, and below them the backend's words completing the sentence: quote 500 M8 hex bolts at tier B price from Pune by Friday on Net 45 within margin",
    },
    {
      src: `${UCP_READY_IMG}/running-shoes-are-the-easy-case.webp`,
      name: "Running shoes are the easy case",
      alt: "A shopping assistant chat that buys running shoes in one step beside a procurement agent asking for 12,000 bolts across three warehouses with contract pricing, volume discount, Net 45 and an approval chain, answered by a rep promising to check with finance while the agent moves on",
      caption: "The B2B readiness problem. Illustrative example.",
    },
    {
      src: `${UCP_READY_IMG}/built-for-humans-clicking-forms.webp`,
      name: "Most B2B backends were built for people clicking forms",
      alt: "An AI agent sending a structured price request at a request-a-quote web form with an I'm not a robot checkbox and a promise that a sales rep will email within two business days, with no endpoint to answer",
      caption: "The readiness gap. Illustrative example.",
    },
    {
      src: `${UCP_READY_IMG}/one-query-four-systems-usd.webp`,
      name: "One agent query hits four systems at once",
      alt: "A JSON agent request for customer, SKU, quantity, delivery address, date and specification, with coloured lines to pricing, inventory, the quote workflow and product data, each returning its answer",
      caption: "What UCP requires from a B2B stack. Illustrative example.",
    },
    {
      src: `${UCP_READY_IMG}/agents-dont-read-pdfs-usd.webp`,
      name: "Agents don't read PDFs",
      alt: "A PDF quotation attached to an email rejected by an AI agent, which instead reads a live quote object with id, version, line, terms, an auto-approve rule and states from requested to ordered",
      caption: "Quoting must be a workflow, not a document. Illustrative example.",
    },
    {
      src: `${UCP_READY_IMG}/one-weak-link.webp`,
      name: "The chain is only as strong as its weakest link",
      alt: "A chain of catalog via MCP, pricing via UCP, inventory, delivery via A2A and payment via AP2, interlocked like a real chain, where the inventory link has snapped in two because it syncs every 24 hours",
      caption: "The protocol stack is deeper than it appears. Illustrative example.",
    },
    {
      src: `${UCP_READY_IMG}/approvals-need-a-gate.webp`,
      name: "Approvals need a gate, not an inbox",
      alt: "A toll gate set at a margin of at least 18% that lets quotes with 19% and 22% margin through automatically while a quote at 12% is diverted to finance with the reasons attached, replacing approval by email",
      caption: "Approvals with a programmatic interface. Illustrative example.",
    },
    {
      src: `${UCP_READY_IMG}/on-hand-isnt-available.webp`,
      name: "On hand isn't available to promise",
      alt: "A warehouse shelf of 480 units where 180 are reserved, 80 in transit and 40 damaged, leaving 180 available to promise",
      caption: "Inventory that accounts for allocation. Illustrative example.",
    },
    {
      src: `${UCP_READY_IMG}/already-wired-for-agents.webp`,
      name: "UCP asks for what good architecture already has",
      alt: "A Buyience Nova Core power strip with sockets for customer pricing, multi-warehouse stock, quote workflow, structured catalog and approval rules, with agents plugged in via UCP and MCP",
      caption: "Where Buyience fits. Illustrative example.",
    },
    {
      src: `${UCP_READY_IMG}/a-node-not-a-destination.webp`,
      name: "Be a node on the network, not a destination",
      alt: "A network of buyer, logistics and payment agents and suppliers connected to an agent-ready platform node, beside an isolated store with a humans-only sign that a person has to click through",
      caption: "The window is open, but it won't stay open. Illustrative example.",
    },
  ],
  toc: [
    { id: "readiness", label: "The B2B readiness problem" },
    { id: "requirements", label: "What UCP requires" },
    { id: "protocol-stack", label: "The protocol stack" },
    { id: "fall-short", label: "Where platforms fall short" },
    { id: "platform-decisions", label: "Platform decisions now" },
    { id: "window", label: "The window" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Get your backend agent-ready",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "A B2B backend agents can actually talk to",
    text: "Real-time customer pricing, multi-warehouse availability, quoting as a workflow and API access to every capability. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Agentic commerce terms",
    about: ["ucp", "agent-ready"],
    mentions: ["mcp", "a2a", "ap2", "atp"],
    terms: [
      { id: "ucp", name: "Universal Commerce Protocol (UCP)", description: "An open standard from Google and Shopify for how AI agents discover merchants, negotiate, build carts and check out." },
      { id: "agent-ready", name: "Agent-ready", description: "A commerce backend that answers AI agent queries with structured, real-time data and no manual steps for routine transactions." },
      { id: "mcp", name: "Model Context Protocol (MCP)", description: "A protocol for connecting AI agents to external tools and data sources." },
      { id: "a2a", name: "Agent2Agent (A2A)", description: "A protocol that lets AI agents coordinate with one another, for example a buyer's agent and a logistics agent." },
      { id: "ap2", name: "Agent Payments Protocol (AP2)", description: "A protocol for securely authorising payments made by AI agents." },
      { id: "atp", name: "Available to promise (ATP)", description: "Stock you can commit to an order after reservations, in-transit and held stock are taken out." },
    ],
  },
  product: {
    name: "Buyience Nova Core",
    url: "/platform-overview",
    description:
      "Nova Core is built on MACH principles, with real-time customer pricing, multi-warehouse inventory, AI-assisted quoting workflows and an API for every capability.",
  },
};

const ERP_FAIL = "why-most-b2b-erp-integrations-fail";
const ERP_FAIL_IMG = `/blog/${ERP_FAIL}`;

const erpIntegrationsFailGuide: BlogGuide = {
  seoTitle: "Why Most B2B ERP Integrations Fail (and How to Avoid It) | Buyience",
  metaDescription:
    "B2B ERP integrations fail on scope, not tools: ERP overloaded with real-time requests, split pricing ownership and point-to-point wiring. How to fix it with architecture first.",
  dek: "Integration isn't the problem. Scope is. Give every system one job before you connect anything.",
  updatedAt: "2026-12-22",
  articleSection: "Integrations",
  tags: ["ERP integration", "Architecture", "Workflows"],
  keywords: [
    "B2B ERP integration challenges",
    "why ERP integrations fail",
    "ERP ecommerce integration",
    "ERP bottleneck",
    "point-to-point integration",
    "workflow layer",
    "system ownership",
    "B2B integration architecture",
    "ERP real-time dependency",
    "avoid ERP integration failure",
  ],
  audience: "B2B operations, IT and ecommerce leaders planning or fixing an ERP integration",
  wordCount: 1050,
  timeRequired: "PT6M",
  images: [
    {
      src: `${ERP_FAIL_IMG}/connected-but-leaking.webp`,
      name: "The connection works. The plumbing doesn't.",
      alt: "A pipe from ecommerce to ERP with a perfect purple integration joint marked connected, while cracks upstream leak pricing in spreadsheets, approvals in email and no owner for the rules into a puddle and a bucket",
    },
    {
      src: `${ERP_FAIL_IMG}/everything-through-erp.webp`,
      name: "When everything goes through ERP, ERP jams",
      alt: "A funnel filled with storefront, CRM, pricing engine, reorders, quotes, stock checks, approvals, order sync and customer data requests all squeezing through one narrow ERP neck while everything else waits",
      caption: "Why ERP integrations are so critical. Illustrative example.",
    },
    {
      src: `${ERP_FAIL_IMG}/a-price-with-three-owners-usd.webp`,
      name: "Pricing split three ways has no owner",
      alt: "Three price tags for the same M8 hex bolt for Delta Fab: ERP says $12.40, ecommerce says $11.90 and the spreadsheet says $12.65",
      caption: "No clear ownership of logic. Illustrative example.",
    },
    {
      src: `${ERP_FAIL_IMG}/every-click-waits-for-erp.webp`,
      name: "Every click waits for ERP",
      alt: "A storefront product page stuck loading the buyer's price and stock with a greyed-out add to cart button, waiting on an ERP server that answers 8 seconds later while also running month-end",
      caption: "Real-time dependency on ERP. Illustrative example.",
    },
    {
      src: `${ERP_FAIL_IMG}/point-to-point-spaghetti.webp`,
      name: "Every new system adds more wires to untangle",
      alt: "A tangle of 16 coloured point-to-point connections between ERP, storefront, CRM, pricing, WMS, quoting, accounting, marketplace and reorders",
      caption: "Fragile point-to-point integrations. Illustrative example.",
    },
    {
      src: `${ERP_FAIL_IMG}/one-job-per-system.webp`,
      name: "Give every system one job",
      alt: "A restaurant in three parts: a pantry for ERP holding inventory, orders and financial data, a chef for the workflow layer applying pricing, approvals and reordering rules, and front of house for ecommerce serving the buyer",
      caption: "What successful ERP integrations do differently. Illustrative example.",
    },
    {
      src: `${ERP_FAIL_IMG}/a-tower-of-patches.webp`,
      name: "Failed integrations pile up as patches",
      alt: "A tower of workaround blocks such as custom sync script, manual price fix, retry job, email approval and hotfix, with one block being pulled out by someone asking to add one more tier, beside delays, operational load and technical debt",
      caption: "The hidden cost of failed ERP integrations. Illustrative example.",
    },
    {
      src: `${ERP_FAIL_IMG}/plan-before-pipes.webp`,
      name: "Draw the plan before you lay the pipes",
      alt: "A blueprint with ecommerce for experience, a workflow layer for logic and ERP for data and four planning steps, beside a person standing on a stack of pipes asking where pricing lives",
      caption: "How to avoid ERP integration failure. Illustrative example.",
    },
  ],
  toc: [
    { id: "why-critical", label: "Why ERP integrations matter" },
    { id: "challenges", label: "Top challenges" },
    { id: "why-fail", label: "Why they fail" },
    { id: "what-works", label: "What works instead" },
    { id: "hidden-cost", label: "The hidden cost" },
    { id: "avoid", label: "How to avoid failure" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Keep ERP for data, not every click",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "A workflow layer that works with your ERP",
    text: "Customer pricing, quoting, approvals and reorders run in Buyience and sync with your ERP, so buyers never wait on it. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "ERP integration terms",
    about: ["erp-integration", "workflow-layer"],
    mentions: ["point-to-point", "system-ownership"],
    terms: [
      { id: "erp-integration", name: "ERP integration", description: "Connecting an ERP with ecommerce, CRM, pricing and other tools so data moves between them." },
      { id: "workflow-layer", name: "Workflow layer", description: "A layer between ERP and ecommerce that runs pricing, approvals and reordering logic." },
      { id: "point-to-point", name: "Point-to-point integration", description: "Each system wired directly to the others, which couples them tightly and makes change risky." },
      { id: "system-ownership", name: "System ownership", description: "A clear decision about which system is the source of truth for each piece of data or logic." },
    ],
  },
  product: {
    name: "Buyience integrations",
    url: "/integrations",
    description:
      "Buyience runs B2B pricing, quoting, approvals and reorders in its own workflow layer and syncs orders, stock and customers with your ERP.",
  },
};

const HEADLESS_COST = "the-real-cost-of-headless-commerce-for-b2b-companies";
const HEADLESS_COST_IMG = `/blog/${HEADLESS_COST}`;

const headlessCostGuide: BlogGuide = {
  seoTitle: "The Real Cost of Headless Commerce for B2B Companies | Buyience",
  metaDescription:
    "Headless commerce costs B2B teams far more than the build: integrations, custom pricing and approval logic, developer time, maintenance and latency. When it pays off and how to plan for it.",
  dek: "Headless shifts complexity, it doesn't remove it. Here's what B2B teams end up paying for, and the layer that keeps the cost in check.",
  updatedAt: "2026-12-22",
  articleSection: "B2B Platforms",
  tags: ["Headless commerce", "Architecture", "Total cost"],
  keywords: [
    "headless commerce cost",
    "headless commerce B2B",
    "hidden costs of headless commerce",
    "headless vs traditional commerce",
    "is headless commerce worth it",
    "workflow orchestration",
    "composable commerce cost",
    "B2B commerce architecture",
    "headless ERP integration",
    "developer dependency",
  ],
  audience: "B2B ecommerce, IT and operations leaders weighing or running a headless build",
  wordCount: 1250,
  timeRequired: "PT7M",
  images: [
    {
      src: `${HEADLESS_COST_IMG}/the-body-without-the-engine.webp`,
      name: "Headless buys you the body, not the engine",
      alt: "A shiny car body labelled headless frontend on a workshop hoist with no engine, while tags for pricing logic, approvals, reordering and ERP sync lie on the floor and a person asks who builds the engine",
    },
    {
      src: `${HEADLESS_COST_IMG}/the-first-tag-of-many.webp`,
      name: "The build quote is the first price tag of many",
      alt: "A large initial build price tag with a string of smaller tags behind it for ERP integration, workflow logic, maintenance, hosting and developer time, marked not on the proposal",
      caption: "What headless commerce cost includes. Illustrative example.",
    },
    {
      src: `${HEADLESS_COST_IMG}/buns-with-an-empty-middle.webp`,
      name: "Headless without a workflow layer is a burger with no patty",
      alt: "A burger whose top bun is the headless frontend and bottom bun the ERP, with an empty dashed space where the workflow layer should be and pricing, approvals and reordering spilling out into custom code, the ERP and extra services",
      caption: "The missing workflow layer. Illustrative example.",
    },
    {
      src: `${HEADLESS_COST_IMG}/a-pricing-tweak-waits-for-a-sprint-usd.webp`,
      name: "Even a pricing tweak waits for a sprint",
      alt: "A sprint board where a ticket to change the tier B discount from 8% to 10% sits in development waiting for a developer, about three sprints for one number",
      caption: "Hidden cost: developer dependency. Illustrative example.",
    },
    {
      src: `${HEADLESS_COST_IMG}/more-services-more-hops.webp`,
      name: "More services, more hops",
      alt: "A price request hopping across stepping stones from storefront through API gateway, pricing service, ERP and inventory, adding 40, 180, 900 and 250 ms so the buyer waits about 1.4 seconds",
      caption: "Hidden cost: performance tradeoffs. Illustrative example.",
    },
    {
      src: `${HEADLESS_COST_IMG}/where-headless-fits.webp`,
      name: "Headless fits some B2B teams, and hurts others",
      alt: "A signpost with a green sign for when headless makes sense, such as strong development resources and well defined workflows, and a red sign for when it becomes a problem, such as fragmented pricing and an overloaded ERP",
      caption: "When headless makes sense for B2B. Illustrative example.",
    },
    {
      src: `${HEADLESS_COST_IMG}/full-burger-workflow-layer.webp`,
      name: "Put the workflow layer back in the middle",
      alt: "A complete burger with the headless frontend as the top bun for experience, a purple workflow layer patty for pricing, approvals and reordering logic, and the ERP as the bottom bun for data",
      caption: "Headless plus workflow orchestration. Illustrative example.",
    },
    {
      src: `${HEADLESS_COST_IMG}/five-questions-before-headless.webp`,
      name: "Five questions to answer before going headless",
      alt: "A corkboard with five sticky notes: where will pricing logic live, how will workflows be handled, how many integrations, what depends on developers and what happens when requirements change",
      caption: "How to evaluate the true cost of headless. Illustrative example.",
    },
  ],
  toc: [
    { id: "what-cost-includes", label: "What the cost includes" },
    { id: "missing-layer", label: "The missing workflow layer" },
    { id: "hidden-costs", label: "Hidden costs" },
    { id: "cost-comparison", label: "Headless vs traditional" },
    { id: "when-it-fits", label: "When headless fits" },
    { id: "right-approach", label: "The right approach" },
    { id: "evaluate", label: "How to evaluate the cost" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Give headless the logic it's missing",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "The workflow layer for headless B2B",
    text: "Buyience runs customer pricing, quotes, approvals and reorders, and connects to your ERP and frontend, so rule changes don't wait for a sprint. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Headless commerce terms",
    about: ["headless-commerce", "workflow-orchestration"],
    mentions: ["composable-architecture", "technical-debt"],
    terms: [
      { id: "headless-commerce", name: "Headless commerce", description: "An architecture where the storefront frontend is separated from the commerce backend and talks to it through APIs." },
      { id: "workflow-orchestration", name: "Workflow orchestration", description: "A dedicated layer that runs business logic such as pricing, approvals and reordering across systems." },
      { id: "composable-architecture", name: "Composable architecture", description: "Building a commerce stack from separate best-of-breed services joined by APIs." },
      { id: "technical-debt", name: "Technical debt", description: "The growing cost of workarounds and custom code that make every later change slower and riskier." },
    ],
  },
  product: {
    name: "Buyience platform",
    url: "/platform-overview",
    description:
      "Buyience is a B2B commerce workflow layer for customer pricing, quoting, approvals and reorders that connects to your ERP and storefront.",
  },
};

const ERP_VS_COMMERCE = "erp-first-vs-commerce-first-architecture-in-b2b-what-actually-works";
const ERP_VS_COMMERCE_IMG = `/blog/${ERP_VS_COMMERCE}`;

const erpVsCommerceGuide: BlogGuide = {
  seoTitle: "ERP-First vs Commerce-First Architecture in B2B: What Works | Buyience",
  metaDescription:
    "ERP-first slows buyers down and commerce-first hardcodes logic. Why both fail in B2B and how a distributed architecture with a workflow layer gives each system one job.",
  dek: "Both approaches fail the same way: one system is made to own work it wasn't built for. Give each system one job instead.",
  updatedAt: "2026-12-21",
  articleSection: "Integrations",
  tags: ["ERP integration", "Architecture", "Workflows"],
  keywords: [
    "ERP-first architecture",
    "commerce-first architecture",
    "ERP ecommerce integration",
    "B2B ecommerce architecture",
    "distributed architecture",
    "workflow layer",
    "ERP bottleneck",
    "workflow-centric architecture",
    "B2B system ownership",
    "ERP vs ecommerce",
  ],
  audience: "B2B IT, ecommerce and operations leaders choosing or fixing how ERP and ecommerce work together",
  wordCount: 1150,
  timeRequired: "PT6M",
  images: [
    {
      src: `${ERP_VS_COMMERCE_IMG}/tug-of-war-over-workflows.webp`,
      name: "Both sides pull, and the workflows tear",
      alt: "A tug-of-war between an ERP-first team and a commerce-first team pulling on a cracked crate of workflows holding pricing logic, quote approvals and reordering",
    },
    {
      src: `${ERP_VS_COMMERCE_IMG}/one-tool-every-blade.webp`,
      name: "One system can't be every tool",
      alt: "A pocket knife labelled one system with every blade out: inventory, orders and financial records marked built for it, and pricing rules, storefront UI and approvals marked forced into it",
      caption: "The real issue. Illustrative example.",
    },
    {
      src: `${ERP_VS_COMMERCE_IMG}/one-window-drive-through.webp`,
      name: "Every request queues at one ERP window",
      alt: "A queue of cars labelled price check, stock lookup, quote, reorder and mobile app waiting at a single ERP drive-through window that takes 8 seconds per price while also running month-end close",
      caption: "Why ERP-first breaks at scale. Illustrative example.",
    },
    {
      src: `${ERP_VS_COMMERCE_IMG}/the-shop-that-runs-the-back-office.webp`,
      name: "The storefront ends up running the back office",
      alt: "A shop labelled commerce platform with a neat storefront and a back room where a person props up a leaning stack of boxes: pricing code, approval code, customer rules, a copy of ERP prices and product logic, with a note that ERP says tier B is 10% but the copy says 8%",
      caption: "Why commerce-first also fails. Illustrative example.",
    },
    {
      src: `${ERP_VS_COMMERCE_IMG}/parcels-with-no-door.webp`,
      name: "So where do the workflows go?",
      alt: "A stack of parcels for pricing logic, quote approvals, reordering and customer rules marked deliver to: ? between an ERP door noted not built for dynamic workflows and an ecommerce door noted shouldn't own operational logic",
      caption: "Misplaced ownership of workflows. Illustrative example.",
    },
    {
      src: `${ERP_VS_COMMERCE_IMG}/three-legs-hold-the-weight.webp`,
      name: "Three legs hold the weight. One can't.",
      alt: "A sturdy three-legged stool holding your B2B operations on legs for ERP (data), the workflow layer (pricing, approvals, reordering) and ecommerce (buyer experience), beside a one-legged stool that has tipped over",
      caption: "What actually works: a distributed architecture. Illustrative example.",
    },
    {
      src: `${ERP_VS_COMMERCE_IMG}/five-warning-lights.webp`,
      name: "Five warning lights it's time to rethink",
      alt: "A car dashboard with ERP load and developer hours dials in the red and five warning lights: ERP slows the storefront, logic lives in ecommerce, prices differ by system, integrations keep failing and scaling needs more developers",
      caption: "When to rethink your architecture. Illustrative example.",
    },
    {
      src: `${ERP_VS_COMMERCE_IMG}/orbit-the-workflows.webp`,
      name: "Stop orbiting a system. Orbit the workflows.",
      alt: "Two orreries: in the old system-centric model pricing, storefront, approvals and a mobile app orbit ERP; in the new workflow-centric model ERP, ecommerce, CRM and the sales team orbit workflows",
      caption: "From system-centric to workflow-centric. Illustrative example.",
    },
  ],
  toc: [
    { id: "real-issue", label: "The real issue" },
    { id: "comparison", label: "At a glance" },
    { id: "erp-first", label: "Why ERP-first breaks" },
    { id: "commerce-first", label: "Why commerce-first fails" },
    { id: "core-problem", label: "The core problem" },
    { id: "what-works", label: "What actually works" },
    { id: "rethink", label: "When to rethink" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Give each system one job",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "The workflow layer between ERP and ecommerce",
    text: "Buyience runs customer pricing, quotes, approvals and reorders and syncs with your ERP, so neither system has to do the other's job. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "B2B architecture terms",
    about: ["erp-first", "commerce-first"],
    mentions: ["distributed-architecture", "workflow-layer"],
    terms: [
      { id: "erp-first", name: "ERP-first architecture", description: "ERP holds pricing, inventory and business logic, and ecommerce acts as a thin frontend." },
      { id: "commerce-first", name: "Commerce-first architecture", description: "The ecommerce platform drives the experience and takes on business logic, with ERP as backend support." },
      { id: "distributed-architecture", name: "Distributed architecture", description: "Each system owns one area: ERP for data, ecommerce for the experience and a workflow layer for logic." },
      { id: "workflow-layer", name: "Workflow layer", description: "A layer between ERP and ecommerce that runs pricing, approvals, reordering and business rules." },
    ],
  },
  product: {
    name: "Buyience integrations",
    url: "/integrations",
    description:
      "Buyience runs B2B pricing, quoting, approvals and reorders in its own workflow layer and syncs orders, stock and customers with your ERP.",
  },
};

const REORDER_BROKEN = "b2b-reordering-is-broken-and-why-that-matters";
const REORDER_BROKEN_IMG = `/blog/${REORDER_BROKEN}`;

const reorderBrokenGuide: BlogGuide = {
  seoTitle: "B2B Reordering Is Broken (and Why That Matters) | Buyience",
  metaDescription:
    "Most B2B orders are repeat orders, yet buyers still search, rebuild carts and re-enter SKUs. What a real B2B reorder portal needs and what broken reordering quietly costs you.",
  dek: "B2B buyers already know what they need. Reordering should be a straight line, not another round of browsing.",
  updatedAt: "2026-12-22",
  articleSection: "Order Management",
  tags: ["Reordering", "Self-service", "Order management"],
  keywords: [
    "B2B reorder portal",
    "B2B reordering",
    "repeat orders B2B",
    "one-click reorder",
    "bulk ordering CSV",
    "saved order templates",
    "B2B order history",
    "customer-specific pricing",
    "B2B self-service ordering",
    "reorder workflow",
  ],
  audience: "B2B distributors, wholesalers and manufacturers whose customers place repeat orders",
  wordCount: 1150,
  timeRequired: "PT6M",
  images: [
    {
      src: `${REORDER_BROKEN_IMG}/the-regular-and-the-menu.webp`,
      name: "Your regulars shouldn't have to read the menu again",
      alt: "A regular customer at a counter asks for the usual, same as last month, while the server hands over a full 2,400-product catalogue and asks them to start by browsing",
    },
    {
      src: `${REORDER_BROKEN_IMG}/wandering-vs-straight.webp`,
      name: "B2C wanders. B2B should go straight.",
      alt: "On the left a winding B2C discovery path from browse to compare, add to cart and checkout; on the right a straight B2B line from last order to reorder in about 30 seconds",
      caption: "B2B buying is not about discovery. Illustrative example.",
    },
    {
      src: `${REORDER_BROKEN_IMG}/the-same-order-every-month.webp`,
      name: "The same order, rebuilt every month",
      alt: "Four calendar pages for January to April, each with the same handwritten order of M8 hex bolts, nylon washers, cable ties, anchor bolts and hose clamps plus 37 more lines, each stamped typed again",
      caption: "Why most B2B reordering fails. Illustrative example.",
    },
    {
      src: `${REORDER_BROKEN_IMG}/the-button-is-the-tip.webp`,
      name: "The button is the tip. The system is underwater.",
      alt: "An iceberg with an order again button on the visible tip and, underwater, order history, customer-specific pricing, saved templates, bulk upload, live stock and ERP sync in the background",
      caption: "Reordering is a system, not a feature. Illustrative example.",
    },
    {
      src: `${REORDER_BROKEN_IMG}/buyers-order-less-usd.webp`,
      name: "Buyers don't complain. They just order less.",
      alt: "Crates on a conveyor shrinking month by month from $4.2K in January to $1.6K in May, heading towards an open door marked competitor",
      caption: "The hidden cost of broken reordering. Illustrative example.",
    },
    {
      src: `${REORDER_BROKEN_IMG}/two-receipts.webp`,
      name: "Same order, two very different receipts",
      alt: "A long receipt for a repeat order before, with searching SKUs, checking prices, emailing the rep and rekeying into ERP adding up to about 2 days, beside a short receipt after: open last order, adjust quantities, reorder, about 2 minutes",
      caption: "What changes when reordering works. Illustrative example.",
    },
    {
      src: `${REORDER_BROKEN_IMG}/the-price-that-moved-usd.webp`,
      name: "One changed price and buyers check every line",
      alt: "A reorder screen for PO 4417 where a magnifier highlights cable ties at $13.10 today against $11.80 last time, and the buyer wonders why and decides to check every line",
      caption: "Reordering and pricing are connected. Illustrative example.",
    },
    {
      src: `${REORDER_BROKEN_IMG}/five-signs-on-a-clipboard.webp`,
      name: "Five signs it's time for a reorder portal",
      alt: "A clipboard checklist with five ticked signs: customers reorder the same products, sales keys in repeat orders by hand, buyers find ordering hard, orders have many SKUs and ERP slows order placement",
      caption: "When you need a B2B reorder portal. Illustrative example.",
    },
  ],
  toc: [
    { id: "core-use-case", label: "Why reordering is core" },
    { id: "why-fail", label: "Why reordering fails" },
    { id: "feature-not-system", label: "A feature, not a system" },
    { id: "what-portal-does", label: "What a portal should do" },
    { id: "where-break", label: "Where systems break" },
    { id: "pricing", label: "Reordering and pricing" },
    { id: "checklist", label: "Do you need one?" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Let repeat buyers reorder in a click",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "A reorder portal your buyers will actually use",
    text: "Buyience gives every B2B buyer their order history, one-click and bulk reorders at their own prices, synced with your ERP. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "B2B reordering terms",
    about: ["reorder-portal", "repeat-order"],
    mentions: ["order-template", "bulk-ordering"],
    terms: [
      { id: "reorder-portal", name: "B2B reorder portal", description: "A self-service system where business buyers repeat past purchases from order history or templates at their own prices." },
      { id: "repeat-order", name: "Repeat order", description: "An order for products a customer has bought before, often on a regular cycle." },
      { id: "order-template", name: "Order template", description: "A saved list of products and quantities a buyer can reorder in one step." },
      { id: "bulk-ordering", name: "Bulk ordering", description: "Adding many SKUs at once, for example by uploading a CSV or pasting a SKU list." },
    ],
  },
  product: {
    name: "Buyience order management",
    url: "/order-management",
    description:
      "Buyience gives B2B buyers a self-service portal with order history, one-click and bulk reorders and customer-specific pricing, synced with ERP.",
  },
};

const CSP_SCALE = "how-b2b-teams-manage-customer-specific-pricing-at-scale";
const CSP_SCALE_IMG = `/blog/${CSP_SCALE}`;

const customerPricingScaleGuide: BlogGuide = {
  seoTitle: "How B2B Teams Manage Customer-Specific Pricing at Scale | Buyience",
  metaDescription:
    "Customer-specific B2B pricing breaks when it lives in spreadsheets, sales overrides, plugins and ERP. How a central pricing engine keeps contract, tier and volume prices consistent everywhere.",
  dek: "Pricing doesn't break because it's complex. It breaks because it lives in four places. Put every rule in one engine.",
  updatedAt: "2026-12-22",
  articleSection: "Pricing & Margin",
  tags: ["Customer pricing", "Pricing engine", "Margin"],
  keywords: [
    "customer-specific pricing",
    "B2B pricing software",
    "contract pricing",
    "B2B pricing engine",
    "tiered pricing B2B",
    "volume discounts",
    "pricing rules",
    "margin leakage",
    "omnichannel pricing",
    "price overrides",
  ],
  audience: "B2B distributors, wholesalers and manufacturers managing contract, tier and negotiated prices",
  wordCount: 1150,
  timeRequired: "PT6M",
  images: [
    {
      src: `${CSP_SCALE_IMG}/one-buyer-four-prices-usd.webp`,
      name: "Ask four places, get four prices",
      alt: "A buyer asks for the price of 500 M8 hex bolts and gets four answers: $12.40 from the ERP server, $12.65 from spreadsheet v7, $11.50 from the sales rep's last email and $11.90 from the storefront",
    },
    {
      src: `${CSP_SCALE_IMG}/four-versions-on-the-line-usd.webp`,
      name: "Same customer, same bolt, four versions",
      alt: "Four price tags pegged on a washing line: ERP base price $12.40 set in January, rep override $11.50 agreed by email, storefront still showing $12.40 and a finance audit finding −$0.90 per unit six weeks later",
      caption: "Why customer-specific pricing gets out of control. Illustrative example.",
    },
    {
      src: `${CSP_SCALE_IMG}/the-price-machine-usd.webp`,
      name: "Pricing isn't a label. It's a calculation.",
      alt: "Customer Delta Fab, volume 500 units, contract C-114 tier B and product M8 hex bolt drop into the hopper of a pricing engine whose gears print a ticket for $11.82",
      caption: "Pricing is not a display problem. Illustrative example.",
    },
    {
      src: `${CSP_SCALE_IMG}/one-price-broadcast-everywhere-usd.webp`,
      name: "One price, sent to every channel",
      alt: "A pricing engine broadcast tower sending the same $11.82 price to a storefront laptop, a sales quote, an API response and a mobile app",
      caption: "What scalable B2B pricing requires. Illustrative example.",
    },
    {
      src: `${CSP_SCALE_IMG}/sticky-notes-to-rules-usd.webp`,
      name: "From sticky-note pricing to rules you can audit",
      alt: "A fridge covered in sticky notes of pricing overrides such as Delta Fab −8% ask Ravi and never below $11.00, next to a clean list of pricing rules for Delta Fab with tier, quantity, contract and margin floor rules and a change history",
      caption: "Before and after a pricing engine. Illustrative example.",
    },
    {
      src: `${CSP_SCALE_IMG}/price-list-to-live-board-usd.webp`,
      name: "From a printed price list to live prices per customer",
      alt: "A dog-eared printed price list labelled 2024 v7 FINAL (2) beside a live split-flap board showing a different M8 hex bolt price for Delta Fab, Kiran Tools, Apex Infra and Nova Pumps",
      caption: "From static pricing to dynamic systems. Illustrative example.",
    },
  ],
  toc: [
    { id: "out-of-control", label: "Why pricing gets out of control" },
    { id: "why-fail", label: "Why pricing systems fail" },
    { id: "not-display", label: "Not a display problem" },
    { id: "requirements", label: "What scalable pricing needs" },
    { id: "what-software-solves", label: "What pricing software solves" },
    { id: "checklist", label: "When you need it" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "One price per customer, everywhere",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Customer-specific pricing without the spreadsheets",
    text: "Buyience keeps contract prices, tiers, volume breaks and margin floors in one place and applies them on your storefront and in every quote. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "B2B pricing terms",
    about: ["customer-specific-pricing", "pricing-engine"],
    mentions: ["contract-pricing", "margin-leakage"],
    terms: [
      { id: "customer-specific-pricing", name: "Customer-specific pricing", description: "Prices that differ by customer, based on contracts, tiers, volumes or negotiated deals." },
      { id: "pricing-engine", name: "Pricing engine", description: "A central system that evaluates pricing rules in real time and serves the result to every channel." },
      { id: "contract-pricing", name: "Contract pricing", description: "Prices agreed with a specific customer for a set period or set of products." },
      { id: "margin-leakage", name: "Margin leakage", description: "Profit lost through unapproved discounts, stale prices and manual pricing errors." },
    ],
  },
  product: {
    name: "Buyience pricing and margin control",
    url: "/pricing-and-margin-control",
    description:
      "Buyience centralises customer-specific prices, tiers, contract pricing and margin floors and applies them across the B2B storefront and quotes.",
  },
};

const MANUAL_APPROVALS = "the-real-cost-of-manual-quote-approvals-in-b2b";
const MANUAL_APPROVALS_IMG = `/blog/${MANUAL_APPROVALS}`;

const manualApprovalsGuide: BlogGuide = {
  seoTitle: "The Real Cost of Manual Quote Approvals in B2B | Buyience",
  metaDescription:
    "Manual quote approvals cost B2B teams momentum, margin, manager time and post-close corrections. Measure the drag and see how automated approval keeps control without the wait.",
  dek: "Approval delays are a workflow problem, not a discipline problem. Guardrails beat gatekeepers.",
  updatedAt: "2026-12-22",
  articleSection: "Quoting",
  tags: ["Quote approvals", "Discount control", "Sales operations"],
  keywords: [
    "quote approval software B2B",
    "manual quote approvals",
    "B2B quote approval automation",
    "discount approval workflow",
    "approval drag",
    "margin guardrails",
    "exception-based approval",
    "B2B pricing approval",
    "sales approval automation",
    "quote approval cycle time",
  ],
  audience: "B2B sales leaders, revenue operations and pricing teams running quote and discount approvals",
  wordCount: 1500,
  timeRequired: "PT8M",
  images: [
    {
      src: `${MANUAL_APPROVALS_IMG}/buried-in-approvals.webp`,
      name: "Approval delays are a workflow problem",
      alt: "A manager at a desk beside a tall stack of 47 quotes waiting for approval, while a rep asks for approval of Delta Fab at 12% and a buyer asks for an update on their quote",
    },
    {
      src: `${MANUAL_APPROVALS_IMG}/the-approval-drag-index-usd.webp`,
      name: "Every deal drags three weights behind it",
      alt: "A boat labelled deal $8.4K dragging a chain of three weights along the seabed: 2.9 days average wait for approval, 78% of quotes sent for review and 23% sent back at least once",
      caption: "The Approval Drag Index. Example from a 42-rep distribution team.",
    },
    {
      src: `${MANUAL_APPROVALS_IMG}/buyer-interest-cools.webp`,
      name: "Buyer interest cools while the quote waits",
      alt: "Four coffee cups cooling from day 0 when the buyer asks for a price, through waiting for approval and a resubmission, to day 3 when a competitor has already quoted",
      caption: "Cost #1: momentum loss. Illustrative example.",
    },
    {
      src: `${MANUAL_APPROVALS_IMG}/padding-the-discount.webp`,
      name: "Reps ask for more so they only ask once",
      alt: "A measuring jug filled to a 14% discount the rep asked for, with the 8% the buyer actually needed marked lower, showing 6 points of margin given away to avoid a second approval round",
      caption: "Cost #2: discount behaviour distortion. Illustrative example.",
    },
    {
      src: `${MANUAL_APPROVALS_IMG}/only-exceptions-get-caught.webp`,
      name: "Managers should only see what the sieve catches",
      alt: "Of 84 quotes poured into a sieve, 81 fall through to an auto-approved tray while three rocks stay behind: a −22% discount, 90-day terms and a custom clause, and the manager says only these three need me",
      caption: "Cost #3: managerial bandwidth. Illustrative example.",
    },
    {
      src: `${MANUAL_APPROVALS_IMG}/errors-snowball-after-signature.webp`,
      name: "Errors found after signature snowball",
      alt: "Snowballs growing as they roll downhill: a wrong SKU set-up becomes a rebill, a credit memo, delayed revenue and lost buyer trust",
      caption: "Cost #4: post-close revenue leakage. Illustrative example.",
    },
    {
      src: `${MANUAL_APPROVALS_IMG}/gatekeepers-vs-guardrails.webp`,
      name: "Gatekeepers stop everything. Guardrails stop risk.",
      alt: "Two roads to an order: on the policy-based road every quote queues at a barrier, while on the automated road with guardrails quotes flow freely and only one with a −22% discount pulls into a lay-by for manager review",
      caption: "Policy-based vs automated approval. Illustrative example.",
    },
    {
      src: `${MANUAL_APPROVALS_IMG}/most-approvals-are-rubber-stamps.webp`,
      name: "Most approval work is rubber-stamping",
      alt: "Two trays of approval requests: a smaller pile of about 40% that needed real judgment and a taller pile of about 60% low-risk requests being rubber-stamped",
      caption: "A simple self-diagnostic. Illustrative example.",
    },
  ],
  toc: [
    { id: "drag-index", label: "The Approval Drag Index" },
    { id: "momentum", label: "Cost #1: momentum" },
    { id: "discounts", label: "Cost #2: discounting" },
    { id: "bandwidth", label: "Cost #3: managers' time" },
    { id: "leakage", label: "Cost #4: leakage" },
    { id: "comparison", label: "Policy vs automated" },
    { id: "diagnostic", label: "Self-diagnostic" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Approve compliant quotes instantly",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Guardrails instead of gatekeepers",
    text: "Buyience checks every quote against margin floors and discount rules, approves what's compliant and routes only exceptions to a manager. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Quote approval terms",
    about: ["quote-approval-software", "approval-drag-index"],
    mentions: ["margin-guardrails", "exception-based-approval"],
    terms: [
      { id: "quote-approval-software", name: "Quote approval software", description: "Software that checks quotes against pricing, discount and contract rules and routes only exceptions for approval." },
      { id: "approval-drag-index", name: "Approval Drag Index", description: "Average approval time × share of quotes reviewed × resubmission rate, a measure of how much approvals slow sales." },
      { id: "margin-guardrails", name: "Margin guardrails", description: "Minimum margins and discount limits a quote must stay within to be approved automatically." },
      { id: "exception-based-approval", name: "Exception-based approval", description: "An approval model where only quotes that break the rules go to a person." },
    ],
  },
  product: {
    name: "Nova Core",
    url: "/nova-core",
    description:
      "B2B quoting and commerce platform with AI-assisted quote drafting, a Digital Sales Room, discount approvals, margin floor enforcement and multi-warehouse stock.",
  },
};

const MANUAL_QUOTING = "why-manual-b2b-quoting-is-costing-you-deals";
const MANUAL_QUOTING_IMG = `/blog/${MANUAL_QUOTING}`;

const manualQuotingGuide: BlogGuide = {
  seoTitle: "Why Manual B2B Quoting Is Costing You Deals | Buyience",
  metaDescription:
    "Manual B2B quoting loses deals after “Create quote”: price checks, approvals and ERP checks. Why faster templates don't help and the four workflow layers that do.",
  dek: "Manual quoting isn't slow to create quotes. It's slow to decide them, and that's where deals leak.",
  updatedAt: "2026-12-22",
  articleSection: "Quoting",
  tags: ["Quoting", "Approvals", "Sales operations"],
  keywords: [
    "manual B2B quoting",
    "B2B quoting software",
    "quote workflow",
    "deal leakage",
    "quote approvals",
    "customer-specific pricing",
    "CPQ for B2B",
    "time to quote",
    "discount creep",
    "quote to order",
  ],
  audience: "B2B sales, revenue operations and commercial leaders whose quotes involve custom prices, terms or approvals",
  wordCount: 1350,
  timeRequired: "PT7M",
  images: [
    {
      src: `${MANUAL_QUOTING_IMG}/the-gap-after-create-quote.webp`,
      name: "Deals fall through the gap after “Create quote”",
      alt: "A rope bridge between a rep holding a finished quote and a buyer asking for one, with the middle planks missing over a chasm labelled price check, approval, ERP check and revision",
    },
    {
      src: `${MANUAL_QUOTING_IMG}/logged-as-competitive-loss-usd.webp`,
      name: "Logged as a competitive loss. Really a quoting failure.",
      alt: "An open case file: the CRM page shows Delta Fab $6.2K closed lost with reason competitive loss and a LOST stamp, while handwritten notes show the quote waited on a travelling approver until a competitor quoted in 48 hours",
      caption: "The hidden cost: deal leakage. Illustrative example.",
    },
    {
      src: `${MANUAL_QUOTING_IMG}/build-time-vs-wait-time.webp`,
      name: "A faster quote screen saves the shortest part",
      alt: "A tape measure where building the quote takes 20 minutes, a tiny first segment, followed by price check, a two-day approval, ERP check and a revision, about 3 days in total",
      caption: "Why teams misdiagnose the problem. Illustrative example.",
    },
    {
      src: `${MANUAL_QUOTING_IMG}/the-quote-is-the-fruit.webp`,
      name: "The quote is the fruit. The decisions are the roots.",
      alt: "A tree with a quote PDF hanging from it above ground, and roots underground labelled which price applies, what can this rep approve, who signs off exceptions and do the terms match ERP",
      caption: "Quoting is a process, not a document. Illustrative example.",
    },
    {
      src: `${MANUAL_QUOTING_IMG}/the-rules-walk-out-the-door.webp`,
      name: "When the rep leaves, the pricing rules leave too",
      alt: "A rep carries a box of sticky notes such as Apex old 6% discount and ask Ravi above 10% towards the exit, while the CRM screen on the empty desk shows no pricing rules or approvals recorded",
      caption: "Where manual quoting breaks. Illustrative example.",
    },
    {
      src: `${MANUAL_QUOTING_IMG}/four-layers-under-a-quote.webp`,
      name: "A quote that works sits on four layers",
      alt: "A four-tier cake with a quote on top: data access, decision logic, approval routing and audit trail, each described alongside",
      caption: "Quoting is a workflow problem. Illustrative example.",
    },
  ],
  toc: [
    { id: "hidden-cost", label: "The hidden cost" },
    { id: "misdiagnosis", label: "The misdiagnosis" },
    { id: "where-it-breaks", label: "Where it breaks" },
    { id: "workflow-problem", label: "A workflow problem" },
    { id: "what-software-solves", label: "What software should solve" },
    { id: "signs", label: "The signs" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Stop losing deals after “Create quote”",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Quotes decided by rules, not inboxes",
    text: "Buyience builds quotes from live customer prices, applies your discount rules and routes only exceptions for approval. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "B2B quoting terms",
    about: ["manual-quoting", "quote-workflow"],
    mentions: ["deal-leakage", "discount-creep"],
    terms: [
      { id: "manual-quoting", name: "Manual quoting", description: "Building and approving quotes with spreadsheets, email approvals, PDFs and people looking up prices." },
      { id: "quote-workflow", name: "Quote workflow", description: "The chain of decisions behind a quote: price, authority, approvals and ERP terms." },
      { id: "deal-leakage", name: "Deal leakage", description: "Deals lost while a quote waits on internal steps, often logged as competitive losses." },
      { id: "discount-creep", name: "Discount creep", description: "Discounts that grow over time because they're the quickest way to get a stuck deal moving." },
    ],
  },
  product: {
    name: "Nova Core",
    url: "/nova-core",
    description:
      "B2B quoting and commerce platform with AI-assisted quote drafting, a Digital Sales Room, discount approvals, margin floor enforcement and multi-warehouse stock.",
  },
};

const MACH_MODERN = "mach-architecture-for-modern-b2b-commerce";
const MACH_MODERN_IMG = `/blog/${MACH_MODERN}`;

const machModernGuide: BlogGuide = {
  seoTitle: "How MACH Architecture Enables Modern B2B Commerce | Buyience",
  metaDescription:
    "Why monolithic platforms can't keep up with B2B pricing, ERP sync and new channels, what microservices, API-first, cloud-native and headless solve, and where Buyience fits.",
  dek: "Modern B2B commerce outgrew the monolith. MACH lets pricing, integrations and channels change on their own.",
  updatedAt: "2026-12-22",
  articleSection: "Technology",
  tags: ["MACH architecture", "Headless commerce", "B2B platforms"],
  keywords: [
    "MACH architecture B2B",
    "B2B commerce architecture",
    "headless B2B commerce",
    "microservices commerce",
    "API-first commerce",
    "composable commerce",
    "monolithic ecommerce platform",
    "ERP integration",
    "contract pricing",
    "multi-channel B2B",
  ],
  audience: "CTOs, digital commerce leaders and B2B operations teams deciding how to modernise their commerce platform",
  wordCount: 1700,
  timeRequired: "PT8M",
  images: [
    {
      src: `${MACH_MODERN_IMG}/the-cracking-monolith.webp`,
      name: "B2B commerce has outgrown the monolith",
      alt: "A tall stone monolith carved with storefront, pricing logic, orders, approvals, ERP integration and catalog, cracking where a developer drills in a mobile channel while a manager asks for contract pricing and the next release is Q3",
    },
    {
      src: `${MACH_MODERN_IMG}/a-shelf-of-four-tools-usd.webp`,
      name: "Four tools, each solving a real B2B problem",
      alt: "A shelf holding a chest of separate drawers for pricing, orders, inventory and customers, a chalkboard of API calls, a balloon that can grow, and a tablet and phone showing the same price, labelled microservices, API-first, cloud-native and headless",
      caption: "What MACH really means. Illustrative example.",
    },
    {
      src: `${MACH_MODERN_IMG}/a-translator-for-the-erp-usd.webp`,
      name: "Give the ERP its own translator",
      alt: "An interpreter wearing headphones stands between the ERP, which speaks in codes like MATNR and NETPR, and commerce, which speaks in M8 hex bolt, Delta Fab and $11.82, labelled ERP adapter service, one job: translate both ways",
      caption: "Complex ERP integration. Illustrative example.",
    },
    {
      src: `${MACH_MODERN_IMG}/one-projector-many-screens-usd.webp`,
      name: "One commerce layer, every screen your buyers use",
      alt: "A projector labelled commerce layer beams the same $11.82 price onto four screens: self-service portal, sales quoting app, procurement system and distributor storefront",
      caption: "Multi-channel buyer experiences. Illustrative example.",
    },
    {
      src: `${MACH_MODERN_IMG}/trapped-in-the-bottle.webp`,
      name: "Customisations trap you on an old version",
      alt: "A ship in a bottle labelled platform v4.2 whose sails read plugins, config tables and special cases, too big to come back out through the neck for an upgrade to v6",
      caption: "Why monolithic platforms struggle. Illustrative example.",
    },
    {
      src: `${MACH_MODERN_IMG}/commerce-inside-their-system-usd.webp`,
      name: "Your catalog lives inside the buyer's system",
      alt: "A buyer's purchasing portal with a new requisition where one supplier is a stale PDF, one needs an email, and your live catalog with prices and add to requisition buttons is embedded directly",
      caption: "Headless as the B2B experience layer. Illustrative example.",
    },
    {
      src: `${MACH_MODERN_IMG}/the-conductor-layer.webp`,
      name: "Buyience conducts. Specialist systems play their part.",
      alt: "A conductor labelled Buyience on a podium leads four musicians labelled ERP, PIM, CMS and payments, each reading from their own music stand",
      caption: "Where Buyience fits in a MACH stack. Illustrative example.",
    },
    {
      src: `${MACH_MODERN_IMG}/tanker-vs-speedboat.webp`,
      name: "Monoliths turn like tankers, MACH like speedboats",
      alt: "A long oil tanker labelled monolith makes a wide slow turn of about 6 months, while a small speedboat labelled MACH turns tightly in about 3 weeks",
      caption: "Architecture as a competitive advantage. Illustrative example.",
    },
  ],
  toc: [
    { id: "architecture-crisis", label: "The architecture crisis" },
    { id: "what-mach-means", label: "What MACH means" },
    { id: "solving-complexity", label: "Solving B2B complexity" },
    { id: "why-monoliths-struggle", label: "Why monoliths struggle" },
    { id: "headless-experience-layer", label: "Headless experience layer" },
    { id: "where-buyience-fits", label: "Where Buyience fits" },
    { id: "competitive-advantage", label: "Competitive advantage" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "B2B commerce built for a MACH stack",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Add a B2B commerce layer without replacing your stack",
    text: "Buyience runs contract pricing, approvals, quotes and orders through APIs and connects to your ERP, PIM and channels. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "MACH architecture terms",
    about: ["mach-architecture", "headless-commerce"],
    mentions: ["microservices", "api-first", "monolithic-platform"],
    terms: [
      { id: "mach-architecture", name: "MACH architecture", description: "An approach built on microservices, API-first design, cloud-native infrastructure and headless delivery." },
      { id: "headless-commerce", name: "Headless commerce", description: "Commerce logic kept separate from the screens buyers use, so any channel can run on it through APIs." },
      { id: "microservices", name: "Microservices", description: "Small independent services, such as pricing or orders, that can be changed and scaled on their own." },
      { id: "api-first", name: "API-first", description: "Designing every capability to be called through an API, not only through a user interface." },
      { id: "monolithic-platform", name: "Monolithic platform", description: "A platform where storefront, business logic and integrations share one codebase and release together." },
    ],
  },
  product: {
    name: "Buyience MACH architecture",
    url: "/mach-architecture",
    description:
      "API-first, headless B2B commerce layer for contract pricing, approvals, quotes and orders that connects to your ERP, PIM, CMS and payment systems.",
  },
};

const AI_QUOTE_ENGINE = "ai-quote-engine-for-b2b-commerce";
const AI_QUOTE_ENGINE_IMG = `/blog/${AI_QUOTE_ENGINE}`;

const aiQuoteEngineGuide: BlogGuide = {
  seoTitle: "Quote in B2B & AI Quote Engine: How It Works | Buyience",
  metaDescription:
    "Why B2B quotes stall at handoffs, where rule-based CPQ hits its limits and how an AI quote engine gives decision support on context, pricing and approvals.",
  dek: "B2B quotes don't lack pricing rules. They lack decision support at the moment the quote is built.",
  updatedAt: "2026-12-21",
  articleSection: "AI Quoting",
  tags: ["AI quoting", "CPQ", "Quoting"],
  keywords: [
    "AI quote engine",
    "B2B quoting",
    "AI quoting software",
    "CPQ for B2B",
    "rule-based CPQ",
    "quote approvals",
    "quote to order",
    "pricing guidance",
    "customer-specific pricing",
    "B2B sales quoting",
  ],
  audience: "B2B sales, revenue operations and commercial leaders at growing companies with complex pricing and approvals",
  wordCount: 950,
  timeRequired: "PT5M",
  images: [
    {
      src: `${AI_QUOTE_ENGINE_IMG}/juggling-every-quote.webp`,
      name: "Every B2B quote is a juggling act",
      alt: "A rep juggles four balls labelled customer expectations, margin targets, operational feasibility and approval workflows while a colleague asks if the margin is approved and a buyer asks for an update",
    },
    {
      src: `${AI_QUOTE_ENGINE_IMG}/the-relay-that-stalls.webp`,
      name: "Every handoff waits, and the buyer doesn't",
      alt: "A relay track where sales, finance and operations stand with hourglasses between them labelled waits on finance, waits on clarity and checks too late, while the buyer past the finish line has moved on",
      caption: "Why quoting breaks down. Illustrative example.",
    },
    {
      src: `${AI_QUOTE_ENGINE_IMG}/the-rulebook-that-keeps-growing.webp`,
      name: "Rule-based CPQ grows with every exception",
      alt: "Three rulebooks on a shelf growing from 38 to 140 to 412 rules, covered in exception tabs, with sticky notes like ask finance above 500 units, labelled enforces rules but doesn't learn from outcomes",
      caption: "The limits of rule-based quoting. Illustrative example.",
    },
    {
      src: `${AI_QUOTE_ENGINE_IMG}/the-co-driver-not-the-driver.webp`,
      name: "AI reads the road. Your rep still drives.",
      alt: "A car where the AI co-driver reads notes such as similar deals closed at 8–11% off and this discount drops below the margin floor, while the rep at the wheel chooses the price",
      caption: "What an AI quote engine changes. Illustrative example.",
    },
    {
      src: `${AI_QUOTE_ENGINE_IMG}/the-quote-line.webp`,
      name: "Five stops on every quote, with a loop back",
      alt: "A transit line with five stations, context, configure, price, approve and learn, and a green learning loop carrying outcomes back to the start",
      caption: "How the Buyience AI quote engine works. Illustrative example.",
    },
    {
      src: `${AI_QUOTE_ENGINE_IMG}/the-right-sized-lift.webp`,
      name: "Too heavy, too manual, or the right size",
      alt: "A huge crane labelled enterprise CPQ, a person straining to push a quote crate labelled spreadsheets and email, and a forklift labelled Buyience lifting the quote easily",
      caption: "Why this matters for growing B2B teams. Illustrative example.",
    },
  ],
  toc: [
    { id: "why-quoting-breaks", label: "Why quoting breaks" },
    { id: "rule-based-limits", label: "Limits of rule-based CPQ" },
    { id: "what-ai-changes", label: "What AI changes" },
    { id: "how-it-works", label: "How it works" },
    { id: "part-of-the-platform", label: "Part of the platform" },
    { id: "growing-teams", label: "For growing teams" },
    { id: "closing-thought", label: "Closing thought" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Quote with context, not guesswork",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Give every rep the context of your best deals",
    text: "Buyience shows similar deals, margin impact and risk while quotes are built, and routes only unusual ones for approval. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "AI quoting terms",
    about: ["ai-quote-engine", "decision-support"],
    mentions: ["cpq", "learning-loop"],
    terms: [
      { id: "ai-quote-engine", name: "AI quote engine", description: "Software that uses past quotes and outcomes to give context and guidance while a new quote is built." },
      { id: "decision-support", name: "Decision support", description: "Information shown at the moment of a decision, such as similar deals and margin impact, without making the decision." },
      { id: "cpq", name: "CPQ", description: "Configure, price, quote: software that builds quotes from predefined product and pricing rules." },
      { id: "learning-loop", name: "Learning loop", description: "Feeding accepted, revised and rejected quote outcomes back so future guidance improves." },
    ],
  },
  product: {
    name: "Buyience AI Quote Engine",
    url: "/ai-quote-engine",
    description:
      "AI-assisted B2B quoting with customer context, pricing guidance, margin visibility and approval routing, built into the Buyience commerce platform.",
  },
};

const HEADLESS_ARCH = "b2b-commerce-and-headless-architecture";
const HEADLESS_ARCH_IMG = `/blog/${HEADLESS_ARCH}`;

const headlessArchGuide: BlogGuide = {
  seoTitle: "B2B Commerce and Headless Architecture: What It Solves | Buyience",
  metaDescription:
    "What headless architecture solves for B2B commerce, what it doesn't, how it differs from composable and monolithic, and when a B2B business actually needs it.",
  dek: "Headless changes how buyers reach your commerce, not what it can do. In B2B, the hard part is the backend.",
  updatedAt: "2026-12-21",
  articleSection: "Technology",
  tags: ["Headless commerce", "Composable commerce", "B2B platforms"],
  keywords: [
    "headless B2B commerce",
    "headless architecture",
    "headless vs composable",
    "monolithic commerce",
    "composable commerce",
    "B2B buyer portal",
    "B2B commerce architecture",
    "API-first commerce",
    "B2B sales tools",
    "when to go headless",
  ],
  audience: "B2B commerce, IT and operations leaders deciding whether headless architecture is worth it",
  wordCount: 1900,
  timeRequired: "PT9M",
  images: [
    {
      src: `${HEADLESS_ARCH_IMG}/one-motor-many-attachments.webp`,
      name: "Headless swaps the attachment, not the motor",
      alt: "A stand mixer whose motor is labelled backend: pricing, quotes, orders, approvals, with a whisk labelled buyer portal fitted and a dough hook and beater labelled sales tool and partner portal hanging on a rail of frontends you can swap",
    },
    {
      src: `${HEADLESS_ARCH_IMG}/repainting-meant-rewiring.webp`,
      name: "In a monolith, repainting meant rewiring",
      alt: "A painter on a ladder repaints a house front while a cutaway shows tangled wires behind the wall, and an electrician says a new paint colour means rewiring pricing and orders first, six weeks",
      caption: "Why headless emerged. Illustrative example.",
    },
    {
      src: `${HEADLESS_ARCH_IMG}/a-new-front-on-the-same-back-room.webp`,
      name: "A new storefront doesn't fix what's behind it",
      alt: "A shiny buyer portal facade propped up by wooden struts, while behind it a person works at a desk with price_list_FINAL_v7.xlsx, a pile of approvals and notes saying check the spreadsheet and email Ravi",
      caption: "Why headless alone doesn't solve B2B. Illustrative example.",
    },
    {
      src: `${HEADLESS_ARCH_IMG}/one-backend-many-frontends.webp`,
      name: "One backend powering every interface you need",
      alt: "One backend socket feeds a power strip that runs a laptop buyer portal, a tablet sales tool, a phone partner portal and a monitor regional site",
      caption: "Where headless adds value in B2B. Illustrative example.",
    },
    {
      src: `${HEADLESS_ARCH_IMG}/monolith-headless-composable.webp`,
      name: "Three ways to build the same commerce system",
      alt: "Three figurines on plinths: a monolithic one cast in one grey piece, a headless one whose coloured head floats above a grey body joined by an API line, and a composable one built from separate coloured blocks",
      caption: "Headless vs composable vs monolithic. Illustrative example.",
    },
    {
      src: `${HEADLESS_ARCH_IMG}/off-the-rack-or-tailor-made.webp`,
      name: "Off the rack fits most. Tailor-made when it pays.",
      alt: "A rail of ready-made shirts listing when a standard storefront is enough, and a tailor at a dress form listing when to go headless: several buyer segments, custom tools, regions on one backend and developers to run it",
      caption: "When a B2B business needs headless. Illustrative example.",
    },
    {
      src: `${HEADLESS_ARCH_IMG}/table-stakes-and-the-winning-hand.webp`,
      name: "Headless becomes table stakes. Workflows win.",
      alt: "A card table where a chip stack labelled API-first and headless is the ante everyone pays, and the winning hand is four cards: customer pricing, quote workflow, approvals and ERP integration",
      caption: "The future of headless in B2B. Illustrative example.",
    },
  ],
  toc: [
    { id: "what-is-headless", label: "What is headless?" },
    { id: "why-headless-emerged", label: "Why headless emerged" },
    { id: "headless-alone", label: "Why headless alone isn't enough" },
    { id: "where-headless-helps", label: "Where headless helps" },
    { id: "headless-vs-composable", label: "Headless vs composable" },
    { id: "how-buyience-thinks", label: "How Buyience thinks about it" },
    { id: "when-you-need-headless", label: "When you need headless" },
    { id: "future-of-headless", label: "The future" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "B2B workflows first, any frontend on top",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Fix the backend that every frontend depends on",
    text: "Buyience handles customer pricing, quotes, approvals and orders, and exposes them through APIs for any portal or tool. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Commerce architecture terms",
    about: ["headless-architecture", "composable-commerce"],
    mentions: ["monolithic-architecture", "api"],
    terms: [
      { id: "headless-architecture", name: "Headless architecture", description: "A setup where the frontend is separate from the backend and talks to it through APIs." },
      { id: "composable-commerce", name: "Composable commerce", description: "Commerce built from independent, swappable components such as pricing, catalog, orders and payments." },
      { id: "monolithic-architecture", name: "Monolithic architecture", description: "Frontend, business logic and data built and deployed as one application." },
      { id: "api", name: "API", description: "A defined interface that lets one system request data or actions from another." },
    ],
  },
  product: {
    name: "Buyience platform",
    url: "/platform-overview",
    description:
      "Workflow-first B2B commerce layer for customer pricing, quoting, CPQ, approvals and orders, with APIs for custom buyer portals, sales tools and partner interfaces.",
  },
};

const WHAT_IS_B2B_EC = "what-is-b2b-ecommerce-a-complete-guide";
const WHAT_IS_B2B_EC_IMG = `/blog/${WHAT_IS_B2B_EC}`;

const whatIsB2bEcommerceGuide: BlogGuide = {
  seoTitle: "B2B E-commerce: What It Is, Why It Matters and How Platforms Support It | Buyience",
  metaDescription:
    "What B2B ecommerce is, how it differs from B2C, how it evolved, the core platform components, the advantages for mid-market businesses and when you're ready for it.",
  dek: "B2B ecommerce isn't a storefront with a cart. It's infrastructure for negotiated prices, quotes, approvals and long relationships.",
  updatedAt: "2026-12-22",
  articleSection: "B2B",
  tags: ["B2B ecommerce", "B2B platforms", "Customer pricing"],
  keywords: [
    "what is B2B ecommerce",
    "B2B ecommerce platform",
    "B2B vs B2C ecommerce",
    "B2B ecommerce features",
    "customer-specific pricing",
    "quote to order",
    "B2B self-service",
    "B2B approval workflows",
    "mid-market B2B",
    "B2B ecommerce guide",
  ],
  audience: "Owners, sales and operations leaders at manufacturers, distributors and wholesalers evaluating B2B ecommerce",
  wordCount: 2000,
  timeRequired: "PT10M",
  images: [
    {
      src: `${WHAT_IS_B2B_EC_IMG}/b2b-doesnt-fit-in-a-cart.webp`,
      name: "B2B buying doesn't fit in a shopping cart",
      alt: "A person pushes a small shopping cart next to a full pallet of boxes tagged contract price, needs approval, net 60 terms and ships in 3 lots",
    },
    {
      src: `${WHAT_IS_B2B_EC_IMG}/vending-machine-vs-relationship-usd.webp`,
      name: "B2C is a vending machine. B2B is a relationship.",
      alt: "On one side a shopper at a vending machine where everything costs $2.00; on the other a sales rep, buyer and approver at a table agreeing a contract rate, net 60 terms, three deliveries and monthly reorders since 2021",
      caption: "What makes B2B ecommerce different. Illustrative example.",
    },
    {
      src: `${WHAT_IS_B2B_EC_IMG}/layers-of-b2b-selling.webp`,
      name: "Each layer fixed what the last one couldn't",
      alt: "Rock strata showing B2B selling over time: paper order books at the bottom, then online catalogs with call for price, then clunky ERP B2B modules, and modern B2B platforms on top with a person planting a flag labelled today",
      caption: "How B2B ecommerce has evolved. Illustrative example.",
    },
    {
      src: `${WHAT_IS_B2B_EC_IMG}/six-gears-of-b2b-commerce.webp`,
      name: "Six parts that have to turn together",
      alt: "Six interlocking gears labelled product catalog, customer-specific pricing, quote to order, orders and invoicing, self-service and sales help, and roles and approvals",
      caption: "Core components of a B2B ecommerce platform. Illustrative example.",
    },
    {
      src: `${WHAT_IS_B2B_EC_IMG}/buyer-and-rep-on-one-quote-usd.webp`,
      name: "Buyer and rep work on the same quote",
      alt: "A buyer and a sales rep stand on either side of one large screen showing quote Q-1042 for Apex Infra, with two live cursors: the buyer adding items and the rep suggesting a bulk tier",
      caption: "Self-service and sales-assisted buying. Illustrative example.",
    },
    {
      src: `${WHAT_IS_B2B_EC_IMG}/same-price-every-time-usd.webp`,
      name: "Same customer, same item, same price every time",
      alt: "Three reps working prices out by hand hold up three different prices for the same Apex order, $11.40, $12.10 and $11.82, while three reps using a pricing engine all hold up $11.82",
      caption: "Advantages of B2B ecommerce. Illustrative example.",
    },
    {
      src: `${WHAT_IS_B2B_EC_IMG}/one-product-many-prices-usd.webp`,
      name: "One product, six right prices",
      alt: "A box of M8 hex bolts hangs from a mobile surrounded by six price tags: list price $12.50, Apex contract $11.40, 500+ boxes $10.90, distributor tier $9.80, promo till 31 March $11.20 and North region $12.05",
      caption: "Why B2B ecommerce is harder than it looks. Illustrative example.",
    },
  ],
  toc: [
    { id: "what-is-b2b-ecommerce", label: "What is B2B ecommerce?" },
    { id: "how-it-evolved", label: "How it evolved" },
    { id: "core-components", label: "Core components" },
    { id: "advantages", label: "Advantages" },
    { id: "why-its-harder", label: "Why it's harder" },
    { id: "how-buyience-approaches-it", label: "How Buyience approaches it" },
    { id: "are-you-ready", label: "Are you ready?" },
    { id: "future", label: "The future" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "B2B ecommerce on the platform you already use",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Add real B2B buying to your store",
    text: "Buyience adds customer pricing, quotes, approvals and sales-assisted ordering on top of your existing platform and ERP. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "B2B ecommerce terms",
    about: ["b2b-ecommerce", "customer-specific-pricing"],
    mentions: ["quote-to-order", "sales-assisted-buying", "approval-workflow"],
    terms: [
      { id: "b2b-ecommerce", name: "B2B ecommerce", description: "Digital infrastructure for business-to-business buying, from discovery to ordering, fulfilment and payment." },
      { id: "customer-specific-pricing", name: "Customer-specific pricing", description: "Prices that differ by customer based on contracts, volume tiers, segments or individual agreements." },
      { id: "quote-to-order", name: "Quote to order", description: "The workflow that turns a buyer's request into a quote, an accepted quote and an order." },
      { id: "sales-assisted-buying", name: "Sales-assisted buying", description: "Buying where a sales rep helps the customer choose, configure or price an order." },
      { id: "approval-workflow", name: "Approval workflow", description: "Routing a purchase or quote to the people who must approve it before it goes ahead." },
    ],
  },
  product: {
    name: "Buyience platform",
    url: "/platform-overview",
    description:
      "B2B commerce layer that adds customer-specific pricing, quote-to-order, CPQ, approvals and sales-assisted buying to existing ecommerce platforms and ERPs.",
  },
};

const COMPOSABLE_B2B = "composable-commerce-for-b2b-businesses";
const COMPOSABLE_B2B_IMG = `/blog/${COMPOSABLE_B2B}`;

const composableB2bGuide: BlogGuide = {
  seoTitle: "Composable Commerce: What It Really Means for Modern B2B Businesses | Buyience",
  metaDescription:
    "What composable commerce means in operational terms for B2B: how it differs from customisation and headless, why it emerged, its benefits and when it's the right choice.",
  dek: "Composable commerce isn't a buzzword. It's how B2B teams change one capability without rebuilding everything.",
  updatedAt: "2026-12-21",
  articleSection: "Technology",
  tags: ["Composable commerce", "MACH architecture", "B2B platforms"],
  keywords: [
    "composable commerce B2B",
    "what is composable commerce",
    "composable vs monolithic",
    "composable vs headless",
    "MACH architecture",
    "B2B commerce architecture",
    "vendor lock-in",
    "technical debt ecommerce",
    "modular commerce",
    "B2B layer for Shopify",
  ],
  audience: "B2B commerce, IT and operations leaders at mid-market manufacturers and distributors weighing composable commerce",
  wordCount: 1600,
  timeRequired: "PT8M",
  images: [
    {
      src: `${COMPOSABLE_B2B_IMG}/swap-a-carriage-keep-the-train.webp`,
      name: "Swap a carriage. Keep the train running.",
      alt: "A train labelled your store pulls carriages for catalog, quotes, contract pricing and orders, while a crane lifts away the old pricing carriage that the new contract pricing carriage replaced",
    },
    {
      src: `${COMPOSABLE_B2B_IMG}/pull-one-thread.webp`,
      name: "Customising a monolith: pull one thread, it all moves",
      alt: "A purple sweater sewn with patches labelled custom quote plugin, approval workaround and freight rule #12, unravelling at the sleeve as someone changing the pricing logic pulls a thread",
      caption: "Composable isn't customisation. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_B2B_IMG}/waiting-at-the-vendors-gate.webp`,
      name: "Locked to one vendor's roadmap",
      alt: "Two people wait at a padlocked gate with a sign reading vendor roadmap: contract pricing maybe next year, next to a note saying the upgrade is postponed again with 40 customisations to retest",
      caption: "Why composable commerce emerged. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_B2B_IMG}/calm-on-top-paddling-below.webp`,
      name: "Calm on the surface, paddling hard below",
      alt: "A duck glides calmly above the water labelled buyer portal while its feet paddle hard underwater among customer-specific pricing, quotes and approvals, account hierarchies and stock visibility by warehouse",
      caption: "Why composable commerce is different in B2B. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_B2B_IMG}/beds-that-grow-at-their-own-pace.webp`,
      name: "Each capability grows at its own pace",
      alt: "Three garden beds: pricing with new seedlings being watered and replanted every month, a product catalog of large stable bushes, and orders with plants pruned each quarter",
      caption: "Operational benefits for B2B teams. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_B2B_IMG}/a-b2b-trailer.webp`,
      name: "Hitch a B2B trailer. Keep the bike you ride.",
      alt: "A motorbike labelled your platform, Shopify, BigCommerce or WooCommerce, tows a trailer labelled Buyience B2B layer carrying crates for quotes, customer pricing, CPQ and sales rooms",
      caption: "How Buyience approaches composable commerce. Illustrative example.",
    },
    {
      src: `${COMPOSABLE_B2B_IMG}/a-trail-not-a-leap.webp`,
      name: "Composable is a trail, not a leap",
      alt: "A hiker starts up a mountain trail with three stops: start where friction is highest, make that workflow modular, and evolve as you grow",
      caption: "When composable commerce is the right choice. Illustrative example.",
    },
  ],
  toc: [
    { id: "what-is-composable", label: "What is composable commerce?" },
    { id: "why-it-emerged", label: "Why it emerged" },
    { id: "b2b-is-different", label: "Why B2B is different" },
    { id: "misconceptions", label: "Misconceptions" },
    { id: "mach-principles", label: "MACH principles" },
    { id: "operational-benefits", label: "Operational benefits" },
    { id: "how-buyience-approaches-it", label: "How Buyience approaches it" },
    { id: "when-its-right", label: "When it's right" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Composable B2B without replatforming",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Add the B2B layer your platform is missing",
    text: "Buyience adds quotes, customer pricing, CPQ and sales rooms to Shopify, BigCommerce or WooCommerce through APIs. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Composable commerce terms",
    about: ["composable-commerce", "best-fit-assembly"],
    mentions: ["customisation", "vendor-lock-in", "mach"],
    terms: [
      { id: "composable-commerce", name: "Composable commerce", description: "Commerce assembled from independent components connected through APIs, each changeable on its own." },
      { id: "best-fit-assembly", name: "Best-fit assembly", description: "Choosing each capability to match operational needs instead of taking one vendor's full suite." },
      { id: "customisation", name: "Customisation", description: "Changing a monolithic platform from the inside, which often adds technical debt and upgrade risk." },
      { id: "vendor-lock-in", name: "Vendor lock-in", description: "Dependence on one vendor's platform and roadmap because replacing it means replacing everything." },
      { id: "mach", name: "MACH", description: "Microservices, API-first, cloud-native and headless: the principles commonly behind composable commerce." },
    ],
  },
  product: {
    name: "Buyience MACH architecture",
    url: "/mach-architecture",
    description:
      "Modular, API-first B2B layer that adds quote-to-order, customer-specific pricing, CPQ and digital sales rooms to existing ecommerce platforms.",
  },
};

const WHAT_IS_MACH = "what-is-mach-architecture-a-complete-guide";
const WHAT_IS_MACH_IMG = `/blog/${WHAT_IS_MACH}`;

const whatIsMachGuide: BlogGuide = {
  seoTitle: "What Is MACH Architecture? A Complete Guide for B2B Commerce | Buyience",
  metaDescription:
    "What MACH architecture is, what microservices, API-first, cloud-native and headless mean, how MACH works in B2B commerce, how it compares with monoliths and when to adopt it.",
  dek: "MACH builds commerce from independent services, so B2B teams can change, add or scale one part without rebuilding the rest.",
  updatedAt: "2026-12-22",
  articleSection: "Technology",
  tags: ["MACH architecture", "Composable commerce", "B2B platforms"],
  keywords: [
    "what is MACH architecture",
    "MACH architecture B2B",
    "microservices API-first cloud-native headless",
    "MACH vs monolithic",
    "composable commerce",
    "headless commerce",
    "B2B commerce architecture",
    "API-first commerce",
    "cloud-native commerce",
    "MACH alliance principles",
  ],
  audience: "CTOs, IT and digital commerce leaders at B2B companies evaluating their commerce architecture",
  wordCount: 1600,
  timeRequired: "PT8M",
  images: [
    {
      src: `${WHAT_IS_MACH_IMG}/a-ship-of-containers.webp`,
      name: "Commerce built like a container ship",
      alt: "A container ship carrying separate containers for catalog, pricing, inventory, orders, customers, payments, search and tax while a drone lowers a new AI quoting container into a gap",
    },
    {
      src: `${WHAT_IS_MACH_IMG}/four-keys-on-one-ring.webp`,
      name: "Four keys, one ring",
      alt: "Four keys on one key ring lettered M, A, C and H: microservices to change one part safely, API-first to connect any system, cloud-native to scale with demand and headless for any screen with the same logic",
      caption: "What MACH stands for. Illustrative example.",
    },
    {
      src: `${WHAT_IS_MACH_IMG}/the-commerce-switchboard-usd.webp`,
      name: "One price request, four services answer",
      alt: "A storefront asking for 500 M8 hex bolts for Apex Infra connects by four cables to a switchboard of services, product data, inventory, customer rules and contract pricing, and gets back $10.90 a box, 620 in stock, net 60 terms",
      caption: "How MACH works in B2B commerce. Illustrative example.",
    },
    {
      src: `${WHAT_IS_MACH_IMG}/scale-the-busy-part.webp`,
      name: "Monoliths scale it all. MACH scales the busy part.",
      alt: "On one side three copies of one large robot labelled whole platform; on the other small robots for catalog, pricing and customers, with only the orders robot copied three times",
      caption: "MACH vs monolithic architecture. Illustrative example.",
    },
    {
      src: `${WHAT_IS_MACH_IMG}/outgrowing-the-shell.webp`,
      name: "When the business outgrows the platform's shell",
      alt: "A hermit crab too big for its cracked shell, with signs reading integrations take months, releases wait for big deploys, tech debt slows every change and new business models don't fit, next to a modular shell with room to grow",
      caption: "When to consider MACH. Illustrative example.",
    },
  ],
  toc: [
    { id: "what-is-mach", label: "What is MACH?" },
    { id: "what-mach-stands-for", label: "What MACH stands for" },
    { id: "how-mach-works", label: "How it works in B2B" },
    { id: "mach-vs-monolithic", label: "MACH vs monolithic" },
    { id: "benefits", label: "Key benefits" },
    { id: "mach-and-composable", label: "MACH and composable" },
    { id: "when-to-consider", label: "When to consider MACH" },
    { id: "misconceptions", label: "Misconceptions" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "B2B commerce built on MACH",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "Add MACH-based B2B commerce to your stack",
    text: "Buyience runs pricing, quoting, inventory and orders as API-first services that connect to your ERP and channels. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "MACH architecture terms",
    about: ["mach-architecture", "microservices"],
    mentions: ["api-first", "cloud-native", "headless"],
    terms: [
      { id: "mach-architecture", name: "MACH architecture", description: "Commerce built on microservices, API-first design, cloud-native infrastructure and headless delivery." },
      { id: "microservices", name: "Microservices", description: "Small independent services, each owning one capability with its own data and releases." },
      { id: "api-first", name: "API-first", description: "Every function is designed to be used through a well-defined API from the start." },
      { id: "cloud-native", name: "Cloud-native", description: "Software built for cloud environments, with automatic scaling and managed infrastructure." },
      { id: "headless", name: "Headless", description: "Frontends kept separate from backend business logic and connected through APIs." },
    ],
  },
  product: {
    name: "Buyience MACH architecture",
    url: "/mach-architecture",
    description:
      "API-first, cloud-native B2B commerce services for pricing, quoting, inventory and orders that connect to ERPs, CPQ tools and any frontend.",
  },
};

const WHAT_IS_BUYIENCE = "what-is-buyience-a-mordern-b2b-commerce-platform";
const WHAT_IS_BUYIENCE_IMG = `/blog/${WHAT_IS_BUYIENCE}`;

const whatIsBuyienceGuide: BlogGuide = {
  seoTitle: "What Is Buyience? An API-Driven B2B Commerce Platform | Buyience",
  metaDescription:
    "What Buyience is, who it's for and how its modules for orders, inventory, pricing, payments, suppliers and storefronts work together on a MACH-based, API-first platform.",
  dek: "One modular platform for how B2B products are sold, priced, fulfilled and replenished, without enterprise lock-in.",
  updatedAt: "2026-12-22",
  articleSection: "B2B Platforms",
  tags: ["Buyience", "B2B platforms", "MACH architecture"],
  keywords: [
    "what is Buyience",
    "Buyience B2B commerce platform",
    "API-driven B2B commerce",
    "composable B2B platform",
    "B2B order management",
    "B2B inventory management",
    "Nova Core",
    "AI quote engine",
    "MACH architecture platform",
    "B2B platform for distributors",
  ],
  audience: "Owners and operations, sales and IT leaders at growing manufacturers, distributors, wholesalers and brands",
  wordCount: 1550,
  timeRequired: "PT8M",
  images: [
    {
      src: `${WHAT_IS_BUYIENCE_IMG}/one-hive-many-modules.webp`,
      name: "One hive, many modules, one shared structure",
      alt: "A honeycomb whose cells are Buyience modules such as AI quote engine, customer pricing, orders, inventory, storefront, payments, suppliers, analytics, integrations, customer portals, Nova Core and digital sales room around a central shared data model cell",
    },
    {
      src: `${WHAT_IS_BUYIENCE_IMG}/islands-and-paper-planes.webp`,
      name: "Data lives on islands. Paper planes carry it across.",
      alt: "Separate islands labelled ERP, CRM, spreadsheets, email, storefront and portal, with paper planes carrying data between them",
      caption: "Why B2B commerce infrastructure is failing. Illustrative example.",
    },
    {
      src: `${WHAT_IS_BUYIENCE_IMG}/clip-on-what-you-need.webp`,
      name: "Start with the core. Clip on what you need.",
      alt: "A backpack with a core pocket for orders and inventory and clip-on pouches for customer portal and advanced pricing, with analytics and supplier workflows pouches waiting to be added",
      caption: "The Buyience philosophy. Illustrative example.",
    },
    {
      src: `${WHAT_IS_BUYIENCE_IMG}/one-level-in-every-tube.webp`,
      name: "Stock changes once. Every screen shows it.",
      alt: "Four connected glass vessels labelled customer portal, sales tool, warehouse and reports all show the same level of 620 in stock after an order shipped updates stock once",
      caption: "One source of truth. Illustrative example.",
    },
    {
      src: `${WHAT_IS_BUYIENCE_IMG}/the-margin-net-usd.webp`,
      name: "Nova Core advises. You decide. The floor holds.",
      alt: "A rep on a trapeze holding a $11.40 price while a coach on a platform calls out win probability 72% and margin 21%, above a safety net labelled margin floor 18%",
      caption: "Automation and intelligence with Nova Core. Illustrative example.",
    },
    {
      src: `${WHAT_IS_BUYIENCE_IMG}/the-right-fit.webp`,
      name: "Built for growing B2B merchants",
      alt: "Three shoes: a small sneaker for very small catalogs, a sturdy work boot for growing B2B merchants marked Buyience fits here, and a shoe being made on a cobbler's last for fully bespoke builds",
      caption: "Who Buyience is built for. Illustrative example.",
    },
  ],
  toc: [
    { id: "why-infrastructure-fails", label: "Why infrastructure fails" },
    { id: "what-is-buyience", label: "What is Buyience?" },
    { id: "philosophy", label: "The philosophy" },
    { id: "built-on-mach", label: "Built on MACH" },
    { id: "one-source-of-truth", label: "One source of truth" },
    { id: "core-modules", label: "Core modules" },
    { id: "nova-core", label: "Nova Core" },
    { id: "who-its-for", label: "Who it's for" },
    { id: "faq", label: "FAQ" },
  ],
  sideCta: {
    title: "Try Buyience on your catalog",
    text: "14-day free trial. No credit card required.",
    label: "Start free trial",
    href: "https://app.buyience.com/register",
  },
  cta: {
    title: "One platform for how B2B actually sells",
    text: "Orders, inventory, customer pricing, quoting and payments on one data model, connected to your ERP. 14-day free trial, no card required.",
    primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
    secondary: { label: "Book a demo", href: "/request-a-demo" },
  },
  glossary: {
    name: "Buyience platform terms",
    about: ["buyience", "operational-commerce-platform"],
    mentions: ["nova-core", "shared-data-model", "margin-floor"],
    terms: [
      { id: "buyience", name: "Buyience", description: "An API-driven, MACH-based B2B commerce platform for growing manufacturers, distributors, wholesalers and brands." },
      { id: "operational-commerce-platform", name: "Operational commerce platform", description: "A platform that connects how products are sold, priced, fulfilled, replenished and analysed." },
      { id: "nova-core", name: "Nova Core", description: "Buyience's AI layer for win probability, margin guidance, line-item insights and the digital sales room." },
      { id: "shared-data-model", name: "Shared data model", description: "One consistent set of inventory, customer, pricing and order data used by every module and channel." },
      { id: "margin-floor", name: "Margin floor", description: "The lowest margin allowed on a line or quote, enforced with warnings and approvals." },
    ],
  },
  product: {
    name: "Nova Core",
    url: "/nova-core",
    description:
      "B2B quoting and commerce platform with AI-assisted quote drafting, a Digital Sales Room, discount approvals, margin floor enforcement and multi-warehouse stock.",
  },
};

export const blogGuides: Record<string, BlogGuide> = {
  [WHAT_IS_BUYIENCE]: whatIsBuyienceGuide,
  [WHAT_IS_MACH]: whatIsMachGuide,
  [COMPOSABLE_B2B]: composableB2bGuide,
  [WHAT_IS_B2B_EC]: whatIsB2bEcommerceGuide,
  [HEADLESS_ARCH]: headlessArchGuide,
  [AI_QUOTE_ENGINE]: aiQuoteEngineGuide,
  [MACH_MODERN]: machModernGuide,
  [MANUAL_QUOTING]: manualQuotingGuide,
  [MANUAL_APPROVALS]: manualApprovalsGuide,
  [CSP_SCALE]: customerPricingScaleGuide,
  [REORDER_BROKEN]: reorderBrokenGuide,
  [ERP_VS_COMMERCE]: erpVsCommerceGuide,
  [HEADLESS_COST]: headlessCostGuide,
  [ERP_FAIL]: erpIntegrationsFailGuide,
  [UCP_READY]: ucpReadinessGuide,
  [COMPOSABLE_DG]: composableDecisionGuide,
  [AIQ_REAL]: aiQuoteRealityGuide,
  [MFG2026]: manufacturers2026Guide,
  [Q2O]: quoteToOrderGuide,
  [MANUAL_MARGIN]: manualMarginGuide,
  [VOLDISC]: volumeDiscountGuide,
  [TURNAROUND]: turnaroundGuide,
  [REPEAT]: repeatPricingGuide,
  [SELFSERVE]: selfServiceGuide,
  [GIFT_SCALE]: giftScaleGuide,
  [OUTGROW]: outgrowShopifyGuide,
  [GIFT_ORDERS]: giftOrdersGuide,
  [NETTERMS]: netTermsGuide,
  [MULTIWH]: multiWarehouseGuide,
  [SEASONAL]: seasonalGuide,
  [GIFT_QUOTE]: giftQuoteGuide,
  [GIFT_RFP]: giftRfpGuide,
  [DSR]: dsrGuide,
  [HEADLESS]: headlessGuide,
  [S2Q]: s2qGuide,
  [LEGACY]: legacyGuide,
  [CPQ]: cpqGuide,
  [MARGIN]: marginGuide,
  [SUPPLIER]: supplierGuide,
  [WINPROB]: winProbabilityGuide,
  [NEGOTIATION]: negotiationGuide,
  [WOO]: wooGuide,
  [STOREFRONT]: storefrontGuide,
  [ACCOUNTING]: accountingGuide,
  [ZOHO]: zohoGuide,
  [STOREHIPPO]: storehippoGuide,
  [INVENTORY]: inventoryGuide,
  [ORDER_ENTRY]: orderEntryGuide,
  [TIERED]: {
    seoTitle: "Tiered Pricing for Distributors: Fastener & MRO Setup Guide | Buyience",
    metaDescription:
      "Set up tiered pricing for fastener and MRO distribution: customer tiers, volume breaks, contract prices and margin floors, in five practical steps.",
    dek: "A five-step guide to tiered pricing for fastener and MRO distributors: customer tiers, volume breaks, contract pricing, exception approvals and a rollout that keeps active accounts on side.",
    updatedAt: "2026-12-15",
    articleSection: "Pricing & Margin",
    tags: ["Tiered pricing", "Fastener distribution", "MRO pricing"],
    keywords: [
      "tiered pricing",
      "tiered pricing for distributors",
      "B2B tiered pricing",
      "customer pricing tiers",
      "volume breaks",
      "quantity breaks",
      "volume discounts wholesale",
      "customer-specific pricing",
      "contract pricing",
      "margin floor",
      "fastener pricing",
      "MRO pricing",
    ],
    audience: "Fastener and MRO distributors, pricing managers, sales leaders",
    wordCount: 2122,
    timeRequired: "PT9M",
    images: [
      {
        src: `${TIERED_IMG}/tiered-pricing-two-layers.webp`,
        name: "Tiered pricing works in two layers",
        alt: "Customer tier and volume break combining into one line-item price for fastener and MRO distributors",
      },
      {
        src: `${TIERED_IMG}/customer-tier-signals.webp`,
        name: "Assign customer pricing tiers from measurable signals",
        alt: "Four measurable signals mapped to four customer pricing tiers, each with a discount range off list price",
        caption: "Tiers come from signals you can measure and defend. The discount ranges shown are illustrative.",
      },
      {
        src: `${TIERED_IMG}/volume-breaks-margin-floor.webp`,
        name: "Volume breaks tested against the margin floor",
        alt: "Volume breaks for commodity fasteners and specialty MRO items, each staying above its own margin floor",
        caption:
          "Each product category gets its own volume breaks and its own margin floor. The margins shown are illustrative.",
      },
      {
        src: `${TIERED_IMG}/pricing-precedence-stack.webp`,
        name: "Contract pricing sits on top of tier and volume logic",
        alt: "Pricing precedence: contract price over customer tier plus volume break, over list price, with the margin floor beneath",
        caption:
          "Contract prices override only where they're defined. Everything else falls through to tier and volume logic.",
      },
      {
        src: `${TIERED_IMG}/exception-approval-flow.webp`,
        name: "Only below-floor prices need approval",
        alt: "Approval flow: quote lines above the margin floor are priced automatically; below-floor lines are routed for approval and logged",
        caption: "Only below-floor prices need sign-off. Every pricing exception is logged.",
      },
      {
        src: `${TIERED_IMG}/tiered-pricing-rollout-plan.webp`,
        name: "Rolling out a new tiered pricing structure",
        alt: "Five-step tiered pricing rollout: map existing customers, review outliers, notify accounts, go live, monitor exceptions",
        caption: "Map first, review the outliers, and communicate before anything changes.",
      },
      {
        src: `${TIERED_IMG}/why-spreadsheets-break.webp`,
        name: "Why tiered pricing outgrows spreadsheets",
        alt: "4 customer tiers times 4 volume breaks times 10,000 SKUs equals 160,000 price points",
        caption: "An example catalog: 160,000 price points before a single contract or exception is added.",
      },
    ],
    toc: [
      { id: "two-layers", label: "The two layers" },
      { id: "step-1", label: "Step 1 · Customer tiers" },
      { id: "step-2", label: "Step 2 · Volume breaks" },
      { id: "step-3", label: "Step 3 · Contract pricing" },
      { id: "step-4", label: "Step 4 · Exceptions" },
      { id: "step-5", label: "Step 5 · Rollout" },
      { id: "spreadsheets", label: "Where spreadsheets fail" },
      { id: "nova-core", label: "How Nova Core handles this" },
      { id: "faq", label: "FAQ" },
    ],
    sideCta: {
      title: "See it on your catalog",
      text: "14-day free trial. No credit card required.",
      label: "Start free trial",
      href: "https://app.buyience.com/register",
    },
    cta: {
      title: "Map your tiers and breaks against your real catalog",
      text: "Buyience offers a 14-day free trial with full access to every feature — no credit card required to start.",
      primary: { label: "Start free trial", href: "https://app.buyience.com/register" },
      secondary: { label: "Request a demo", href: "/request-a-demo" },
    },
    howTo: {
      name: "How to set up tiered pricing for fastener and MRO distribution",
      description:
        "Five steps to build customer tiers and volume breaks that combine at the line-item level and protect margin.",
      totalTime: "P30D",
      supply: [
        "Trailing 12-month order history by customer",
        "SKU cost and margin data by category",
        "Current effective pricing per account",
      ],
      tool: ["Pricing engine or CPQ that applies rules at line-item level"],
      steps: [
        {
          id: "step-1",
          name: "Define customer tiers",
          text: "Base 3–5 customer pricing tiers on measurable signals: trailing 12-month volume, relationship length, payment reliability and contractual commitment. Give each tier a discount range off list price.",
          image: 1,
        },
        {
          id: "step-2",
          name: "Build volume breaks per category",
          text: "Group SKUs by category and margin profile, set 3–4 quantity breaks per group, test each break against the margin floor, and check breaks against real order sizes.",
          image: 2,
        },
        {
          id: "step-3",
          name: "Layer contract pricing on top",
          text: "Let negotiated rates override tier and volume logic only where explicitly defined, scoped to named SKUs or categories with an end date.",
          image: 3,
        },
        {
          id: "step-4",
          name: "Set up exception approvals",
          text: "Allow pricing inside the structure without approval, route anything below the margin floor for sign-off, and log every exception.",
          image: 4,
        },
        {
          id: "step-5",
          name: "Roll out to existing customers",
          text: "Map existing accounts into the new tiers based on current effective pricing, review outliers individually, and notify accounts before prices change.",
          image: 5,
        },
      ],
    },
    glossary: {
      name: "Tiered pricing terms for distributors",
      about: ["tiered-pricing", "volume-break"],
      mentions: ["customer-tier", "contract-pricing", "margin-floor"],
      terms: [
        {
          id: "tiered-pricing",
          name: "Tiered pricing",
          description:
            "A pricing structure where the unit price depends on the customer's tier and the quantity ordered on the line.",
        },
        {
          id: "customer-tier",
          name: "Customer tier",
          description:
            "A customer segment, such as Standard, Preferred or Strategic, assigned from measurable signals and given a discount range off list price.",
        },
        {
          id: "volume-break",
          name: "Volume break",
          description:
            "A quantity threshold on a single order line at which the unit price drops; also called a quantity break.",
        },
        {
          id: "contract-pricing",
          name: "Contract pricing",
          description:
            "A negotiated price that overrides tier and volume logic only for the SKUs or categories, and the period, it explicitly covers.",
        },
        {
          id: "margin-floor",
          name: "Margin floor",
          description: "The lowest margin a line can be sold at without approval.",
        },
        {
          id: "all-units-pricing",
          name: "All-units pricing",
          description:
            "A volume break model in which every unit on the line is repriced once the threshold is reached.",
        },
        {
          id: "graduated-pricing",
          name: "Graduated pricing",
          description: "A volume break model in which only the units above each threshold get the lower price.",
        },
      ],
    },
    product: {
      name: "Nova Core",
      url: "/ai-quote-engine",
      description:
        "B2B commerce and AI quoting platform that applies customer-specific pricing, volume breaks and contract pricing at the line-item level and enforces margin floors.",
    },
  },
};

export function getBlogGuide(slug: string): BlogGuide | undefined {
  return blogGuides[slug];
}
