"use client";

import React, { useEffect, useState } from "react";
import Image from "next/image";
import { useReducedMotion } from "framer-motion";
import { integrationsData } from "../data/integrations";

const HUB_LOGOS = [
  "shopify",
  "woocommerce",
  "stripe",
  "razorpay",
  "paypal",
  "klaviyo",
  "shiprocket",
  "ga4",
] as const;

const CATEGORY_LABEL: Record<string, string> = {
  payments: "Payments",
  commerce: "Commerce",
  marketing: "Marketing",
  shipping: "Shipping",
  analytics: "Analytics",
  infrastructure: "Infrastructure",
};

export default function IntegrationsHubDemo() {
  const reduceMotion = useReducedMotion() === true;
  const nodes = HUB_LOGOS.map((id) => integrationsData.find((i) => i.id === id)).filter(
    (item): item is NonNullable<typeof item> => Boolean(item?.logo),
  );

  const [active, setActive] = useState(0);
  const [running, setRunning] = useState(true);

  useEffect(() => {
    if (reduceMotion || !running || nodes.length === 0) return;
    const id = window.setInterval(() => {
      setActive((prev) => (prev + 1) % nodes.length);
    }, 1600);
    return () => window.clearInterval(id);
  }, [reduceMotion, running, nodes.length]);

  const current = nodes[active] ?? nodes[0];
  const progress = nodes.length ? Math.round(((active + 1) / nodes.length) * 100) : 0;

  return (
    <div className="integrations-hub-demo relative flex min-h-0 w-full flex-col items-center justify-center self-stretch">
      <div className="aiq-console integrations-hub-console w-full" aria-label="Live integrations map">
        <div className="aiq-head">
          <span className="aiq-head-dot" aria-hidden="true" />
          <span className="aiq-head-title">Live stack map</span>
          <span className="aiq-head-live">● Live</span>
        </div>

        <div className="aiq-body integrations-hub-body">
          <div className="integrations-hub-orbit" aria-hidden="true">
            <div className="integrations-hub-ring" />
            <div className="integrations-hub-ring integrations-hub-ring--inner" />
            <div className="integrations-hub-core">
              <span className="integrations-hub-core-mark">N</span>
              <span className="integrations-hub-core-name">Nova Core</span>
            </div>

            {nodes.map((item, i) => {
              const angle = (360 / nodes.length) * i - 90;
              const isActive = i === active;
              return (
                <button
                  key={item.id}
                  type="button"
                  className={`integrations-hub-node${isActive ? " is-active" : ""}`}
                  style={{ "--hub-angle": `${angle}deg` } as React.CSSProperties}
                  onClick={() => {
                    setRunning(false);
                    setActive(i);
                  }}
                  aria-label={item.name}
                  title={item.name}
                >
                  <span className="integrations-hub-node-mark">
                    {item.logo ? (
                      <Image
                        src={item.logo}
                        alt=""
                        width={56}
                        height={24}
                        className="integrations-hub-node-logo"
                      />
                    ) : (
                      item.tileText
                    )}
                  </span>
                </button>
              );
            })}

            {current ? (
              <span
                className="integrations-hub-beam"
                style={{ "--hub-angle": `${(360 / nodes.length) * active - 90}deg` } as React.CSSProperties}
              />
            ) : null}
          </div>

          <div className="integrations-hub-progress" aria-hidden="true">
            <div className="integrations-hub-progress-bar" style={{ width: `${progress}%` }} />
          </div>

          <div className="integrations-hub-status">
            <div className="integrations-hub-status-copy">
              <span className="integrations-hub-status-pill">
                {CATEGORY_LABEL[current?.category ?? ""] ?? "Stack"}
              </span>
              <span className="integrations-hub-status-name">
                {current ? `${current.name} connected` : "Browsing stack"}
              </span>
            </div>
            <button
              type="button"
              className="integrations-hub-toggle"
              onClick={() => {
                setRunning((v) => !v);
                if (!running) setActive(0);
              }}
            >
              {running ? "Pause" : "Replay"}
            </button>
          </div>

          <div className="integrations-hub-result">
            <span className="integrations-hub-result-label">Hub check</span>
            <span className="integrations-hub-result-value">
              {current
                ? `${CATEGORY_LABEL[current.category] ?? "Integration"} · open the detail page to wire it up`
                : "Pick a live integration below"}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
}
