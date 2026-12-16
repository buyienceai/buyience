"use client";

import React from "react";
import FaqSection from "@/components/FaqSection";
import { SOLUTIONS_FAQS } from "../solutionsFaqs";

export default function SolutionsFAQ({ purple = false }: { purple?: boolean }) {
  return (
    <FaqSection
      eyebrow="QUESTIONS"
      title="Before you ask."
      items={[...SOLUTIONS_FAQS]}
      purple={purple}
    />
  );
}
