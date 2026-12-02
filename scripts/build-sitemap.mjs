// Regenerates sitemap.xml from the HTML pages in the site root.
// Run from the repo root after adding or changing a page:  node scripts/build-sitemap.mjs
// lastmod = date of the page's last Git commit (today if it has none yet).
import { readdirSync, writeFileSync } from "node:fs";
import { execSync } from "node:child_process";

const SITE = "https://www.abhishekjaipur.com";
// Pages that must never be listed (error and confirmation pages).
const EXCLUDE = new Set(["404.html", "thank-you.html"]);

const today = new Date().toISOString().slice(0, 10);

function lastCommitDate(file) {
  try {
    const out = execSync(`git log -1 --format=%cs -- "${file}"`, { encoding: "utf8" }).trim();
    return out || today;
  } catch {
    return today;
  }
}

const pages = readdirSync(".")
  .filter((f) => f.endsWith(".html") && !EXCLUDE.has(f))
  .map((f) => ({
    loc: f === "index.html" ? `${SITE}/` : `${SITE}/${f.replace(/\.html$/, "")}`,
    lastmod: lastCommitDate(f),
  }))
  .sort((a, b) => (a.loc === `${SITE}/` ? -1 : b.loc === `${SITE}/` ? 1 : a.loc.localeCompare(b.loc)));

const xml =
  '<?xml version="1.0" encoding="UTF-8"?>\n' +
  '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  pages.map((p) => `  <url>\n    <loc>${p.loc}</loc>\n    <lastmod>${p.lastmod}</lastmod>\n  </url>\n`).join("") +
  "</urlset>\n";

writeFileSync("sitemap.xml", xml);
console.log(`sitemap.xml: ${pages.length} pages`);
for (const p of pages) console.log(`  ${p.lastmod}  ${p.loc}`);
