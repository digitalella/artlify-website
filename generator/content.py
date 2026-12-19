# -*- coding: utf-8 -*-
"""All website copy for Artlify lives here. Edit text here, then rebuild."""

SITE = {
    "name": "Artlify",
    "legal_name": "Artlify Agency",
    # >>> Replace with the real domain before launch (no trailing slash) <<<
    "url": "https://artlifyagency.com",
    "tagline": "E-commerce marketing agency for product brands",
    "description": "Artlify is a full-service e-commerce marketing agency. We run social media, content, product launches, Meta and TikTok ads, landing pages and email automation for Shopify and product brands, personalised to your store.",
    "email": "admin@artlifyagency.com",
    "phone": "+2348142133113",            # WhatsApp + calls, international format
    "phone_display": "+234 814 213 3113",
    "instagram": "https://www.instagram.com/artlifyagency",
    "linkedin": "https://www.linkedin.com/company/artlify/",
    "founder_linkedin": "https://www.linkedin.com/in/emmanuella-omeh-5546641a6/",
    "ga_id": "G-13HFLWTRSM",
    "gtm_id": "GTM-MVGSHQ8H",      # Google Tag Manager container       # Google Analytics 4 measurement ID
    "ghl_survey_id": "s4qsuf3DFuwUBiiDdayp",  # GoHighLevel survey on Work With Us (takes priority over Tally)
    "tally_id": "",         # e.g. "w4XyZ1" from https://tally.so/r/w4XyZ1
    "founded": "2024",
    "updated": "2026-12-17",
}

