import GuideMarketingShell from "@/components/GuideMarketingShell";
import GuideRelatedCards from "@/components/GuideRelatedCards";
import { contentPagePath, getContentPages } from "@/lib/content-pages/registry";
import { pageMetadata } from "@/lib/seo";

const path = "/alternatives";
const title = "B2B ecommerce alternatives for distributors";
const description =
  "Compare the work involved in switching platforms with the time your team spends correcting prices, revising quotes and entering repeat orders.";

export const metadata = pageMetadata({ title, description, path });

const HUB_SOURCE = `{/* guide */}

## Platform fit | Where does the sale slow down?

If buyers can find products but your reps still build every offer in a spreadsheet, start with the [SparkLayer alternative](/alternatives/sparklayer-alternative). If different dealers need different catalogues, use the [StoreHippo guide](/alternatives/storehippo-alternative) to separate account pricing from the need for several stores.

When a price or stock figure has to come from another system, trace that handoff first. The [Zoho Commerce guide](/alternatives/zoho-commerce-alternative) covers inventory and accounting, while the [Cloudfy guide](/alternatives/cloudfy-alternative) looks at ERP-controlled orders. For a team taking orders on the road, start with the [Zoey field sales test](/alternatives/zoey-alternative).

## Sales workflow | Three orders to bring to a demo

### A repeat order

Ask a dealer to find a familiar SKU, confirm the pack size and order at the agreed account price.

### A revised quote

Cut the quantity after a discount has been offered. Ask the rep to show the effect on margin and send the revised offer.

### A disputed order

Start with a buyer who received the wrong variant. Trace the product code from the request through to the dispatch record.

## Switching costs | What would make a switch worthwhile?

Run each example through both systems with the same customer rates and quantities. Record how often someone has to retype a line, check a spreadsheet or call a manager.

Then [compare the first-year costs](/pricing/b2b-ecommerce-platform-cost-comparison). Include the time it takes to move account prices and train reps. If your existing platform handles all three orders well, a smaller change to your process may be enough.

If none of these guides matches your platform, use the [full platform comparison](/compare) or [bring the three orders to a demo](/request-a-demo).`;

export default function AlternativesPage() {
  const cards = getContentPages("alternatives").map((page) => ({
    href: contentPagePath(page),
    title: page.shortName,
    blurb: page.cardBlurb,
  }));

  const page = {
    section: "alternatives" as const,
    slug: "index",
    h1: title,
    dek: description,
    shortName: "Alternatives",
    label: "Alternatives",
    description,
    metaTitle: title,
    cardBlurb: description,
    authorName: "Buyience team",
    publishedAt: "2026-12-17",
    updatedAt: "2026-12-22",
  };

  return (
    <GuideMarketingShell
      page={page}
      source={HUB_SOURCE}
      path={path}
      crumbs={[{ name: "Alternatives", path }]}
      back={{ label: "All comparisons", href: "/compare" }}
      visual="alternatives"
      beforeBody={
        <GuideRelatedCards
          eyebrow="Guides"
          title="Which platform are you using today?"
          lede="Open the guide that matches your current stack."
          cards={cards}
        />
      }
      related={null}
      secondaryCta={{ label: "Compare platforms", href: "/compare" }}
      finalCta={{
        title: (
          <>
            Bring three orders.{" "}
            <span className="final-card-accent">Decide with evidence.</span>
          </>
        ),
        description: "Start a trial and run a repeat order, a revised quote and a disputed line through both systems.",
        primaryAction: {
          label: "Start free trial",
          href: "https://app.buyience.com/register",
          variant: "primary",
        },
        secondaryAction: { label: "See pricing", href: "/pricing", variant: "ghost" },
      }}
    />
  );
}
