import type { Metadata } from "next";
import { contentMetadata, renderContentPage } from "@/lib/content-pages/route";

export const metadata: Metadata = contentMetadata("solutions", "fasteners-and-mro");

export default async function FastenersAndMroPage() {
  return renderContentPage("solutions", "fasteners-and-mro");
}
