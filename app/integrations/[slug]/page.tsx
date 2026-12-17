import type { Metadata } from "next";
import { contentMetadata, contentStaticParams, renderContentPage } from "@/lib/content-pages/route";

type PageProps = { params: Promise<{ slug: string }> };

export const dynamicParams = false;

export function generateStaticParams() {
  return contentStaticParams("integrations");
}

export async function generateMetadata({ params }: PageProps): Promise<Metadata> {
  const { slug } = await params;
  return contentMetadata("integrations", slug);
}

export default async function IntegrationDetailPage({ params }: PageProps) {
  const { slug } = await params;
  return renderContentPage("integrations", slug);
}
