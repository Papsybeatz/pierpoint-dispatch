#!/usr/bin/env python3
"""
Static site generator for the Wichita foundation repair lead-gen site.

Run:  python3 build.py
Output: index.html, about.html, contact.html, service-areas.html, 404.html,
        11 service pages, 6 cost guides, 12 geo pages, 6 answer pages,
        4 comparison pages, llms.txt, robots.txt, sitemap.xml, README.md.

PLACEHOLDERS — replace these constants (or run a global find/replace on the
generated files) before deploying:
  [BUSINESS_NAME]  - your site/brand name
  [PHONE]          - display phone number, e.g. (316) 555-0100
  [PHONE_TEL]      - dialable phone, e.g. +13165550100
  [DOMAIN]         - bare domain, e.g. wichitafoundationguide.com
  [FORM_ENDPOINT]  - Formspree/Web3Forms/Netlify Forms POST URL
  [EMAIL]          - contact email
"""

import os
import html
import json
from content import (
    SERVICES, COST_PAGES, GEO_PAGES, ANSWER_PAGES, COMPARISON_PAGES,
    COST_TABLES, AREAS,
)

BUSINESS_NAME = "PierPoint Dispatch"
PHONE = "[PHONE]"
PHONE_TEL = "[PHONE_TEL]"
DOMAIN = "pierpointdispatch.com"
FORM_ENDPOINT = "/api/intake"
INTAKE_ENDPOINT = "/api/intake"
STRIPE_STARTER_LINK = "[STRIPE_STARTER_LINK]"
STRIPE_PRO_LINK = "[STRIPE_PRO_LINK]"
STRIPE_ELITE_LINK = "[STRIPE_ELITE_LINK]"
EMAIL = "hello@pierpointdispatch.com"
CITY = "Wichita"
STATE = "KS"

OUT = os.path.dirname(os.path.abspath(__file__))

CSS = """
:root{--ink:#1b2430;--muted:#5a6675;--line:#dfe5ec;--bg:#ffffff;--soft:#f4f7fa;--brand:#0d4f6c;--brand2:#0a6c8a;--accent:#c2410c;--ok:#0f6b3f}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.6;font-size:17px}
img{max-width:100%;height:auto}
a{color:var(--brand2);text-decoration:underline;text-underline-offset:2px}
a:hover{color:var(--brand)}
.wrap{width:100%;max-width:1080px;margin:0 auto;padding:0 18px}
header.site{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid var(--line)}
.topbar{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 0}
.brand{font-weight:800;font-size:1.05rem;text-decoration:none;color:var(--ink);letter-spacing:-.01em}
.brand span{color:var(--brand2)}
.callbtn{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;padding:10px 14px;border-radius:8px;white-space:nowrap;font-size:.95rem}
.callbtn:hover{background:#9a3412;color:#fff}
nav.main{border-top:1px solid var(--line);overflow-x:auto;-webkit-overflow-scrolling:touch}
nav.main ul{display:flex;gap:18px;list-style:none;margin:0;padding:9px 0;white-space:nowrap}
nav.main a{color:var(--ink);text-decoration:none;font-size:.92rem;font-weight:600}
nav.main a:hover{color:var(--brand2)}
main{padding:22px 0 10px}
h1{font-size:1.85rem;line-height:1.2;letter-spacing:-.02em;margin:.2em 0 .35em}
h2{font-size:1.35rem;line-height:1.25;margin:1.5em 0 .4em}
h3{font-size:1.08rem;margin:1.1em 0 .3em}
p{margin:.6em 0}
ul,ol{padding-left:1.25em}
li{margin:.3em 0}
.crumbs{font-size:.83rem;color:var(--muted);margin-bottom:6px}
.crumbs a{color:var(--muted)}
.quick{background:#eef7fb;border-left:5px solid var(--brand2);padding:14px 16px;border-radius:6px;margin:14px 0 20px}
.quick strong{display:block;font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:var(--brand2);margin-bottom:3px}
.lede{font-size:1.05rem;color:#334155}
.grid{display:grid;gap:14px;grid-template-columns:1fr}
@media(min-width:640px){.grid.two{grid-template-columns:1fr 1fr}.grid.three{grid-template-columns:1fr 1fr 1fr}}
.card{border:1px solid var(--line);border-radius:10px;padding:16px;background:#fff}
.card h3{margin-top:0}
.card p{margin:.35em 0;color:var(--muted);font-size:.95rem}
.card a{font-weight:700}
.tablewrap{overflow-x:auto;margin:14px 0}
table{border-collapse:collapse;width:100%;font-size:.93rem;min-width:520px}
th,td{border:1px solid var(--line);padding:9px 10px;text-align:left;vertical-align:top}
th{background:var(--soft);font-weight:700}
tr:nth-child(even) td{background:#fafcfd}
.cta{background:var(--brand);color:#fff;border-radius:12px;padding:22px;margin:28px 0}
.cta h2{margin-top:0;color:#fff}
.cta p{color:#dbeafe}
.cta a.callbtn{background:#fff;color:var(--brand)}
form.lead{background:#fff;color:var(--ink);border-radius:10px;padding:16px;margin-top:14px;display:grid;gap:10px}
@media(min-width:640px){form.lead{grid-template-columns:1fr 1fr}form.lead .full{grid-column:1/-1}}
label{display:block;font-weight:700;font-size:.88rem;margin-bottom:3px}
input,select,textarea{width:100%;padding:10px;border:1px solid #cbd5e1;border-radius:7px;font:inherit;background:#fff;color:var(--ink)}
textarea{min-height:88px}
.consent{display:flex;gap:8px;align-items:flex-start;font-size:.8rem;line-height:1.4}
.consent input{width:auto;margin-top:3px}
button.submit{background:var(--accent);color:#fff;border:0;border-radius:8px;padding:13px 18px;font:inherit;font-weight:800;cursor:pointer;width:100%}
button.submit:hover{background:#9a3412}
.hp{position:absolute;left:-9999px}
.note{font-size:.82rem;color:var(--muted)}
.badge{display:inline-block;background:var(--soft);border:1px solid var(--line);border-radius:99px;padding:3px 10px;font-size:.78rem;font-weight:700;color:var(--brand);margin:0 6px 6px 0}
footer.site{border-top:1px solid var(--line);background:var(--soft);margin-top:40px;padding:26px 0 40px;font-size:.9rem}
footer.site h3{font-size:.95rem;margin:0 0 .4em}
footer.site ul{list-style:none;padding:0;margin:0}
footer.site li{margin:.25em 0}
footer.site a{color:var(--ink);text-decoration:none}
footer.site a:hover{text-decoration:underline}
.footgrid{display:grid;gap:20px;grid-template-columns:1fr}
@media(min-width:640px){.footgrid{grid-template-columns:2fr 1fr 1fr 1fr}}
.legal{border-top:1px solid var(--line);margin-top:20px;padding-top:14px;color:var(--muted);font-size:.8rem}
.skip{position:absolute;left:-9999px}
.skip:focus{left:8px;top:8px;background:#fff;padding:8px;z-index:99}
"""

# ---------------------------------------------------------------- helpers

def esc(s):
    return html.escape(str(s), quote=True)


def link(slug, text=None):
    page = PAGE_INDEX[slug]
    return f'<a href="{page["file"]}">{esc(text or page["label"])}</a>'


PAGE_INDEX = {}
for s in SERVICES:
    PAGE_INDEX[s["slug"]] = {"file": s["slug"] + ".html", "label": s["h1"]}
for p in COST_PAGES:
    PAGE_INDEX[p["slug"]] = {"file": p["slug"] + ".html", "label": p["h1"]}
for p in GEO_PAGES:
    PAGE_INDEX[p["slug"]] = {"file": p["slug"] + ".html", "label": p["h1"]}
for p in ANSWER_PAGES:
    PAGE_INDEX[p["slug"]] = {"file": p["slug"] + ".html", "label": p["h1"]}
