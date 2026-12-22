import Link from "next/link";
import { ArrowRight } from "lucide-react";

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

/**
 * Grid width of a card on a six-track desktop grid. Cards left over on the last
 * row stretch to fill it, so the grid never ends with an empty cell.
 */
function cardSpan(index: number, total: number, columns: 2 | 3) {
  const isLastOdd = total % 2 === 1 && index === total - 1;
  const tablet = isLastOdd ? "sm:col-span-6" : "sm:col-span-3";
  if (columns === 2) return tablet;

  const leftover = total % 3;
  if (index < total - leftover) return `${tablet} lg:col-span-2`;
  return `${tablet} ${leftover === 1 ? "lg:col-span-6" : "lg:col-span-3"}`;
}

/** Card grid of internal links, sized for the article column. The arrow matches the navbar trial button. */
export default function ContentLinkCards({ eyebrow, title, cards, columns = 2 }: Props) {
  if (!cards.length) return null;
  return (
    <section className="content-link-cards my-10">
      {eyebrow ? (
        <p className="m-0 mb-2 font-mono text-[11px] tracking-[0.14em] text-(--violet-deep) uppercase">{eyebrow}</p>
      ) : null}
      <h2 className="m-0 mb-4 text-[1.35rem] tracking-[-0.01em] text-(--ink)">{title}</h2>
      <div className="grid grid-cols-1 gap-3 sm:auto-rows-fr sm:grid-cols-6">
        {cards.map((card, i) => (
          <Link key={card.href} href={card.href} className={`content-link-card ${cardSpan(i, cards.length, columns)}`}>
            <span className="min-w-0 flex-1">
              <span className="content-link-card-title">{card.title}</span>
              {card.blurb ? <span className="content-link-card-blurb">{card.blurb}</span> : null}
            </span>
            <span className="content-link-card-arrow" aria-hidden="true">
              <ArrowRight className="h-3.5 w-3.5" />
            </span>
          </Link>
        ))}
      </div>
    </section>
  );
}
