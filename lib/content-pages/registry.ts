/**
 * Commercial content pages that live outside /blog: comparisons, alternatives
 * and industry pages. Each entry's body is MDX at
 * `content/<section>/<slug>.mdx` and is rendered by `ContentArticlePage`.
 *
 * Comparison and pricing content goes stale fastest, so every page carries a
 * visible published and updated date. Bump `updatedAt` whenever competitor
 * pricing or feature rows are re-checked.
 */

export type ContentSection = "compare" | "alternatives" | "solutions" | "integrations" | "guides" | "pricing";

export type ContentCover = {
  src: string;
  alt: string;
  width: number;
  height: number;
};

export type ContentPage = {
  section: ContentSection;
  slug: string;
  /** Browser / search title. */
  metaTitle: string;
  /** Meta description. */
  description: string;
  /** On-page H1. */
  h1: string;
  /** Answer-first opening shown under the H1. */
  dek: string;
  /** Short name used in breadcrumbs and cards. */
  shortName: string;
  /** One line for hub cards. */
  cardBlurb?: string;
  /** Chip shown above the H1. */
  label: string;
  authorName: string;
  publishedAt: string;
  updatedAt: string;
  cover?: ContentCover;
};

const TEAM = "Buyience team";

export const contentPages: ContentPage[] = [
  {
    section: "alternatives",
    slug: "storehippo-alternative",
    shortName: "StoreHippo alternative",
    h1: "A StoreHippo alternative for wholesale distributors",
    metaTitle: "A StoreHippo alternative for wholesale distributors | Buyience",
    description: "Do you need several storefronts, or do your dealers just need different prices on the same products? Start there.",
    dek: "Do you need several storefronts, or do your dealers just need different prices on the same products? Start there.",
    cardBlurb: "Do you need several storefronts, or do your dealers just need different prices on the same products? Start there.",
    label: "Alternatives",
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-22",
  },
  {
    section: "alternatives",
    slug: "zoho-commerce-alternative",
    shortName: "Zoho Commerce alternative",
    h1: "A Zoho Commerce alternative for wholesale distributors",
    metaTitle: "A Zoho Commerce alternative for wholesale distributors | Buyience",
    description: "If your team already runs Zoho Inventory, trace one negotiated order before deciding whether to change storefronts.",
    dek: "If your team already runs Zoho Inventory, trace one negotiated order before deciding whether to change storefronts.",
    cardBlurb: "If your team already runs Zoho Inventory, trace one negotiated order before deciding whether to change storefronts.",
    label: "Alternatives",
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-22",
  },
  {
    section: "alternatives",
    slug: "zoey-alternative",
    shortName: "Zoey alternative",
    h1: "A Zoey alternative for wholesale distributors",
    metaTitle: "A Zoey alternative for wholesale distributors | Buyience",
    description: "A rep taking orders in a warehouse with patchy reception has different needs from a desk team revising quotes all day.",
    dek: "A rep taking orders in a warehouse with patchy reception has different needs from a desk team revising quotes all day.",
    cardBlurb: "A rep taking orders in a warehouse with patchy reception has different needs from a desk team revising quotes all day.",
    label: "Alternatives",
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-22",
  },
  {
    section: "alternatives",
    slug: "cloudfy-alternative",
    shortName: "Cloudfy alternative",
    h1: "A Cloudfy alternative for wholesale distributors",
    metaTitle: "A Cloudfy alternative for wholesale distributors | Buyience",
    description: "Where does the final selling price come from? The answer matters more than the number of products in your catalogue.",
    dek: "Where does the final selling price come from? The answer matters more than the number of products in your catalogue.",
    cardBlurb: "Where does the final selling price come from? The answer matters more than the number of products in your catalogue.",
    label: "Alternatives",
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-22",
  },
  {
    section: "solutions",
    slug: "electrical-and-plumbing",
    shortName: "Electrical & plumbing",
    h1: "B2B ecommerce for electrical and plumbing distributors",
    metaTitle: "B2B ecommerce for electrical and plumbing distributors | Buyience",
    description: "A contractor asks for cable by the metre, conduit by the length and fittings by the box. Make the selling unit clear before quoting the job.",
    dek: "A contractor asks for cable by the metre, conduit by the length and fittings by the box. Make the selling unit clear before quoting the job.",
    cardBlurb: "A contractor asks for cable by the metre, conduit by the length and fittings by the box. Make the selling unit clear before quoting the job.",
    label: "Solutions",
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-22",
  },
  {
    section: "solutions",
    slug: "chemicals-and-lubricants",
    shortName: "Chemicals & lubricants",
    h1: "B2B ecommerce for chemical and lubricant distributors",
    metaTitle: "B2B ecommerce for chemical and lubricant distributors | Buyience",
    description: "A 20-litre pail and a 210-litre drum can contain the same grade and still have very different delivered margins. Quote them separately.",
    dek: "A 20-litre pail and a 210-litre drum can contain the same grade and still have very different delivered margins. Quote them separately.",
    cardBlurb: "A 20-litre pail and a 210-litre drum can contain the same grade and still have very different delivered margins. Quote them separately.",
    label: "Solutions",
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-22",
  },
  {
    section: "guides",
    slug: "b2b-ecommerce-platform-india",
    shortName: "Buyience in India",
    h1: "B2B ecommerce for distributors in India",
    metaTitle: "B2B ecommerce for distributors in India | Buyience",
    description: "Give dealers a place to reorder at their agreed rates and keep your sales team involved when a project needs a negotiated quote.",
    dek: "Give dealers a place to reorder at their agreed rates and keep your sales team involved when a project needs a negotiated quote.",
    cardBlurb: "Give dealers a place to reorder at their agreed rates and keep your sales team involved when a project needs a negotiated quote.",
    label: "India",
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-22",
  },
  {
    section: "pricing",
    slug: "b2b-ecommerce-platform-cost-comparison",
    shortName: "Platform costs",
    h1: "How much does a B2B ecommerce platform cost?",
    metaTitle: "How much does a B2B ecommerce platform cost? | Buyience",
    description: "Compare the first year and the renewal year separately. A lower monthly subscription can take years to recover its setup costs.",
    dek: "Compare the first year and the renewal year separately. A lower monthly subscription can take years to recover its setup costs.",
    cardBlurb: "Compare the first year and the renewal year separately. A lower monthly subscription can take years to recover its setup costs.",
    label: "Pricing",
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-22",
  },
  {
    section: "integrations",
    slug: "paytm",
    shortName: "Paytm",
    h1: "Paytm payments for B2B orders",
    metaTitle: "Paytm payments for B2B orders | Buyience",
    description: "Set up Paytm for dealer checkout and give your team a repeatable way to investigate payments when a buyer loses the connection.",
    dek: "Set up Paytm for dealer checkout and give your team a repeatable way to investigate payments when a buyer loses the connection.",
    cardBlurb: "Connect a Paytm merchant account and test payments in staging.",
    label: "Payments",
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },

  // ── /compare children ─────────────────────────────────────────────
  {
    section: "compare",
    slug: "buyience-vs-sparklayer-b2b-layer-or-standalone-b2b-platform",
    metaTitle: "Buyience vs SparkLayer: B2B Layer or Standalone B2B Platform",
    description:
      "SparkLayer adds B2B ordering to an existing store. Buyience is a standalone B2B platform built around quoting, margin control and negotiation. Compared on price, capability and track record.",
    h1: "Buyience vs SparkLayer: B2B Layer or Standalone B2B Platform",
    dek: "SparkLayer adds B2B ordering to a store you already run on Shopify, BigCommerce, Wix or WooCommerce. Buyience is a standalone B2B platform built around quoting, margin control and negotiation. If your buyers reorder from a known price list, SparkLayer is cheaper and more proven. If every order starts as a negotiated quote, that is what Buyience is for.",
    shortName: "Buyience vs SparkLayer",
    cardBlurb: "A B2B layer on your existing store vs a quoting-led B2B platform.",
    label: "Comparison",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-22",
  },
  {
    section: "compare",
    slug: "buyience-vs-zoey-for-b2b-distributors-pricing-field-sales-and-quoting-compared",
    metaTitle: "Buyience vs Zoey for B2B Distributors: Pricing, Field Sales and Quoting Compared",
    description:
      "Zoey and Buyience sell to the same distributor buyer. Zoey has an offline mobile sales app and built-in CRM. Buyience costs far less and focuses on quoting, margin control and negotiation.",
    h1: "Buyience vs Zoey for B2B Distributors: Pricing, Field Sales and Quoting Compared",
    dek: "Zoey and Buyience sell to the same buyer: a distributor or manufacturer replacing phone, fax and email ordering. Zoey is the mature option with a native offline mobile sales app and built-in CRM. Buyience costs far less and focuses on quoting, margin control and negotiation. The field-sales question usually decides it.",
    shortName: "Buyience vs Zoey",
    cardBlurb: "Same buyer, very different price. The field-sales question decides it.",
    label: "Comparison",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-22",
  },
  {
    section: "compare",
    slug: "buyience-vs-turis-wholesale-ordering-or-industrial-quoting",
    metaTitle: "Buyience vs Turis: Wholesale Ordering or Industrial Quoting",
    description:
      "Turis is a wholesale ordering platform for apparel, furniture and consumer goods. Buyience is built for industrial distribution and MRO, where quotes are negotiated and margins are thin.",
    h1: "Buyience vs Turis: Wholesale Ordering or Industrial Quoting",
    dek: "Turis is a wholesale ordering platform aimed at apparel, furniture and consumer goods brands that sell to retailers. Buyience is built for industrial distribution and MRO, where quotes are negotiated and margins are thin. Both can quote, so the deciding factors are the kind of buyer you serve and how you want to pay.",
    shortName: "Buyience vs Turis",
    cardBlurb: "Consumer-goods wholesale ordering vs industrial distribution quoting.",
    label: "Comparison",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-22",
  },
  {
    section: "compare",
    slug: "buyience-vs-cloudfy-which-b2b-ecommerce-platform-fits-your-company-size",
    metaTitle: "Buyience vs Cloudfy: Which B2B Ecommerce Platform Fits Your Company Size",
    description:
      "Cloudfy is a B2B ecommerce platform built around your ERP. Buyience is built for smaller distributors without one. Compared on ERP links, setup, quoting, pricing and company size.",
    h1: "Buyience vs Cloudfy: Which B2B Ecommerce Platform Fits Your Company Size",
    dek: "Cloudfy is a B2B ecommerce platform for manufacturers, distributors and wholesalers, with connectors for more than 20 ERPs. Buyience is built for smaller distributors who have no ERP, or only accounting software. The right choice depends on your size and, even more, on which system already decides your prices.",
    shortName: "Buyience vs Cloudfy",
    cardBlurb: "Built around your ERP vs built for distributors without one.",
    label: "Comparison",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-22",
  },
  // Moved from /blog with a 301 (see next.config.ts).
  {
    section: "compare",
    slug: "buyience-vs-shopify-plus-for-b2b-which-fits-wholesale-distributors",
    metaTitle: "Buyience vs Shopify Plus for B2B: Which Fits Wholesale Distributors",
    description:
      "An honest comparison of Shopify Plus and Buyience for wholesale distributors in 2026 — where each genuinely fits, what Shopify's native B2B now covers, and where quoting-led selling needs something else.",
    h1: "Buyience vs Shopify Plus for B2B: Which Fits Wholesale Distributors",
    dek: "Shopify Plus and Buyience solve different problems. Shopify is catalogue-and-checkout commerce with a strong B2B layer added — excellent if your wholesale motion is buyers logging in and ordering from a catalogue at their agreed prices. Buyience is quoting-and-negotiation commerce — built for distributors whose deals are won or lost on how fast and how accurately they can quote, revise, and negotiate. If most of your revenue arrives through self-service reordering, Shopify is likely the better fit. If most of it arrives through quotes, it probably isn't.",
    shortName: "Buyience vs Shopify Plus",
    cardBlurb: "Catalogue-and-checkout commerce vs quoting-and-negotiation commerce.",
    label: "Comparison",
    authorName: "Girish.K",
    publishedAt: "2026-10-01",
    updatedAt: "2026-12-22",
    cover: {
      src: "/blog/buyience-vs-shopify-plus/off-the-rack-or-made-to-measure.webp",
      alt: "Buyers choose jackets with set prices from a rack for Shopify Plus, beside a tailor measuring a customer by tier, volume and contract for Buyience",
      width: 1600,
      height: 900,
    },
  },
  {
    section: "compare",
    slug: "buyience-vs-bigcommerce-b2b-edition-a-side-by-side-comparison",
    metaTitle: "Buyience vs BigCommerce B2B Edition: A Side-by-Side Comparison",
    description:
      "An honest side-by-side of BigCommerce B2B Edition and Buyience — native quoting, cost tiers, negotiation vs structured quotes, and which fit SMB distributors.",
    h1: "Buyience vs BigCommerce B2B Edition: A Side-by-Side Comparison",
    dek: "BigCommerce B2B Edition is a genuinely capable B2B platform with native quoting, company accounts, price lists and purchase order workflows — it is not a consumer cart with wholesale bolted on. The honest comparison with Buyience comes down to two things: cost tier, since B2B Edition is Enterprise-only with custom pricing, and what happens during negotiation rather than during quoting. If you have the budget and your quoting is structured rather than negotiated, B2B Edition is a strong choice.",
    shortName: "Buyience vs BigCommerce B2B Edition",
    cardBlurb: "Structured enterprise quoting vs negotiation-led quoting for SMBs.",
    label: "Comparison",
    authorName: "Girish.K",
    publishedAt: "2026-10-08",
    updatedAt: "2026-12-22",
    cover: {
      src: "/blog/buyience-vs-bigcommerce-b2b-edition/container-ship-and-tug.webp",
      alt: "A container ship for BigCommerce B2B Edition carrying eight labelled containers, beside a small Buyience tug for live negotiation and margin floors",
      width: 1600,
      height: 900,
    },
  },

  // ── /alternatives children ────────────────────────────────────────
  {
    section: "alternatives",
    slug: "sparklayer-alternative",
    metaTitle: "SparkLayer Alternative for Quote-Led B2B Sellers | Buyience",
    description:
      "Looking for a SparkLayer alternative? When a B2B app with a quoting add-on is enough, and when negotiated orders need an enforced margin floor and approvals.",
    h1: "A SparkLayer alternative for quote-led B2B sellers",
    dek: "If most of your orders are negotiated, look for a margin floor and an approval step that hold before a discounted quote goes out.",
    shortName: "SparkLayer alternative",
    cardBlurb:
      "When a B2B ordering layer on top of your store is enough, and when negotiated orders need a margin floor and approvals.",
    label: "Alternatives",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-22",
  },

  // ── /solutions children ───────────────────────────────────────────
  {
    section: "solutions",
    slug: "fasteners-and-mro",
    metaTitle: "B2B Quoting Software for Fastener and MRO Distributors | Buyience",
    description:
      "Buyience handles quoting, tiered pricing, margin floors and multi-warehouse stock for fastener and MRO distributors selling large catalogues on thin per-line margins.",
    h1: "B2B quoting and commerce software for fastener and MRO distributors",
    dek: "Fastener and MRO distribution has a particular shape: tens of thousands of near-identical parts, orders with fifty low-value lines, and per-line margins thin enough that a two percent discount matters. Buyience handles the quoting, pricing and stock side of that — holding your margin floor while a rep discounts, and letting repeat buyers reorder without a phone call.",
    shortName: "Fasteners & MRO",
    cardBlurb:
      "Quoting, tiered pricing, margin floors and multi-warehouse stock for large catalogues on thin per-line margins.",
    label: "Solutions",
    authorName: TEAM,
    publishedAt: "2026-12-16",
    updatedAt: "2026-12-22",
  },
  {
    section: "solutions",
    slug: "corporate-gifting",
    metaTitle: "Quoting Software for Corporate Gifting Companies | Buyience",
    description:
      "Buyience handles bespoke quoting, quantity price breaks, margin control and seasonal stock for corporate gifting companies selling branded gifts to business clients.",
    h1: "Quoting and order software for corporate gifting companies",
    dek: "Corporate gifting runs on custom quotes. Every enquiry is a different combination of product, branding, quantity and deadline, and most of the year’s revenue arrives in a few weeks. Buyience handles the quoting and order side: building a priced quote quickly, holding margin while the client negotiates, and keeping stock honest through the peak.",
    shortName: "Corporate gifting",
    cardBlurb:
      "Bespoke quoting, quantity price breaks, margin control and seasonal stock for branded corporate gifts.",
    label: "Solutions",
    authorName: TEAM,
    publishedAt: "2026-12-16",
    updatedAt: "2026-12-22",
  },
  {
    section: "solutions",
    slug: "manufacturers",
    metaTitle: "B2B Ecommerce and Quoting Software for Manufacturers | Buyience",
    description:
      "Quoting and commerce software for manufacturers selling to distributors: configurable products, pricing per distributor, and a margin floor enforced before the quote leaves.",
    h1: "Quoting and commerce software for manufacturers selling to distributors",
    dek: "Manufacturers selling through distributors quote differently from distributors selling to end users: configurable products, tiered pricing per distributor, and a quote that has to survive the trip to production and fulfilment. Buyience handles the quoting and order side, with your margin floor enforced before the quote leaves.",
    shortName: "Manufacturers",
    cardBlurb:
      "Configurable products, tiered pricing per distributor, and margin floors enforced before the quote leaves.",
    label: "Solutions",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-22",
  },

  // ── /integrations children (live integrations only — no Tally/Busy/soon) ──
  {
    section: "integrations",
    slug: "shopify",
    metaTitle: "Shopify B2B Integration | Buyience Nova Core",
    description: "Bring your Shopify catalogue into Buyience so reps can quote wholesale quantities against the products buyers already recognise.",
    h1: "Shopify B2B integration",
    dek: "Bring your Shopify catalogue into Buyience so reps can quote wholesale quantities against the products buyers already recognise.",
    shortName: "Shopify",
    cardBlurb: "Import Shopify products and categories for wholesale quoting.",
    label: "Commerce",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "woocommerce",
    metaTitle: "WooCommerce B2B Integration | Buyience Nova Core",
    description: "Let buyers request a bulk price from a WooCommerce product page while smaller orders continue through your usual cart.",
    h1: "WooCommerce B2B integration",
    dek: "Let buyers request a bulk price from a WooCommerce product page while smaller orders continue through your usual cart.",
    shortName: "WooCommerce",
    cardBlurb: "Offer a quote request beside the WooCommerce cart or in its place.",
    label: "Commerce",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "wordpress",
    metaTitle: "WordPress B2B Quote Plugin Integration | Buyience",
    description: "Use your WordPress site to give trade buyers a clear route from a product enquiry to a quote they can review and approve.",
    h1: "WordPress plugin integration",
    dek: "Use your WordPress site to give trade buyers a clear route from a product enquiry to a quote they can review and approve.",
    shortName: "WordPress",
    cardBlurb: "Publish a quote builder and buyer access through the NovaCore plugin.",
    label: "Commerce",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "stripe",
    metaTitle: "Stripe B2B Payments Integration | Buyience",
    description: "Give buyers a card payment option through your own Stripe account and make it easier for accounts staff to match a charge to the agreed order.",
    h1: "Stripe payments integration",
    dek: "Give buyers a card payment option through your own Stripe account and make it easier for accounts staff to match a charge to the agreed order.",
    shortName: "Stripe",
    cardBlurb: "Connect Stripe for card payments on wholesale orders.",
    label: "Payments",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "razorpay",
    metaTitle: "Razorpay Integration for India B2B Payments | Buyience",
    description: "Use Razorpay for dealer payments in India and give your accounts team a reliable way to reconcile an order with a gateway transaction.",
    h1: "Razorpay payments integration",
    dek: "Use Razorpay for dealer payments in India and give your accounts team a reliable way to reconcile an order with a gateway transaction.",
    shortName: "Razorpay",
    cardBlurb: "Offer Razorpay checkout through your own merchant account.",
    label: "Payments",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-22",
  },
  {
    section: "integrations",
    slug: "paypal",
    metaTitle: "PayPal Integration for B2B Checkout | Buyience",
    description: "Let buyers pay through PayPal while your team keeps the purchase order, payment reference and dispatch decision together.",
    h1: "PayPal payments integration",
    dek: "Let buyers pay through PayPal while your team keeps the purchase order, payment reference and dispatch decision together.",
    shortName: "PayPal",
    cardBlurb: "Add PayPal checkout for buyers who use a business wallet.",
    label: "Payments",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "klaviyo",
    metaTitle: "Klaviyo Integration for B2B Commerce Events | Buyience",
    description: "Connect a Buyience signup form to Klaviyo so new trade subscribers can receive a welcome email tailored to how they buy.",
    h1: "Klaviyo marketing integration",
    dek: "Connect a Buyience signup form to Klaviyo so new trade subscribers can receive a welcome email tailored to how they buy.",
    shortName: "Klaviyo",
    cardBlurb: "Route storefront newsletter signups into a selected Klaviyo list.",
    label: "Marketing",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "brevo",
    metaTitle: "Brevo Email Integration | Buyience Nova Core",
    description: "Send Buyience newsletter signups to a Brevo contact list and keep trade updates separate from day-to-day order correspondence.",
    h1: "Brevo email integration",
    dek: "Send Buyience newsletter signups to a Brevo contact list and keep trade updates separate from day-to-day order correspondence.",
    shortName: "Brevo",
    cardBlurb: "Organise newsletter subscribers in Brevo with lists and tags.",
    label: "Marketing",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "google-ads",
    metaTitle: "Google Ads Conversion Tracking Integration | Buyience",
    description: "Connect your Google Ads account to Buyience and distinguish a wholesale enquiry from a paid order when evaluating campaign results.",
    h1: "Google Ads integration",
    dek: "Connect your Google Ads account to Buyience and distinguish a wholesale enquiry from a paid order when evaluating campaign results.",
    shortName: "Google Ads",
    cardBlurb: "Connect Google Ads and check which campaign actions lead to business.",
    label: "Marketing",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "shiprocket",
    metaTitle: "Shiprocket Shipping Integration | Buyience",
    description: "Bring Shiprocket pickup locations into Buyience so your dispatch team can check where an order will leave from before booking collection.",
    h1: "Shiprocket shipping integration",
    dek: "Bring Shiprocket pickup locations into Buyience so your dispatch team can check where an order will leave from before booking collection.",
    shortName: "Shiprocket",
    cardBlurb: "Connect Shiprocket and match pickup locations to dispatch sites.",
    label: "Shipping",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "ga4",
    metaTitle: "Google Analytics 4 Integration | Buyience",
    description: "Use Google Analytics 4 to follow buyers from a landing page into the catalogue and identify where a purchasing journey needs attention.",
    h1: "Google Analytics 4 integration",
    dek: "Use Google Analytics 4 to follow buyers from a landing page into the catalogue and identify where a purchasing journey needs attention.",
    shortName: "GA4",
    cardBlurb: "Connect GA4 to measure how visitors use your storefront.",
    label: "Analytics",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "gtm",
    metaTitle: "Google Tag Manager Integration | Buyience",
    description: "Connect Google Tag Manager to your Buyience storefront so the marketing team can test tracking changes before publishing them.",
    h1: "Google Tag Manager integration",
    dek: "Connect Google Tag Manager to your Buyience storefront so the marketing team can test tracking changes before publishing them.",
    shortName: "GTM",
    cardBlurb: "Manage storefront measurement tags with a GTM container.",
    label: "Analytics",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "recaptcha",
    metaTitle: "reCAPTCHA Integration for Storefront Forms | Buyience",
    description: "Set up reCAPTCHA for your storefront and check that genuine buyers can still complete the forms your sales team relies on.",
    h1: "reCAPTCHA integration",
    dek: "Set up reCAPTCHA for your storefront and check that genuine buyers can still complete the forms your sales team relies on.",
    shortName: "reCAPTCHA",
    cardBlurb: "Configure reCAPTCHA with a site key and secret key.",
    label: "Infrastructure",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "indexnow",
    metaTitle: "IndexNow Integration for Storefront SEO | Buyience",
    description: "Use IndexNow to tell participating search engines which public catalogue pages have changed after a product launch or range update.",
    h1: "IndexNow integration",
    dek: "Use IndexNow to tell participating search engines which public catalogue pages have changed after a product launch or range update.",
    shortName: "IndexNow",
    cardBlurb: "Submit changed storefront URLs to participating search engines.",
    label: "Infrastructure",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
];

export const SECTION_META: Record<ContentSection, { name: string; hubPath: string | null; backLabel: string }> = {
  guides: { name: "Compare", hubPath: "/compare", backLabel: "All comparisons" },
  pricing: { name: "Pricing", hubPath: "/pricing", backLabel: "View pricing" },
  compare: { name: "Compare", hubPath: "/compare", backLabel: "All comparisons" },
  alternatives: { name: "Alternatives", hubPath: "/alternatives", backLabel: "All alternatives" },
  solutions: { name: "Solutions", hubPath: "/solutions", backLabel: "All solutions" },
  integrations: { name: "Integrations", hubPath: "/integrations", backLabel: "All integrations" },
};

export function getContentPages(section: ContentSection): ContentPage[] {
  return contentPages.filter((p) => p.section === section);
}

export function getContentPage(section: ContentSection, slug: string): ContentPage | undefined {
  return contentPages.find((p) => p.section === section && p.slug === slug);
}

export function contentPagePath(page: Pick<ContentPage, "section" | "slug">): string {
  if (page.section === "guides") return `/${page.slug}`;
  return `/${page.section}/${page.slug}`;
}
