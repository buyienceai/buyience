"use client";

import React from "react";
import Image from "next/image";
import Link from "next/link";
import { motion, useReducedMotion } from "framer-motion";
import { ArrowRight } from "lucide-react";
import { contentPagePath, type ContentPage } from "@/lib/content-pages/registry";
import { integrationsData } from "../data/integrations";

type Props = {
  pages: ContentPage[];
  categoryLabel: string;
  purple?: boolean;
};

export default function IntegrationRelatedSection({ pages, categoryLabel, purple = false }: Props) {
  const reduceMotion = useReducedMotion() === true;
  if (!pages.length) return null;

  const allSameCategory = pages.every((p) => p.label === categoryLabel);
  const eyebrow = allSameCategory ? categoryLabel.toUpperCase() : "INTEGRATIONS";
  const lede = allSameCategory
    ? "Other live connections in the same category."
    : "Other live connections worth checking next.";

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
          <p className="eyebrow">{eyebrow}</p>
          <h2>Related integrations</h2>
          <p className="lede">{lede}</p>
        </motion.div>

        <div className={`int-related-grid${pages.length < 3 ? ` int-related-grid--${pages.length}` : ""}`}>
          {pages.map((page, idx) => {
            const item = integrationsData.find((i) => i.id === page.slug);
            return (
              <motion.div
                key={page.slug}
                initial={reduceMotion ? false : { opacity: 0, y: 14 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true, margin: "-40px" }}
                transition={{ delay: idx * 0.06, duration: 0.4 }}
              >
                <Link
                  href={contentPagePath(page)}
                  className="int int--link group flex h-full flex-col text-(--ink) no-underline transition-[border-color,box-shadow,transform] duration-180 hover:-translate-y-0.5 hover:border-(--violet) hover:shadow-(--shadow-1) hover:no-underline"
                >
                  <div className="int-top">
                    <span className={`tile${item?.logo ? " has-logo" : ""}`}>
                      {item?.logo ? (
                        <Image src={item.logo} alt="" width={28} height={28} className="tile-logo" />
                      ) : (
                        item?.tileText ?? page.shortName.slice(0, 2)
                      )}
                    </span>
                    <div className="int-name">
                      <b>{page.shortName}</b>
                      <span>{page.label}</span>
                    </div>
                  </div>
                  {page.cardBlurb ? <p>{page.cardBlurb}</p> : null}
                  <span className="mt-auto inline-flex items-center gap-1.5 pt-3 text-[13px] font-semibold text-(--violet-deep)">
                    View integration
                    <ArrowRight size={14} strokeWidth={2.25} aria-hidden="true" />
                  </span>
                </Link>
              </motion.div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
