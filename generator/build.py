# -*- coding: utf-8 -*-
"""Static site generator for Artlify.  python3 build.py [netlify|preview]"""
import os, sys, json, shutil, hashlib, html
from urllib.parse import quote
from content import SITE, SERVICES, AUDIENCES, PROCESS, WHY, ENGAGEMENTS, IMPACT, FAQS, AUTHOR, CATEGORIES, PROJECTS, PROJ, HIGHLIGHTS, TESTIMONIALS, LOGOS, OFFERS, OFFERS_SEASON, FREE_RESOURCES, PRODUCTS, ADS_KIT

MODE = sys.argv[1] if len(sys.argv) > 1 else "netlify"
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "dist" if MODE == "netlify" else "preview")
BASE = SITE["url"].rstrip("/")
E = lambda s: html.escape(str(s), quote=True)

COL = {"orange": ("var(--orange)", False), "gold": ("var(--gold)", False), "sage": ("var(--sage)", False),
       "peach": ("var(--peach)", False), "lemon": ("var(--lemon)", False), "teal": ("var(--teal)", True),
       "lpeach": ("var(--lpeach)", False), "cream": ("var(--paper)", False), "ink": ("var(--ink)", True)}
ICON_EXT = {"pen": "svg", "bolt": "svg"}

def sha(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()[:8]

class Page:
    def __init__(self, path):
        self.path = path  # e.g. "/" or "/services/paid-ads/"
        self.depth = 0 if path == "/" else path.strip("/").count("/") + 1
    def href(self, target):
        """link to a site path (with optional ?query / #hash)"""
        if target.startswith(("http", "mailto:", "#")): return target
        q = ""
        for sep in ("?", "#"):
            if sep in target:
                target, rest = target.split(sep, 1); q = sep + rest; break
        if MODE == "netlify": return target + q
        rel = "../" * self.depth
        if target.endswith("/"): return rel + target.lstrip("/") + "index.html" + q
        return rel + target.lstrip("/") + q
    def asset(self, a):
        return self.href("/assets/" + a)

def icon(p, name, cls="ic", style=""):
    url = p.asset(f"icons/{name}.{ICON_EXT.get(name, 'png')}")
    return f'<span class="{cls}" style="{style}" aria-hidden="true"><i style="--m:url({url})"></i></span>'

BRANDMARK = '<svg viewBox="0 0 300 323" aria-hidden="true"><path d="M100 96V46a46 46 0 0 1 92 0v50z" fill="#DF8919"/><path d="M45 187v-46.5a47.5 47.5 0 0 1 95 0V187zM155 187v-46.5a47.5 47.5 0 0 1 95 0V187z" fill="#F0B83D"/><path d="M7 216h17C34 282 88 312 150 312s116-30 126-96h17" fill="none" stroke="currentColor" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def logo(p, dark=False):
    return f'<a href="{p.href("/")}" class="logo" aria-label="Artlify home"><span style="color:{"#F1EAD8" if dark else "#1C1913"}">{BRANDMARK}</span><span><b>Artlify</b><small>Marketing Agency</small></span></a>'

def org_schema():
    same = [u for u in (SITE["instagram"], SITE["linkedin"]) if u]
    o = {"@type": "Organization", "@id": BASE + "/#organization", "name": SITE["name"], "alternateName": SITE["legal_name"],
         "url": BASE + "/", "logo": {"@type": "ImageObject", "url": BASE + "/assets/img/icon-512.png", "width": 512, "height": 512},
         "image": BASE + "/assets/img/og-image.jpg", "description": SITE["description"], "foundingDate": SITE["founded"],
         "areaServed": "Worldwide",
         "founder": {"@type": "Person", "@id": BASE + "/#author", "name": AUTHOR["name"], "sameAs": AUTHOR["same_as"]},
         "knowsAbout": [s["name"] for s in SERVICES] + ["E-commerce marketing", "Shopify marketing", "Meta ads for e-commerce", "Email marketing for e-commerce"],
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Marketing services", "itemListElement": [
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f'{BASE}/services/{s["slug"]}/'}} for s in SERVICES]}}
    if same: o["sameAs"] = same
    if SITE["email"] or SITE.get("phone"):
        cp = {"@type": "ContactPoint", "contactType": "sales", "availableLanguage": ["English"]}
        if SITE["email"]: cp["email"] = SITE["email"]
        if SITE.get("phone"): cp["telephone"] = SITE["phone"]
        o["contactPoint"] = cp
    return o

def crumbs_schema(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}

def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def crumbs_html(p, items):
    parts = []
    for i, (n, u) in enumerate(items):
        if i: parts.append('<span aria-hidden="true">/</span>')
        parts.append(f'<a href="{p.href(u)}">{E(n)}</a>' if i < len(items) - 1 else f'<span aria-current="page">{E(n)}</span>')
    return f'<nav class="crumbs" aria-label="Breadcrumb">{"".join(parts)}</nav>'

def header(p, active):
    def a(label, url, key):
        return f'<a href="{p.href(url)}"{" class=\"on\" aria-current=\"page\"" if key == active else ""}>{label}</a>'
    drop = "".join(f'<a href="{p.href("/services/" + s["slug"] + "/")}">{icon(p, s["icon"], style="--bgc:" + COL[s["color"]][0] + (";--fgc:var(--cream)" if COL[s["color"]][1] else ""))}{E(s["name"])}</a>' for s in SERVICES)
    subs = "".join(f'<a href="{p.href("/services/" + s["slug"] + "/")}">{E(s["short"])}</a>' for s in SERVICES)
    ritem = lambda url, ic, col, label, sub: f'<a href="{p.href(url)}">{icon(p, ic, style="--bgc:" + COL[col][0] + (";--fgc:var(--cream)" if COL[col][1] else ""))}<span>{E(label)}<small>{E(sub)}</small></span></a>'
    rlinks = [("/blog/", "pen", "sage", "Blog", "Practical marketing guides")]
    if FREE_RESOURCES: rlinks.append(("/resources/free/", "bulb", "lemon", "Free resources", "Guides and templates, free"))
    if PRODUCTS: rlinks.append(("/resources/paid/", "cart", "peach", "Paid resources", "Kits to grow your brand yourself"))
    rdrop = "".join(ritem(*r) for r in rlinks)
    rsubs = "".join(f'<a href="{p.href(u)}">{E(l)}</a>' for u, _, _, l, _ in rlinks)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap nav">{logo(p)}
<nav aria-label="Main"><ul class="menu">
<li>{a("About Us", "/about/", "about")}</li>
<li><a href="{p.href("/services/")}"{' class="on"' if active == "services" else ""} aria-haspopup="true">Services <span class="caret" aria-hidden="true"></span></a><div class="drop">{drop}<a class="all" href="{p.href("/services/")}">All services →</a></div></li>
<li>{a("Work", "/work/", "work")}</li>
<li><a href="{p.href("/blog/")}"{' class="on"' if active in ("blog", "resources") else ""} aria-haspopup="true">Resources <span class="caret" aria-hidden="true"></span></a><div class="drop one">{rdrop}</div></li>
{f'<li><a class="offer-tag" href="{p.href("/offers/")}"><i aria-hidden="true"></i>Offers</a></li>' if OFFERS else ""}
</ul></nav>
<a href="{p.href("/work-with-us/")}" class="btn b-or desk">Work With Us <span class="arr">→</span></a>
<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><i></i><i></i></button>
</div></header>
<nav class="mnav" id="mnav" aria-label="Mobile">
<a href="{p.href("/about/")}" style="background:var(--peach)">About Us <span>→</span></a>
<a href="{p.href("/services/")}" style="background:var(--lemon)">Services <span>→</span></a>
<div class="subs">{subs}</div>
<a href="{p.href("/work/")}" style="background:var(--sage)">Work <span>→</span></a>
<a href="{p.href("/blog/")}" style="background:var(--lpeach)">Resources <span>→</span></a>
<div class="subs">{rsubs}</div>
{f'<a href="{p.href("/offers/")}" style="background:var(--orange)">{E(OFFERS_SEASON.rsplit(" ",1)[0])} offers <span>→</span></a>' if OFFERS else ""}
<a href="{p.href("/work-with-us/")}" style="background:var(--ink);color:var(--cream)">Work With Us <span>→</span></a>
</nav>'''

SOC = {
 "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>',
 "li": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4V21H3zM9.5 9.75h3.8v1.6h.06c.53-1 1.84-2.06 3.79-2.06 4.05 0 4.8 2.67 4.8 6.13V21h-4v-4.98c0-1.19-.02-2.72-1.66-2.72-1.66 0-1.92 1.3-1.92 2.63V21h-4z"/></svg>',
 "em": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2zm0 18.15c-1.48 0-2.93-.4-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.25 8.25 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24 4.54 0 8.24 3.7 8.24 8.24 0 4.55-3.7 8.24-8.24 8.24zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.12-.17.25-.64.81-.78.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.51.11-.11.25-.29.37-.43.13-.15.17-.25.25-.42.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.08.14-1.18-.06-.11-.22-.17-.47-.29z"/></svg>',
}

def footer(p):
    ig = SITE["instagram"] or "#"; li = SITE["linkedin"] or SITE.get("founder_linkedin") or "#"
    em = ("mailto:" + SITE["email"]) if SITE["email"] else p.href("/work-with-us/")
    ext = lambda u: ' target="_blank" rel="noopener"' if u.startswith("http") else ""
    svc = "".join(f'<a href="{p.href("/services/" + s["slug"] + "/")}">{E(s["name"])}</a>' for s in SERVICES[:6])
    ph = SITE.get("phone", ""); wa = "https://wa.me/" + ph.lstrip("+") if ph else ""
    wa_icon = f'<a href="{wa}" target="_blank" rel="noopener" aria-label="Chat with Artlify on WhatsApp">{SOC["wa"]}</a>' if ph else ""
    phone_line = (f'<p class="f-contact">Call or WhatsApp: <a href="tel:{ph}">{E(SITE["phone_display"])}</a><br>Email: <a href="mailto:{E(SITE["email"])}">{E(SITE["email"])}</a></p>') if ph else ""
    wa_float = (f'<a class="wa-float" href="{wa}?text=' + quote("Hi Artlify, I'd like to talk about growing my business.") + f'" target="_blank" rel="noopener" aria-label="Chat with Artlify on WhatsApp">{SOC["wa"]}</a>') if ph else ""
    return f'''<footer class="ftr"><div class="wrap">
