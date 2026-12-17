import type { Metadata } from "next";
import { contentMetadata, renderContentPage } from "@/lib/content-pages/route";

export const metadata: Metadata = contentMetadata("pricing", "b2b-ecommerce-platform-cost-comparison");

export default async function GuidePage() {
  return renderContentPage("pricing", "b2b-ecommerce-platform-cost-comparison");
}
