import type { Metadata } from "next";
import { notFound } from "next/navigation";
import ContentArticlePage from "@/components/ContentArticlePage";
import ContentLinkCards from "@/components/ContentLinkCards";
import { pageMetadata } from "@/lib/seo";
import { getContentMdxSource } from "@/lib/content-pages/mdx";
import { contentPagePath, getContentPages } from "@/lib/content-pages/registry";

// Hub inherits #16's target query ("best b2b ecommerce platform smb"); its old
// /blog URL 301s here.
const HUB = {
  section: "compare" as const,
  slug: "index",
  h1: "B2B commerce platforms compared",
  dek: "There is no single best B2B commerce platform, because the category contains at least six different products. Some add B2B ordering to a store you already run. Some are built around your ERP. Some are enterprise platforms that need a development team. This page sorts them, and links to a detailed comparison for each.",
  label: "Compare",
  shortName: "Compare",
  description:
    "An honest comparison of B2B commerce platforms for small and mid-sized distributors: the six categories that exist, real published pricing, and a detailed comparison with each alternative.",
  authorName: "Jordian F.",
  publishedAt: "2026-10-05",
  updatedAt: "2026-12-15",
  cover: {
    src: "/blog/covers/best-b2b-commerce-platforms-for-smb-distributors-hero.png",
    alt: "Find a B2B commerce platform that fits catalogue, quoting, and ERP operations",
    width: 1672,
    height: 941,
  },
};

export const metadata: Metadata = pageMetadata({
  title: "Best B2B Ecommerce Platforms for SMB Distributors: 2026 Comparison | Buyience",
  description: HUB.description,
  path: "/compare",
  image: HUB.cover.src,
});

export default async function CompareHubPage() {
  const source = await getContentMdxSource("compare", "index");
  if (!source) notFound();

  const cards = getContentPages("compare").map((p) => ({
    href: contentPagePath(p),
    title: p.shortName,
    blurb: p.cardBlurb,
  }));

  return (
    <ContentArticlePage
      page={HUB}
      path="/compare"
      crumbs={[{ name: "Compare", path: "/compare" }]}
      back={{ label: "All solutions", href: "/solutions" }}
      source={source}
      beforeBody={<ContentLinkCards eyebrow="Detailed comparisons" title="Buyience compared with each alternative" cards={cards} />}
      afterBody={
        <ContentLinkCards
          title="Keep exploring"
          cards={[
            { href: "/pricing", title: "Buyience pricing", blurb: "Published plans, no setup fee, no per-order fee." },
            { href: "/solutions", title: "Solutions by industry", blurb: "How Buyience fits distributors, wholesalers and manufacturers." },
            { href: "/alternatives", title: "Platform alternatives", blurb: "Decide whether to stay or switch." },
            { href: "/b2b-ecommerce-platform-india", title: "Buyience in India", blurb: "Dealer orders, payments and accounting handoffs." },
            { href: "/pricing/b2b-ecommerce-platform-cost-comparison", title: "Compare costs", blurb: "Work out first-year and renewal costs." },
          ]}
          columns={3}
        />
      }
    />
  );
}
