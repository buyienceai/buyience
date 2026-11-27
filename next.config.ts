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