<div class="f-cta">
<span class="eyebrow" style="color:#B3A894">Let’s grow together</span>
<h2>Ready to be <span class="c-le">impossible to ignore?</span></h2>
<p class="lead">Tell us about your brand and goals. We’ll come back with ideas, a plan and the right next step — no pressure, no templates.</p>
<div class="cta-row dark" style="background:none"><a href="{p.href("/work-with-us/")}" class="btn b-le" style="border-color:var(--lemon)">Work With Us <span class="arr">→</span></a><a href="{p.href("/services/")}" class="btn b-gh">Explore Services <span class="arr">→</span></a></div>
<a class="badge" href="{p.href("/work-with-us/")}" aria-label="Start a project"><svg viewBox="0 0 200 200" aria-hidden="true"><defs><path id="fc" d="M100,100 m-80,0 a80,80 0 1,1 160,0 a80,80 0 1,1 -160,0"/></defs><circle cx="100" cy="100" r="98" fill="#DF8919"/><text font-family="Garute, sans-serif" font-weight="600" font-size="13" fill="#1C1913"><textPath href="#fc" textLength="498" lengthAdjust="spacing">WORK WITH ARTLIFY ✦ WORK WITH ARTLIFY ✦</textPath></text></svg><b>↗</b></a>
</div>
<div class="f-grid">
<div class="f-brand">{logo(p, True)}<p>A full-service e-commerce marketing agency. Social media, content, launches, ads, email and funnels for product brands.</p>
<div class="socials"><a href="{ig}"{ext(ig)} aria-label="Artlify on Instagram">{SOC["ig"]}</a><a href="{li}"{ext(li)} aria-label="Artlify on LinkedIn">{SOC["li"]}</a><a href="{em}" aria-label="Email Artlify">{SOC["em"]}</a>{wa_icon}</div>{phone_line}</div>
<div class="f-col big"><h4>Explore</h4><a href="{p.href("/about/")}">About</a><a href="{p.href("/services/")}">Services</a><a href="{p.href("/work/")}">Work</a><a href="{p.href("/blog/")}">Blog</a>{f'<a href="{p.href("/offers/")}">Offers</a>' if OFFERS else ""}<a href="{p.href("/work-with-us/")}">Contact</a></div>
<div class="f-col sm"><h4>Services</h4>{svc}<a href="{p.href("/services/")}">All services →</a></div>
<div class="f-col sm"><h4>Studio</h4><a href="{p.href("/work-with-us/")}">Work With Us</a><a href="{p.href("/faq/")}">FAQ</a><a href="{p.href("/terms/")}">Terms &amp; Conditions</a><a href="{p.href("/privacy/")}">Privacy Policy</a></div>
</div>
<div class="f-word" aria-hidden="true">{"".join(f"<span>{c}</span>" for c in "Artlify")}</div>
</div>
<div class="wrap f-bot"><span>© 2026 Artlify Agency. All rights reserved.</span><nav aria-label="Legal"><a href="{p.href("/terms/")}">Terms &amp; Conditions</a><a href="{p.href("/privacy/")}">Privacy Policy</a><a href="#" id="toTop">Back to top ↑</a></nav></div>
</footer>
{wa_float}'''

PAGES = []  # (path, priority, indexable)


GA_REGIONS = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE","IS","LI","NO","GB","CH"]
META_PIXEL_ID = "1884259046155360"

def meta_pixel():
    return ("<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};"
            "if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;"
            "s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');"
            f"fbq('init','{META_PIXEL_ID}');fbq('track','PageView');if(location.pathname.indexOf('/call-booked')===0)fbq('track','Schedule');"
            "document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*=\"buy.stripe.com\"]');if(a&&window.fbq)fbq('track','InitiateCheckout');});</script>\n"
            f'<noscript><img height="1" width="1" style="display:none" alt="" src="https://www.facebook.com/tr?id={META_PIXEL_ID}&ev=PageView&noscript=1"></noscript>')

def ga_head():
    gid = SITE.get("ga_id")
    if not gid or MODE != "netlify": return ""
    return (f'<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script>\n'
            "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
            "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500,region:" + json.dumps(GA_REGIONS) + "});"
            "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});"
            "try{var c=localStorage.getItem('artlify_consent');if(c)gtag('consent','update',{analytics_storage:c});}catch(e){}"
            f"gtag('js',new Date());gtag('config','{gid}');</script>" + gtm_head())

def gtm_head():
    t = SITE.get("gtm_id")
    if not t or MODE != "netlify": return ""
    return ("\n<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
            "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
            f"j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{t}');</script>")

def gtm_body():
    t = SITE.get("gtm_id")
    if not t or MODE != "netlify": return ""
    return f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={t}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n'

def consent_banner():
    if not SITE.get("ga_id") or MODE != "netlify": return ""
    return ('<div class="cookie" id="cookie" role="region" aria-label="Cookie choices" hidden><p>We use analytics cookies to understand how visitors use this site. '
            '<a href="/privacy/">Privacy policy</a></p><div class="cookie-b"><button type="button" class="btn" data-consent="denied">Decline</button>'
            '<button type="button" class="btn b-ink" data-consent="granted">Accept</button></div></div>')

GEO_NG = "<script>/*geo-ng*/(function(){try{var m='';try{m=localStorage.getItem('artlify_market')||''}catch(e){}if(/[?&]market=intl/.test(location.search)){try{localStorage.setItem('artlify_market','intl')}catch(e){}return}if(m==='intl')return;var tz=(Intl.DateTimeFormat().resolvedOptions().timeZone||'');if(m==='ng'||tz==='Africa/Lagos'){location.replace('/ng'+location.pathname+location.search+location.hash)}}catch(e){}})();</script>"
GEO_NG_PATHS = {"/resources/paid/meta-ads-profit-kit/"}

def write(path, title, desc, body, active="", schema=None, og_type="website", noindex=False, priority="0.7", preload_img=None, lastmod=None):
    p = Page(path)
    css_v = sha(os.path.join(ROOT, "src/assets/site.css")); js_v = sha(os.path.join(ROOT, "src/assets/site.js"))
    url = BASE + path
    graph = [{"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": SITE["name"], "publisher": {"@id": BASE + "/#organization"}, "inLanguage": "en"},
             org_schema()] + (schema or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    pre = f'<link rel="preload" as="image" href="{p.asset(preload_img)}" fetchpriority="high">' if preload_img else ""
    doc = f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">{GEO_NG if path in GEO_NG_PATHS else ""}
<meta name="robots" content="{"noindex, follow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1"}">
<meta name="theme-color" content="#F1EAD8">
<meta name="author" content="{E(AUTHOR["name"]) if og_type == "article" else "Artlify Agency"}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Artlify">
<meta property="og:locale" content="en_GB">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/img/og-image.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Artlify — marketing that makes brands grow">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{BASE}/assets/img/og-image.jpg">
<link rel="icon" href="{p.href("/favicon.ico")}" sizes="48x48">
<link rel="icon" type="image/png" sizes="96x96" href="{p.asset("img/favicon-96.png")}">
<link rel="apple-touch-icon" href="{p.href("/apple-touch-icon.png")}">
<link rel="manifest" href="{p.href("/site.webmanifest")}">
<link rel="alternate" type="application/rss+xml" title="Artlify Blog" href="{BASE}/blog/feed.xml">
<link rel="preload" href="{p.asset("fonts/lost-sarafin.woff2")}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p.asset("fonts/garute-400.woff2")}" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="stylesheet" href="{p.asset("site.css")}?v={css_v}">
<script type="application/ld+json">{ld}</script>
{ga_head()}
{meta_pixel()}
</head>
<body>
{gtm_body()}{header(p, active)}
<main id="main">
{body(p)}
</main>
{footer(p)}
{consent_banner()}
<script src="{p.asset("site.js")}?v={js_v}" defer></script>
<script src="https://widgets.leadconnectorhq.com/loader.js" data-resources-url="https://widgets.leadconnectorhq.com/chat-widget/loader.js" data-widget-id="6b236d2d6eba4d2befe00173"></script>
</body>
</html>
'''
    fp = os.path.join(OUT, path.strip("/"), "index.html") if path != "/404" else os.path.join(OUT, "404.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(doc)
    if not noindex and path != "/404": PAGES.append((path, priority, lastmod or SITE["updated"]))

def img(p, name, alt, cls="", w=1400, h=933, eager=False, sizes="(max-width: 1000px) 100vw, 50vw"):
    return (f'<img class="{cls}" src="{p.asset(f"img/{name}-1400.webp")}" srcset="{p.asset(f"img/{name}-720.webp")} 720w, {p.asset(f"img/{name}-1400.webp")} 1400w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}" {"fetchpriority=\"high\"" if eager else "loading=\"lazy\""} decoding="async">')

from PIL import Image as _I
_SH = {n: _I.open(os.path.join(ROOT, f"src/assets/img/shape-{n}.webp")).size for n in range(1, 9)}
def shape(p, n, alt="", cls="", w=None):
    sw, sh = _SH[n]
    return f'<img class="{cls}" src="{p.asset(f"img/shape-{n}.webp")}" alt="{alt}" width="{sw}" height="{sh}" loading="lazy" decoding="async">'

def colstyle(c):
    bg, dk = COL[c]; return f'--bg:{bg}', dk

def svc_card(p, s, wide=False, tag="h3"):
    st, dk = colstyle(s["color"])
    return (f'<a href="{p.href("/services/" + s["slug"] + "/")}" class="svc rv{" wide" if wide else ""}{" dk" if dk else ""}" style="{st}">'
            f'{icon(p, s["icon"])}<span class="go" aria-hidden="true">→</span><{tag}>{E(s["name"])}</{tag}><p>{E(s["card"])}</p></a>')

def faq_html(faqs):
    return "".join(f'<details class="qa"{" open" if i == 0 else ""}><summary>{E(q)}<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>{E(a)}</p></div></details>' for i, (q, a) in enumerate(faqs))

def stats_html():
    return "".join(f'<div class="stat rv d{i}"><div class="v">{v}</div><div class="lb">{E(l)}</div></div>' for i, (v, l) in enumerate(IMPACT))

def band(p, h, btn="Work With Us", url="/work-with-us/"):
    return f'<section class="s dark" style="padding:clamp(60px,8vw,100px) 0"><div class="wrap band"><h2 class="rv">{h}</h2><a href="{p.href(url)}" class="btn b-le rv d1" style="border-color:var(--lemon)">{btn} <span class="arr">→</span></a></div></section>'

def phero(p, eyebrow, h1, leads, crumbs, decos=(6, 3, 7)):
    d = "".join(f'<span class="deco z{i+1}" aria-hidden="true">{shape(p, n)}</span>' for i, n in enumerate(decos))
    ls = "".join(f'<p class="lead rv d2">{l}</p>' for l in leads)
    return f'<section class="ph">{d}<div class="wrap">{crumbs_html(p, crumbs)}<span class="pill rv"><i></i>{eyebrow}</span><h1 class="rv d1">{h1}</h1>{ls}</div></section>'


# =================================================================== PROOF
_WI = {}
def wimg(p, name, alt, cls="", eager=False, sizes="(max-width: 900px) 100vw, 50vw"):
    if name not in _WI:
        _WI[name] = _I.open(os.path.join(ROOT, f"src/assets/img/work/{name}.webp")).size
    w, h = _WI[name]
    return (f'<img class="{cls}" src="{p.asset(f"img/work/{name}.webp")}" width="{w}" height="{h}" alt="{E(alt)}" '
            f'{"fetchpriority=\"high\"" if eager else "loading=\"lazy\""} decoding="async" sizes="{sizes}">')

ALT = {"bella-shopify": "Bella Books Shopify dashboard showing NGN 123.77M in total sales, up 118%",
       "bella-before": "Bella Books Instagram profile before: 43K followers",
       "bella-after": "Bella Books Instagram profile after: 86.2K followers",
       "bella-reel": "Instagram insights for a Bella Books campaign reel with 323,872 views",
       "onyi-meta-ads": "Meta Ads Manager results for Onyi Africa campaigns, with ROAS up to 20.08",
       "onyi-shopify": "Onyi Africa Shopify dashboard showing $20,663.15 in total sales from 162 orders",
       "onyi-omnisend": "Omnisend dashboard for Onyi Africa: $4,314.49 revenue, 85% from automations",
       "onyi-before": "Onyi Africa Instagram profile at 300 followers",
       "onyi-after": "Onyi Africa Instagram profile at 5,105 followers",
       "onyi-content": "Onyi Africa Instagram content grid",
       "sarah-after": "Coach for Success Instagram profile at 1,087 followers",
       "marlo-before": "Marlo Pets Instagram profile at 1,604 followers",
       "marlo-after": "Marlo Pets Instagram profile at 3,440 followers",
       "marlo-content": "Marlo Pets Instagram content grid",
       "cookery-content": "Let's Get Cookery illustrated Instagram content grid",
       "logo-coach-for-success": "Coach for Success logo"}

def stats_chips(stats):
    return "".join(f'<div class="pst"><b>{E(v)}</b><span>{E(l)}</span></div>' for v, l in stats)

def highlight_html(p, s):
    if s["slug"] not in HIGHLIGHTS: return ""
    slug, angle, imgs, idx = HIGHLIGHTS[s["slug"]]
    pr = PROJ[slug]
    pics = "".join(f'<figure>{wimg(p, n, ALT.get(n, pr["name"]))}{"<figcaption>" + ("Before" if i == 0 else "After") + "</figcaption>" if len(imgs) == 2 and "before" in imgs[0] else ""}</figure>' for i, n in enumerate(imgs))
    one = " one" if len(imgs) == 1 else ""
    return f'''<section class="s hlp-wrap"><div class="wrap hlp">
<div class="hlp-txt"><span class="eyebrow rv">Project highlight</span>
<h2 class="rv d1">{E(pr["name"])}</h2><p class="kind rv d1">{E(pr["kind"])} · {E(pr["tag"])}</p>
<p class="lead rv d2">{E(angle)}</p>
<div class="pstats rv d2">{stats_chips([pr["stats"][i] for i in idx if i < len(pr["stats"])])}</div>
<div class="cta-row rv d3"><a href="{p.href("/work/#" + slug)}" class="btn b-ink">Read the case study <span class="arr">&rarr;</span></a></div></div>
<div class="hlp-img{one} rv d2">{pics}</div>
</div></section>'''

def stars():
    return '<span class="stars" aria-label="5 out of 5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span>'

def testimonials_html(n=3):
    return "".join(f'<figure class="tc real rv d{i % 3}">{stars()}<blockquote><p>&ldquo;{E(q)}&rdquo;</p></blockquote><figcaption><b>Verified client review</b><span>{E(w)}</span></figcaption></figure>'
                   for i, (q, w) in enumerate(TESTIMONIALS[:n]))

def logos_html(p):
    tiles = "".join(f'<li class="lg">{wimg(p, n, a + " logo", sizes="200px")}</li>' for n, a in LOGOS)
    return f'<div class="logos-wrap"><p class="eyebrow">Trusted by brands like</p><ul class="logos">{tiles}</ul></div>'

def case_card(p, pr, i):
    bg = COL[pr["color"]][0]
    gal = "".join(f'<li>{wimg(p, n, ALT.get(n, pr["name"]), sizes="160px")}</li>' for n in pr["gallery"] if not n.startswith("logo"))
    st = f'<div class="pstats">{stats_chips(pr["stats"])}</div>' if pr["stats"] else ""
    return f'''<article class="case rv" id="{pr["slug"]}" data-cat="{pr["cats"]}">
<div class="case-cv" style="--bg:{bg}">{wimg(p, pr["cover"], ALT.get(pr["cover"], pr["name"]), sizes="(max-width: 900px) 100vw, 45vw")}</div>
<div class="case-bd"><span class="tag">{E(pr["tag"])}</span><h2>{E(pr["name"])}</h2><p class="kind">{E(pr["kind"])}</p>
<dl><dt>The challenge</dt><dd>{E(pr["challenge"])}</dd><dt>What we did</dt><dd>{E(pr["did"])}</dd></dl>
{st}{f'<ul class="gal">{gal}</ul>' if gal else ""}{f'<a class="btn b-ink vid-btn" href="https://www.youtube.com/watch?v={pr["video"]}" target="_blank" rel="noopener">&#9654; Watch Bella Oloha&rsquo;s video testimonial</a>' if pr.get("video") else ""}</div></article>'''

# =================================================================== HOME
def home(p):
    spans = [True, False, False, False, False, False, True, False, False, False]
    svc = "".join(svc_card(p, s, w) for s, w in zip(SERVICES, spans))
    tabs = "".join(f'<button class="tab" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">For {E(n)}</button>' for i, (k, n, w, c, t) in enumerate(AUDIENCES))
    shapes_for = {"launch": 2, "grow": 6, "scale": 8}
    panels = "".join(f'''<div class="panel" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i == 0 else " hidden"}>
<div class="l"><h3>{E(n)}</h3><p>{E(t)}</p><div><a href="{p.href("/work-with-us/")}" class="btn b-ink">Book a free call <span class="arr">→</span></a></div></div>
<div class="r" style="--bg:{COL[c][0]};{"color:var(--cream)" if COL[c][1] else ""}">{shape(p, shapes_for[k], cls="", w=360).replace('class=""', 'style="right:-6%;bottom:-8%"')}<span class="word">{w.replace(" ", "<br>")}</span></div></div>''' for i, (k, n, w, c, t) in enumerate(AUDIENCES))
    why = "".join(f'<div class="wy rv d{i}"><span class="n">{i+1}</span><h3>{E(h)}</h3><p>{E(t)}</p></div>' for i, (h, t) in enumerate(WHY))
    pcols = ["var(--peach)", "var(--lemon)", "var(--orange)", "var(--sage)", "var(--lpeach)"]
    proc = "".join(f'<div class="st rv d{i}" style="--bg:{pcols[i]}"><span class="k">0{i+1}</span><h3>{E(h)}</h3><p>{E(t)}</p></div>' for i, (h, t) in enumerate(PROCESS))
    ecol = [("var(--sage)", ""), ("var(--teal)", " f"), ("var(--lemon)", "")]
    eng = "".join(f'<div class="en rv d{i}{ecol[i][1]}" style="--bg:{ecol[i][0]}"><span class="k">{E(k)}</span><h3>{E(h)}</h3><p>{E(t)}</p></div>' for i, (k, h, t) in enumerate(ENGAGEMENTS))
    marq = "".join(f"<span>{E(s['short'])}</span>" for s in SERVICES) * 2
    ring = '<svg class="ring" viewBox="0 0 200 200" aria-hidden="true"><defs><path id="circ" d="M100,100 m-88,0 a88,88 0 1,1 176,0 a88,88 0 1,1 -176,0"/></defs><text font-family="Garute, sans-serif" font-weight="600" font-size="11" fill="#1C1913"><textPath href="#circ" textLength="548" lengthAdjust="spacing">ARTLIFY ✦ CONTENT ✦ SOCIAL ✦ ADS ✦ EMAIL ✦ LAUNCHES ✦ SALES ✦</textPath></text></svg>'
    obar = f'<a class="offer-bar" href="{p.href("/offers/")}"><b>{E(OFFERS_SEASON)} are live:</b> {E(" · ".join(o["deal"] for o in OFFERS))} <span class="arr">→</span></a>' if OFFERS else ""
    return obar + f'''
<section class="hero"><div class="wrap hero-grid">
<div>
<span class="pill rv"><i></i>E-commerce marketing agency</span>
<h1 class="rv d1">We get your products seen, wanted and <span class="hl" style="white-space:nowrap">sold out.</span></h1>
<p class="lead rv d2">Social media, content, ads and email for e-commerce brands, run as one system and built around your store.</p>
<div class="cta-row rv d3"><a href="{p.href("/work-with-us/")}" class="btn b-ink">Book a Free Call <span class="arr">→</span></a><a href="{p.href("/work/")}" class="btn b-or">See Our Results <span class="arr">→</span></a></div>
<p class="alt rv d4">Want to see the packages first? <a href="{p.href("/offers/")}" class="txtlink">View our offers <span>→</span></a></p>
</div>
<div class="stage rv d2">
<div class="arch">{img(p, "team-smiling", "The Artlify team celebrating a successful marketing campaign with a client", eager=True, sizes="(max-width: 1000px) 80vw, 420px")}</div>
<div class="float f-shape" style="width:24%;right:0;top:0">{shape(p, 6)}</div>
<div class="float f-shape" style="width:13%;left:6%;top:2%;animation-delay:-2s">{shape(p, 3)}</div>
<div class="float f-shape" style="width:20%;right:4%;bottom:-2%;animation-delay:-3s">{shape(p, 7)}</div>
<div class="float post" style="left:-2%;top:16%;transform:rotate(-5deg)" aria-hidden="true"><div class="pt"><span>{BRANDMARK}</span>Artlify</div><div class="bd" style="background:var(--lemon)"><b>New drop: shop the collection</b><em>Tap to shop</em></div><div class="ft">♥ ✦ ↗</div></div>
<div class="float growth" style="right:-3%;top:44%" aria-hidden="true"><div class="t"><span>Growth</span><span>↗</span></div><div class="bars"><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
<div class="float notif" style="left:2%;bottom:9%" aria-hidden="true"><span class="dot">{icon(p, "chat", cls="ic", style="background:none;width:100%;height:100%;--fgc:var(--cream)")}</span><span>New order · $148<small>just now · from Instagram</small></span></div>
<span class="chip" style="top:-2%;left:36%;background:var(--peach);transform:rotate(-4deg)">Social</span>
<span class="chip" style="top:30%;right:-5%;background:var(--sage);transform:rotate(5deg);animation-delay:-1.4s">Ads</span>
<span class="chip" style="bottom:-1%;left:40%;background:var(--paper);transform:rotate(-3deg);animation-delay:-2.6s">Email</span>
</div>
</div></section>

<div class="marq" aria-hidden="true"><div class="tr">{marq}</div></div>

<section class="s"><div class="wrap intro">
<div>
<span class="eyebrow rv">Why Artlify</span>
<h2 class="rv d1" style="margin-top:18px">Marketing built by people who <span class="c-or">sell products too.</span></h2>
<p class="big rv d2">We don’t just manage stores. We run one.</p>
<p class="rv">Artlify is a full-stack marketing agency for e-commerce brands. We also own Onyi Africa, a fashion brand we grew from 300 followers to $20K+ in sales with the same content, ads and email system we run for clients. Every strategy we sell, we’ve paid for with our own money first.</p>
<p class="rv">We learn your products, your customers and your margins, then build the content, ads, pages and email flows that turn attention into orders and first orders into repeat customers.</p>
<div class="cta-row rv" style="margin-top:28px"><a href="{p.href("/about/")}" class="btn">About Us <span class="arr">→</span></a></div>
</div>
<div class="seal rv d2" aria-hidden="true">{ring}<div class="disc"><p>Marketing that sells.</p></div>{shape(p, 6, cls="smile")}</div>
</div></section>

<section class="s" style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv">Our services</span><h2 class="rv d1">Everything your store needs. <span class="c-te">One team.</span></h2></div><p class="lead rv d2">From the content that gets you discovered to the email that brings customers back. Choose one service or combine them into a complete growth system.</p></div>
<div class="svc-grid">{svc}</div>
<div class="cta-row rv" style="margin-top:34px"><a href="{p.href("/services/")}" class="btn b-ink">Explore All Services <span class="arr">→</span></a></div>
</div></section>

<section class="s" style="background:var(--cream2)"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv">Who we work with</span><h2 class="rv d1">Built around <span class="c-or">your</span> growth.</h2></div><p class="lead rv d2">Wherever your store is today, we start from your numbers and build from there.</p></div>
<div class="tabs rv" role="tablist" aria-label="Who we work with">{tabs}</div>
{panels}
</div></section>

<section class="s dark" style="background:var(--teal)"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv" style="color:var(--lemon)">The Artlify difference</span><h2 class="rv d1">Strategic like an agency. <span class="c-le">Personal like a partner.</span></h2></div></div>
<div class="why">{why}</div>
</div></section>

<section class="s"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv">How we work</span><h2 class="rv d1">A clear process. <span class="c-or">Real momentum.</span></h2></div><a href="{p.href("/work-with-us/")}" class="btn b-ink rv d2">Start Your Project <span class="arr">→</span></a></div>
<div class="proc">{proc}</div>
</div></section>

<section class="s" style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv">Ways to work together</span><h2 class="rv d1">Support that fits <span class="c-te">your stage.</span></h2></div><p class="lead rv d2">Start with a launch or a set of email flows, a monthly retainer, or a full growth partnership. Retainers have a three-month minimum.</p></div>
<div class="eng">{eng}</div>
<div class="eng-foot rv"><p>Every engagement starts with understanding your goals.</p><a href="{p.href("/work-with-us/")}" class="btn b-le" style="border-color:var(--lemon)">Find Your Fit <span class="arr">→</span></a></div>
</div></section>

<section class="s" style="background:var(--lpeach)"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv">Client love</span><h2 class="rv d1">In their words.</h2></div><p class="lead rv d2">Real reviews from the brands we work with, all rated 5 stars.</p></div>
<div class="tg">{testimonials_html(3)}</div>
{logos_html(p)}
</div></section>

<section class="s impact"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv" style="color:var(--cream)">Our impact</span><h2 class="rv d1">Results that <span class="c-le">speak.</span></h2></div><p class="lead rv d2" style="color:#E3EDE6">What content, ads and email built around the product have done for the brands we work with.</p></div>
<div class="stats">{stats_html()}</div>
</div></section>

<section class="s feat"><span class="bgword" aria-hidden="true">Featured</span><div class="wrap feat-grid">
<div>
<span class="eyebrow rv">Featured work</span>
<h2 class="rv d1">Bella Books: from stalling sales to <span class="c-or">₦123M+.</span></h2>
<p class="lead rv d2">An online bookstore with ads that weren't converting and a store that couldn't track sales. We rebuilt the whole marketing system, from offers and pricing to Shopify, Meta ads and email.</p>
<div class="pstats rv d2" style="margin-top:26px">{stats_chips(PROJ["bella-books"]["stats"])}</div>
<div class="cta-row rv d3" style="margin-top:4px"><a href="{p.href("/work/#bella-books")}" class="btn b-ink">Read the Case Study <span class="arr">→</span></a><a href="{p.href("/work/")}" class="btn">View All Work</a></div>
<div class="meta-card rv d3"><dl>
<div><dt>Client</dt><dd>Bella Books, e-commerce bookstore</dd></div>
<div><dt>Services</dt><dd>Marketing Strategy · Meta Ads · Email · Social Media</dd></div>
<div><dt>The goal</dt><dd>Turn a struggling online store into a sales engine that can scale</dd></div>
<div><dt>The result</dt><dd>₦123.77M in sales from Dec 2025 to May 2026, up 118%, and 2× the Instagram audience</dd></div>
</dl></div>
</div>
<div class="phone-wrap rv d1"><span class="b1" aria-hidden="true"></span><span class="b2" aria-hidden="true">{shape(p, 6)}</span>
<div class="phone"><div class="screen"><span class="notch" aria-hidden="true"></span>
<button type="button" class="yt-facade" data-yt="-pIeQSBXqBU" aria-label="Play the video testimonial from Bella Oloha, founder of Bella Books">{wimg(p, "bella-video-poster", "Bella Oloha, founder of Bella Books, in her video testimonial showing a NGN 92M revenue dashboard", cls="shot", sizes="320px")}<span class="yt-play" aria-hidden="true"></span><span class="yt-label">Bella Oloha, founder &middot; 3:19</span></button>
</div></div><span class="sticker" aria-hidden="true"><b>86.2K</b>followers</span></div>
</div></section>

<section class="s" style="padding-top:0"><div class="wrap faq">
<div class="side"><span class="eyebrow">FAQ</span><h2 style="margin:18px 0 18px">Questions, <span class="c-or">answered.</span></h2><p class="lead">What brands ask us before we start.</p><div class="cta-row" style="margin-top:26px"><a href="{p.href("/faq/")}" class="btn">All FAQs <span class="arr">→</span></a></div></div>
<div>{faq_html(FAQS[:5])}</div>
</div></section>
'''

# =================================================================== SERVICES INDEX
def services_index(p):
    spans = [True, False, False, False, False, False, True, False, False, False]
    cards = "".join(svc_card(p, s, w, "h2") for s, w in zip(SERVICES, spans))
    return phero(p, "Our services", 'Full-stack e-commerce marketing, <span class="c-or">built around your store.</span>',
                 ["Choose a single service or combine several into one growth system. Every engagement is built around your products, your customers and your margins."],
                 [("Home", "/"), ("Services", "/services/")]) + f'''
<section class="s" style="padding-top:10px"><div class="wrap"><div class="svc-grid">{cards}</div></div></section>
<section class="s" style="background:var(--cream2)"><div class="wrap split">
<div><span class="eyebrow rv">Better together</span><h2 class="rv d1" style="margin:18px 0 20px">One team. <span class="c-te">Every channel.</span></h2>
<p class="lead rv d2">When content, ads, landing pages and email are planned together, each one makes the others work harder. Content gives your ads creative, ads grow your email list, and email turns first orders into repeat sales. One team, one plan, one report.</p>
<div class="cta-row rv d3" style="margin-top:28px"><a href="{p.href("/work-with-us/")}" class="btn b-or">Build My Growth System <span class="arr">→</span></a></div></div>
<div class="photo-frame rv d1">{img(p, "strategy-board", "Marketing strategy planning board with sticky notes", w=1400, h=2100)}</div>
</div></section>
''' + band(p, 'Not sure what you need? <span class="c-le">Let’s figure it out.</span>')

# =================================================================== SERVICE PAGE
def service_page(s):
    def body(p):
        st, dk = colstyle(s["color"])
        inc = "".join(f"<li>{E(x)}</li>" for x in s["included"])
        intro = "".join(f"<p>{E(x)}</p>" for x in s["intro"])
        tags = f'<div class="tagrow">{"".join(f"<span>{E(t)}</span>" for t in s["platforms"])}</div>' if s["platforms"] else ""
        others = [o for o in SERVICES if o["slug"] != s["slug"]]
        idx = SERVICES.index(s); rel = [others[(idx + k) % len(others)] for k in range(3)]
        relh = "".join(f'<a href="{p.href("/services/" + r["slug"] + "/")}" class="rel rv{" dk" if COL[r["color"]][1] else ""}" style="--bg:{COL[r["color"]][0]}">{icon(p, r["icon"])}<h3>{E(r["name"])}</h3><p style="font-size:15px">{E(r["card"])}</p></a>' for r in rel)
        cta = p.href("/work-with-us/?service=" + quote(s["name"]))
        audience = "".join(f'<li><strong>{E(n)}</strong> — {E(t.split(".")[0])}.</li>' for k, n, w, c, t in AUDIENCES)
        return f'''
<section class="ph"><span class="deco z1" aria-hidden="true">{shape(p, 6)}</span><div class="wrap sv-hero">
<div>{crumbs_html(p, [("Home", "/"), ("Services", "/services/"), (s["name"], f'/services/{s["slug"]}/')])}
<div class="rv" style="display:flex;align-items:center;gap:16px;margin-bottom:6px">{icon(p, s["icon"], style=st.replace("--bg", "--bgc") + (";--fgc:var(--cream)" if dk else ""))}<span class="pill"><i></i>{E(s["name"])}</span></div>
<h1 class="rv d1" style="font-size:clamp(42px,5.6vw,80px)">{E(s["h1"])}</h1>
<p class="lead rv d2">{E(s["meta"])}</p>
<div class="cta-row rv d3" style="margin-top:30px"><a href="{cta}" class="btn b-ink">Get a Proposal <span class="arr">→</span></a><a href="{p.href("/work/")}" class="btn">See Our Work <span class="arr">→</span></a></div>
</div>
<div class="sv-card rv d2{" dk" if dk else ""}" style="{st}"><h2>What’s included</h2><ul>{inc}</ul></div>
</div></section>
<section class="s" style="padding-top:10px"><div class="wrap sv-body">
<div><span class="eyebrow rv">Overview</span><h2 class="rv d1" style="margin-top:18px">{E(s["name"])}, the <span class="c-or">Artlify</span> way.</h2></div>
<div class="txt rv d2">{intro}{tags}</div>
</div></section>
{highlight_html(p, s)}
<section class="s" style="background:var(--cream2)"><div class="wrap sv-body">
<div><span class="eyebrow rv">Who it’s for</span><h2 class="rv d1" style="margin-top:18px">Made for product brands ready to grow.</h2></div>
<div class="txt rv d2"><ul class="prose" style="font-size:18px">{audience}</ul><p>Every {E(s["name"].lower())} engagement is personalised. We shape the scope, channels and deliverables around your store, never a fixed template.</p></div>
</div></section>
<section class="s"><div class="wrap faq">
<div class="side"><span class="eyebrow">FAQ</span><h2 style="margin:18px 0">{E(s["short"])} questions.</h2><div class="cta-row" style="margin-top:20px"><a href="{cta}" class="btn b-or">Ask Us Anything <span class="arr">→</span></a></div></div>
<div>{faq_html(s["faqs"])}</div>
</div></section>
<section class="s" style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv">Pairs well with</span><h2 class="rv d1">Related services</h2></div><a href="{p.href("/services/")}" class="btn rv d2">All Services <span class="arr">→</span></a></div>
<div class="related">{relh}</div>
</div></section>
''' + band(p, f'Ready to talk <span class="c-le">{E(s["short"].lower())}?</span>', "Get a Proposal", "/work-with-us/?service=" + quote(s["name"]))
    schema = [crumbs_schema([("Home", "/"), ("Services", "/services/"), (s["name"], f'/services/{s["slug"]}/')]),
              {"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["meta"], "url": f'{BASE}/services/{s["slug"]}/',
               "provider": {"@id": BASE + "/#organization"}, "areaServed": "Worldwide",
               "audience": {"@type": "Audience", "audienceType": "E-commerce and Shopify brands"}},
              faq_schema(s["faqs"])]
    write(f'/services/{s["slug"]}/', s["title"], s["meta"], body, "services", schema, priority="0.9")

# =================================================================== ABOUT
def about(p):
    vcols = ["var(--orange)", "var(--teal)", "var(--lemon)", "var(--sage)"]
    vals = [("Sociable.", "We build brands people want to talk to — and talk about."), ("Organised.", "Clear plans, clear timelines, clear reporting. Always."),
            ("Collaborative.", "Your knowledge plus our expertise. We build it together."), ("Fun.", "Good marketing has personality. So do we.")]
    vh = "".join(f'<div class="vl rv d{i}{" dk" if i == 1 else ""}" style="--bg:{vcols[i]}"><h3>{h}</h3><p>{t}</p></div>' for i, (h, t) in enumerate(vals))
    return phero(p, "About Artlify", 'A marketing agency with <span class="c-or">personality</span> — and a plan.',
                 ["Artlify is an e-commerce marketing agency. We help product brands get seen, get sales and grow, with content, ads and email built around their store."],
                 [("Home", "/"), ("About", "/about/")], decos=(2, 3, 5)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap split">
<div class="photo-frame rv">{img(p, "team-workshop", "The Artlify team in a collaborative marketing strategy workshop", w=1400, h=934)}</div>
<div><span class="eyebrow rv">Our story</span><h2 class="rv d1" style="margin:18px 0 22px">Marketing should feel like <span class="c-te">collaboration</span>, not a black box.</h2>
<p class="rv" style="font-size:18.5px;color:var(--ink2)">Artlify was founded on a simple belief: there is no one-size-fits-all approach to marketing. Every store has its own customers, products, margins and voice, so every store deserves a plan built for it.</p>
<p class="rv" style="font-size:18.5px;color:var(--ink2)">Our founder, Emmanuella Omeh, started out running social media and marketing for brands on Upwork, then built Onyi Africa, our own Adire fashion brand, to prove the system with our own money. Today Artlify works only with e-commerce brands, bringing content, social media, copywriting, paid ads, landing pages and email together under one roof, so your marketing works as one connected system.</p>
<p class="rv" style="font-size:18.5px;color:var(--ink2)">We’re all about fun, connection and collaboration — and about results you can actually measure.</p></div>
</div></section>
<section class="s" style="padding-top:0"><div class="wrap"><div class="mission rv"><span class="eyebrow" style="margin-bottom:18px">Our mission</span><p>To help independent product brands compete with the big ones, with marketing that is as organised as it is unforgettable, and numbers you can trust.</p></div></div></section>
<section class="s" style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv">What we value</span><h2 class="rv d1">The Artlify way.</h2></div></div>
<div class="vals">{vh}</div></div></section>
<section class="s" style="background:var(--cream2)"><div class="wrap split">
<div><span class="eyebrow rv">What we do</span><h2 class="rv d1" style="margin:18px 0 20px">Full-stack e-commerce marketing, <span class="c-or">one team.</span></h2>
<ul class="prose rv d2" style="font-size:18px">{"".join(f'<li><a href="{p.href("/services/" + s["slug"] + "/")}" style="text-decoration:underline;text-underline-offset:3px">{E(s["name"])}</a></li>' for s in SERVICES)}</ul></div>
<div class="photo-frame rv d1">{img(p, "client-meeting", "Artlify strategists reviewing a marketing plan with a client", w=1400, h=933)}</div>
</div></section>
''' + band(p, 'Let’s build something <span class="c-le">people remember.</span>')

# =================================================================== WORK
def work(p):
    cards = "".join(case_card(p, pr, i) for i, pr in enumerate(PROJECTS))
    allq = "".join(f'<figure class="tc real rv d{i % 3}">{stars()}<blockquote><p>&ldquo;{E(q)}&rdquo;</p></blockquote><figcaption><b>Verified client review</b><span>{E(w)}</span></figcaption></figure>' for i, (q, w) in enumerate(TESTIMONIALS))
    return phero(p, "Our work", 'Marketing that <span class="c-or">moves the needle.</span>',
                 ["Real results for product brands across social media, content, Meta ads, Shopify and email, with the screenshots to show for it."],
                 [("Home", "/"), ("Work", "/work/")], decos=(7, 3, 6)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap">
<div class="filters" data-filters="#cases" role="group" aria-label="Filter case studies"><button class="fbtn" data-f="all" aria-pressed="true">All work</button><button class="fbtn" data-f="strategy" aria-pressed="false">Strategy</button><button class="fbtn" data-f="social" aria-pressed="false">Social Media</button><button class="fbtn" data-f="content" aria-pressed="false">Content</button><button class="fbtn" data-f="ads" aria-pressed="false">Paid Ads</button><button class="fbtn" data-f="funnels" aria-pressed="false">Funnels</button></div>
<div class="cases" id="cases">{cards}</div>
{logos_html(p)}
</div></section>
<section class="s impact"><div class="wrap"><div class="sec-head"><div><span class="eyebrow rv" style="color:var(--cream)">Our impact</span><h2 class="rv d1">Results that <span class="c-le">speak.</span></h2></div></div><div class="stats">{stats_html()}</div></div></section>
<section class="s" style="background:var(--lpeach)"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv">Client love</span><h2 class="rv d1">In their words.</h2></div><p class="lead rv d2">Every review below is a verified 5-star client review.</p></div>
<div class="tg">{allq}</div>
</div></section>
''' + band(p, 'Your brand could be <span class="c-le">next.</span>')

# =================================================================== BLOG
import re, datetime, markdown as _md
CAT = {c["slug"]: c for c in CATEGORIES}

def fdate(d):
    return datetime.date.fromisoformat(d).strftime("%-d %B %Y")

def load_posts():
    posts = []
    for fn in sorted(os.listdir(os.path.join(ROOT, "posts"))):
        if not fn.endswith(".md") or fn.startswith(("_", "README")): continue
        raw = open(os.path.join(ROOT, "posts", fn), encoding="utf-8").read()
        _, fm, body = raw.split("---", 2)
        m = {}
        for line in fm.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1); m[k.strip().lower()] = v.strip()
        if m.get("draft", "").lower() in ("yes", "true"): continue
        body = re.sub(r"^\s*# .*\n", "", body.lstrip(), count=1)  # drop a pasted H1 (the title is the H1)
        faqs = []
        fq = re.search(r"^## (?:FAQs?|Frequently asked questions)\s*$", body, re.M | re.I)
        if fq:
            tail = body[fq.end():]; body = body[:fq.start()]
            for q, a in re.findall(r"^### (.+?)\s*\n(.*?)(?=^### |\Z)", tail, re.M | re.S):
                faqs.append((q.strip(), " ".join(a.split())))
        md = _md.Markdown(extensions=["tables", "toc", "sane_lists"], extension_configs={"toc": {"toc_depth": "2"}})
        htm = md.convert(body)
        words = len(re.sub(r"<[^>]+>", " ", htm).split())
        cat = CAT[m["category"]]
        posts.append(dict(m, slug=m.get("slug") or fn[:-3], cat=cat, html=htm, faqs=faqs, words=words,
                          read=f"{max(3, round(words / 220))} min", updated=m.get("updated") or m["date"],
                          toc=[(t["id"], t["name"]) for t in md.toc_tokens], pillar=m.get("pillar", "").lower() in ("yes", "true"),
                          excerpt=m.get("excerpt") or m["description"], color=cat["color"]))
    posts.sort(key=lambda x: x["date"], reverse=True)
    return posts

POSTS = load_posts()
def cat_posts(c): return [b for b in POSTS if b["cat"] is c]
LIVE_CATS = [c for c in CATEGORIES if cat_posts(c)]
def purl(b): return f'/blog/{b["slug"]}/'
def curl(c): return f'/blog/{c["slug"]}/'
def plural(n, w): return f"{n} {w}{'' if n == 1 else 's'}"
TAGSTYLE = 'style="font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase"'

def post_card(p, b, i, tag="h3"):
    bg, dk = COL[b["color"]]
    g = ('<span class="g"' + (' style="color:var(--cream)"' if dk else "") + '>Guide</span>') if b["pillar"] else ""
    return (f'<article class="card rv"><a href="{p.href(purl(b))}" style="display:contents">'
            f'<div class="cv" style="--bg:{bg}"><span class="tag">{E(b["cat"]["short"])}</span>{shape(p, [2, 6, 7][i % 3], cls="shape")}{g}</div>'
            f'<div class="bd"><{tag} style="font-size:clamp(23px,2vw,28px)">{E(b["title"])}</{tag}><p>{E(b["excerpt"])}</p>'
            f'<div class="meta"><time datetime="{b["updated"]}">{fdate(b["updated"])}</time><span>{E(b["read"])} read</span></div></div></a></article>')

def cat_nav(p, current=None):
    cur = ' aria-current="page"'
    a = [f'<a href="{p.href("/blog/")}" class="fbtn"{cur if current is None else ""}>All articles</a>']
    for c in LIVE_CATS:
        a.append(f'<a href="{p.href(curl(c))}" class="fbtn"{cur if current is c else ""}>{E(c["name"])} <small>{len(cat_posts(c))}</small></a>')
    return f'<nav class="filters cat-nav" aria-label="Blog topics">{"".join(a)}</nav>'

def itemlist(posts):
    return {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": BASE + purl(b), "name": b["title"]} for i, b in enumerate(posts)]}

def hub_card(p, c):
    bg, dk = COL[c["color"]]
    return (f'<a href="{p.href(curl(c))}" class="rel rv{" dk" if dk else ""}" style="--bg:{bg}"><span class="tag" {TAGSTYLE}>{plural(len(cat_posts(c)), "article")}</span>'
            f'<h3>{E(c["name"])}</h3><p style="font-size:15.5px">{E(c["intro"])}</p><span style="font-weight:600">Explore &rarr;</span></a>')

def blog_index(p):
    pillars = [b for b in POSTS if b["pillar"]]
    start = ('<div class="sec-head" style="margin-top:70px"><div><span class="eyebrow">Start here</span><h2 style="margin-top:14px">Our complete guides</h2></div></div>'
             f'<div class="cards">{"".join(post_card(p, b, i) for i, b in enumerate(pillars))}</div>') if pillars else ""
    return phero(p, "The Artlify blog", 'Marketing ideas you can <span class="c-or">actually use.</span>',
                 ["Practical guides for e-commerce brands on social media, Meta ads, email, funnels and hiring an agency, from a team that runs its own store."],
                 [("Home", "/"), ("Blog", "/blog/")], decos=(5, 3, 2)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap">
{cat_nav(p)}
<div class="sec-head"><div><span class="eyebrow">Browse by topic</span><h2 style="margin-top:14px">Pick what you need help with</h2></div></div>
<div class="related">{"".join(hub_card(p, c) for c in LIVE_CATS)}</div>
{start}
<div class="sec-head" style="margin-top:70px"><div><span class="eyebrow">Latest</span><h2 style="margin-top:14px">New articles</h2></div></div>
<div class="cards">{"".join(post_card(p, b, i) for i, b in enumerate(POSTS))}</div>
</div></section>''' + band(p, 'Rather we do it <span class="c-le">for you?</span>')

def cat_page(c):
    posts = cat_posts(c)
    pillars = [b for b in posts if b["pillar"]]; rest = [b for b in posts if not b["pillar"]]
    svcs = [s for s in SERVICES if s["slug"] in c["services"]]
    def body(p):
        guide = ""
        if pillars:
            g = pillars[0]
            guide = (f'<a href="{p.href(purl(g))}" class="guide rv" style="--bg:{COL[c["color"]][0]}"><span class="eyebrow">Start here: the complete guide</span>'
                     f'<h2>{E(g["title"])}</h2><p>{E(g["excerpt"])}</p><span class="btn b-ink">Read the guide <span class="arr">&rarr;</span></span></a>')
        mt = ' style="margin-top:60px"' if guide else ""
        listing = "" if (guide and not rest) else (f'<div class="sec-head"{mt}><div><span class="eyebrow">All {E(c["short"].lower())} articles</span><h2 style="margin-top:14px">{plural(len(posts), "article")} on {E(c["name"].lower())}</h2></div></div>'
                                                   f'<div class="cards">{"".join(post_card(p, b, i, "h2") for i, b in enumerate(rest or pillars))}</div>')
        return phero(p, "Blog topic", E(c["name"]), [E(c["intro"])],
                     [("Home", "/"), ("Blog", "/blog/"), (c["name"], curl(c))], decos=(6, 2, 7)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap">
{cat_nav(p, c)}
{guide}
{listing}
<div class="sec-head" style="margin-top:70px"><div><span class="eyebrow">Want it done for you?</span><h2 style="margin-top:14px">Related services</h2></div></div>
<div class="related">{"".join(svc_card(p, s) for s in svcs)}</div>
</div></section>''' + band(p, 'Rather we do it <span class="c-le">for you?</span>')
    schema = [crumbs_schema([("Home", "/"), ("Blog", "/blog/"), (c["name"], curl(c))]),
              {"@type": "CollectionPage", "@id": BASE + curl(c), "url": BASE + curl(c), "name": c["name"], "description": c["desc"],
               "isPartOf": {"@id": BASE + "/#website"}, "mainEntity": itemlist(posts)}]
    write(curl(c), c["title"], c["desc"], body, "blog", schema, priority="0.6", lastmod=max(b["updated"] for b in posts))

def author_schema():
    a = {"@type": "Person", "@id": BASE + "/#author", "name": AUTHOR["name"], "jobTitle": AUTHOR["role"], "url": BASE + AUTHOR["url"],
         "worksFor": {"@id": BASE + "/#organization"}}
    if AUTHOR["same_as"]: a["sameAs"] = AUTHOR["same_as"]
    return a

def post_page(b):
    c = b["cat"]
    def body(p):
        prose = re.sub(r'href="(/[^"]*)"', lambda m: f'href="{p.href(m.group(1))}"', b["html"])
        same = [o for o in cat_posts(c) if o is not b]
        others = (same + [o for o in POSTS if o is not b and o not in same])[:3]
        rel = "".join(f'<a href="{p.href(purl(o))}" class="rel rv{" dk" if COL[o["color"]][1] else ""}" style="--bg:{COL[o["color"]][0]}"><span class="tag" {TAGSTYLE}>{E(o["cat"]["short"])}</span><h3>{E(o["title"])}</h3></a>' for o in others)
        toc = ""
        if len(b["toc"]) >= 3:
            lis = "".join(f'<li><a href="#{i}">{E(n)}</a></li>' for i, n in b["toc"])
            if b["faqs"]: lis += '<li><a href="#faqs">Frequently asked questions</a></li>'
            toc = f'<nav class="toc" aria-label="Table of contents"><details open><summary>In this article</summary><ol>{lis}</ol></details></nav>'
        faqs = f'<section class="post-faq" id="faqs"><h2>Frequently asked questions</h2>{faq_html(b["faqs"])}</section>' if b["faqs"] else ""
        quick = f'<aside class="quick" aria-label="Quick answer"><span class="eyebrow">Quick answer</span><p>{E(b["quick"])}</p></aside>' if b.get("quick") else ""
        svcs = "".join(f'<a href="{p.href("/services/" + s["slug"] + "/")}">{E(s["name"])}</a>' for s in SERVICES if s["slug"] in c["services"])
        upd = f'<span>&middot;</span><span>Updated <time datetime="{b["updated"]}">{fdate(b["updated"])}</time></span>' if b["updated"] != b["date"] else ""
        dk = ' style="color:var(--cream)"' if COL[b["color"]][1] else ""
        kitbox = ""
        if ADS_KIT.get("checkout") and (c.get("slug") == "meta-ads" or "ads" in b["slug"]):
            kitbox = f'<aside class="kit-addon" style="margin:40px 0 0;background:var(--lemon);border-style:solid"><span class="eyebrow">Paid resource · {E(ADS_KIT["price"])}</span><h3>Run this with the Meta Ads Profit Kit</h3><p>A profit calculator that tells you what a sale is allowed to cost, the exact first campaign to launch, 10 ad briefs, a weekly scorecard and a fix-it checklist. Built for e-commerce brands.</p><div class="cta-row" style="margin-top:16px"><a class="btn b-ink" href="{p.href("/resources/paid/" + ADS_KIT["slug"] + "/")}" data-ev="blog_kit_click">See the kit <span class="arr">→</span></a></div></aside>'
        return f'''<section class="s" style="padding-top:clamp(30px,5vw,60px)"><article class="wrap"><div class="article">
{crumbs_html(p, [("Home", "/"), ("Blog", "/blog/"), (c["name"], curl(c)), (b["title"], purl(b))])}
<a href="{p.href(curl(c))}" class="pill"><i></i>{E(c["name"])}</a>
<h1 style="font-size:clamp(38px,5vw,66px);margin:20px 0 14px">{E(b["title"])}</h1>
<div class="byline"><span>By <a href="{p.href(AUTHOR["url"])}" rel="author">{E(AUTHOR["name"])}</a></span><span>&middot;</span><span>Published <time datetime="{b["date"]}">{fdate(b["date"])}</time></span>{upd}<span>&middot;</span><span>{E(b["read"])} read</span></div>
<div class="cover" style="--bg:{COL[b["color"]][0]};margin-top:30px" aria-hidden="true">{shape(p, [2, 6, 7][POSTS.index(b) % 3])}<span class="g"{dk}>{E(c["short"])}</span></div>
{quick}
{toc}
<div class="prose">{prose}</div>
{faqs}
{kitbox}
<aside class="author-box"><span class="av">{wimg(p, "founder", AUTHOR["name"], sizes="72px")}</span><div><span class="eyebrow">Written by</span><h2>{E(AUTHOR["name"])}</h2><p class="role">{E(AUTHOR["role"])}</p><p>{E(AUTHOR["bio"])}</p>{f'<p><a href="{AUTHOR["same_as"][0]}" target="_blank" rel="noopener me" class="txtlink">Connect on LinkedIn <span>&rarr;</span></a></p>' if AUTHOR["same_as"] else ""}</div></aside>
<aside class="post-cta"><h2>Want this done for you?</h2><p>Artlify plans and runs social media, ads and email for e-commerce brands.</p><p class="svc-links">{svcs}</p><a href="{p.href("/work-with-us/")}" class="btn b-le" style="border-color:var(--ink)">Work With Us <span class="arr">&rarr;</span></a></aside>
</div></article></section>
<section class="s" style="padding-top:0"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Keep reading</span><h2 style="margin-top:14px">More from the blog</h2></div><a href="{p.href(curl(c))}" class="btn">All {E(c["short"])} Articles <span class="arr">&rarr;</span></a></div><div class="related">{rel}</div></div></section>'''
    post = {"@type": "BlogPosting", "@id": BASE + purl(b) + "#article", "headline": b["title"], "description": b["description"],
            "datePublished": b["date"], "dateModified": b["updated"], "wordCount": b["words"], "inLanguage": "en",
            "mainEntityOfPage": BASE + purl(b), "image": BASE + "/assets/img/og-image.jpg", "articleSection": c["name"],
            "author": author_schema(), "publisher": {"@id": BASE + "/#organization"},
            "isPartOf": {"@type": "Blog", "@id": BASE + "/blog/#blog", "name": "Artlify Blog", "url": BASE + "/blog/"}}
    schema = [crumbs_schema([("Home", "/"), ("Blog", "/blog/"), (c["name"], curl(c)), (b["title"], purl(b))]), post]
    if b["faqs"]: schema.append(faq_schema(b["faqs"]))
    write(purl(b), b["seo"], b["description"], body, "blog", schema, "article", priority="0.6", lastmod=b["updated"])

def rss():
    items = "".join(f'<item><title>{E(b["title"])}</title><link>{BASE}{purl(b)}</link><guid>{BASE}{purl(b)}</guid>'
                    f'<pubDate>{datetime.date.fromisoformat(b["date"]).strftime("%a, %d %b %Y 09:00:00 +0000")}</pubDate>'
                    f'<category>{E(b["cat"]["name"])}</category><description>{E(b["description"])}</description></item>' for b in POSTS)
    os.makedirs(os.path.join(OUT, "blog"), exist_ok=True)
    open(os.path.join(OUT, "blog", "feed.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Artlify Blog</title><link>{BASE}/blog/</link><description>E-commerce marketing guides for product brands.</description><language>en</language>{items}</channel></rss>\n')

# =================================================================== WORK WITH US
def opts(name, items, kind="checkbox"):
    return '<div class="opts">' + "".join(f'<label class="opt"><input type="{kind}" name="{name}" value="{E(v)}"><span>{E(v)}</span></label>' for v in items) + "</div>"

def wwu(p):
    biz = ["Fashion & accessories", "Beauty & skincare", "Health & wellness", "Home & lifestyle", "Food & drink", "Books, kids & gifts", "Other product brand"]
    goals = ["More sales", "Profitable ads", "Grow my audience", "Launch a product or collection", "More repeat customers", "Get my marketing organised"]
    form = f'''<form id="enq" name="enquiry" method="POST" data-netlify="true" netlify-honeypot="bot-field" novalidate>
<input type="hidden" name="form-name" value="enquiry"><p hidden><label>Leave empty <input name="bot-field"></label></p>
<div class="prog"><div class="bar"><i id="progBar"></i></div><span id="progTxt">Step 1 of 6</span></div>
<div class="step" data-step="who"><fieldset><legend>What do you sell?</legend>{opts("business", biz, "radio")}</fieldset></div>
<div class="step" data-step="services"><fieldset><legend>Which services are you interested in?</legend><p class="help">Choose as many as you like.</p>{opts("services", [s["name"] for s in SERVICES] + ["Not sure yet"])}</fieldset></div>
<div class="step" data-step="details"><span class="q">A few quick details.</span><p class="help">Based on what you picked — this helps us prepare for our call.</p>
<div class="sub" data-if="Social Media Management"><span class="lbl">Which platforms matter most to you?</span>{opts("platforms", ["Instagram", "LinkedIn", "TikTok", "Facebook", "Pinterest", "X", "YouTube"])}</div>
<div class="sub" data-if="Paid Ads (Meta, TikTok &amp; Google)"><span class="lbl">What is your current monthly ad spend?</span>{opts("adSpend", ["Not running ads yet", "Under $500", "$500 – $2,000", "$2,000 – $5,000", "$5,000+"], "radio")}</div>
<div class="sub" data-if="Content Creation"><span class="lbl">What content do you need?</span>{opts("contentTypes", ["Reels / short-form video", "Carousels", "Graphics", "Shoot direction", "UGC-style content"])}</div>
<div class="sub" data-if="Landing Pages &amp; Funnels|Email &amp; SMS Automation"><span class="lbl">Which tools do you already use?</span>{opts("tools", ["Shopify", "WooCommerce", "Klaviyo", "Omnisend", "Mailchimp", "GoHighLevel", "None yet", "Other"])}</div>
<div class="sub" data-if="Not sure yet"><p style="padding:16px 18px;border-radius:14px;background:var(--sage);border:2px solid var(--ink)"><strong>No problem.</strong> Tell us about your goals next and we’ll recommend the right mix of services.</p></div>
</div>
<div class="step" data-step="goals"><fieldset><legend>What are your main goals right now?</legend>{opts("goals", goals)}</fieldset>
<div class="fl" style="margin-top:24px"><label for="f-about">Tell us about your business <em>(optional)</em></label><textarea id="f-about" name="about" placeholder="What you sell, your monthly revenue, what’s working and what isn’t…"></textarea></div></div>
<div class="step" data-step="engagement"><fieldset><legend>How would you like to work together?</legend>{opts("engagement", ["One-off project", "Monthly retainer", "Full growth partnership", "Not sure yet"], "radio")}</fieldset></div>
<div class="step" data-step="contact"><span class="q">Where can we reach you?</span><p class="help">We review every enquiry and reply with the best next step.</p>
<div class="fields">
<div class="fl"><label for="f-name">Full name</label><input id="f-name" name="name" autocomplete="name"></div>
<div class="fl"><label for="f-email">Email address</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
<div class="fl"><label for="f-brand">Brand name <em>(optional)</em></label><input id="f-brand" name="brand" autocomplete="organization"></div>
<div class="fl"><label for="f-link">Store URL or Instagram</label><input id="f-link" name="link" placeholder="https:// or @handle"></div>
<div class="fl"><label for="f-budget">Marketing budget</label><select id="f-budget" name="budget"></select></div>
<div class="fl"><label for="f-start">When would you like to start?</label><select id="f-start" name="start"><option value="">Select</option><option>As soon as possible</option><option>Within a month</option><option>In 1–3 months</option><option>Just exploring</option></select></div>
<div class="fl full"><label for="f-hear">How did you hear about Artlify?</label><select id="f-hear" name="hear"><option value="">Select</option><option>Instagram</option><option>LinkedIn</option><option>Google search</option><option>Referral</option><option>Other</option></select></div>
</div></div>
<div class="err-msg" id="err" role="alert"></div>
<div class="fnav"><button type="button" class="back" id="back" hidden>← Back</button><button type="submit" class="btn b-ink" id="next">Continue <span class="arr">→</span></button></div>
</form>
<div class="done" id="done" role="status" aria-live="polite"><div class="tick">✓</div><h2>Thank you — we’ve got it!</h2><p>Your enquiry is in. We’ll review your goals and get back to you with the best next step.</p><p>Keep an eye on your inbox (and your spam folder, just in case).</p>
<div class="cta-row" style="margin-top:26px"><a href="{p.href("/work/")}" class="btn b-or">See Our Work <span class="arr">→</span></a><a href="{p.href("/blog/")}" class="btn">Read the Blog</a></div></div>'''
    return phero(p, "Work with us", 'Let’s get your products <span class="c-or">selling.</span>',
                 ["Tell us about your store and goals. It takes about two minutes, and we review every enquiry personally."],
                 [("Home", "/"), ("Work With Us", "/work-with-us/")], decos=(6, 3, 7)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap wwu">
<aside class="wwu-side"><div class="side-card"><h2>What happens next</h2><ol>{"".join(f"<li><b>0{i+1}</b>{E(h)}</li>" for i, (h, t) in enumerate(PROCESS))}</ol></div>
<p style="margin-top:20px;font-size:15.5px;color:var(--muted)">Have a question first? <a href="{p.href("/faq/")}" class="txtlink" style="color:var(--ink)">Read the FAQ <span>→</span></a></p>
{f'<p style="margin-top:12px;font-size:15.5px;color:var(--muted)">Prefer email? <a href="mailto:{E(SITE["email"])}" class="txtlink" style="color:var(--ink)">{E(SITE["email"])}</a></p>' if SITE["email"] else ""}
{f'<p style="margin-top:12px;font-size:15.5px;color:var(--muted)">Or WhatsApp us: <a href="https://wa.me/{SITE["phone"].lstrip("+")}" target="_blank" rel="noopener" class="txtlink" style="color:var(--ink)">{E(SITE["phone_display"])}</a></p>' if SITE.get("phone") else ""}</aside>
<div class="fbox" id="fbox" data-ghl="{E(SITE.get("ghl_survey_id", ""))}" data-tally="{E(SITE["tally_id"])}"><div class="tally-wrap" id="tallyWrap" hidden></div>{form}</div>
</div></section>'''

# =================================================================== OFFERS
def offers_page(p):
    cards = "".join(f'''<a class="offer-card rv d{i % 3}" href="{p.href("/offers/" + o["slug"] + "/")}" style="--bg:{COL[o["color"]][0]}">
<span class="eyebrow">{E(OFFERS_SEASON.rstrip("s"))}</span><h2>{E(o["name"])}</h2><p class="deal">{E(o["deal"])}</p><p>{E(o["text"])}</p>
<span class="btn b-ink">See the offer <span class="arr">→</span></span></a>''' for i, o in enumerate(OFFERS))
    return phero(p, "Offers", f'{E(OFFERS_SEASON.rsplit(" ",1)[0])} <span class="c-or">offers</span> for e-commerce brands.',
                 ["Limited-time packages to get your brand seen and selling. Pick the one that fits where you are."],
                 [("Home", "/"), ("Offers", "/offers/")], decos=(6, 3, 7)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap"><div class="offer-grid">{cards}</div>
<p style="margin-top:26px;color:var(--muted)">Not sure which fits? <a href="{p.href("/work-with-us/")}" class="txtlink" style="color:var(--ink)">Tell us about your brand <span>→</span></a></p></div></section>'''

# =================================================================== RESOURCES
def res_card(p, r, i, kind):
    live = bool(r.get("ghl_form")) if kind == "free" else bool(r.get("checkout") or r.get("url"))
    href = (p.href(f"/resources/free/{r['slug']}/") if kind == "free" else (p.href(f"/resources/paid/{r['slug']}/") if r.get("checkout") else r["url"])) if live else ""
    badge = ("Free" if kind == "free" else r.get("price", "Paid")) if live else "Coming soon"
    btn = f'<span class="btn b-ink">{"Get it free" if kind == "free" else "Get the kit"} <span class="arr">→</span></span>' if live else ""
    tagname = "a" if live else "div"
    ext = ' target="_blank" rel="noopener"' if live and kind == "paid" and href.startswith("http") else ""
    return (f'<{tagname} class="offer-card rv d{i % 3}{"" if live else " soon"}"{f" href={chr(34)}{href}{chr(34)}" if live else ""}{ext} style="--bg:{COL[r["color"]][0]}">'
            f'<span class="eyebrow">{badge}</span><h2>{E(r["name"])}</h2><p>{E(r["text"])}</p>{btn}</{tagname}>')

def res_hub(kind):
    items = FREE_RESOURCES if kind == "free" else PRODUCTS
    def body(p):
        cards = "".join(res_card(p, r, i, kind) for i, r in enumerate(items))
        if kind == "free":
            h1, lead = 'Free resources to <span class="c-or">grow your brand.</span>', "Practical guides and templates for e-commerce brands. Free, in exchange for your email."
        else:
            h1, lead = 'Kits to grow your brand <span class="c-or">yourself.</span>', "The same systems we run for clients, packaged so you can run them in your own business."
        other = ("/resources/paid/", "See the paid kits") if kind == "free" else ("/resources/free/", "Start with a free guide")
        return phero(p, "Resources", h1, [lead], [("Home", "/"), ("Resources", f"/resources/{kind}/")], decos=(8, 3, 6)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap"><div class="offer-grid">{cards}</div>
<p style="margin-top:26px;color:var(--muted)"><a href="{p.href(other[0])}" class="txtlink" style="color:var(--ink)">{other[1]} <span>→</span></a> &nbsp; Prefer it done for you? <a href="{p.href("/work-with-us/")}" class="txtlink" style="color:var(--ink)">Work with us <span>→</span></a></p></div></section>'''
    return body

PLAYBOOK_INSIDE = [
    ("The four content pillars", "What to post so every post either grows your audience or moves someone closer to buying."),
    ("A bank of 12 hooks", "Opening lines for product brands that stop the scroll in the first two seconds."),
    ("Formats that travel", "Which formats reach strangers and which turn followers into buyers."),
    ("The five reasons people share", "How to build sends and saves into every post, the signals that push reach."),
    ("A weekly posting rhythm", "A day-by-day plan you can keep up, plus how to batch a week in one sitting."),
    ("Views-to-sales checklist", "Six fixes that turn viral views into clicks, DMs and orders."),
    ("A scorecard", "The six numbers to check every week and what to do when one is low."),
    ("A 30-day action plan", "A tick-box plan that gets about 20 posts out and shows you what works."),
]

def ghl_form_embed(fid, title):
    return (f'<iframe src="https://api.leadconnectorhq.com/widget/form/{E(fid)}" style="width:100%;min-height:520px;border:none" scrolling="no" '
            f'id="inline-{E(fid)}" data-layout="{{\'id\':\'INLINE\'}}" data-trigger-type="alwaysShow" data-form-name="{E(title)}" title="{E(title)}"></iframe>'
            '<script src="https://link.msgsndr.com/js/form_embed.js" async></script>')

def playbook_page(r):
    def body(p):
        form = ghl_form_embed(r["ghl_form"], r["name"]) if r.get("ghl_form") else '<p class="pb-wait">The sign-up form is being connected.</p>'
        inside = "".join(f'<li><b>{E(h)}</b><span>{E(t)}</span></li>' for h, t in PLAYBOOK_INSIDE)
        return phero(p, "Free guide", 'The Viral <span class="c-or">Product</span> Playbook.',
                     [r["text"], "Enter your email and we’ll send it straight to your inbox."],
                     [("Home", "/"), ("Free resources", "/resources/free/"), (r["name"], f"/resources/free/{r['slug']}/")], decos=(6, 3, 7)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap pb">
<div class="pb-art"><div class="pb-stack">{wimg(p, "playbook-plan", "The 30-day action plan page of the Viral Product Playbook", cls="pb-p3", sizes="300px")}{wimg(p, "playbook-step1", "The content pillars page of the Viral Product Playbook", cls="pb-p2", sizes="300px")}{wimg(p, "playbook-cover", "Cover of The Viral Product Playbook by Artlify", cls="pb-p1", eager=True, sizes="(max-width: 900px) 70vw, 360px")}</div>
<ul class="pb-facts"><li>12 pages</li><li>PDF</li><li>Free</li></ul></div>
<div class="fbox pb-form"><h2>Get the free playbook</h2><p class="pb-note">We’ll email it to you. You’ll also get occasional marketing tips; unsubscribe anytime.</p>{form}</div>
</div></section>
<section class="s" style="background:var(--lpeach)"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv">What’s inside</span><h2 class="rv d1">Everything you need to go viral <span class="c-or">and sell.</span></h2></div></div>
<ol class="pb-inside">{inside}</ol></div></section>
<section class="s impact"><div class="wrap pb-proof"><div>{wimg(p, "playbook-proof", "Proof page from the Viral Product Playbook showing Onyi Africa and Bella Books results", sizes="(max-width: 900px) 80vw, 420px")}</div>
<div><span class="eyebrow" style="color:var(--cream)">Tested on real brands</span><h2 style="color:var(--cream);margin:16px 0">Not theory. The system behind our own results.</h2>
<p class="lead" style="color:#D9D0BC">We built Onyi Africa from 300 to 5.1K Instagram followers and $20.6K in Shopify sales, and helped Bella Books double its Instagram audience to 86.2K. This playbook is the content side of that system.</p>
<div class="cta-row" style="margin-top:22px"><a href="#main" class="btn b-le" onclick="document.querySelector(\'.pb-form\').scrollIntoView({{behavior:\'smooth\'}});return false">Get the free playbook <span class="arr">→</span></a></div></div></div></section>'''
    return body

def playbook_thanks(r):
    def body(p):
        return phero(p, "You’re in", 'Your playbook is <span class="c-or">on its way.</span>',
                     ["Check your inbox (and spam folder) for an email from Artlify. You can also download it right now."],
                     [("Home", "/"), ("Free resources", "/resources/free/")], decos=(6, 3, 7)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap">
<div class="cta-row"><a class="btn b-or" href="{p.href("/downloads/" + r["slug"] + ".pdf")}" download data-ev="playbook_download">Download the PDF <span class="arr">→</span></a></div>
<h2 style="margin:56px 0 22px">While you’re here</h2>
<div class="offer-grid">
<a class="offer-card" href="{p.href("/resources/paid/meta-ads-profit-kit/")}" style="--bg:var(--lemon)"><span class="eyebrow">Do it yourself · $67</span><h2>Meta Ads Profit Kit</h2><p>Turn your best posts into ads that pay. Profit calculator, campaign blueprint, ad briefs and fix-it checklist.</p><span class="btn b-ink">See the kit <span class="arr">→</span></span></a>
<a class="offer-card" href="{p.href("/offers/")}" style="--bg:var(--peach)"><span class="eyebrow">Done for you</span><h2>This season’s offers</h2><p>Limited-time packages for e-commerce brands that want it handled.</p><span class="btn b-ink">See the offers <span class="arr">→</span></span></a>
<a class="offer-card" href="{p.href("/work-with-us/")}" style="--bg:var(--sage)"><span class="eyebrow">Talk to us</span><h2>Work with Artlify</h2><p>Tell us about your brand and we’ll come back with a plan.</p><span class="btn b-ink">Work with us <span class="arr">→</span></span></a>
</div></div></section>
<script>window.addEventListener('load',function(){{try{{if(window.gtag)gtag('event','generate_lead',{{form_id:'{r["slug"]}',lead_type:'free_resource'}});if(window.fbq&&!sessionStorage.getItem('lead_{r["slug"]}')){{fbq('track','Lead',{{content_name:'{r["name"]}'}});sessionStorage.setItem('lead_{r["slug"]}','1')}}}}catch(e){{}}}})</script>'''
    return body

def call_booked(p):
    return phero(p, "Call booked", 'You’re booked. <span class="c-or">See you soon.</span>',
                 ["Your confirmation, with the Zoom link, is on its way to your inbox. Check your spam folder if you can’t see it in a few minutes.",
                  "To get the most out of the call, have your store link, your average monthly revenue and what you’re spending on ads right now to hand."],
                 [("Home", "/"), ("Call booked", "/call-booked/")], decos=(6, 3, 7)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap">
<h2 style="margin:0 0 22px">Before we talk</h2>
<div class="offer-grid">
<a class="offer-card" href="{p.href("/work/")}" style="--bg:var(--lemon)"><span class="eyebrow">Case studies</span><h2>See our work</h2><p>How we grew Onyi Africa and Bella Books with content, ads and email.</p><span class="btn b-ink">See the work <span class="arr">→</span></span></a>
<a class="offer-card" href="{p.href("/offers/")}" style="--bg:var(--peach)"><span class="eyebrow">This season</span><h2>Current offers</h2><p>Limited-time packages for e-commerce brands.</p><span class="btn b-ink">See the offers <span class="arr">→</span></span></a>
<a class="offer-card" href="{p.href("/resources/free/")}" style="--bg:var(--sage)"><span class="eyebrow">Free</span><h2>Free resources</h2><p>Start with The Viral Product Playbook while you wait.</p><span class="btn b-ink">Get the guide <span class="arr">→</span></span></a>
</div></div></section>
<script>window.addEventListener('load',function(){{try{{if(window.gtag)gtag('event','book_call',{{calendar:'sales-call'}})}}catch(e){{}}}})</script>'''

def purchase_js(value_js, item_id_js, item_name_js, key_js, currency_js="'USD'", ngn_value_js=None):
    """Fires Meta Pixel Purchase + GA4 purchase once per checkout (Stripe session_id or Paystack reference in the URL)."""
    ngn = "" if ngn_value_js is None else f"if(ps){{v={ngn_value_js};cur='NGN'}}"
    return ("<script>window.addEventListener('load',function(){try{"
            "var q=new URLSearchParams(location.search),ps=q.has('reference')||q.has('trxref'),sid=q.get('session_id')||q.get('reference')||'';"
            f"var v={value_js},id={item_id_js},nm={item_name_js},cur={currency_js};{ngn}var k='ap_'+({key_js})+'_'+sid;"
            "if(!v)return;var done=false;try{done=localStorage.getItem(k)}catch(e){};if(done)return;"
            "if(window.fbq)fbq('track','Purchase',{value:v,currency:cur,content_ids:[id],content_name:nm,content_type:'product'},sid?{eventID:sid}:undefined);"
            "if(window.gtag)gtag('event','purchase',{transaction_id:sid||undefined,currency:cur,value:v,items:[{item_id:id,item_name:nm,price:v}]});"
            "try{localStorage.setItem(k,'1')}catch(e){}}catch(e){}});</script>")

PURCHASES = {
    "storefront-monthly": ("Storefront social media package (monthly)", 500),
    "storefront-3mo": ("Storefront social media package (3 months)", 900),
    "storefront-trial": ("Storefront social media package (1 month)", 500),
    "spotlight-monthly": ("Spotlight social media package (monthly)", 700),
    "spotlight-3mo": ("Spotlight social media package (3 months)", 1500),
    "spotlight-trial": ("Spotlight social media package (1 month)", 700),
    "flagship-monthly": ("Flagship social media package (monthly)", 1000),
    "flagship-3mo": ("Flagship social media package (3 months)", 2100),
    "flagship-trial": ("Flagship social media package (1 month)", 1000),
    "growth-engine": ("Growth Engine (monthly)", 5000),
    "full-stack": ("Full Stack (monthly)", 7500),
    "category-leader": ("Category Leader (monthly)", 10000),
    # Naira (Paystack) purchases
    "ng-storefront-monthly": ("Storefront social media package (monthly, NG)", 300000, "NGN"),
    "ng-storefront-3mo": ("Storefront social media package (3 months, NG)", 720000, "NGN"),
    "ng-storefront-trial": ("Storefront social media package (1 month, NG)", 300000, "NGN"),
    "ng-spotlight-monthly": ("Spotlight social media package (monthly, NG)", 500000, "NGN"),
    "ng-spotlight-3mo": ("Spotlight social media package (3 months, NG)", 1200000, "NGN"),
    "ng-spotlight-trial": ("Spotlight social media package (1 month, NG)", 500000, "NGN"),
    "ng-flagship-monthly": ("Flagship social media package (monthly, NG)", 750000, "NGN"),
    "ng-flagship-3mo": ("Flagship social media package (3 months, NG)", 1800000, "NGN"),
    "ng-flagship-trial": ("Flagship social media package (1 month, NG)", 750000, "NGN"),
}

def purchase_complete(p):
    table = json.dumps({k: [e[0], e[1], e[2] if len(e) > 2 else "USD"] for k, e in PURCHASES.items()})
    return phero(p, "Payment received", 'Welcome to <span class="c-or">Artlify.</span>',
                 ["Thank you. Your payment went through and your receipt is on its way to your inbox.",
                  "Check your email in the next 24 hours for your onboarding form and kickoff call link. Questions in the meantime? Reply to your receipt or WhatsApp us."],
                 [("Home", "/"), ("Welcome", "/purchase-complete/")], decos=(6, 3, 7)) + \
        f"<script>window.ARTLIFY_PURCHASES={table};</script>" + \
        "<script>window.ARTLIFY_P=((new URLSearchParams(location.search)).get('p')||'').split('?')[0];</script>" + \
        purchase_js("((window.ARTLIFY_PURCHASES[ARTLIFY_P]||[])[1]||0)", "ARTLIFY_P", "((window.ARTLIFY_PURCHASES[ARTLIFY_P]||[])[0]||'')", "ARTLIFY_P",
                    "((window.ARTLIFY_PURCHASES[ARTLIFY_P]||[])[2]||'USD')")

def ads_kit_access(k, bundle, flows_only=False):
    def body(p):
        d = f"/downloads/{k['files_dir']}/"
        files = [("Meta-Ads-Profit-Playbook.pdf", "The Meta Ads Profit Playbook", "PDF guide · start here", "lemon"),
                 ("Ads-Profit-Calculator.xlsx", "Ads Profit Calculator", "Spreadsheet · Google Sheets or Excel", "orange"),
                 ("Campaign-Blueprint.pdf", "Campaign Blueprint", "PDF · launch day", "sage"),
                 ("Creative-Brief-Pack.pdf", "Creative Brief Pack", "PDF · 10 briefs + 30 hooks", "peach"),
                 ("Weekly-Ads-Scorecard.xlsx", "Weekly Ads Scorecard", "Spreadsheet · every 3 days", "gold"),
                 ("Fix-It-Checklist.pdf", "Fix-It Checklist", "PDF · when results dip", "lpeach")]
        if flows_only: files = []
        if bundle or flows_only: files.append((f"/downloads/{k['flows_dir']}/Email-Flows-That-Sell.pdf", "Email Flows That Sell", "PDF · 5 flows, 13 emails", "sage"))
        cards = "".join(f'<a class="offer-card" href="{p.href(fn if fn.startswith("/") else d + fn)}" download style="--bg:{COL[c][0]}" data-ev="kit_file_download"><span class="eyebrow">{t}</span><h2>{n}</h2><span class="btn b-ink">Download <span class="arr">→</span></span></a>' for fn, n, t, c in files)
        value, iid, inm, ngn = (("27", "email-flows", "Email Flows That Sell", "10000") if flows_only else ("94", "kit-flows", "Meta Ads Profit Kit + Email Flows", "35000") if bundle else ("67", "kit", "Meta Ads Profit Kit", "25000"))
        return phero(p, "Thank you", 'Your kit is <span class="c-or">ready.</span>',
                     ["Bookmark this page so you can download the files again. Start with the playbook, then fill in the calculator before you launch anything.",
                      "To use a spreadsheet in Google Sheets: open Google Drive, click New, then File upload, and open the file with Google Sheets."],
                     [("Home", "/"), ("Your downloads", "/resources/paid/")], decos=(6, 3, 7)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap"><div class="offer-grid">{cards}</div>
<p style="margin-top:26px;color:var(--muted)">A problem with a download? Email <a href="mailto:{SITE["email"]}" class="txtlink" style="color:var(--ink)">{SITE["email"]}</a> with your receipt. Rather have us run your ads? <a href="{p.href("/work-with-us/")}" class="txtlink" style="color:var(--ink)">Work with us <span>→</span></a></p></div></section>
''' + purchase_js(value, repr(iid), repr(inm), repr(iid), ngn_value_js=ngn)
    return body

def book_call(p):
    covers = [("Where you are now", "We look at your store, your social media and your ads, and where sales are leaking."),
              ("What to fix first", "You leave with the two or three changes that would move sales fastest, whether or not you work with us."),
              ("What working together looks like", "If we're a fit, we'll show you the package and price that suit your budget. If we're not, we'll say so.")]
    cov = "".join(f'<div class="bc-pt rv d{i}"><b>{i+1}</b><div><h3>{E(t)}</h3><p>{E(d)}</p></div></div>' for i, (t, d) in enumerate(covers))
    return phero(p, "Free call", 'Let’s talk about <span class="c-or">growing your store.</span>',
                 ["A free 30-minute call on Zoom with Emmanuella, founder of Artlify. No pressure to buy on the call.",
                  "Pick a time that suits you below. Your Zoom link arrives by email as soon as you book."],
                 [("Home", "/"), ("Book a call", "/book-a-call/")], decos=(6, 3, 7)) + f'''
<style>.bc-pts{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}.bc-pt{{display:flex;gap:14px;align-items:flex-start;background:#fff;border:1px solid rgba(0,0,0,.08);border-radius:20px;padding:20px}}.bc-pt>b{{flex:none;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:var(--orange,#E8862A);color:#fff;font-weight:700}}.bc-pt h3{{font-size:18px;margin:2px 0 6px}}.bc-pt p{{margin:0;font-size:15px;opacity:.8}}@media(max-width:820px){{.bc-pts{{grid-template-columns:1fr}}}}</style>
<section class="s" style="padding-top:0;padding-bottom:24px"><div class="wrap"><span class="eyebrow rv">What we'll cover</span><div class="bc-pts" style="margin-top:14px">{cov}</div></div></section>
<section class="s" style="padding-top:10px"><div class="wrap"><div class="fbox" style="padding:0;overflow:hidden">
<iframe src="https://api.leadconnectorhq.com/widget/booking/rDazpbG7M0fVq9l3vgqp" style="width:100%;min-height:760px;border:none;overflow:hidden" scrolling="no" id="rDazpbG7M0fVq9l3vgqp_booking" title="Book a free call with Artlify"></iframe>
<script src="https://link.msgsndr.com/js/form_embed.js" async></script>
</div></div></section>
<section class="s impact"><div class="wrap kit-two">
<div><span class="eyebrow" style="color:var(--cream)">Why talk to us</span><h2 style="color:var(--cream);margin:16px 0">We grow e-commerce brands, starting with our own.</h2>
<p class="lead" style="color:#D9D0BC">Every recommendation on the call comes from campaigns we've run for real stores, including Onyi Africa, our own fashion brand.</p>
<div class="cta-row" style="margin-top:22px"><a href="{p.href("/work/")}" class="btn b-le">See the case studies <span class="arr">→</span></a></div></div>
<div class="kit-proof"><div><b>43K → 86.2K</b><span>Bella Books Instagram followers</span></div><div><b>+118%</b><span>Bella Books sales growth after we rebuilt its marketing</span></div><div><b>$20.6K</b><span>in Onyi Africa Shopify sales from 162 orders</span></div></div>
</div></section>'''

def ads_kit_page(k):
    def body(p):
        buy = k["checkout"] or "#buy"
        cta = lambda label="Get the kit": f'<a class="btn b-or" href="{E(buy)}" data-ev="ads_kit_checkout">{label} for {E(k["price"])} <span class="arr">→</span></a>'
        cta2 = lambda: f'<a class="btn b-ink" href="{E(k.get("checkout_bundle") or buy)}" data-ev="ads_kit_bundle_checkout">Kit + Email Flows for {E(k.get("bundle_price", ""))} <span class="arr">→</span></a>'
        pains = "".join(f"<li>{E(x)}</li>" for x in k["pains"])
        inside = "".join(f'<div class="kit-item rv d{i % 3}" style="--bg:{COL[c][0]}"><span class="eyebrow">{E(t)}</span><h3>{E(n)}</h3><p>{E(d)}</p></div>' for i, (n, t, d, c) in enumerate(k["inside"]))
        who = "".join(f"<li>{E(x)}</li>" for x in k["who"]); notfor = "".join(f"<li>{E(x)}</li>" for x in k["notfor"])
        an, ap, ad = k["addon"]
        return phero(p, "Paid resource", 'Stop paying Meta <span class="c-or">to guess.</span>',
                     ["The Meta Ads Profit Kit shows you exactly what you can afford to spend, what to launch first and when to scale, before you spend another dollar.",
                      "Built for e-commerce brands. Instant download."],
                     [("Home", "/"), ("Paid resources", "/resources/paid/"), (k["name"], f"/resources/paid/{k['slug']}/")], decos=(6, 3, 7)) + f'''
<section class="s" style="padding-top:0"><div class="wrap"><div class="cta-row kit-buy">{cta()}<span class="kit-note">One-time payment · Instant download · Secure checkout by Stripe</span></div></div></section>
<section class="s" style="background:var(--lpeach)"><div class="wrap kit-two">
<div><span class="eyebrow rv">Sound familiar?</span><h2 class="rv d1">Your ads aren't broken. <span class="c-or">Your system is.</span></h2>
<p class="lead rv d2" style="margin-top:16px">Most product brands don't lose money on ads because Meta is "saturated". They lose it because nobody worked out the numbers, the setup or the rules first.</p></div>
<ul class="kit-pains rv d2">{pains}</ul></div></section>
<section class="s"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow rv">What's inside</span><h2 class="rv d1">Six tools that turn ad spend <span class="c-or">into profit.</span></h2></div></div>
<div class="kit-grid">{inside}</div>
<div class="kit-addon rv"><span class="eyebrow">Add-on · {E(ap)} extra</span><h3>{E(an)}</h3><p>{E(ad)}</p><div class="cta-row" style="margin-top:16px">{cta2()}</div></div>
</div></section>
<section class="s impact"><div class="wrap kit-two">
<div><span class="eyebrow" style="color:var(--cream)">Built from real campaigns</span><h2 style="color:var(--cream);margin:16px 0">The system behind our own results.</h2>
<p class="lead" style="color:#D9D0BC">This isn't theory from someone selling a course. It's the same system we use for Onyi Africa, our own fashion brand, and for the e-commerce brands we run ads for.</p>
<div class="cta-row" style="margin-top:22px"><a href="{p.href("/work/")}" class="btn b-le">See the case studies <span class="arr">→</span></a></div></div>
<div class="kit-proof"><div><b>Up to 20×</b><span>ROAS on Onyi Africa's top Meta campaigns (Meta-reported)</span></div><div><b>$20.6K</b><span>in Onyi Africa Shopify sales from 162 orders</span></div><div><b>+118%</b><span>Bella Books sales growth after we rebuilt its marketing</span></div></div>
</div></section>
<section class="s"><div class="wrap kit-two">
<div class="kit-list yes"><h2>This is for you if</h2><ul>{who}</ul></div>
<div class="kit-list no"><h2>It's not for you if</h2><ul>{notfor}</ul></div>
</div></section>
<section class="s" style="background:var(--paper)"><div class="wrap kit-final">
<span class="eyebrow">Meta Ads Profit Kit</span><h2>Know your numbers before you <span class="c-or">spend another dollar.</span></h2>
<p class="lead">Profit calculator, playbook, campaign blueprint, creative briefs, fix-it checklist and weekly scorecard.</p>
<div class="kit-price"><b>{E(k["price"])}</b><span>one-time</span></div>
<div class="cta-row" id="buy" style="justify-content:center">{cta()}{cta2()}</div>
<p class="kit-note" style="margin-top:14px">Rather have it done for you? <a href="{p.href("/work-with-us/")}" class="txtlink" style="color:var(--ink)">Work with Artlify <span>→</span></a></p>
</div></section>
<section class="s"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Questions</span><h2>Before you buy</h2></div></div><div class="faq">{faq_html(k["faqs"])}</div></div></section>'''
    return body

# =================================================================== FAQ / LEGAL / 404
def faq_page(p):
    return phero(p, "FAQ", 'Questions, <span class="c-or">answered.</span>', ["Everything you need to know about working with Artlify."], [("Home", "/"), ("FAQ", "/faq/")], decos=(8, 3, 5)) + f'''
<section class="s" style="padding-top:10px"><div class="wrap faq"><div class="side"><p class="lead">Can’t find what you’re looking for?</p><div class="cta-row" style="margin-top:22px"><a href="{p.href("/work-with-us/")}" class="btn b-or">Ask Us Directly <span class="arr">→</span></a></div></div><div>{faq_html(FAQS)}</div></div></section>'''

PRIVACY = [
    ("Who we are", ["Artlify (Artlify Agency) is a marketing agency. This policy explains what personal information we collect through artlifyagency.com and how we use it. If you have questions, email us at {email}."]),
    ("What we collect", ["<strong>Information you send us.</strong> When you fill in our enquiry or free audit forms, we receive the details you enter, such as your name, email address, location, business details and answers to our questions. Our forms, booking calendar and website chat are provided by GoHighLevel (LeadConnector), so your answers are processed by them on our behalf.",
                         "<strong>Messages.</strong> If you email us or contact us on WhatsApp, we receive your contact details and anything you write.",
                         "<strong>Payments.</strong> When you buy a package or digital product, payment is handled by Stripe. We receive your name, email address and what you bought, but never your full card details.",
                         "<strong>Analytics.</strong> With your consent, we use Google Analytics 4 to understand how visitors use the site, such as which pages are viewed, roughly where visitors are located and which device they use. Google Analytics uses cookies for this. In the UK, EU and Switzerland, these cookies stay off unless you click Accept on our cookie banner.",
                         "<strong>Embedded video.</strong> Our video testimonial uses YouTube's privacy-enhanced mode and only loads when you press play. Once it plays, YouTube may set its own cookies."]),
    ("How we use it", ["We use your information to reply to your enquiry, prepare your free audit or proposal, book calls, deliver our services if you become a client, and improve our website. We don't sell your personal information."]),
    ("Emails, WhatsApp and text messages", ["If you give us your email address or phone number through one of our forms, our booking calendar or a purchase, and agree to hear from us, we may contact you about your enquiry, booked calls (confirmations and reminders), onboarding, your account and payments. With your permission we may also send occasional marketing messages.",
        "For WhatsApp and text messages, message frequency varies and message and data rates may apply. You can stop text messages at any time by replying STOP, and get help by replying HELP. You can stop WhatsApp messages by replying STOP or telling us. Every marketing email includes an unsubscribe link.",
        "We never sell, rent or share your phone number or your consent to receive messages with third parties or affiliates for their own marketing. Mobile information is only shared with the providers that deliver our messages for us."]),
    ("How long we keep it", ["We keep enquiry details for as long as we need them to respond and follow up, and client records for as long as our working relationship and any legal or accounting obligations require. Analytics data is kept according to our Google Analytics retention settings."]),
    ("Your choices and rights", ["You can change your cookie choice at any time by clearing this site's data in your browser, which brings the banner back. Depending on where you live, including under UK and EU data protection law, you may have the right to access, correct or delete your personal information, or to object to how we use it. To make a request, email {email}."]),
    ("Changes to this policy", ["We may update this policy from time to time. The latest version will always be on this page. Last updated: {updated}."]),
]

def privacy_page(p):
    secs = "".join(f'<h2>{E(h)}</h2>' + "".join(f"<p>{t.format(email=SITE['email'], updated=fdate(SITE['updated']))}</p>" for t in ps) for h, ps in PRIVACY)
    return (f'<section class="ph"><div class="wrap">{crumbs_html(p, [("Home", "/"), ("Privacy Policy", "/privacy/")])}<span class="pill"><i></i>Legal</span><h1>Privacy Policy</h1></div></section>'
            f'<section class="s" style="padding-top:0"><div class="wrap"><div class="article prose">{secs}</div></div></section>')

TERMS = [
    ("About these terms", ["These terms apply when you use artlifyagency.com, buy one of our packages or digital products, or hire Artlify (Artlify Agency) for marketing work. By paying an invoice or checkout link, or by signing a proposal, you agree to them. If a signed proposal or contract says something different, the proposal or contract wins. Questions? Email {email}."]),
    ("Our services", ["We provide marketing services such as social media management, content, copywriting, marketing strategy, paid ads management, funnels and email marketing. What's included in your package is set out on the offer page, checkout page or your proposal. Anything outside that scope is quoted separately before we start it."]),
    ("Payment", ["Prices are in US dollars. Monthly plans are billed in advance through Stripe on the same date each month until cancelled. Plans paid upfront cover the period stated at checkout. One-time payments (such as a one-month trial or a first-month retainer) cover the period stated and don't renew unless you buy again.",
        "If a payment fails, we'll email you a secure link to update your card. If it still isn't paid after 7 days, we may pause work until it is."]),
    ("Minimum term and cancelling", ["Monthly social media plans have a 3-month minimum. After that, you can cancel at any time with 30 days' notice by emailing {email}. Retainers follow the term agreed in your proposal. You can try most packages for one month first with a one-time payment, with no minimum term.",
        "Fees already paid for a month that has started are not refunded, because the time and team for that month are already committed to your brand."]),
    ("Ad spend", ["Advertising budgets are not included in our fees. You pay ad platforms such as Meta, TikTok and Google directly from your own card, in your own ad accounts. We are not responsible for charges made by those platforms."]),
    ("What we need from you", ["To do good work we need timely access to your accounts, brand assets, product information and approvals. Delays on your side may delay deliverables, and the billing period continues as normal.",
        "You confirm that anything you give us to use (logos, photos, product claims, music, testimonials) is yours to use or that you have permission, and that your products and claims comply with the law and with the ad platforms' policies."]),
    ("Results", ["We work hard to grow your sales, but marketing results depend on many things outside our control, including your product, pricing, stock, website, budget and the platforms themselves. We don't guarantee specific results such as sales, revenue, followers or return on ad spend. We review paid ads performance from about 30 days and social media growth from about 90 days."]),
    ("Who owns the work", ["Once your fees for a period are paid in full, you own the final content and materials we create for your brand in that period. Your ad accounts, pages, social profiles, website and customer lists always stay yours. When you leave, we hand over your marketing materials and strategy document.",
        "We keep ownership of our own templates, frameworks, processes and know-how, and may show non-confidential work in our portfolio unless you ask us not to."]),
    ("Digital products", ["Digital products such as kits, templates and guides are for use in your own business. You may not resell, share or publish them. Because they are delivered instantly, they can't be returned, but if a file is faulty or doesn't arrive, email {email} and we'll fix it."]),
    ("Confidentiality", ["We keep your business information private and only use it to do your work. You keep our pricing, proposals and internal materials private too."]),
    ("Liability", ["To the extent the law allows, our total liability to you for any claim is limited to the fees you paid us in the 3 months before the claim. We are not liable for indirect losses such as lost profits, or for problems caused by third-party platforms, including account restrictions, policy changes or outages."]),
    ("Messages from us", ["If you agree to it, we may send you emails, WhatsApp messages or text messages about your enquiry, booked calls, onboarding, your account and payments. Message and data rates may apply and frequency varies. Reply STOP to opt out of texts or WhatsApp, or HELP for help. See our <a href=\"/privacy/\">Privacy Policy</a> for more."]),
    ("Changes to these terms", ["We may update these terms from time to time. The latest version is always on this page and applies from the date shown. Last updated: {updated}."]),
]

def terms_page(p):
    secs = "".join(f'<h2>{E(h)}</h2>' + "".join(f"<p>{t.format(email=SITE['email'], updated=fdate(SITE['updated']))}</p>" for t in ps) for h, ps in TERMS)
    return (f'<section class="ph"><div class="wrap">{crumbs_html(p, [("Home", "/"), ("Terms & Conditions", "/terms/")])}<span class="pill"><i></i>Legal</span><h1>Terms &amp; Conditions</h1></div></section>'
            f'<section class="s" style="padding-top:0"><div class="wrap"><div class="article prose">{secs}</div></div></section>')


def e404(p):
    return f'<section class="e404"><div class="wrap"><div class="big">404</div><h1 style="font-size:clamp(36px,5vw,64px);margin:16px 0 18px">This page wandered off.</h1><p class="lead" style="margin:0 auto 30px">Let’s get you back to something useful.</p><div class="cta-row" style="justify-content:center"><a href="{p.href("/")}" class="btn b-ink">Go Home <span class="arr">→</span></a><a href="{p.href("/services/")}" class="btn">Our Services</a></div></div></section>'

# =================================================================== BUILD
def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, "src"), OUT)
    write("/", "Artlify | E-commerce Marketing Agency: Social Media, Ads & Funnels",
          "Artlify is an e-commerce marketing agency for Shopify and product brands: social media, content, launches, Meta and TikTok ads, and email flows that turn followers into sales.",
          home, "home", [faq_schema(FAQS[:5])] if False else [], priority="1.0", preload_img="img/team-smiling-720.webp")
    write("/services/", "E-commerce Marketing Services | Social, Ads, Email & Funnels | Artlify",
          "E-commerce marketing services from Artlify: social media, content, product launches, Meta, TikTok and Google ads, influencer and UGC, landing pages, and email and SMS flows.",
          services_index, "services", [crumbs_schema([("Home", "/"), ("Services", "/services/")])], priority="0.9")
    for s in SERVICES: service_page(s)
    write("/about/", "About Artlify | E-commerce Marketing Agency Run by Brand Owners",
          "Meet Artlify, a full-stack e-commerce marketing agency that also runs its own fashion brand. Social media, content, ads, email and funnels for product brands.",
          about, "about", [crumbs_schema([("Home", "/"), ("About", "/about/")])], priority="0.8")
    write("/work/", "Our Work & Case Studies | Artlify Marketing Agency",
          "E-commerce case studies: ₦123.77M in sales for Bella Books, up to 20× ROAS on Meta and 85% of email revenue from automations. See how Artlify grows product brands.",
          work, "work", [crumbs_schema([("Home", "/"), ("Work", "/work/")])], priority="0.7")
    write("/blog/", "E-commerce Marketing Blog | Artlify",
          "Practical e-commerce marketing guides from Artlify: social media, content, Meta ads, email flows, funnels and hiring an agency for product brands.",
          blog_index, "blog", [crumbs_schema([("Home", "/"), ("Blog", "/blog/")]),
          {"@type": "Blog", "@id": BASE + "/blog/#blog", "url": BASE + "/blog/", "name": "Artlify Blog", "publisher": {"@id": BASE + "/#organization"},
           "blogPost": [{"@id": BASE + purl(b) + "#article"} for b in POSTS]}],
          priority="0.7", lastmod=POSTS[0]["updated"] if POSTS else None)
    for c in LIVE_CATS: cat_page(c)
    for b in POSTS: post_page(b)
    rss()
    write("/work-with-us/", "Work With Us | Get a Marketing Proposal | Artlify",
          "Tell Artlify about your business and goals. Enquire about social media management, content, paid ads, funnels, automation or a full growth partnership.",
          wwu, "", [crumbs_schema([("Home", "/"), ("Work With Us", "/work-with-us/")])], priority="0.9")
    if OFFERS:
        write("/offers/", f"{OFFERS_SEASON.title()} | Marketing Packages for E-commerce Brands | Artlify",
              "Current Artlify offers for e-commerce brands: " + "; ".join(o["name"] + " (" + o["deal"] + ")" for o in OFFERS) + ".",
              offers_page, "", [crumbs_schema([("Home", "/"), ("Offers", "/offers/")])], priority="0.8")
        for o in OFFERS: PAGES.append(("/offers/" + o["slug"] + "/", "0.8", SITE["updated"]))
    if FREE_RESOURCES:
        live = any(r.get("ghl_form") for r in FREE_RESOURCES)
        write("/resources/free/", "Free Marketing Resources for E-commerce Brands | Artlify",
              "Free guides and templates from Artlify for e-commerce brands: social media content strategy, going viral and turning followers into sales.",
              res_hub("free"), "resources", [crumbs_schema([("Home", "/"), ("Free resources", "/resources/free/")])], noindex=not live, priority="0.7")
        for r in FREE_RESOURCES:
            if r["slug"] != "viral-product-playbook": continue
            write(f"/resources/free/{r['slug']}/", "The Viral Product Playbook: Free Social Media Guide for E-commerce Brands | Artlify",
                  "Free 12-page guide for e-commerce brands: content pillars, 12 hooks, formats that travel, how to get shared and a 30-day plan to turn views into sales.",
                  playbook_page(r), "resources", [crumbs_schema([("Home", "/"), ("Free resources", "/resources/free/"), (r["name"], f"/resources/free/{r['slug']}/")])],
                  noindex=not r.get("ghl_form"), priority="0.8", preload_img="img/work/playbook-cover.webp")
            write(f"/resources/free/{r['slug']}/thank-you/", "Your playbook is on its way | Artlify", "Thanks for downloading The Viral Product Playbook.", playbook_thanks(r), "resources", noindex=True)
    write(f"/resources/paid/{ADS_KIT['slug']}/", "Meta Ads Profit Kit for E-commerce Brands: Calculator, Blueprint & Templates | Artlify",
          "Stop wasting ad spend. The Meta Ads Profit Kit gives e-commerce brands a profit calculator, campaign blueprint, creative briefs and fix-it checklists. $67, instant download.",
          ads_kit_page(ADS_KIT), "resources", [crumbs_schema([("Home", "/"), ("Paid resources", "/resources/paid/"), (ADS_KIT["name"], f"/resources/paid/{ADS_KIT['slug']}/")]), faq_schema(ADS_KIT["faqs"])],
          noindex=not ADS_KIT["checkout"], priority="0.8")
    for i, tok in enumerate(ADS_KIT.get("access", ())):
        write(f"/resources/paid/{ADS_KIT['slug']}/{tok}/", "Your downloads | Artlify", "Your Meta Ads Profit Kit downloads.", ads_kit_access(ADS_KIT, i == 1, i == 2), "resources", noindex=True)
    write("/purchase-complete/", "Welcome to Artlify | Payment received", "Your payment to Artlify was received.", purchase_complete, noindex=True)
    if PRODUCTS:
        live = any(r.get("url") or r.get("checkout") for r in PRODUCTS)
        write("/resources/paid/", "Marketing Kits for E-commerce Brands | Artlify",
              "Done-with-you marketing kits from Artlify: Meta ads, email flows, content and launch playbooks for e-commerce brands.",
              res_hub("paid"), "resources", [crumbs_schema([("Home", "/"), ("Paid resources", "/resources/paid/")])], noindex=not live, priority="0.7")
    write("/faq/", "FAQ | Working With Artlify Marketing Agency",
          "Answers to common questions about Artlify: services, who we work with, pricing, ad spend, timelines and how to get started.",
          faq_page, "", [crumbs_schema([("Home", "/"), ("FAQ", "/faq/")]), faq_schema(FAQS)], priority="0.6")
    write("/book-a-call/", "Book a strategy call | Artlify", "Book a 30-minute strategy call with Artlify.", book_call, noindex=True)
    write("/call-booked/", "Your call is booked | Artlify", "Your strategy call with Artlify is booked.", call_booked, noindex=True)
    write("/privacy/", "Privacy Policy | Artlify", "How Artlify Agency collects, uses and protects personal information shared through this website.", privacy_page, noindex=True)
    write("/terms/", "Terms & Conditions | Artlify", "The terms and conditions for using the Artlify Agency website and working with Artlify.", terms_page, noindex=True)
    write("/404", "Page not found | Artlify", "Sorry, this page could not be found. Explore Artlify’s marketing services, work and blog instead.", e404, noindex=True)

    up = SITE["updated"]
    # hand-built Nigerian (Naira) pages, made by make_ng.py
    for pth in ("/ng/offers/social-media/", "/ng/offers/growth/", "/ng/resources/paid/meta-ads-profit-kit/"):
        if not any(x[0] == pth for x in PAGES): PAGES.append((pth, "0.8", up))
    sm = "".join(f"<url><loc>{BASE}{pth}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority></url>" for pth, pr, lm in PAGES)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    open(os.path.join(OUT, "site.webmanifest"), "w").write(json.dumps({"name": "Artlify Marketing Agency", "short_name": "Artlify", "start_url": "/", "display": "standalone",
        "background_color": "#F1EAD8", "theme_color": "#F1EAD8", "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}))
    open(os.path.join(OUT, "_headers"), "w").write("""/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  X-Frame-Options: SAMEORIGIN

/assets/*
  Cache-Control: public, max-age=31536000, immutable

/downloads/*
  X-Robots-Tag: noindex
""")
    open(os.path.join(OUT, "_redirects"), "w").write("/contact  /work-with-us/  301\n/contact/  /work-with-us/  301\n/home  /  301\n")
    llms = f"# Artlify\n\n> {SITE['description']}\n\n## Services\n" + "".join(f"- [{s['name']}]({BASE}/services/{s['slug']}/): {s['card']}\n" for s in SERVICES) + \
           "\n## Blog topics\n" + "".join(f"- [{c['name']}]({BASE}{curl(c)}): {c['intro']}\n" for c in LIVE_CATS) + \
           "\n## Articles\n" + "".join(f"- [{b['title']}]({BASE}{purl(b)}): {b['description']}\n" for b in POSTS) + \
           f"\n## Pages\n- [About]({BASE}/about/)\n- [Work]({BASE}/work/)\n- [Blog]({BASE}/blog/)\n- [FAQ]({BASE}/faq/)\n- [Work With Us]({BASE}/work-with-us/)\n"
    open(os.path.join(OUT, "llms.txt"), "w").write(llms)
    print(MODE, "built", len(PAGES), "indexable pages ->", OUT)

if __name__ == "__main__":
    build()
