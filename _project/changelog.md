# Changelog — abhishekjaipur.com

One line per shipped change, newest first.

- 2026-12-03 · Task #21 (first version) · /faq with 25 questions in five topics from confirmed facts only, FAQPage + BreadcrumbList JSON-LD; FAQ link in every footer and on /how-to-order; sitemap now 16 URLs. To grow with real buyer questions.
- 2026-12-03 · Task #19 (part 1) · Category pages /throws (9 designs), /planters (7, with codes and 5 sizes) and /upholstered-furniture (3) from the products already on the site; Home cards, Products sections, 404 and the Manufacturing and Private label pages link to them; sitemap now 15 URLs.
- 2026-12-03 · Task #13 · New pages /manufacturing, /private-label, /how-to-order, /quality-compliance (generator scripts/trustpages.py), BreadcrumbList JSON-LD each; footer "Working with us" column on every page; About links to /manufacturing; sitemap now 12 URLs. No MOQ, export terms, AQL or third-party inspection claims.
- 2026-12-03 · Task #12 · Home: new H1 and hero copy, "Request a quote" as the main button, "Why buyers work with us" replaces the old About text, unit/techniques rows in the export table, "What we manufacture" eyebrow. About: new H1 and intro, story, "How our products are made" with facts table (1989, 2,257 sq m, 20 artisans, 1,000+ pieces a month, 1,000+ designs, techniques, export markets), showroom visit links. Removed "leading", "technologically driven", "world-class". Founder added to Organization JSON-LD. Fixed sideways scroll on phones caused by the home hero photo.
- 2026-12-03 · MOQ removed · The USD 5,000 minimum order no longer appears anywhere: Home meta and export table, Contact facts line, and the three category pages (intro, order table, FAQ, meta). Contact form order-size options kept.
- 2026-12-03 · Task #18 · Closed with no site change: the footer and /privacy already name Abhishek Enterprises with its Sitapura address; IEC and GSTIN left off at Nandini's request. Privacy notice went live with task #4.
- 2026-12-03 · Task #14 · Category pages /cushion-covers (9 designs), /rugs (9) and /bags (5) with "Quote this design" links that pre-fill the contact form; BreadcrumbList + ItemList JSON-LD; Home cards, Products sections and 404 link to them; sitemap now 8 URLs. Open: 70257 size (45x45 vs lumbar), codes/sizes for 8 rugs and the striped tote (PR #13).
- 2026-12-03 · Task #16 · JSON-LD: Organization + WebSite on Home, BreadcrumbList on Products, About, Contact, Privacy (PR #12).
- 2026-12-03 · Task #15 · 75 images served as AVIF/WebP at 640/1080/1600 px via <picture> with width/height; fonts self-hosted as WOFF2 (Google Fonts removed). Phone image weight: Home 3.0→1.2 MB, Products 11.8→2.2 MB, About 1.4→0.3 MB (PR #11).
- 2026-12-02 · Task #8 · "Sedex member" wording (ZC418640777); memberships strip (Sedex, EPCH, CEPC, IHGF Delhi Fair exhibitor) on Home and About (PR #10).
- 2026-12-02 · Task #7 · New titles, meta descriptions and og tags for Home, Products, About, Contact; removed "Sedex certification" and "leading" (PR #9).
- 2026-12-02 · Task #5 · Enquiry form sends via Web3Forms (free) to nandinif03@gmail.com; Part 5 fields, inline validation, honeypot, WhatsApp fallback; /thank-you with generate_lead; privacy notice updated (PR #8).
- 2026-12-02 · Task #6 (part) · Enquiry email changed to nandinif03@gmail.com sitewide (Home, About, Contact, Privacy, form email button). Company mailbox deferred (PR #7).
- 2026-12-02 · Task #10 · Branded 404 page (noindex, root-relative paths) and security headers HSTS, nosniff, Referrer-Policy, X-Frame-Options (PR #6).
- 2026-12-02 · Task #3 · robots.txt and sitemap.xml (5 pages) live; rebuild with `node scripts/build-sitemap.mjs` whenever a page is added (PR #5).
- 2026-12-02 · Task #4 · GA4 (G-5W2TL92VDG) with Consent Mode and cookie banner (EEA/UK/CH opt-in), events generate_lead, click_whatsapp, click_email (+ file_download via enhanced measurement), new /privacy page, footer Privacy and Cookie settings links. Search Console verified by DNS TXT (PR #4).
- 2026-12-02 · Task #2 · Internal links go to /, /products, /about, /contact (anchors kept); vercel.json adds "trailingSlash": false (PR #3).
- 2026-12-02 · Task #1 · Canonical, og:url and og:image on Home, Products, About and Contact point to https://www.abhishekjaipur.com/... (PR #2).
- 2026-12-02 · Setup · Site files moved out of the uploaded zip into their real folders (css/, js/, assets/). Byte-identical to the live site; no visible change.
