# -*- coding: utf-8 -*-
"""All website copy for Artlify lives here. Edit text here, then rebuild."""

SITE = {
    "name": "Artlify",
    "legal_name": "Artlify Agency",
    # >>> Replace with the real domain before launch (no trailing slash) <<<
    "url": "https://artlifyagency.com",
    "tagline": "Marketing agency for coaches & growing brands",
    "description": "Artlify is a full-service marketing agency for coaches and growing brands — social media management, content strategy and creation, copywriting, paid ads, campaigns, funnels and marketing automation, personalised to your brand.",
    "email": "admin@artlifyagency.com",
    "phone": "+2348142133113",            # WhatsApp + calls, international format
    "phone_display": "+234 814 213 3113",
    "instagram": "https://www.instagram.com/artlifyagency",
    "linkedin": "https://www.linkedin.com/company/artlify/",
    "founder_linkedin": "https://www.linkedin.com/in/emmanuella-omeh-5546641a6/",
    "ga_id": "G-13HFLWTRSM",       # Google Analytics 4 measurement ID
    "ghl_survey_id": "s4qsuf3DFuwUBiiDdayp",  # GoHighLevel survey on Work With Us (takes priority over Tally)
    "tally_id": "VpEyD6",         # e.g. "w4XyZ1" from https://tally.so/r/w4XyZ1
    "founded": "2024",
    "updated": "2026-11-15",
}

