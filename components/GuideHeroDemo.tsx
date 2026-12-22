"use client";

import React, { useEffect, useState } from "react";
import Image from "next/image";
import { useReducedMotion } from "framer-motion";
import buyienceIcon from "@/app/icon.png";

type Visual = "alternatives" | "solutions" | "india" | "pricing" | "default";

type Props = {
  visual: Visual;
  shortName: string;
};

const ALT_STEPS = [
  { id: "fit", label: "Check if your orders start as quotes" },
  { id: "margin", label: "Put a floor on every discount" },
  { id: "room", label: "Negotiate in one shared room" },
  { id: "switch", label: "Trial three real orders end-to-end" },
] as const;

const SOLUTION_STEPS = [
  { id: "catalog", label: "Catalogue clarity for every SKU" },
  { id: "rates", label: "Project vs repeat account rates" },
  { id: "revisions", label: "Revision checks before send" },
  { id: "margin", label: "Margin visible on the line" },
] as const;

/** Hero chips by industry page. Keyed on the start of the page's short name. */
const INDUSTRY_CHIPS = {
  electrical: { sku: "Cable · metre", pack: "Fittings · box", money: "Line margin", pending: "Walk the checks on a real materials list" },
  chemicals: { sku: "Hydraulic oil · grade", pack: "Pail 20 L · Drum 210 L", money: "Landed cost per litre", pending: "Walk the checks on a real repeat order" },
};

const CHEMICAL_STEPS = [
  { id: "grade", label: "Match the grade to the site" },
  { id: "pack", label: "Confirm pack size and count" },
  { id: "landed", label: "Compare landed cost per litre" },
  { id: "approval", label: "Get approval for any substitute" },
] as const;

const INDIA_STEPS = [
  { id: "inr", label: "INR pricing on every quote" },
  { id: "dealer", label: "Dealer reorders at agreed rates" },
  { id: "nego", label: "Negotiated quotes stay with sales" },
  { id: "rails", label: "Local payment rails connected" },
] as const;

const COMPETITOR_LOGOS: Record<string, string> = {
  cloudfy: "/images/alternatives/cloudfy.png",
  zoho: "/images/alternatives/zoho.png",
  zoey: "/images/alternatives/zoey.png",
  storehippo: "/images/alternatives/storehippo.png",
  sparklayer: "/images/alternatives/sparklayer.png",
};

function competitorLogo(name: string) {
  const key = name.toLowerCase().replace(/[^a-z]/g, "");
  return Object.entries(COMPETITOR_LOGOS).find(([k]) => key.startsWith(k))?.[1];
}

function competitorInitials(name: string) {
  const parts = name.split(/\s+/).filter(Boolean);
  if (parts.length >= 2) return (parts[0][0] + parts[1][0]).toUpperCase();
  return name.slice(0, 2).toUpperCase() || "SL";
}

