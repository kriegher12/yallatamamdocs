"""Generates the secondary pages (legal notice, privacy, thank-you, 404) from one shell.
Run: python scripts/build_pages.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "public"
SITE = "https://www.yallatamamdocs.com"

SHELL = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Yalla Tamam Documents Clearing</title>
<meta name="description" content="{desc}">
{canonical}<meta name="robots" content="{robots}">
<meta name="theme-color" content="#022441">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/icon-32.png">
<link rel="apple-touch-icon" href="/assets/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Raleway:wght@700;800&family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="/" aria-label="Yalla Tamam Documents Clearing home"><img src="/assets/logo.png" alt="Yalla Tamam Documents Clearing" width="476" height="130"></a>
    <nav aria-label="Main">
      <ul class="menu" id="menu">
        <li><a href="/#home">Home</a></li>
        <li><a href="/#about">About Us</a></li>
        <li><a href="/#services">Services</a></li>
        <li><a href="/#pricing">Packages</a></li>
        <li><a href="/#contact">Contact</a></li>
      </ul>
    </nav>
    <div class="nav-cta">
      <a class="btn btn-navy call" href="tel:+971544943146">+971 54 494 3146</a>
      <button class="menu-toggle" aria-controls="menu" aria-expanded="false" aria-label="Open menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    </div>
  </div>
</header>
<main id="main">
<div class="page-hero">
  <div class="wrap">
    <a class="back" href="/">&larr; Back to home</a>
    <h1>{h1}</h1>
  </div>
</div>
<div class="wrap prose">
{body}
</div>
</main>
<footer class="site-footer">
  <div class="wrap foot">
    <div>
      <a class="logo-box" href="/"><img src="/assets/logo.png" alt="Yalla Tamam Documents Clearing" width="476" height="130" loading="lazy"></a>
      <p>Yalla Tamam Documents Clearing: your trusted partner for business setup, visas, tax, accounting and government paperwork in the UAE.</p>
    </div>
    <div>
      <h3>Contact</h3>
      <ul>
        <li>Dubai, United Arab Emirates</li>
        <li>Phone: <a href="tel:+971544943146">+971 54 494 3146</a></li>
        <li>Email: <a href="mailto:pro@yallatamamdocs.com">pro@yallatamamdocs.com</a></li>
      </ul>
    </div>
    <div>
      <h3>Navigation</h3>
      <ul>
        <li><a href="/#home">Home</a></li>
        <li><a href="/#about">About Us</a></li>
        <li><a href="/#services">Services</a></li>
        <li><a href="/#pricing">Packages</a></li>
        <li><a href="/#contact">Contact</a></li>
        <li><a href="/legal-notice/">Legal Notice</a></li>
        <li><a href="/privacy/">Privacy Policy</a></li>
      </ul>
    </div>
    <div>
      <h3>Connect</h3>
      <ul>
        <li><a href="https://wa.me/971544943146" target="_blank" rel="noopener">WhatsApp</a></li>
        <li><a href="tel:+971544943146">Call us</a></li>
        <li><a href="mailto:pro@yallatamamdocs.com">Email us</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap foot-bottom">
    <span>&copy; <span data-year>2026</span> Yalla Tamam Documents Clearing. All rights reserved.</span>
    <span>Fast. Reliable. Done correctly.</span>
  </div>
</footer>
<script src="/main.js" defer></script>
</body>
</html>
"""

CONTACT_CARD = """<div class="info-card">
  <p><strong>Yalla Tamam Documents Clearing</strong></p>
  <p>Dubai, United Arab Emirates</p>
  <p>Phone / WhatsApp: <a href="tel:+971544943146">+971 54 494 3146</a></p>
  <p>Email: <a href="mailto:pro@yallatamamdocs.com">pro@yallatamamdocs.com</a></p>
  <p>Website: <a href="https://www.yallatamamdocs.com/">www.yallatamamdocs.com</a></p>
</div>"""

LEGAL = f"""<h2 style="margin-top:0">Company information</h2>
{CONTACT_CARD}
<h2>Responsible person</h2>
<p>Numan Khalid, PRO &amp; Business Setup Consultant</p>
<h2>Nature of services</h2>
<p>Yalla Tamam Documents Clearing provides document clearing, PRO and business setup support services. We prepare and submit applications on behalf of our clients. Final decisions on licenses, visas, approvals and all other applications rest solely with the relevant UAE government authorities and free zones.</p>
<h2>Fees</h2>
<p>Quotations separate our service fees from government fees. Government fees are set by the relevant authorities and may change without notice.</p>
<h2>Liability for content</h2>
<p>The information on this website is provided for general guidance only and does not constitute legal advice. Regulations in the UAE change frequently. While we take care to keep this website accurate and up to date, we cannot guarantee that all content is complete or current. Please contact us for advice on your specific situation.</p>
<h2>Liability for links</h2>
<p>This website may contain links to external websites, such as WhatsApp or government portals. We have no control over their content and accept no responsibility for it.</p>
<h2>Copyright</h2>
<p>The content, design and logo on this website are the property of Yalla Tamam Documents Clearing unless stated otherwise. Photography is used under the Pexels license. Reproduction without written permission is not permitted.</p>
"""