# ---------------------------------------------------------------- SERVICES
# colour keys: orange, gold, sage, peach, lemon, teal, lpeach, cream
SERVICES = [
    dict(slug="social-media-management", name="Social Media Management", short="Social Media", icon="chat", color="orange",
         title="Social Media Management for Coaches & Brands | Artlify",
         h1="Social media management that builds a community, not just a feed.",
         meta="Done-for-you social media management for coaches and brands on Instagram, LinkedIn, TikTok and Facebook — planning, posting, engagement and monthly reporting.",
         card="Planning, posting, engagement and reporting across the platforms your audience actually uses.",
         intro=["Showing up consistently on social media is one of the most reliable ways to build trust — and one of the hardest things to keep up while you run a business. Artlify takes the day-to-day off your plate.",
                "We plan your content calendar, write and schedule your posts, engage with your community and report back on what is working, so your brand stays visible, organised and on-message every week."],
         included=["Platform audit and profile optimisation", "Monthly content calendar aligned to your goals", "Captions, hashtags and scheduling", "Community management and engagement", "Story and Reel planning", "Monthly performance report and recommendations"],
         platforms=["Instagram", "LinkedIn", "TikTok", "Facebook", "Pinterest", "X"],
         faqs=[("Which platforms do you manage?", "We manage Instagram, LinkedIn, TikTok, Facebook, Pinterest and X. We will recommend the platforms that make most sense for your audience rather than asking you to be everywhere."),
               ("Do you create the content too?", "Yes. Social media management can be paired with our content creation service, or we can work with content your team already produces."),
               ("How often will you post?", "Posting frequency is agreed during strategy and depends on your goals, platform and budget. Consistency matters more than volume.")]),
    dict(slug="content-strategy", name="Content Strategy", short="Strategy", icon="bulb", color="gold",
         title="Content Strategy Agency for Coaches & Brands | Artlify",
         h1="A content strategy that gives every post a purpose.",
         meta="Content strategy for coaches and brands: audience research, content pillars, messaging, formats and a clear plan that turns attention into enquiries and sales.",
         card="Audience research, content pillars and a clear plan so every post works toward a goal.",
         intro=["Posting without a strategy is like driving without a map. You might move, but rarely in the direction you want.",
                "We research your audience, clarify your message and build content pillars, formats and a publishing rhythm designed around your business goals — whether that is awareness, leads, launches or sales."],
         included=["Audience and competitor research", "Brand voice and messaging guide", "Content pillars and themes", "Format and platform recommendations", "Quarterly content roadmap", "KPIs and measurement plan"],
         platforms=[],
         faqs=[("What do I receive at the end?", "You receive a written content strategy covering your audience, messaging, content pillars, formats, platforms, publishing rhythm and the metrics we will use to measure success."),
               ("Can you execute the strategy as well?", "Yes. Most clients pair strategy with content creation, social media management or paid ads so the plan is put into action."),
               ("Is this suitable for new brands?", "Absolutely. A clear strategy early on saves time and budget later.")]),
    dict(slug="content-creation", name="Content Creation", short="Content", icon="megaphone", color="sage",
         title="Content Creation Agency | Reels, Carousels & Graphics | Artlify",
         h1="Content people stop scrolling for.",
         meta="Content creation for coaches and brands: Reels and short-form video, carousels, graphics, shoot direction and brand-consistent design.",
         card="Reels, carousels, graphics and short-form video that look like you and speak to your audience.",
         intro=["Great content is recognisable before anyone reads the name on it. We create on-brand content that feels like you, speaks to your audience and gives them a reason to act.",
                "From short-form video and carousels to graphics and campaign assets, every piece is designed around your strategy, your brand identity and the platform it will live on."],
         included=["Short-form video and Reels editing", "Carousels and educational posts", "Branded graphics and templates", "Campaign and launch assets", "Shoot planning and creative direction", "Content repurposing across platforms"],
         platforms=[],
         faqs=[("Do you film content?", "We plan shoots, provide scripts and creative direction, and edit footage you or your team record. On-location production can be arranged for larger projects."),
               ("Will the content match my brand?", "Yes. We work from your brand guidelines — or help you define them — so everything stays consistent."),
               ("Can you repurpose my existing content?", "Yes. We turn long-form videos, podcasts, webinars and blog posts into platform-ready content.")]),
    dict(slug="copywriting", name="Copywriting", short="Copywriting", icon="pen", color="peach",
         title="Copywriting Services | Website, Sales Page & Ad Copy | Artlify",
         h1="Words that sound like you — and sell like you mean it.",
         meta="Conversion copywriting for coaches and brands: website copy, sales pages, email sequences, ad copy and social captions written in your brand voice.",
         card="Website, sales page, email and ad copy written in your voice and built to convert.",
         intro=["Your copy does the selling when you are not in the room. It should sound like you, speak to your audience's real problems and make the next step obvious.",
                "We write clear, persuasive copy for websites, sales pages, emails, ads and social — grounded in research and shaped by your brand voice."],
         included=["Website and landing page copy", "Sales pages and offer positioning", "Email sequences and newsletters", "Paid ad copy and hooks", "Social captions", "Brand voice guidelines"],
         platforms=[],
         faqs=[("How do you capture my voice?", "We start with a voice discovery session and review your existing content, then write and refine with your feedback."),
               ("Do you write SEO copy?", "Yes. We write website and blog copy with search intent and keywords in mind, without sacrificing readability."),
               ("How many revisions are included?", "Revision rounds are agreed in your proposal, so expectations are clear from the start.")]),
    dict(slug="marketing-strategy", name="Marketing Strategy", short="Marketing Strategy", icon="target", color="teal",
         title="Marketing Strategy Agency for Coaches & Brands | Artlify",
         h1="A marketing strategy built around your brand — not a template.",
         meta="Marketing strategy for coaches and growing brands: positioning, offers, channels, customer journey and a practical growth roadmap personalised to your business.",
         card="Positioning, offers, channels and a growth roadmap personalised to your business.",
         intro=["There is no one-size-fits-all approach to marketing. What works for one brand can be wasted budget for another.",
                "We look at your business, offer, audience and goals, then build a practical marketing strategy that tells you exactly where to focus, what to say and which channels to invest in."],
         included=["Business and marketing audit", "Positioning and offer clarity", "Ideal customer profiles", "Channel and budget recommendations", "Customer journey mapping", "90-day growth roadmap"],
         platforms=[],
         faqs=[("Who is marketing strategy for?", "Coaches, consultants, e-commerce brands and service businesses that want clarity before they spend more time or money on marketing."),
               ("How long does a strategy take?", "Timelines depend on scope and are confirmed in your proposal."),
               ("Do you help implement it?", "Yes. Our team can deliver every part of the strategy — content, social, ads, funnels and automation.")]),
    dict(slug="campaigns", name="Campaigns & Launches", short="Campaigns", icon="globe", color="lemon",
         title="Marketing Campaigns & Launch Strategy | Artlify",
         h1="Campaigns and launches that make some noise.",
         meta="Integrated marketing campaigns and product launches for coaches and brands — concept, content, ads, email and promotion planned and delivered end to end.",
         card="Integrated launches and campaigns — concept, content, ads and email working together.",
         intro=["Launching a programme, product or collection deserves more than a single post. Strong campaigns build anticipation, reach the right people and convert interest into action.",
                "We plan and run integrated campaigns across content, social, email and paid ads, so every channel tells the same story at the same time."],
         included=["Campaign concept and messaging", "Launch timeline and plan", "Waitlist and pre-launch strategy", "Content and creative assets", "Email and ad coordination", "Post-campaign reporting"],
         platforms=[],
         faqs=[("How far in advance should we plan a launch?", "The earlier the better. Starting early leaves room for audience building and a proper pre-launch phase."),
               ("Can you run seasonal campaigns like Black Friday?", "Yes. We plan seasonal and promotional campaigns, including waitlists, offers and ad support."),
               ("Do you work with our existing team?", "Yes. We can lead the campaign or collaborate with your in-house team.")]),
    dict(slug="paid-ads", name="Paid Ads & Sponsored Ads", short="Paid Ads", icon="chart", color="orange",
         title="Paid Ads Agency | Meta, Instagram, TikTok & Google Ads | Artlify",
         h1="Sponsored ads that reach the right people — and keep reaching them.",
         meta="Paid ads management for coaches and brands: Meta (Facebook & Instagram), TikTok, LinkedIn and Google ads — strategy, creative, targeting, testing and reporting.",
         card="Meta, TikTok, LinkedIn and Google ads — strategy, creative, testing and clear reporting.",
         intro=["Paid ads can grow a brand fast — or burn through budget fast. The difference is strategy, creative and constant optimisation.",
                "We plan, build and manage sponsored ad campaigns that match your goals, test creative and audiences, and report clearly on what your budget is achieving."],
         included=["Ad account and tracking setup", "Audience and targeting strategy", "Ad creative and copy", "Campaign build and launch", "A/B testing and optimisation", "Clear performance reporting"],
         platforms=["Meta (Facebook & Instagram)", "TikTok", "LinkedIn", "Google", "YouTube"],
         faqs=[("How much should I spend on ads?", "It depends on your goals, offer and market. We recommend a starting budget during strategy and scale based on results."),
               ("Is the ad spend included in your fee?", "No. Ad spend is paid directly to the platform, separate from our management fee."),
               ("How soon will I see results?", "We review paid ads from the first 30 days, once campaigns have had time to learn. From there we optimise and report on performance regularly.")]),
    dict(slug="influencer-sponsorships", name="Influencer & Sponsorships", short="Sponsorships", icon="puzzle", color="sage",
         title="Influencer Marketing & Brand Sponsorships | Artlify",
         h1="Partnerships that put your brand in front of the right audience.",
         meta="Influencer marketing and sponsorship management for brands and coaches — creator sourcing, outreach, briefs, negotiation, content approval and reporting.",
         card="Creator sourcing, outreach, briefs and sponsorship management with the right partners.",
         intro=["The right partnership borrows trust your audience already has. The wrong one wastes budget and dilutes your brand.",
                "We find creators and partners who genuinely fit your brand, manage outreach and negotiation, brief the content and track the results."],
         included=["Partner and creator research", "Outreach and negotiation", "Campaign briefs", "Content review and approval", "Sponsored post amplification", "Results reporting"],
         platforms=[],
         faqs=[("Do you work with micro-creators?", "Yes. Smaller, niche creators often have highly engaged audiences and can be a great fit."),
               ("Can you help us get sponsorship deals?", "We can also help creators and coaches package and pitch sponsorship opportunities to brands."),
               ("How do you measure influencer campaigns?", "We agree goals upfront and track reach, engagement, clicks, codes and conversions where possible.")]),
    dict(slug="funnel-building", name="Funnel Building", short="Funnels", icon="cart", color="gold",
         title="Sales Funnel Building Agency | Landing Pages & Funnels | Artlify",
         h1="Funnels that turn followers into leads — and leads into clients.",
         meta="Sales funnel building for coaches and brands: landing pages, lead magnets, opt-in forms, booking flows, checkout pages and email follow-up that convert.",
         card="Landing pages, lead magnets, booking flows and checkouts designed to convert.",
         intro=["Attention is only valuable if it leads somewhere. A funnel is the path that takes someone from discovering you to booking a call or buying.",
                "We map, design and build funnels — from landing pages and lead magnets to qualification forms, booking flows and checkout — then connect them to follow-up that keeps working."],
         included=["Funnel strategy and mapping", "Landing and sales page design", "Lead magnets and opt-ins", "Qualification forms and booking flows", "Checkout and upsell setup", "Analytics and conversion tracking"],
         platforms=["Systeme.io", "GoHighLevel", "Kajabi", "Shopify", "Tally", "Calendly"],
         faqs=[("Which funnel platforms do you use?", "We build on platforms such as Systeme.io, GoHighLevel, Kajabi, Shopify, Tally and Calendly, and will recommend what suits your business."),
               ("Do you write the funnel copy?", "Yes. Copywriting can be included, so pages and emails work together."),
               ("Can you fix an existing funnel?", "Yes. We audit underperforming funnels and improve the weak points.")]),
    dict(slug="marketing-automation", name="Marketing Automation", short="Automation", icon="bolt", color="teal",
         title="Marketing Automation Agency | Email, CRM & Workflows | Artlify",
         h1="Marketing automation that follows up while you sleep.",
         meta="Marketing automation for coaches and brands: email sequences, CRM setup, lead nurturing, segmentation and workflows that save time and convert more leads.",
         card="Email sequences, CRM workflows and lead nurturing that save time and convert.",
         intro=["Most leads are not ready to buy the first time they find you. Automation makes sure nobody slips through the cracks.",
                "We set up email sequences, CRM pipelines, tagging and workflows that nurture leads, onboard clients and recover lost sales — so your marketing keeps working in the background."],
         included=["CRM and pipeline setup", "Welcome and nurture sequences", "Lead tagging and segmentation", "Booking and reminder automations", "Abandoned cart and re-engagement flows", "Workflow documentation"],
         platforms=["Systeme.io", "GoHighLevel", "Klaviyo", "Mailchimp", "Zapier", "Make"],
         faqs=[("Which tools do you work with?", "We work with tools including Systeme.io, GoHighLevel, Klaviyo, Mailchimp, Zapier and Make."),
               ("Do you write the emails?", "Yes. We write and design the emails as well as building the automations."),
               ("Will I be able to manage it myself?", "Yes. We document every workflow and walk you through it at handover.")]),
]

