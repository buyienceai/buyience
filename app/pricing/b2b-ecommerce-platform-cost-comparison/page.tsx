import type { Metadata } from "next";
import { notFound } from "next/navigation";
import GuideMarketingShell from "@/components/GuideMarketingShell";
import { contentMetadata } from "@/lib/content-pages/route";
import { getContentMdxSource } from "@/lib/content-pages/mdx";
import { contentPagePath, getContentPage, getContentPages } from "@/lib/content-pages/registry";

export const metadata: Metadata = contentMetadata("pricing", "b2b-ecommerce-platform-cost-comparison");

export default async function PlatformCostComparisonPage() {
  const page = getContentPage("pricing", "b2b-ecommerce-platform-cost-comparison");
  if (!page) notFound();
  const source = await getContentMdxSource("pricing", "b2b-ecommerce-platform-cost-comparison");
  if (!source) notFound();

  const related = getContentPages("alternatives")
    .slice(0, 4)
    .map((p) => ({
      href: contentPagePath(p),
      title: p.shortName,
      blurb: p.cardBlurb,
    }));

  return (
    <GuideMarketingShell
      page={page}
      source={source}
      visual="pricing"
      secondaryCta={{ label: "View pricing plans", href: "/pricing" }}
      related={{
        eyebrow: "Alternatives",
        title: "Platform guides",
        lede: "Pair the cost model with the switching guide for your current stack.",
        cards: related,
      }}
      finalCta={{
        title: (
          <>
            Check Buyience plans{" "}
            <span className="final-card-accent">in INR or USD.</span>
          </>
        ),
        description: "Founding and standard pricing are published on the pricing page — no per-order fee.",
        primaryAction: { label: "See pricing", href: "/pricing", variant: "primary" },
        secondaryAction: {
          label: "Start free trial",
          href: "https://app.buyience.com/register",
          variant: "ghost",
        },
      }}
    />
  );
}
