import type { Metadata } from "next";
import { contentMetadata, renderContentPage } from "@/lib/content-pages/route";

export const metadata: Metadata = contentMetadata("solutions", "chemicals-and-lubricants");

export default async function GuidePage() {
  return renderContentPage("solutions", "chemicals-and-lubricants");
}
