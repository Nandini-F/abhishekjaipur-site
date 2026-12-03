"""Builds the trust pages (task #13): manufacturing.html, private-label.html,
how-to-order.html and quality-compliance.html, using the header and footer of about.html.
Run from the repo root:  python3 scripts/trustpages.py
Only facts confirmed in _project/site-facts.md go into these pages. No MOQ, no export terms."""
import json, pathlib, re

SITE = "https://www.abhishekjaipur.com"
root = pathlib.Path(__file__).resolve().parent.parent
base = (root / "about.html").read_text(encoding="utf-8")
WA = "https://wa.me/919828011301"


def spec(rows):
    return "\n".join(
        f'          <div class="spec-row"><div class="spec-label">{k}</div><div class="spec-value">{v}</div></div>'
        for k, v in rows)


def steps(items, cls="steps"):
    return "\n".join(
        f'          <div class="step reveal"><span class="step-num">{n}</span><h3>{h}</h3><p>{p}</p></div>'
        for n, (h, p) in enumerate(items, 1)).join([f'        <div class="{cls}">\n', "\n        </div>"])


def faqs(items):
    return "\n".join(f'          <details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)


def head(crumb, h1, intro, ctas):
    btns = "\n".join(ctas)
    return f'''    <section class="page-head">
      <div class="wrap">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>
        <h1>{h1}</h1>
        <p>{intro}</p>
        <div class="hero-cta page-cta">
{btns}
        </div>
      </div>
    </section>'''


def band(eyebrow, h2, text, primary):
    return f'''    <section class="contact-band">
      <div class="wrap contact-band-grid">
        <div class="reveal">
          <span class="eyebrow">{eyebrow}</span>
          <h2>{h2}</h2>
          <div class="details">
            <div>{text}</div>
          </div>
        </div>
        <div class="reveal hero-cta">
          {primary}
          <a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp</a>
        </div>
      </div>
    </section>'''


def section(eyebrow, h2, body, p=None, cls="section", sid=None):
    sid_attr = f' id="{sid}"' if sid else ""
    ptag = f"\n          <p>{p}</p>" if p else ""
    return f'''    <section class="{cls}"{sid_attr}>
      <div class="wrap">
        <div class="section-head reveal">
          <span class="eyebrow">{eyebrow}</span>
          <h2>{h2}</h2>{ptag}
        </div>
{body}
      </div>
    </section>'''


QUOTE = '<a class="btn" href="/contact">Request a quote</a>'
WA_GHOST = f'          <a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a>'
REPLY = "Send your requirement by form, email or WhatsApp. We reply within one working day."
CHECKS = [
    ("During production", "Pieces are checked as they are woven, stitched, printed and finished."),
    ("Against the approved sample", "Sizes, colours and finish are measured and compared with the sample you approved."),
    ("Final inspection", "Each order is inspected again before it is packed."),
]
MEMBERS = '''        <ul class="member-list reveal">
          <li class="member-item member-sedex">
            <span class="member-mark">Sedex</span>
            <span class="member-role">Member · ZC418640777</span>
          </li>
          <li class="member-item">
            <picture><source srcset="assets/memberships/epch.webp" type="image/webp"><img src="assets/memberships/epch.png" width="99" height="48" alt="EPCH, Export Promotion Council for Handicrafts" loading="lazy"></picture>
            <span class="member-role">Member</span>
          </li>
          <li class="member-item">
            <picture><source srcset="assets/memberships/cepc.webp" type="image/webp"><img src="assets/memberships/cepc.png" width="134" height="48" alt="CEPC, Carpet Export Promotion Council, India" loading="lazy"></picture>
            <span class="member-role">Member</span>
          </li>
          <li class="member-item">
            <picture><source srcset="assets/memberships/ihgf-delhi-fair.webp" type="image/webp"><img src="assets/memberships/ihgf-delhi-fair.png" width="48" height="48" alt="IHGF Delhi Fair" loading="lazy"></picture>
            <span class="member-role">Exhibitor, IHGF Delhi Fair</span>
          </li>
        </ul>'''

PAGES = {}

PAGES["manufacturing"] = dict(
    crumb="Manufacturing",
    title="How We Manufacture: Handmade in Jaipur | Abhishek Enterprises",
    description="See how our cushion covers, rugs, bags and furniture are made by hand in Jaipur: weaving, embroidery, block printing, quality checks and export packing.",
    main="\n\n".join([
        head("Manufacturing", "Inside our production in Jaipur.",
             "Design, sampling, production, checking and packing all happen at our 2,257 sq m unit in Sitapura Industrial Area, Jaipur. Our 20 artisans make 1,000+ pieces a month by hand.",
             ["          " + QUOTE, '          <a class="btn btn-ghost" href="/about#showroom">Visit our showroom</a>']),
        section("Our facility", "One unit, from design to dispatch.", '        <div class="spec reveal">\n' + spec([
            ("Address", "G322, Chitrala Circle, Sitapura Industrial Area, Jaipur, Rajasthan 302022"),
            ("Unit", "2,257 sq m (about 24,300 sq ft)"),
            ("Artisans", "20"),
            ("Output", "1,000+ pieces a month"),
            ("Design archive", "1,000+ designs"),
            ("Materials", "Jute, cotton, wool and recycled materials"),
            ("Established", "1989"),
        ]) + "\n        </div>", cls="section export-details"),
        section("Techniques", "Made by hand.", '        <div class="spec reveal">\n' + spec([
            ("Weaving", 'Kilim and flatweave <a href="/rugs">rugs</a>, <a href="/cushion-covers">cushion covers</a> and <a href="/throws">throws</a>'),
            ("Braiding", 'Braided jute <a href="/rugs">rugs</a>'),
            ("Hand stitching and embroidery", 'Embroidered <a href="/cushion-covers">cushion covers</a> and <a href="/bags">bags</a>'),
            ("Tufting", 'Tufted <a href="/cushion-covers">cushion covers</a>'),
            ("Block printing", 'Block-printed <a href="/bags">bags</a> and scarves'),
            ("Upholstery", 'Kilim-upholstered <a href="/upholstered-furniture">armchairs and storage trunks</a>'),
        ]) + "\n        </div>", p="All of these are done by our artisans at Sitapura."),
        section("How an order is made", "From design to dispatch.", steps([
            ("Design", "Choose from 1,000+ designs in our archive, or send your own brief."),
            ("Sampling", "Samples in 15 to 30 days, depending on product."),
            ("Production", "Made by hand at Sitapura in 60 to 90 days, depending on product."),
            ("Checking", "Checked during production, against the approved sample, and again before packing."),
            ("Packing and dispatch", "Poly bags and export cartons with shipping marks, or your own packaging. Dispatched from Jaipur."),
        ]), cls="section export-details"),
        section("Quality and ethical production", "Checked at every stage.", '        <p class="grid-note reveal"><a href="/quality-compliance">Quality and compliance</a> · <a href="/private-label">Private label</a> · <a href="/how-to-order">How to order</a></p>',
                p="Every order is checked during production, measured against the approved sample and inspected before packing. We are a Sedex member (ZC418640777) and members of EPCH and CEPC."),
        band("Visit or enquire", "See how we work.", "Plan a showroom visit in Jaipur, or send us your requirement. We reply within one working day.", QUOTE),
    ]))

PAGES["private-label"] = dict(
    crumb="Private label",
    title="Private Label Home Textiles from India | Abhishek Enterprises",
    description="Your designs, colours, sizes, labels and packaging, made by hand in Jaipur. Cushion covers, rugs, bags and throws; samples in 15 to 30 days.",
    main="\n\n".join([
        head("Private label", "Private label and custom home textiles, made in Jaipur.",
             "Bring us a sketch, a tech pack or a mood board, or choose from our 1,000+ designs. We develop samples, make the order by hand at our unit in Jaipur and pack it with your labels, tags and packaging.",
             ['          <a class="btn" href="/contact">Send your design brief</a>', WA_GHOST]),
        section("What we can customise", "Your product, your brand.", '        <div class="spec reveal">\n' + spec([
            ("Design", "Your own designs from a sketch, tech pack or mood board, or any of our 1,000+ designs"),
            ("Colours", "Colourways to your brief"),
            ("Sizes", "Sizes to your specification"),
            ("Labels and tags", "Your own labels and tags"),
            ("Packaging", "Your own packaging, or poly bags and export cartons with your shipping marks"),
            ("Products", '<a href="/cushion-covers">Cushion covers</a> · <a href="/rugs">rugs and durries</a> · <a href="/bags">bags</a> · <a href="/throws">throws</a> · poufs · <a href="/planters">planters</a> · <a href="/upholstered-furniture">upholstered furniture</a>'),
        ]) + "\n        </div>", cls="section export-details"),
        section("How it works", "From brief to shipment.", steps([
            ("Brief", "Send designs, sizes, colours and quantities. We reply within one working day."),
            ("Samples", "Developed in 15 to 30 days, depending on product, for your approval."),
            ("Production", "Made by hand at our Sitapura unit in 60 to 90 days, depending on product."),
            ("Checking and packing", "Measured against your approved sample, inspected, and packed with your labels and packaging."),
            ("Shipment", "Dispatched from Jaipur to your destination."),
        ])),
        section("Questions", "What buyers ask about private label.", '        <div class="faq-list reveal">\n' + faqs([
            ("Can you work from our own designs?", "Yes. Send a sketch, a tech pack or a mood board and we develop it into samples."),
            ("Can you use our labels, tags and packaging?", "Yes. We pack orders with your own labels, tags and packaging."),
            ("Can you change colours and sizes?", "Yes. We make colourways and sizes to your specification."),
            ("How long do samples and production take?", "Samples take 15 to 30 days and production 60 to 90 days, depending on the product."),
            ("Which products can we order under our label?", "All our ranges: cushion covers, rugs and durries, bags, throws, poufs, planters and upholstered furniture."),
        ]) + "\n        </div>"),
        band("Private label", "Send your design brief.", REPLY, '<a class="btn" href="/contact">Send your design brief</a>'),
    ]))

PAGES["how-to-order"] = dict(
    crumb="How to order",
    title="How to Order: Enquiry to Shipment | Abhishek Enterprises",
    description="From enquiry to shipment: samples in 15 to 30 days, production in 60 to 90 days, then checking and export packing at our unit in Jaipur.",
    main="\n\n".join([
        head("How to order", "How to order from us.",
             "Five steps from your first message to shipment. " + REPLY,
             ["          " + QUOTE, WA_GHOST]),
        section("The steps", "From enquiry to shipment.", steps([
            ("Enquiry", "Send the designs, quantities and sizes you need by form, email or WhatsApp."),
            ("Sampling", "We make samples in 15 to 30 days, depending on product, for your approval."),
            ("Production", "Made by hand at our Sitapura unit in 60 to 90 days, depending on product."),
            ("Checking and packing", "Checked during production, against the approved sample and before packing."),
            ("Shipment", "Dispatched from Jaipur to your destination."),
        ])),
        section("What to send us", "Include these in your enquiry.", '        <div class="spec reveal">\n' + spec([
            ("Products", 'Design codes from our <a href="/products">product pages</a> or catalogue, or your own designs'),
            ("Quantities", "Pieces per design"),
            ("Sizes and colours", "The sizes and colourways you need"),
            ("Labels and packaging", 'Whether you want <a href="/private-label">your own labels, tags and packaging</a>'),
            ("Delivery", "Destination country and target month"),
        ]) + "\n        </div>", p="The more of these you send, the faster we can quote.", cls="section export-details"),
        section("Prices and terms", "Quoted for each order.", '        <p class="grid-note reveal">See also: <a href="/manufacturing">How we manufacture</a> · <a href="/quality-compliance">Quality and compliance</a> · <a href="/faq">FAQ</a></p>',
                p='We quote prices for each enquiry, and agree payment and shipping terms with you directly. You can also <a href="/contact?request=price-list">request our price list</a>.'),
        band("Request a quote", "Ready to start?", REPLY, QUOTE),
    ]))

PAGES["quality-compliance"] = dict(
    crumb="Quality and compliance",
    title="Quality Control and Compliance | Abhishek Enterprises",
    description="How we check every order: during production, against the approved sample and before packing. Sedex member (ZC418640777), EPCH and CEPC member.",
    main="\n\n".join([
        head("Quality and compliance", "Quality checks and compliance.",
             "Every order is checked at our unit in Sitapura, Jaipur, before it is packed for export.",
             ["          " + QUOTE, '          <a class="btn btn-ghost" href="/manufacturing">How we manufacture</a>']),
        section("Quality checks", "Three checks on every order.", steps(CHECKS, cls="steps cols-3")),
        section("Packing", "Packed for export.", '        <div class="spec reveal">\n' + spec([
            ("Standard packing", "Poly bags and export cartons with shipping marks"),
            ("Your packaging", 'Your own packaging, labels and tags on <a href="/private-label">private label</a> orders'),
            ("Dispatch", "From Jaipur"),
        ]) + "\n        </div>", cls="section export-details"),
        section("Memberships and trade fairs", "Sedex member, EPCH and CEPC.", MEMBERS,
                p="We are a Sedex member (ZC418640777) and members of EPCH and CEPC, India's export promotion councils for handicrafts and carpets. We exhibit at IHGF Delhi Fair."),
        band("Request a quote", "Ask us about your quality requirements.", REPLY, QUOTE),
    ]))


FAQ_TOPICS = [
    ("ordering", "Ordering", [
        ("How do I place an order?", 'Send us your requirement, approve the samples, and we produce, check, pack and ship your order. The five steps are on <a href="/how-to-order">How to order</a>.'),
        ("How quickly do you reply to enquiries?", "Within one working day (India time, Monday to Saturday)."),
        ("What should I include in my enquiry?", "Design codes or your own designs, quantities per design, sizes and colours, whether you want your own labels and packaging, and your destination country and target month."),
        ("How do you quote prices and terms?", "We quote prices for each enquiry, and agree payment and shipping terms with you directly."),
        ("Can I get your price list?", 'Yes. <a href="/contact?request=price-list">Request the price list</a> with your company details and we reply by email within one working day.'),
        ("Do you have a catalogue?", 'Yes. <a href="assets/AE-Catalogue.pdf">Download the catalogue (PDF)</a> or browse the lookbook pages on <a href="/products#catalogue">Products</a>.'),
    ]),
    ("samples-production", "Samples and production", [
        ("How long do samples take?", "15 to 30 days, depending on the product."),
        ("How long does production take?", "60 to 90 days after you approve the samples, depending on the product."),
        ("Where are your products made?", 'At our own 2,257 sq m unit in Sitapura Industrial Area, Jaipur. Design, sampling, production, checking and packing all happen there. See <a href="/manufacturing">Manufacturing</a>.'),
        ("How much can you produce?", "Our 20 artisans make 1,000+ pieces a month."),
    ]),
    ("products", "Products and customisation", [
        ("What do you make?", 'Handmade <a href="/cushion-covers">cushion covers</a>, <a href="/rugs">rugs and durries</a>, <a href="/bags">bags</a>, <a href="/throws">throws</a>, <a href="/planters">planters</a>, poufs and <a href="/upholstered-furniture">upholstered furniture</a>.'),
        ("Are your products handmade?", "Yes. Every piece is made by hand by our artisans in Jaipur."),
        ("Which materials do you use?", "Jute, cotton, wool and recycled materials."),
        ("Which techniques do you use?", "Weaving, braiding, hand stitching, embroidery, tufting, block printing and upholstery."),
        ("Can you make our own designs?", "Yes. Send a sketch, a tech pack or a mood board and we develop it into samples. You can also choose from our 1,000+ designs."),
        ("Can you make custom sizes and colours?", "Yes. We make sizes and colourways to your specification."),
        ("Can you produce under our label?", 'Yes. We pack orders with your own labels, tags and packaging. See <a href="/private-label">Private label</a>.'),
    ]),
    ("quality-packing", "Quality, packing and shipping", [
        ("How do you check quality?", 'Every order is checked during production, measured against the approved sample, and inspected again before packing. See <a href="/quality-compliance">Quality and compliance</a>.'),
        ("How are orders packed?", "In poly bags and export cartons with shipping marks, or in your own packaging."),
        ("Where do you ship from and to?", "We ship from Jaipur to buyers in the USA, Canada, France, Spain, Greece, the Netherlands, Chile, Peru and New Zealand."),
    ]),
    ("company", "About us and compliance", [
        ("Are you a manufacturer or a trader?", "A manufacturer. Founded in Jaipur in 1989, we make every order at our own unit in Sitapura."),
        ("Are you a Sedex member?", "Yes. We are a Sedex member (ZC418640777)."),
        ("Which export councils are you a member of?", "EPCH (Export Promotion Council for Handicrafts) and CEPC (Carpet Export Promotion Council)."),
        ("Do you exhibit at trade fairs?", "Yes. We exhibit regularly at IHGF Delhi Fair."),
        ("Can we visit your showroom?", 'Yes. Our showroom is in Jaipur. To plan a visit, <a href="/contact">send an enquiry</a> or message us on WhatsApp.'),
        ("How can we contact you?", 'Use the <a href="/contact">enquiry form</a>, email <a href="mailto:nandinif03@gmail.com">nandinif03@gmail.com</a>, or WhatsApp or call <a href="https://wa.me/919828011301">+91 98280 11301</a>.'),
    ]),
]

FAQ_NAV = '        <nav class="cat-nav" aria-label="FAQ topics">\n' + "\n".join(
    f'          <a href="#{tid}">{name}</a>' for tid, name, _ in FAQ_TOPICS) + "\n        </nav>"
FAQ_HEAD = (
    '    <section class="page-head">\n      <div class="wrap">\n'
    '        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">FAQ</span></nav>\n'
    '        <h1>Frequently asked questions.</h1>\n'
    f'        <p>Answers to the questions buyers ask us most. Anything else? {REPLY}</p>\n'
    f'{FAQ_NAV}\n      </div>\n    </section>')
FAQ_SECTIONS = [
    section(f"{len(items)} questions", name, '        <div class="faq-list reveal">\n' + faqs(items) + "\n        </div>",
            cls="section" + (" export-details" if i % 2 else ""), sid=tid)
    for i, (tid, name, items) in enumerate(FAQ_TOPICS)]

PAGES["faq"] = dict(
    crumb="FAQ",
    title="FAQ: Samples, Lead Times, Private Label | Abhishek Enterprises",
    description="Answers for buyers: samples in 15 to 30 days, production in 60 to 90 days, private label, custom sizes, quality checks, packing and Sedex membership.",
    faq_ld=[qa for _, _, items in FAQ_TOPICS for qa in items],
    main="\n\n".join([FAQ_HEAD, *FAQ_SECTIONS,
                      band("Still have a question?", "Ask us directly.", REPLY, QUOTE)]))

RANGES = ('<a href="/cushion-covers">cushion covers</a> · <a href="/rugs">rugs</a> · <a href="/bags">bags</a> · '
          '<a href="/throws">throws</a> · <a href="/planters">planters</a> · <a href="/upholstered-furniture">upholstered furniture</a>')
MEET = '<a class="btn" href="/contact">Arrange a meeting</a>'

PAGES["trade-fairs"] = dict(
    crumb="Trade fairs",
    title="Meet Us at IHGF Delhi Fair Spring 2027 | Abhishek Enterprises",
    description="Abhishek Enterprises at IHGF Delhi Fair Spring 2027, 15 to 19 March, India Expo Centre & Mart, Greater Noida. Stand C 07/14. Arrange a meeting.",
    main="\n\n".join([
        head("Trade fairs", "Meet us at IHGF Delhi Fair, Spring 2027.",
             "We exhibit regularly at IHGF Delhi Fair, the handicrafts and home furnishings fair organised by EPCH in Greater Noida. Find us at stand C 07/14.",
             ["          " + MEET, WA_GHOST]),
        section("Fair details", "15 to 19 March 2027.", '        <div class="spec reveal">\n' + spec([
            ("Fair", "IHGF Delhi Fair (Spring 2027)"),
            ("Dates", "15 to 19 March 2027"),
            ("Venue", "India Expo Centre &amp; Mart, Greater Noida, Delhi-NCR"),
            ("Our stand", "C 07/14"),
            ("Organiser", 'EPCH, Export Promotion Council for Handicrafts (<a href="https://epch.in/" target="_blank" rel="noopener">epch.in</a>)'),
        ]) + "\n        </div>", cls="section export-details"),
        section("Before the fair", "Plan your visit.", f'        <p class="grid-note reveal">Browse our ranges before you visit: {RANGES}.</p>',
                p="To arrange a time to meet at the stand, send an enquiry or message us on WhatsApp. Tell us which ranges you want to see."),
        band("IHGF Delhi Fair, Spring 2027", "Arrange a meeting at stand C 07/14.", REPLY, MEET),
    ]))


def build(slug, c):
    url = f"{SITE}/{slug}"
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": c["crumb"], "item": url}]}
    if c.get("faq_ld"):
        ld = {"@context": "https://schema.org", "@graph": [crumbs, {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
            for q, a in c["faq_ld"]]}]}
    else:
        ld = {"@context": "https://schema.org", **crumbs}
    s = base
    for pat, rep in [
        (r"<title>[^<]*</title>", f"<title>{c['title'].replace('&', '&amp;')}</title>"),
        (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{c["description"].replace("&", "&amp;")}">'),
        (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">'),
        (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{c["title"].replace("&", "&amp;")}">'),
        (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{c["description"].replace("&", "&amp;")}">'),
        (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">'),
    ]:
        s, n = re.subn(pat, lambda m: rep, s, count=1)
        assert n == 1, pat
    ld_text = json.dumps(ld, indent=2, ensure_ascii=False).replace("</", "<\\/")
    s, n = re.subn(r'<script type="application/ld\+json">.*?</script>',
                   lambda m: '<script type="application/ld+json">\n' + ld_text + "\n  </script>", s, count=1, flags=re.S)
    assert n == 1
    s = s.replace('<a href="/about" aria-current="page">About</a>', '<a href="/about">About</a>')
    start, end = s.index("<main>"), s.index("</main>") + len("</main>")
    s = s[:start] + "<main>\n" + c["main"] + "\n  </main>" + s[end:]
    (root / f"{slug}.html").write_text(s, encoding="utf-8")
    words = len(re.sub(r"<[^>]+>", " ", c["main"]).split())
    print(f"{slug}.html: ~{words} words, title {len(c['title'])}, description {len(c['description'])}")


for slug, c in PAGES.items():
    build(slug, c)
