import type { BlogPost } from "../data/posts";
import type { BlogGuide } from "../data/guides";
import type { BlogFaqItem } from "../components/BlogFaq";

/** Markdown → plain text for structured data. */
function plain(md: string): string {
  return md
    .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
    .replace(/\*\*([^*]+)\*\*/g, "$1")
    .replace(/<[^>]+>/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

const AUTHOR_BIO =
  "Writing on B2B commerce, AI quoting, and the systems that make wholesale sales actually move.";

function slugify(s: string) {
  return s
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");
}

/** Full @graph for a guide post: org, site, blog, page, breadcrumb, author, article, images, HowTo, FAQ, glossary. */
export function buildGuideJsonLd(
  post: BlogPost,
  guide: BlogGuide,
  faq: BlogFaqItem[],
  siteUrl: string,
  /** Set for guide pages outside the blog, e.g. /compare. */
  section?: { path: string; name: string },
) {
  const site = siteUrl.replace(/\/$/, "");
  const url = `${site}${section?.path ?? "/blog"}/${post.slug}`;
  const hubId = section ? `${site}${section.path}#webpage` : `${site}/blog#blog`;
  const abs = (p: string) => (/^https?:\/\//.test(p) ? p : `${site}${p}`);
  const org = `${site}/#organization`;
  const isTeam = post.authorName === "Buyience team";
  const authorId = isTeam ? org : `${site}/#author-${slugify(post.authorName)}`;
  const imgId = (i: number) => `${url}#img-${i + 1}`;
  const termId = (id: string) => `${url}#term-${id}`;
  const productId = `${site}/#${slugify(guide.product?.name ?? "product")}`;
  const title = guide.seoTitle.replace(/\s*\|\s*Buyience$/, "");

  const graph: Record<string, unknown>[] = [
    {
      "@type": "Organization",
      "@id": org,
      name: "Buyience",
      legalName: "Buyience Ltd",
      url: `${site}/`,
      identifier: {
        "@type": "PropertyValue",
        propertyID: "UK Companies House number",
        value: "14871419",
      },
      address: { "@type": "PostalAddress", addressCountry: "GB" },
      description:
        "Buyience builds Nova Core, an AI-native B2B commerce and quoting platform for distributors and manufacturers.",
    },
    {
      "@type": "WebSite",
      "@id": `${site}/#website`,
      url: `${site}/`,
      name: "Buyience",
      publisher: { "@id": org },
      inLanguage: "en",
    },
    section
      ? { "@type": "CollectionPage", "@id": hubId, url: `${site}${section.path}`, name: section.name, publisher: { "@id": org } }
      : {
          "@type": "Blog",
          "@id": hubId,
          url: `${site}/blog`,
          name: "B2B Commerce Insights from Buyience",
          publisher: { "@id": org },
        },
    {
      "@type": "WebPage",
      "@id": `${url}#webpage`,
      url,
      name: title,
      description: guide.metaDescription,
      isPartOf: { "@id": `${site}/#website` },
      primaryImageOfPage: { "@id": imgId(0) },
      breadcrumb: { "@id": `${url}#breadcrumb` },
      inLanguage: "en",
      datePublished: post.publishedAt,
      dateModified: guide.updatedAt,
      speakable: { "@type": "SpeakableSpecification", cssSelector: [".answer", "#key-takeaways"] },
    },
    {
      "@type": "BreadcrumbList",
      "@id": `${url}#breadcrumb`,
      itemListElement: [
        { "@type": "ListItem", position: 1, name: "Home", item: `${site}/` },
        ...(section
          ? [
              { "@type": "ListItem", position: 2, name: section.name, item: `${site}${section.path}` },
              { "@type": "ListItem", position: 3, name: post.title, item: url },
            ]
          : [
              { "@type": "ListItem", position: 2, name: "Blog", item: `${site}/blog` },
              { "@type": "ListItem", position: 3, name: guide.articleSection },
              { "@type": "ListItem", position: 4, name: post.title, item: url },
            ]),
      ],
    },
    ...(isTeam
      ? []
      : [
          {
            "@type": "Person",
            "@id": authorId,
            name: post.authorName,
            worksFor: { "@id": org },
            description: AUTHOR_BIO,
            knowsAbout: ["B2B pricing", "AI quoting", "wholesale distribution"],
          },
        ]),
    {
      "@type": section ? "Article" : "BlogPosting",
      "@id": `${url}#article`,
      headline: post.title,
      alternativeHeadline: title,
      description: guide.metaDescription,
      url,
      mainEntityOfPage: { "@id": `${url}#webpage` },
      isPartOf: { "@id": hubId },
      author: { "@id": authorId },
      publisher: { "@id": org },
      datePublished: post.publishedAt,
      dateModified: guide.updatedAt,
      inLanguage: "en",
      articleSection: guide.articleSection,
      wordCount: guide.wordCount,
      timeRequired: guide.timeRequired,
      keywords: guide.keywords,
      audience: { "@type": "BusinessAudience", audienceType: guide.audience },
      image: guide.images.map((_, i) => ({ "@id": imgId(i) })),
      ...(guide.glossary?.about
        ? { about: guide.glossary.about.map((id) => ({ "@id": termId(id) })) }
        : {}),
      mentions: [
        ...(guide.glossary?.mentions ?? []).map((id) => ({ "@id": termId(id) })),
        ...(guide.product ? [{ "@id": productId }] : []),
      ],
      hasPart: [
        ...(guide.howTo ? [{ "@id": `${url}#howto` }] : []),
        ...(faq.length ? [{ "@id": `${url}#faq` }] : []),
      ],
      isAccessibleForFree: true,
    },
    ...guide.images.map((img, i) => ({
      "@type": "ImageObject",
      "@id": imgId(i),
      url: abs(img.src),
      contentUrl: abs(img.src),
      width: img.width ?? 1600,
      height: img.height ?? 900,
      name: img.name,
      caption: img.caption ?? img.alt,
      description: img.alt,
      encodingFormat: img.src.endsWith(".webp") ? "image/webp" : "image/png",
      creator: { "@id": org },
      copyrightHolder: { "@id": org },
    })),
  ];

  if (guide.howTo) {
    const h = guide.howTo;
    graph.push({
      "@type": "HowTo",
      "@id": `${url}#howto`,
      name: h.name,
      description: h.description,
      image: { "@id": imgId(0) },
      ...(h.totalTime ? { totalTime: h.totalTime } : {}),
      ...(h.supply ? { supply: h.supply.map((name) => ({ "@type": "HowToSupply", name })) } : {}),
      ...(h.tool ? { tool: h.tool.map((name) => ({ "@type": "HowToTool", name })) } : {}),
      step: h.steps.map((s, i) => ({
        "@type": "HowToStep",
        position: i + 1,
        name: s.name,
        text: s.text,
        url: `${url}#${s.id}`,
        ...(s.image !== undefined ? { image: { "@id": imgId(s.image) } } : {}),
      })),
    });
  }

  if (faq.length) {
    graph.push({
      "@type": "FAQPage",
      "@id": `${url}#faq`,
      isPartOf: { "@id": `${url}#webpage` },
      mainEntity: faq.map((f) => ({
        "@type": "Question",
        name: plain(f.q),
        acceptedAnswer: { "@type": "Answer", text: plain(f.a) },
      })),
    });
  }

  if (guide.glossary) {
    graph.push({
      "@type": "DefinedTermSet",
      "@id": `${url}#glossary`,
      name: guide.glossary.name,
      hasDefinedTerm: guide.glossary.terms.map((t) => ({
        "@type": "DefinedTerm",
        "@id": termId(t.id),
        name: t.name,
        description: t.description,
        inDefinedTermSet: { "@id": `${url}#glossary` },
      })),
    });
  }

  if (guide.product) {
    graph.push({
      "@type": "SoftwareApplication",
      "@id": productId,
      name: guide.product.name,
      applicationCategory: "BusinessApplication",
      operatingSystem: "Web",
      publisher: { "@id": org },
      url: abs(guide.product.url),
      description: guide.product.description,
    });
  }

  return { "@context": "https://schema.org", "@graph": graph };
}
