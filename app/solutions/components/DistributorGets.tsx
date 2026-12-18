"use client";

import React from "react";
import { motion } from "framer-motion";
import {
  ArrowRight,
  Calculator,
  Handshake,
  Package,
  ShieldCheck,
  Store,
  type LucideIcon,
} from "lucide-react";
import EyebrowPill from "@/components/EyebrowPill";

type Capability = {
  title: string;
  body: string;
  href: string;
  linkLabel: string;
  icon: LucideIcon;
};

const CAPABILITIES: Capability[] = [
  {
    title: "Quotes that price themselves",
    body: "Draft a quote from a buyer’s history and your own price tiers rather than from a blank spreadsheet row. Contract prices you have already agreed apply automatically.",
    href: "/ai-quote-engine",
    linkLabel: "AI Quote Engine",
    icon: Calculator,
  },
  {
    title: "A margin floor that actually holds",
    body: "Set the floor; the platform enforces it at the line level before the quote leaves. A rep who needs to go below it routes the exception for approval instead of quietly discounting. Every price change is recorded, on every plan — not reserved for a higher tier.",
    href: "/pricing-and-margin-control",
    linkLabel: "Pricing & margin control",
    icon: ShieldCheck,
  },
  {
    title: "Negotiation in one place",
    body: "When a buyer counters, the rep sees a suggested price, the margin that counter produces, and options for responding. An owner or senior can be brought into the room to approve a discount without the thread moving to email.",
    href: "/digital-sales-room",
    linkLabel: "Digital Sales Room",
    icon: Handshake,
  },
  {
    title: "Stock you can quote against",
    body: "Sellable stock across every warehouse, computed once and shown everywhere. Purchase orders link to incoming stock, and stock is reserved when an order is placed.",
    href: "/inventory-management",
    linkLabel: "Inventory management",
    icon: Package,
  },
  {
    title: "Buyers who serve themselves",
    body: "A portal with each buyer’s own prices and order history, so the twelfth reorder does not need a phone call. Buyer accounts are unlimited on every plan.",
    href: "/b2b-storefront",
    linkLabel: "B2B storefront",
    icon: Store,
  },
];

export default function DistributorGets({ purple = false }: { purple?: boolean }) {
  return (
    <section
      id="capabilities"
      className={purple ? "bg-(--surface)" : undefined}
      style={purple ? { background: "var(--surface)" } : undefined}
    >
      <div className="container">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-100px" }}
          transition={{ duration: 0.5 }}
          className="center-head"
        >
          <EyebrowPill>WHAT EVERY DISTRIBUTOR GETS</EyebrowPill>
          <h2>
            The work before the <span className="grad-text">invoice.</span>
          </h2>
          <p className="lede">
            Quoting, margin control, negotiation, stock and reorders — with your accounting software
            keeping the financials.
          </p>
        </motion.div>

        <div className="mt-12 grid grid-cols-1 gap-4 min-[861px]:grid-cols-2">
          {CAPABILITIES.map((item, index) => {
            const Icon = item.icon;
            return (
              <motion.article
                key={item.href}
                initial={{ opacity: 0, y: 18 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true, margin: "-40px" }}
                transition={{ delay: index * 0.05, duration: 0.42 }}
                className="flex h-full flex-col rounded-[14px] border border-(--border) bg-white p-7 text-left sm:p-8"
              >
                <span
                  className="mb-4 flex size-10 items-center justify-center rounded-[10px] bg-(--violet-tint) text-(--violet-deep)"
                  aria-hidden="true"
                >
                  <Icon size={20} strokeWidth={2} />
                </span>
                <h3 className="m-0 mb-2 text-[1.0625rem] leading-snug tracking-[-0.01em] text-(--ink)">
                  {item.title}
                </h3>
                <p className="m-0 flex-1 text-[14px] leading-relaxed text-(--muted)">{item.body}</p>
                <a
                  href={item.href}
                  className="mt-4 inline-flex items-center gap-1.5 text-[13.5px] font-semibold text-(--violet-deep) no-underline hover:underline"
                >
                  {item.linkLabel}
                  <ArrowRight size={14} strokeWidth={2.25} aria-hidden="true" />
                </a>
              </motion.article>
            );
          })}
        </div>

        <motion.p
          initial={{ opacity: 0, y: 12 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.4 }}
          className="mx-auto mt-8 max-w-[40rem] text-center text-[14.5px] leading-relaxed text-(--muted)"
        >
          Buyience is sales and operations software, not accounting software. Financial data flows
          to your accounting software.
        </motion.p>
      </div>
    </section>
  );
}
