import type { Metadata } from "next";
import { contentMetadata, renderContentPage } from "@/lib/content-pages/route";

export const metadata: Metadata = contentMetadata("solutions", "manufacturers");

export default async function ManufacturersPage() {
  return renderContentPage("solutions", "manufacturers");
}
