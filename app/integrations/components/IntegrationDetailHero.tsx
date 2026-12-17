"use client";

import React from "react";
import Image from "next/image";
import Link from "next/link";
import { motion, useReducedMotion } from "framer-motion";
import Button from "@/components/Button";
import SectionCapsule from "@/components/SectionCapsule";
import { formatPublishedDate } from "@/app/blog/lib/posts";
import type { ContentPage } from "@/lib/content-pages/registry";
import type { Integration } from "../data/integrations";

type Props = {
  page: Pick<ContentPage, "h1" | "dek" | "label" | "shortName" | "publishedAt" | "updatedAt" | "authorName">;
  item?: Integration;
};

export default function IntegrationDetailHero({ page, item }: Props) {
  const reduceMotion = useReducedMotion() === true;
  const updatedDiffers = page.updatedAt !== page.publishedAt;
  const logo = item?.logo;
  const status = item?.status ?? "live";

  return (
    <header className="integration-detail-hero relative flex flex-col overflow-visible bg-hero-grid sm:min-h-[var(--home-hero-h)] sm:justify-center">
      <div className="pointer-events-none absolute inset-0 bg-hero-glows" aria-hidden="true" />
      <div className="integration-detail-hero-inner relative z-10 mx-auto grid w-full max-w-[var(--w-max,1200px)] grid-cols-1 items-stretch gap-10 px-5 py-12 sm:grid-cols-2 sm:px-8 sm:py-16">
        <div className="integrations-hero-copy flex min-h-0 flex-col text-left">
          <div className="integrations-hero-copy-main shrink-0">
            <nav aria-label="Breadcrumb" className="mb-4 text-[13px] text-(--muted)">
              <ol className="m-0 flex list-none flex-wrap items-center gap-1.5 p-0">
                <li>
                  <Link href="/" className="text-(--muted) no-underline hover:text-(--violet-deep)">
                    Home
                  </Link>
                </li>
                <li className="flex items-center gap-1.5">
                  <span aria-hidden="true">/</span>
                  <Link href="/integrations" className="text-(--muted) no-underline hover:text-(--violet-deep)">
                    Integrations
                  </Link>
                </li>
                <li className="flex items-center gap-1.5">
                  <span aria-hidden="true">/</span>
                  <span aria-current="page" className="text-(--ink)">
                    {page.shortName}
                  </span>
                </li>
              </ol>
            </nav>

            <div className="mb-3 flex flex-wrap items-center gap-2.5">
              <SectionCapsule>{page.label}</SectionCapsule>
              <span
                className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-[11px] font-extrabold tracking-[0.06em] uppercase ${
                  status === "live"
                    ? "bg-[color-mix(in_srgb,var(--success)_14%,white)] text-[var(--success,#15803d)]"
                    : "bg-(--surface) text-(--muted)"
                }`}
              >
                {status === "live" ? "Live" : "Coming soon"}
              </span>
            </div>

            <h1 className="integration-detail-hero-title mt-0 font-extrabold tracking-normal">
              {(() => {
                const short = page.shortName;
                const rest =
                  short && page.h1.toLowerCase().startsWith(short.toLowerCase())
                    ? page.h1.slice(short.length).trim()
                    : "";
                if (!short) return page.h1;
                return (
                  <>
                    <span className="grad-text">{short}</span>
                    {rest ? ` ${rest}` : null}
                  </>
                );
              })()}
            </h1>
            <p className="lede">{page.dek}</p>
            <p className="m-0 mt-3 text-[13px] text-(--muted)">
              By {page.authorName}
              <span className="mx-1.5" aria-hidden="true">
                ·
              </span>
              Published <time dateTime={page.publishedAt}>{formatPublishedDate(page.publishedAt)}</time>
              {updatedDiffers ? (
                <>
                  <span className="mx-1.5" aria-hidden="true">
                    ·
                  </span>
                  Updated <time dateTime={page.updatedAt}>{formatPublishedDate(page.updatedAt)}</time>
                </>
              ) : null}
            </p>
          </div>

          <div className="integrations-hero-copy-foot shrink-0">
            <div className="cta-row">
              <Button variant="primary" size="lg" href="https://app.buyience.com/register">
                Start free trial
              </Button>
              <Button variant="ghost" size="lg" href="/integrations">
                All integrations
              </Button>
            </div>
            <p className="trust-micro">
              14-day trial
              <span className="dot" aria-hidden="true">
                ·
              </span>
              No card required
            </p>
          </div>
        </div>

        <motion.div
          className="integration-detail-visual flex min-h-0 w-full items-center justify-center"
          initial={reduceMotion ? false : { opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.55, ease: [0.22, 1, 0.36, 1] }}
          aria-hidden="true"
        >
          <div className="integration-connect-card">
            <div className="integration-connect-node">
              <span className="integration-connect-mark integration-connect-mark--nova">N</span>
              <span className="integration-connect-name">Nova Core</span>
            </div>
            <div className="integration-connect-rail">
              <span className="integration-connect-pulse" />
            </div>
            <div className="integration-connect-node">
              <span className={`integration-connect-mark${logo ? " has-logo" : ""}`}>
                {logo ? (
                  <Image src={logo} alt="" width={36} height={36} className="integration-connect-logo" />
                ) : (
                  item?.tileText ?? page.shortName.slice(0, 2)
                )}
              </span>
              <span className="integration-connect-name">{item?.name ?? page.shortName}</span>
            </div>
          </div>
        </motion.div>
      </div>
    </header>
  );
}
