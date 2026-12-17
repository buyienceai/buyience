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

/** Other live integration pages (same hub). */
function relatedIntegrations(current: ContentPage) {
  return getContentPages("integrations")
    .filter((p) => p.slug !== current.slug)
    .slice(0, 6)
    .map((p) => ({ href: contentPagePath(p), title: p.shortName, blurb: p.cardBlurb }));
}

export async function renderContentPage(section: ContentSection, slug: string) {
  const page = getContentPage(section, slug);
  if (!page) notFound();
  const source = await getContentMdxSource(section, slug);
  if (!source) notFound();

  const afterBody =
    section === "solutions"
      ? null
      : section === "integrations" ? (
          <ContentLinkCards
            eyebrow="Integrations"
            title="More integrations"
            cards={relatedIntegrations(page)}
          />
        ) : (
          <ContentLinkCards eyebrow="Compare" title="More comparisons" cards={relatedComparisons(page)} />
        );

  return <ContentArticlePage page={page} source={source} afterBody={afterBody} />;
}
