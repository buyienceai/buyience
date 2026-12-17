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
    updatedAt: "2026-12-17",
  },
  {
    section: "alternatives",
    slug: "zoho-alternative",
    shortName: "Zoho Commerce alternative",
    h1: "A Zoho Commerce alternative for wholesale distributors",
    metaTitle: "A Zoho Commerce alternative for wholesale distributors | Buyience",
    description: "If your team already runs Zoho Inventory, trace one negotiated order before deciding whether to change storefronts.",
    dek: "If your team already runs Zoho Inventory, trace one negotiated order before deciding whether to change storefronts.",
    cardBlurb: "If your team already runs Zoho Inventory, trace one negotiated order before deciding whether to change storefronts.",
    label: "Alternatives",
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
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
    updatedAt: "2026-12-17",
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
    updatedAt: "2026-12-17",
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
    updatedAt: "2026-12-17",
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
    updatedAt: "2026-12-17",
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
    updatedAt: "2026-12-17",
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
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "paytm",
    shortName: "Paytm",
    h1: "Paytm payments for B2B orders",
    metaTitle: "Paytm payments for B2B orders | Buyience",
    description: "Connect your Paytm merchant account to Buyience and test a payment in staging before accepting live orders.",
    dek: "Connect your Paytm merchant account to Buyience and test a payment in staging before accepting live orders.",
    cardBlurb: "Connect your Paytm merchant account to Buyience and test a payment in staging before accepting live orders.",
    label: "Integrations",
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },

  // ── /compare children ─────────────────────────────────────────────
  {
    section: "compare",
    slug: "buyience-vs-sparklayer",
    metaTitle: "Buyience vs SparkLayer: B2B Layer or B2B Platform? | Buyience",
    description:
      "SparkLayer adds B2B ordering to an existing store. Buyience is a standalone B2B platform built around quoting, margin control and negotiation. Compared on price, capability and track record.",
    h1: "Buyience vs SparkLayer",
    dek: "SparkLayer adds B2B ordering to a store you already run on Shopify, BigCommerce, Wix or WooCommerce. Buyience is a standalone B2B platform built around quoting, margin control and negotiation. If your buyers reorder from a known price list, SparkLayer is cheaper and more proven. If every order starts as a negotiated quote, that is what Buyience is for.",
    shortName: "Buyience vs SparkLayer",
    cardBlurb: "A B2B layer on your existing store vs a quoting-led B2B platform.",
    label: "Comparison",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-15",
  },
  {
    section: "compare",
    slug: "buyience-vs-zoey",
    metaTitle: "Buyience vs Zoey for B2B Distributors | Buyience",
    description:
      "Zoey and Buyience sell to the same distributor buyer. Zoey has an offline mobile sales app and built-in CRM; Buyience costs a fraction as much and goes deeper on margin enforcement and negotiation.",
    h1: "Buyience vs Zoey",
    dek: "Zoey and Buyience sell to the same buyer: a distributor or manufacturer replacing phone, fax and email ordering. Zoey is the mature option with a native offline mobile sales app and built-in CRM. Buyience costs a fraction as much and goes deeper on margin enforcement and live negotiation. The field-sales question usually decides it.",
    shortName: "Buyience vs Zoey",
    cardBlurb: "Same buyer, very different price. The field-sales question decides it.",
    label: "Comparison",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-15",
  },
  {
    section: "compare",
    slug: "buyience-vs-turis",
    metaTitle: "Buyience vs Turis: Wholesale Ordering vs Industrial Quoting | Buyience",
    description:
      "Turis is a wholesale ordering platform for apparel, furniture and consumer goods. Buyience is built for industrial distribution and MRO, where quotes are negotiated and margins are thin.",
    h1: "Buyience vs Turis",
    dek: "Turis is a wholesale ordering platform aimed at apparel, textiles, furniture and consumer goods brands, at $249 per month flat. Buyience is built for industrial distribution and MRO, where quotes are negotiated and margins are thin. The difference is less about features than about which industry each was shaped by.",
    shortName: "Buyience vs Turis",
    cardBlurb: "Consumer-goods wholesale ordering vs industrial distribution quoting.",
    label: "Comparison",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-15",
  },
  {
    section: "compare",
    slug: "buyience-vs-cloudfy",
    metaTitle: "Buyience vs Cloudfy: B2B Ecommerce by Company Size | Buyience",
    description:
      "Cloudfy is an ERP-integrated B2B ecommerce platform for larger organisations. Buyience is built for smaller distributors without an ERP to surface. A comparison about company size, not features.",
    h1: "Buyience vs Cloudfy",
    dek: "Cloudfy is a B2B ecommerce platform for manufacturers, distributors and wholesalers, with deep ERP integration and an audience its own site lists as 501 to 10,000+ employees. Buyience is built for smaller distributors without an ERP to surface. This is a comparison about company size, not about which product is better.",
    shortName: "Buyience vs Cloudfy",
    cardBlurb: "ERP-first for larger organisations vs built for smaller distributors.",
    label: "Comparison",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-15",
  },
  // Moved from /blog with a 301 (see next.config.ts).
  {
    section: "compare",
    slug: "buyience-vs-shopify-plus",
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
    updatedAt: "2026-12-15",
    cover: {
      src: "/blog/covers/buyience-vs-shopify-plus-for-b2b-which-fits-wholesale-distributors-hero.png",
      alt: "Catalogue-led Shopify Plus ordering versus quote-led Buyience commerce",
      width: 1672,
      height: 941,
    },
  },
  {
    section: "compare",
    slug: "buyience-vs-bigcommerce",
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
    updatedAt: "2026-12-15",
    cover: {
      src: "/blog/covers/buyience-vs-bigcommerce-b2b-edition-a-side-by-side-comparison-different-strengths.png",
      alt: "BigCommerce B2B Edition catalogue flow versus Buyience quotation, negotiation, and margin control",
      width: 1672,
      height: 941,
    },
  },

  // ── /alternatives children ────────────────────────────────────────
  {
    section: "alternatives",
    slug: "sparklayer-alternative",
    metaTitle: "SparkLayer Alternative for Quote-Led B2B Sellers | Buyience",
    description:
      "Looking for a SparkLayer alternative? When a B2B app on your store is enough, and when quote-led selling needs a B2B platform with margin control and negotiation built in.",
    h1: "A SparkLayer alternative for sellers whose orders start as quotes",
    dek: "If SparkLayer already does what you need, stay with it: it is cheaper than Buyience and far better proven. The reason to look for an alternative is narrower. Your buyers do not reorder from a price list, they ask for a quote, negotiate it and then order. That needs a B2B platform built around quoting, not an ordering layer on top of a store.",
    shortName: "SparkLayer alternative",
    label: "Alternative",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-15",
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
    label: "Solutions",
    authorName: TEAM,
    publishedAt: "2026-12-16",
    updatedAt: "2026-12-16",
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
    label: "Solutions",
    authorName: TEAM,
    publishedAt: "2026-12-16",
    updatedAt: "2026-12-16",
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
    label: "Solutions",
    authorName: TEAM,
    publishedAt: "2026-12-15",
    updatedAt: "2026-12-15",
  },

  // ── /integrations children (live integrations only — no Tally/Busy/soon) ──
  {
    section: "integrations",
    slug: "shopify",
    metaTitle: "Shopify B2B Integration | Buyience Nova Core",
    description:
      "Connect Shopify to Buyience for B2B quoting, margin floors and negotiated orders while keeping your Shopify catalog and storefront in step.",
    h1: "Shopify B2B integration",
    dek: "Shopify runs the storefront buyers already know. Buyience sits beside it for the quote-to-order work Shopify is not built to do: customer-specific pricing, margin floors, and negotiation before the order is firm.",
    shortName: "Shopify",
    cardBlurb: "Catalog and orders in step with Nova Core quoting.",
    label: "Commerce",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "woocommerce",
    metaTitle: "WooCommerce B2B Integration | Buyience Nova Core",
    description:
      "Connect WooCommerce to Buyience for B2B quoting on WordPress — products and orders stay in sync while reps price with margin floors.",
    h1: "WooCommerce B2B integration",
    dek: "WooCommerce already runs many distributor storefronts. Buyience adds the quoting layer those stores lack: priced quotes from buyer history, enforced margin floors, and a path from quote to order without leaving the stack.",
    shortName: "WooCommerce",
    cardBlurb: "B2B quoting on WordPress with products and orders in sync.",
    label: "Commerce",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "wordpress",
    metaTitle: "WordPress B2B Quote Plugin Integration | Buyience",
    description:
      "Embed Buyience Nova Core quoting in WordPress so buyers request priced quotes without a separate portal rebuild.",
    h1: "WordPress plugin integration",
    dek: "If your site is already on WordPress, you do not need a second storefront to offer real B2B quotes. The Buyience plugin embeds Nova Core quoting where your buyers already work.",
    shortName: "WordPress",
    cardBlurb: "Embed Nova Core quoting in an existing WordPress site.",
    label: "Commerce",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "stripe",
    metaTitle: "Stripe B2B Payments Integration | Buyience",
    description:
      "Collect card payments and payment links on Buyience orders and invoices with automatic status updates via Stripe.",
    h1: "Stripe payments integration",
    dek: "When a quote becomes an order, payment still has to clear. Stripe handles cards and payment links on Buyience orders and invoices, with status flowing back automatically.",
    shortName: "Stripe",
    cardBlurb: "Cards and payment links on orders and invoices.",
    label: "Payments",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "razorpay",
    metaTitle: "Razorpay Integration for India B2B Payments | Buyience",
    description:
      "Accept India-first payments on Buyience — cards, UPI and netbanking with INR settlement through Razorpay.",
    h1: "Razorpay payments integration",
    dek: "India-first distributors need UPI and INR settlement as much as cards. Razorpay connects that payment mix to Buyience orders without a separate collections workflow.",
    shortName: "Razorpay",
    cardBlurb: "Cards, UPI and netbanking with INR settlement.",
    label: "Payments",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "paypal",
    metaTitle: "PayPal Integration for B2B Checkout | Buyience",
    description:
      "Offer PayPal wallet payments on Buyience storefront checkout and payment links for buyers who already trust that wallet.",
    h1: "PayPal payments integration",
    dek: "Some buyers will only pay with a wallet they already use. PayPal on Buyience covers storefront checkout and payment links for those accounts.",
    shortName: "PayPal",
    cardBlurb: "Wallet payments on checkout and payment links.",
    label: "Payments",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "klaviyo",
    metaTitle: "Klaviyo Integration for B2B Commerce Events | Buyience",
    description:
      "Trigger Klaviyo email and SMS from Buyience commerce events — carts, orders and customer activity.",
    h1: "Klaviyo marketing integration",
    dek: "Quotes and orders create the moments marketing should act on. Klaviyo receives those commerce events from Buyience so flows start from what actually happened in the sale.",
    shortName: "Klaviyo",
    cardBlurb: "Email and SMS flows from carts, orders and activity.",
    label: "Marketing",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "brevo",
    metaTitle: "Brevo Email Integration | Buyience Nova Core",
    description:
      "Send transactional and marketing email from Buyience platform events through Brevo.",
    h1: "Brevo email integration",
    dek: "Order confirmations and marketing sends should follow the same commerce events. Brevo connects Buyience platform events to transactional and marketing email.",
    shortName: "Brevo",
    cardBlurb: "Transactional and marketing email from platform events.",
    label: "Marketing",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "google-ads",
    metaTitle: "Google Ads Conversion Tracking Integration | Buyience",
    description:
      "Track Buyience storefront conversions in Google Ads, including server-side Enhanced Conversions.",
    h1: "Google Ads integration",
    dek: "Paid traffic only pays off if conversions are measured honestly. Buyience passes storefront conversion signals to Google Ads, including server-side Enhanced Conversions where configured.",
    shortName: "Google Ads",
    cardBlurb: "Conversion tracking including Enhanced Conversions.",
    label: "Marketing",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "shiprocket",
    metaTitle: "Shiprocket Shipping Integration | Buyience",
    description:
      "Create shipping labels, choose couriers and track delivery from Buyience orders with Shiprocket.",
    h1: "Shiprocket shipping integration",
    dek: "Once an order is firm, fulfilment needs labels and tracking in the same place as the order. Shiprocket connects that shipping work to Buyience orders.",
    shortName: "Shiprocket",
    cardBlurb: "Labels, courier selection and delivery tracking.",
    label: "Shipping",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "ga4",
    metaTitle: "Google Analytics 4 Integration | Buyience",
    description:
      "Measure the full Buyience storefront funnel in GA4 — from first visit through checkout.",
    h1: "Google Analytics 4 integration",
    dek: "You cannot improve a funnel you cannot see. GA4 on Buyience covers storefront analytics from first visit to checkout.",
    shortName: "GA4",
    cardBlurb: "Full-funnel storefront analytics to checkout.",
    label: "Analytics",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "gtm",
    metaTitle: "Google Tag Manager Integration | Buyience",
    description:
      "Deploy and manage marketing tags on the Buyience storefront with Google Tag Manager — without touching storefront code for every change.",
    h1: "Google Tag Manager integration",
    dek: "Marketing tags change faster than storefront releases. GTM lets your team deploy and manage those tags on Buyience without a code deploy for every edit.",
    shortName: "GTM",
    cardBlurb: "Manage storefront tags without code deploys.",
    label: "Analytics",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "recaptcha",
    metaTitle: "reCAPTCHA Integration for Storefront Forms | Buyience",
    description:
      "Protect Buyience storefront and signup forms from bots and spam with reCAPTCHA.",
    h1: "reCAPTCHA integration",
    dek: "Open forms attract bots as well as buyers. reCAPTCHA on Buyience storefront and signup forms blocks the noise without rebuilding the form stack.",
    shortName: "reCAPTCHA",
    cardBlurb: "Bot and spam protection on storefront forms.",
    label: "Infrastructure",
    authorName: TEAM,
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-17",
  },
  {
    section: "integrations",
    slug: "indexnow",
    metaTitle: "IndexNow Integration for Storefront SEO | Buyience",
    description:
      "Push new and updated Buyience storefront pages to search engines immediately with IndexNow.",
    h1: "IndexNow integration",
    dek: "Catalog and content changes should not wait for a crawl cycle. IndexNow notifies search engines when Buyience storefront pages publish or update.",
    shortName: "IndexNow",
    cardBlurb: "Notify search engines when pages publish or update.",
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
