import { cloneElement, isValidElement, type ReactNode } from "react";
import { MDXRemote } from "next-mdx-remote/rsc";
import { parseBlogFaq } from "@/app/blog/lib/parseBlogFaq";
import { formatInline, renderFaqAnswer } from "@/app/blog/lib/renderFaqAnswer";
import CapabilitiesChipGridSection from "./CapabilitiesChipGridSection";
import NarrowProseSection from "./NarrowProseSection";
import FaqSection from "./FaqSection";
import GuideChecks from "./GuideChecks";
import ArrowLabel from "@/components/ArrowLabel";

// Opt-in guide format: H2 starts a section, H3 starts a plain-text card.
// The first line of each H2 carries the eyebrow before the vertical bar.
export default function GuideSections({
  source,
  nofollowExternal = false,
}: {
  source: string;
  /** Competitor pages: cite external sources without passing link equity. */
  nofollowExternal?: boolean;
}) {
  const { body, faqItems, faqTitle } = parseBlogFaq(source);
  const sections = body.trim().split(/^## /m).slice(1);
  return (
    <>
      {sections.map((section, index) => {
        const [header, ...lines] = section.trim().split("\n");
        const [label, title] = header.split(" | ");
        const [copy, ...entries] = lines.join("\n").split(/^### /m);
        const cards = entries.map(entry => {
          const [title, ...text] = entry.trim().split("\n");
          const description = (
            <span className="[&_a]:text-(--violet-deep) [&_a]:underline">
              {formatInline(text.join(" ").trim(), title)}
            </span>
          );
          return { title, description };
        });
        const purple = index % 2 === 0;
        const heading = title ?? label;
        const eyebrow = title ? label : "Overview";
        const prose = copy.trim() ? (
          <div className="guide-prose space-y-5 [&_a]:text-(--violet-deep) [&_a]:underline">
            <MDXRemote
              source={copy.trim()}
              components={{
                a: ({ href, ...props }) => (
                  <a
                    {...props}
                    href={href}
                    rel={nofollowExternal && /^https?:/.test(href ?? "") ? "nofollow" : undefined}
                  />
                ),
                // A paragraph that is only a link gets the arrow; links inside sentences stay plain.
                p: ({ children }) =>
                  isValidElement<{ href?: string; children?: ReactNode }>(children) && children.props.href ? (
                    <p>{cloneElement(children, undefined, <ArrowLabel>{children.props.children}</ArrowLabel>)}</p>
                  ) : (
                    <p>{children}</p>
                  ),
                table: (props) => (
                  <div className="blog-table-wrap">
                    <table {...props} />
                  </div>
                ),
              }}
            />
          </div>
        ) : null;

        if (cards.length && prose) {
          return <GuideChecks key={header} eyebrow={eyebrow} heading={heading} body={prose} cards={cards} purple={purple} />;
        }
        if (cards.length) {
          return (
            <CapabilitiesChipGridSection
              key={header}
              id={`guide-${index + 1}`}
              eyebrow={eyebrow}
              heading={heading}
              purple={purple}
              items={cards.map((card, i) => ({ ...card, icon: <span>{i + 1}</span> }))}
            />
          );
        }
        return (
          <NarrowProseSection key={header} eyebrow={eyebrow} heading={heading} purple={purple}>
            {prose}
          </NarrowProseSection>
        );
      })}
      {faqItems.length > 0 && (
        <FaqSection
          eyebrow="FAQ"
          title={faqTitle}
          purple={sections.length % 2 === 0}
          items={faqItems.map(({ q, a }) => ({ q, a: renderFaqAnswer(a) }))}
        />
      )}
    </>
  );
}