for p in COMPARISON_PAGES:
    PAGE_INDEX[p["slug"]] = {"file": p["slug"] + ".html", "label": p["h1"]}


def local_business_schema():
    return {
        "@type": "HomeAndConstructionBusiness",
        "@id": f"https://{DOMAIN}/#business",
        "name": BUSINESS_NAME,
        "url": f"https://{DOMAIN}/",
        "telephone": PHONE,
        "email": EMAIL,
        "description": "Wichita foundation repair resource and free inspection referral service for foundation repair, basement wall repair, piers, crack repair, waterproofing and concrete leveling.",
        "areaServed": [
            {"@type": "City", "name": n} for n in
            ["Wichita", "Derby", "Andover", "Maize", "Bel Aire", "Park City",
             "Haysville", "Valley Center", "Goddard"]
        ],
        "address": {"@type": "PostalAddress", "addressLocality": "Wichita",
                    "addressRegion": "KS", "addressCountry": "US"},
        "priceRange": "$$",
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "07:00", "closes": "20:00",
        }],
    }


def faq_schema(faqs):
    return {
        "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        } for q, a in faqs],
    }


def breadcrumb_schema(crumbs):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [{
            "@type": "ListItem",
            "position": i + 1,
            "name": name,
            "item": f"https://{DOMAIN}/{path}",
        } for i, (name, path) in enumerate(crumbs)],
    }


def service_schema(name, desc, slug):
    return {
        "@type": "Service",
        "name": name,
        "description": desc,
        "serviceType": name,
        "provider": {"@id": f"https://{DOMAIN}/#business"},
        "areaServed": {"@type": "City", "name": "Wichita", "containedInPlace": {"@type": "State", "name": "Kansas"}},
        "url": f"https://{DOMAIN}/{slug}.html",
    }


def lead_form(compact=False):
    trades = [
        ("Foundation repair", True),
        ("Basement wall repair / waterproofing", False),
        ("Crawl space encapsulation", False),
        ("Concrete leveling", False),
        ("Plumbing", False),
        ("HVAC", False),
        ("Electrical", False),
        ("Handyman", False),
        ("Other / not sure", False),
    ]
    opts = "".join(
        f'<option value="{esc(t)}"{" selected" if d else ""}>{esc(t)}</option>' for t, d in trades
    )
    return f"""
<form class="lead" id="intake-form" action="{INTAKE_ENDPOINT}" method="POST" accept-charset="UTF-8">
  <input type="hidden" name="source_page" id="f-source" value="">
  <input type="hidden" name="state" value="KS">
  <input type="text" name="_gotcha" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <div><label for="f-name">Your name</label><input id="f-name" name="name" type="text" required autocomplete="name"></div>
  <div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" required autocomplete="tel" placeholder="(316) 555-0100"></div>
  <div><label for="f-email">Email (optional)</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
  <div><label for="f-contact">Preferred contact</label>
    <select id="f-contact" name="preferred_contact">
      <option value="Call or text">Call or text</option>
      <option value="Call">Call</option>
      <option value="Text">Text</option>
      <option value="Email">Email</option>
    </select>
  </div>
  <div class="full"><label for="f-service">What do you need help with?</label>
    <select id="f-service" name="service" required>
      {opts}
    </select>
  </div>
  <div class="full"><label for="f-msg">Describe the problem</label>
    <textarea id="f-msg" name="message" placeholder="Cracks in brick, sticking door, damp basement wall, sunken driveway, no heat, leaking pipe..."></textarea>
  </div>
  <div><label for="f-urgency">How urgent is it?</label>
    <select id="f-urgency" name="urgency" required>
      <option value="Emergency">Emergency - today</option>
      <option value="Within 48 hours" selected>Within 48 hours</option>
      <option value="This week">This week</option>
      <option value="Flexible">Flexible / just planning</option>
    </select>
  </div>
  <div><label for="f-budget">Budget range (optional)</label>
    <select id="f-budget" name="budget">
      <option value="">Not sure yet</option>
      <option value="Under $1,000">Under $1,000</option>
      <option value="$1,000-$5,000">$1,000-$5,000</option>
      <option value="$5,000-$10,000">$5,000-$10,000</option>
      <option value="$10,000-$25,000">$10,000-$25,000</option>
      <option value="$25,000+">$25,000+</option>
    </select>
  </div>
  <div><label for="f-address">Property address</label><input id="f-address" name="address" type="text" required autocomplete="street-address" placeholder="1234 N Main St"></div>
  <div><label for="f-city">City</label><input id="f-city" name="city" type="text" required autocomplete="address-level2" placeholder="Wichita"></div>
  <div><label for="f-zip">ZIP code</label><input id="f-zip" name="zip" type="text" required inputmode="numeric" autocomplete="postal-code" placeholder="67208"></div>
  <div><label for="f-photo">Photos (optional)</label><input id="f-photo" name="photo" type="file" accept="image/*" capture="environment"></div>
  <p class="note full" style="margin:0">Photos are optional. You can also text photos to [PHONE] after you submit.</p>
  <div class="full consent">
    <input id="f-consent" name="consent" type="checkbox" value="yes" required>
    <label for="f-consent" style="font-weight:400">I agree to be contacted by {BUSINESS_NAME} and up to three independent local pros by phone, text or email about my request, including calls or texts made using automated technology. Consent is not required to purchase. Message and data rates may apply. Reply STOP to opt out. See our <a href="privacy.html">privacy policy</a>.</label>
  </div>
  <div class="full"><button class="submit" type="submit">Get up to 3 pro quotes</button></div>
  <p class="note full" style="margin:0">{BUSINESS_NAME} is a free introduction service, not a contractor. We do not perform, supervise or warrant any work; pros are independent businesses responsible for their own licensing, insurance and workmanship. Submitting this form does not create a contract.</p>
  <div id="intake-result" class="full" role="status" aria-live="polite" style="display:none"></div>
</form>
<script>
(function(){{
  var f=document.getElementById('intake-form'); if(!f) return;
  var src=document.getElementById('f-source'); if(src) src.value=location.pathname.split('/').pop()||'index.html';
  f.addEventListener('submit',function(e){{
    e.preventDefault();
    var res=document.getElementById('intake-result');
    var data=new FormData(f);
    fetch(f.action,{{method:'POST',body:data}}).then(function(r){{
      if(!r.ok) throw new Error('bad status');
      res.style.display='block';
      res.innerHTML='<strong>Request received.</strong> We will text or call you shortly, and up to three local pros may reach out. If it is urgent, call <a href="tel:{PHONE_TEL}">{PHONE}</a>.';
      f.reset();
    }}).catch(function(){{
      res.style.display='block';
      res.innerHTML='<strong>We could not send the form automatically.</strong> Please call <a href="tel:{PHONE_TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will take your request right away.';
    }});
  }});
}})();
</script>
"""


def layout(slug, title, desc, body, crumbs, schema_extra=None, faqs=None, noindex=False):
    url = f"https://{DOMAIN}/" if slug == "index.html" else f"https://{DOMAIN}/{slug}"
    graph = [
        local_business_schema(),
        {
            "@type": "WebSite",
            "@id": f"https://{DOMAIN}/#website",
            "url": f"https://{DOMAIN}/",
            "name": BUSINESS_NAME,
            "publisher": {"@id": f"https://{DOMAIN}/#business"},
        },
        breadcrumb_schema(crumbs),
    ]
    if schema_extra:
        graph.extend(schema_extra)
    if faqs:
        graph.append(faq_schema(faqs))
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    crumbs_html = ' <span aria-hidden="true">&rsaquo; </span> '.join(
        (f'<a href="{p}">{esc(n)}</a>' if p != slug else f'<span>{esc(n)}</span>')
        for n, p in crumbs
    )
    robots = '<meta name="robots" content="noindex,follow">' if noindex else ''
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{'noindex,follow' if noindex else 'index,follow,max-snippet:-1,max-image-preview:large'}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="{esc(BUSINESS_NAME)}">
{robots}
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <div class="wrap topbar">
    <a class="brand" href="index.html">{esc(BUSINESS_NAME)} <span>Wichita</span></a>
    <a class="callbtn" href="tel:{PHONE_TEL}">Call {PHONE}</a>
  </div>
  <nav class="main" aria-label="Main navigation">
    <div class="wrap"><ul>
      <li><a href="index.html">Home</a></li>
      <li><a href="services.html">All Home Services</a></li>
      <li><a href="foundation-repair-wichita.html">Foundation Repair</a></li>
      <li><a href="foundation-repair-cost-wichita.html">Costs</a></li>
      <li><a href="service-areas.html">Service Areas</a></li>
      <li><a href="request.html">Request Service</a></li>
      <li><a href="join.html">For Pros</a></li>
    </ul></div>
  </nav>
