"use client";

import React from "react";
import FaqSection from "@/components/FaqSection";

export default function IntegrationsFAQ({ purple = false }: { purple?: boolean }) {
  const faqs = [
    {
      q: "How do I connect an integration?",
      a: "Open the guide for your service. Payment gateways use payment settings, Shopify imports start in Integrations, and WooCommerce quote requests use the WordPress plugin.",
    },
    {
      q: "What if my tool isn't listed?",
      a: "Send us the tool name, the records you need to move and which system should receive them. We can check whether an API connection or webhook fits that workflow.",
    },
    {
      q: "How do webhooks work?",
      a: "A webhook sends a notification to a configured endpoint when a supported event occurs. Check the event and test delivery before using it to trigger work in another system.",
    },
    {
      q: "Can I use Nova Core alongside my existing store?",
      a: "Yes. Import Shopify products and categories into Buyience, or add quote requests to WooCommerce through the WordPress plugin. Decide where your team will manage stock and fulfilment before launch.",
    },
  ];

  return (
    <FaqSection
      eyebrow="QUESTIONS, ANSWERED"
      title="Integration FAQs"
      items={faqs}
      purple={purple}
    />
  );
}
