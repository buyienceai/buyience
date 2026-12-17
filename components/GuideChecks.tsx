"use client";

import { ClipboardCheck, SearchCheck, ListChecks, CircleCheck } from "lucide-react";
import SplitCopyCards, { type SplitCopyCardsProps } from "./SplitCopyCards";

const icons = [ClipboardCheck, SearchCheck, ListChecks, CircleCheck];

// Keep Lucide component references on the client side of the RSC boundary.
export default function GuideChecks({ cards, ...props }: Omit<SplitCopyCardsProps, "cards"> & {
  cards: { title: string; description: string }[];
}) {
  return <SplitCopyCards {...props} cards={cards.map((card, i) => ({ ...card, icon: icons[i % icons.length] }))} />;
}
