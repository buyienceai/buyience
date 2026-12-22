import type { Metadata } from "next";
import { notFound } from "next/navigation";
import MarketingLayout from "@/components/MarketingLayout";
import GuideArticle from "@/app/blog/components/guide/GuideArticle";
import type { BlogGuide } from "@/app/blog/data/guides";
import type { BlogPost } from "@/app/blog/data/posts";
import { buildGuideJsonLd } from "@/app/blog/lib/guideJsonLd";
import { parseBlogFaq } from "@/app/blog/lib/parseBlogFaq";
import { compareGuides } from "@/lib/content-pages/compareGuides";
import { getContentMdxSource } from "@/lib/content-pages/mdx";
import { getContentPage, getContentPages, type ContentPage } from "@/lib/content-pages/registry";
import { contentMetadata, contentStaticParams } from "@/lib/content-pages/route";
import { getSiteUrl, isSeoIndexingEnabled } from "@/lib/seo";

type PageProps = { params: Promise<{ slug: string }> };

export const dynamicParams = false;

const AUTHORS: Record<string, { initials: string; image?: string }> = {
  "Girish.K": { initials: "GK", image: "/blog/authors/girish1.png" },
};

export function generateStaticParams() {
  return contentStaticParams("compare");
}

export async function generateMetadata({ params }: PageProps): Promise<Metadata> {
  const { slug } = await params;
  return contentMetadata("compare", slug);
}

/** Words of visible copy, for the reading time and structured data. */
function countWords(source: string) {
  return source
    .replace(/\{\/\*[\s\S]*?\*\/\}/g, "")
    .replace(/<[^>]+>/g, " ")
    .split(/\s+/)
    .filter((w) => /\w/.test(w)).length;
}

const minutes = (words: number) => Math.max(1, Math.round(words / 220));

/** A comparison in the shape the blog guide template expects. */
async function toPost(page: ContentPage): Promise<BlogPost> {
  const source = (await getContentMdxSource("compare", page.slug)) ?? "";
  const author = AUTHORS[page.authorName];
  return {
    slug: page.slug,
    title: page.h1,
    description: page.description,
    excerpt: page.description,
    category: "b2b",
    categoryLabel: page.label,
    authorName: page.authorName,
    authorInitials: author?.initials ?? "B",
    authorImage: author?.image,
    publishedAt: page.publishedAt,
    readingTime: `${minutes(countWords(source))} min read`,
    coverImage: page.cover?.src ?? "",
    coverImageAlt: page.cover?.alt ?? "",
  };
}

/** Comparison pages use the same template as blog posts (components/guide). */
export default async function ComparePage({ params }: PageProps) {
  const { slug } = await params;
  const page = getContentPage("compare", slug);
  const extra = compareGuides[slug];
  const source = await getContentMdxSource("compare", slug);
  if (!page || !extra || !source) notFound();

  const words = countWords(source);
  const guide: BlogGuide = {
    ...extra,
    seoTitle: page.metaTitle,
    metaDescription: page.description,
    dek: page.dek,
    updatedAt: page.updatedAt,
    articleSection: "Comparisons",
    tags: extra.keywords,
    audience: "Wholesale and industrial distributors, manufacturers, sales and operations leaders",
    wordCount: words,
    timeRequired: `PT${minutes(words)}M`,
    product: {
      name: "Buyience Nova Core",
      url: "/nova-core",
      description: "B2B commerce and quoting platform for distributors and manufacturers.",
    },
  };

  const posts = await Promise.all(getContentPages("compare").map(toPost));
  const i = posts.findIndex((p) => p.slug === slug);
  const prev = posts[i - 1] ?? null;
  const next = posts[i + 1] ?? null;
  const related = posts.filter((p) => ![slug, prev?.slug, next?.slug].includes(p.slug)).slice(0, 3);

  const { body, faqItems } = parseBlogFaq(source);
  const jsonLd = isSeoIndexingEnabled()
    ? buildGuideJsonLd(posts[i], guide, faqItems, getSiteUrl(), { path: "/compare", name: "Compare" })
    : null;

  return (
    <MarketingLayout mainClassName="blog-guide-page" cta={false}>
      {jsonLd ? (
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, "\\u003c") }}
        />
      ) : null}
      <GuideArticle
        post={posts[i]}
        guide={guide}
        body={body}
        faqItems={faqItems}
        prev={prev}
        next={next}
        related={related}
        section={{
          basePath: "/compare",
          backLabel: "All comparisons",
          prevLabel: "Previous comparison",
          nextLabel: "Next comparison",
          relatedTitle: "More comparisons",
        }}
      />
    </MarketingLayout>
  );
}