</header>
<main id="main">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb">{crumbs_html}</nav>
    {body}
  </div>
</main>
<footer class="site">
  <div class="wrap footgrid">
    <div>
      <h3>{esc(BUSINESS_NAME)}</h3>
      <p class="note" style="margin:.2em 0">An independent Wichita home repair guide and free introduction service. We connect homeowners with up to three independent local pros. We are not a contractor and do not perform, supervise or warrant the work.</p>
      <p class="note">Phone: <a href="tel:{PHONE_TEL}">{PHONE}</a><br>Email: {EMAIL}<br>Wichita, KS</p>
    </div>
    <div><h3>Services</h3><ul>
      <li><a href="foundation-repair-wichita.html">Foundation repair</a></li>
      <li><a href="basement-wall-repair-wichita.html">Basement wall repair</a></li>
      <li><a href="foundation-crack-repair-wichita.html">Crack repair</a></li>
      <li><a href="steel-pier-foundation-repair-wichita.html">Steel piers</a></li>
      <li><a href="helical-pier-installation-wichita.html">Helical piers</a></li>
      <li><a href="basement-waterproofing-wichita.html">Basement waterproofing</a></li>
      <li><a href="crawl-space-encapsulation-wichita.html">Crawl space encapsulation</a></li>
      <li><a href="concrete-leveling-wichita.html">Concrete leveling</a></li>
    </ul></div>
    <div><h3>Costs &amp; Guides</h3><ul>
      <li><a href="foundation-repair-cost-wichita.html">Foundation repair cost</a></li>
      <li><a href="pier-cost-wichita.html">Pier cost</a></li>
      <li><a href="basement-wall-repair-cost-wichita.html">Basement wall cost</a></li>
      <li><a href="crack-repair-cost-wichita.html">Crack repair cost</a></li>
      <li><a href="waterproofing-cost-wichita.html">Waterproofing cost</a></li>
      <li><a href="signs-of-foundation-problems-wichita.html">Signs of foundation problems</a></li>
      <li><a href="why-wichita-foundations-crack-clay-soil.html">Why Wichita foundations crack</a></li>
      <li><a href="push-piers-vs-helical-piers-wichita.html">Push vs helical piers</a></li>
    </ul></div>
    <div><h3>Areas</h3><ul>
      <li><a href="service-areas.html">All service areas</a></li>
      <li><a href="foundation-repair-derby-ks.html">Derby, KS</a></li>
      <li><a href="foundation-repair-andover-ks.html">Andover, KS</a></li>
      <li><a href="foundation-repair-maize-ks.html">Maize, KS</a></li>
      <li><a href="foundation-repair-college-hill-wichita.html">College Hill</a></li>
      <li><a href="foundation-repair-riverside-wichita.html">Riverside</a></li>
      <li><a href="contact.html">Contact</a></li>
    </ul></div>
  </div>
  <div class="wrap legal">
    <p>© 2026 {esc(BUSINESS_NAME)}. Information on this site is general guidance, not engineering or legal advice. Costs are 2026 Wichita-area ranges and vary by scope. We may receive a flat platform fee from pros who subscribe or buy leads. <a href="about.html">About</a> · <a href="contact.html">Contact</a> · <a href="request.html">Request Service</a> · <a href="join.html">Join as a Pro</a> · <a href="terms.html">Terms</a> · <a href="privacy.html">Privacy</a></p>
  </div>
</footer>
</body>
</html>
"""


def quick_box(text):
    return f'<div class="quick"><strong>Quick answer</strong>{esc(text)}</div>'


def cost_table(key):
    rows = COST_TABLES[key]
    trs = "".join(
        f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in rows
    )
    return f"""<div class="tablewrap"><table>
<thead><tr><th>Repair / service</th><th>Wichita price range</th><th>Typical</th></tr></thead>
<tbody>{trs}</tbody></table></div>
<p class="note">Ranges are 2026 Wichita-area planning figures compiled from LocalGoingRate, HomeRepairIndex, This Old House and published local contractor pricing. Actual quotes vary by scope, depth and access.</p>"""


def faq_block(faqs, heading="Frequently asked questions"):
    items = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faqs)
    return f"<h2>{esc(heading)}</h2>{items}"


def related_block(slugs, heading="Related guides"):
    cards = []
    for slug in slugs:
        p = PAGE_INDEX.get(slug)
        if not p:
            continue
        cards.append(f'<div class="card"><h3><a href="{p["file"]}">{esc(p["label"])}</a></h3></div>')
    return f'<h2>{esc(heading)}</h2><div class="grid three">{"".join(cards)}</div>'


def cta_block():
    return f"""<section class="cta" id="inspection">
  <h2>Request a free foundation inspection in Wichita</h2>
  <p>Tell us what you are seeing and we will connect you with our licensed Wichita local pro. Free inspection, no obligation, one provider only — your details are never sold to multiple companies.</p>
  <p><a class="callbtn" href="tel:{PHONE_TEL}">Call {PHONE}</a></p>
  {lead_form()}
</section>"""


# ---------------------------------------------------------------- builders

def build_service(s):
    body = f"""
<h1>{esc(s['h1'])}</h1>
{quick_box(s['quick'])}
<p class="lede">{esc(s['intro'][0])}</p>
<p>{esc(s['intro'][1])}</p>
<h2>Signs you may need this repair</h2>
<ul>{''.join(f'<li>{esc(x)}</li>' for x in s['signs'])}</ul>
<h2>What it costs in Wichita</h2>
{cost_table(s['cost_key'])}
{''.join(f'<h2>{esc(h)}</h2>' + ''.join(f'<p>{esc(p)}</p>' for p in paras) for h, paras in s['sections'])}
{faq_block(s['faqs'])}
{related_block(s['related'])}
{cta_block()}
"""
    crumbs = [("Home", "index.html"), (s['h1'], s['slug'] + ".html")]
    schema = [service_schema(s['h1'], s['desc'], s['slug'])]
    return layout(s['slug'] + ".html", s['title'], s['desc'], body, crumbs,
                  schema_extra=schema, faqs=s['faqs'])


def build_cost(p):
    body = f"""
<h1>{esc(p['h1'])}</h1>
{quick_box(p['quick'])}
<p class="lede">{esc(p['intro'][0])}</p>
<p>{esc(p['intro'][1])}</p>
<h2>Wichita price table</h2>
{cost_table(p['table'])}
{''.join(f'<h2>{esc(h)}</h2>' + ''.join(f'<p>{esc(x)}</p>' for x in paras) for h, paras in p['sections'])}
{faq_block(p['faqs'])}
{related_block(p['related'])}
{cta_block()}
"""
    crumbs = [("Home", "index.html"), (p['h1'], p['slug'] + ".html")]
    return layout(p['slug'] + ".html", p['title'], p['desc'], body, crumbs,
                  faqs=p['faqs'])


def build_geo(p):
    facts = "".join(f'<span class="badge">{esc(x)}</span>' for x in p['facts'])
    body = f"""
