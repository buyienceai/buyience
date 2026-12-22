import React from "react";
import MarketingLayout from "@/components/MarketingLayout";
import FinalCTA from "@/components/FinalCTA";
import GuideSections from "@/components/GuideSections";
import { parseBlogFaq } from "@/app/blog/lib/parseBlogFaq";
import { getSiteUrl, isSeoIndexingEnabled } from "@/lib/seo";
import {
  contentPagePath,
  getContentPages,
  type ContentPage,
} from "@/lib/content-pages/registry";
import { integrationsData, type Integration } from "../data/integrations";
import IntegrationDetailHero from "./IntegrationDetailHero";
import IntegrationRelatedSection from "./IntegrationRelatedSection";

function plainText(markdown: string): string {
  return markdown
    .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
    .replace(/\*\*([^*]+)\*\*/g, "$1")
    .replace(/\*([^*]+)\*/g, "$1")
    .replace(/\{\/\*[\s\S]*?\*\/\}/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

/** Count guide H2 sections so related/FAQ purple alternation stays consistent. */
function guideSectionCount(source: string): number {
  const { body } = parseBlogFaq(source);
  return body.trim().split(/^## /m).slice(1).length;
}

const RELATED_NEIGHBOURS: Record<string, string[]> = {
  shiprocket: ["woocommerce", "shopify"],
  ga4: ["google-ads"],
  gtm: ["google-ads"],
  recaptcha: ["wordpress"],
  indexnow: ["ga4"],
};

const CTA_COPY: Record<Integration["category"], string> = {
  payments: "Start a 14-day free trial, run one test payment and match it in your gateway before buyers pay.",
  commerce: "Start a 14-day free trial, connect your store and check one product before buyers see it.",
  shipping: "Start a 14-day free trial, match your pickup locations and check one shipment with the warehouse.",
  marketing: "Start a 14-day free trial, send one test signal and confirm it arrives before your next campaign.",
  analytics: "Start a 14-day free trial, follow one test visit and confirm it is recorded once.",
  infrastructure: "Start a 14-day free trial, add your keys and test the setup on one page before going live.",
};

type Props = {
  page: ContentPage;
  source: string;
};

export default function IntegrationDetailShell({ page, source }: Props) {
  const item = integrationsData.find((i) => i.id === page.slug);
  const pagePath = contentPagePath(page);
  const faqItems = parseBlogFaq(source).faqItems;
  const sectionCount = guideSectionCount(source);
  // GuideSections: section i uses purple when i % 2 === 0; FAQ uses purple when sectionCount % 2 === 0.
  const faqPurple = sectionCount % 2 === 0;
  const relatedPurple = !faqPurple;
  // Same-category peers first. Thin categories add a hand-picked neighbour
  // rather than padding with unrelated services.
  const allIntegrations = getContentPages("integrations").filter((p) => p.slug !== page.slug);
  const sameCategory = allIntegrations.filter((p) => p.label === page.label);
  const neighbours = (RELATED_NEIGHBOURS[page.slug] ?? []).flatMap((slug) =>
    allIntegrations.filter((p) => p.slug === slug && !sameCategory.includes(p)),
  );
  const related = [...sameCategory, ...neighbours].slice(0, 3);

  const siteUrl = getSiteUrl();
  const jsonLd = isSeoIndexingEnabled()
    ? {
        "@context": "https://schema.org",
        "@graph": [
          {
            "@type": "BreadcrumbList",
            itemListElement: [
              { name: "Home", path: "/" },
              { name: "Integrations", path: "/integrations" },
              { name: page.shortName, path: pagePath },
            ].map((c, i) => ({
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
            isPartOf: { "@type": "WebPage", "@id": `${siteUrl}/integrations` },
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

  return (
    <MarketingLayout mainClassName="integrations-page integration-detail-page" cta={false}>
      {jsonLd ? (
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      ) : null}
      <IntegrationDetailHero page={page} item={item} />
      <GuideSections source={source} />
      <IntegrationRelatedSection pages={related} categoryLabel={page.label} purple={relatedPurple} />
      <FinalCTA
        title={
          <>
            Connect {page.shortName}{" "}
            <span className="final-card-accent">on your own catalog.</span>
          </>
        }
        description={CTA_COPY[item?.category ?? "commerce"]}
        primaryAction={{
          label: "Start free trial",
          href: "https://app.buyience.com/register",
          variant: "primary",
        }}
        secondaryAction={{
          label: "Browse integrations",
          href: "/integrations",
          variant: "ghost",
        }}
        purple={related.length ? !relatedPurple : !faqPurple}
      />
    </MarketingLayout>
  );
}
