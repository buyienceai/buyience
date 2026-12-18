import React from "react";
import type { Metadata } from "next";
import MarketingLayout from "@/components/MarketingLayout";
import { getSiteUrl, isSeoIndexingEnabled, pageMetadata } from "@/lib/seo";
import SolutionsHero from "./components/SolutionsHero";
import IndustriesSection from "./components/IndustriesSection";
import DistributorGets from "./components/DistributorGets";
import SolutionsPricing from "./components/SolutionsPricing";
import SolutionsFAQ from "./components/SolutionsFAQ";
import { SOLUTIONS_FAQS } from "./solutionsFaqs";

export const metadata: Metadata = pageMetadata({
  title: "B2B Ecommerce and Quoting Software for Distributors | Buyience",
  description:
    "Buyience is a B2B commerce and quoting platform for small and mid-sized distributors, covering quoting, margin control, negotiation, inventory and buyer self-service.",
  path: "/solutions",
});

export default function SolutionsPage() {
  const siteUrl = getSiteUrl();
  const jsonLd = isSeoIndexingEnabled()
    ? {
        "@context": "https://schema.org",
        "@graph": [
          {
            "@type": "BreadcrumbList",
            itemListElement: [
              { "@type": "ListItem", position: 1, name: "Home", item: `${siteUrl}/` },
              {
                "@type": "ListItem",
                position: 2,
                name: "Solutions",
                item: `${siteUrl}/solutions`,
              },
            ],
          },
          {
            "@type": "WebPage",
            "@id": `${siteUrl}/solutions`,
            name: "B2B commerce and quoting software for distributors",
            description:
              "Buyience is a B2B commerce and quoting platform for small and mid-sized distributors, covering quoting, margin control, negotiation, inventory and buyer self-service.",
            isPartOf: { "@type": "WebSite", name: "Buyience", url: `${siteUrl}/` },
            about: {
              "@type": "SoftwareApplication",
              name: "Buyience Nova Core",
              applicationCategory: "BusinessApplication",
            },
          },
          {
            "@type": "FAQPage",
            mainEntity: SOLUTIONS_FAQS.map((item) => ({
              "@type": "Question",
              name: item.q,
              acceptedAnswer: { "@type": "Answer", text: item.a },
            })),
          },
        ],
      }
    : null;

  return (
    <MarketingLayout
      mainClassName="solutions-page"
      cta={{
        id: "trial",
        title: (
          <>
            See it on{" "}
            <span className="final-card-accent">your own catalog.</span>
          </>
        ),
        description:
          "Set up Nova Core in a trial account, load your products, and send your first AI-drafted quote.",
        primaryAction: {
          label: "Start free trial",
          href: "https://app.buyience.com/register",
          variant: "primary",
        },
        secondaryAction: {
          label: "Request a demo",
          href: "/request-a-demo",
          variant: "ghost",
        },
      }}
    >
      {jsonLd ? (
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
        />
      ) : null}
      <SolutionsHero />
      <IndustriesSection purple />
      <DistributorGets />
      <SolutionsPricing purple />
      <SolutionsFAQ />
    </MarketingLayout>
  );
}
