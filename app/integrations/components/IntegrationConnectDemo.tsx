"use client";

import React, { useEffect, useState } from "react";
import Image from "next/image";
import { useReducedMotion } from "framer-motion";
import type { Integration } from "../data/integrations";

type Flow = {
  steps: { id: string; label: string }[];
  resultLabel: string;
  resultReady: string;
  resultPending: string;
};

const flow = (
  labels: [string, string, string, string],
  resultLabel: string,
  resultReady: string,
  resultPending: string,
): Flow => ({
  steps: labels.map((label, i) => ({ id: `step-${i + 1}`, label })),
  resultLabel,
  resultReady,
  resultPending,
});

/** Setup steps by integration category, so a tag or list tool never shows checkout copy. */
const FLOWS: Record<Integration["category"], Flow> = {
  payments: flow(
    ["Enter merchant credentials", "Run a test payment", "Match it in the gateway", "Switch to production"],
    "Payment check",
    "Ready to take buyer payments",
    "Match one test payment first",
  ),
  commerce: flow(
    ["Connect the store", "Import or publish products", "Check one SKU end to end", "Open it to buyers"],
    "Catalogue check",
    "Ready for the first buyer",
    "Check one SKU before opening",
  ),
  shipping: flow(
    ["Connect the shipping account", "Sync pickup locations", "Match them to your warehouses", "Book one test shipment"],
    "Pickup check",
    "Ready for the first dispatch",
    "Confirm the pickup address first",
  ),
  marketing: flow(
    ["Connect the account", "Send one test signup or action", "Check it arrived", "Turn it on for the team"],
    "Signal check",
    "Ready for live campaigns",
    "Check one test signal first",
  ),
  analytics: flow(
    ["Add the ID", "Open one product page", "Check the visit was recorded", "Turn it on for the storefront"],
    "Tracking check",
    "Ready to measure live visits",
    "Check one test visit first",
  ),
  infrastructure: flow(
    ["Add the site and keys", "Send one test request", "Check the response", "Turn it on for the storefront"],
    "Setup check",
    "Ready for the live storefront",
    "Check one test request first",
  ),
};

type Props = {
  item?: Integration;
  shortName: string;
};

export default function IntegrationConnectDemo({ item, shortName }: Props) {
  const reduceMotion = useReducedMotion() === true;
  const name = item?.name ?? shortName;
  const logo = item?.logo;
  const { steps, resultLabel, resultReady, resultPending } = FLOWS[item?.category ?? "commerce"];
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
  const statusLabel =
    active === steps.length - 1 ? "Connected" : active === 0 ? "Connecting…" : "Syncing…";

  return (
    <div className="integration-connect-demo relative flex min-h-0 w-full flex-col items-center justify-center self-stretch">
      <div className="aiq-console integration-connect-console w-full" aria-label={`${name} connection demo`}>
        <div className="aiq-head">
          <span className="aiq-head-dot" aria-hidden="true" />
          <span className="aiq-head-title">Setup walkthrough</span>
          <span className="aiq-head-live">Example</span>
        </div>

        <div className="aiq-body integration-connect-body">
          <div className="integration-connect-pair" aria-hidden="true">
            <div className="integration-connect-node">
              <span className="integration-connect-mark integration-connect-mark--nova">N</span>
              <span className="integration-connect-name">Nova Core</span>
            </div>
            <div className="integration-connect-rail" aria-hidden="true">
              <span className="integration-connect-rail-track" />
              <span className="integration-connect-pulse" />
            </div>
            <div className="integration-connect-node">
              <span className={`integration-connect-mark${logo ? " has-logo" : ""}`}>
                {logo ? (
                  <Image src={logo} alt="" width={72} height={28} className="integration-connect-logo" />
                ) : (
                  item?.tileText ?? shortName.slice(0, 2)
                )}
              </span>
              <span className="integration-connect-name">{name}</span>
            </div>
          </div>

          <div className="integration-connect-progress" aria-hidden="true">
            <div className="integration-connect-progress-bar" style={{ width: `${progress}%` }} />
          </div>

          <div className="integration-connect-status">
            <span className={`integration-connect-status-pill${active === steps.length - 1 ? " is-live" : ""}`}>
              {statusLabel}
              <span className="integration-connect-status-pct">{progress}%</span>
            </span>
            <button
              type="button"
              className="integration-connect-toggle"
              onClick={() => {
                setRunning((v) => !v);
                if (!running) setActive(0);
              }}
            >
              {running ? "Pause" : "Replay"}
            </button>
          </div>

          <ol className="integration-connect-steps">
            {steps.map((step, i) => {
              const done = i < active || (active === steps.length - 1 && i === active);
              const current = i === active && active !== steps.length - 1;
              return (
                <li
                  key={step.id}
                  className={`integration-connect-step${done ? " is-done" : ""}${current ? " is-current" : ""}`}
                >
                  <button
                    type="button"
                    onClick={() => {
                      setRunning(false);
                      setActive(i);
                    }}
                  >
                    <span className="integration-connect-step-index" aria-hidden="true">
                      {done ? "✓" : String(i + 1).padStart(2, "0")}
                    </span>
                    <span className="integration-connect-step-label">{step.label}</span>
                  </button>
                </li>
              );
            })}
          </ol>

          <div className="integration-connect-result">
            <span className="integration-connect-result-label">{resultLabel}</span>
            <span className="integration-connect-result-value">
              {active === steps.length - 1 ? resultReady : resultPending}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
}