# ---------------------------------------------------------------- SERVICES
# colour keys: orange, gold, sage, peach, lemon, teal, lpeach, cream
SERVICES = [
    dict(slug="social-media-management", name="Social Media Management", short="Social Media", icon="chat", color="orange",
         title="Social Media Management for E-commerce Brands | Artlify",
         h1="Social media that sells your products, not just posts about them.",
         meta="Done-for-you social media management for e-commerce and Shopify brands on Instagram, TikTok, Facebook and Pinterest: planning, posting, engagement and reporting tied to sales.",
         card="Instagram, TikTok, Facebook and Pinterest run for you, with every post working toward sales.",
         intro=["Your customers find products on social media first. If your feed is quiet, inconsistent or all sales posts, they scroll past and buy from the brand that showed up.",
                "We plan your content calendar around your products, launches and sales, write and schedule every post, reply to comments and DMs, and report on the numbers that matter to a store: reach, clicks, store visits and sales."],
         included=["Profile and shop optimisation (Instagram Shop, TikTok Shop, Facebook Shop)", "Monthly content calendar built around your products, drops and sales", "Captions, hashtags and scheduling", "Comment and DM management, including product questions", "Story and Reel planning that drives store visits", "Monthly report: reach, link clicks, store visits and sales from social"],
         platforms=["Instagram", "TikTok", "Facebook", "Pinterest", "YouTube Shorts"],
         faqs=[("Which platforms do you manage?", "We manage Instagram, TikTok, Facebook, Pinterest and YouTube Shorts. We'll recommend the platforms where your customers actually shop, rather than asking you to be everywhere."),
               ("Can you tag products and set up Instagram or TikTok Shop?", "Yes. We set up and tidy your shop catalogue, tag products in posts and Reels, and make sure every post has a clear path to buy."),
               ("How do you measure success?", "Followers are a bonus. We track reach, engagement, link clicks, store visits and the sales your store attributes to social, and report on them monthly.")]),
    dict(slug="content-strategy", name="Content Strategy", short="Strategy", icon="bulb", color="gold",
         title="Content Strategy for E-commerce Brands | Artlify",
         h1="A content strategy that moves people from scrolling to checkout.",
         meta="Content strategy for e-commerce brands: customer research, content pillars, product storytelling, launch calendars and a clear plan that turns attention into orders.",
         card="Customer research, content pillars and a product calendar so every post works toward a sale.",
         intro=["Most product brands post the same thing over and over: a product photo and a price. Customers need more reasons to care before they buy.",
                "We research your customers and competitors, then build content pillars that mix product education, styling and use, customer stories, behind the scenes and offers, mapped to your launches, restocks and seasonal sales."],
         included=["Customer and competitor research", "Brand voice and messaging guide", "Content pillars for product brands", "Format and platform recommendations", "Quarterly calendar mapped to launches, restocks and sales", "KPIs tied to traffic and revenue"],
         platforms=[],
         faqs=[("What do I receive at the end?", "A written content strategy covering your customers, messaging, content pillars, formats, platforms, a launch and sales calendar, and the numbers we'll use to measure it."),
               ("Can you run the strategy as well?", "Yes. Most brands pair strategy with content creation, social media management or paid ads so the plan gets done."),
               ("Is this suitable for a new store?", "Yes. A clear strategy before launch saves months of posting that doesn't sell.")]),
    dict(slug="content-creation", name="Content Creation", short="Content", icon="megaphone", color="sage",
         title="Content Creation for E-commerce | Product Reels, UGC & Ads | Artlify",
         h1="Product content people stop scrolling for.",
         meta="Content creation for e-commerce brands: product Reels and short-form video, UGC-style content, carousels, product graphics and ad creative that sells.",
         card="Product Reels, UGC-style video, carousels and ad creative that make people want to buy.",
         intro=["On social media, your content is your shop window. It has to show the product, show it in use and give people a reason to buy today.",
                "We create product videos, UGC-style content, carousels, graphics and ad creative built around your strategy and brand, and sized for every platform and placement you sell on."],
         included=["Product Reels and short-form video editing", "UGC-style and customer-video content", "Carousels: product education, styling and comparisons", "Product graphics, launch and sale assets", "Ad creative for Meta and TikTok", "Shoot planning, shot lists and creative direction"],
         platforms=[],
         faqs=[("Do you film the products?", "We plan shoots, write shot lists and scripts, and edit footage you, your team or creators record. We can also source UGC creators for you."),
               ("Will the content match my brand?", "Yes. We work from your brand guidelines, or help you set them, so every post and ad looks like you."),
               ("Can you make ad creative too?", "Yes. We make video, static and carousel ads in the sizes Meta and TikTok need, and new variations for testing every month.")]),
    dict(slug="copywriting", name="Copywriting", short="Copywriting", icon="pen", color="peach",
         title="E-commerce Copywriting | Product Pages, Emails & Ad Copy | Artlify",
         h1="Words that sound like your brand and sell like a top salesperson.",
         meta="Conversion copywriting for e-commerce brands: product descriptions, Shopify pages, email flows, ad copy and social captions written in your brand voice.",
         card="Product pages, email flows, ads and captions written in your voice and built to convert.",
         intro=["Your product page does the selling when nobody is there to answer questions. It should handle doubts, show the value and make adding to cart feel obvious.",
                "We write product descriptions, collection and landing pages, email flows, ad copy and captions grounded in customer research and shaped by your brand voice."],
         included=["Product descriptions and collection pages", "Homepage and landing page copy", "Email flows and campaign emails", "Meta and TikTok ad copy and hooks", "Social captions", "Brand voice guidelines"],
         platforms=[],
         faqs=[("How do you capture my brand voice?", "We start with a voice discovery session, read your reviews and existing content, then write and refine with your feedback."),
               ("Do you write SEO product descriptions?", "Yes. We write product and collection copy with search intent and keywords in mind, without sounding robotic."),
               ("How many revisions are included?", "Revision rounds are agreed in your proposal, so expectations are clear from the start.")]),
    dict(slug="marketing-strategy", name="Marketing Strategy", short="Marketing Strategy", icon="target", color="teal",
         title="E-commerce Marketing Strategy Agency | Artlify",
         h1="An e-commerce growth plan built around your store, not a template.",
         meta="E-commerce marketing strategy: store and funnel audit, offers and pricing, customer profiles, channel and ad budget plan, and a 90-day growth roadmap for your brand.",
         card="Store audit, offers, channels and a 90-day growth roadmap built for your brand.",
         intro=["What works for one store can be wasted budget for another. Margins, price points, repeat purchase rates and customers all change the plan.",
                "We audit your store, numbers and marketing, then build a practical strategy that tells you which offers to run, which channels to invest in, what you can afford to pay for a customer and what to do in the next 90 days."],
         included=["Store, funnel and marketing audit", "Offer, bundle and pricing review", "Customer profiles", "Channel and ad budget plan, from your margins", "Customer journey: first visit to repeat purchase", "90-day growth roadmap"],
         platforms=[],
         faqs=[("Who is marketing strategy for?", "E-commerce and Shopify brands that are already selling and want clarity before they spend more time or money on marketing."),
               ("How long does a strategy take?", "Timelines depend on scope and are confirmed in your proposal."),
               ("Do you help carry it out?", "Yes. Our team can deliver every part of the strategy: content, social, ads, email, landing pages and automation.")]),
    dict(slug="campaigns", name="Product Launches & Sales Campaigns", short="Launches", icon="globe", color="lemon",
         title="Product Launch & Sales Campaign Agency | Black Friday, Drops | Artlify",
         h1="Product launches and sales that sell out.",
         meta="Product launches, collection drops and seasonal sales campaigns for e-commerce brands: waitlists, content, Meta ads and email planned and run end to end.",
         card="Drops, launches and seasonal sales: waitlist, content, ads and email working together.",
         intro=["A new collection or a Black Friday sale deserves more than one post on the day. The best launches build a waitlist first, then sell to people who are already waiting.",
                "We plan and run integrated campaigns across content, social, email, SMS and paid ads, so every channel tells the same story at the same time and the right people are ready to buy when the doors open."],
         included=["Campaign concept, offer and messaging", "Launch timeline and plan", "Waitlist and early-access strategy", "Content and creative assets", "Email, SMS and ad coordination", "Post-campaign sales report"],
         platforms=[],
         faqs=[("How far ahead should we plan a launch or sale?", "Four to six weeks is ideal. That leaves time to build a waitlist and warm up your audience before the sale starts."),
               ("Do you run Black Friday and Christmas campaigns?", "Yes. We plan seasonal sales end to end, including waitlists, offers, email, SMS and ad support."),
               ("Can you work with our in-house team?", "Yes. We can lead the campaign or work alongside your team.")]),
    dict(slug="paid-ads", name="Paid Ads (Meta, TikTok & Google)", short="Paid Ads", icon="chart", color="orange",
         title="E-commerce Ads Agency | Meta, TikTok & Google Shopping Ads | Artlify",
         h1="Ads that bring in profitable sales, not just clicks.",
         meta="Paid ads management for e-commerce brands: Meta (Facebook & Instagram), TikTok and Google Shopping ads. Tracking, creative, testing, scaling and ROAS reporting.",
         card="Meta, TikTok and Google Shopping ads, run to your margins with clear ROAS reporting.",
         intro=["Ads can grow a store fast or burn your budget fast. The difference is knowing your numbers, testing the right creative and scaling only what is profitable.",
                "We set up tracking properly, work out what you can afford to pay per sale, then build, test and scale campaigns, with reports that match what your store says, not just what Meta says."],
         included=["Pixel, Conversions API and catalogue setup", "Break-even ROAS and budget plan from your margins", "Ad creative and copy", "Prospecting, retargeting and catalogue campaigns", "Creative testing and scaling", "Weekly reporting matched to your store's sales"],
         platforms=["Meta (Facebook & Instagram)", "TikTok", "Google Shopping", "YouTube", "Pinterest"],
         faqs=[("How much should I spend on ads?", "It depends on your prices, margins and goals. We work out your break-even ROAS and recommend a starting budget, then scale on results."),
               ("Is ad spend included in your fee?", "No. Ad spend is paid straight to the platform from your own card, separate from our management fee."),
               ("How soon will I see results?", "We review ads from the first 30 days, once campaigns have had time to learn. From there we optimise and report weekly.")]),
    dict(slug="influencer-sponsorships", name="Influencer & UGC Marketing", short="Influencers", icon="puzzle", color="sage",
         title="Influencer & UGC Marketing for E-commerce Brands | Artlify",
         h1="Creators who get your products in front of buyers.",
         meta="Influencer and UGC marketing for e-commerce brands: creator sourcing, product seeding, outreach, briefs, whitelisted ads and sales reporting.",
         card="Creator sourcing, product seeding, UGC and whitelisted ads with the right partners.",
         intro=["People trust other customers more than they trust brands. The right creator borrows that trust for your product. The wrong one wastes stock and budget.",
                "We find creators who fit your brand and customers, manage seeding, outreach and negotiation, brief the content, and turn the best videos into ads."],
         included=["Creator and influencer research", "Product seeding and outreach", "Negotiation and campaign briefs", "UGC content sourcing", "Whitelisted and creator ads", "Sales tracking with codes and links"],
         platforms=[],
         faqs=[("Do you work with micro-creators?", "Yes. Smaller, niche creators often have very engaged audiences and are a great fit for product brands."),
               ("What is UGC and do I need it?", "UGC is video made by real people using your product. It's some of the best-performing ad creative for e-commerce, so most brands running ads benefit from it."),
               ("How do you measure influencer campaigns?", "We agree goals upfront and track reach, clicks, discount codes and sales wherever possible.")]),
    dict(slug="funnel-building", name="Landing Pages & Funnels", short="Landing Pages", icon="cart", color="gold",
         title="E-commerce Landing Pages & Sales Funnels | Shopify | Artlify",
         h1="Landing pages and funnels that turn ad clicks into orders.",
         meta="E-commerce funnel building: Shopify landing pages, product and offer pages, quizzes, pop-ups, waitlists, bundles, upsells and checkout improvements that lift conversion.",
         card="Shopify landing pages, offer pages, pop-ups and upsells designed to convert.",
         intro=["Sending ad traffic to your homepage is one of the fastest ways to waste budget. Each ad needs a page that matches its promise and makes buying easy.",
                "We plan, design and build landing pages, offer and bundle pages, quizzes, pop-ups, waitlists and upsells, then connect them to tracking and email so every visitor has a next step."],
         included=["Funnel strategy and mapping", "Landing, offer and bundle pages", "Pop-ups, quizzes and waitlists", "Upsells, cross-sells and post-purchase offers", "Checkout and conversion improvements", "Analytics and conversion tracking"],
         platforms=["Shopify", "WooCommerce", "GoHighLevel", "Klaviyo", "Omnisend"],
         faqs=[("Which platforms do you build on?", "Mostly Shopify, plus WooCommerce and GoHighLevel. We'll recommend what suits your store."),
               ("Do you write the page copy?", "Yes. Copywriting can be included, so pages, ads and emails all say the same thing."),
               ("Can you fix a store that gets traffic but no sales?", "Yes. We audit your pages and checkout, find where people drop off, and fix the weak points first.")]),
    dict(slug="marketing-automation", name="Email & SMS Automation", short="Email & SMS", icon="bolt", color="teal",
         title="E-commerce Email Marketing & Automation Agency | Klaviyo, Omnisend | Artlify",
         h1="Email and SMS flows that sell while you sleep.",
         meta="Email and SMS marketing for e-commerce brands: welcome, abandoned cart, browse abandonment, post-purchase and win-back flows, campaigns and list growth on Klaviyo or Omnisend.",
         card="Welcome, abandoned cart, post-purchase and win-back flows that recover sales automatically.",
         intro=["Most visitors don't buy on their first visit, and most stores make their second sale through email, not ads. Without flows, that money is left on the table.",
                "We set up and write the flows every store needs, grow your list with pop-ups and offers, and send campaigns for launches and sales, so your email list becomes a reliable source of revenue."],
         included=["Welcome series and pop-up offer", "Abandoned cart and browse abandonment flows", "Post-purchase and review requests", "Win-back and VIP flows", "Weekly campaigns for launches and sales", "List segmentation and reporting"],
         platforms=["Klaviyo", "Omnisend", "Shopify Email", "Mailchimp", "Postscript", "Zapier"],
         faqs=[("Which email platforms do you use?", "Mostly Klaviyo and Omnisend, plus Shopify Email and Mailchimp. We'll recommend the best fit for your store and budget."),
               ("Do you write and design the emails?", "Yes. We write, design and build every email and flow."),
               ("How much revenue should email bring in?", "For a healthy store, email often drives 20 to 30% of revenue. On our own fashion brand, automated flows bring in 85% of email revenue.")]),
]