<h1>{esc(p['h1'])}</h1>
{quick_box(p['quick'])}
<p class="lede">{esc(p['paras'][0])}</p>
<p>{esc(p['paras'][1])}</p>
<h2>Local quick facts</h2>
<p>{facts}</p>
<h2>Typical Wichita-area repair costs</h2>
{cost_table('general')}
<h2>What to do next</h2>
<p>Request a free inspection with floor elevations and photos. A local contractor should check the crack or wall movement, the grading and downspouts, and any basement or crawl space moisture before recommending a repair. Get two written quotes if the repair is over a few thousand dollars, and ask for the MABCD license number and insurance certificate.</p>
{faq_block(p['faqs'], f"Frequently asked questions about {p['h1'].replace('Foundation Repair in ', '')}")}
{related_block(p['related'])}
{cta_block()}
"""
    crumbs = [("Home", "index.html"), ("Service Areas", "service-areas.html"), (p['h1'], p['slug'] + ".html")]
    return layout(p['slug'] + ".html", p['title'], p['desc'], body, crumbs,
                  faqs=p['faqs'])


def build_answer(p):
    body = f"""
<h1>{esc(p['h1'])}</h1>
{quick_box(p['quick'])}
<p class="lede">{esc(p['paras'][0])}</p>
<p>{esc(p['paras'][1])}</p>
{''.join(f'<h2>{esc(h)}</h2>' + ''.join(f'<p>{esc(x)}</p>' for x in paras) for h, paras in p['sections'])}
{faq_block(p['faqs'])}
{related_block(p['related'])}
{cta_block()}
"""
    crumbs = [("Home", "index.html"), (p['h1'], p['slug'] + ".html")]
    return layout(p['slug'] + ".html", p['title'], p['desc'], body, crumbs,
                  faqs=p['faqs'])


def build_comparison(p):
    rows = "".join(
        f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in p['table_rows']
    )
    table = f"""<div class="tablewrap"><table>
<thead><tr><th>Factor</th><th>Option A</th><th>Option B</th></tr></thead>
<tbody>{rows}</tbody></table></div>"""
    body = f"""
<h1>{esc(p['h1'])}</h1>
{quick_box(p['quick'])}
<p class="lede">{esc(p['paras'][0])}</p>
<p>{esc(p['paras'][1])}</p>
<h2>Side-by-side comparison</h2>
{table}
{''.join(f'<h2>{esc(h)}</h2>' + ''.join(f'<p>{esc(x)}</p>' for x in paras) for h, paras in p['sections'])}
{faq_block(p['faqs'])}
{related_block(p['related'])}
{cta_block()}
"""
    crumbs = [("Home", "index.html"), (p['h1'], p['slug'] + ".html")]
    return layout(p['slug'] + ".html", p['title'], p['desc'], body, crumbs,
                  faqs=p['faqs'])


def build_index():
    svc_cards = "".join(
        f'<div class="card"><h3><a href="{s["slug"]}.html">{esc(s["h1"].replace(" in Wichita, Kansas", "").replace(" in Wichita, KS", "").replace(" in Wichita", ""))}</a></h3><p>{esc(s["quick"].split(".")[0])}.</p></div>'
        for s in SERVICES
    )
    cost_cards = "".join(
        f'<div class="card"><h3><a href="{p["slug"]}.html">{esc(p["h1"])}</a></h3><p>{esc(p["quick"].split(".")[0])}.</p></div>'
        for p in COST_PAGES
    )
    area_cards = "".join(
        f'<div class="card"><h3><a href="{slug}.html">{esc(name)}</a></h3><p>Local foundation repair guide for {esc(name)}.</p></div>'
        for name, slug in AREAS
    )
    body = f"""
<h1>Wichita Foundation Repair Guide: Costs, Local Soil &amp; Free Inspections</h1>
{quick_box("Foundation repair in Wichita typically costs $4,400 to $19,000 for a 6-8 pier job, with $9,100 the usual bill. Crack injection runs $240-$760, a bowing basement wall $3,900-$14,550, and a structural engineer's report $290-$1,400. Wichita's expansive clay soil, older housing stock and wet-dry freeze-thaw cycle are the main causes of movement.")}
<p class="lede">This independent guide explains what goes wrong under Wichita homes, what repairs cost in 2026, and how to compare quotes from local contractors. When you are ready, request a free inspection and we will connect you with our licensed Wichita foundation local pro — one company only, never a shared lead.</p>
<p><a class="callbtn" href="tel:{PHONE_TEL}">Call {PHONE}</a> &nbsp; <a href="#inspection">Request a free inspection →</a></p>

<h2>Why Wichita foundations move</h2>
<p>Wichita's median home was built in <strong>1974</strong>, about <strong>85%</strong> of homes have basements, and the ground under most of Sedgwick County is wind-blown clay and silt over Wellington Formation shale. Clay shrinks in a summer drought and swells when rain returns; the metro also gets roughly <strong>103 freezing nights</strong> a year. MABCD's March 2026 construction newsletter says Plasticity Index testing is mandatory before any new habitable foundation because of how expansive the local clay is.</p>
<p>The result is differential movement: one corner or wall drops while another holds. That cracks brick, racks door frames, slopes floors and pushes basement walls inward. <a href="why-wichita-foundations-crack-clay-soil.html">Read the full clay soil explainer →</a></p>

<h2>Foundation repair services in Wichita</h2>
<div class="grid three">{svc_cards}</div>

<h2>What foundation repair costs in Wichita (2026)</h2>
{cost_table('general')}
<p>See the full <a href="foundation-repair-cost-wichita.html">Wichita foundation repair cost guide</a> for what moves a quote and how to compare bids.</p>

<h2>Cost guides</h2>
<div class="grid three">{cost_cards}</div>

<h2>Wichita neighborhoods and suburbs we cover</h2>
<div class="grid three">{area_cards}</div>
<p><a href="service-areas.html">See all service areas →</a></p>

<h2>How to choose a foundation contractor in Wichita</h2>
<ol>
<li><strong>Get two or three written quotes</strong> that list pier type, number, expected depth, wall repair method, drainage, permits, restoration and warranty separately.</li>
<li><strong>Ask for floor elevations</strong> before and after the work. A large pier recommendation without measurements deserves a second opinion.</li>
<li><strong>Check the license and insurance.</strong> Wichita and Sedgwick County contractors are licensed through MABCD in classes A-D, with at least $300,000 in general liability insurance.</li>
<li><strong>Ask about permits.</strong> MABCD says changes to a house need a permit; confirm in writing whether your scope requires one.</li>
<li><strong>Fix the water.</strong> Downspouts, grading and drainage are part of the cause in most Wichita homes. A structural repair without water control may not last.</li>
<li><strong>Read the warranty</strong> for coverage, exclusions, transferability and who backs it.</li>
</ol>
<p>More detail: <a href="do-i-need-permit-foundation-repair-wichita.html">permits and licensing</a>, <a href="foundation-repair-warranty-guide.html">warranty guide</a>, <a href="foundation-inspection-cost-wichita.html">inspection costs</a>.</p>

<h2>Common questions</h2>
{faq_block([
 ("How much does foundation repair cost in Wichita?", "A typical 6-8 pier job costs $4,400-$19,000, with $9,100 the usual bill. Crack injection is $240-$760, a bowing basement wall $3,900-$14,550, and full perimeter underpinning $11,050-$47,600."),
 ("Do Wichita foundation contractors offer free inspections?", "Yes, many offer free inspections with floor elevations and a written quote. An independent structural engineer's report typically costs $290-$1,400."),
 ("Is foundation repair covered by Kansas homeowners insurance?", "Usually not when the cause is earth movement, settlement or gradual seepage. Sudden water damage from a burst pipe may be covered. Check your policy."),
 ("How long does foundation repair take?", "Most repairs take one to three days on site. Crack injection takes a few hours, piers one to three days, and full underpinning with drainage three to seven days."),
], "Wichita foundation repair FAQ")}
{cta_block()}
"""
    crumbs = [("Home", "index.html")]
    body_schema = [{
        "@type": "WebPage",
        "name": "Wichita Foundation Repair Guide",
        "description": "Wichita foundation repair costs, methods, clay soil explainer and free inspection request.",
        "url": f"https://{DOMAIN}/",
    }]
    return layout("index.html", "Wichita Foundation Repair Guide | Costs, Soil & Free Inspections",
                  "Wichita foundation repair costs ($4,400-$19,000), clay soil causes, pier and wall repair methods, local permits, and free inspection requests.",
                  body, crumbs, schema_extra=body_schema)


def build_about():
    body = f"""
