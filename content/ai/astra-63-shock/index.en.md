---
title: "GPT Astra 6.3: The Big One Really Is Here"
date: 2026-12-12
authors: [vonng]
summary: >
  Day-one field notes on GPT Astra 6.3: Persist mode cleared nearly 30 bugs in mcli in one run and helped build Mimus, an eight-protocol PostgreSQL kernel fork. When senior kernel-engineer intelligence sells for $200 a month, technical moats flatten overnight and engineers enter a short "age of dragon riders."
tags: [AI, Codex, Software Engineering, Commentary]
---

GPT Astra 6.3 dropped this morning. After running it flat out all day, I have only one real takeaway: that running joke online about a new model leaving you stunned, dizzy, and slumped in your chair stopped being a joke today.

Forget benchmark charts. Here's the actual tally from one day of real work.

Last night, I was ready to tag and ship [Pigsty v4.7](/en/pigsty/v4.7/). For a full week leading up to it, I had run [Claude Fable 5.2](/en/ai/sota-fable52-carbon/), Opus 5.5, and the rest of my regular lineup over the codebase again and again until there was literally nothing left to scan or test. The release looked rock-solid. This morning I pointed GPT Astra 6.3 at the same tree, and it rattled off a fresh stack of buried edge-case bugs, yanking me right back into pre-release triage.

![Codex running GPT-6.3 Astra in Persist mode for 4 hours and 20 minutes to audit mcli, fixing and closing all 29 issues with independent sign-off from Claude Opus 5.5 and Gemini 4 Neon](codex-mcli-persist.webp)
{caption="GPT-6.3 Astra in Persist mode ran for 4 hours and 20 minutes straight, fixing and closing all 29 mcli defects with cross-verification by Claude Opus 5.5 and Gemini 4 Neon"}

Even wilder was what happened on [Silo](/en/db/minio-silo-1year/), the open-source object storage project I took over, and its CLI client `mcli`. I turned Astra 6.3 loose on Silo and it surfaced a dozen or so bugs in one sweep; then I ran its new Persist mode on `mcli`, and it knocked out 30 bugs in a single stretch. Afterward, I handed the patches to Gemini for a cross-model code review. The verdict: the code quality was unnervingly solid.

Fixing bugs in surrounding tools is one thing. What it did inside a database kernel today is what genuinely gave me chills.

![PGSTY Mimus homepage showing a unified PostgreSQL 19.x kernel supporting eight wire protocols: PostgreSQL, MySQL, MSSQL, MongoDB, Redis, etcd, S3, and Kafka](mimus-protocols.webp)
{caption="Mimus (mimus.pgsty.com), my custom multi-protocol PostgreSQL 19.x fork: eight wire protocols sharing one underlying data store"}

Today I used Astra 6.3 to build a [custom PostgreSQL kernel fork (Mimus)](/en/ai/sdd-practice/): Postgres at the core, speaking native MySQL, SQL Server, and MongoDB wire protocols on top, alongside S3, Redis, etcd, and Kafka. The whole build felt almost effortless, and the generated code was remarkably clean. Packages are already built; once verification wraps up, it goes into Pigsty as an optional kernel.

We all used to tell ourselves a comforting story: AI comes for frontend UI work first, then CRUD backends, while the people building low-level infrastructure, databases, and kernels stay safely behind the moat. I can tell you firsthand today: **that illusion is over.** Astra 6.3 is legitimately operating at the level of a senior database engineer—or a veteran kernel specialist. Writing OS and database kernels is no longer a safe haven either.

## Don't Let the +0.1 Version Number Fool You {#dont-be-fooled}

Seeing the version tick up from 6.2 to 6.3 makes it look like a routine point release. It isn't. Word is the underlying foundation switched over completely to a new pretrained base model, **Babel**, and in practice this is a full generational leap.

What does that leap look like in raw output? Today I juggled more than a dozen projects simultaneously without breaking a sweat and shipped new releases across seven or eight different repos in a single day. Even after burning through quotas on several accounts, the useful output from less than a full day of work would easily have taken three or four days before.

Two longtime bottlenecks finally gave way:

**First, the compounding gain of faster, leaner, and more accurate execution.** On equally demanding engineering tasks, it burns fewer tokens, responds faster, and gets things right far more often on the first pass, slashing rework and sending effective throughput through the roof.

**Second, the new Persist mode and a phase shift in time leverage.** Until now, my regular tiers were Max and Ultra; now Persist sits above Ultra. When a model's accuracy and stamina both cross a critical threshold at the same time, your workflow changes phase. Before, I'd dispatch a 10-minute job, step away for 20 minutes, and come back to check on it, averaging one check-in every half hour. Now I look in roughly once an hour, and heavy tasks will run unattended for hours at a stretch. My personal time leverage just multiplied again.

There's one more change that matters more than it sounds: **ChatGPT finally talks like a human being.** The previous version had solid capability underneath, yet interacting with it was miserable: endless repetitive filler and going around in circles. I hated reading its prose so much that I usually stuck Gemini or Claude in front of it just to summarize its reports. In 6.3, that problem is largely gone. The writing is crisp, it reads intent cleanly, and you can sit down and do high-level architectural reasoning and engineering planning with it directly.

