import Link from "next/link";

export type ContentLinkCard = {
  href: string;
  title: string;
  blurb?: string;
};

type Props = {
  eyebrow?: string;
  title: string;
  cards: ContentLinkCard[];
  columns?: 2 | 3;
};

/** Plain card grid of internal links, sized for the article column. */
export default function ContentLinkCards({ eyebrow, title, cards, columns = 2 }: Props) {
  if (!cards.length) return null;
  return (
    <section className="my-10">
      {eyebrow ? (
        <p className="m-0 mb-2 font-mono text-[11px] tracking-[0.14em] text-(--violet-deep) uppercase">{eyebrow}</p>
      ) : null}
      <h2 className="m-0 mb-4 text-[1.35rem] tracking-[-0.01em] text-(--ink)">{title}</h2>
      <div className={`grid grid-cols-1 gap-3 ${columns === 3 ? "sm:grid-cols-3" : "sm:grid-cols-2"}`}>
        {cards.map((card) => (
          <Link
            key={card.href}
            href={card.href}
            className="group flex flex-col rounded-[14px] border border-(--border) bg-white p-5 text-(--ink) no-underline transition-[border-color,box-shadow] duration-150 hover:border-(--violet) hover:shadow-(--shadow-1) hover:no-underline"
          >
            <span className="text-[15px] font-semibold text-(--ink) group-hover:text-(--violet-deep)">
              {card.title} <span aria-hidden="true">→</span>
            </span>
            {card.blurb ? <span className="mt-1.5 text-[13.5px] leading-relaxed text-(--muted)">{card.blurb}</span> : null}
          </Link>
        ))}
      </div>
    </section>
  );
}
