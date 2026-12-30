"""Builds the Nigerian (Naira) versions of the offer pages from the US pages.

Run after any change to the US pages:  python3 make_ng.py
Output: site/ng/offers/social-media/, site/ng/offers/growth/, site/ng/resources/paid/meta-ads-profit-kit/

PAYSTACK: paste each Paystack payment link into LINKS below. Until a link is set,
that button opens WhatsApp with the package name, so buyers can still pay by transfer.
"""
import os, re, json
from urllib.parse import quote

ROOT = os.path.join(os.path.dirname(__file__), "..", "site")
SITE = "https://artlifyagency.com"
WA = "2348142133113"

LINKS = {  # Paystack payment pages (Artlify Agency account). Leave "" to fall back to WhatsApp.
    "storefront_upfront": "https://paystack.shop/pay/artlify-storefront-3m",
    "storefront_monthly": "https://paystack.shop/pay/artlify-storefront-monthly",
    "storefront_trial": "https://paystack.shop/pay/artlify-storefront-trial",
    "spotlight_upfront": "https://paystack.shop/pay/artlify-spotlight-3m",
    "spotlight_monthly": "https://paystack.shop/pay/artlify-spotlight-monthly",
    "spotlight_trial": "https://paystack.shop/pay/artlify-spotlight-trial",
    "flagship_upfront": "https://paystack.shop/pay/artlify-flagship-3m",
    "flagship_monthly": "https://paystack.shop/pay/artlify-flagship-monthly",
    "flagship_trial": "https://paystack.shop/pay/artlify-flagship-trial",
    "kit": "https://paystack.shop/pay/artlify-meta-ads-kit",
    "kit_bundle": "https://paystack.shop/pay/artlify-meta-ads-kit-bundle",
}
# Naira prices (monthly, and per month when 3 months are paid upfront: 20% off)
PLANS = {"storefront": (240000, 300000), "spotlight": (400000, 500000), "flagship": (600000, 750000)}
GROWTH_ENGINE = 1000000
US_SURVEY = "s4qsuf3DFuwUBiiDdayp"
NG_SURVEY = "wYVe1XPj3Dof0kpg7EOb"
SURVEY_URL = "https://api.leadconnectorhq.com/widget/survey/" + NG_SURVEY
KIT, ADDON = 25000, 10000


def n(x): return "₦{:,}".format(x)


def link(key, text):
    if LINKS.get(key): return LINKS[key]
    return f"https://wa.me/{WA}?text=" + quote(f"Hi Artlify, I'd like to pay for {text} (Naira).")


def hreflang(us_path, ng_path):
    return (f'<link rel="alternate" hreflang="en" href="{SITE}{us_path}">\n'
            f'<link rel="alternate" hreflang="en-NG" href="{SITE}{ng_path}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}{us_path}">\n')


GEO = "<script>/*geo-ng*/(function(){try{var m='';try{m=localStorage.getItem('artlify_market')||''}catch(e){}if(/[?&]market=intl/.test(location.search)){try{localStorage.setItem('artlify_market','intl')}catch(e){}return}if(m==='intl')return;var tz=(Intl.DateTimeFormat().resolvedOptions().timeZone||'');if(m==='ng'||tz==='Africa/Lagos'){location.replace('/ng'+location.pathname+location.search+location.hash)}}catch(e){}})();</script>"
SWITCH = """<div class="mkt-sw" style="position:fixed;left:12px;bottom:12px;z-index:60;background:#1f1a14;color:#f1ead8;font:600 12px/1.2 system-ui,sans-serif;padding:8px 12px;border-radius:999px;box-shadow:0 4px 14px rgba(0,0,0,.18)">&#127475;&#127468; Prices in Naira &middot; <a href="#" id="mkt-intl" style="color:#f6b26b;text-decoration:underline">Outside Nigeria? See USD</a></div>
<script>document.getElementById('mkt-intl').addEventListener('click',function(e){e.preventDefault();try{localStorage.setItem('artlify_market','intl')}catch(x){}location.href=location.pathname.replace(/^\\/ng/,'')+location.search+location.hash})</script>"""


def common(s, us_path, ng_path):
    s = s.replace(GEO, "")
    s = s.replace("</body>", SWITCH + "\n</body>", 1)
    s = s.replace('<html lang="en">', '<html lang="en-NG">', 1)
    s = s.replace(f'<link rel="canonical" href="{SITE}{us_path}">',
                  f'<link rel="canonical" href="{SITE}{ng_path}">\n' + hreflang(us_path, ng_path), 1)
    s = s.replace(f'content="{SITE}{us_path}"', f'content="{SITE}{ng_path}"')
    s = s.replace("utm_medium=social-packages", "utm_medium=social-packages-ng")
    return s


def must(s, a, b, count=1):
    assert a in s, f"missing: {a[:80]}"
    return s.replace(a, b) if count == 0 else s.replace(a, b, count)