# Store stages (the "Who we work with" tabs). keys must match shapes_for in build.home()
AUDIENCES = [
    ("launch", "New & Launching Brands", "Get seen.", "orange",
     "You have a product people love and a store that's live, but not enough people know you exist. We build your content, social presence, launch plan and first ad campaigns, so your first customers come from strangers, not just friends and family."),
    ("grow", "Growing Stores", "Get sales.", "teal",
     "You're making sales, but growth is up and down and ads feel like gambling. We tighten your tracking and numbers, bring in fresh ad creative every month, fix your product and landing pages, and set up the email flows that turn first orders into repeat ones."),
    ("scale", "Brands Ready to Scale", "Get bigger.", "gold",
     "Your store is proven and you want to grow without losing profit. We run social, ads, email, launches and funnels as one system, with one team and one report, so you can scale spend with confidence."),
]

PROCESS = [
    ("Audit", "We look at your store, numbers, ads, content and email to find where sales are being lost."),
    ("Plan", "We build a plan around your margins: channels, offers, creative and budget."),
    ("Create", "Our team makes the content, copy, ads, pages and emails that bring the plan to life."),
    ("Launch", "We go live, connect every channel and keep you in the loop."),
    ("Scale", "We test, report and scale what is profitable, month after month."),
]

WHY = [
    ("Built for product brands", "We only work with e-commerce brands, and we run our own fashion brand. We know margins, stock, drops and sales seasons, not just likes."),
    ("Full-stack under one roof", "Content, social, ads, email and landing pages working together, so nothing gets lost between three different agencies."),
    ("Reports that match your store", "We report on sales, revenue and ROAS checked against your store, not just the numbers Meta shows."),
    ("Personalised, never templated", "Every brand gets a plan built around its customers, products and goals. No copy-and-paste playbooks."),
]

