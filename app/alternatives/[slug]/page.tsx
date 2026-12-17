import type { Metadata } from "next";
import { notFound } from "next/navigation";
import GuideMarketingShell from "@/components/GuideMarketingShell";
import { contentMetadata, contentStaticParams } from "@/lib/content-pages/route";
import { getContentMdxSource } from "@/lib/content-pages/mdx";
import { contentPagePath, getContentPage, getContentPages } from "@/lib/content-pages/registry";

type PageProps = { params: Promise<{ slug: string }> };

export const dynamicParams = false;

export function generateStaticParams() {
  return contentStaticParams("alternatives");
}

export async function generateMetadata({ params }: PageProps): Promise<Metadata> {
  const { slug } = await params;
  return contentMetadata("alternatives", slug);
}

export default async function AlternativePage({ params }: PageProps) {
  const { slug } = await params;
  const page = getContentPage("alternatives", slug);
  if (!page) notFound();
  const source = await getContentMdxSource("alternatives", slug);
  if (!source) notFound();

  const related = getContentPages("alternatives")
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
      visual="alternatives"
      related={{
        eyebrow: "Alternatives",
        title: "Other platform guides",
        lede: "Same switching questions, different starting platforms.",
        cards: related,
      }}
      finalCta={{
        title: (
          <>
            Test the workflow on{" "}
            <span className="final-card-accent">your own orders.</span>
          </>
        ),
        description: "Bring three real orders to a trial — a repeat, a revised quote, and a disputed line — before you decide.",
        primaryAction: {
          label: "Start free trial",
          href: "https://app.buyience.com/register",
          variant: "primary",
        },
        secondaryAction: { label: "All alternatives", href: "/alternatives", variant: "ghost" },
      }}
    />
  );
}
