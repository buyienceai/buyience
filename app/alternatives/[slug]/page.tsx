import type { Metadata } from "next";
import { contentMetadata, contentStaticParams, renderContentPage } from "@/lib/content-pages/route";

type PageProps = { params: Promise<{ slug: string }> };

export const dynamicParams = false;

export function generateStaticParams() {
  return contentStaticParams("alternatives");
}

export async function generateMetadata({ params }: PageProps): Promise<Metadata> {
  const { slug } = await params;
  return contentMetadata("alternatives", slug);
}

export default async function AlternativePage({ params }: PageProps) {
  const { slug } = await params;
  return renderContentPage("alternatives", slug);
}
