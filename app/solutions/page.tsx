import React from "react";
import type { Metadata } from "next";
import MarketingLayout from "@/components/MarketingLayout";
import { pageMetadata } from "@/lib/seo";
import SolutionsHero from "./components/SolutionsHero";
import CapabilitiesSuite from "./components/CapabilitiesSuite";
import IndustriesSection from "./components/IndustriesSection";
import IntegrationsSection from "./components/IntegrationsSection";
import SolutionsFAQ from "./components/SolutionsFAQ";

export const metadata: Metadata = pageMetadata({
  title: "B2B Ecommerce and Quoting Software for Distributors | Buyience",
  description:
    "B2B commerce and quoting software for small and mid-sized distributors: quotes, margin floors, negotiation, multi-warehouse stock and buyer self-service. By industry: MRO, gifting, packaging, manufacturers.",
  path: "/solutions",
});

export default function SolutionsPage() {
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
        description: "Set up Nova Core in a trial account, load your products, and send your first AI-drafted quote.",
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
      <SolutionsHero />
      <CapabilitiesSuite />
      <IndustriesSection purple />
      <IntegrationsSection />
      <SolutionsFAQ purple />
    </MarketingLayout>
  );
}