Public leaderboards make it look neck-and-neck with Claude Fable 5.2, practically a tie. Put them to work on real repositories and it's a different story. My evaluation method is blunt: **Astra 6.3 catches piles of real bugs that Fable 5.2 misses, and when you have them review each other's code, any seasoned engineer can tell at a glance whose argument holds up and who sees the bigger picture.**

From where I sit, ChatGPT is unambiguously back at SOTA, especially on backend and low-level systems engineering, where it has pulled ahead of Fable 5.2. I'm already rebalancing my compute lineup: I had been running a 3×50X plus 3×20X Business subscription mix, and I'll likely push it straight back up to 6×50X as needed.

## When a Top Kernel Engineer Costs $200 a Month {#kernel-expert-200}

In my view, **AGI actually arrived back with Astra 6. With 6.3 today, we've crossed the threshold into ASI (Artificial Superintelligence).** Calling this thing "AI" is no longer accurate; it is superintelligence in the literal sense.

Stop and think about the structural shock to society when the intellect of a top-tier database kernel specialist is available to anyone for $200 a month, on call 24 hours a day. Over the next couple of days, your social feeds will be flooded with 6.3 video generations, flashy frontend mockups, and one-shot mini-games. Those demos are fun and easy to grasp, sure, but the real blast radius isn't on the consumer side. It's in serious industrial work, above all the software industry.

Building a database from scratch used to carry a brutally high technical barrier. **As of today, Astra 6.3 has flattened the pure engineering-execution barrier to building a database.**

About the only technical moat left for humans is taste: knowing what good looks like, where the architectural boundaries belong, and what *not* to build. Raw implementation and code execution carry no barrier anymore. Going forward, the real moats will be distribution, trust, influence, and taste—not the craft of writing code to build software.

Last month I gave two talks in Beijing. Sharing my views was half the trip; the other half was taking the industry's temperature in person. What struck me hardest was the disconnect: **the vast majority of people have no idea what is happening at the frontier, or how fast the acceleration curve is moving.** If you're still running models from six months ago, or relying primarily on DeepSeek or GLM as your daily drivers, you simply can't feel the suffocating force of what hit me today.

## Software's Dead Men Walking {#dead-men-walking}

Zoom out a little, and for the software industry at least, the verdict is already written on the wall.

For the past half-century, the underlying business model of the entire software industry was collecting rent on the scarcity of implementation. Writing code was hard, hiring engineers was expensive, and hardening systems took years; that friction is what justified steep software licenses and ten-billion-dollar SaaS empires. Once a $200-a-month superintelligence can kick down the door to database kernel engineering, any traditional application or SaaS business whose moat rests on raw coding effort and feature checklists is logically finished. Plenty of those companies still look alive on their quarterly earnings reports, strictly because of the lag between a generational tsunami and enterprise P&Ls. In reality, they're already dead, just waiting for the futures contract to settle. Only foundational infrastructure that sits close to durable state, holds real data gravity, and anchors itself in physical-world guarantees still has a realistic seat at the table.

Yet what genuinely sent a chill down my spine today wasn't the fate of SaaS—it was the fate of toolmakers like us. Look back over just the last two years, and you can watch engineers executing one dignified retreat after another. First we said AI could only write toy scripts. Then we fell back to "fine, it can build frontends, but it can't handle complex backends." Then we conceded application-layer CRUD and drew our next line in the sand: distributed systems, storage engines, database kernels, and operating systems would still require top human experts.

This morning, Astra 6.3 punched straight through the kernel wall too.

- [Is Enterprise Software Doomed?](/en/db/software-doom/) — When implementation cost collapses toward zero, how long do traditional app and SaaS moats hold?
- [AI Ripped the Skin Off Software](/en/ai/saas-burn-pg-rise/) — As agents cut through the application layer, why value sinks toward durable state and databases.
{.cards}

## The Age of Dragon Riders {#dragon-riders}

That vertigo of watching your last defensive perimeter collapse isn't limited to software engineering. Last month, Antoine Tilloy, a theoretical physicist at Mines Paris, published a blog post that swept through research circles: [The short age of dragon riders](https://atilloy.com/2026/11/16/the-short-age-of-dragon-riders/).

Tilloy documents a stark scene from the field: starting around August, once placed inside a proper agent harness, public models began outperforming most theoretical physicists (himself included) on gnarly analytical derivations, lengthy proofs, and simulation verification. Top mathematicians who were scoffing at AI three months earlier are now speedrunning the five stages of grief together: problems that used to take years of painstaking work are being cracked by models before you can even finish working through the solution.

Confronted with that blow to the ego, academia has developed a tempting coping reflex that Tilloy dryly dubs "Vegan Science." He cites French Fields Medalist Hugo Duminil-Copin, who argued in a recent talk that nobody cares about cold, formal proofs for their own sake; the ultimate point of science is human understanding. So he chooses to touch AI as little as possible and keep doing research the traditional way, with a purely human brain, at most digesting AI-produced proofs afterward the way chess players study engine lines.

