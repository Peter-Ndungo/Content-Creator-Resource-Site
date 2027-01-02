# -*- coding: utf-8 -*-
"""Metadata for published Nightshift articles.

Bodies live in tools/article_body*.html. Reading time is calculated from the
body text by the generator, so it always matches the page.
"""

ARTICLES = [
    {
        "file": "article.html",
        "section_slug": "business-finance",
        "section_name": "Business &amp; Finance",
        "kicker": "Business &amp; Finance — Essay",
        "format": "Essay",
        "title": "What a fan is <em>actually</em> paying for",
        "title_plain": "What a fan is actually paying for",
        "stand": "It isn’t the photograph. It’s the eight minutes in which someone is thinking only about you — and that is a service with a price, a cost and a limit.",
        "description": "A pricing essay for people who hate pricing: the three levers behind a page's revenue, the discount trap, and how to raise a price without losing the room.",
        "image": "assets/art/drapery.svg",
        "image_alt": "Deep wine silk falling in loose folds, lit from one side.",
        "image_caption": "silk study no. 3. Original Nightshift illustration.",
        "body_file": "article_body.html",
        "tags": ["Pricing", "Business &amp; Finance", "Subscriptions", "Long read"],
        "related_aside": "Two guides and the full section that support this essay.",
        "related": [
            ("Guides · Template", "The rate card, rebuilt", "One page for your time, your archive and your attention, with the formula this essay describes.", "guides.html#templates"),
            ("Guides · Template", "The price-rise message", "Three sentences: the change, the protection, the reason. No scarcity theatre.", "guides.html#templates"),
            ("Section · Money", "Business &amp; Finance", "The full section: published articles and the coverage in preparation.", "business-finance.html"),
        ],
    },
    {
        "file": "planning-a-shoot.html",
        "section_slug": "content-creation",
        "section_name": "Content Creation",
        "kicker": "Content Creation — Craft guide",
        "format": "Craft guide",
        "title": "A shoot you can <em>finish</em> in one evening",
        "title_plain": "A shoot you can finish in one evening",
        "stand": "A small, repeatable way to plan a shoot around one light source, a six-frame shot list and the time you actually have. No studio, no all-nighter.",
        "description": "A practical guide to planning a shoot you can finish in one evening: one light source, a six-frame shot list, a 90-minute plan and an edit with restraint.",
        "image": "assets/art/studio.svg",
        "image_alt": "A quiet work desk at night: books, a mug, a notebook and a phone glowing warmly under a lamp.",
        "image_caption": "the desk before the shoot. Original Nightshift illustration.",
        "body_file": "article_body_shoot.html",
        "tags": ["Planning", "Lighting", "Content Creation", "Craft"],
        "related_aside": "The section, a template and related reading.",
        "related": [
            ("Section · Craft", "Content Creation", "The full section: published articles and the coverage in preparation.", "content-creation.html"),
            ("Guides · Template", "The custom brief", "Five questions that make a shoot brief clear before you start.", "guides.html#templates"),
            ("Work · Business &amp; Finance", "What a fan is actually paying for", "How to price your time so a planned evening of work counts.", "article.html"),
        ],
    },
    {
        "file": "choosing-a-platform.html",
        "section_slug": "platforms-marketing",
        "section_name": "Platforms &amp; Marketing",
        "kicker": "Platforms &amp; Marketing — Working guide",
        "format": "Working guide",
        "title": "Choose a platform by how you can <em>leave</em> it",
        "title_plain": "Choose a platform by how you can leave it",
        "stand": "Reach is the easy number to compare. Payout terms, content rules and the exit you can actually use matter more — and they are written down before you join.",
        "description": "Reach is the easy number to compare. This guide explains how payout terms, content rules and an exit plan should decide where you publish.",
        "image": "assets/art/room.svg",
        "image_alt": "A dressing-room mirror ringed with warm bulbs, reflected light on a dark table.",
        "image_caption": "the dressing-room mirror. Original Nightshift illustration.",
        "body_file": "article_body_platform.html",
        "tags": ["Platforms", "Payouts", "Marketing", "Migration"],
        "related_aside": "The section, a checklist and the article next door.",
        "related": [
            ("Section · Reach", "Platforms &amp; Marketing", "The full section: published articles and the coverage in preparation.", "platforms-marketing.html"),
            ("Work · Safety &amp; Wellbeing", "The first 48 hours after a leak", "What to do if an account or audience turns against you.", "handling-a-leak.html"),
            ("Guides · Template", "The 48-hour leak plan", "A calm, ordered checklist for a bad day.", "guides.html#templates"),
        ],
    },
    {
        "file": "handling-a-leak.html",
        "section_slug": "safety-wellbeing",
        "section_name": "Safety &amp; Wellbeing",
        "kicker": "Safety &amp; Wellbeing — Practical guide",
        "format": "Practical guide",
        "title": "The first 48 hours <em>after a leak</em>",
        "title_plain": "The first 48 hours after a leak",
        "stand": "A calm order of events for a bad day: preserve the evidence, ask for removal, do not pay, and do not go through it alone.",
        "description": "A calm order of events for the first 48 hours after intimate images are shared without consent: preserve evidence, ask for removal, do not pay, and find support.",
        "image": "assets/art/glass.svg",
        "image_alt": "A single glass of red wine on a dark table, lit from one side.",
        "image_caption": "still life in low light. Original Nightshift illustration.",
        "body_file": "article_body_leak.html",
        "tags": ["Safety", "Privacy", "Takedowns", "Support"],
        "related_aside": "A checklist, the full section and a set of scripts.",
        "related": [
            ("Guides · Template", "The 48-hour leak plan", "The same sequence as a plain-text checklist you can download and keep.", "guides.html#templates"),
            ("Section · Care", "Safety &amp; Wellbeing", "The full section: published articles and the coverage in preparation.", "safety-wellbeing.html"),
            ("Guides · Template", "Scripts for saying no", "Twelve replies for requests you do not want to answer.", "guides.html#templates"),
        ],
    },
]

ARTICLES_BY_FILE = {a["file"]: a for a in ARTICLES}
