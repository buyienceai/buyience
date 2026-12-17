"use client";

import { useEffect, useRef, useState, type ReactNode } from "react";
import { createPortal } from "react-dom";
import { Expand, X } from "lucide-react";

/**
 * Infographics are 1600×900 and too small to read on a phone. Tapping one opens
 * it at full size in a pannable (and pinch-zoomable) viewer.
 */
export function GuideZoom({ src, alt, children }: { src: string; alt: string; children: ReactNode }) {
  const [open, setOpen] = useState(false);
  const scroller = useRef<HTMLDivElement>(null);
  const closeBtn = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    if (!open) return;
    const prev = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && setOpen(false);
    window.addEventListener("keydown", onKey);
    closeBtn.current?.focus();
    return () => {
      document.body.style.overflow = prev;
      window.removeEventListener("keydown", onKey);
    };
  }, [open]);

  return (
    <>
      <button type="button" className="bg-zoom" onClick={() => setOpen(true)} aria-label={`Enlarge image: ${alt}`}>
        {children}
        <span className="bg-zoom-hint" aria-hidden="true">
          <Expand size={14} /> Tap to enlarge
        </span>
      </button>
      {open
        ? createPortal(
            <div className="bg-lightbox" role="dialog" aria-modal="true" aria-label={alt} onClick={() => setOpen(false)}>
              <button ref={closeBtn} type="button" className="bg-lightbox-x" aria-label="Close" onClick={() => setOpen(false)}>
                <X size={20} />
              </button>
              <div className="bg-lightbox-scroll" ref={scroller} onClick={(e) => e.stopPropagation()}>
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img src={src} alt={alt} width={1600} height={900} />
              </div>
              <p className="bg-lightbox-tip">Drag to move around · pinch to zoom</p>
            </div>,
            document.body,
          )
        : null}
    </>
  );
}