Sound laughably familiar? Plenty of software craftsmen are practicing "Vegan Coding" right now, insisting that unless they typed every line of C or Rust by hand, the code has no soul and they aren't truly in command of the system.

Tilloy dismantles that attachment ruthlessly: **the "depth of understanding" we took pride in was mostly a compromise and adaptation to older tools.** We stopped writing business software in assembly and integrating equations with pencil and paper long ago; when tooling leaps forward a generation, what humans have to master from the ground up shifts with it. To accomplish anything ambitious now, you have to let go of micromanaging the lower layers and climb up the abstraction stack: hand the dragon everything the dragon does better, climb onto its back, and become a dragon rider. As Tilloy puts it, even if it ends up burning him too, he still thinks we should steal fire from the gods.

Tilloy was writing about physicists. I spend my days with infrastructure engineers, and the situation is identical.

Right now, I'm a textbook infrastructure dragon rider: one person straddling a dozen dragons, steering a fleet of agents across database kernels, object storage, and open-source infrastructure. Tilloy describes riding the dragon as fun, exhausting, and a little humiliating, with only one way to learn it: spending countless hours staring the beast straight in the eye. I couldn't agree more. The one-man-army leverage is genuinely intoxicating; this is easily the wildest golden window for individual productivity in the history of software engineering.

- [After *The Mythical Man-Month*: How Far Can a One-Person Database Company Go?](/ai/thu-opc-talk/) — Transcript of my Tsinghua Software Forum talk on running a one-person infrastructure company with 100× agent leverage *(in Chinese)*.
{.cards}

This isn't academic romanticism. OpenAI has already put the numbers on the table. According to an internal report they released in September, by mid-August their research org was running 3.1 agent workdays in parallel for every human workday, with researchers spending a median of more than $600 per person per day on agent compute. Their "automated research intern" milestone is already checked off; the next stop is an "automated AI researcher" by March 2028. The same report also candidly admits that on successful tasks estimated at four to eight hours of human work, a person still had to step in at least once more than half the time. That's the day-to-day reality of a dragon rider right now: the dragon already does most of the work, yet someone still has to yank the reins at critical moments.

During an open lecture at Tsinghua University, professor Tang Jie shared a telling detail: OpenAI's internal researchers now spend their days sitting in front of a screen watching systems tear ahead, occasionally cursing at an agent and giving it a kick to keep moving. It mirrors the evolution of the industrial era almost beat for beat: first came the shop-floor worker never taking his eyes off the machine, then the security guard with his feet up watching a wall of monitors, and after that, anomaly detection got automated too. Which is why the sharpest word in Tilloy's title is actually **short**.

Why is the age of dragon riders bound to be brief? Because even after the public web's human corpus is wrung dry, reinforcement learning with verifiable rewards (RLVR) and recursive self-improvement let models push past human intellectual ceilings simply by solving problems on their own. Worse still, inside OpenAI and Anthropic, beasts a full generation ahead are already grinding through open problems behind closed doors.

By Tilloy's estimate, **the dragon grows a size larger every three months.** Today we can still reassure ourselves: fine, the dragon still lacks taste, still needs me to pay the bills, and still needs me to check in once an hour. What about six months or a year from now? Once moving up another layer of abstraction still can't keep you ahead of the curve, Tilloy's warning kicks in: **"It may ride itself at some point."** When that happens, even my hourly glance at the screen becomes completely redundant.

If the endgame is that stark, why bother learning to ride the dragon today? Tilloy's answer is both clear-eyed and defiant: **"We live now, not in three years."**

Everything our generation of engineers expected to spend a lifetime exploring and building will probably get compressed into the next two or three years. Faced with that spectacle unfolding right in front of us, we can choose to be bitter bystanders, or we can climb onto the dragon's back now and take part—"for the honor of the human mind." Put more pragmatically: very few people know how to ride one yet, and anyone who refuses to climb on today may never get a leg up once the dragon grows another couple of sizes.

![An infrastructure dragon rider holding glowing reins atop a cybernetic dragon, looking down over a sprawling city of database towers](featured.webp)
{caption="The short age of dragon riders: climb on while you can still hold the reins"}

## The Shockwave Has Barely Begun {#shockwave-begins}

The big one really is here. Yet the more I sit with it, the more convinced I am that for society at large, the shockwave has barely started to unfold.

- [AI Adoption May Not Run That Deep](/en/ai/funnel/) — The frontier has already shifted violently, yet most people's day-to-day intuition still lags a generation behind.
{.cards}

When the dragon's shadow finally falls across the whole landscape, a string of hard questions will hit everyone in turn:

When top-tier specialist intelligence sells for $200 a month, what is a decade of hard-won craft and experience worth tomorrow? People say taste is humanity's last moat, yet taste is forged in the mud of writing code line by line and stepping on real bugs yourself. If all that foundational grunt work goes to the dragon from day one, where will the next generation's taste come from? Could our generation turn out to be both the first and the last dragon riders in human history? When one person is an entire fleet and an entire company, does society still need this many jobs, and do organizations still need this many layers?

And when the day finally arrives that the dragon starts riding itself, with nobody needed to pull the reins anymore, what irreplaceable thing will humans still hold?
