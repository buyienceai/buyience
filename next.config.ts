import type { NextConfig } from "next";
import path from "path";
import { fileURLToPath } from "url";
import { withConsentManifest } from "c15t/next/build";

const projectRoot = path.dirname(fileURLToPath(import.meta.url));

const nextConfig: NextConfig = {
  images: {
    formats: ["image/avif", "image/webp"],
    remotePatterns: [
      { protocol: "https", hostname: "framerusercontent.com", pathname: "/images/**" },
    ],
  },
  experimental: {
    // A reused build cache shipped an old globals.css to production (23 Dec 2026). Always build fresh.
    turbopackFileSystemCacheForBuild: false,
    optimizePackageImports: ["lucide-react", "framer-motion"],
  },
  // Pin Turbopack to this repo so the parent ~/package-lock.json is not treated as root
  turbopack: {
    root: projectRoot,
  },
  async redirects() {
    return [
      { source: "/platform", destination: "/platform-overview", permanent: true },
      { source: "/platform/:path*", destination: "/platform-overview", permanent: true },
      { source: "/product-configurator", destination: "/cpq-configurator", permanent: true },
      { source: "/product-configurator/:path*", destination: "/cpq-configurator", permanent: true },
      { source: "/pricing/eur", destination: "/pricing?currency=eur", permanent: true },
      { source: "/pricing/gbp", destination: "/pricing?currency=gbp", permanent: true },
      { source: "/pricing/inr", destination: "/pricing?currency=inr", permanent: true },
      { source: "/all-blogs", destination: "/blog", permanent: true },
      { source: "/categories/:slug", destination: "/blog", permanent: true },
      // Comparisons moved out of /blog into the /compare section (one URL per page, 301 not canonical)
      { source: "/blog/best-b2b-commerce-platforms-for-smb-distributors", destination: "/compare", permanent: true },
      { source: "/blog/buyience-vs-shopify-plus-for-b2b-which-fits-wholesale-distributors", destination: "/compare/buyience-vs-shopify-plus-for-b2b-which-fits-wholesale-distributors", permanent: true },
      { source: "/blog/buyience-vs-bigcommerce-b2b-edition-a-side-by-side-comparison", destination: "/compare/buyience-vs-bigcommerce-b2b-edition-a-side-by-side-comparison", permanent: true },
      // Compare slugs now match the page title; short URLs keep working.
      { source: "/compare/buyience-vs-sparklayer", destination: "/compare/buyience-vs-sparklayer-b2b-layer-or-standalone-b2b-platform", permanent: true },
      { source: "/compare/buyience-vs-zoey", destination: "/compare/buyience-vs-zoey-for-b2b-distributors-pricing-field-sales-and-quoting-compared", permanent: true },
      { source: "/compare/buyience-vs-turis", destination: "/compare/buyience-vs-turis-wholesale-ordering-or-industrial-quoting", permanent: true },
      { source: "/compare/buyience-vs-cloudfy", destination: "/compare/buyience-vs-cloudfy-which-b2b-ecommerce-platform-fits-your-company-size", permanent: true },
      { source: "/compare/buyience-vs-shopify-plus", destination: "/compare/buyience-vs-shopify-plus-for-b2b-which-fits-wholesale-distributors", permanent: true },
      { source: "/compare/buyience-vs-bigcommerce", destination: "/compare/buyience-vs-bigcommerce-b2b-edition-a-side-by-side-comparison", permanent: true },
      { source: "/alternatives/zoho-alternative", destination: "/alternatives/zoho-commerce-alternative", statusCode: 301 },
      { source: "/mro-solutions", destination: "/solutions/fasteners-and-mro", statusCode: 301 },
      { source: "/corporate-gifting", destination: "/solutions/corporate-gifting", statusCode: 301 },
      { source: "/automotive-solutions", destination: "/solutions/by-industry/automotive", statusCode: 301 },
      // Docs moved to docs.buyience.com (repo: buyienceai/docs.buyience)
      { source: "/admin-documentation", destination: "https://docs.buyience.com/admin-documentation", permanent: true },
      { source: "/admin-documentation/:path*", destination: "https://docs.buyience.com/admin-documentation/:path*", permanent: true },
      { source: "/storefront-user-guide", destination: "https://docs.buyience.com/storefront-user-guide", permanent: true },
      { source: "/storefront-user-guide/:path*", destination: "https://docs.buyience.com/storefront-user-guide/:path*", permanent: true },
    ];
  },
};

// Bundles Inth policy at build when NEXT_PUBLIC_C15T_BACKEND_URL is set.
// With local() (no backend URL), the fetch is skipped and the app still builds.
export default withConsentManifest(nextConfig, {
  onBuildError: "runtime",
});
