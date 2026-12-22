import type { ReactNode } from "react";

const PHRASE = "No credit card required.";

/** Trial copy with "No credit card required." starting on its own line. Other copy is returned unchanged. */
export default function NoCardLine({ children }: { children: ReactNode }) {
  if (typeof children !== "string") return <>{children}</>;
  const at = children.indexOf(PHRASE);
  if (at <= 0) return <>{children}</>;
  return (
    <>
      {children.slice(0, at)}
      <br />
      {children.slice(at)}
    </>
  );
}
