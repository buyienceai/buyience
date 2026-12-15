"use client";

import { useEffect, useRef, useState } from "react";
import type { GuideTocItem } from "../../data/guides";

/** Reading-progress bar + active-section tracking for the guide TOC. */
function useActiveSection(items: GuideTocItem[]) {
  const [active, setActive] = useState(items[0]?.id ?? "");
  const [progress, setProgress] = useState(0);

  useEffect(() => {
    let frame = 0;
    const update = () => {
      frame = 0;
      const art = document.querySelector<HTMLElement>(".bg-art");
      if (art) {
        const r = art.getBoundingClientRect();
        const total = r.height - window.innerHeight;
        setProgress(total > 0 ? Math.max(0, Math.min(1, -r.top / total)) : 0);
      }
      let cur = items[0]?.id ?? "";
      for (const { id } of items) {
        const el = document.getElementById(id);
        if (el && el.getBoundingClientRect().top < 160) cur = id;
      }
      setActive(cur);
    };
    const onScroll = () => {
      if (!frame) frame = requestAnimationFrame(update);
    };
    update();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    return () => {
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onScroll);
      if (frame) cancelAnimationFrame(frame);
    };
  }, [items]);

  return { active, progress };
}

export function GuideProgress({ items }: { items: GuideTocItem[] }) {
  const { progress } = useActiveSection(items);
  return <div className="bg-prog" style={{ transform: `scaleX(${progress})` }} aria-hidden="true" />;
}

export function GuideToc({ items }: { items: GuideTocItem[] }) {
  const { active } = useActiveSection(items);
  return (
    <nav aria-label="On this page">
      <div className="bg-toc-t">On this page</div>
      {items.map((it) => (
        <a
          key={it.id}
          href={`#${it.id}`}
          className={it.id === active ? "on" : undefined}
          aria-current={it.id === active ? "location" : undefined}
        >
          {it.label}
        </a>
      ))}
    </nav>
  );
}

export function GuideMobileToc({ items }: { items: GuideTocItem[] }) {
  const ref = useRef<HTMLDetailsElement>(null);
  return (
    <details className="bg-mtoc" ref={ref}>
      <summary>On this page</summary>
      {items.map((it) => (
        <a
          key={it.id}
          href={`#${it.id}`}
          onClick={() => {
            if (ref.current) ref.current.open = false;
          }}
        >
          {it.label}
        </a>
      ))}
    </details>
  );
}
