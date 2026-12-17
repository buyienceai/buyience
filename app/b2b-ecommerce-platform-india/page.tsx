import type { Metadata } from "next";
import { contentMetadata, renderContentPage } from "@/lib/content-pages/route";

export const metadata: Metadata = contentMetadata("guides", "b2b-ecommerce-platform-india");

export default async function GuidePage() {
  return renderContentPage("guides", "b2b-ecommerce-platform-india");
}