ENGAGEMENTS = [
    ("Project", "The One-Off Project", "A defined piece of work, such as a launch, a Black Friday campaign, email flows or a landing page, delivered end to end."),
    ("Most popular", "The Monthly Retainer", "One service or several, such as social media plus ads, managed by one team with monthly reporting."),
    ("Full-stack", "The Growth Partnership", "Social, content, ads, email and funnels combined into one growth system for your store."),
]

IMPACT = [
    ("$500K+", "Revenue generated for the brands we've worked with"),
    ("2×", "Bella Books' Instagram audience, 43K to 86.2K"),
    ("20×", "Return on ad spend on our top Meta campaigns"),
    ("85%", "Of our fashion brand's email revenue from automations"),
]

FAQS = [
    ("What does Artlify do?", "Artlify is a full-service marketing agency for e-commerce brands. We run social media, content, product launches, Meta, TikTok and Google ads, influencer and UGC campaigns, landing pages, and email and SMS automation."),
    ("Who do you work with?", "We work only with e-commerce and product brands, mostly on Shopify, selling to customers in the US, the UK and worldwide. We also run our own fashion brand, Onyi Africa, so we test everything with our own money first."),
    ("Do you offer one-off projects or only retainers?", "Both. We take on one-off projects, such as a product launch, a Black Friday campaign or a set of email flows, and monthly retainers for one service or several. Retainers have a three-month minimum."),
    ("How much do your marketing services cost?", "Done-for-you social media packages start from $300 a month when you pay three months upfront ($500 month to month). Full growth systems (social, ads, email and funnels) run from $5,000. Fees depend on the services, platforms and volume of work, and we quote a monthly fee or a project total. See our current offers or book a free call for a tailored proposal."),
    ("Is ad spend included in your fees?", "No. You pay Meta, TikTok and Google directly from your own card, and the ad accounts stay in your name. Our fee covers strategy, creative, setup, management and reporting."),
    ("What is the minimum contract length, and how do I cancel?", "Retainers have a three-month minimum. After that, you can cancel with one month's notice. One-off projects run for the agreed scope."),
    ("How soon will I see results?", "For paid ads, we review progress from the first 30 days. Email flows usually start recovering sales within weeks of going live. Social media takes around 90 days to show meaningful growth. We agree what to measure before we start."),
    ("Who owns my ad accounts and content if we stop working together?", "You do. You keep your ad accounts, pages, email lists and all the content created for your brand, plus a complete folder of the materials we made and your marketing strategy document."),
    ("Which store platforms do you work with?", "Mostly Shopify, plus WooCommerce and other platforms where you can install the Meta Pixel and connect an email tool."),
    ("Do you work with brands outside your country?", "Yes. We work remotely with brands in the US, the UK and around the world, and plan calls around your time zone."),
    ("How do we get started?", "Book a free call or fill in the Work With Us form. We review every enquiry, then invite brands that are a good fit to a call to talk through goals and next steps."),
]