AUDIENCES = [
    ("coaches", "Coaches & Consultants", "Be booked.", "orange",
     "You are the brand. We help coaches, consultants and course creators build authority on social media, fill their calendars with qualified calls and launch programmes with confidence — without sounding like everyone else in their niche."),
    ("ecommerce", "E-commerce Brands", "Be bought.", "teal",
     "From product launches to paid ads and seasonal campaigns, we help e-commerce brands turn scroll-stopping content into sales — with creative, targeting and funnels built around your products and your customers."),
    ("business", "Growing Businesses", "Be known.", "gold",
     "Service businesses, startups and personal brands that are ready to grow: we bring strategy, consistency and full-stack execution, so your marketing finally feels organised and accountable."),
]

PROCESS = [
    ("Discover", "We learn your business, audience, goals and what has or has not worked before."),
    ("Strategise", "We build a personalised plan — channels, message, content and budget."),
    ("Create", "Our team produces the content, copy, ads and funnels that bring the plan to life."),
    ("Launch", "We go live, coordinate every channel and keep you in the loop."),
    ("Optimise", "We measure, report and improve continuously, month after month."),
]

WHY = [
    ("Personalised, never templated", "Every brand gets a strategy built around its audience, offer and goals. No copy-and-paste playbooks."),
    ("Full-stack under one roof", "Strategy, content, social, ads, funnels and automation working together, so nothing gets lost between agencies."),
    ("Organised and transparent", "Clear plans, timelines and reporting. You always know what we are doing and why."),
    ("Fun to work with", "Marketing should feel collaborative and energising. We bring good ideas and good vibes."),
]

