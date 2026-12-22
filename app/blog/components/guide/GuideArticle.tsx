import Link from "next/link";
import Image from "next/image";
import { ArrowLeft, ArrowRight } from "lucide-react";
import { MDXRemote } from "next-mdx-remote/rsc";
import NoCardLine from "@/components/NoCardLine";
import type { BlogPost } from "../../data/posts";
import type { BlogGuide } from "../../data/guides";
import type { BlogFaqItem } from "../BlogFaq";
import { formatPublishedDate } from "../../lib/posts";
import { renderFaqAnswer } from "../../lib/renderFaqAnswer";
import { guideMdxComponents } from "./guideMdxComponents";
import { GuideMobileToc, GuideProgress, GuideToc } from "./GuideToc";
import { GuideZoom } from "./GuideZoom";
import "./guide.css";

type Props = {
  post: BlogPost;
  guide: BlogGuide;
  body: string;
  faqItems: BlogFaqItem[];
  prev: BlogPost | null;
  next: BlogPost | null;
  related: BlogPost[];
  /** Where the article lives. Defaults to the blog; /compare pages pass their own. */
  section?: GuideSection;
};

export type GuideSection = {
  basePath: string;
  backLabel: string;
  prevLabel: string;
  nextLabel: string;
  relatedTitle: string;
};

const BLOG_SECTION: GuideSection = {
  basePath: "/blog",
  backLabel: "All blogs",
  prevLabel: "Previous article",
  nextLabel: "Next article",
  relatedTitle: "Related articles",
};

const AUTHOR_BIO =
  "Writing on B2B commerce, AI quoting, and the systems that make wholesale sales actually move.";

function Avatar({ post, size }: { post: BlogPost; size: number }) {
  // Team bylines have no photo, so they show the Buyience logo.
  if (post.authorName === "Buyience team") {
    return (
      <span className="bg-av bg-av-logo" style={{ width: size, height: size }} aria-hidden="true">
        <Image src="/favicon.png" alt="" width={size} height={size} />
      </span>
    );
  }
  return (
    <span className="bg-av" style={{ width: size, height: size }} aria-hidden="true">
      {post.authorImage ? (
        <Image src={post.authorImage} alt="" width={size} height={size} />
      ) : (
        post.authorInitials
      )}
    </span>
  );
}

function CtaLink({ href, className, children }: { href: string; className: string; children: React.ReactNode }) {
  return /^https?:\/\//.test(href) ? (
    <a href={href} className={className}>
      {children}
    </a>
  ) : (
    <Link href={href} className={className}>
      {children}
    </Link>
  );
}

function SolidCta({ href, children }: { href: string; children: React.ReactNode }) {
  return (
    <CtaLink href={href} className="nav-cta nav-cta-solid">
      {children}
      <span className="nav-cta-arrow" aria-hidden="true">
        <ArrowRight className="h-3.5 w-3.5" />
      </span>
    </CtaLink>
  );
}

function PostCard({ post, dir, section }: { post: BlogPost; dir?: "prev" | "next"; section: GuideSection }) {
  const isNext = dir === "next";
  return (
    <Link href={`${section.basePath}/${post.slug}`} className={`bg-card${dir ? ` bg-card--pn bg-card--${dir}` : ""}`}>
      {dir ? (
        <span className="bg-pill">
          {!isNext ? (
            <span className="bg-back-arrow" aria-hidden="true">
              <ArrowLeft className="h-3.5 w-3.5" />
            </span>
          ) : null}
          {isNext ? section.nextLabel : section.prevLabel}
          {isNext ? (
            <span className="bg-back-arrow" aria-hidden="true">
              <ArrowRight className="h-3.5 w-3.5" />
            </span>
          ) : null}
        </span>
      ) : (
        <small>{post.categoryLabel}</small>
      )}
      <b>{post.title}</b>
      {dir ? (
        <p>
          {post.categoryLabel} · {post.readingTime}
        </p>
      ) : (
        <>
          <p className="bg-card-ex">{post.description}</p>
          <p className="bg-card-m">
            {post.authorName} · {formatPublishedDate(post.publishedAt)} · {post.readingTime}
          </p>
        </>
      )}
    </Link>
  );
}