# ---------------------------------------------------------------- BLOG
# Blog articles live in posts/*.md (front matter + markdown). See posts/README.md.

AUTHOR = dict(
    name="Emmanuella Omeh",
    role="Founder, Artlify",
    bio="Emmanuella Omeh is the founder of Artlify. She has spent three years on Upwork, where she has earned over $100,000 and trained more than 1,000 freelancers, and now leads Artlify's strategy for e-commerce brands. She also runs her own Adire fashion brand, Onyi Africa, where Artlify tests every strategy with its own money first.",
    url="/about/",
    same_as=["https://www.linkedin.com/in/emmanuella-omeh-5546641a6/"],  # add her Instagram profile URL here too
)

# Blog category hubs (topic clusters). A hub page is only built once it has at least one article.
CATEGORIES = [
    dict(slug="hiring-an-agency", name="Hiring an Agency", short="Hiring", color="peach",
         title="Hiring a Marketing Agency: Costs, Questions & How to Choose | Artlify Blog",
         desc="Honest guides to hiring a marketing agency: what it really costs, what to ask, red flags, and agency vs freelancer vs in-house.",
         intro="Everything you need to know before you hire a marketing agency: what it really costs, which questions to ask, the red flags to avoid, and when an agency is (and isn't) the right choice.",
         services=["marketing-strategy", "social-media-management"]),
    dict(slug="social-media", name="Social Media & Content", short="Social Media", color="orange",
         title="Social Media Marketing & Content Strategy Guides | Artlify Blog",
         desc="Practical social media and content guides for e-commerce brands: strategy, content pillars, posting rhythm, captions, UGC and measuring ROI.",
         intro="Practical guides to social media and content that actually sells products: strategy, content pillars, posting rhythm, captions, UGC and how to measure what's working.",
         services=["social-media-management", "content-strategy", "content-creation"]),
    dict(slug="meta-ads", name="Meta Ads & Paid Campaigns", short="Meta Ads", color="gold",
         title="Meta Ads Guides: Facebook & Instagram Advertising | Artlify Blog",
         desc="Facebook and Instagram ads guides for e-commerce brands: budgets, targeting, creative, ROAS, retargeting and fixing ads that aren't working.",
         intro="Step-by-step guides to Facebook and Instagram ads: how much to spend, how to target, which creative converts, what a good ROAS looks like, and how to fix ads that aren't working.",
         services=["paid-ads", "campaigns", "influencer-sponsorships"]),
    dict(slug="funnels-automation", name="Funnels & Automation", short="Funnels", color="teal",
         title="Sales Funnels & Marketing Automation Guides | Artlify Blog",
         desc="Guides to e-commerce funnels, landing pages, pop-ups, email flows and marketing automation for product brands.",
         intro="How to turn attention into sales on autopilot: sales funnels, lead magnets, landing pages, email and WhatsApp flows, and the automation tools that tie them together.",
         services=["funnel-building", "marketing-automation"]),
]

