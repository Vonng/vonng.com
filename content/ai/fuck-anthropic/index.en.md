---
title: "Anthropic Finally Became Everything Developers Hate"
date: 2026-12-21
authors: [vonng]
summary: >
  Anthropic announced that its next Claude Opus will block external users from LLM pretraining research while exempting its own internal models, triggering a 48-hour #DeClaude cancellation wave and the MIT + NO CLAUDE protest license. A primary-source roundup of the 72-hour backlash, the key screenshots, and my pragmatic response.
tags: [AI, Claude, Open Source, Commentary]
---

Over the weekend, the global developer community tore Anthropic to shreds.

If you opened X, Hacker News, or Reddit over the past two days, your feed was wall-to-wall rage and **#DeClaude** cancellation screenshots. On December 19, three of the top ten stories on Hacker News were roasting Anthropic, with threads routinely topping 800 or 900 comments ([the top thread](https://news.ycombinator.com/item?id=50965083) has passed 2,900 points and 950 comments, and [the official announcement thread](https://news.ycombinator.com/item?id=50960304) cleared 800 points). Engineer [Tejas Kumar sampled 374 top comments across all three platforms](https://tej.as/blog/who-controls-ai), and the verdict was brutal: **291 against, only 8 in favor, and out of the 90 most-liked replies on X, support was literally zero.**

