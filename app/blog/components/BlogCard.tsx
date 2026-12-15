import Image from "next/image";
import Link from "next/link";
import type { BlogPost } from "../data/posts";
import { formatPublishedDate } from "../lib/posts";

type Props = {
  post: BlogPost;
  /** Load the cover eagerly (first row of the listing). */
  priority?: boolean;
};

/**
 * Borderless resource card: 16:9 cover, category + date, title, short excerpt,
 * author and read time. Covers carry their own headline text, so they are
 * always shown whole (contain), never cropped.
 */
export default function BlogCard({ post, priority = false }: Props) {
  return (
    <article className="blog-card" data-cat={post.category}>
      <Link href={`/blog/${post.slug}`} className="blog-card-link">
        <div className="blog-card-media">
          <Image
            src={post.coverImage}
            alt={post.coverImageAlt}
            fill
            className="blog-card-img"
            sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 400px"
            priority={priority}
          />
        </div>
        <div className="blog-card-body">
          <div className="blog-card-top">
            <span className="blog-card-cat">{post.categoryLabel}</span>
            <time className="blog-card-date" dateTime={post.publishedAt}>
              {formatPublishedDate(post.publishedAt)}
            </time>
          </div>
          <h2 className="blog-card-title">{post.title}</h2>
          <p className="blog-card-excerpt">{post.excerpt}</p>
          <div className="blog-card-foot">
            <span className="blog-card-author">
              <span className="blog-card-av" aria-hidden="true">
                {post.authorImage ? (
                  <Image src={post.authorImage} alt="" width={40} height={40} className="blog-card-av-img" />
                ) : (
                  post.authorInitials
                )}
              </span>
              {post.authorName}
            </span>
            <span className="blog-card-read">{post.readingTime}</span>
          </div>
        </div>
      </Link>
    </article>
  );
}