# ---------------------------------------------------------------- PROOF (from the founder's portfolio, numbers as shown in the screenshots)
PROJECTS = [
    dict(slug="bella-books", name="Bella Books", kind="E-commerce bookstore", tag="Full marketing system", color="gold",
         cats="strategy social ads", cover="bella-shopify",
         challenge="Sales were stalling. The brand had limited visibility, ads that weren't converting, a WooCommerce store with weak tracking, generic offers and an underused email list.",
         did="We repositioned the brand, restructured offers and pricing, moved the store to Shopify with Meta Pixel tracking and set up Omnisend email. Then we ran Meta ad campaigns, brand campaigns and a full email system.",
         stats=[("₦123.77M", "in sales, Dec 2025 to May 2026"), ("+118%", "sales on the previous period"), ("2×", "Instagram followers, 43K to 86.2K")],
         gallery=["bella-before", "bella-after", "bella-reel"], video="-pIeQSBXqBU"),
    dict(slug="onyi-africa", name="Onyi Africa", kind="Our in-house fashion brand", tag="Content, Meta ads & email", color="orange",
         cats="content ads", cover="onyi-meta-ads",
         challenge="We started from zero: no brand recognition, no marketing system and no funnel. We built Onyi Africa ourselves to prove our playbook with our own money first.",
         did="We defined exactly who the brand is for, then built one system across content, social, ads, email and Shopify, where content feeds ads, ads feed email, and email drives repeat sales.",
         stats=[("Up to 20×", "ROAS on top Meta campaigns (Meta-reported)"), ("$20.6K", "in Shopify sales from 162 orders"), ("300 → 5.1K", "Instagram followers"), ("85%", "of email revenue from automations")],
         gallery=["onyi-shopify", "onyi-omnisend", "onyi-before", "onyi-after", "onyi-content"]),
    dict(slug="marlo-pets", name="Marlo Pets", kind="Australian pet-supplement brand", tag="Growth marketing & content", color="teal",
         cats="social content", cover="marlo-content",
         challenge="A dog supplement brand made in Australia, looking to grow an engaged audience of dog owners on Instagram.",
         did="We planned and produced the brand's social content, mixing product education, customer stories and short-form video, to grow its Instagram audience.",
         stats=[("2.1×", "Instagram followers, 1,604 to 3,440")],
         gallery=["marlo-before", "marlo-after"]),
    dict(slug="coach-for-success", name="Coach for Success", kind="Executive leadership coach", tag="Funnel, content & copy", color="peach",
         cats="funnels content", cover="sarah-after",
         challenge="She wasn't attracting qualified leads, and her social media wasn't set up to turn followers into clients.",
         did="We built her content strategy and content pillars, then a full funnel: ad creative direction, a sales landing page, lead nurturing and the email copy that leads to conversion, plus webinar campaign videos.",
         stats=[("5", "new clients for a $5,000 coaching programme"), ("+43%", "Instagram followers, 759 to 1,087")],
         gallery=["logo-coach-for-success"]),
    dict(slug="lets-get-cookery", name="Let's Get Cookery", kind="Children's book brand", tag="Branding & content", color="sage",
         cats="content", cover="cookery-content",
         challenge="A new children's book needed a social presence that would introduce its characters to parents.",
         did="We created a branded, illustrated content series that introduces the book's characters and story to parents in a consistent look.",
         stats=[], gallery=[]),
]
PROJ = {p["slug"]: p for p in PROJECTS}

# service slug -> (project slug, angle, images, stat indexes)
HIGHLIGHTS = {
    "social-media-management": ("bella-books", "We doubled Bella Books' Instagram audience while rebuilding their marketing, from 43K to 86.2K followers.", ["bella-before", "bella-after"], [2, 0]),
    "content-strategy": ("onyi-africa", "We built Onyi Africa's content system from scratch, so every post feeds the ads, the email list and repeat sales.", ["onyi-before", "onyi-after"], [2, 1]),
    "content-creation": ("marlo-pets", "Product education, customer stories and short-form video that more than doubled Marlo Pets' Instagram audience.", ["marlo-content", "marlo-after"], [0]),
    "copywriting": ("bella-books", "New offers, product messaging and a full email system for Bella Books, behind ₦123.77M in sales.", ["bella-shopify"], [0, 1]),
    "marketing-strategy": ("bella-books", "A full marketing rebuild, from offers and pricing to tracking and email, behind ₦123.77M in sales.", ["bella-shopify"], [0, 1]),
    "campaigns": ("bella-books", "Brand campaigns that kept Bella Books' sales climbing. One campaign reel alone reached 323,872 views.", ["bella-reel"], [1, 0]),
    "paid-ads": ("onyi-africa", "Meta campaigns for our own fashion brand, with top campaigns returning up to 20× ad spend.", ["onyi-meta-ads"], [0, 1]),
    "funnel-building": ("bella-books", "We moved Bella Books from WooCommerce to Shopify with proper tracking, then built the offers and email flows behind +118% sales.", ["bella-shopify"], [1, 0]),
    "marketing-automation": ("onyi-africa", "Omnisend email flows for Onyi Africa, where automations bring in 85% of email revenue.", ["onyi-omnisend"], [3, 1]),
}

