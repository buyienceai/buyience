import type { Metadata } from "next";
import { contentMetadata, renderContentPage } from "@/lib/content-pages/route";

export const metadata: Metadata = contentMetadata("solutions", "electrical-and-plumbing");

export default async function GuidePage() {
  return renderContentPage("solutions", "electrical-and-plumbing");
}
