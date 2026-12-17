"use client";

import React from "react";
import Link from "next/link";
import { motion, useReducedMotion } from "framer-motion";
import Button from "@/components/Button";
import SectionCapsule from "@/components/SectionCapsule";
import { SECTION_META, contentPagePath, type ContentPage } from "@/lib/content-pages/registry";

type Crumb = { name: string; path: string };

type Props = {
  page: Pick<ContentPage, "section" | "slug" | "h1" | "dek" | "label" | "shortName">;
  /** Override path (hub pages). */
  path?: string;
  crumbs?: Crumb[];
  /** Kept for API compat — hub navigation stays in breadcrumbs, not the secondary CTA. */
  back?: { label: string; href: string } | null;
  primaryCta?: { label: string; href: string };
  secondaryCta?: { label: string; href: string };
  /** Right-column illustration variant. */
  visual?: "alternatives" | "solutions" | "india" | "pricing" | "default";
};

function HeroVisual({ visual, shortName }: { visual: NonNullable<Props["visual"]>; shortName: string }) {
  const competitor = shortName.replace(/\s+alternative$/i, "").trim() || "Current stack";

  if (visual === "pricing") {
    return (
      <div className="guide-hero-visual-card" aria-hidden="true">
        <div className="guide-hero-cost-row">
          <span className="guide-hero-cost-label">Year 1</span>
          <span className="guide-hero-cost-bar guide-hero-cost-bar--a" />
        </div>
        <div className="guide-hero-cost-row">
          <span className="guide-hero-cost-label">Renewal</span>
          <span className="guide-hero-cost-bar guide-hero-cost-bar--b" />
        </div>
        <p className="guide-hero-visual-note">Compare setup + subscription separately</p>
      </div>
    );
  }

  if (visual === "india") {
    return (
      <div className="guide-hero-visual-card guide-hero-visual-card--stack" aria-hidden="true">
        {["INR pricing", "Dealer reorders", "Negotiated quotes", "Local payment rails"].map((label) => (
          <div key={label} className="guide-hero-stack-item">
            <span className="guide-hero-stack-dot" />
            {label}
          </div>
        ))}
      </div>
    );
  }

  if (visual === "solutions") {
    return (
      <div className="guide-hero-visual-card guide-hero-visual-card--stack" aria-hidden="true">
        {["Catalogue clarity", "Project vs repeat rates", "Revision checks", "Margin on the line"].map((label, i) => (
          <div key={label} className="guide-hero-stack-item">
            <span className="guide-hero-stack-num">{String(i + 1).padStart(2, "0")}</span>
            {label}
          </div>
        ))}
      </div>
    );
  }

  // alternatives + default: switch framing
  return (
    <div className="guide-hero-visual-card guide-hero-connect" aria-hidden="true">
      <div className="guide-hero-connect-node">
        <span className="guide-hero-connect-mark">Now</span>
        <span className="guide-hero-connect-name">{competitor}</span>
      </div>
      <div className="guide-hero-connect-rail">
        <span className="guide-hero-connect-pulse" />
      </div>
      <div className="guide-hero-connect-node">
        <span className="guide-hero-connect-mark guide-hero-connect-mark--nova">N</span>
        <span className="guide-hero-connect-name">Buyience</span>
      </div>
    </div>
  );
}

function accentH1(h1: string, shortName: string) {
  const key = shortName.replace(/\s+alternative$/i, "").trim();
  const variants = key
    ? [key, key.replace(/\s*&\s*/g, " and "), key.replace(/\s+and\s+/gi, " & ")]
    : [];
  for (const variant of variants) {
    const idx = h1.toLowerCase().indexOf(variant.toLowerCase());
    if (idx >= 0) {
      return (
        <>
          {h1.slice(0, idx)}
          <span className="grad-text">{h1.slice(idx, idx + variant.length)}</span>
          {h1.slice(idx + variant.length)}
        </>
      );
    }
  }
  return h1;
}

export default function GuideMarketingHero({
  page,
  path,
  crumbs,
  back: _back,
  primaryCta = { label: "Start free trial →", href: "https://app.buyience.com/register" },
  secondaryCta = { label: "Request a demo", href: "/request-a-demo" },
  visual = "default",
}: Props) {
  void _back;
  const reduceMotion = useReducedMotion() === true;
  const meta = SECTION_META[page.section];
  const pagePath = path ?? contentPagePath(page);
  const trail: Crumb[] =
    crumbs ??
    [
      ...(meta.hubPath ? [{ name: meta.name, path: meta.hubPath }] : []),
      { name: page.shortName, path: pagePath },
    ];

  return (
    <header className="guide-marketing-hero relative flex flex-col overflow-hidden bg-hero-grid sm:min-h-[var(--home-hero-h)] sm:justify-center">
      <div className="pointer-events-none absolute inset-0 bg-hero-glows" aria-hidden="true" />
      <div className="guide-marketing-hero-inner relative z-10 mx-auto grid w-full max-w-[var(--w-max,1200px)] grid-cols-1 items-stretch gap-10 px-5 py-12 sm:grid-cols-2 sm:px-8">
        <div className="guide-marketing-hero-copy flex min-h-0 flex-col text-left">
          <div className="guide-marketing-hero-copy-main">
            <nav aria-label="Breadcrumb" className="mb-4 text-[13px] text-(--muted)">
              <ol className="m-0 flex list-none flex-wrap items-center gap-1.5 p-0">
                <li>
                  <Link href="/" className="text-(--muted) no-underline hover:text-(--violet-deep)">
                    Home
                  </Link>
                </li>
                {trail.map((c, i) => (
                  <li key={c.path} className="flex items-center gap-1.5">
                    <span aria-hidden="true">/</span>
                    {i === trail.length - 1 ? (
                      <span aria-current="page" className="text-(--ink)">
                        {c.name}
                      </span>
                    ) : (
                      <Link href={c.path} className="text-(--muted) no-underline hover:text-(--violet-deep)">
                        {c.name}
                      </Link>
                    )}
                  </li>
                ))}
              </ol>
            </nav>

            <SectionCapsule>{page.label}</SectionCapsule>
            <h1 className="guide-marketing-hero-title mt-3 font-extrabold tracking-normal">
              {accentH1(page.h1, page.shortName)}
            </h1>
            <p className="lede mt-3 max-w-[40ch]">{page.dek}</p>
          </div>

          <div className="guide-marketing-hero-copy-foot">
            <div className="cta-row">
              <Button variant="primary" size="lg" href={primaryCta.href}>
                {primaryCta.label}
              </Button>
              {secondaryCta ? (
                <Button variant="ghost" size="lg" href={secondaryCta.href}>
                  {secondaryCta.label}
                </Button>
              ) : null}
            </div>
            <p className="trust-micro">
              <span className="trust-live" aria-hidden="true" />
              14-day trial · No card required
            </p>
          </div>
        </div>

        <motion.div
          className="guide-marketing-hero-visual flex min-h-0 w-full items-center justify-center"
          initial={reduceMotion ? false : { opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.55, ease: [0.22, 1, 0.36, 1] }}
        >
          <HeroVisual visual={visual} shortName={page.shortName} />
        </motion.div>
      </div>
    </header>
  );
}
