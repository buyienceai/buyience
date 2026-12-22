import BlogFaq from "./BlogFaq";
import { parseBlogFaq } from "../lib/parseBlogFaq";
import { ArrowRight } from "lucide-react";
import { MDXRemote } from "next-mdx-remote/rsc";

type Props = {
  source: string;
};

/** `<TrialCta note="…" />` on its own line: the navbar trial button with a short note beside it. */
function TrialCta({ note }: { note?: string }) {
  return (
    <div className="blog-trial-cta">
      <a href="https://app.buyience.com/register" className="nav-cta nav-cta-solid">
        Start free trial
        <span className="nav-cta-arrow" aria-hidden="true">
          <ArrowRight className="h-3.5 w-3.5" />
        </span>
      </a>
      {note ? <span>{note}</span> : null}
    </div>
  );
}

export default function BlogArticleContent({ source }: Props) {
  const { body, faqTitle, faqItems } = parseBlogFaq(source);

  return (
    <>
      <div className="blog-prose">
        <MDXRemote source={body} components={{ TrialCta }} />
      </div>
      {faqItems.length > 0 ? <BlogFaq title={faqTitle} items={faqItems} /> : null}
    </>
  );
}
