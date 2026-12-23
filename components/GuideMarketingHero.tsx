"use client";

import React from "react";
import Link from "next/link";
import Button from "@/components/Button";
import SectionCapsule from "@/components/SectionCapsule";
import GuideHeroDemo from "@/components/GuideHeroDemo";
import { SECTION_META, contentPagePath, type ContentPage } from "@/lib/content-pages/registry";

type Crumb = { name: string; path: string };

type Props = {
  page: Pick<ContentPage, "section" | "slug" | "h1" | "dek" | "label" | "shortName"> &
    Partial<Pick<ContentPage, "updatedAt">>;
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
  primaryCta = { label: "Start free trial", href: "https://app.buyience.com/register" },
  secondaryCta = { label: "Request a demo", href: "/request-a-demo" },
  visual = "default",
}: Props) {
  void _back;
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
        <div className="guide-marketing-hero-copy flex min-h-0 flex-col justify-center self-stretch text-left">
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
            <h1 className="guide-marketing-hero-title mt-0 font-extrabold tracking-normal">
              {accentH1(page.h1, page.shortName)}
            </h1>
            <p className="lede max-w-[34rem]">{page.dek}</p>
          </div>

          <div className="guide-marketing-hero-copy-foot">
            <div className="cta-row">
              <Button variant="primary" size="lg" href={primaryCta.href} arrow>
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
              <span>
                14-day trial · No card required
                {/* Competitor and price content goes stale fastest, so show when it was last checked. */}
                {page.updatedAt && (page.section === "alternatives" || page.section === "pricing") ? (
                  <>
                    {" · Updated "}
                    <time dateTime={page.updatedAt}>
                      {new Date(page.updatedAt).toLocaleDateString("en-GB", {
                        day: "numeric",
                        month: "short",
                        year: "numeric",
                        timeZone: "UTC",
                      })}
                    </time>
                  </>
                ) : null}
              </span>
            </p>
          </div>
        </div>

        <GuideHeroDemo visual={visual} shortName={page.shortName} />
      </div>
    </header>
  );
}
