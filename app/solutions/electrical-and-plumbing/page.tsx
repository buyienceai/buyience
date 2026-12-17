import type { Metadata } from "next";
import { notFound } from "next/navigation";
import GuideMarketingShell from "@/components/GuideMarketingShell";
import { contentMetadata } from "@/lib/content-pages/route";
import { getContentMdxSource } from "@/lib/content-pages/mdx";
import { contentPagePath, getContentPage, getContentPages } from "@/lib/content-pages/registry";

export const metadata: Metadata = contentMetadata("solutions", "electrical-and-plumbing");

export default async function ElectricalAndPlumbingPage() {
  const page = getContentPage("solutions", "electrical-and-plumbing");
  if (!page) notFound();
  const source = await getContentMdxSource("solutions", "electrical-and-plumbing");
  if (!source) notFound();

  const related = getContentPages("solutions")
    .filter((p) => p.slug !== page.slug)
    .map((p) => ({
      href: contentPagePath(p),
      title: p.shortName,
      blurb: p.cardBlurb,
    }));

  return (
    <GuideMarketingShell
      page={page}
      source={source}
      visual="solutions"
      related={{
        eyebrow: "Solutions",
        title: "Other industries",
        lede: "Same quoting discipline, different catalogue shapes.",
        cards: related,
      }}
      finalCta={{
        title: (
          <>
            Bring a materials list to{" "}
            <span className="final-card-accent">a live quote.</span>
          </>
        ),
        description: "Start a trial with a contractor bill of materials and check pack sizes before you send the offer.",
        primaryAction: {
          label: "Start free trial",
          href: "https://app.buyience.com/register",
          variant: "primary",
        },
        secondaryAction: { label: "All solutions", href: "/solutions", variant: "ghost" },
      }}
    />
  );
}