PRIVACY = f"""<p class="meta">Last updated: 8 December 2026</p>
<p>This privacy policy explains how Yalla Tamam Documents Clearing ("we", "us") collects, uses and protects your personal data when you visit www.yallatamamdocs.com or contact us about our services. We handle personal data in line with the UAE Federal Decree-Law No. 45 of 2021 on the Protection of Personal Data.</p>

<h2>1. Who is responsible for your data</h2>
{CONTACT_CARD}

<h2>2. What data we collect</h2>
<h3>When you use our contact or appointment forms</h3>
<p>Our forms collect the details you enter: your name, email address, phone or WhatsApp number, the service you are interested in, your preferred appointment date and time and any message you write. When you press send, these details are placed into a WhatsApp message to our consultant; nothing is stored on this website. We use this information only to answer your enquiry and arrange your consultation.</p>
<h3>When you contact us by WhatsApp, phone or email</h3>
<p>We receive your phone number or email address and the content of your messages. Messages sent through WhatsApp are also processed by WhatsApp (Meta) under its own privacy policy.</p>
<h3>When you become a client</h3>
<p>To process licenses, visas, attestations and other applications, we need copies of documents such as passports, visas, Emirates ID, photos, certificates and company documents. We use these only to complete the services you request and submit them only to the relevant authorities, free zones, banks or service partners involved in your application.</p>
<h3>When you browse this website</h3>
<p>Our hosting provider automatically records technical data such as your IP address, browser type, the pages you visit and the time of your visit in server logs. This is needed to deliver the website securely and is not used to identify you. This website does not use advertising or tracking cookies.</p>

<h2>3. Why we use your data</h2>
<ul>
  <li>To respond to your enquiries and schedule consultations</li>
  <li>To prepare quotations and deliver the services you request</li>
  <li>To meet our legal and regulatory obligations</li>
  <li>To keep this website secure and working properly</li>
</ul>
<p>We do not sell your personal data, and we do not use it for unrelated marketing without your consent.</p>

<h2>4. Who we share it with</h2>
<p>We only share your data where it is needed to provide our services or required by law, for example with UAE government departments, free zone authorities, banks, translators, notaries and typing centres handling your application. This website is hosted by Cloudflare, Inc., which processes server logs on our behalf. Fonts are loaded from Google Fonts, which receives your IP address when the page loads.</p>

<h2>5. How long we keep it</h2>
<p>Enquiries that do not lead to an engagement are deleted within 12 months. Client records are kept for as long as needed to provide our services and to meet legal record-keeping requirements, after which they are securely deleted.</p>

<h2>6. How we protect it</h2>
<p>We use encrypted connections (HTTPS) for this website and limit access to your documents to the people working on your file.</p>

<h2>7. Your rights</h2>
<p>You can ask us to tell you what personal data we hold about you, correct it, delete it, or restrict or object to its use. You can also withdraw consent you have given at any time. To make a request, email <a href="mailto:pro@yallatamamdocs.com">pro@yallatamamdocs.com</a>. We will respond within 30 days.</p>

<h2>8. Changes to this policy</h2>
<p>We may update this policy from time to time. The current version is always available on this page.</p>
"""

THANKS = """<h2 style="margin-top:0">We've received your message.</h2>
<p>Thank you for contacting Yalla Tamam Documents Clearing. Our consultant will get back to you shortly, usually on the same working day.</p>
<p>Need a faster answer? Message us directly on WhatsApp.</p>
<p style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px">
  <a class="btn btn-green" href="https://wa.me/971544943146" target="_blank" rel="noopener">Chat on WhatsApp</a>
  <a class="btn btn-outline" href="/">Back to home</a>
</p>"""

NOTFOUND = """<h2 style="margin-top:0">This page doesn't exist.</h2>
<p>The page you were looking for may have moved. Head back to the homepage or contact us directly.</p>
<p style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px">
  <a class="btn btn-navy" href="/">Go to homepage</a>
  <a class="btn btn-outline" href="/#contact">Contact us</a>
</p>"""

PAGES = [
    ("legal-notice/index.html", "Legal Notice", "Legal Notice", "Legal notice and company information for Yalla Tamam Documents Clearing, Dubai, UAE.", LEGAL, "/legal-notice/", "index, follow"),
    ("privacy/index.html", "Privacy Policy", "Privacy Policy", "How Yalla Tamam Documents Clearing collects, uses and protects your personal data.", PRIVACY, "/privacy/", "index, follow"),
    ("404.html", "Page Not Found", "Page not found", "Page not found.", NOTFOUND, None, "noindex"),
]

for path, title, h1, desc, body, canon, robots in PAGES:
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    canonical = f'<link rel="canonical" href="{SITE}{canon}">\n' if canon else ""
    out.write_text(SHELL.format(title=title, h1=h1, desc=desc, body=body, canonical=canonical, robots=robots), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))
