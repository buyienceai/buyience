import type { Metadata } from "next";
import { Manrope, Geist_Mono, Bricolage_Grotesque } from "next/font/google";
import {
  ConsentBanner,
  ConsentDialog,
  ConsentRoot,
  ConsentTheme,
} from "c15t/next";
import { resolveConsent } from "c15t/next/server";
import { CurrencyProvider } from "@/components/CurrencyProvider";
import DeferredAnalytics from "@/components/DeferredAnalytics";
import { buyienceConsentTheme } from "@/lib/c15t-theme";
import { getSiteUrl, isSeoIndexingEnabled, seoRobots } from "@/lib/seo";
import { NavDataProvider } from "@/components/NavDataProvider";
import type { NavLatestPost } from "@/components/navConfig";
import { getAllPosts } from "@/app/blog/lib/posts";
import "./globals.css";

/** Newest published post for the Resources mega-menu feature card. */
function navLatestPost(): NavLatestPost | null {
  const post = getAllPosts()[0];
  if (!post) return null;
  return {
    slug: post.slug,
    title: post.title,
    coverImage: post.coverImage,
    coverImageAlt: post.coverImageAlt,
    readingTime: post.readingTime,
    categoryLabel: post.categoryLabel,
  };
}

const manrope = Manrope({
  variable: "--font-manrope",
  subsets: ["latin"],
  display: "swap",
});

const bricolage = Bricolage_Grotesque({
  variable: "--font-bricolage",
  subsets: ["latin"],
  display: "swap",
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
  display: "swap",
  preload: false,
});

const defaultTitle = "B2B Commerce Platform with AI Quoting | Buyience Nova Core";
const defaultDescription =
  "AI-powered B2B commerce platform for wholesalers & distributors. Customer-specific pricing, real-time inventory, and quote generation. Launch in days.";

const seoEnabled = isSeoIndexingEnabled();

export const metadata: Metadata = {
  metadataBase: new URL(getSiteUrl()),
  title: {
    default: defaultTitle,
    template: "%s",
  },
  description: defaultDescription,
  // Search Console verification only on the indexed production host.
  ...(seoEnabled
    ? {
        verification: {
          google: "HT1ZDn2e00LbZe1Aq9wW2iYNu9Y3MN6kkhDZMz5N5RE",
        },
      }
    : {}),
  robots: seoRobots(),
  openGraph: {
    title: defaultTitle,
    description: defaultDescription,
    ...(seoEnabled ? { url: "/" } : {}),
    siteName: "Buyience",
    type: "website",
    images: [{ url: "/og.png" }],
  },
  twitter: {
    card: "summary_large_image",
    title: defaultTitle,
    description: defaultDescription,
    images: ["/og.png"],
  },
  icons: {
    icon: [{ url: "/favicon.png", type: "image/png" }],
    apple: [{ url: "/favicon.png" }],
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${manrope.variable} ${bricolage.variable} ${geistMono.variable} h-full antialiased`}
    >
      <body className="min-h-full flex flex-col font-sans" suppressHydrationWarning>
        <ConsentTheme theme={buyienceConsentTheme} />
        {/* Not awaited: page streams while consent resolves; optional tags stay denied until then. */}
        <ConsentRoot state={resolveConsent()}>
          <NavDataProvider latestPost={navLatestPost()}>
            <CurrencyProvider>{children}</CurrencyProvider>
          </NavDataProvider>
          <ConsentBanner hideBranding />
          <ConsentDialog />
          {/* Vercel first-party analytics — not ad/marketing pixels; keep deferred for CWV. */}
          <DeferredAnalytics />
        </ConsentRoot>
      </body>
    </html>
  );
}