TESTIMONIALS = [
    ("Ella consistently exceeded the growth targets we set for her, and helped us gain thousands of new followers through a thoughtful, proactive approach. … We wouldn't be where we are today without her.", "Organic Instagram growth"),
    ("Working with Ella has been a game-changer for my brand. … She doesn't just offer generic advice; she provides a clear, actionable roadmap that bridges the gap between where you are and where you want to be.", "Social media management & strategy"),
    ("It has been a pleasure working with Ella. She keeps me on top of my marketing game, even during times when I am overwhelmed. She has found a way to create a system to ensure that my marketing needs are exceeding my expectations!", "Social media & marketing strategy"),
    ("Ella is a great asset to the team. Her work is always well-developed, strategic and she accepts feedback to improve the overall product.", "Social media content creation"),
    ("Meeting Ella feels transformative, as if most of my problems have been resolved. … She listens with patience and offers exactly what you need. I would wholeheartedly rehire her!", "Video & marketing flyer"),
    ("Detail oriented, happy with the results. Good account growth. Will use again.", "Ongoing social media marketing"),
    ("I would take every opportunity again to work with Omeh. She is amazing!", "Instagram sales & marketing"),
]

LOGOS = [("logo-onyi", "Onyi Africa"), ("logo-bella-books", "Bella Books"), ("logo-coach-for-success", "Coach for Success"),
         ("logo-uncorked", "Uncorked Conversations"), ("logo-lovestone", "Lovestone"), ("logo-house", "Conquer Brand")]


# =================================================================== SEASONAL OFFERS
# Change this block each season (Christmas -> New Year -> ...). The /offers/ page,
# the homepage bar, the footer link and the sitemap all read from here.
# The offer landing pages themselves are hand-built HTML in site/offers/<slug>/.
OFFERS_SEASON = "Christmas offers"
OFFERS = [
    {"slug": "social-media", "name": "Done-for-you social media",
     "deal": "Pay 3 months upfront and save up to 40%",
     "text": "Social media run for you, end to end, so your products get seen by the people ready to buy them.",
     "color": "lemon"},
    {"slug": "growth", "name": "Growth system: social, ads, email and funnels",
     "deal": "20% off your first month",
     "text": "Social media, paid ads, email and funnels run as one system for e-commerce brands ready to scale.",
     "color": "peach"},
]


# =================================================================== RESOURCES (menu: Resources ▾)
# Fill these in as resources and products launch. Each one appears in the Resources
# menu, its hub page and the sitemap automatically. Empty lists stay hidden.
# dict(slug=, name=, short=, text=, color=, url=)  (url optional, defaults to /resources/<slug>/)
# ghl_form: the GoHighLevel form id. Until it is set, the resource shows as "Coming soon"
# and gets no download page.
FREE_RESOURCES = [
    dict(slug="viral-product-playbook", name="The Viral Product Playbook", color="lemon", ghl_form="P84YFucsRjUMdgVwgle9",
         text="A social media content strategy that gets your products seen by strangers, shared in DMs and bought. 12 pages, with a 30-day action plan."),
]
# url: checkout or product page. Until it is set, the product shows as "Coming soon".
PRODUCTS = [
    dict(slug="meta-ads-profit-kit", name="Meta Ads Profit Kit", color="orange", url="/resources/paid/meta-ads-profit-kit/", checkout="https://buy.stripe.com/3cIaEZ2RvbtXg1O33V6oo0a", price="$67",
         text="Know exactly what you can spend, what to launch and when to scale. A profit calculator, campaign blueprint, ad templates and fix-it checklists for product brands."),
    dict(slug="email-flows-that-sell", name="Email Flows That Sell", color="sage", url="/resources/paid/meta-ads-profit-kit/#buy", price="+$27 with the Ads Kit",
         text="Five done-for-you email flows, from welcome to win-back, written and ready to load into your email platform. Available now with the Meta Ads Profit Kit."),
    dict(slug="content-kit", name="90-Day E-commerce Content Kit", color="lemon", url="",
         text="90 post ideas, caption templates, a hook bank and Canva templates for product brands."),
    dict(slug="launch-playbook", name="Launch & Sale Playbook", color="peach", url="",
         text="Our waitlist-to-launch method for drops and seasonal sales, with ad, email and story templates."),
    dict(slug="followers-to-buyers", name="Followers to Buyers Workshop", color="lpeach", url="",
         text="A recorded workshop that pulls the whole system together, with every kit included."),
]


