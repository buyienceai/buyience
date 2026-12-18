export interface Integration {
  id: string;
  name: string;
  category: "payments" | "commerce" | "marketing" | "shipping" | "analytics" | "infrastructure";
  tileText: string;
  description: string;
  status: "live" | "soon";
  logo?: string;
}

/** Detail page path for shipped integrations only (Basecamp: one page per live integration). */
export function integrationHref(item: Pick<Integration, "id" | "status">): string | null {
  return item.status === "live" ? `/integrations/${item.id}` : null;
}

export const integrationsData: Integration[] = [
  // PAYMENTS
  {
    id: "paytm",
    name: "Paytm",
    category: "payments",
    tileText: "Pt",
    description: "Connect a Paytm merchant account and test payments in staging.",
    status: "live",
    logo: "/images/integrations/paytm.svg",
  },
  {
    id: "stripe",
    name: "Stripe",
    category: "payments",
    tileText: "St",
    description: "Connect Stripe for card payments on wholesale orders.",
    status: "live",
    logo: "/images/integrations/stripe.svg",
  },
  {
    id: "razorpay",
    name: "Razorpay",
    category: "payments",
    tileText: "Rz",
    description: "Offer Razorpay checkout through your own merchant account.",
    status: "live",
    logo: "/images/integrations/razorpay.svg",
  },
  {
    id: "paypal",
    name: "PayPal",
    category: "payments",
    tileText: "Pp",
    description: "Add PayPal checkout for buyers who use a business wallet.",
    status: "live",
    logo: "/images/integrations/paypal.svg",
  },

  // COMMERCE
  {
    id: "woocommerce",
    name: "WooCommerce",
    category: "commerce",
    tileText: "Wc",
    description: "Offer a quote request beside the WooCommerce cart or in its place.",
    status: "live",
    logo: "/images/integrations/woocommerce.svg",
  },
  {
    id: "shopify",
    name: "Shopify",
    category: "commerce",
    tileText: "Sh",
    description: "Import Shopify products and categories for wholesale quoting.",
    status: "live",
    logo: "/images/integrations/shopify.svg",
  },
  {
    id: "wordpress",
    name: "WordPress Plugin",
    category: "commerce",
    tileText: "Wp",
    description: "Publish a quote builder and buyer access through the NovaCore plugin.",
    status: "live",
    logo: "/images/integrations/wordpress.svg",
  },
  {
    id: "bigcommerce",
    name: "BigCommerce",
    category: "commerce",
    tileText: "Bc",
    description: "Connect your BigCommerce storefront to Nova Core's B2B layer.",
    status: "soon",
    logo: "/images/integrations/bigcommerce.svg",
  },

  // MARKETING
  {
    id: "klaviyo",
    name: "Klaviyo",
    category: "marketing",
    tileText: "Kl",
    description: "Route storefront newsletter signups into a selected Klaviyo list.",
    status: "live",
    logo: "/images/integrations/klaviyo.svg",
  },
  {
    id: "brevo",
    name: "Brevo",
    category: "marketing",
    tileText: "Br",
    description: "Organise newsletter subscribers in Brevo with lists and tags.",
    status: "live",
    logo: "/images/integrations/brevo.svg",
  },
  {
    id: "google-ads",
    name: "Google Ads",
    category: "marketing",
    tileText: "GA",
    description: "Connect Google Ads and check which campaign actions lead to business.",
    status: "live",
    logo: "/images/integrations/google-ads.svg",
  },

  // SHIPPING
  {
    id: "shiprocket",
    name: "Shiprocket",
    category: "shipping",
    tileText: "Sr",
    description: "Connect Shiprocket and match pickup locations to dispatch sites.",
    status: "live",
    logo: "/images/integrations/shiprocket.webp",
  },

  // ANALYTICS
  {
    id: "ga4",
    name: "Google Analytics 4",
    category: "analytics",
    tileText: "G4",
    description: "Connect GA4 to measure how visitors use your storefront.",
    status: "live",
    logo: "/images/integrations/ga4.svg",
  },
  {
    id: "gtm",
    name: "Google Tag Manager",
    category: "analytics",
    tileText: "Tm",
    description: "Manage storefront measurement tags with a GTM container.",
    status: "live",
    logo: "/images/integrations/gtm.svg",
  },

  // INFRASTRUCTURE
  {
    id: "recaptcha",
    name: "reCAPTCHA",
    category: "infrastructure",
    tileText: "rC",
    description: "Configure reCAPTCHA with a site key and secret key.",
    status: "live",
    logo: "/images/integrations/recaptcha.svg",
  },
  {
    id: "indexnow",
    name: "IndexNow",
    category: "infrastructure",
    tileText: "In",
    description: "Submit changed storefront URLs to participating search engines.",
    status: "live",
  },
];