ENGAGEMENTS = [
    ("Project", "The One-Off Project", "A defined piece of work, such as a strategy, a funnel, a launch or a campaign, delivered end to end."),
    ("Most popular", "The Monthly Retainer", "One service or several, such as content plus ads, managed by one team with monthly reporting."),
    ("Full-stack", "The Growth Partnership", "Strategy, content, ads, funnels and automation combined into one growth system for your brand."),
]

IMPACT = [
    ("$500K+", "Revenue generated for the brands we've worked with"),
    ("2×", "Bella Books' Instagram audience, 43K to 86.2K"),
    ("20×", "Return on ad spend on our top Meta campaigns"),
    ("5.0★", "Rating across our client reviews"),
]

FAQS = [
    ("What does Artlify do?", "Artlify is a full-service marketing agency. We help coaches and growing brands with marketing strategy, social media management, content strategy and creation, copywriting, campaigns, paid ads, influencer and sponsorship marketing, funnel building and marketing automation."),
    ("Who do you work with?", "We work with coaches, consultants, course creators, e-commerce brands and growing service businesses. Our approach is personalised, so we tailor every engagement to the brand in front of us."),
    ("Do you offer one-off projects or only retainers?", "Both. We take on one-off projects, such as a funnel build, a launch campaign or a content strategy, and monthly retainers for one service or several. Retainers have a three-month minimum."),
    ("How much do your marketing services cost?", "Our fees typically range from $500 to $10,000 (USD), depending on the services, platforms and volume of work. Depending on the engagement, we quote a monthly fee or a total for the agreed work. Share your goals through our enquiry form and we'll recommend the right mix and send a tailored proposal."),
    ("Is ad spend included in your fees?", "No. You pay Meta and other platforms directly from your own card, and the ad accounts stay in your name. Our fee covers strategy, creative, setup, management and reporting."),
    ("What is the minimum contract length, and how do I cancel?", "Retainers have a three-month minimum. After that, you can cancel with one month's notice. One-off projects run for the agreed scope."),
    ("How soon will I see results?", "It depends on the service. For paid ads, we review progress from the first 30 days. Social media usually takes around 90 days to show meaningful growth. We'll agree what to measure before we start."),
    ("Who owns my ad accounts and content if we stop working together?", "You keep your ad accounts, pages and all the content created for your brand. You also receive a complete folder of the marketing materials we created, plus your marketing strategy document."),
    ("Do you work with clients outside your country?", "Yes. We work remotely with clients around the world and plan communication around your time zone."),
    ("How quickly can we get started?", "After our strategy call and your approval of the proposal, we schedule onboarding. Start dates depend on scope and current capacity."),
    ("How do we get started?", "Fill in the Work With Us form. We review every enquiry, then invite suitable brands to a strategy call to talk through goals and next steps."),
]

