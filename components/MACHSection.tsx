"use client";

import React from "react";
import { motion } from "framer-motion";
import Button from "@/components/Button";

export type MACHCard = {
  letter: string;
  title: string;
  description: string;
};

type MACHSectionProps = {
  eyebrow: string;
  title: React.ReactNode;
  lede: string;
  cards: MACHCard[];
  ctaHref?: string;
  ctaLabel?: string;
  children?: React.ReactNode;
  /** Sitewide alternating-section-background rule: true = purple (var(--surface)); default/false = white. */
  purple?: boolean;
};

export default function MACHSection({
  eyebrow,
  title,
  lede,
  cards,
  ctaHref,
  ctaLabel,
  children,
  purple = false,
}: MACHSectionProps) {
  const showCta = Boolean(ctaHref && ctaLabel);

  return (
    <section className={`mach mach-section ${purple ? "bg-(--surface)" : ""}`.trim()}>
      <div className="container">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-100px" }}
          transition={{ duration: 0.5 }}
          className="center-head reveal in"
        >
          <p className="eyebrow">{eyebrow}</p>
          <h2>{title}</h2>
          <p className="lede">{lede}</p>
        </motion.div>

        <div className="mach-grid grid grid-cols-1 gap-[18px] mt-12 min-[641px]:grid-cols-2 min-[961px]:grid-cols-4">
          {cards.map((card, idx) => (
            <motion.div
              key={card.letter}
              initial={{ opacity: 0, y: 25 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-50px" }}
              transition={{ delay: idx * 0.08, duration: 0.5 }}
              className="mach-card reveal in bg-white text-left rounded-[18px] border border-[#EDE6FB] px-6 py-7"
            >
              <span
                className="letter block text-[52px] font-extrabold leading-none text-[#6E2CF4] opacity-[0.18]"
                aria-hidden="true"
              >
                {card.letter}
              </span>
              <h3 className="mt-2 mb-1.5 text-[19px] font-bold text-[#1B1033]">{card.title}</h3>
              <p className="m-0 text-sm font-medium leading-normal text-[#5A4B7C]">{card.description}</p>
            </motion.div>
          ))}
        </div>

        {children}

        {showCta ? (
          <motion.div
            initial={{ opacity: 0 }}
            whileInView={{ opacity: 1 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5, delay: 0.25 }}
            className="cta-row reveal in mt-8 flex justify-center"
          >
            <Button variant="primary" size="lg" href={ctaHref!} arrow>
              {ctaLabel}
            </Button>
          </motion.div>
        ) : null}
      </div>
    </section>
  );
}
