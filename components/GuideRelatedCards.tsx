"use client";

import React from "react";
import Link from "next/link";
import { motion, useReducedMotion } from "framer-motion";
import { ArrowRight } from "lucide-react";

export type GuideRelatedCard = {
  href: string;
  title: string;
  blurb?: string;
};

type Props = {
  eyebrow?: string;
  title: string;
  lede?: string;
  cards: GuideRelatedCard[];
  purple?: boolean;
};

export default function GuideRelatedCards({
  eyebrow = "Related",
  title,
  lede,
  cards,
  purple = false,
}: Props) {
  const reduceMotion = useReducedMotion() === true;
  if (!cards.length) return null;

  return (
    <section className={purple ? "bg-(--surface)" : undefined}>
      <div className="container">
        <motion.div
          initial={reduceMotion ? false : { opacity: 0, y: 16 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          transition={{ duration: 0.45 }}
          className="center-head reveal in"
        >
          {eyebrow ? <p className="eyebrow">{eyebrow}</p> : null}
          <h2>{title}</h2>
          {lede ? <p className="lede">{lede}</p> : null}
        </motion.div>

        <div className="guide-related-grid">
          {cards.map((card, idx) => (
            <motion.div
              key={card.href}
              initial={reduceMotion ? false : { opacity: 0, y: 12 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-40px" }}
              transition={{ delay: idx * 0.05, duration: 0.4 }}
            >
              <Link
                href={card.href}
                className="guide-related-card group flex h-full flex-col text-(--ink) no-underline transition-[border-color,box-shadow,transform] duration-180 hover:-translate-y-0.5 hover:border-(--violet) hover:shadow-(--shadow-1) hover:no-underline"
              >
                <span className="text-[16px] font-bold tracking-[-0.01em] group-hover:text-(--violet-deep)">
                  {card.title}
                </span>
                {card.blurb ? (
                  <span className="mt-2 flex-1 text-[14px] leading-relaxed text-(--muted)">{card.blurb}</span>
                ) : null}
                <span className="mt-4 inline-flex items-center gap-1.5 text-[13px] font-semibold text-(--violet-deep)">
                  Read guide
                  <ArrowRight size={14} strokeWidth={2.25} aria-hidden="true" />
                </span>
              </Link>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
