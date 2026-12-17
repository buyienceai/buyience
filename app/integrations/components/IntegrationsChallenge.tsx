"use client";

import React from "react";
import ChallengeSection from "@/components/ChallengeSection";

const cards = [
  {
    marker: "01",
    title: "Catalogue import",
    description:
      "Import Shopify products and categories. Pick two similar variants and check which SKU appears on the wholesale quote.",
  },
  {
    marker: "02",
    title: "Payment collection",
    description:
      "Compare the amount due with the gateway charge. Give accounts the transaction reference they need to locate the payment.",
  },
  {
    marker: "03",
    title: "Warehouse pickup",
    description:
      "Sync pickup locations from Shiprocket and confirm the collection address with the team packing the order.",
  },
];

/** Same challenge pattern as platform-overview / shared ChallengeSection (home has no challenge block). */
export default function IntegrationsChallenge({ purple = false }: { purple?: boolean }) {
  return (
    <ChallengeSection
      eyebrow="IN PRACTICE"
      heading="Follow one order from catalogue to collection"
      lede="Check the details each team needs before the next person takes over."
      cards={cards}
      purple={purple}
    />
  );
}