![Tejas Kumar's sentiment breakdown of 374 top comments across X, Hacker News, and Reddit: 291 against, 75 neutral, and 8 in favor, with 0% support among the top 90 replies on X](tejas-sentiment.webp)
{caption="Tejas Kumar's breakdown of 374 top comments across X, HN, and Reddit: 291 against, 8 in favor, and 0% support in the top 90 X replies (source: tej.as)"}

Within 48 hours, Turing Award laureate [Yann LeCun jumped in with a call to "declaude"](https://x.com/ylecun/status/2134295429923676256), a CMU associate professor canceled his entire research lab's subscriptions, and even NVIDIA—Anthropic's own investor and core chip supplier—couldn't resist throwing shade from its official account. On GitHub, a protest license singling out Anthropic by name, [MIT + NO CLAUDE](https://github.com/the-shop/mitnc), appeared in 8,900 repositories in under two days, with the main repo climbing past 17,000 stars.

How did an AI giant that just crossed a $2 trillion valuation manage to make itself public enemy number one across the entire industry in a single weekend?

## 1. One Brazen Sentence for the History Books {#one-brazen-sentence}

Rewind a few days to see how Anthropic lit this fuse itself.

On December 15, Anthropic proudly published [Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents) to flex its internal metrics: in February, Claude-led work accounted for under 1% of the company's AI R&D; by August, it had jumped to 26%; by October, roughly 43,000 AI agents were running concurrently on its internal platform.

Just three days later, on December 18, Anthropic co-founder and Responsible Scaling Officer Sam McCandlish published [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research) on the company blog and simultaneously on [X](https://x.com/Sam_McCandlish/status/2134118897267728668). Starting with the next Claude Opus release, Anthropic will block external users by default from LLM pretraining research requests, targeting five core areas: **pretraining data, tokenizers, model architectures, optimizers, and scaling laws**. Even if you are a university student or hobbyist trying to train a 100M- or 200M-parameter toy model at home, you get blocked all the same.

What really sent developers' blood pressure through the roof was one plain sentence in the post:

> [!QUOTE] Sam McCandlish · Expanding our safeguards on AI research (2026-12-18)
>
> **"Our internal research models do not have these limits."**

![Excerpt from Anthropic's official post Expanding our safeguards on AI research, stating: 'Our internal research models do not have these limits, for reasons I explain below.'](anthropic-safeguards.webp)
{caption="One for the history books: 'Our internal research models do not have these limits.' (source: anthropic.com)"}

In plain English: this technology is so dangerous it might wipe out humanity, so external researchers, open-source maintainers, university students, and paying customers are forbidden to touch it. Meanwhile, running 43,000 internal agents around the clock to iterate on the next Claude is completely safe, reasonable, and practically a public service.

An even sharper self-own came straight from [Section 4.2.5 of Anthropic's own IPO prospectus (SEC filing)](https://www.sec.gov/Archives/edgar/data/2130357/000162828026073040/anthropicpbc-fwpxeeaprospea.htm) (*Claude is Accelerating Our Ability to Close the Loop*). Pitching Wall Street investors, the company boasted that every generation of Claude helps build the next: running experiments, cleaning data, and finding compute-saving algorithms to keep widening its lead. Turning around to the developers paying its bills, that exact same capability suddenly became a "catastrophic proliferation risk." Anthropic assesses the risk, draws the red line, writes itself an exemption, and pockets a $2 trillion valuation while pinning competitors at the starting line.

Nor was this a sudden slip-up. It is the end result of an 18-month campaign of targeted nerfing:

2025-06 / 10
: **Terms-of-service fences**: Tightened commercial and consumer terms of service to bar using outputs to train competing models.

2026-06
: **Silent degradation**: Rolled out the sleaziest move of all with Fable 5—no warning, no refusal prompt, just quietly making responses worse, a practice Anthropic only casually admitted to in this month's [announcement](https://www.anthropic.com/news/expanding-safeguards-ai-research).

2026-11-09
: **Weight-level nerfing**: With [Fable 5.2 and Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2), baked the R&D restrictions straight into the public models' weights during training.

2026-12-18
: **Blanket hard blocks**: Official apps force-downgrade users to older models, and under current API billing rules, some refused requests still bill you without returning a single token.
{.timeline}

How absurd does this get? Assignments 1, 3, and 4 of Stanford's well-known open course [CS336 (Language Modeling from Scratch)](https://cs336.stanford.edu/) trip all five banned categories. Are students supposed to get safety clearance from Anthropic before turning in homework? When AI Toolkit maintainer [Ostris complained that his $200/month Claude subscription was about to become a brick](https://x.com/ostrisai/status/2134145332175122462), Anthropic employee [Edwin Arbus replied](https://x.com/edwinarbus/status/2134350677040374067) with bureaucratic boilerplate saying he'd "need to see the exact methods" for Ostris's image tokenizer and suggesting he make do with the older Opus 5.5. Ostris [fired straight back](https://x.com/ostrisai/status/2134369622396903471): **"It's an image tokenizer, not a bomb."**

![X exchange between Anthropic employee @edwinarbus saying he would need to see the exact methods for an image tokenizer and AI Toolkit author @ostrisai replying that Google doesn't need to inspect his methods because it's an image tokenizer, not a bomb](ostris-not-a-bomb.webp)
{caption="Peak corporate absurdity: Anthropic's @edwinarbus asks to review the exact methods for an image tokenizer, and AI Toolkit author Ostris replies: 'Because it's an image tokenizer, not a bomb.'"}

The darkest punchline happened just nine days earlier. On December 9, Anthropic's own alignment team published [Pretraining Data Can Play a Large Role in Misalignment](https://alignment.anthropic.com/2026/pretraining-misalignment/), arguing that anomalous model behavior can originate in pretraining data and urging developers to study and filter it. Nine days later, "pretraining data research" went straight onto the blocklist. When outside labs aren't even allowed to reproduce your own safety paper, what kind of safety is that?

## 2. The 72-Hour Pile-On: How the Community Dismantled Anthropic {#community-backlash}

The backlash hit this hard because developers and researchers tore straight through Anthropic's talking points. Across the weekend's threads, the best takedowns came in four waves:

### 1. Bringing the Historical Receipts: Who Put the Transformer on the Table? {#historical-receipts}

Software engineer [Mark Kretschmann (`@mark_k`)](https://x.com/mark_k/status/2134189805395120497) went straight for the throat. His post pulled 38,000 likes and 1.22 million views on X, then cleared 2,900 points and 950 comments on [Hacker News](https://news.ycombinator.com/item?id=50965083). His opening jab: **Anthropic sure got lucky that the Google researchers who invented the Transformer in 2017 weren't this terrified about "discoveries spreading" and ending the world.** By Anthropic's logic, recursive self-improvement is apparently only an existential threat outside Anthropic's own offices. And if helping developers improve models is too dangerous, why should developers keep helping Anthropic improve theirs?

![Top Hacker News thread titled 'Anthropic is becoming one of the greatest threats to scientific freedom' with 2,904 points and 953 comments, where the top comment quotes Pope Alexander VI's 1501 bull attempting to control printing presses](hn-scientific-freedom.webp)
{caption="Mark Kretschmann's post cleared 2,900 points and 950 comments on Hacker News; the top comment dug up Pope Alexander VI's 1501 papal bull attempting to control printing presses"}

- [Łukasz Kaiser (`@lukaszkaiser`)](https://x.com/lukaszkaiser/status/2134130782893699114), co-author of [Attention Is All You Need](https://arxiv.org/abs/1706.03762), weighed in bluntly: this has nothing to do with safety and everything to do with blocking potential competitors.
- Keras creator [François Chollet (`@fchollet`)](https://x.com/fchollet/status/2134320626232123636) pointed straight to JAX, the Transformer, and a decade of open publication, reminding everyone whose shoulders the frontier is standing on.
- And the purest poetic irony of the whole affair: Sam McCandlish, the executive signing off on the scaling ban, was one of the lead authors of the 2020 [Scaling Laws paper](https://arxiv.org/abs/2001.08361) that ushered in the LLM era. Six years ago he made his name publishing open research; six years later he is forbidding anyone else from studying the same topic.

Elixir creator [José Valim (`@josevalim`)](https://x.com/josevalim/status/2134608786815902004) connected the dots across Anthropic's recent track record: when it was ingesting everyone else's work (including building a library from BitTorrent-pirated books), its defenders argued "knowledge wants to be free"; when it scaled commercially, it argued you had to stay at the frontier to do effective safety research; and when it came time to shape policy, it lobbied Washington for mandatory [60- to 90-day waiting periods](https://darioamodei.com/post/we-must-pace-the-frontier-part-2). The justifications keep shifting, yet the conclusion never changes: keep all the power in Anthropic's hands.

### 2. Dropping the Safety Fig Leaf: Turning Competition Into a Moral Panic {#safety-fig-leaf}

Redis creator [antirez (`@antirez`) needed just nine words](https://x.com/antirez/status/2134296749510406160) when reposting the announcement: **"How to use more initial GPUs for a lock-in."** Any engineer immediately sees the point. Cutting training compute in half compounds fast: do it three times and you are down to one-eighth the cost. Algorithmic efficiency is the only realistic way smaller teams catch up to mega-clusters. Anthropic isn't blocking a doomsday weapon; it is blocking the compute multipliers that could let anyone close the gap.

> [!SOCIAL] David Sacks `@DavidSacks`
>
> The greatest trick Anthropic pulled was defining competition (“racing”) as a core safety problem. Once that frame is locked in, every anti-competitive move becomes a safety measure by definition. Their monopoly is necessary for your protection.
{avatar="avatar-davidsacks.webp" date="2026-12-19" url="https://x.com/DavidSacks/status/2134348402674766170" platform="x"}

- Former White House AI czar [David Sacks nailed the playbook](https://x.com/DavidSacks/status/2134348402674766170) and followed up the next day with a [satirical prayer to God-Emperor Dario](https://x.com/DavidSacks/status/2134689989976060101) that racked up 24,000 likes.
- Epic Games CEO Tim Sweeney didn't mince words, [calling it a "totally unhinged business practice"](https://x.com/TimSweeneyEpic/status/2134425356446601227)—imagine Epic forbidding studios from using Unreal Engine to build competing games. In a [separate reply](https://x.com/TimSweeneyEpic/status/2134306571178139792), he compared it to Apple using product restrictions to suppress rivals, adding that Anthropic won't get the grace period Apple once enjoyed.
- When Anthropic played the martyr by pointing out that the ban costs it subscription revenue too, developer [Daniel Feuling (`@dfeuling_`) called their bluff](https://x.com/dfeuling_/status/2134168098533970059): losing a few subscriptions is chump change compared to the payoff of slowing down future competitors. Nobody is buying the sainthood act.
- Researcher and Interconnects author [Nathan Lambert (`@natolambert`) posted his cancellation screenshot](https://x.com/natolambert/status/2134323421626404967) and exposed the core logical hole in [Anthropic's guardrails against open science](https://www.interconnects.ai/p/anthropics-guardrails-against-open): if an algorithm halves training cost, university labs can run twice as many safety control experiments too. Once outside researchers are locked out of hands-on training, who will still be able to tell when a frontier lab is feeding regulators nonsense? (Speaking of which, Anthropic boasted about bringing in METR for an independent assessment, yet the [METR report](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) notes right at the top that while its headline conclusions were published, most of the supporting evidence was redacted by Anthropic.)

![Screenshot of researcher Nathan Lambert's Claude Max cancellation confirmation email reading 'Your Claude Max subscription was canceled'](natolambert-declaude.webp)
{caption="Nathan Lambert shares his Claude Max cancellation confirmation: 'Farewell, Claude.' (source: @natolambert)"}

Reactions from rank-and-file developers cut even deeper. Canceling his plan, HN user [`dannyw` noted](https://news.ycombinator.com/item?id=50964323) that he reproduces papers purely as a hobby, training models of at most 200 million parameters, and now model size doesn't even matter. EXO Labs co-founder [Alex Cheema (`@alexocheema`) called the policy "misanthropic"](https://x.com/alexocheema/status/2134183019128947092), pointing out that engineers now have to tiptoe around technical terminology before starting work, guessing which phrase will suddenly make their coding assistant refuse to cooperate.

### 3. Allies Defect, Scientists Push Back, and Even the Safety Camp Walks Away {#allies-and-science}

The most embarrassing jab came from Anthropic's own investor and core chip supplier, **NVIDIA**. The official [`@NVIDIAAI` account](https://x.com/NVIDIAAI/status/2134458337437864235) posted a clip of Jensen Huang backing open source with one deadpan line: **"Trying to restrict research confuses us."** Views raced past 5.15 million. [Elon Musk jumped in with "Good point"](https://x.com/elonmusk/status/2134520549023871275), after earlier [calling out the huge blast radius of Anthropic's guardrails](https://x.com/elonmusk/status/2134151355094782252), where even Tim Sweeney got his account banned while doing math research and ordinary software development unrelated to AI competition keeps getting caught in the crossfire.

![Post from NVIDIA's official @NVIDIAAI account sharing a Jensen Huang interview clip captioned 'Trying to restrict research confuses us.' with over 5.15 million views and Elon Musk replying 'Good point'](nvidia-confuses-us.webp)
{caption="NVIDIA's official account throws shade (5.15M views, 67k likes), with Elon Musk replying 'Good point'"}

Academia and the open-source community pushed back just as forcefully:

- Stanford professor [Stefano Ermon (`@StefanoErmon`) quoted Anthropic's warning about "discoveries spreading"](https://x.com/StefanoErmon/status/2134144679306481854) and delivered the defining line of the entire episode: **"The spread of discoveries is the point of science."** Former Google Chief Scientist [Jeff Dean, now at Discovery Loop, reposted it in support](https://x.com/JeffDean/status/2134743412075024535).
- CMU Associate Professor [Chenyan Xiong (`@XiongChenyan`) canceled his entire lab's Claude subscriptions without hesitation](https://x.com/XiongChenyan/status/2134148604495647143). Academia has no business handing its research trajectories to Anthropic (`ANT`) for free anyway.
- Turing Award laureate [Yann LeCun boosted `Time to declaude 💯`](https://x.com/ylecun/status/2134295429923676256). Hugging Face CEO [Clément Delangue warned that concentrating extreme power in a handful of companies makes the world less safe](https://x.com/ClementDelangue/status/2134178008927748568), while co-founder [Thomas Wolf called for a new open-source license free for everyone on earth except Anthropic](https://x.com/Thom_Wolf/status/2134292257842884803).

> [!SOCIAL] Jeff Dean `@JeffDean`
>
> Well said, @StefanoErmon. The spread of scientific discoveries and the ability to discover things more easily is at the heart of our mission at Discovery Loop.
>
> > [!SOCIAL] Stefano Ermon `@StefanoErmon`
> >
> > “Much of the danger comes from the risk of discoveries spreading.”
> >
> > The spread of discoveries is the point of science. Never been a stronger argument for open models and open research.
> {avatar="avatar-stefanoermon.webp"}
{avatar="avatar-jeffdean.webp" date="2026-12-20" url="https://x.com/JeffDean/status/2134743412075024535" platform="x"}

> [!SOCIAL] Yann LeCun `@ylecun`
>
> @alexocheema "Time to declaude"
> 💯
>
> > [!SOCIAL] Alex Cheema `@alexocheema`
> >
> > terrible. misanthropic. ... claude will be a minefield and the cognitive overhead and stress of getting blocked will make using it feel like living under an authoritarian regime. ... time to declaude.
> {avatar="avatar-alexocheema.webp"}
{avatar="avatar-ylecun.webp" date="2026-12-19" url="https://x.com/ylecun/status/2134295429923676256" platform="x"}

Even stranger, Anthropic is now taking fire from both sides at once. Open-science advocates hammer it for letting only itself accelerate, while hardline AI safety voices aren't buying its pitch either. A month ago, Go co-creator Rob Pike, HAProxy author Willy Tarreau, Turing Award laureate Judea Pearl, and other cross-disciplinary signatories published [The MisAnthropic Statement](https://misanthropicstatement.com/), blasting the company for warning that recursive self-improvement could escape human control while flooring the gas to build it first. Then on December 16, Anthropic's own former safety lead, Mrinank Sharma, published [Why I Believe Anthropic Is Not Trustworthy](https://mrinank.substack.com/p/why-i-believe-anthropic-is-not-trustworthy), exposing how the company had slid its bar from "safe" down to merely "safer" than rivals.

![Homepage of The MisAnthropic Statement arguing that Anthropic warns about recursive self-improvement concentrating power while racing to build it first and lobbying for self-serving regulation, concluding 'Anthropic is not a safe AI company'](misanthropic-statement.webp)
{caption="The MisAnthropic Statement, co-signed by Judea Pearl, Rob Pike, Willy Tarreau, and others (source: misanthropicstatement.com)"}

### 4. MITNC Goes Viral: Open Source's Dark Comedy of the Year {#mitnc-license}

> [!SOCIAL] Thomas Wolf `@Thom_Wolf`
>
> maybe it’s time for a new open-source license
>
> algorithms, data and models free for all humans and AIs to use
>
> except those employed by Anthropic
{avatar="avatar-thom_wolf.webp" date="2026-12-19" url="https://x.com/Thom_Wolf/status/2134292257842884803" platform="x"}

Less than six hours later, developer Mladen Lotar dropped [MIT + NO CLAUDE (`MITNC-1.0`)](https://github.com/the-shop/mitnc), a license explicitly barring Anthropic, its crawlers, employees, Claude Code, and internal models. The main repo pulled nearly 18,000 stars in two days. By the evening of December 21, 8,900 non-fork repositories across GitHub had switched to it (1,853 unique accounts after deduplication; part of the tally is padded by bulk re-licensing, yet it still includes 21 real 1,000+-star projects such as [llm.asm](https://github.com/alesha-pro/llm.asm), which runs LLMs in pure assembly, [fastapi-admin](https://github.com/fastapi-admin/fastapi-admin), and [oh-my-agent](https://github.com/first-fluke/oh-my-agent)).

![GitHub repository page for the-shop/mitnc showing the MIT + NO CLAUDE License (MITNC-1.0) with 17.9k stars in two days, granting MIT-style terms to everyone except Anthropic, PBC](mitnc-github.webp)
{caption="The viral MIT + NO CLAUDE (MITNC-1.0) protest license: nearly 18k GitHub stars in two days, free for everyone except Anthropic (source: github.com/the-shop/mitnc)"}

## 3. My Take: Venting Is Cheap. Here's What Actually Hurts. {#what-actually-hurts}

This is hardly the first time I've called Anthropic shameless.

I have despised this company down to its bones for a long time and have mocked it plenty of times before. It is the textbook picture of a sanctimonious corporate hypocrite: feast on humanity's open-source code and books to build a $2 trillion valuation, then hide behind "human safety" and geopolitics to pull up the ladder and use governments and regulation to wall off a monopoly.

Still, my stance has always been pragmatic: **Claude is a good product; Anthropic is a shameless company. The moment there is a viable substitute, they don't get another dollar from me.**

Wall Street is still slapping "buy" ratings on the stock, which proves plenty of users feel stuck with the product. User anger means nothing to capital markets. If you want to inflict real pain on a company acting like this, three moves actually matter:

### First: De-Claude the Open-Source Ecosystem {#declaude-oss}

On the open-source side, I genuinely want to boycott Anthropic. Out of respect for open-source principles, I won't replace the standard open-source licenses on my own projects with MITNC, but I will back this #DeClaude effort in every other way I can.

I have already taken the most direct step: every `CLAUDE.md` file in my repositories is gone, replaced across the board with the vendor-neutral default `AGENTS.md`. Stop handing free mindshare and de facto standards to a closed vendor that is ready to stab developers in the back at any moment. Every bit you strip away helps.

### Second: Vote With Your Wallet and Move Your Workloads {#vote-with-your-wallet}

A thousand angry posts do less than one canceled subscription. I have been opening Claude less and less lately, and my daily workload has largely moved to a ChatGPT + Gemini lineup (as I covered earlier in [Cancel Claude, Switch to Codex](/en/ai/move-to-codex/) and [GPT Astra 6.3: The Big One Really Is Here](/en/ai/astra-63-shock/)):

- **Gemini**: I run three Ultra plans. Writing docs, looking up references, and working with long context all feel effortless.
- **Astra**: Right now I have three $500 plans plus three Business seats. Most of my heavy engineering runs here, and it has been working great.
- **Claude**: I used to keep three Ultra subscriptions. I've already canceled two of them, leaving just one for occasional code reviews and light daily use, and I plan to downgrade that one too.

At this point, the only place where Claude still stands out for me is making short code-generated videos. When it comes to real software engineering and serious systems work, it honestly falls short of the Neon + Astra combination.

That is the fundamental shift: even in state-of-the-art coding, Claude is no longer unique. **Gemini Neon has essentially taken over Claude's old role, and Astra's conversational quality came right back in 6.3. The other two have completely replaced Claude.**

### Third: Visa Chargebacks {#visa-chargebacks}

One lever the community highlighted during this protest can actually leave a mark: **a rising chargeback rate hurts a merchant directly.**

Silent model degradation, arbitrary account bans (Anthropic nuked two of my own accounts over China's October holiday, and the post-ban data export was a sham; see [Both of My Claude Accounts Were Banned](/en/ai/bye-claude/)), and charging API fees for refused requests all come down to the same thing: taking your money without delivering the service you paid for. If Claude billed you and failed to deliver, don't let it slide. File a chargeback dispute with Visa. Once chargeback ratios spike, card-network fines and payment-processor risk reviews give a merchant real trouble. I plan to go through my own statements soon and see if I can dispute the charges from those banned accounts where they kept my money and cut off service.

---

The only reason Anthropic felt bold enough to look the world in the eye and say "unlimited for us, off-limits for you" is that it still thinks it holds a monopoly on the best coding model, betting developers will vent for a weekend and keep renewing anyway.

Times have changed. When a shameless company can no longer defend its last irreplaceable technical moat, all that grandstanding about "keeping humanity safe" turns into a joke.

Bottom line: if you don't want a *Cyberpunk 2077* future ruled by rent-seeking digital landlords dictating what everyone else is allowed to build or study, then when the whole industry finally pushes back together, you don't sit it out.

## Primary Sources and References {#references}

> [!DETAILS] Official Announcements, Papers, and Documents (10)
>
> - Anthropic (2026-12-18): [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research) ([Sam McCandlish's X post](https://x.com/Sam_McCandlish/status/2134118897267728668))
> - Anthropic Institute (2026-12-15): [Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents)
> - Anthropic Alignment Science (2026-12-09): [Pretraining Data Can Play a Large Role in Misalignment](https://alignment.anthropic.com/2026/pretraining-misalignment/)
> - Anthropic (2026-11-09): [Claude Fable 5.2 and Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)
> - Anthropic IPO Prospectus (SEC filing, Section 4.2.5): [Form FWP / Prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026073040/anthropicpbc-fwpxeeaprospea.htm)
> - Dario Amodei: [We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)
> - METR (2026-11-05): [Independent Assessment of AI R&D Acceleration at Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)
> - Kaplan, McCandlish et al. (2020): [Scaling Laws for Neural Language Models (arXiv:2001.08361)](https://arxiv.org/abs/2001.08361)
> - Vaswani, Kaiser et al. (2017): [Attention Is All You Need (arXiv:1706.03762)](https://arxiv.org/abs/1706.03762)
> - Stanford CS336: [Language Modeling from Scratch](https://cs336.stanford.edu/)

> [!DETAILS] Key Posts and Community Discussions (20)
>
> - Tejas Kumar's sentiment analysis: [Who Controls AI? Anthropic Will Block LLM Research on Claude](https://tej.as/blog/who-controls-ai)
> - Top Hacker News threads: [Anthropic is becoming one of the greatest threats to scientific freedom](https://news.ycombinator.com/item?id=50965083) · [Official announcement thread](https://news.ycombinator.com/item?id=50960304) · [dannyw's cancellation comment](https://news.ycombinator.com/item?id=50964323)
> - Mark Kretschmann (`@mark_k`): [On Transformers and the recursive self-improvement double standard](https://x.com/mark_k/status/2134189805395120497)
> - Łukasz Kaiser (`@lukaszkaiser`): [On blocking competition under the guise of safety](https://x.com/lukaszkaiser/status/2134130782893699114)
> - François Chollet (`@fchollet`): [Anthropic was built on JAX, Transformers, and a decade of open publication](https://x.com/fchollet/status/2134320626232123636)
> - José Valim (`@josevalim`): [Connecting the dots from pirated books and commercial scaling to regulatory lobbying](https://x.com/josevalim/status/2134608786815902004)
> - antirez (`@antirez`): ["How to use more initial GPUs for a lock-in."](https://x.com/antirez/status/2134296749510406160)
> - David Sacks (`@DavidSacks`): [Defining competition as a safety problem](https://x.com/DavidSacks/status/2134348402674766170) · [Satirical prayer to God-Emperor Dario](https://x.com/DavidSacks/status/2134689989976060101)
> - Tim Sweeney (`@TimSweeneyEpic`): ["Totally unhinged business practice"](https://x.com/TimSweeneyEpic/status/2134425356446601227) · [Comparing Anthropic to Apple's anti-competitive restrictions](https://x.com/TimSweeneyEpic/status/2134306571178139792)
> - Daniel Feuling (`@dfeuling_`): [Lost subscriptions vs. slowing down future rivals](https://x.com/dfeuling_/status/2134168098533970059)
> - Nathan Lambert (`@natolambert`): [Claude Max cancellation screenshot](https://x.com/natolambert/status/2134323421626404967) · [Interconnects essay](https://www.interconnects.ai/p/anthropics-guardrails-against-open)
> - Ostris (`@ostrisai`) and Edwin Arbus (`@edwinarbus`): [Original post](https://x.com/ostrisai/status/2134145332175122462) · [Anthropic reply](https://x.com/edwinarbus/status/2134350677040374067) · ["It's an image tokenizer, not a bomb"](https://x.com/ostrisai/status/2134369622396903471)
> - Alex Cheema (`@alexocheema`): ["terrible. misanthropic."](https://x.com/alexocheema/status/2134183019128947092)
> - NVIDIA AI (`@NVIDIAAI`) and Elon Musk (`@elonmusk`): ["Trying to restrict research confuses us."](https://x.com/NVIDIAAI/status/2134458337437864235) · [Musk's "Good point" reply](https://x.com/elonmusk/status/2134520549023871275) · [On the guardrails' blast radius](https://x.com/elonmusk/status/2134151355094782252)
> - Stefano Ermon (`@StefanoErmon`) and Jeff Dean (`@JeffDean`): ["The spread of discoveries is the point of science"](https://x.com/StefanoErmon/status/2134144679306481854) · [Jeff Dean's repost in support](https://x.com/JeffDean/status/2134743412075024535)
> - Chenyan Xiong (`@XiongChenyan`): [Canceling his entire lab's Claude subscriptions](https://x.com/XiongChenyan/status/2134148604495647143)
> - Yann LeCun (`@ylecun`): ["Time to declaude 💯"](https://x.com/ylecun/status/2134295429923676256)
> - Clément Delangue (`@ClementDelangue`) and Thomas Wolf (`@Thom_Wolf`): [Concentrating power makes the world less safe](https://x.com/ClementDelangue/status/2134178008927748568) · [Proposing a license excluding Anthropic](https://x.com/Thom_Wolf/status/2134292257842884803)
> - Safety voices and former staff: [The MisAnthropic Statement](https://misanthropicstatement.com/) · Mrinank Sharma: [Why I Believe Anthropic Is Not Trustworthy](https://mrinank.substack.com/p/why-i-believe-anthropic-is-not-trustworthy)
> - MIT + NO CLAUDE (MITNC-1.0): [the-shop/mitnc](https://github.com/the-shop/mitnc) · Notable adopters: [llm.asm](https://github.com/alesha-pro/llm.asm) · [fastapi-admin](https://github.com/fastapi-admin/fastapi-admin) · [oh-my-agent](https://github.com/first-fluke/oh-my-agent)