export default function GuideHeroDemo({ visual, shortName }: Props) {
  const reduceMotion = useReducedMotion() === true;
  const raw = shortName.replace(/\s+alternative$/i, "").trim();
  const isHub = !raw || /^alternatives?$/i.test(raw);
  const competitor = isHub ? "Current stack" : raw;

  if (visual === "pricing") {
    return (
      <div className="guide-hero-demo relative flex min-h-0 w-full flex-col items-center justify-center self-stretch">
        <div className="aiq-console w-full" aria-label="Cost comparison demo">
          <div className="aiq-head">
            <span className="aiq-head-dot" aria-hidden="true" />
            <span className="aiq-head-title">Two example quotes</span>
            <span className="aiq-head-live">Example</span>
          </div>
          <div className="aiq-body guide-hero-demo-body">
            <div className="guide-hero-cost-legend" aria-hidden="true">
              <span className="guide-hero-cost-swatch guide-hero-cost-swatch--a" />
              Storefront with add-ons
              <span className="guide-hero-cost-swatch guide-hero-cost-swatch--b" />
              Bundled platform
            </div>
            {/* Same figures as the table in content/pricing/b2b-ecommerce-platform-cost-comparison.mdx.
                Bars share one scale. Keep both in sync. */}
            <CostRow label="Setup" left="₹60,000" right="₹12,000" leftW="50%" rightW="10%" />
            <CostRow label="Year 1 sub" left="₹84,000" right="₹1,08,000" leftW="70%" rightW="90%" />
            <div className="guide-hero-cost-total">
              <span className="guide-hero-cost-total-label">Year 1 total</span>
              <span className="guide-hero-cost-total-pair">
                <span>₹1,44,000</span>
                <span className="guide-hero-cost-total-vs">vs</span>
                <span className="guide-hero-cost-total-buy">₹1,20,000</span>
              </span>
            </div>
            <div className="guide-hero-demo-result">
              <span className="guide-hero-demo-result-label">Illustrative</span>
              <span className="guide-hero-demo-result-value">
                Example quotes, not Buyience prices
              </span>
            </div>
          </div>
        </div>
      </div>
    );
  }

  const isChemicals = /^chemical/i.test(shortName);
  const industry = isChemicals ? INDUSTRY_CHIPS.chemicals : INDUSTRY_CHIPS.electrical;
  const steps =
    visual === "solutions" ? (isChemicals ? CHEMICAL_STEPS : SOLUTION_STEPS) : visual === "india" ? INDIA_STEPS : ALT_STEPS;
  const title =
    visual === "solutions"
      ? "Industry quoting checks"
      : visual === "india"
        ? "India dealer workflow"
        : isHub
          ? "Pick a switch path"
          : `Switch from ${competitor}`;

  return (
    <StepConsole
      title={title}
      steps={steps}
      reduceMotion={reduceMotion}
      competitor={competitor}
      competitorMark={isHub ? "Now" : competitorInitials(competitor)}
      competitorLogo={isHub ? undefined : competitorLogo(competitor)}
      showPair={visual === "alternatives" || visual === "default"}
      industry={visual === "solutions" ? industry : undefined}
      showIndiaHeader={visual === "india"}
      resultLabel={visual === "solutions" ? "Industry fit" : visual === "india" ? "India check" : "Switch test"}
      resultReady={
        visual === "solutions"
          ? "Ready for a catalogue trial"
          : visual === "india"
            ? "Ready for a dealer reorder test"
            : "Ready to trial three real orders"
      }
      resultPending={
        visual === "solutions"
          ? industry.pending
          : visual === "india"
            ? "Walk INR pricing before you invite dealers"
            : "Walk the checks before you migrate"
      }
    />
  );
}

function CostRow({
  label,
  left,
  right,
  leftW,
  rightW,
}: {
  label: string;
  left: string;
  right: string;
  leftW: string;
  rightW: string;
}) {
  return (
    <div className="guide-hero-cost-row">
      <span className="guide-hero-cost-label">{label}</span>
      <div className="guide-hero-cost-bars">
        <div className="guide-hero-cost-bar-line">
          <span className="guide-hero-cost-bar guide-hero-cost-bar--a" style={{ width: leftW }} />
          <span className="guide-hero-cost-amt">{left}</span>
        </div>
        <div className="guide-hero-cost-bar-line">
          <span className="guide-hero-cost-bar guide-hero-cost-bar--b" style={{ width: rightW }} />
          <span className="guide-hero-cost-amt guide-hero-cost-amt--buy">{right}</span>
        </div>
      </div>
    </div>
  );
}

