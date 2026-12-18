import React from "react";
import StackLogoMarquee from "@/app/components/StackLogoMarquee";

/** Same infinite logo marquee as the home “Connects with the tools…” strip. */
export default function IntegrationsLogoStrip() {
  return (
    <section className="integrations-logo-strip" aria-label="Live integrations">
      <div className="container">
        <p className="eyebrow">Live connections</p>
        <StackLogoMarquee />
      </div>
    </section>
  );
}
