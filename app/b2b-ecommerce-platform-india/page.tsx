import type { Metadata } from "next";
import { notFound } from "next/navigation";
import GuideMarketingShell from "@/components/GuideMarketingShell";
import { contentMetadata } from "@/lib/content-pages/route";
import { getContentMdxSource } from "@/lib/content-pages/mdx";
import { contentPagePath, getContentPage, getContentPages } from "@/lib/content-pages/registry";

export const metadata: Metadata = contentMetadata("guides", "b2b-ecommerce-platform-india");

export default async function B2bEcommercePlatformIndiaPage() {
  const page = getContentPage("guides", "b2b-ecommerce-platform-india");
  if (!page) notFound();
  const source = await getContentMdxSource("guides", "b2b-ecommerce-platform-india");
  if (!source) notFound();

  const related = [
    ...getContentPages("alternatives")
      .filter((p) => p.slug === "storehippo-alternative" || p.slug === "zoho-commerce-alternative")
      .map((p) => ({
        href: contentPagePath(p),
        title: p.shortName,
        blurb: p.cardBlurb,
      })),
    {
      href: "/pricing/b2b-ecommerce-platform-cost-comparison",
      title: "Platform cost comparison",
      blurb: "Compare first-year and renewal costs before you switch.",
    },
    {
      href: "/solutions",
      title: "Industry solutions",
      blurb: "Distributors by industry — catalogue, quoting and reorder patterns.",
    },
  ];

  return (
    <GuideMarketingShell
      page={page}
      source={source}
      crumbs={[{ name: page.shortName, path: contentPagePath(page) }]}
      back={{ label: "Home", href: "/" }}
      visual="india"
      related={{
        eyebrow: "Next",
        title: "Keep exploring",
        lede: "India-relevant comparisons, costs and industry pages.",
        cards: related,
      }}
      finalCta={{
        title: (
          <>
            Run India dealer pricing{" "}
            <span className="final-card-accent">in a live trial.</span>
          </>
        ),
        description: "Start free, load account rates, and test a reorder plus a negotiated quote.",
        primaryAction: {
          label: "Start free trial",
          href: "https://app.buyience.com/register",
          variant: "primary",
        },
        secondaryAction: { label: "Request a demo", href: "/request-a-demo", variant: "ghost" },
      }}
    />
  );
}