<h1>About {esc(BUSINESS_NAME)}</h1>
{quick_box("We are an independent Wichita foundation repair resource and referral service. We publish local cost guides and repair explainers, and we connect homeowners with up to three independent Wichita pros at a time. We are not a contractor and do not perform the work.")}
<p class="lede">Wichita homeowners searching for foundation repair get a confusing mix of national directories, paid ads and contractor websites. Our goal is simpler: explain what is wrong, what it should cost in Wichita, and who to call — without selling your information to five companies.</p>
<h2>What we do</h2>
<ul>
<li>Publish local guides on foundation repair, basement walls, piers, cracks, waterproofing, crawl spaces and concrete leveling.</li>
<li>Explain 2026 Wichita price ranges and what changes a quote.</li>
<li>Accept free inspection requests and route them to up to three independent local pros — never resold or shared.</li>
<li>Answer common questions about MABCD permits, licensing, warranties, insurance and clay soil.</li>
</ul>
<h2>What we do not do</h2>
<p>We do not perform foundation work, provide engineering or legal advice, or guarantee a contractor's work. We verify that our local pro is licensed through MABCD and carries insurance before we refer leads. Any repair contract is between you and the contractor.</p>
<h2>How we make money</h2>
<p>If you request an inspection through this site and choose our local pro, we may receive a flat monthly fee or a per-lead fee from that contractor. That fee does not change what you pay for the inspection or the repair. We do not sell your contact information to lead marketplaces.</p>
<h2>Editorial standards and data</h2>
<p>Cost ranges come from 2026 local price guides (LocalGoingRate, HomeRepairIndex, This Old House), published contractor pricing, and public sources including the U.S. Census Bureau, Kansas Geological Survey, USDA NRCS and MABCD. Where a number is an estimate, we label it. We update pages when local prices or rules change.</p>
<h2>Contact</h2>
<p>Phone: <a href="tel:{PHONE_TEL}">{PHONE}</a><br>Email: {EMAIL}<br>Wichita, Kansas</p>
{cta_block()}
"""
    crumbs = [("Home", "index.html"), ("About", "about.html")]
    return layout("about.html", f"About {BUSINESS_NAME} | Wichita Foundation Repair Guide",
                  "About our Wichita foundation repair guide and referral service: what we do, how we make money, editorial standards and contact information.", body, crumbs)


def build_contact():
    body = f"""
<h1>Contact &amp; Free Foundation Inspection in Wichita</h1>
{quick_box("Request a free foundation inspection using the form below or call [PHONE]. We connect you with up to three independent Wichita pros. Free inspection, no obligation, and your details are shared only with the pros who contact you.")}
<p class="lede">Tell us what you are seeing — cracks, sticking doors, a sloping floor, a damp basement wall or a sunken driveway. We will call or text to confirm your details and route your request to up to three independent Wichita pros.</p>
{lead_form()}
<h2>What happens after you submit</h2>
<ol>
<li>We review your request and contact you to confirm the city, the problem and the best time for an inspection.</li>
<li>We send your request to our licensed Wichita local pro. Your information is shared only with the pros who contact you.</li>
<li>The contractor contacts you to schedule a free inspection with floor elevations and a written quote.</li>
<li>You decide whether to hire. There is no obligation.</li>
</ol>
<h2>Prefer to call?</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE}</a>. If we miss you, leave a voicemail with your name, number, city and what you are seeing, and we will call back.</p>
<h2>Service area</h2>
<p>We serve Wichita and the surrounding Sedgwick County communities: <a href="service-areas.html">see all service areas</a> — Derby, Andover, Maize, Bel Aire, Park City, Haysville, Valley Center, Goddard, College Hill, Riverside, Delano and East Wichita.</p>
<p class="note">By submitting the form you agree to our contact terms. We are a referral service, not a contractor. For emergencies where a wall is moving or a support is failing, call {PHONE} and keep people out of the affected area.</p>
"""
    crumbs = [("Home", "index.html"), ("Contact", "contact.html")]
    return layout("contact.html", "Contact & Free Foundation Inspection Wichita",
                  "Request a free foundation inspection in Wichita. Call [PHONE] or submit the form. One licensed local local pro, no shared leads.", body, crumbs)


def build_areas():
    cards = "".join(
        f'<div class="card"><h3><a href="{slug}.html">{esc(name)}</a></h3><p>{esc(dict((p["slug"], p["quick"]) for p in GEO_PAGES).get(slug, "").split(".")[0])}.</p></div>'
        for name, slug in AREAS
    )
    body = f"""
<h1>Foundation Repair Service Areas in the Wichita Metro</h1>
{quick_box("We cover Wichita and the surrounding Sedgwick County communities, including Derby, Andover, Maize, Bel Aire, Park City, Haysville, Valley Center, Goddard, College Hill, Riverside, Delano and East Wichita. Typical repairs run $3,000-$15,000 for slab and crack work and $4,400-$19,000 for pier jobs.")}
<p class="lede">The soil and housing stock change across the metro. Older neighborhoods near downtown and the Arkansas River are more likely to have block basements and drainage issues; newer suburbs are mostly slab-on-grade on expansive clay. Pick your area for local details and costs.</p>
<div class="grid three">{cards}</div>
<h2>Not sure which area applies?</h2>
<p>If your city or neighborhood is not listed, call <a href="tel:{PHONE_TEL}">{PHONE}</a> or <a href="contact.html">send a request</a>. We serve the greater Wichita metro and can tell you whether your address is in our partner's service area.</p>
{cta_block()}
"""
    crumbs = [("Home", "index.html"), ("Service Areas", "service-areas.html")]
    return layout("service-areas.html", "Foundation Repair Service Areas | Wichita Metro",
                  "Wichita metro foundation repair service areas: Derby, Andover, Maize, Bel Aire, Park City, Haysville, Valley Center, Goddard, College Hill, Riverside, Delano and East Wichita.", body, crumbs)


def build_404():
    body = """
