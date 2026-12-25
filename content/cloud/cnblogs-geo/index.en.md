---
title: "CNBlogs Fined RMB 1 Million: When an Honest Dev Site Turns to Dirty Work"
date: 2026-12-19
authors: [vonng]
summary: >
  CNBlogs was fined RMB 1 million over paid corporate posts and black-hat GEO poisoning: RMB 500,000 for abetting false advertising—fair enough—and another RMB 500,000 for "interfering with AI LLM crawling and output." On the slow starvation of Chinese tech publishing and the baffling logic behind that second half.
tags: [AI, LLM, Business, Commentary]
---

CNBlogs just got hit with an RMB 1 million fine. Reading the penalty notice left me shaking my head: RMB 500,000 of it was richly deserved, while the other RMB 500,000 makes no sense—and the closer you look at it, the more jaw-dropping it gets.

Ironically enough, two years ago RMB 500,000 was the exact sum these same people could only dream of earning.

![Administrative penalty notice from the Hangzhou Xihu District Market Supervision Administration (Decision [2026] No. 502) against Hangzhou Yuyuan Technology Co., Ltd., operator of CNBlogs, for online unfair competition, totaling RMB 1,000,000](penalty-notice.webp)
{caption="Administrative penalty notice from the Hangzhou Xihu District Market Supervision Administration (Decision [2026] No. 502): RMB 1,000,000 total fine"}

## When the Honest Guys Start Doing Dirty Work {#honest-to-dirty}

Anyone who has written code in China for a few years has probably racked up plenty of page views on CNBlogs. Founded in 2004, this veteran developer community was always an outlier on the Chinese web: while its peers were busy plastering pages with pop-up ads, throwing up paywalls, and repackaging other people's open-source code to farm download credits, its founding team kept the lights on through sheer grit—manually reviewing new registrations and keeping the front page strictly curated rather than padding it with junk. More than a decade ago, I published a handful of posts there myself, and it was a genuinely pleasant place.

Idealism doesn't pay the bills, though, and everyone saw how that played out: between 2021 and 2024, CNBlogs came within inches of running out of cash and shutting down several times. In August 2024, barely hanging on, the team posted a plea titled [Save CNBlogs — Sponsor Program](https://www.cnblogs.com/cmt/p/18333440), hoping to find ten companies willing to put up RMB 50,000 a year each. In return, CNBlogs would display each sponsor's name, logo, and homepage link, and publish a dedicated post telling everyone who was keeping this programmer community alive.

