import React from "react";
import type { Metadata } from "next";
import MarketingLayout from "@/components/MarketingLayout";
import FinalCTA from "@/components/FinalCTA";
import { pageMetadata } from "@/lib/seo";
import IntegrationsHero from "./components/IntegrationsHero";
import IntegrationsLogoStrip from "./components/IntegrationsLogoStrip";
import IntegrationsDirectory from "./components/IntegrationsDirectory";
import HowItConnects from "./components/HowItConnects";
import IntegrationsChallenge from "./components/IntegrationsChallenge";
import IntegrationsFAQ from "./components/IntegrationsFAQ";

export const metadata: Metadata = pageMetadata({
  title: "B2B Ecommerce Integrations | Payments, Commerce, Shipping & More",
  description:
    "Connect Buyience Nova Core to the stack you already run. Browse live integrations by category — each opens to a detail page — or build your own with the API.",
  path: "/integrations",
});

export default function IntegrationsPage() {
  return (
    <MarketingLayout mainClassName="integrations-page" cta={false}>
      <IntegrationsHero />
      {/* Logo strip stays white immediately after hero (AGENTS.md exception). */}
      <IntegrationsLogoStrip />
      {/* Directory is purple via its own `.dir` CSS rule. */}
      <IntegrationsDirectory />
      <HowItConnects />
      <IntegrationsChallenge purple />
      <IntegrationsFAQ />
      <FinalCTA
        purple
        title={
          <>
            Your stack, connected{" "}
            <span className="final-card-accent">in an afternoon.</span>
          </>
        }
        description="Payments, commerce, marketing, shipping, analytics — plus an API for everything else."
        primaryAction={{
          label: "Start free trial",
          href: "https://app.buyience.com/register",
          variant: "primary",
        }}
        secondaryAction={{
          label: "See Pricing",
          href: "/pricing",
          variant: "ghost",
        }}
      />
    </MarketingLayout>
  );
}
