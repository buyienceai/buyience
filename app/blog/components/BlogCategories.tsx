"use client";

import type { BlogCategory, BlogCategoryId } from "../data/categories";

type Props = {
  categories: BlogCategory[];
  counts: Record<BlogCategoryId, number>;
  active: BlogCategoryId;
  onChange: (id: BlogCategoryId) => void;
};

/**
 * Category list. A vertical sidebar on desktop; a sideways-scrolling row of
 * chips on small screens.
 */
export default function BlogCategories({ categories, counts, active, onChange }: Props) {
  return (
    <nav className="blog-cats" aria-label="Blog categories">
      <p className="blog-cats-title">Categories</p>
      <ul>
        {categories.map((cat) => {
          const pressed = active === cat.id;
          return (
            <li key={cat.id}>
              <button
                type="button"
                className="blog-cat-item"
                aria-pressed={pressed}
                onClick={() => onChange(cat.id)}
              >
                <span>{cat.label}</span>
                <span className="blog-cat-n">{counts[cat.id] ?? 0}</span>
              </button>
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
