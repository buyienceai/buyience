"use client";

import React from "react";
import { motion } from "framer-motion";
import { ArrowRight, Factory, Gift, Wrench, Car, Package, Cable, FlaskConical, type LucideIcon } from "lucide-react";
import EyebrowPill from "@/components/EyebrowPill";

type Industry = {
  label: string;
  title: string;
  description: string;
  href: string;
  icon: LucideIcon;
};

const INDUSTRIES: Industry[] = [
  {
    label: "Fasteners & MRO",
    title: "Fasteners & MRO distribution",
    description:
      "Thousands of near-identical SKUs, thin per-line margins, and buyers who reorder the same twelve items every month.",
    href: "/solutions/fasteners-and-mro",
    icon: Wrench,
  },
  {
    label: "Corporate gifting",
    title: "Corporate gifting",
    description:
      "Custom branding on every order, quantity price breaks, RFPs with forty line items, and a demand curve that doubles before Diwali.",
    href: "/solutions/corporate-gifting",
    icon: Gift,
  },
  {
    label: "Manufacturers",
    title: "Manufacturers",
    description:
      "Configurable products, distributor-direct pricing, and a quote that has to survive the trip to fulfilment.",
    href: "/solutions/manufacturers",
    icon: Factory,
  },
  { label: "Automotive", title: "Automotive", description: "Help parts buyers identify the right variant and reorder at dealer prices.", href: "/solutions/by-industry/automotive", icon: Car },
  { label: "Industrial packaging", title: "Industrial packaging", description: "Quote custom dimensions, materials and production quantities.", href: "/industrial-packaging", icon: Package },
  { label: "Electrical & plumbing", title: "Electrical & plumbing", description: "Quote coils, lengths and boxes against a contractor’s materials list.", href: "/solutions/electrical-and-plumbing", icon: Cable },
  { label: "Chemicals & lubricants", title: "Chemicals & lubricants", description: "Compare grades, pack sizes and delivered margins.", href: "/solutions/chemicals-and-lubricants", icon: FlaskConical },
];

export default function IndustriesSection({ purple = false }: { purple?: boolean }) {
  const headerVariants = {
    hidden: { opacity: 0, y: 16 },
    visible: { opacity: 1, y: 0, transition: { duration: 0.45 } },
  };

  const cardVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: (index: number) => ({
      opacity: 1,
      y: 0,
      transition: {
        delay: index * 0.06,
        duration: 0.42,
        ease: "easeOut" as const,
      },
    }),
  };

  return (
    <section
      id="industries"
      className={`industries ${purple ? "bg-(--surface)" : ""}`.trim()}
      style={purple ? { background: "var(--surface)" } : undefined}
    >
      <div className="container">
        <motion.div
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-100px" }}
          variants={headerVariants}
          className="center-head"
        >
          <EyebrowPill>CHOOSE YOUR INDUSTRY</EyebrowPill>
          <h2>
            Built for how <span className="grad-text">your trade sells.</span>
          </h2>
          <p className="lede">
            Start with the one that matches how you quote
            and reorder today.
          </p>
        </motion.div>

        <div className="mt-12 grid grid-cols-1 gap-4 min-[861px]:grid-cols-3">
          {INDUSTRIES.map((industry, index) => {
            const Icon = industry.icon;
            return (
              <motion.a
                key={industry.href}
                custom={index}
                initial="hidden"
                whileInView="visible"
                viewport={{ once: true, margin: "-50px" }}
                variants={cardVariants}
                href={industry.href}
                className="ind-life-card group flex h-full flex-col rounded-[14px] border border-(--border) bg-white p-7 text-left text-(--ink) no-underline transition-[transform,box-shadow,border-color] duration-180 hover:-translate-y-0.5 hover:border-(--violet) hover:shadow-(--shadow-1) hover:no-underline sm:p-8"
              >
                <span
                  className="mb-5 flex size-10 items-center justify-center rounded-[10px] bg-(--violet-tint) text-(--violet-deep)"
                  aria-hidden="true"
                >
                  <Icon size={20} strokeWidth={2} />
                </span>
                <span className="mb-3 font-mono text-[10.5px] tracking-[0.12em] text-(--violet-deep) uppercase">
                  {industry.label}
                </span>
                <h3 className="m-0 mb-2 text-[1.0625rem] leading-snug tracking-[-0.01em] text-(--ink)">
                  {industry.title}
                </h3>
                <p className="m-0 flex-1 text-[14px] leading-relaxed text-(--muted)">
                  {industry.description}
                </p>
                <span className="mt-4 inline-flex items-center gap-1.5 text-[13.5px] font-semibold text-(--violet-deep)">
                  Open solution
                  <ArrowRight
                    size={14}
                    strokeWidth={2.25}
                    className="transition-transform duration-180 group-hover:translate-x-[3px]"
                    aria-hidden="true"
                  />
                </span>
              </motion.a>
            );
          })}
        </div>

        <motion.p
          initial={{ opacity: 0 }}
          whileInView={{ opacity: 1 }}
          viewport={{ once: true }}
          transition={{ delay: 0.2 }}
          className="mt-7 text-center text-[14.5px] text-(--muted)"
        >
          Don&apos;t see your industry?{" "}
          <a href="/contact" className="font-semibold text-(--violet-deep) no-underline hover:underline">
            Tell us how you sell
          </a>{" "}
          and we&apos;ll show you how the same platform fits.
        </motion.p>
      </div>
    </section>
  );
}
