"use client";

import React from "react";
import FaqSection from "@/components/FaqSection";

// Copy from Buyience_Solutions_Industry_Pages_Draft1.docx (/solutions hub FAQ).
export const SOLUTIONS_FAQS = [
  {
    q: "Is Buyience an accounting system?",
    a: "No. Buyience is sales and operations software covering everything before the invoice: quotes, negotiation, margin control, inventory and reorders. Financial data flows to Tally.",
  },
  {
    q: "Do you charge per order?",
    a: "No. There is no per-order transaction fee at any volume.",
  },
  {
    q: "Can I run more than one storefront?",
    a: "Not at present. Buyience runs one storefront per account, which can be connected to your own domain and designed to match your brand. If you need separate storefronts for separate brands, Buyience is not the right fit today.",
  },
  {
    q: "Which industries does Buyience suit?",
    a: "It is built for distributors, wholesalers and manufacturers selling to business buyers on agreed prices and terms: industrial distribution and MRO, corporate gifting, packaging, and manufacturers selling through distributors.",
  },
];

export default function SolutionsFAQ({ purple = false }: { purple?: boolean }) {
  return <FaqSection eyebrow="QUESTIONS" title="Before you ask." items={SOLUTIONS_FAQS} purple={purple} />;
}
