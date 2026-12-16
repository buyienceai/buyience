import "server-only";
import fs from "fs/promises";
import path from "path";
import type { ContentSection } from "./registry";

const CONTENT_ROOT = path.join(process.cwd(), "content");

/** Read `content/<section>/<slug>.mdx`; null when the file is missing. */
export async function getContentMdxSource(section: ContentSection, slug: string): Promise<string | null> {
  try {
    return await fs.readFile(path.join(CONTENT_ROOT, section, `${slug}.mdx`), "utf8");
  } catch {
    return null;
  }
}