def social():
    us, ng = "/offers/social-media/", "/ng/offers/social-media/"
    s = open(os.path.join(ROOT, "offers/social-media/index.html"), encoding="utf-8").read()
    s = common(s, us, ng)
    s = re.sub(r"<title>.*?</title>", "<title>Done-for-you Social Media for Nigerian Brands | Prices in Naira | Artlify</title>", s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="Done-for-you social media for Nigerian e-commerce brands, priced in Naira. New Year offer: pay 3 months upfront and save 20%.">', s, count=1)
    s = s.replace("pay 3 months upfront and save up to 40%.", "pay 3 months upfront and save 20%.")
    s = s.replace("pay 3 months upfront and save up to 40% on every package.", "pay 3 months upfront and save 20% on every package.")
    s = s.replace("Pay 3 months upfront and save up to 40% before the clock runs out.", "Pay 3 months upfront and save 20% before the clock runs out.")
    s = s.replace("Claim 40% off now", "Claim 20% off now")
    s = must(s, "From $300 a month when you pay upfront. Live in 10 days.",
             f"Prices in Naira for Nigerian brands. From {n(PLANS['storefront'][0])} a month when you pay upfront. Live in 10 days.")
    s = must(s, "Pay for 3 months upfront and save up to 40%: Storefront is $300 a month instead of $500, Spotlight $500 instead of $700, and Flagship $700 instead of $1,000.",
             "Pay for 3 months upfront and save 20%: Storefront is {} a month instead of {}, Spotlight {} instead of {}, and Flagship {} instead of {}.".format(
                 *[n(v) for p in ("storefront", "spotlight", "flagship") for v in PLANS[p]]))
    s = re.sub(r'<p class="hook">.*?</p>', '<p class="hook"><strong>Pay 3 months upfront, save 20%.</strong> <span>Same team, same content, a lower monthly price on every package. Pay by card, bank transfer or USSD.</span></p>', s, count=1, flags=re.S)
    for name, plan in (("Storefront", "drop"), ("Spotlight", "best"), ("Flagship", "sold")):
        key = name.lower(); up, mo = PLANS[key]
        s = re.sub(rf'(<article class="plan[^"]*" data-plan="{plan}") data-up="\d+" data-mo="\d+"', rf'\1 data-up="{up}" data-mo="{mo}"', s, count=1)
        # main button
        s = re.sub(rf'<a class="btn ([\w-]+)" data-go data-upfront="[^"]*" data-monthly="[^"]*" href="[^"]*">Get {name}</a>',
                   lambda m: '<a class="btn {}" data-go data-upfront="{}" data-monthly="{}" href="{}">Get {}</a>'.format(
                       m.group(1), link(key + "_upfront", f"{name}, 3 months upfront ({n(up*3)})"),
                       link(key + "_monthly", f"{name}, monthly ({n(mo)}/month)"),
                       link(key + "_upfront", f"{name}, 3 months upfront ({n(up*3)})"), name), s, count=1)
        s = re.sub(rf'<a class="try" href="[^"]*">Not sure yet\? Try one month for \$[\d,]+, no subscription</a>(\s*<a class="talk" href="[^"]*plan-{key}")',
                   lambda m: '<a class="try" href="{}">Not sure yet? Try one month for {}, no subscription</a>{}'.format(
                       link(key + "_trial", f"{name}, one-month trial ({n(mo)})"), n(mo), m.group(1)), s, count=1)
    s = must(s, "var mode='upfront',f=function(n){return '$'+Math.round(n).toLocaleString('en-US')};",
             "var mode='upfront',f=function(n){return '₦'+Math.round(n).toLocaleString('en-NG')};")
    s = must(s, "'Save $'+((+p.dataset.mo-+p.dataset.up)*3).toLocaleString('en-US')", "'Save ₦'+((+p.dataset.mo-+p.dataset.up)*3).toLocaleString('en-NG')")
    s = s.replace('a[href*="buy.stripe.com"]', 'a[href*="paystack."]')
    s = must(s, "You'll pay securely on Stripe next.", "You'll pay securely with Paystack next (card, bank transfer or USSD).")
    s = must(s, "if(email){u+=(u.indexOf('?')<0?'?':'&')+'prefilled_email='+encodeURIComponent(email)}", "")
    s = s.replace('href="/offers/growth/"', 'href="/ng/offers/growth/"')
    # call buttons go through the Naira qualification survey first
    s = re.sub(r'/book-a-call/\?utm_source=site&amp;utm_medium=social-packages(?:-ng)?&amp;utm_content=([\w-]+)',
               lambda m: SURVEY_URL + "?ref=landing-ng&amp;source=social-" + m.group(1), s)
    assert "/book-a-call/" not in s
    assert "buy.stripe.com" not in s
    return ng, s


def growth():
    us, ng = "/offers/growth/", "/ng/offers/growth/"
    s = open(os.path.join(ROOT, "offers/growth/index.html"), encoding="utf-8").read()
    s = common(s, us, ng)
    s = re.sub(r"<title>.*?</title>", "<title>Growth System for Nigerian E-commerce Brands | Prices in Naira | Artlify</title>", s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">',
               f'<meta name="description" content="Social media, ads, email and funnels run as one system for Nigerian e-commerce brands, from {n(GROWTH_ENGINE)} a month. New Year offer: 20% off your first month.">', s, count=1)
    # Nigerian leads go through the Naira qualification survey
    s = s.replace("widget/survey/" + US_SURVEY, "widget/survey/" + NG_SURVEY)
    s = s.replace("ref=landing&amp;", "ref=landing-ng&amp;").replace("offer=christmas20", "offer=newyear20")
    s = must(s, "From $5,000 a month", f"Prices in Naira. From {n(GROWTH_ENGINE)} a month")
    s = must(s, '<article class="plan" data-fee="5000">', f'<article class="plan" data-fee="{GROWTH_ENGINE}">')
    s = must(s, "<b>$5,000</b><span>/month</span>", f"<b>{n(GROWTH_ENGINE)}</b><span>/month</span>")
    for fee, usd in (("7500", "$7,500"), ("10000", "$10,000")):
        s = must(s, f'<article class="plan star" data-fee="{fee}">' if fee == "7500" else f'<article class="plan" data-fee="{fee}">',
                 '<article class="plan star">' if fee == "7500" else '<article class="plan">')
        s = must(s, f"<b>{usd}</b><span>/month</span>", "<b>Custom</b><span>quote on a call</span>")
    s = s.replace("start at $300 a month", f"start at {n(PLANS['storefront'][0])} a month")
    s = s.replace('href="/offers/social-media/"', 'href="/ng/offers/social-media/"')
    s = must(s, "'First month $'+Math.round(f*(1-DISCOUNT)).toLocaleString('en-US')+'. You save $'+Math.round(f*DISCOUNT).toLocaleString('en-US')+'.'",
             "'First month ₦'+Math.round(f*(1-DISCOUNT)).toLocaleString('en-NG')+'. You save ₦'+Math.round(f*DISCOUNT).toLocaleString('en-NG')+'.'")
    # gift tags only on priced plans
    s = s.replace("document.querySelectorAll('.plan').forEach(function(p){\n    var t=document.createElement('span');t.className='gift';",
                  "document.querySelectorAll('.plan').forEach(function(p){\n    if(!p.hasAttribute('data-fee')&&!p.dataset.up)return;\n    var t=document.createElement('span');t.className='gift';")
    return ng, s


def kit():
    us, ng = "/resources/paid/meta-ads-profit-kit/", "/ng/resources/paid/meta-ads-profit-kit/"
    s = open(os.path.join(ROOT, "resources/paid/meta-ads-profit-kit/index.html"), encoding="utf-8").read()
    s = common(s, us, ng)
    s = s.replace("$67, instant download.", f"{n(KIT)}, instant download. Prices in Naira.")
    s = s.replace("for $94 instead of $67", f"for {n(KIT+ADDON)} instead of {n(KIT)}")
    s = s.replace("Get both for $94", f"Get both for {n(KIT+ADDON)}")
    s = s.replace("Add-on · $27 extra", f"Add-on · {n(ADDON)} extra")
    s = s.replace("Get the kit for $67", f"Get the kit for {n(KIT)}")
    s = s.replace("Kit + Email Flows for $94", f"Kit + Email Flows for {n(KIT+ADDON)}")
    s = s.replace('<div class="kit-price"><b>$67</b>', f'<div class="kit-price"><b>{n(KIT)}</b>')
    s = s.replace("https://buy.stripe.com/3cIaEZ2RvbtXg1O33V6oo0a", link("kit", f"the Meta Ads Profit Kit ({n(KIT)})"))
    s = s.replace("https://buy.stripe.com/4gM28t77LbtXcPC9sj6oo0b", link("kit_bundle", f"the Meta Ads Profit Kit + Email Flows ({n(KIT+ADDON)})"))
    s = s.replace('a[href*="buy.stripe.com"]', 'a[href*="paystack."]')
    assert "buy.stripe.com" not in s and "$67" not in s and "$94" not in s
    return ng, s


def add_alternates_to_us():
    for us, ngp in (("/offers/social-media/", "/ng/offers/social-media/"), ("/offers/growth/", "/ng/offers/growth/")):
        f = os.path.join(ROOT, us.strip("/"), "index.html")
        s = open(f, encoding="utf-8").read()
        if "geo-ng" not in s:
            s = s.replace(f'<link rel="canonical" href="{SITE}{us}">', f'<link rel="canonical" href="{SITE}{us}">' + GEO, 1)
            open(f, "w", encoding="utf-8").write(s)
        if 'hreflang="en-NG"' in s: continue
        s = s.replace(f'<link rel="canonical" href="{SITE}{us}">', f'<link rel="canonical" href="{SITE}{us}">\n' + hreflang(us, ngp), 1)
        open(f, "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    for path, html in (social(), growth(), kit()):
        out = os.path.join(ROOT, path.strip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(html)
        print("wrote", path)
    add_alternates_to_us()
    missing = [k for k, v in LINKS.items() if not v]
    print("Paystack links still missing (WhatsApp fallback):", ", ".join(missing) or "none")
