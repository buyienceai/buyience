"use client";

import { useMemo, useState } from "react";
import { Search, X } from "lucide-react";
import type { BlogPost } from "../data/posts";
import { blogCategories, type BlogCategoryId } from "../data/categories";
import BlogCategories from "./BlogCategories";
import BlogCard from "./BlogCard";

type Props = {
  posts: BlogPost[];
  counts: Record<BlogCategoryId, number>;
};

const PAGE_SIZE = 9;

/**
 * Parse publish dates as UTC calendar days for stable client-side ordering.
 */
function publishedAtMs(iso: string): number {
  const match = /^(\d{4})-(\d{2})-(\d{2})/.exec(iso);
  if (match) {
    return Date.UTC(Number(match[1]), Number(match[2]) - 1, Number(match[3]));
  }
  const ms = new Date(iso).getTime();
  return Number.isNaN(ms) ? 0 : ms;
}

function byPublishedAtDesc(a: BlogPost, b: BlogPost): number {
  return publishedAtMs(b.publishedAt) - publishedAtMs(a.publishedAt);
}

export default function BlogListing({ posts, counts }: Props) {
  const [active, setActive] = useState<BlogCategoryId>("all");
  const [query, setQuery] = useState("");
  const [visible, setVisible] = useState(PAGE_SIZE);

  const sortedPosts = useMemo(
    () => [...posts].sort(byPublishedAtDesc),
    [posts],
  );

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return sortedPosts.filter((p) => {
      if (active !== "all" && p.category !== active) return false;
      if (!q) return true;
      return (
        p.title.toLowerCase().includes(q) ||
        p.excerpt.toLowerCase().includes(q) ||
        p.categoryLabel.toLowerCase().includes(q)
      );
    });
  }, [sortedPosts, active, query]);

  const shown = filtered.slice(0, visible);
  const hasFilters = active !== "all" || query.trim() !== "";
  const activeLabel =
    active === "all"
      ? "All posts"
      : (blogCategories.find((c) => c.id === active)?.label ?? "Posts");

  const changeCategory = (id: BlogCategoryId) => {
    setActive(id);
    setVisible(PAGE_SIZE);
  };

  const changeQuery = (value: string) => {
    setQuery(value);
    setVisible(PAGE_SIZE);
  };

  const resetFilters = () => {
    setActive("all");
    setQuery("");
    setVisible(PAGE_SIZE);
  };

  return (
    <section className="blog-listing" aria-label="Blog posts">
      <div className="container">
        <div className="blog-layout">
          <aside className="blog-sidebar">
            <BlogCategories
              categories={blogCategories}
              counts={counts}
              active={active}
              onChange={changeCategory}
            />
          </aside>

          <div className="blog-main">
            <div className="blog-main-head">
              <h2 className="blog-main-title">{activeLabel}</h2>
              <label className="blog-search">
                <Search className="blog-search-icon" aria-hidden="true" />
                <span className="sr-only">Search posts</span>
                <input
                  type="search"
                  value={query}
                  onChange={(e) => changeQuery(e.target.value)}
                  placeholder="Search posts"
                  autoComplete="off"
                />
                {query && (
                  <button
                    type="button"
                    className="blog-search-clear"
                    onClick={() => changeQuery("")}
                    aria-label="Clear search"
                  >
                    <X aria-hidden="true" />
                  </button>
                )}
              </label>
            </div>

            {shown.length > 0 ? (
              <>
                <div className="blog-grid">
                  {shown.map((post, i) => (
                    <BlogCard key={post.slug} post={post} priority={i < 3} />
                  ))}
                </div>

                <div className="blog-more">
                  <p className="blog-count-line" aria-live="polite">
                    Showing {shown.length} of {filtered.length} posts
                  </p>
                  {filtered.length > shown.length && (
                    <button
                      type="button"
                      className="blog-more-btn"
                      onClick={() => setVisible((v) => v + PAGE_SIZE)}
                    >
                      See more posts
                    </button>
                  )}
                </div>
              </>
            ) : (
              <div className="blog-empty" role="status">
                <strong>No posts found</strong>
                <span>Try another category or a different search.</span>
                {hasFilters && (
                  <button
                    type="button"
                    className="blog-reset"
                    onClick={resetFilters}
                  >
                    Reset filters
                  </button>
                )}
              </div>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}