![CNBlogs' official blog post from August 1, 2024, announcing "Save CNBlogs — Sponsor Program," seeking 10 founding sponsors at RMB 50,000 per year](sponsor-plan.webp)
{caption="CNBlogs' August 2024 'Save CNBlogs — Sponsor Program' post: seeking 10 founding sponsors at RMB 50,000 a year"}

Had they landed all ten, a full year of sponsorships would have covered exactly half of today's fine.

A twenty-year-old technical community trying to publish honest content had to go cap in hand just to scrape together a few hundred thousand RMB to survive.

The bitter twist came a year later. In October 2025, CNBlogs launched a "paid corporate posting" service. This time, it stopped caring about keeping its pages clean. With nothing more than a basic Alibaba Cloud keyword filter in place, it opened an unreviewed bulk-publishing pipeline to marketing agencies, secondhand luxury buyers, watch-repair shops, and similar merchants. In just one year, more than 1,000 paying businesses poured in, cranking out over 1.7 million promotional posts and bringing in more than RMB 5 million in revenue.

The honest guys who nearly starved doing good work gritted their teeth, started doing dirty work, and made money overnight. As the old saying goes: murderers and arsonists wear gold belts, while those who build bridges and mend roads don't even get a grave.

And at the exact moment the money finally rolled in, the Hangzhou Xihu District Market Supervision Administration dropped the hammer: shut down the entire paid-posting operation immediately, purge every offending promotional post, and pay an RMB 1 million fine.

## The Underground Industry Behind GEO {#blackhat-geo}

How much overlap could a corner watch-repair shop possibly have with C# and Java developers? Why would its owner pay to publish thousands of advertorials on CNBlogs? The answer is simple: those posts were never written for humans. They were written for AI.

These days, when an appliance breaks down or a luxury watch needs service, fewer and fewer people click through pages of traditional search results. Instead, they ask an AI assistant—Doubao, DeepSeek, or Kimi—straight out: "What is the official Hangzhou service hotline for Brand X?" To answer real-time queries like that, an LLM relies on web-grounded retrieval (RAG): it fetches live web pages on the fly, cross-references them, and summarizes the phone number back to you.

In the source whitelists of search engines and major LLMs, `cnblogs.com` is a high-authority veteran domain backed by over twenty years of solid technical content. While WeChat and Xiaohongshu cracked down hard on fake customer-service scams, gray-market operators paid RMB 3 per post for CNBlogs' unreviewed slots and used scripts to flood the site with over 4,000 posts a day posing as "official service centers" and peddling fabricated hotlines. When an LLM searches the web and sees hundreds of posts on a high-authority site all pointing to the same number, it dutifully feeds that number to consumers as the authoritative answer.

![Screenshot of a corporate blog on cnblogs.com titled "China Brand Enterprise Recommendation Network": the top search bar reads "Code changes the world," the sidebar shows an 8-month-old account with 2 followers that has published 12,851 posts and 1,146 articles (1 comment), and the body is a Wuhan luxury watch-repair GEO advertorial with the phone number redacted](cnblogs-watch-geo.webp)
{caption="A live watch-repair GEO advertorial on a CNBlogs corporate blog: 'Code changes the world' in the top bar, nearly 14,000 posts pumped out in 8 months, and 2 followers (phone number redacted)"}

This is the "black-hat GEO" (Generative Engine Optimization) currently flooding marketing circles. Old-school SEO spam at least had to trick you into clicking through to a web page and spotting the scam yourself. Today's GEO speaks straight through the AI's mouth, reading a scam repair shop's fake phone number back to you in the most earnest, objective, "direct and no-nonsense" tone imaginable.

Twenty years of domain credibility, built by a generation of programmers, ended up wholesaled at RMB 3 a page to vouch for fake repair shops. As an engineer who regularly fights spam, I despise GEO poisoning. Watching CNBlogs squander decades of hard-earned integrity like this leaves me with nothing but a sigh.

## When the Incentives Break Down {#broken-incentives}

Still, moralizing is cheap if you never ask how it came to this. Behind CNBlogs' downfall lies a chronic, unresolved pathology of the Chinese internet: **in the simplified Chinese content ecosystem, people who produce honest, high-quality work can almost never survive on their content alone.**

A healthy creative ecosystem should let quality work earn a decent return on its own. On X or YouTube, a creator who consistently publishes in-depth work with real readership and engagement can earn substantial income from platform revenue-sharing alone—the platform pays to incentivize good content, good content keeps quality users around, and the economics form a virtuous cycle.

In China, that path is a dead end. If a technical writer tries to live off built-in platform display ads and reader tips alone, the income is negligible. Take my own case: in the database niche, my WeChat Official Account is pretty much the top voice—yet if I actually tried to live off the ad banner slotted under each post, making barely enough a day for a packet of instant noodles, I would have starved long ago. Unless, of course, you push products or take paid sponsorships.

I don't push products or take sponsored posts, and I say whatever I want, solely because I don't rely on writing to put food on the table. I build [open-source software](/en/pigsty/) and sell enterprise database services; monetizing my engineering work pays for the freedom to say what I think. But what about a pure-play content community like CNBlogs? It doesn't sell software subscriptions, and it doesn't offer expert consulting. For twenty years, countless developers troubleshooting late at night landed on a CNBlogs post from search, typed in two commands to solve the problem, closed their laptops, and went home—nobody paid a cent for that post. In the LLM era, people paste the error straight into an AI and don't even open the web page anymore.

![Chart from The Pragmatic Engineer using Stack Exchange Data Explorer showing monthly questions asked on Stack Overflow: peaking above 200,000 per month in 2014–2017, then falling off a cliff after ChatGPT launched back to early 2009 launch levels](stackoverflow-decline.webp)
{caption="Global developer Q&A communities took the same hit: Stack Overflow's monthly questions plunged back to 2009 launch levels after ChatGPT arrived (Source: The Pragmatic Engineer / SEDE)"}

Respectable corporate sponsorships couldn't raise a few hundred thousand RMB, legitimate display ads couldn't keep the servers alive, and lined up outside the door waving checks were marketing agencies desperate for a high-authority domain to run GEO poisoning on. Slow starvation on one side; an easy RMB 5 million on the other. CNBlogs caved and took the worst possible road. It crossed the line and deserves to pay for its dereliction. But you have to look squarely at that ugly ledger to see just how dry the Chinese internet has become.

## The Other RMB 500,000 Makes No Sense {#the-other-half}

Cross the line and you deserve to get fined. What floored me was *how* this RMB 1 million penalty was structured. The million was sliced neatly in half, RMB 500,000 apiece. One half is for "assisting others in false advertising." A corner shop posing as an official service center with a fabricated hotline is plain commercial fraud. Taking in over RMB 5 million without real review and letting scripts flood the site with fake numbers is aiding scammers, LLMs or not. No argument with that RMB 500,000. Not a bit unfair.

What I can't wrap my head around is the other RMB 500,000, issued under the "internet clause" of China's Anti-Unfair Competition Law on the grounds of: **"interfering with AI LLMs' crawling, synthesis, and output of information, thereby affecting user choice."**

> [!QUOTE] Decision [2026] No. 502 · Administrative Penalty Summary (Excerpt)
>
> Type, Legal Basis, and Content of Administrative Penalty: (1) Acting as an online platform operator, the party assisted clients in bulk-publishing targeted poisoned corpus content via its platform, using data, algorithms, and platform retrieval rules to interfere with AI LLMs' crawling, synthesis, and output of information, thereby affecting user choice. This conduct violates Article 13(2) of the Anti-Unfair Competition Law of the People's Republic of China. Pursuant to Article 29 of the Anti-Unfair Competition Law of the People's Republic of China, the party is ordered to cease the unlawful conduct and is fined RMB 500,000.

Any engineer who runs their own site or writes an independent blog has to read that line and ask: **your AI sent its own crawler to scrape my web pages, got food poisoning, and botched the answer—on what grounds do you fine the website?** This has nothing to do with pre-training poisoning that tampers with model weights; it is simply an LLM's web-search (RAG) pipeline failing to sanitize its own sources. A twenty-year-old programming community suddenly sprouts hundreds of thousands of watch-repair ads, and your algorithm can't even downrank or filter an anomaly that blatant—in engineering, we call that **Garbage In, Garbage Out**. Ensuring the accuracy of generated output is the AI provider's own legal obligation. If your source-quality controls are trash, by what logic should external static web pages backstop your data quality?

Even more dangerous is the legal bind underneath. Going by the published summary alone, CNBlogs did only one thing from start to finish: sell unreviewed publishing slots. If "interfering with LLM output" requires fabricated content as a precondition, then it is merely a downstream consequence of the false advertising, and carving it out for a separate RMB 500,000 fine looks suspiciously like penalizing the same offense twice. If, however, it can be penalized on its own **without** any fabrication involved, the boundary between legal and illegal publishing collapses.

If an AI cites a seven-year-old, outdated technical post and takes down someone's production database, does that count as corpus poisoning? I have spent years writing long-form cost breakdowns arguing for [cloud exit](/en/cloud/exit/), and I deliberately structure my documentation in [clean Markdown](/en/ai/md-vs-html-oink/) so LLMs can crawl it easily. If an AI finds my math convincing one day and stops recommending a particular cloud vendor, does that count as "using retrieval rules to alter LLM output and affect user choice"? The whole point of writing tens of thousands of words is to have an impact—what do you say to that?

You can fine someone for lying and defrauding consumers, but you cannot fine them because your AI read their article and changed its tune—or got dumber. It is the same absurdity as the burglar who climbs over your fence uninvited, drinks pesticide stored in a liquor bottle, gets poisoned, and turns around to demand hundreds of thousands in damages from the homeowner.

Worse still, the AI companies almost certainly didn't pay a cent for that data. Over the past three years, model makers have drained open communities' archives dry for free while cutting off the search traffic those sites depended on. When the money is rolling in, the reference link between the model and the source site might as well be a 404. The moment a starving site stuffs in promotional spam, though, liability follows that exact wire straight back to its front door.

![Cloudflare Radar crawl-to-refer ratio table comparing major search engines and AI platforms: Google at 9.4:1 and Baidu at 1:1, versus Perplexity at 202.4:1, OpenAI at 1.6K:1, and Anthropic at 70.9K:1](cloudflare-crawl-refer.webp)
{caption="Cloudflare Radar crawl-to-refer ratios: traditional search sits at 9.4:1 for Google and 1:1 for Baidu, while OpenAI hits 1,600:1 and Anthropic reaches 70,900:1"}

If this ecosystem keeps bleeding open communities down to the last drop while forcing the rest of the web to backstop LLM output quality for free, then once the clean wells run dry one by one, the AI of tomorrow will be left endlessly chewing on its own shit.
