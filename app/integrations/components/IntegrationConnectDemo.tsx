"use client";

import React, { useEffect, useState } from "react";
import Image from "next/image";
import { useReducedMotion } from "framer-motion";
import type { Integration } from "../data/integrations";

const STEPS = [
  { id: "auth", label: "Authorize merchant / API keys" },
  { id: "map", label: "Map fields to Nova Core" },
  { id: "test", label: "Run a staging handshake" },
  { id: "live", label: "Go live on wholesale checkout" },
] as const;

type Props = {
  item?: Integration;
  shortName: string;
};

export default function IntegrationConnectDemo({ item, shortName }: Props) {
  const reduceMotion = useReducedMotion() === true;
  const name = item?.name ?? shortName;
  const logo = item?.logo;
  const [active, setActive] = useState(0);
  const [running, setRunning] = useState(true);

  useEffect(() => {
    if (reduceMotion || !running) return;
    const id = window.setInterval(() => {
      setActive((prev) => (prev + 1) % STEPS.length);
    }, 1800);
    return () => window.clearInterval(id);
  }, [reduceMotion, running]);

  const doneCount = active === STEPS.length - 1 ? STEPS.length : active;
  const progress = Math.round((doneCount / STEPS.length) * 100);
  const statusLabel =
    active === STEPS.length - 1 ? "Connected" : active === 0 ? "Connecting…" : "Syncing…";

  return (
    <div className="integration-connect-demo relative flex min-h-0 w-full flex-col items-center justify-center self-stretch">
      <div className="aiq-console integration-connect-console w-full" aria-label={`${name} connection demo`}>
        <div className="aiq-head">
          <span className="aiq-head-dot" aria-hidden="true" />
          <span className="aiq-head-title">Integration handshake</span>
          <span className="aiq-head-live">● Live</span>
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
            <span className={`integration-connect-status-pill${active === STEPS.length - 1 ? " is-live" : ""}`}>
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
            {STEPS.map((step, i) => {
              const done = i < active || (active === STEPS.length - 1 && i === active);
              const current = i === active && active !== STEPS.length - 1;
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
            <span className="integration-connect-result-label">Staging check</span>
            <span className="integration-connect-result-value">
              {active === STEPS.length - 1 ? "Ready for a live test order" : "Verify before going live"}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
}
