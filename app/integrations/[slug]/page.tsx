import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { contentMetadata, contentStaticParams } from "@/lib/content-pages/route";
import { getContentMdxSource } from "@/lib/content-pages/mdx";
import { getContentPage } from "@/lib/content-pages/registry";
import IntegrationDetailShell from "../components/IntegrationDetailShell";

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
  const page = getContentPage("integrations", slug);
  if (!page) notFound();
  const source = await getContentMdxSource("integrations", slug);
  if (!source) notFound();
  return <IntegrationDetailShell page={page} source={source} />;
}
