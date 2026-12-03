"""Builds the category pages (cushion-covers.html, rugs.html, bags.html) from
scripts/categories.json, using the header and footer of about.html.
Run from the repo root:  python3 scripts/categories.py
Product images must already be in scripts/image-sizes.json (run images.mjs first).
Only facts confirmed in _project/site-facts.md or already on the site go into categories.json."""
import html, json, pathlib, re, urllib.parse

SITE = "https://www.abhishekjaipur.com"
GRID = "(max-width: 980px) 50vw, 380px"
root = pathlib.Path(__file__).resolve().parent.parent
sizes = json.loads((root / "scripts/image-sizes.json").read_text())
cats = json.loads((root / "scripts/categories.json").read_text())
shared = cats.pop("_shared")
base = (root / "about.html").read_text(encoding="utf-8")
esc = lambda s: html.escape(s, quote=True)
q = lambda d: urllib.parse.urlencode(d, quote_via=urllib.parse.quote)


def picture(slug, alt):
    v = sizes[slug]
    srcset = lambda ext: ", ".join(f"assets/img/{slug}-{w}.{ext} {w}w" for w in v["widths"])
    return (f'<picture><source type="image/avif" srcset="{srcset("avif")}" sizes="{GRID}">'
            f'<source type="image/webp" srcset="{srcset("webp")}" sizes="{GRID}">'
            f'<img src="assets/img/{slug}-{v["fallback"]}.jpg" width="{v["width"]}" height="{v["height"]}" '
            f'alt="{esc(alt)}" loading="lazy"></picture>')


def label(p):
    return f'{p["code"]} {p["name"]}' if p.get("code") else p["name"]


def card(c, p):
    meta = " · ".join(x for x in [p.get("code"), p.get("size")] if x)
    href = "/contact?" + q({"range": c["range"], "design": label(p)})
    return (f'          <figure class="g-item reveal" id="{esc(p["id"])}">'
            f'<button type="button" data-lightbox="{esc(p["src"])}" data-alt="{esc(p["alt"])}">{picture(p["slug"], p["alt"])}</button>'
            f'<figcaption>{esc(meta) + "<br>" if meta else ""}<span class="g-name">{esc(p["name"])}</span>'
            f'<a class="g-quote" href="{esc(href)}">Quote this design</a></figcaption></figure>')


def page(slug, c):
    url = f"{SITE}/{slug}"
    quote = "/contact?" + q({"range": c["range"]})
    pricelist = "/contact?" + q({"request": "price-list", "range": c["range"]})
    cards = "\n".join(card(c, p) for p in c["products"])
    specs = c["specs"] + shared["specs"]
    spec_rows = "\n".join(
        f'          <div class="spec-row"><div class="spec-label">{esc(k)}</div><div class="spec-value">{esc(v)}</div></div>'
        for k, v in specs)
    faqs = "\n".join(
        f'          <details class="faq"><summary>{esc(fq)}</summary><p>{esc(fa)}</p></details>'
        for fq, fa in c.get("faqs", []) + shared["faqs"])
    related = " · ".join(f'<a href="{h}">{esc(n)}</a>' for h, n in c["related"])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Products", "item": f"{SITE}/products"},
            {"@type": "ListItem", "position": 3, "name": c["crumb"], "item": url}]},
        {"@type": "ItemList", "name": c["h1"], "numberOfItems": len(c["products"]), "itemListElement": [
            {"@type": "ListItem", "position": n + 1, "url": f'{url}#{p["id"]}', "name": label(p),
             "image": f'{SITE}/{p["src"]}'} for n, p in enumerate(c["products"])]}]}
    main = f'''<main>
    <section class="page-head">
      <div class="wrap">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/products">Products</a><span aria-hidden="true">/</span><span aria-current="page">{esc(c["crumb"])}</span></nav>
        <h1>{esc(c["h1"])}</h1>
        <p>{esc(c["intro"])}</p>
        <div class="hero-cta page-cta">
          <a class="btn" href="{esc(quote)}">{esc(c["cta"])}</a>
          <a class="btn btn-ghost" href="https://wa.me/919828011301" target="_blank" rel="noopener">WhatsApp us</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <span class="eyebrow">Current designs</span>
          <h2>{esc(c["designs_h2"])}</h2>
          <p>{esc(c["designs_p"])}</p>
        </div>
        <div class="gallery-grid">
{cards}
        </div>
        <p class="grid-note reveal">{esc(c["grid_note"])} <a href="/products#catalogue">See the catalogue</a>, <a href="{esc(quote)}">ask for the full range</a> or <a href="{esc(pricelist)}">request the price list</a>.</p>
      </div>
    </section>

    <section class="section export-details">
      <div class="wrap">
        <div class="section-head reveal">
          <span class="eyebrow">Order details</span>
          <h2>{esc(c["specs_h2"])}</h2>
        </div>
        <div class="spec reveal">
{spec_rows}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <span class="eyebrow">Questions</span>
          <h2>What buyers ask about {esc(c["noun"])}.</h2>
        </div>
        <div class="faq-list reveal">
{faqs}
        </div>
        <p class="grid-note reveal">Other ranges: {related}</p>
      </div>
    </section>

    <section class="contact-band">
      <div class="wrap contact-band-grid">
        <div class="reveal">
          <span class="eyebrow">Request a quote</span>
          <h2>{esc(c["band_h2"])}</h2>
          <div class="details">
            <div>Send the design codes, quantities and sizes you need. We reply within one working day.</div>
          </div>
        </div>
        <div class="reveal hero-cta">
          <a class="btn" href="{esc(quote)}">{esc(c["cta"])}</a>
          <a class="btn btn-ghost" href="https://wa.me/919828011301" target="_blank" rel="noopener">WhatsApp</a>
        </div>
      </div>
    </section>
  </main>

  <dialog class="lightbox" id="lightbox">
    <button type="button" class="lb-close">Close</button>
    <img src="" alt="">
  </dialog>'''
    s = base
    subs = [
        (r"<title>[^<]*</title>", f"<title>{esc(c['title'])}</title>"),
        (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(c["description"])}">'),
        (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">'),
        (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(c["title"])}">'),
        (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(c["description"])}">'),
        (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">'),
        (r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{SITE}/{c["products"][0]["src"]}">'),
    ]
    for pat, rep in subs:
        s, n = re.subn(pat, lambda m: rep, s, count=1)
        assert n == 1, pat
    ld_text = json.dumps(ld, indent=2, ensure_ascii=False).replace("</", "<\\/")
    s, n = re.subn(r'<script type="application/ld\+json">.*?</script>',
                   lambda m: '<script type="application/ld+json">\n' + ld_text + "\n  </script>", s, count=1, flags=re.S)
    assert n == 1
    s = s.replace('<a href="/about" aria-current="page">About</a>', '<a href="/about">About</a>')
    s = s.replace('<a href="/products">Products</a>', '<a href="/products" aria-current="page">Products</a>', 1)
    start, end = s.index("<main>"), s.index("</main>") + len("</main>")
    s = s[:start] + main + s[end:]
    (root / f"{slug}.html").write_text(s, encoding="utf-8")
    words = len(re.sub(r"<[^>]+>", " ", main).split())
    print(f"{slug}.html: {len(c['products'])} products, ~{words} words, title {len(c['title'])}, description {len(c['description'])}")


for slug, c in cats.items():
    page(slug, c)
