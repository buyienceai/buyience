import type { Metadata } from "next";
import { notFound } from "next/navigation";
import ContentArticlePage from "@/components/ContentArticlePage";
import ContentLinkCards from "@/components/ContentLinkCards";
import { pageMetadata } from "@/lib/seo";
import { getContentMdxSource } from "./mdx";
import {
  contentPagePath,
  getContentPage,
  getContentPages,
  type ContentPage,
  type ContentSection,
} from "./registry";

/** Shared helpers for the /compare/[slug] and /alternatives/[slug] routes. */
export function contentStaticParams(section: ContentSection) {
  return getContentPages(section).map((p) => ({ slug: p.slug }));
}

export function contentMetadata(section: ContentSection, slug: string): Metadata {
  const page = getContentPage(section, slug);
  if (!page) return { title: "Not found" };
  return pageMetadata({
    title: page.metaTitle,
    description: page.description,
    path: contentPagePath(page),
    image: page.cover?.src,
  });
}

/** Other comparison pages, for the "more comparisons" block. */
function relatedComparisons(current: ContentPage) {
  return getContentPages("compare")
    .filter((p) => p.slug !== current.slug)
    .map((p) => ({ href: contentPagePath(p), title: p.shortName, blurb: p.cardBlurb }));
}

function relatedGuides(page: ContentPage) {
  const integrations = page.section === "integrations";
  const pages = integrations
    ? getContentPages("integrations").filter(p => p.label === page.label && p.slug !== page.slug)
    : getContentPages("alternatives").filter(p => p.slug !== page.slug);

  if (!pages.length) return null;
  return (
    <ContentLinkCards
      eyebrow={integrations ? page.label : "Alternatives"}
      title={integrations ? "Related integrations" : "Other platform guides"}
      cards={pages.map(p => ({ href: contentPagePath(p), title: p.shortName, blurb: p.cardBlurb }))}
      columns={pages.length === 3 ? 3 : 2}
    />
  );
}

export async function renderContentPage(section: ContentSection, slug: string) {
  const page = getContentPage(section, slug);
  if (!page) notFound();
  const source = await getContentMdxSource(section, slug);
  if (!source) notFound();

  let afterBody = null;
  if (section === "integrations" || section === "alternatives") {
    afterBody = relatedGuides(page);
  } else if (section === "compare") {
    afterBody = <ContentLinkCards eyebrow="Compare" title="More comparisons" cards={relatedComparisons(page)} />;
  }

  return <ContentArticlePage page={page} source={source} afterBody={afterBody} />;
}