# =================================================================== PAID PRODUCT PAGES
# checkout: the Stripe payment link. Until it is set the page is hidden (noindex, not listed).
ADS_KIT = dict(
    slug="meta-ads-profit-kit", name="Meta Ads Profit Kit", price="$67", checkout="https://buy.stripe.com/3cIaEZ2RvbtXg1O33V6oo0a",
    checkout_bundle="https://buy.stripe.com/4gM28t77LbtXcPC9sj6oo0b", bundle_price="$94",
    access=("access-247cb84f19", "access-341c8d98f7", "access-1fffd9e659"), files_dir="kit-9f5e6c6a4d", flows_dir="flows-5d1b7e0c3a",
    addon=("Email Flows That Sell", "$27", "Five ready-written email flows (welcome, abandoned cart, post-purchase, win-back, VIP) to turn the buyers your ads bring in into repeat customers. Get both for $94 and save on buying them separately."),
    pains=[
        "You boost posts or run ads, get likes and clicks, and almost no sales.",
        "You can't say what you can afford to pay for one customer, so you don't know if an ad is profitable or just busy.",
        "Every time you raise the budget, your cost per sale shoots up and you panic and switch it off.",
        "Your ads report says one thing, your store says another, and you don't know which to believe.",
        "You've paid a freelancer or agency before and still don't understand what was done with your money.",
    ],
    inside=[
        ("Ads Profit Calculator", "Spreadsheet", "Enter your price, product cost, shipping and monthly costs. It tells you your break-even ROAS, the most you can pay per sale, your daily budget and how many sales you need to hit your goal. In dollars, for any product brand.", "orange"),
        ("The Meta Ads Profit Playbook", "PDF guide", "The 5-stage system we run for clients and our own brand: know your numbers, build your audiences, build your creative, match your landing page, then read the data and fix the right thing.", "lemon"),
        ("Campaign Blueprint", "Step-by-step setup", "The exact testing campaign to launch first, how to split your budget, what to name everything, and the rules for when to scale, hold or switch off an ad.", "sage"),
        ("Creative Brief Pack", "10 briefs + 30 hooks", "Fill-in briefs for video, static, carousel and customer-video ads, plus 30 hook and ad copy templates for product brands. Hand them to a creator or shoot them yourself.", "peach"),
        ("Fix-It Checklist", "Troubleshooting guide", "Low clicks, expensive clicks, clicks but no sales, sales that stop when you scale: what each problem means and exactly what to change.", "lpeach"),
        ("Weekly Ads Scorecard", "Spreadsheet", "The handful of numbers to check every 3 days, with the targets to aim for, so you stop guessing and stop checking Ads Manager every hour.", "gold"),
    ],
    who=["You sell physical products online (Shopify, WooCommerce or similar)", "You already have sales at full price and want ads to bring more", "You run ads yourself or are about to start", "You want to understand your numbers, not hand your money to someone and hope"],
    notfor=["You haven't sold your product to strangers at full price yet", "You're looking for one trick to fix everything overnight", "You want ads to run without ever looking at them"],
    faqs=[
        ("Is this for beginners?", "Yes. It starts with the numbers and the setup, and explains every term. If you already run ads, the calculator, blueprint and fix-it checklist will show you where your money is leaking."),
        ("How much ad budget do I need?", "The calculator tells you. It works out a starting daily budget from your own prices and margins, so you test with an amount that makes sense for your store instead of a number from a YouTube video."),
        ("Does it work for my store platform?", "Yes. It works with Shopify, WooCommerce and any store where you can install the Meta Pixel. The examples use e-commerce brands selling physical products."),
        ("How do I get it?", "Pay securely through Stripe and you go straight to your download page. The guides are PDFs, and the calculator and scorecard are spreadsheets that open in Google Sheets or Excel. Bookmark the page so you can download them again."),
        ("What is the Email Flows add-on?", "Five ready-written email flows (13 emails) that turn the customers your ads bring in into repeat buyers. Choose the kit plus flows for $94 instead of $67. Most stores make their second sale through email, not ads."),
        ("Can you just run the ads for me?", "Yes. If you'd rather hand it off, Artlify runs Meta ads, content and email for e-commerce brands. Tell us about your brand on our Work With Us page."),
    ],
)
