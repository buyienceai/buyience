import type { Metadata } from "next";
import { notFound } from "next/navigation";
import GuideMarketingShell from "@/components/GuideMarketingShell";
import { contentMetadata } from "@/lib/content-pages/route";
import { getContentMdxSource } from "@/lib/content-pages/mdx";
import { contentPagePath, getContentPage, getContentPages } from "@/lib/content-pages/registry";

export const metadata: Metadata = contentMetadata("solutions", "chemicals-and-lubricants");

export default async function ChemicalsAndLubricantsPage() {
  const page = getContentPage("solutions", "chemicals-and-lubricants");
  if (!page) notFound();
  const source = await getContentMdxSource("solutions", "chemicals-and-lubricants");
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
            Quote pails and drums{" "}
            <span className="final-card-accent">with the margin visible.</span>
          </>
        ),
        description: "Start a trial and price the same grade in two pack sizes before you roll out to the team.",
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
