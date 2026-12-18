import React from "react";
import Button from "@/components/Button";
import SectionCapsule from "@/components/SectionCapsule";
import IntegrationsHubDemo from "./IntegrationsHubDemo";

export default function IntegrationsHero() {
  return (
    <header className="integrations-hero relative flex flex-col overflow-hidden bg-hero-grid sm:min-h-[var(--home-hero-h)] sm:justify-center">
      <div className="pointer-events-none absolute inset-0 bg-hero-glows" aria-hidden="true" />
      <div className="integrations-hero-inner relative z-10 mx-auto grid w-full max-w-[var(--w-max,1200px)] grid-cols-1 items-stretch gap-10 px-5 py-12 sm:grid-cols-2 sm:px-8">
        <div className="integrations-hero-copy flex min-h-0 flex-col justify-center self-stretch text-left">
          <div className="integrations-hero-copy-main">
            <SectionCapsule>Integrations</SectionCapsule>
            <h1 className="integrations-hero-title mt-0 font-extrabold tracking-normal">
              Integrations that connect Nova Core to{" "}
              <span className="grad-text">the stack you already run.</span>
            </h1>
            <p className="lede">
              Import a catalogue, connect your payment gateway or track a storefront enquiry. Choose a service to see how to set it up and what to check before going live.
            </p>
          </div>
          <div className="integrations-hero-copy-foot">
            <div className="cta-row">
              <Button variant="primary" size="lg" href="#directory">
                Browse integrations
              </Button>
              <Button variant="ghost" size="lg" href="https://app.buyience.com/register">
                Start free trial
              </Button>
            </div>
          </div>
        </div>

        <IntegrationsHubDemo />
      </div>
    </header>
  );
}