# ---------------------------------------------------------------- BLOG
# Blog articles live in posts/*.md (front matter + markdown). See posts/README.md.

AUTHOR = dict(
    name="Emmanuella Omeh",
    role="Founder, Artlify",
    bio="Emmanuella Omeh is the founder of Artlify. She has spent three years on Upwork, where she has earned over $100,000 and trained more than 1,000 freelancers, and now leads Artlify's strategy for coaches and growing brands.",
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
         desc="Practical social media and content guides for coaches and e-commerce brands: strategy, content pillars, posting rhythm, captions, UGC and measuring ROI.",
         intro="Practical guides to social media and content that actually brings in clients and customers: strategy, content pillars, posting rhythm, captions, UGC and how to measure what's working.",
         services=["social-media-management", "content-strategy", "content-creation"]),
    dict(slug="meta-ads", name="Meta Ads & Paid Campaigns", short="Meta Ads", color="gold",
         title="Meta Ads Guides: Facebook & Instagram Advertising | Artlify Blog",
         desc="Facebook and Instagram ads guides for coaches and e-commerce brands: budgets, targeting, creative, ROAS, retargeting and fixing ads that aren't working.",
         intro="Step-by-step guides to Facebook and Instagram ads: how much to spend, how to target, which creative converts, what a good ROAS looks like, and how to fix ads that aren't working.",
         services=["paid-ads", "campaigns", "influencer-sponsorships"]),
    dict(slug="funnels-automation", name="Funnels & Automation", short="Funnels", color="teal",
         title="Sales Funnels & Marketing Automation Guides | Artlify Blog",
         desc="Guides to sales funnels, lead magnets, landing pages, email flows and marketing automation for coaches and e-commerce brands.",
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
    dict(slug="coach-for-success", name="Coach for Success", kind="Executive leadership coach", tag="Funnel, content & copy", color="peach",
         cats="funnels content", cover="sarah-after",
         challenge="She wasn't attracting qualified leads, and her social media wasn't set up to turn followers into clients.",
         did="We built her content strategy and content pillars, then a full funnel: ad creative direction, a sales landing page, lead nurturing and the email copy that leads to conversion, plus webinar campaign videos.",
         stats=[("5", "new clients for a $5,000 coaching programme"), ("+43%", "Instagram followers, 759 to 1,087")],
         gallery=["logo-coach-for-success"]),
    dict(slug="marlo-pets", name="Marlo Pets", kind="Australian pet-supplement brand", tag="Growth marketing & content", color="teal",
         cats="social content", cover="marlo-content",
         challenge="A dog supplement brand made in Australia, looking to grow an engaged audience of dog owners on Instagram.",
         did="We planned and produced the brand's social content, mixing product education, customer stories and short-form video, to grow its Instagram audience.",
         stats=[("2.1×", "Instagram followers, 1,604 to 3,440")],
         gallery=["marlo-before", "marlo-after"]),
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
    "copywriting": ("coach-for-success", "We wrote the sales landing page and nurture emails that took a leadership coach to her first five $5,000 clients.", ["sarah-after"], [0]),
    "marketing-strategy": ("bella-books", "A full marketing rebuild, from offers and pricing to tracking and email, behind ₦123.77M in sales.", ["bella-shopify"], [0, 1]),
    "campaigns": ("bella-books", "Brand campaigns that kept Bella Books' sales climbing. One campaign reel alone reached 323,872 views.", ["bella-reel"], [1, 0]),
    "paid-ads": ("onyi-africa", "Meta campaigns for our own fashion brand, with top campaigns returning up to 20× ad spend.", ["onyi-meta-ads"], [0, 1]),
    "funnel-building": ("coach-for-success", "An end-to-end funnel, from ad creative to landing page to nurture emails, that landed five clients on a $5,000 programme.", ["sarah-after"], [0, 1]),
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

LOGOS = [("logo-onyi", "Onyi Africa"), ("logo-coach-for-success", "Coach for Success"), ("logo-bella-books", "Bella Books"),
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
    access=("access-247cb84f19", "access-341c8d98f7"), files_dir="kit-9f5e6c6a4d", flows_dir="flows-5d1b7e0c3a",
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
