"use client";

import React from "react";
import { motion } from "framer-motion";
import Button from "@/components/Button";
import EyebrowPill from "@/components/EyebrowPill";

export default function SolutionsPricing({ purple = false }: { purple?: boolean }) {
  return (
    <section
      id="pricing"
      className={purple ? "bg-(--surface)" : undefined}
      style={purple ? { background: "var(--surface)" } : undefined}
    >
      <div className="container">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-100px" }}
          transition={{ duration: 0.5 }}
          className="mx-auto max-w-[44rem] rounded-[18px] border border-(--border) bg-white p-8 text-center sm:p-10"
        >
          <EyebrowPill>PRICING</EyebrowPill>
          <h2 className="mt-4 !text-[1.75rem]">
            Founding pricing for the <span className="grad-text">first 100 customers.</span>
          </h2>
          <p className="lede mx-auto mt-3 max-w-[36rem]">
            Grow at ₹5,999 / $99 per month, Pro at ₹9,999 / $179 per month. Monthly, no lock-in, no
            setup fee, and no per-order transaction fee at any volume.
          </p>
          <div className="cta-row mt-7 !justify-center">
            <Button variant="primary" size="lg" href="/pricing">
              See full pricing
            </Button>
            <Button variant="ghost" size="lg" href="/request-a-demo">
              Request a demo
            </Button>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
