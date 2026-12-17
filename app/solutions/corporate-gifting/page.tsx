import type { Metadata } from "next";
import { contentMetadata, renderContentPage } from "@/lib/content-pages/route";

export const metadata: Metadata = contentMetadata("solutions", "corporate-gifting");

export default async function SolutionsCorporateGiftingPage() {
  return renderContentPage("solutions", "corporate-gifting");
}
