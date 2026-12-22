import type { ReactNode } from "react";
import { ArrowDown, ArrowRight } from "lucide-react";

/**
 * Label for a standalone text link: the words plus the navbar trial button's
 * arrow circle in a small size. Put it inside the link (or a card that is one).
 * Use this instead of typing an arrow character after the text.
 */
export default function ArrowLabel({ children, down = false }: { children: ReactNode; down?: boolean }) {
  const Icon = down ? ArrowDown : ArrowRight;
  return (
    <span className={down ? "arrow-label arrow-label-down" : "arrow-label"}>
      <span>{children}</span>
      <span className="arrow-label-dot" aria-hidden="true">
        <Icon size={12} strokeWidth={2.5} />
      </span>
    </span>
  );
}
