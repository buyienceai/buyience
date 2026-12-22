import React from "react";
import MarketingLayout from "@/components/MarketingLayout";
import FinalCTA from "@/components/FinalCTA";
import GuideSections from "@/components/GuideSections";
import GuideMarketingHero from "@/components/GuideMarketingHero";
import GuideRelatedCards, { type GuideRelatedCard } from "@/components/GuideRelatedCards";
import { parseBlogFaq } from "@/app/blog/lib/parseBlogFaq";
import { getSiteUrl, isSeoIndexingEnabled } from "@/lib/seo";
import {
  SECTION_META,
  contentPagePath,
  type ContentPage,
} from "@/lib/content-pages/registry";

function plainText(markdown: string): string {
  return markdown
    .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
    .replace(/\*\*([^*]+)\*\*/g, "$1")
    .replace(/\*([^*]+)\*/g, "$1")
    .replace(/\{\/\*[\s\S]*?\*\/\}/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

function guideSectionCount(source: string): number {
  const { body } = parseBlogFaq(source);
  return body.trim().split(/^## /m).slice(1).length;
}

type Props = {
  page: ContentPage;
  source: string;
  /** Optional path override for hub-style pages. */
  path?: string;
  crumbs?: { name: string; path: string }[];
  back?: { label: string; href: string } | null;
  visual?: "alternatives" | "solutions" | "india" | "pricing" | "default";
  related?: {
    eyebrow?: string;
    title: string;
    lede?: string;
    cards: GuideRelatedCard[];
  } | null;
  /** Content rendered between hero and guide body (e.g. hub directory cards). */
  beforeBody?: React.ReactNode;
  primaryCta?: { label: string; href: string };
  secondaryCta?: { label: string; href: string };
  finalCta?: {
    title: React.ReactNode;
    description: string;
    primaryAction?: { label: string; href: string; variant?: "primary" | "ghost" };
    secondaryAction?: { label: string; href: string; variant?: "primary" | "ghost" };
  };
};

export default function GuideMarketingShell({
  page,
  source,
  path,
  crumbs,
  back,
  visual = "default",
  related = null,
  beforeBody,
  primaryCta,
  secondaryCta,
  finalCta,
}: Props) {
  const pagePath = path ?? contentPagePath(page);
  const meta = SECTION_META[page.section];
  const faqItems = parseBlogFaq(source).faqItems;
  const sectionCount = guideSectionCount(source);
  const faqPurple = sectionCount % 2 === 0;
  const relatedPurple = !faqPurple;
  const hasRelated = Boolean(related?.cards.length);
  const finalPurple = hasRelated ? !relatedPurple : !faqPurple;

  const trail =
    crumbs ??
    [
      ...(meta.hubPath ? [{ name: meta.name, path: meta.hubPath }] : []),
      { name: page.shortName, path: pagePath },
    ];

  const siteUrl = getSiteUrl();
  const jsonLd = isSeoIndexingEnabled()
    ? {
        "@context": "https://schema.org",
        "@graph": [
          {
            "@type": "BreadcrumbList",
            itemListElement: [{ name: "Home", path: "/" }, ...trail].map((c, i) => ({
              "@type": "ListItem",
              position: i + 1,
              name: c.name,
              item: c.path === "/" ? `${siteUrl}/` : `${siteUrl}${c.path}`,
            })),
          },
          {
            "@type": "WebPage",
            "@id": `${siteUrl}${pagePath}`,
            name: page.h1,
            description: page.description,
            datePublished: page.publishedAt,
            dateModified: page.updatedAt,
            ...(trail.length > 1
              ? { isPartOf: { "@type": "WebPage", "@id": `${siteUrl}${trail[trail.length - 2].path}` } }
              : {}),
          },
          ...(faqItems.length
            ? [
                {
                  "@type": "FAQPage",
                  mainEntity: faqItems.map((item) => ({
                    "@type": "Question",
                    name: item.q,
                    acceptedAnswer: { "@type": "Answer", text: plainText(item.a) },
                  })),
                },
              ]
            : []),
        ],
      }
    : null;

  const cta = finalCta ?? {
    title: (
      <>
        See it on <span className="final-card-accent">your own catalog.</span>
      </>
    ),
    description: "Start a 14-day free trial, load your products and send your first quote. No credit card required.",
    primaryAction: {
      label: "Start free trial",
      href: "https://app.buyience.com/register",
      variant: "primary" as const,
    },
    secondaryAction: {
      label: "Request a demo",
      href: "/request-a-demo",
      variant: "ghost" as const,
    },
  };

  return (
    <MarketingLayout mainClassName="guide-marketing-page" cta={false}>
      {jsonLd ? (
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      ) : null}
      <GuideMarketingHero
        page={page}
        path={path}
        crumbs={crumbs}
        back={back}
        visual={visual}
        primaryCta={primaryCta}
        secondaryCta={secondaryCta}
      />
      {beforeBody}
      <GuideSections source={source} nofollowExternal={page.section === "alternatives"} />
      {hasRelated && related ? (
        <GuideRelatedCards
          eyebrow={related.eyebrow}
          title={related.title}
          lede={related.lede}
          cards={related.cards}
          purple={relatedPurple}
        />
      ) : null}
      <FinalCTA
        title={cta.title}
        description={cta.description}
        primaryAction={cta.primaryAction}
        secondaryAction={cta.secondaryAction}
        purple={finalPurple}
      />
    </MarketingLayout>
  );
}
