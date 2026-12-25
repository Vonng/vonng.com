---
title: "Praying to the AI God Won't Ship the Next VictoriaMetrics"
date: 2026-12-25
authors: [vonng]
summary: >
  VictoriaMetrics creator @valyala drew 2M+ views and a pile-on on X for warning engineers not to outsource their brains to AI. Typing code is dead; software engineering isn't. Code gets cheap, trust stays expensive, and masters are only surpassed by the next master picking up a new weapon.
tags: [AI, Software Engineering, Open Source, Commentary]
---

On December 23, [VictoriaMetrics](https://github.com/VictoriaMetrics/VictoriaMetrics) creator and CTO Aliaksandr Valialkin ([`@valyala`](https://x.com/valyala)) [posted on X](https://x.com/valyala/status/2135641799796384028). It drew over 2 million views and a wall of mockery in the replies.

> [!SOCIAL] Aliaksandr Valialkin `@valyala`
>
> If you use AI for code generation because you believe it writes code better than you, there are bad news for you: you lost control of the code and you are quickly becoming useless as a software engineer.
>
> AI is good for learning of a new codebase - ask questions, validate answers and quickly learn from it.
>
> AI is good for quick running various experiments - ask AI for generating the code for the experiment and for running it.
>
> AI is good for quick vibe coding throwaway prototypes.
>
> AI is good as an additional linter for reviewing your own code.
>
> But AI is bad as a replacement for your own brain and software engineering skills. The more you rely on AI for generating the code, the dumber you become as a software engineer. If you have skill issues with writing good code, then use AI for improving the missing skills, not for forgetting the remaining skills.
{avatar="avatar-valyala.webp" date="2026-12-23" url="https://x.com/valyala/status/2135641799796384028" platform="x"}

The replies raced to out-dunk him. Tech YouTuber Theo [snapped](https://x.com/theo/status/2135994611537727789) that this worked in 2024, but today makes Valialkin sound like an idiot. Someone else [claimed frontier models have already passed every human](https://x.com/JagTheHero/status/2135831344626413657) and called his take at least six months stale. Another [declared](https://x.com/aguerrieri/status/2135781117294961026) that engineers still coding by hand are the useless ones. When the thread hit Chinese tech Twitter, commentator lidang joined in with [deadpan satire](https://x.com/lidangzzz/status/2136425133396857043): stay-at-home liberal-arts moms are now freelancing operating systems for Shell and Boeing at 40 million yuan a year, and programmers are roadkill.

Scrolling through those replies left a sour taste.

## 1. Cards on the Table: I Swing the AI Sledgehammer Myself {#laying-my-cards-down}

I'm no anti-AI holdout. For the past year I've been swinging Codex and Claude as hard as anyone. Take [SILO, the MinIO fork I maintain](/en/db/long-live-silo/): nearly 20 million Docker pulls total, and over 8 million a month for the last two months. Lines of its code I've read myself? **Zero.** Try taking my agents away and forcing me back to hand-typing, and we're fighting.

![PGSTY SILO homepage showing 19,163,203 Docker pulls, 5,123 GitHub stars, 26 security notes, 57 releases, and 852 adopting projects](silo-home.webp)
{caption="PGSTY SILO live stats: nearly 20 million Docker pulls and 852 adopting projects (source: silo.pgsty.com)"}

So the critics have one thing right: **typing code by hand is mostly dead.**

VictoriaMetrics' own [AI Policy](https://docs.victoriametrics.com/victoriametrics/contributing/#ai-policy) welcomes AI for code, tests, and bug hunting without disclosure; the only rule is that you understand and own your changes. Valialkin drew fire because his opener overreached, jumping straight from "AI writes better code than you" to "you lost control of the code." Easy target. On most coding tasks today, AI writes faster and cleaner than I do. Keeping control of the system is a separate job.

Still, watching a mob call a world-class infrastructure author an "idiot," "useless," and "obsolete" over one clumsy opening line? That culture has gone rotten.

## 2. It Won the Benchmark. Would You Run It in Production? {#benchmarks-vs-production}

Know who you're dunking on.

Valialkin isn't a slide-deck CTO. In the handwritten era, he built [VictoriaMetrics](/en/db/victoria-stack/) in Go almost single-handedly from scratch. At Tantan, we ran ~50 million time series and threw twelve 64-core, 256 GB bare-metal servers at Prometheus just to keep it upright. A three-node VictoriaMetrics cluster swallowed the load effortlessly (even one top-spec box could handle it), cutting RAM and disk to 1/4 while making queries 4x faster.

I've run his software for seven or eight years. **My respect for the man is measured in bare-metal servers.**

[Victoria: The Observability Stack That Slaps the Industry](/en/db/victoria-stack/)

Frontier models write clean, fast Go because they trained on decades of code by open-source masters. **An LLM memorizing the playbook doesn't make its authors obsolete.** Prompting Codex to "rewrite Postgres in Rust" doesn't make the PostgreSQL core team worthless. Distilling the world's best craft into weights is a marvel; mistaking the model's fluency for your own genius is ridiculous. Drinking the milk while mocking the cow is tech's cheapest arrogance.

The obvious retort: VictoriaMetrics Community Edition is open source, eight years of code, design, and issues sitting in plain sight. Throw frontier models at it and build something faster.

Someone tried. In July, [EsMetrics](https://github.com/softalink/esmetrics) appeared: a Rust port of VictoriaMetrics' core data structures and algorithms written largely with Claude. On its own single-node benchmarks, ingestion jumps from 3.73M/s to 5M/s, peak ingestion RAM drops from 751 MiB to 179 MiB, and latency falls across all ten TSBS query types.

![GitHub page for softalink/esmetrics: the README claims it beats Go VictoriaMetrics on every TSBS benchmark, while the repo shows 2 stars, 1 fork, 5 commits, and no updates in 5 months](esmetrics-github.webp)
{caption="softalink/esmetrics on GitHub: bold TSBS benchmark claims in the README; 2 stars, 1 fork, 5 commits, and 5 months of silence everywhere else (source: github.com/softalink/esmetrics)"}

Two stars. One fork. Five commits. Untouched for five months.

After ten years as a production DBA, one question: **I'm running a 50-million-series production monitoring stack. Should I switch? Should I make EsMetrics the default TSDB in [Pigsty](https://pigsty.io/)?**

Not unless I've lost my mind. [Same goes for pgrust.](/en/ai/rewrite-pg-in-rust/)

Single-node lab numbers on one frozen release are easy. Storage-format compatibility, sharded cluster stability, thousands of ugly edge-case queries, and someone still owning the fallout ten years from now are another world. Juicing a point benchmark with history's best interpolation machine is nowhere near shipping an industrial-grade replacement worth the migration risk.

Even if AI wipes out programming as a job, **engineers like Valialkin—who define low-level problems and push against the physical limits of systems—will be the last ones to leave the table.**

## 3. Typing Code Is Dead. Software Engineering Isn't. {#engineering-endures}

The best irony in this whole mess is that the loudest critics quietly proved Valialkin right.

Take Theo, who told Valialkin he sounded like an idiot. Exactly six hours earlier, he had [detailed](https://x.com/theo/status/2135899342976512427) how he cut SQLite storage in T3 Code by 80% under his own heavy workload. Opus and Astra topped out around 30%. He reached 80% the old-fashioned way: adding monitoring, profiling, reading the code, forming hypotheses, testing real workloads, and steering different models to cross-check edge cases.

> [!SOCIAL] Theo - t3.gg `@theo`
>
> Opus, Astra and Neon were unable to propose changes that made the wins we wanted here. The best they could do was ~30%, and it came with lots of compromises.
>
> To get to my 80% target, I had to:
> - Deeply analyze where space was being used
> - Instrument debug monitoring tools to check what's actually being used
> - Read code (yes really)
> - Come up with my own hypotheses
> - Create test environments where I could confirm my ideas
> - Validate the work against my own real usage
>
> The whole time, Opus and Astra rotated between "but that data is important!" and "I looked at your usage data. You're right. We can trim this."
>
> > [!SOCIAL] Theo - t3.gg `@theo`
> >
> > Been making a bunch of changes to how we store things in sqlite for T3 Code. Result is ~80% reduction in space used for the heaviest users (sample size: me)
> >
> > Live in nightly now. New toggle to delete old tool call outputs in labs. Going to keep making this better!
> {avatar="avatar-theo.webp" date="2026-12-24" url="https://x.com/theo/status/2135891929061863631"}
{avatar="avatar-theo.webp" date="2026-12-24" url="https://x.com/theo/status/2135899342976512427" platform="x"}

Better yet, Theo [said he was glad to be a real engineer](https://x.com/theo/status/2135899554205835415), then [cited this exact win against Valialkin](https://bsky.app/profile/theo-mirr.selfhosted.social/post/4g4an45csx422): bad engineers vibe code, good engineers sound like Valialkin, and great engineers know that **"if you know what you're doing, AI lets you 100x your output."**

Agreed. Except the whole argument hides inside that casual premise: **how do you come to "know what you're doing"?**

When [I raised this on X](https://x.com/RonVonng/status/2136380338670796963), veteran engineering leader [Wang Yuan](https://x.com/wangyuanzju/status/2136419291688050993) nailed it: **"We can't imagine building without software engineering, because it's already instinct."**

> [!SOCIAL] WY `@wangyuanzju`
>
> We're in no position to judge this. Software engineering is baked so deep into our bones that we can't even experience what building without it looks like.
>
> > [!SOCIAL] Vonng `@RonVonng`
> >
> > The creator/CTO of VictoriaMetrics posted that AI shouldn't replace your own software engineering skills, and a mob piled on him. He's right. Yelling at a chat box can get you a pelican-on-a-bicycle demo, but shipping solid infrastructure, even in the AI agent era, still runs on real software engineering.
> {avatar="img/vonng.jpg" date="2026-12-25" url="https://x.com/RonVonng/status/2136380338670796963"}
{avatar="avatar-wangyuanzju.webp" date="2026-12-25" url="https://x.com/wangyuanzju/status/2136419291688050993" platform="x"}

After ten or twenty years in production, software engineering is the water you swim in. You feel like you're tossing off casual prompts, yet every constraint you set, every instinct for architectural boundaries, and every flinch at bad code comes from a decade of painful outages.

Maintaining [SILO](/en/db/minio-silo-1year/) was identical. I still haven't read a line of its code, yet I'm stricter about design docs, ADRs, and differential testing than when I coded by hand. Where did those tokens go? **80% straight into testing and verification.** Even with agents running nonstop, SILO still eats roughly a fifth of my working time.

[You Probably Don't Need T3 Code or Orca](/en/ai/orca-overkill/)

Delegating a skill you've mastered is nothing like never learning it.

That's the nerve Valialkin touched: outsource thinking itself, and what's left of you? My generation can live off a decade of earned taste and judgment. If juniors outsource thinking, debugging, and verification from day one, where do the next dependable engineers get their taste and judgment?

> [!SOCIAL] lidang 立党 `@lidangzzz`
>
> He deserved every bit of the pile-on. Programming was replaced over a year ago. No technical secrets left; AI writes anything now.
>
> Plenty of stay-at-home moms with liberal arts degrees from third-tier private colleges are freelancing from home writing operating systems and heavy industrial software for Shell, ExxonMobil, and Boeing, or building enterprise office suites for Coca-Cola, pulling in over 40 million yuan a year.
>
> Programmers are roadkill now. Completely worthless.
>
> > [!SOCIAL] Vonng `@RonVonng`
> >
> > The creator/CTO of VictoriaMetrics posted that AI shouldn't replace your own software engineering skills, and a mob piled on him. He's right. Yelling at a chat box can get you a pelican-on-a-bicycle demo, but shipping solid infrastructure, even in the AI agent era, still runs on real software engineering.
> {avatar="img/vonng.jpg" date="2026-12-25" url="https://x.com/RonVonng/status/2136380338670796963"}
{avatar="avatar-lidangzzz.webp" date="2026-12-25" url="https://x.com/lidangzzz/status/2136425133396857043" platform="x"}

## 4. Code Gets Cheaper. Trust Stays Expensive. {#cheap-code-expensive-trust}

Half the shouting comes from lumping two different species of software into one bucket.

AI is splitting software in two:

First, **light-verification apps**: utilities, landing pages, indie games, disposable internal tools. Their old bottleneck was dev speed and headcount. Verify by eyeball; if it breaks, hotfix tomorrow. Prompting millions of these into existence makes total sense.

Second, **core infrastructure**: databases, storage engines, operating systems, time-series engines, payment clearing. Here, **verification, reliability, and the long-term trust cost of standing behind the system dominate the lifecycle.**

![Relative lifecycle cost chart titled "Code Gets Cheaper. Trust Stays Expensive.": AI collapses total cost for light-verification apps, while in core infrastructure code generation shrinks to a sliver and verification trims down as ops and trust still dominate](software-split-en.webp)
{caption="Code gets cheaper. Trust stays expensive. (Relative lifecycle cost structure for both classes of software)"}

Can't AI also write tests, hunt bugs, and run formal verification?

Sure. It slashes the cost of any single verification pass. **The catch: code generation scales faster.** You used to spend ten days coding and two days verifying. Now ten minutes dumps a year's worth of code, turning even a half-day verification pass into the binding bottleneck. At 100,000+ lines a day, what lets you swear with a straight face that it all works?

Every week another ["PostgreSQL rewritten in Rust"](/en/ai/rewrite-pg-in-rust/) or "AI rewrote Database X in three days" repo pulls thousands of GitHub stars as if the old guard is finished by morning.

One plain question: **how many of those starred repos run a serious company's primary production database? And to everyone hyping them: have you cut your own critical database over yet?**

[Did AI Rewrite PostgreSQL in Rust? Not Quite](/en/ai/rewrite-pg-in-rust/)

A thousand agents can run parallel tests overnight; they can't simulate ten quiet years across a thousand weird enterprise data centers. Generating a million lines of runnable code in three days is already routine. Keeping every last record intact through power loss, network partitions, silent disk corruption, and traffic spikes, then backing that promise for thirty years straight, is not. **Code is becoming tap water. Trust stays expensive, and only gets pricier.**

The real trap is swinging from one bad extreme to the other: from treating manual typing as the whole craft, to kneeling before a prompt box and praying to [the "AI god"](/en/ai/ai-cult/), convinced slick prompting can wish any software into existence while kicking the pioneers who laid the foundations by hand.

Typing code as manual labor is on its way out. **Taste, engineering discipline, and judgment over complex system trade-offs** haven't lost a cent of value. In a flood of cheap code and noise, they're worth more than ever.

Standing between two eras, I respect old-school craftsmen like Valialkin more than I used to. Back when every brick was laid by hand, their restraint and ingenuity mapped the physical limits of systems software and wrote the textbooks today's models trained on. Hitching a ride on AI to call them "obsolete" is like sitting on a jetliner mocking the Wright brothers for not building a turbofan.

Someday a successor may beat VictoriaMetrics across the board, with 99% AI-written code. Even then, it won't come from livestreamers yelling at a chat box, or prompt-and-pray spectators who skip test matrices and architectural trade-offs. It will come from hardcore engineers who know real software engineering cold and still stand behind it when production breaks.

AI amplifies what you already are; it doesn't conjure skill from nothing. Praying to the AI god won't ship the next VictoriaMetrics. Masters aren't surpassed by faster talkers on the sidelines, only by the next master picking up a new weapon.
