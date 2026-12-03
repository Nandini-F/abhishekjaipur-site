// Builds responsive images for the site.
// Run from scripts/:  npm install  then  node images.mjs
// Reads image-manifest.json ([{ src, slug }], src relative to the site root) and writes
// assets/img/<slug>-<width>.avif / .webp for widths 640, 1080 and 1600 (never larger than
// the source), plus one JPEG fallback at the largest width up to 1080.
// Also writes image-sizes.json ({ slug: { widths, width, height } }) used by the HTML step.
import sharp from "sharp";
import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, "..");
const outDir = join(root, "assets", "img");
mkdirSync(outDir, { recursive: true });

const WIDTHS = [640, 1080, 1600];
const manifest = JSON.parse(readFileSync(join(here, "image-manifest.json"), "utf8"));
const sizes = {};
let written = 0;

for (const { src, slug } of manifest) {
  const input = join(root, src);
  const meta = await sharp(input).metadata();
  let widths = WIDTHS.filter((w) => w <= meta.width);
  if (widths.length === 0) widths = [meta.width];
  for (const w of widths) {
    const base = join(outDir, `${slug}-${w}`);
    const img = () => sharp(input).rotate().resize({ width: w, withoutEnlargement: true });
    if (!existsSync(`${base}.avif`)) { await img().avif({ quality: 50, effort: 6 }).toFile(`${base}.avif`); written++; }
    if (!existsSync(`${base}.webp`)) { await img().webp({ quality: 78, effort: 6 }).toFile(`${base}.webp`); written++; }
  }
  const fallbackW = [...widths].reverse().find((w) => w <= 1080) ?? widths[0];
  const jpg = join(outDir, `${slug}-${fallbackW}.jpg`);
  if (!existsSync(jpg)) {
    await sharp(input).rotate().resize({ width: fallbackW, withoutEnlargement: true })
      .jpeg({ quality: 78, mozjpeg: true }).toFile(jpg);
    written++;
  }
  const top = widths[widths.length - 1];
  sizes[slug] = { src, widths, fallback: fallbackW, width: top, height: Math.round((meta.height * top) / meta.width) };
}

writeFileSync(join(here, "image-sizes.json"), JSON.stringify(sizes, null, 1));
console.log(`${manifest.length} images, ${written} files written to assets/img/`);
