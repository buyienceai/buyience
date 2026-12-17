import ContentArticlePage from "@/components/ContentArticlePage";
import ContentLinkCards from "@/components/ContentLinkCards";
import { contentPagePath, getContentPages } from "@/lib/content-pages/registry";
import { pageMetadata } from "@/lib/seo";

const path = "/alternatives";
const title = "B2B ecommerce alternatives for distributors";
const description = "Compare the work involved in switching platforms with the time your team spends correcting prices, revising quotes and entering repeat orders.";

export const metadata = pageMetadata({ title, description, path });

export default function AlternativesPage() {
  const cards = getContentPages("alternatives").map(page => ({
    href: contentPagePath(page), title: page.shortName, blurb: page.cardBlurb,
  }));

  return (
    <ContentArticlePage
      page={{
        section: "alternatives", slug: "index", h1: title, dek: description,
        shortName: "Alternatives", label: "Alternatives", description,
        authorName: "Buyience team", publishedAt: "2026-12-17", updatedAt: "2026-12-17",
      }}
      path={path}
      crumbs={[{ name: "Alternatives", path }]}
      back={{ label: "All comparisons", href: "/compare" }}
      beforeBody={<ContentLinkCards title="Which platform are you using today?" cards={cards} />}
      source={`## What would make a switch worthwhile?

Pick a repeat order, a quote that needed approval and a sale that went wrong. Run each through both systems with the same customer rates and quantities. Record how often someone has to retype a line, check a spreadsheet or call a manager.

Then [compare the first-year costs](/pricing/b2b-ecommerce-platform-cost-comparison). Include the time it takes to move account prices and train reps. If your existing platform handles all three orders well, a smaller change to your process may be enough.`}
    />
  );
}