function StepConsole({
  title,
  steps,
  reduceMotion,
  competitor,
  competitorMark,
  competitorLogo,
  showPair,
  industry,
  showIndiaHeader,
  resultLabel,
  resultReady,
  resultPending,
}: {
  title: string;
  steps: readonly { id: string; label: string }[];
  reduceMotion: boolean;
  competitor: string;
  competitorMark: string;
  competitorLogo?: string;
  showPair: boolean;
  industry?: { sku: string; pack: string; money: string };
  showIndiaHeader: boolean;
  resultLabel: string;
  resultReady: string;
  resultPending: string;
}) {
  const [active, setActive] = useState(0);
  const [running, setRunning] = useState(true);

  useEffect(() => {
    if (reduceMotion || !running) return;
    const id = window.setInterval(() => {
      setActive((prev) => (prev + 1) % steps.length);
    }, 1800);
    return () => window.clearInterval(id);
  }, [reduceMotion, running, steps.length]);

  const doneCount = active === steps.length - 1 ? steps.length : active;
  const progress = Math.round((doneCount / steps.length) * 100);
  const ready = active === steps.length - 1;

  return (
    <div className="guide-hero-demo relative flex min-h-0 w-full flex-col items-center justify-center self-stretch">
      <div className="aiq-console w-full" aria-label={title}>
        <div className="aiq-head">
          <span className="aiq-head-dot" aria-hidden="true" />
          <span className="aiq-head-title">{title}</span>
          <span className="aiq-head-live">● Live</span>
        </div>
        <div className="aiq-body guide-hero-demo-body">
          {showPair ? (
            <div className="guide-hero-connect" aria-hidden="true">
              <div className="guide-hero-connect-node">
                {competitorLogo ? (
                  <span className="guide-hero-connect-mark guide-hero-connect-mark--logo">
                    <Image src={competitorLogo} alt={competitor} width={28} height={28} className="h-7 w-7 rounded-md object-contain" />
                  </span>
                ) : (
                  <span className="guide-hero-connect-mark">{competitorMark}</span>
                )}
                <span className="guide-hero-connect-name">{competitor}</span>
              </div>
              <div className="guide-hero-connect-rail">
                <span className="guide-hero-connect-rail-track" />
                <span className="guide-hero-connect-pulse" />
              </div>
              <div className="guide-hero-connect-node">
                <span className="guide-hero-connect-mark guide-hero-connect-mark--buyience">
                  <Image src={buyienceIcon} alt="Buyience" width={28} height={28} className="h-7 w-7 object-contain" />
                </span>
                <span className="guide-hero-connect-name">Buyience</span>
              </div>
            </div>
          ) : null}

          {industry ? (
            <div className="guide-hero-industry" aria-hidden="true">
              <div className="guide-hero-industry-chip">
                <span className="guide-hero-industry-code">SKU</span>
                <span>{industry.sku}</span>
              </div>
              <div className="guide-hero-industry-chip">
                <span className="guide-hero-industry-code">PKG</span>
                <span>{industry.pack}</span>
              </div>
              <div className="guide-hero-industry-chip is-accent">
                <span className="guide-hero-industry-code">₹</span>
                <span>{industry.money}</span>
              </div>
            </div>
          ) : null}

          {showIndiaHeader ? (
            <div className="guide-hero-connect guide-hero-connect--india" aria-hidden="true">
              <div className="guide-hero-connect-node">
                <span className="guide-hero-connect-mark">₹</span>
                <span className="guide-hero-connect-name">INR rates</span>
              </div>
              <div className="guide-hero-connect-rail">
                <span className="guide-hero-connect-rail-track" />
                <span className="guide-hero-connect-pulse" />
              </div>
              <div className="guide-hero-connect-node">
                <span className="guide-hero-connect-mark guide-hero-connect-mark--nova">N</span>
                <span className="guide-hero-connect-name">Dealer portal</span>
              </div>
            </div>
          ) : null}

          <div className="guide-hero-demo-progress" aria-hidden="true">
            <div className="guide-hero-demo-progress-bar" style={{ width: `${progress}%` }} />
          </div>

          <div className="guide-hero-demo-status">
            <span className={`guide-hero-demo-pill${ready ? " is-live" : ""}`}>
              {ready ? "Ready to trial" : "Walking the checks…"}
              <span className="guide-hero-demo-pct">{progress}%</span>
            </span>
            <button
              type="button"
              className="guide-hero-demo-toggle"
              onClick={() => {
                setRunning((v) => !v);
                if (!running) setActive(0);
              }}
            >
              {running ? "Pause" : "Replay"}
            </button>
          </div>

          <ol className="guide-hero-demo-steps">
            {steps.map((step, i) => {
              const done = i < active || (active === steps.length - 1 && i === active);
              const current = i === active && active !== steps.length - 1;
              return (
                <li
                  key={step.id}
                  className={`guide-hero-demo-step${done ? " is-done" : ""}${current ? " is-current" : ""}`}
                >
                  <button
                    type="button"
                    onClick={() => {
                      setRunning(false);
                      setActive(i);
                    }}
                  >
                    <span className="guide-hero-demo-index" aria-hidden="true">
                      {done ? "✓" : String(i + 1).padStart(2, "0")}
                    </span>
                    <span className="guide-hero-demo-label">{step.label}</span>
                  </button>
                </li>
              );
            })}
          </ol>

          <div className="guide-hero-demo-result">
            <span className="guide-hero-demo-result-label">{resultLabel}</span>
            <span className="guide-hero-demo-result-value">{ready ? resultReady : resultPending}</span>
          </div>
        </div>
      </div>
    </div>
  );
}