/** Long-form guide layout: centred hero, sticky TOC, 720px reading column, wide figures. */
export default function GuideArticle({ post, guide, body, faqItems, prev, next, related, section = BLOG_SECTION }: Props) {
  const hero = guide.images[0];

  return (
    <div className="bg-guide">
      <GuideProgress items={guide.toc} />

      <section className="bg-hero">
        <div className="bg-hero-hd">
          <div className="bg-crumb">
            <Link href={section.basePath} className="bg-back">
              <span className="bg-back-arrow" aria-hidden="true">
                <ArrowLeft className="h-3.5 w-3.5" />
              </span>
              {section.backLabel}
            </Link>
            <span className="bg-tag">{post.categoryLabel}</span>
          </div>
          <h1>{post.title}</h1>
          <p className="bg-dek">{guide.dek}</p>
          <div className="bg-meta">
            <Avatar post={post} size={36} />
            <b>{post.authorName}</b>
            <span className="bg-meta-d">
              <time dateTime={post.publishedAt}>{formatPublishedDate(post.publishedAt)}</time>
              <span aria-hidden="true">·</span>
              <span>{post.readingTime}</span>
            </span>
          </div>
        </div>
        {hero ? (
          <figure className="bg-herofig">
            <GuideZoom src={hero.src} alt={hero.alt}>
            <Image
              src={hero.src}
              alt={hero.alt}
              width={hero.width ?? 1600}
              height={hero.height ?? 900}
              sizes="(max-width: 1128px) 100vw, 1080px"
              priority
            />
            </GuideZoom>
          </figure>
        ) : null}
      </section>

      <div className="bg-layout">
        <aside className="bg-toc">
          <GuideToc items={guide.toc} />
          <div className="bg-mini">
            <b>{guide.sideCta.title}</b>
            <p>
              <NoCardLine>{guide.sideCta.text}</NoCardLine>
            </p>
            <SolidCta href={guide.sideCta.href}>{guide.sideCta.label}</SolidCta>
          </div>
        </aside>

        <article className="bg-art">
          <GuideMobileToc items={guide.toc} />

          <MDXRemote source={body} components={guideMdxComponents(guide)} />

          <div className="bg-cta" id="cta">
            <h3>{guide.cta.title}</h3>
            <p>{guide.cta.text}</p>
            <div className="bg-cta-row">
              <SolidCta href={guide.cta.primary.href}>{guide.cta.primary.label}</SolidCta>
              {guide.cta.secondary ? (
                <CtaLink href={guide.cta.secondary.href} className="nav-cta nav-cta-outline">
                  {guide.cta.secondary.label}
                </CtaLink>
              ) : null}
            </div>
          </div>

          {faqItems.length ? (
            <section className="bg-faq" aria-labelledby="faq">
              <h2 id="faq">Questions, answered</h2>
              {faqItems.map((f) => (
                <details key={f.q}>
                  <summary>{f.q}</summary>
                  <div className="bg-faq-a">{renderFaqAnswer(f.a)}</div>
                </details>
              ))}
            </section>
          ) : null}

          <aside className="bg-author" aria-label={`About ${post.authorName}`}>
            <Avatar post={post} size={56} />
            <div>
              <small>Written by</small>
              <b>{post.authorName}</b>
              <p>{AUTHOR_BIO}</p>
            </div>
          </aside>
        </article>
      </div>

      {prev || next || related.length ? (
        <section className="bg-more">
          <div className="bg-more-in">
            {prev || next ? (
              <div className="bg-pn">
                {prev ? <PostCard post={prev} dir="prev" section={section} /> : <span />}
                {next ? <PostCard post={next} dir="next" section={section} /> : <span />}
              </div>
            ) : null}
            {related.length ? (
              <>
                <h2>{section.relatedTitle}</h2>
                <div className="bg-rel">
                  {related.map((p) => (
                    <PostCard key={p.slug} post={p} section={section} />
                  ))}
                </div>
              </>
            ) : null}
          </div>
        </section>
      ) : null}
    </div>
  );
}