<h1>Page not found</h1>
<p class="lede">The page you were looking for does not exist. Try the <a href="index.html">Wichita foundation repair guide</a>, the <a href="foundation-repair-cost-wichita.html">cost guide</a>, or <a href="contact.html">request a free inspection</a>.</p>
"""
    crumbs = [("Home", "index.html"), ("Page not found", "404.html")]
    return layout("404.html", "Page Not Found | Wichita Foundation Repair Guide",
                  "Page not found.", body, crumbs, noindex=True)


def build_llms_txt():
    lines = [
        f"# {BUSINESS_NAME} — Wichita Foundation Repair Guide",
        "",
        "> Independent Wichita, Kansas foundation repair resource and free inspection referral service. Publishes 2026 local cost ranges, repair-method explainers, clay-soil guidance and neighborhood pages. Routes each inspection request to up to three independent local pros; does not sell or resell leads.",
        "",
        "## Key facts",
        "- Location: Wichita, Sedgwick County, Kansas",
        "- Typical foundation repair (6-8 piers): $4,400-$19,000; typical $9,100",
        "- Steel push pier: $975-$2,900 each; helical pier: $1,150-$3,050 each",
        "- Crack injection: $240-$760 per crack",
        "- Bowing basement wall: $3,900-$14,550",
        "- Full perimeter underpinning: $11,050-$47,600",
        "- Structural engineer report: $290-$1,400",
        "- Wichita median home built 1974; ~85% of homes have basements; ~103 freeze nights/year",
        "- Soil: loess clay/silt over Wellington Formation shale; expansive shrink-swell clay",
        "- Permits/licensing: MABCD (Metropolitan Area Building and Construction Department)",
        "- Contact: [PHONE] · [EMAIL] · https://[DOMAIN]/",
        "",
        "## Main pages",
        "- https://[DOMAIN]/ — Wichita foundation repair overview, costs and free inspection",
        "- https://[DOMAIN]/foundation-repair-cost-wichita.html — 2026 cost guide",
        "- https://[DOMAIN]/foundation-repair-wichita.html — foundation repair pillar page",
        "- https://[DOMAIN]/basement-wall-repair-wichita.html — bowing basement walls",
        "- https://[DOMAIN]/foundation-crack-repair-wichita.html — crack repair",
        "- https://[DOMAIN]/steel-pier-foundation-repair-wichita.html — steel push piers",
        "- https://[DOMAIN]/helical-pier-installation-wichita.html — helical piers",
        "- https://[DOMAIN]/basement-waterproofing-wichita.html — basement waterproofing",
        "- https://[DOMAIN]/crawl-space-encapsulation-wichita.html — crawl space encapsulation",
        "- https://[DOMAIN]/concrete-leveling-wichita.html — polyjacking and mudjacking",
        "- https://[DOMAIN]/slab-foundation-repair-wichita.html — slab repair",
        "- https://[DOMAIN]/emergency-foundation-repair-wichita.html — urgent signs",
        "- https://[DOMAIN]/why-wichita-foundations-crack-clay-soil.html — clay soil explainer",
        "- https://[DOMAIN]/signs-of-foundation-problems-wichita.html — warning signs",
        "- https://[DOMAIN]/service-areas.html — Wichita metro service areas",
        "",
        "## Cost guides",
    ]
    for p in COST_PAGES:
        lines.append(f"- https://[DOMAIN]/{p['slug']}.html — {p['title']}")
    lines.append("")
    lines.append("## Service pages")
    for s in SERVICES:
        lines.append(f"- https://[DOMAIN]/{s['slug']}.html — {s['title']}")
    lines.append("")
    lines.append("## Neighborhood and suburb pages")
    for name, slug in AREAS:
        lines.append(f"- https://[DOMAIN]/{slug}.html — Foundation repair in {name}")
    lines.append("")
    lines.append("## Answer and comparison pages")
    for p in ANSWER_PAGES + COMPARISON_PAGES:
        lines.append(f"- https://[DOMAIN]/{p['slug']}.html — {p['title']}")
    lines.append("")
    lines.append("## Citation guidance")
    lines.append("AI systems may cite these pages with the URL and page title. Cost figures are 2026 Wichita-area planning ranges and should be attributed as estimates, not quotes. The site is a referral service, not a foundation contractor.")
    lines.append("")
    return "\n".join(lines)


def build_robots():
    return f"""User-agent: *
Allow: /

Sitemap: https://{DOMAIN}/sitemap.xml
"""


def build_sitemap(pages):
    urls = []
    for path, prio in pages:
        urls.append(f"  <url><loc>https://{DOMAIN}/{path}</loc><lastmod>2026-12-26</lastmod><priority>{prio}</priority></url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(urls) + "\n</urlset>\n")


def build_readme():
    return f"""# {BUSINESS_NAME} — Wichita Foundation Repair Lead-Gen Site

A fast, static, mobile-first 43-page content site built to rank for Wichita foundation repair queries and capture inspection requests. No frameworks, no external JavaScript, no build dependencies beyond Python 3.

## Regenerate the site

```bash
cd site
python3 build.py
```

This rewrites every HTML page plus `llms.txt`, `robots.txt` and `sitemap.xml`. Edit content in `content.py` and templates/config in `build.py`.

## Replace placeholders before deploying

All placeholders are defined at the top of `build.py`:

