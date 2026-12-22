"use client";

import React from "react";
import { motion } from "framer-motion";
import ArrowLabel from "@/components/ArrowLabel";

const PERSONAS = [
  {
    label: "Wholesalers & distributors",
    title: "Complexity, made simple",
    description:
      "Multi-warehouse inventory, tiered pricing, and volume discounts. Manage real-world complexity without the operational overhead.",
    href: "/solutions/fasteners-and-mro",
    linkLabel: "Explore fasteners & MRO",
  },
  {
    label: "Manufacturers",
    title: "No more SKU explosion",
    description:
      "The product configurator handles unlimited options. CPQ workflows turn quote-to-order into a few clicks — not a spreadsheet marathon.",
    href: "/solutions/manufacturers",
    linkLabel: "Explore manufacturers",
  },
  {
    label: "Corporate gifting",
    title: "Every gift box, priced right",
    description:
      "Custom branding, quantity breaks and seasonal peaks — quoted fast with a margin floor that holds through negotiation.",
    href: "/solutions/corporate-gifting",
    linkLabel: "Explore corporate gifting",
  },
];

export default function HomeAudiences({ purple = false }: { purple?: boolean }) {
  return (
    <section className={purple ? "bg-(--surface)" : undefined}>
      <div className="container">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-100px" }}
          transition={{ duration: 0.5 }}
          className="center-head reveal in"
        >
          <p className="eyebrow">BUILT FOR YOU</p>
          <h2>However you sell, we fit</h2>
        </motion.div>

        <div className="mt-12 grid grid-cols-1 gap-5 min-[861px]:grid-cols-3">
          {PERSONAS.map((persona, idx) => (
            <motion.a
              key={persona.label}
              href={persona.href}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-50px" }}
              transition={{ delay: idx * 0.06, duration: 0.5 }}
              className="rounded-[20px] border border-[#EDE6FB] bg-[linear-gradient(160deg,#fff,#FAF7FF)] p-[30px] text-left text-inherit no-underline transition-[border-color,box-shadow,transform] duration-180 hover:-translate-y-0.5 hover:border-[#D9CEF5] hover:shadow-[0_10px_24px_rgba(23,18,65,0.06)] hover:no-underline"
            >
              <p className="m-0 text-xs font-extrabold uppercase tracking-[0.08em] text-[#6E2CF4]">
                {persona.label}
              </p>
              <h3 className="mt-3 mb-2.5 !text-[22px] font-bold text-[#1B1033]">
                {persona.title}
              </h3>
              <p className="m-0 text-[15px] font-medium leading-[1.55] text-[#5A4B7C]">
                {persona.description}
              </p>
              <p className="mt-4 mb-0 text-[13.5px] font-semibold text-[#6E2CF4]">
                <ArrowLabel>{persona.linkLabel}</ArrowLabel>
              </p>
            </motion.a>
          ))}
        </div>
      </div>
    </section>
  );
}
