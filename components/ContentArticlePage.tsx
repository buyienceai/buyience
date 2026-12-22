import React from "react";
import Link from "next/link";
import Image from "next/image";
import MarketingLayout from "@/components/MarketingLayout";
import GuideSections from "./GuideSections";
import BlogArticleContent from "@/app/blog/components/BlogArticleContent";
import { parseBlogFaq } from "@/app/blog/lib/parseBlogFaq";
import { formatPublishedDate } from "@/app/blog/lib/posts";
import { getSiteUrl, isSeoIndexingEnabled } from "@/lib/seo";
import { SECTION_META, contentPagePath, type ContentPage } from "@/lib/content-pages/registry";

type Crumb = { name: string; path: string };

type Props = {
  /** Page data. `section`/`slug` drive the URL and breadcrumb. */
  page: Pick<
    ContentPage,
    "section" | "slug" | "h1" | "dek" | "label" | "authorName" | "publishedAt" | "updatedAt" | "shortName" | "description" | "cover"
  >;
  /** Override the computed URL path (hub pages). */
  path?: string;
  /** Override the computed breadcrumb trail (after Home). */
  crumbs?: Crumb[];
  /** Back link above the H1. */
  back?: { label: string; href: string } | null;
  source: string | null;
  /** Rendered between the header and the MDX body (hub cards). */
  beforeBody?: React.ReactNode;
  /** Rendered after the MDX body and FAQ (related links). */
  afterBody?: React.ReactNode;
};

/** Strip markdown links/emphasis so FAQ answers read cleanly in JSON-LD. */
function plainText(markdown: string): string {
  return markdown
    .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
    .replace(/\*\*([^*]+)\*\*/g, "$1")
    .replace(/\*([^*]+)\*/g, "$1")
    .replace(/\{\/\*[\s\S]*?\*\/\}/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

/**
 * Article-style page for commercial content outside /blog (comparisons,
 * alternatives, industry pages). Reuses the blog article styles and FAQ
 * accordion, and adds breadcrumb, WebPage and FAQPage JSON-LD plus visible
 * published / updated dates.
 */
export default function ContentArticlePage({ page, path, crumbs, back, source, beforeBody, afterBody }: Props) {
  const guide = source?.startsWith("{/* guide */}");
  const meta = SECTION_META[page.section];
  const pagePath = path ?? contentPagePath(page);
  const trail: Crumb[] =
    crumbs ??
    [
      ...(meta.hubPath ? [{ name: meta.name, path: meta.hubPath }] : []),
      { name: page.shortName, path: pagePath },
    ];
  const backLink = back === undefined ? { label: meta.backLabel, href: meta.hubPath ?? "/compare" } : back;

  const faqItems = source ? parseBlogFaq(source).faqItems : [];

  const siteUrl = getSiteUrl();
  const jsonLd = isSeoIndexingEnabled()
    ? {
        "@context": "https://schema.org",
        "@graph": [
          {
            "@type": "BreadcrumbList",
            itemListElement: [{ name: "Home", path: "/" }, ...trail].map((c, i) => ({
              "@type": "ListItem",
              position: i + 1,
              name: c.name,
              item: c.path === "/" ? `${siteUrl}/` : `${siteUrl}${c.path}`,
            })),
          },
          {
            "@type": "WebPage",
            "@id": `${siteUrl}${pagePath}`,
            name: page.h1,
            description: page.description,
            datePublished: page.publishedAt,
            dateModified: page.updatedAt,
            ...(trail.length > 1
              ? { isPartOf: { "@type": "WebPage", "@id": `${siteUrl}${trail[trail.length - 2].path}` } }
              : {}),
          },
          ...(faqItems.length
            ? [
                {
                  "@type": "FAQPage",
                  mainEntity: faqItems.map((item) => ({
                    "@type": "Question",
                    name: item.q,
                    acceptedAnswer: { "@type": "Answer", text: plainText(item.a) },
                  })),
                },
              ]
            : []),
        ],
      }
    : null;

  const updatedDiffers = page.updatedAt !== page.publishedAt;

  return (
    <MarketingLayout
      mainClassName="blog-page blog-article-page"
      cta={{
        id: "trial",
        title: (
          <>
            See it on <span className="final-card-accent">your own catalog.</span>
          </>
        ),
        description: "Start a 14-day free trial, load your products and send your first quote. No credit card required.",
        primaryAction: { label: "Start free trial", href: "https://app.buyience.com/register", variant: "primary" },
        secondaryAction: { label: "Request a demo", href: "/request-a-demo", variant: "ghost" },
      }}
    >
      {jsonLd ? (
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      ) : null}
      <article className="blog-article">
        <div className="blog-article-inner">
          <header className="blog-article-header">
            <nav aria-label="Breadcrumb" className="mb-3 text-[13px] text-(--muted)">
              <ol className="m-0 flex list-none flex-wrap items-center gap-1.5 p-0">
                <li>
                  <Link href="/" className="text-(--muted) no-underline hover:text-(--violet-deep)">
                    Home
                  </Link>
                </li>
                {trail.map((c, i) => (
                  <li key={c.path} className="flex items-center gap-1.5">
                    <span aria-hidden="true">/</span>
                    {i === trail.length - 1 ? (
                      <span aria-current="page" className="text-(--ink)">
                        {c.name}
                      </span>
                    ) : (
                      <Link href={c.path} className="text-(--muted) no-underline hover:text-(--violet-deep)">
                        {c.name}
                      </Link>
                    )}
                  </li>
                ))}
              </ol>
            </nav>
            <div className="blog-article-top">
              {backLink ? (
                <Link href={backLink.href} className="blog-back">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true">
                    <path d="M15 18l-6-6 6-6" strokeLinecap="round" strokeLinejoin="round" />
                  </svg>
                  {backLink.label}
                </Link>
              ) : (
                <span />
              )}
              <span className="blog-article-cat">{page.label}</span>
            </div>
            <h1>{page.h1}</h1>
            <p className="blog-article-dek" style={{ width: "100%", maxWidth: "100%", display: "block" }}>
              {page.dek}
            </p>
            <p className="m-0 mt-4 text-[13.5px] text-(--muted)">
              By {page.authorName}
              <span className="mx-1.5" aria-hidden="true">·</span>
              Published <time dateTime={page.publishedAt}>{formatPublishedDate(page.publishedAt)}</time>
              {updatedDiffers ? (
                <>
                  <span className="mx-1.5" aria-hidden="true">·</span>
                  Updated <time dateTime={page.updatedAt}>{formatPublishedDate(page.updatedAt)}</time>
                </>
              ) : null}
            </p>
            {page.cover ? (
              <div className="blog-article-cover blog-article-cover--contain">
                <Image
                  src={page.cover.src}
                  alt={page.cover.alt}
                  width={page.cover.width}
                  height={page.cover.height}
                  className="blog-article-cover-img"
                  sizes="(max-width: 900px) 100vw, min(100vw, var(--w-max))"
                  priority
                />
              </div>
            ) : null}
          </header>
          {beforeBody}
          {source && !guide ? (
            <div className={page.cover ? undefined : "mt-8"}>
              <BlogArticleContent source={source} />
            </div>
          ) : null}
          {!guide && afterBody}
        </div>
      </article>
      {guide && source && <GuideSections source={source} />}
      {guide && afterBody && <div className="blog-article-inner">{afterBody}</div>}
    </MarketingLayout>
  );
}
