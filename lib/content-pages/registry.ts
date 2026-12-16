/**
 * Commercial content pages that live outside /blog: comparisons, alternatives
 * and industry pages. Each entry's body is MDX at
 * `content/<section>/<slug>.mdx` and is rendered by `ContentArticlePage`.
 *
 * Comparison and pricing content goes stale fastest, so every page carries a
 * visible published and updated date. Bump `updatedAt` whenever competitor
 * pricing or feature rows are re-checked.
 */

export type ContentSection = "compare" | "alternatives" | "solutions";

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
];

export const SECTION_META: Record<ContentSection, { name: string; hubPath: string | null; backLabel: string }> = {
  compare: { name: "Compare", hubPath: "/compare", backLabel: "All comparisons" },
  alternatives: { name: "Alternatives", hubPath: null, backLabel: "All comparisons" },
  solutions: { name: "Solutions", hubPath: "/solutions", backLabel: "All solutions" },
};

export function getContentPages(section: ContentSection): ContentPage[] {
  return contentPages.filter((p) => p.section === section);
}

export function getContentPage(section: ContentSection, slug: string): ContentPage | undefined {
  return contentPages.find((p) => p.section === section && p.slug === slug);
}

export function contentPagePath(page: Pick<ContentPage, "section" | "slug">): string {
  return `/${page.section}/${page.slug}`;
}
