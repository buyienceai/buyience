/**
 * Site navigation content. Desktop mega-menu panels and the mobile drawer are
 * both rendered from this one list, so a link only needs adding here.
 */

export type NavLink = {
  title: string;
  description?: string;
  href: string;
  external?: boolean;
};

/** One category in a panel's left rail; its links show on the right. */
export type NavGroup = {
  heading: string;
  /** Page the left-rail button opens when clicked (hover still just switches the list). */
  href?: string;
  links: NavLink[];
  /** Optional "see all" link shown under the links. */
  more?: { label: string; href: string };
};

export type NavFeature = {
  eyebrow: string;
  title: string;
  cta: string;
  href: string;
  /** Blog cover shown in place of the dark promo art. */
  image?: string;
  imageAlt?: string;
};

export type NavMenu = {
  id: string;
  label: string;
  /** Left-rail categories, in order. The first is selected when the panel opens. */
  groups: NavGroup[];
  feature?: NavFeature;
};

export type NavItem = NavMenu | { id: string; label: string; href: string };

export function isMenu(item: NavItem): item is NavMenu {
  return "groups" in item;
}

/** Latest blog post, passed in from the server so the Resources panel stays current. */
export type NavLatestPost = {
  slug: string;
  title: string;
  coverImage: string;
  coverImageAlt: string;
  readingTime: string;
  categoryLabel: string;
};

export function buildNavItems(latestPost?: NavLatestPost | null): NavItem[] {
  return [
    {
      id: "platform",
      label: "Platform",
      groups: [
        {
          heading: "Core platform",
          href: "/platform-overview",
          links: [
            {
              title: "Platform overview",
              description: "The complete B2B commerce platform",
              href: "/platform-overview",
            },
            {
              title: "AI Quote Engine",
              description: "AI-powered pricing with win probability",
              href: "/ai-quote-engine",
            },
            {
              title: "Digital Sales Room",
              description: "Real-time negotiation and deal rooms",
              href: "/digital-sales-room",
            },
            {
              title: "Pricing & Margin Control",
              description: "Floors, customer rates, volume tiers",
              href: "/pricing-and-margin-control",
            },
            {
              title: "Product Configurator",
              description: "CPQ with conflict resolution",
              href: "/cpq-configurator",
            },
          ],
        },
        {
          heading: "Operations",
          href: "/order-management",
          links: [
            {
              title: "Order Management",
              description: "Quote-to-order lifecycle",
              href: "/order-management",
            },
            {
              title: "Inventory Management",
              description: "Multi-warehouse, real-time sync",
              href: "/inventory-management",
            },
            {
              title: "Supplier Management",
              description: "Onboarding, compliance and logistics",
              href: "/supplier-management",
            },
            {
              title: "B2B Storefront",
              description: "24/7 self-service ordering",
              href: "/b2b-storefront",
            },
          ],
        },
        {
          heading: "Architecture",
          href: "/nova-core",
          links: [
            {
              title: "Nova Core",
              description: "One database, one price book, one API",
              href: "/nova-core",
            },
          ],
        },
      ],
      feature: {
        eyebrow: "See it live",
        title: "Get a 30-minute walkthrough of Buyience",
        cta: "Request a demo",
        href: "/request-a-demo",
      },
    },
    {
      id: "solutions",
      label: "Solutions",
      groups: [
        {
          heading: "By capability",
          href: "/solutions",
          links: [
            {
              title: "Unified B2B Commerce",
              description: "One platform for the whole operation",
              href: "/solutions",
            },
            {
              title: "Pricing & Margin Control",
              description: "Floors and rules on every quote",
              href: "/pricing-and-margin-control",
            },
          ],
        },
        {
          heading: "By industry",
          href: "/solutions#industries",
          links: [
            {
              title: "Automotive",
              description: "Parts catalogs and dealer pricing",
              href: "/automotive-solutions",
            },
            {
              title: "MRO / Industrial",
              description: "Contract pricing and replenishment",
              href: "/mro-solutions",
            },
            {
              title: "Corporate Gifting",
              description: "Kitted quotes and seasonal margin protection",
              href: "/corporate-gifting",
            },
            {
              title: "Industrial Packaging",
              description: "Spec-driven, tiered quoting",
              href: "/industrial-packaging",
            },
          ],
          more: { label: "All industries", href: "/solutions#industries" },
        },
        {
          heading: "Architecture",
          href: "/mach-architecture",
          links: [
            {
              title: "MACH Architecture",
              description: "Microservices, API-first, cloud-native, headless",
              href: "/mach-architecture",
            },
          ],
        },
      ],
      feature: {
        eyebrow: "Solutions",
        title: "Built for distributors, wholesalers and manufacturers",
        cta: "Explore solutions",
        href: "/solutions",
      },
    },
    {
      id: "integrations",
      label: "Integrations",
      groups: [
        {
          heading: "Plugins",
          href: "/integrations",
          links: [
            {
              title: "WordPress / WooCommerce",
              description: "Add B2B quoting to your WordPress site",
              href: "/wordpress-plugin-buyience-novacore-b2b-quote-engine",
            },
          ],
          more: { label: "All integrations", href: "/integrations" },
        },
        {
          heading: "Build with Buyience",
          href: "/nova-core",
          links: [
            {
              title: "Nova Core",
              description: "The API and data core behind Buyience",
              href: "/nova-core",
            },
            {
              title: "Technology Partners",
              description: "List your app and integrate with Nova Core",
              href: "/become-a-technology-partner",
            },
          ],
        },
      ],
      feature: {
        eyebrow: "Integrations",
        title: "Payments, shipping, marketing and SEO in one place",
        cta: "View all integrations",
        href: "/integrations",
      },
    },
    {
      id: "resources",
      label: "Resources",
      groups: [
        {
          heading: "Learn",
          href: "/blog",
          links: [
            {
              title: "Blog",
              description: "Guides on B2B commerce",
              href: "/blog",
            },
            {
              title: "Seller Dashboard Guidelines",
              description: "How-to manuals for admins and sellers",
              href: "https://docs.buyience.com/admin-documentation",
              external: true,
            },
            {
              title: "Storefront User Guide",
              description: "Buyer how-to for the customer storefront",
              href: "https://docs.buyience.com/storefront-user-guide",
              external: true,
            },
          ],
        },
        {
          heading: "Company",
          href: "/about",
          links: [
            {
              title: "About",
              description: "Get to know Buyience",
              href: "/about",
            },
            {
              title: "Contact us",
              description: "Talk to our team",
              href: "/contact",
            },
          ],
        },
        {
          heading: "Partners",
          href: "/become-a-solution-partner",
          links: [
            {
              title: "Solution Partners",
              description: "Agencies and consultants",
              href: "/become-a-solution-partner",
            },
            {
              title: "Technology Partners",
              description: "Integrate with Nova Core",
              href: "/become-a-technology-partner",
            },
          ],
        },
      ],
      feature: latestPost
        ? {
            eyebrow: `Latest post · ${latestPost.readingTime}`,
            title: latestPost.title,
            cta: "Read the post",
            href: `/blog/${latestPost.slug}`,
            image: latestPost.coverImage,
            imageAlt: latestPost.coverImageAlt,
          }
        : {
            eyebrow: "Blog",
            title: "Practical guides on B2B commerce and AI quoting",
            cta: "Read the blog",
            href: "/blog",
          },
    },
    { id: "pricing", label: "Pricing", href: "/pricing" },
  ];
}