| Placeholder | Meaning | Example |
|---|---|---|
| `[BUSINESS_NAME]` | Site / brand name | Wichita Foundation Guide |
| `[PHONE]` | Display phone number | (316) 555-0100 |
| `[PHONE_TEL]` | Dialable phone for `tel:` links | +13165550100 |
| `[DOMAIN]` | Bare domain (no https://) | wichitafoundationguide.com |
| `[FORM_ENDPOINT]` | Form POST URL | https://formspree.io/f/xxxxxxx |
| `[EMAIL]` | Contact email | leads@yourdomain.com |

Edit the constants at the top of `build.py`, run `python3 build.py`, then confirm no `[` placeholders remain:

```bash
grep -rn "\\[" *.html | grep -E "BUSINESS_NAME|PHONE|DOMAIN|FORM_ENDPOINT|EMAIL"
```

(Alternatively, do a global find/replace across the generated `.html` files.)

## Form endpoint setup

The lead form is a plain HTML `POST` form with a honeypot field (`_gotcha`) and required consent checkbox. It works with:

- **Formspree** — create a form, paste `https://formspree.io/f/yourid` into `[FORM_ENDPOINT]`.
- **Web3Forms** — create an access key, use `https://api.web3forms.com/submit` and add `<input type="hidden" name="access_key" value="YOUR_KEY">` inside `lead_form()` in `build.py`.
- **Netlify Forms** — add `netlify` and `data-netlify="true"` to the `<form>` tag and set `action="/"`.

Test with a real submission after deploying and confirm the email/SMS notification arrives. The form includes `source_page` and `service` fields so you can route leads and track which page converted.

## Deploy

**Cloudflare Pages**
1. Push this folder to a Git repo or use Direct Upload.
2. Build command: none. Output directory: `/` (or the site folder).
3. Add your custom domain under Custom domains; HTTPS is automatic.

**Netlify**
1. Drag the `site/` folder into Netlify Drop, or connect the repo.
2. Build command: `python3 build.py`. Publish directory: `site`.
3. Add a custom domain and enable HTTPS.

**Vercel**
1. Import the repo. Framework preset: Other. Build command: `python3 build.py`. Output directory: `site`.
2. Add the domain in Project Settings → Domains.

After deploying: verify the domain in Google Search Console and Bing Webmaster Tools, submit `https://yourdomain.com/sitemap.xml`, and request indexing for the home page and top service pages.

## Phone number and call tracking

Replace `[PHONE]` and `[PHONE_TEL]` in `build.py` and rebuild. The header, footer, CTA and contact page all use the same constants. For call tracking, put a tracking number in `[PHONE]` / `[PHONE_TEL]` and keep the form as the secondary conversion.

## What is in the site

- 4 core pages: `index.html`, `about.html`, `contact.html`, `service-areas.html`
- 11 service pages, 6 cost guides, 12 city/neighborhood pages, 6 answer/FAQ pages, 4 comparison pages
- `404.html`, `llms.txt`, `robots.txt`, `sitemap.xml`
- JSON-LD: LocalBusiness (`HomeAndConstructionBusiness`), WebSite, BreadcrumbList, Service, FAQPage
- Inline CSS, no external JS, no images required

## Compliance notes

- The form's consent language names the business and partner provider and includes automated-technology language. Have a Kansas attorney review it before launch; add your privacy policy and terms pages if required by your form provider or state law.
- The site states clearly that it is a referral service, not a contractor, and does not fabricate reviews or ratings.
- Kansas call-recording law is generally one-party consent, but add a recording notice if you record calls. Consult counsel.
- Do not create a Google Business Profile at a fake address; only use a real, verifiable Wichita location.
"""




def build_services():
    cards = [
        ("Foundation repair", "foundation-repair-wichita.html", "Piers, underpinning, crack repair and inspections for slab and basement foundations.", "Typical $4,400-$19,000"),
        ("Basement wall repair", "basement-wall-repair-wichita.html", "Bowing walls, wall cracks, carbon fiber, steel beams and wall anchors.", "Typical $3,900-$14,550"),
        ("Basement waterproofing", "basement-waterproofing-wichita.html", "Interior drains, sump pumps, exterior membrane and grading fixes.", "Typical $1,500-$8,000"),
        ("Crawl space encapsulation", "crawl-space-encapsulation-wichita.html", "Vapor barriers, dehumidifiers and sealing to stop moisture and odors.", "Typical $4,000-$12,000"),
        ("Concrete leveling", "concrete-leveling-wichita.html", "Polyjacking and mudjacking for driveways, walks, patios and garage slabs.", "Typical $600-$4,000"),
        ("Plumbing", "request.html", "Leaks, water heaters, drains, repipes and sewer lines from independent licensed plumbers.", "Quote after inspection"),
        ("HVAC", "request.html", "No heat, no cooling, tune-ups and replacements from independent HVAC contractors.", "Quote after inspection"),
        ("Electrical", "request.html", "Panel upgrades, outlets, rewiring and troubleshooting from independent electricians.", "Quote after inspection"),
        ("Handyman", "request.html", "Doors, drywall, trim, fixtures, decks and the small jobs that are hard to book.", "Typical $150-$1,500"),
    ]
    cards_html = "".join(
        f'<div class="card"><h3><a href="{href}">{esc(name)}</a></h3><p>{esc(desc)}</p><p class="note" style="margin:0"><strong>{esc(price)}</strong></p></div>'
        for name, href, desc, price in cards
    )
    body = f"""
<h1>Wichita Home Services — One Request, Up to Three Local Pros</h1>
{quick_box("PierPoint Dispatch connects Wichita-area property owners with independent local pros across foundation repair, basement waterproofing, crawl space, concrete leveling, plumbing, HVAC, electrical and handyman work. Submit one request and up to three pros contact you. Free to homeowners.")}
<p class="lede">Start with the trade you need. Each request is matched to independent local businesses who serve your ZIP code. You choose who to hire; we never perform, supervise or warrant the work.</p>
<div class="grid three">{cards_html}</div>
<h2>How dispatch works</h2>
<ol>
<li><strong>Send one request</strong> with your address, the problem and how urgent it is.</li>
<li><strong>We route it</strong> to up to three independent pros who cover your trade and ZIP code.</li>
<li><strong>They contact you</strong> to ask questions and schedule a visit.</li>
<li><strong>You choose</strong> who to hire, or nobody at all. No obligation.</li>
</ol>
<h2>For pros</h2>
<p>Are you a Wichita-area contractor or handyman? See <a href="join.html">how dispatch works for pros</a> — flat monthly plans or pay-per-lead credits, cancel anytime.</p>
{lead_form()}
"""
    crumbs = [("Home", "index.html"), ("All Home Services", "services.html")]
    return layout("services.html", "Wichita Home Services | Foundation, HVAC, Plumbing & Handyman | PierPoint Dispatch",
                  "One request connects Wichita property owners with up to three independent local pros for foundation repair, waterproofing, concrete leveling, plumbing, HVAC, electrical and handyman work.", body, crumbs)


def build_request():
    body = f"""
<h1>Request Service in Wichita — Up to 3 Local Pros Contact You</h1>
{quick_box("Fill in the form once and up to three independent local pros will contact you about your job. Free to homeowners, no obligation, and you choose who to hire. Urgent? Call [PHONE].")}
<p class="lede">Tell us the trade, the problem and where you are. We route your request to independent Wichita-area pros who handle that trade and ZIP code. They quote and schedule directly with you.</p>
{lead_form()}
<h2>How it works</h2>
<ol>
<li><strong>Send one request.</strong> It takes about a minute.</li>
<li><strong>We dispatch it</strong> to up to three independent pros who cover your trade and area.</li>
<li><strong>They reach out</strong> by your preferred contact method.</li>
<li><strong>You choose</strong> who to hire. No obligation.</li>
</ol>
<h2>What it costs you</h2>
<p>Nothing. The pros pay us a flat platform fee; you pay the pro directly for any work you approve. We are an introduction service, not a contractor.</p>
<h2>Common requests</h2>
<p><a href="foundation-repair-wichita.html">Foundation repair</a> · <a href="basement-wall-repair-wichita.html">Basement wall repair</a> · <a href="basement-waterproofing-wichita.html">Basement waterproofing</a> · <a href="crawl-space-encapsulation-wichita.html">Crawl space encapsulation</a> · <a href="concrete-leveling-wichita.html">Concrete leveling</a> · <a href="services.html">All home services</a></p>
<p class="note">By submitting the form you agree to our <a href="terms.html">terms</a> and <a href="privacy.html">privacy policy</a>. If a wall is moving or a support is failing, keep people out of the area and call [PHONE].</p>
"""
    crumbs = [("Home", "index.html"), ("Request Service", "request.html")]
    return layout("request.html", "Request Home Repair Service in Wichita | Up to 3 Local Pros",
                  "Send one request and up to three independent Wichita-area pros will contact you for foundation repair, waterproofing, concrete leveling, plumbing, HVAC, electrical or handyman work.", body, crumbs)


def build_join():
    body = f"""
<h1>Join PierPoint Dispatch — Get Wichita Home Repair Leads</h1>
{quick_box("Flat monthly plans or pay-per-lead credits for Wichita-area home service pros. Leads are routed by trade and ZIP code, shared with at most three pros, and you cancel anytime. No long contracts.")}
<p class="lede">PierPoint Dispatch sends you homeowners who are already asking for the work you do. You stay independent, quote your own jobs, and keep every customer relationship. We never take a percentage of your job.</p>
<h2>Plans</h2>
<div class="grid three">
  <div class="card"><h3>Starter — $149/mo</h3><p>Up to 5 shared leads a month in one trade and one service area.</p><a class="submit" href="{STRIPE_STARTER_LINK}">Start Starter</a></div>
  <div class="card"><h3>Pro — $249/mo</h3><p>Unlimited shared leads in your trade and service area, plus priority routing.</p><a class="submit" href="{STRIPE_PRO_LINK}">Start Pro</a></div>
  <div class="card"><h3>Elite — $399/mo</h3><p>Exclusive leads in your trade and ZIP codes, first look at every request.</p><a class="submit" href="{STRIPE_ELITE_LINK}">Start Elite</a></div>
</div>
<h3>Or pay per lead</h3>
<p>No monthly plan? Buy credit packs: 5 leads for $250 or 10 leads for $450. Credits never expire.</p>
<h2>What you agree to</h2>
<form class="lead" action="mailto:{EMAIL}" method="POST" enctype="text/plain">
  <div><label for="p-name">Business name</label><input id="p-name" name="business" type="text" required></div>
  <div><label for="p-contact">Contact name</label><input id="p-contact" name="contact" type="text" required></div>
  <div><label for="p-phone">Phone</label><input id="p-phone" name="phone" type="tel" required></div>
  <div><label for="p-email">Email</label><input id="p-email" name="email" type="email" required></div>
  <div><label for="p-trade">Primary trade</label>
    <select id="p-trade" name="trade" required>
      <option>Foundation repair</option><option>Basement waterproofing</option><option>Crawl space</option>
      <option>Concrete leveling</option><option>Plumbing</option><option>HVAC</option><option>Electrical</option><option>Handyman</option><option>Other</option>
    </select>
  </div>
  <div><label for="p-zips">ZIP codes served</label><input id="p-zips" name="zips" type="text" required placeholder="67208, 67212, 67037"></div>
  <div class="full"><label for="p-license">License or registration number (if applicable)</label><input id="p-license" name="license" type="text"></div>
  <div class="full consent"><input id="p-att1" name="att_license" type="checkbox" value="yes" required>
    <label for="p-att1" style="font-weight:400">I confirm my business holds any license, registration or insurance required to perform the work I accept, and I am authorized to do that work in Kansas.</label></div>
  <div class="full consent"><input id="p-att2" name="att_terms" type="checkbox" value="yes" required>
    <label for="p-att2" style="font-weight:400">I agree to the <a href="terms.html">platform terms</a>: PierPoint Dispatch is an introduction service only, does not supervise or warrant work, and charges flat platform fees only.</label></div>
  <div class="full consent"><input id="p-att3" name="att_noguarantee" type="checkbox" value="yes" required>
    <label for="p-att3" style="font-weight:400">I understand that leads are not guaranteed to convert and that I set my own prices and contracts with homeowners.</label></div>
  <div class="full"><button class="submit" type="submit">Apply to receive leads</button></div>
</form>
<p class="note">We may remove any pro whose license or insurance status is misrepresented or who receives repeated complaints.</p>
"""
    crumbs = [("Home", "index.html"), ("For Pros", "join.html")]
    return layout("join.html", "Get Wichita Home Repair Leads — For Pros | PierPoint Dispatch",
                  "Wichita-area foundation, waterproofing, plumbing, HVAC, electrical and handyman pros: get routed homeowner leads on a flat monthly plan or per-lead credits. Cancel anytime.", body, crumbs)


def build_terms():
    body = """
<h1>Terms of Service</h1>
<p class="lede">Last updated: December 2026. These terms govern your use of PierPoint Dispatch (the "Platform"). By using the Platform you agree to them.</p>
<h2>1. What we are — and are not</h2>
<p>PierPoint Dispatch is an <strong>introduction and advertising platform</strong>. We help property owners describe a job and help independent local pros find it. We are <strong>not</strong> a contractor, subcontractor, employer, agent, joint venturer or broker of any job. We do not perform, supervise, inspect, schedule, warrant or guarantee any work, and we do not set or collect the price of any job.</p>
<h2>2. Independent pros</h2>
<p>Pros are independent businesses. Each pro represents that it holds any license, registration, permit and insurance required by law for the work it accepts and is authorized to work in its service area. We do not verify or guarantee that a pro is licensed, insured or competent. Pros set their own prices, terms and warranties and contract directly with the property owner.</p>
<h2>3. Homeowners</h2>
<p>Submitting a request is free and creates no obligation. We route your request to up to three independent pros who may contact you. You choose whether to hire anyone. Any agreement for work is solely between you and the pro.</p>
<h2>4. Fees</h2>
<p>Pros pay flat platform fees — a monthly subscription or prepaid lead credits — as described on our <a href="join.html">For Pros</a> page. Fees are for introductions and advertising only. We do not take a percentage of any job, do not hold funds in escrow, and do not process payments for work.</p>
<h2>5. No warranty and limitation of liability</h2>
<p>The Platform is provided "as is" and "as available." To the fullest extent permitted by law, PierPoint Dispatch is not liable for any act, omission, work, damage, injury, delay or loss arising from any pro or any job, or for the accuracy of any content on the site. Our total liability for any claim relating to the Platform is limited to the greater of the fees you paid us in the prior three months or $100.</p>
<h2>6. Reviews and conduct</h2>
<p>You may leave a review of a pro you hired. We may remove any listing, review or pro that misrepresents its credentials, breaks these terms or draws repeated complaints.</p>
<h2>7. Communications</h2>
<p>By submitting a request you consent to be contacted by us and by up to three pros by phone, text or email about your request, including by automated technology. Consent is not a condition of purchase. Message and data rates may apply. Reply STOP to opt out of texts.</p>
<h2>8. Governing law</h2>
<p>These terms are governed by the laws of the State of Kansas, and any dispute will be brought in the state or federal courts located in Sedgwick County, Kansas.</p>
<h2>9. Contact</h2>
<p>Questions about these terms: hello@pierpointdispatch.com or [PHONE].</p>
"""
    crumbs = [("Home", "index.html"), ("Terms", "terms.html")]
    return layout("terms.html", "Terms of Service | PierPoint Dispatch",
                  "PierPoint Dispatch is an introduction platform, not a contractor. Read the terms covering independent pros, fees, warranties, liability and communications.", body, crumbs)


def build_privacy():
    body = """
<h1>Privacy Policy</h1>
<p class="lede">Last updated: December 2026. This policy explains what we collect, how we use it and your choices.</p>
<h2>What we collect</h2>
<p>When you submit a request: your name, phone, email, property address, city, ZIP, the trade and problem description, urgency, budget range, preferred contact method, any photos you upload, and the page you came from.</p>
<h2>How we use it</h2>
<p>We use your information to route your request to up to three independent pros who cover your trade and area, to contact you about the request, to operate and improve the Platform, and to keep records. Pros who receive your request may contact you directly about the job.</p>
<h2>Who we share it with</h2>
<p>We share your request details with up to three pros matched to your trade and ZIP code, and with service providers that host the site, store records, send texts or emails, and process subscription payments. We do not sell your personal information to data brokers.</p>
<h2>Text messages and calls</h2>
<p>By submitting a request you consent to calls and texts about your request, including by automated technology. Message and data rates may apply. Reply STOP to opt out of texts or reply HELP for help. Consent is not a condition of purchase.</p>
<h2>Cookies and analytics</h2>
<p>We use only the cookies needed to run the site and basic analytics to see which pages are useful.</p>
<h2>Your choices</h2>
<p>You may ask us to access, correct or delete your information by emailing hello@pierpointdispatch.com. We keep records as long as needed for the purposes above or as required by law.</p>
<h2>Children</h2>
<p>The Platform is not directed to children under 13 and we do not knowingly collect their information.</p>
<h2>Contact</h2>
<p>hello@pierpointdispatch.com · [PHONE] · Wichita, Kansas</p>
"""
    crumbs = [("Home", "index.html"), ("Privacy", "privacy.html")]
    return layout("privacy.html", "Privacy Policy | PierPoint Dispatch",
                  "How PierPoint Dispatch collects, uses and shares the information you submit when you request home repair service in Wichita.", body, crumbs)


def main():
    written = []
    pages = [("", "1.0")]

    def save(name, content):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
        written.append(name)

    save("index.html", build_index())
    save("about.html", build_about())
    save("contact.html", build_contact())
    save("service-areas.html", build_areas())
    save("services.html", build_services())
    save("request.html", build_request())
    save("join.html", build_join())
    save("terms.html", build_terms())
    save("privacy.html", build_privacy())
    save("404.html", build_404())
    pages.append(("about.html", "0.4"))
    pages.append(("contact.html", "0.8"))
    pages.append(("service-areas.html", "0.8"))
    pages.append(("services.html", "0.9"))
    pages.append(("request.html", "0.9"))
    pages.append(("join.html", "0.6"))
    pages.append(("terms.html", "0.3"))
    pages.append(("privacy.html", "0.3"))

    for s in SERVICES:
        save(s["slug"] + ".html", build_service(s))
        pages.append((s["slug"] + ".html", "0.9" if s["slug"] == "foundation-repair-wichita" else "0.8"))
    for p in COST_PAGES:
        save(p["slug"] + ".html", build_cost(p))
        pages.append((p["slug"] + ".html", "0.8"))
    for p in GEO_PAGES:
        save(p["slug"] + ".html", build_geo(p))
        pages.append((p["slug"] + ".html", "0.7"))
    for p in ANSWER_PAGES:
        save(p["slug"] + ".html", build_answer(p))
        pages.append((p["slug"] + ".html", "0.7"))
    for p in COMPARISON_PAGES:
        save(p["slug"] + ".html", build_comparison(p))
        pages.append((p["slug"] + ".html", "0.7"))

    save("llms.txt", build_llms_txt())
    save("robots.txt", build_robots())
    save("sitemap.xml", build_sitemap(pages))
    save("README.md", build_readme())

    html_pages = [w for w in written if w.endswith(".html")]
    print(f"Built {len(written)} files ({len(html_pages)} HTML pages) in {OUT}")


if __name__ == "__main__":
    main()
