import type { ReactNode } from "react";
import Link from "next/link";
import { ArrowRight } from "lucide-react";
import type { BlogGuide } from "../../data/guides";
import { GuideZoom } from "./GuideZoom";

function SmartLink({
  href = "",
  children,
  ...rest
}: {
  href?: string;
  children?: ReactNode;
  className?: string;
}) {
  if (/^https?:\/\//i.test(href)) {
    return (
      <a href={href} {...rest}>
        {children}
      </a>
    );
  }
  return (
    <Link href={href} {...rest}>
      {children}
    </Link>
  );
}

/** Components available inside a guide post's MDX body. */
export function guideMdxComponents(guide: BlogGuide) {
  return {
    a: SmartLink,

    /** `<KeyTakeaways>` + a markdown list. */
    KeyTakeaways({ title = "Key takeaways", children }: { title?: string; children: ReactNode }) {
      return (
        <div className="bg-keys" id="key-takeaways">
          <h2 className="bg-keys-h">{title}</h2>
          {children}
        </div>
      );
    },

    /** Short direct answer near the top (also the speakable block). */
    Answer({ question, children }: { question: string; children: ReactNode }) {
      return (
        <div className="bg-answer answer">
          <strong>{question}</strong>
          {children}
        </div>
      );
    },

    /**
     * `<Figure n="2" />` renders guide.images[2] with its caption.
     * (String attribute: next-mdx-remote strips `{…}` expressions.)
     */
    Figure({ n }: { n: string | number }) {
      const img = guide.images[Number(n)];
      if (!img) return null;
      return (
        <figure className="bg-fig">
          <GuideZoom src={img.src} alt={img.alt}>
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img
              src={img.src}
              alt={img.alt}
              width={img.width ?? 1600}
              height={img.height ?? 900}
              loading="lazy"
              decoding="async"
            />
          </GuideZoom>
          {img.caption ? <figcaption>{img.caption}</figcaption> : null}
        </figure>
      );
    },

    /** Horizontally scrollable table wrapper. */
    TableWrap({ children }: { children: ReactNode }) {
      return (
        <div className="bg-twx">
          <p className="bg-swipe" aria-hidden="true">Swipe sideways to see the whole table →</p>
          <div className="bg-tw">{children}</div>
        </div>
      );
    },

    Note({ children }: { children: ReactNode }) {
      return <p className="bg-note">{children}</p>;
    },

    InlineCta({
      title,
      text,
      label,
      href,
    }: {
      title: string;
      text?: string;
      label: string;
      href: string;
    }) {
      return (
        <div className="bg-inl">
          <div>
            <b>{title}</b>
            {text ? <span>{text}</span> : null}
          </div>
          <SmartLink href={href} className="nav-cta nav-cta-solid">
            {label}
            <span className="nav-cta-arrow" aria-hidden="true">
              <ArrowRight className="h-3.5 w-3.5" />
            </span>
          </SmartLink>
        </div>
      );
    },
  };
}
