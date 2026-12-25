---
title: "The Soft Cloud Exit: Keep Cloud IaaS, Drop RDS"
date: 2026-12-22
authors: [vonng]
summary: >
  Rising hardware costs have pushed up the bar for a full cloud exit, but a "soft cloud exit"—keeping cloud IaaS while stripping out high-margin RDS and managed Kubernetes—pays off at any scale. Running three $95/year RackNerd VPS boxes with Pigsty and Codex handling ops, I serve three six-figure-traffic sites while reclaiming predictable bills and cloud-neutral freedom.
tags: [Cloud, Cloud-Exit, RDS, Pigsty]
---

When most people hear "cloud exit," they picture pulling out of public cloud altogether: buying bare-metal servers, leasing colocation racks, and pulling dedicated fiber. I call that a **hard cloud exit**.

A hard cloud exit has never been cheap to pull off; it only pays past a certain scale. The industry rule of thumb is that you need at least half a rack of gear—an annual cloud bill in the millions to tens of millions of RMB (roughly $500K and up)—before owning hardware makes financial sense. A few years ago, when servers were cheap, a company spending RMB 1–2 million ($150K–$300K) a year could still stretch, pick up a batch of secondhand machines, and come out ahead. The teams that took my advice back then and bought servers early have [already made a killing](/en/cloud/cloud-exit-2026/). Today, with hardware prices surging, that threshold sits far higher than it used to.

Yet the cloud exit I have been advocating has never meant only buying bare metal. There is a second strategy that **pays off at any scale and any stage**: a **soft cloud exit**.

Cloud markups split cleanly into two layers. One is raw elastic infrastructure (IaaS): virtual machines, block volumes, object storage, and CDNs. The other is the managed services layer (PaaS) bolted on top, with managed databases (RDS) and managed Kubernetes (K8s) as the prime examples. A **soft cloud exit** means treating cloud providers strictly as commodity suppliers of raw IaaS while stripping out high-margin PaaS services like RDS and managed Kubernetes.

For most teams and solo developers, that is the move that actually matters.

## 1. RDS: Arbitraging Information Asymmetry and Fear {#rds-arbitrage}

Three or four years ago, I wrote *[Are Cloud Databases an IQ Tax?](/en/cloud/rds/)*, breaking down how major cloud providers price their managed databases. Strip away the branding, and RDS is just standard cloud VMs and block storage wrapped in the vendor's proprietary control plane, sold back to you at several times the raw resource cost. Put an open-source database control plane like [Pigsty](/en/pigsty/) in your own hands, and that markup vanishes—you get better operational control at a fraction of the price.

The predictable pushback is: "Sure, you run over 20,000 vCPUs of PostgreSQL and Redis—of course you profit from leaving the cloud. For a tiny startup just getting off the ground, the cloud has to be the smarter choice." Fair enough: I would never tell an early-stage team to go buy servers and lease rack space. That still leaves plenty of room to cut waste through a soft cloud exit—you can keep renting cloud IaaS while owning the PaaS layer yourself, starting with the database.

Case in point: today, while choosing the architecture for a tiny new business, a friend compared RDS pricing against plain cloud VMs across several providers. Running the numbers, he found that self-hosting on bare VMs with Pigsty cut his annual bill roughly in half. Don't shrug that off—**a dollar saved is worth more than a dollar earned, because you don't pay income tax on it.**

![A three-year cloud deployment quote: three 8 vCPU / 16 GB ECS instances total RMB 17,936.64 and managed container service CCE costs RMB 7,574.40, while two 4 vCPU / 8 GB primary-standby PostgreSQL RDS clusters cost RMB 34,740.00 and two 2 vCPU / 4 GB test RDS instances cost RMB 7,416.00](huawei-rds-quote.webp)
{caption="A real three-year cloud quote for a small project: three 8C/16G app VMs cost under RMB 18,000 (~$2,500), while two 4C/8G HA PostgreSQL RDS clusters run RMB 34,740 (~$4,900)"}

![WeChat screenshot: after running the numbers, a friend concludes "RDS is pretty expensive—better off just buying VMs," noting that self-hosting with Pigsty saves roughly RMB 15,000 (~$2,100) even for a project this small](rds-savings-chat.webp)
{caption="Even for a tiny early-stage project, swapping RDS for plain cloud VMs plus Pigsty cuts out a hefty chunk of pure markup"}

Better yet, a soft cloud exit doesn't forfeit the genuine strengths of the cloud. Elastic scaling, fast provisioning, pay-as-you-go compute—you keep all the perks cloud vendors love to pitch. You simply stop paying rent on their closed management wrapper.

Over the past few years, I've put a lot of work into making Pigsty dead simple to run. Years ago, bringing in a database consultant to install and hand over a high-availability cluster like this could easily run over RMB 100,000 ($15K+). Today it costs nothing: as long as you know how many nodes you have, you follow the Quick Start, run a handful of commands, and the whole stack comes up in minutes.

Unfortunately, most people either don't know an alternative exists or can't get past the mental block: "I don't know how this works," "I'm nervous," "What if I break production?" That fear of the unknown is what keeps countless developers and companies dutifully paying tribute to cloud vendors year after year.

## 2. Conversational Ops in the Age of AI Agents {#ai-agent-ops}

If self-deployment still carried a slight psychological barrier before, modern AI agents have erased what was left of it. Without knowing a single internal detail of Pigsty, you can talk an agent through the entire lifecycle—buying servers, wiring up the network, deploying the cluster, and handling day-to-day operations.

Take a recent migration of mine. I moved three new sites: [pg.center](https://pg.center) (a PostgreSQL knowledge graph), [pgsql.cc](https://pgsql.cc) (the Chinese PostgreSQL community), and [pgext.cloud](https://pgext.cloud) (a PostgreSQL extension catalog). Only a few months after launch, they are already drawing six-figure visitor counts and substantial traffic.

```gallery
![Google Analytics last 90 days for pg.center: 210K active users, 210K sessions, 650K events](ga-pg-center.webp) # pg.center: 210K active users and 650K events over the last 90 days
![Google Analytics last 90 days for pgsql.cc: 300K active users, 300K sessions, 1.01M events](ga-pgsql-cc.webp) # pgsql.cc: 300K active users and 1.01M events over the last 90 days
![Google Analytics year-to-date stats for pgext.cloud: 130K active users, 130K views, 500K events](ga-pgext-cloud.webp) # pgext.cloud: 130K active users and 500K events year-to-date
```

My static sites are all built with [Oink](/en/ai/md-vs-html-oink/) and hosted straight on Cloudflare. These three are different: they are heavily database-backed. Nearly every page you load is rendered on the fly from PostgreSQL, and at this request volume they still need to run on real VPS hosts.

Rather than paying any cloud provider for RDS, I bought three plain VPS instances on RackNerd and stood up the cluster with Pigsty. Through the entire rollout, I didn't type a single ops command myself. I just explained what I wanted in plain language and handed execution to Codex:

1. **Provisioning and networking**: After clicking through checkout for the three machines, I told Codex: "I just bought three VPS instances on RackNerd. Grab the credentials from my email, log into the control panel to reinstall the OS, and get SSH and networking sorted out—I want them meshed into a private WireGuard network." It handled all the tedious provisioning grunt work on its own.

   ![Codex app (GPT-6.3 Astra Max) log: automatically completed OS reinstallation, passwordless SSH setup, and access verification across 8 admin identities for three RackNerd VPS nodes (r3, r4, r5; Debian 13, 6 vCPU, 8 GiB RAM) in 19 minutes 13 seconds](codex-racknerd-init.webp)
   {caption="Hands-free provisioning: Codex took 19 minutes to reinstall the OS, configure passwordless SSH, and verify access across all three RackNerd nodes"}

2. **Cluster planning and deployment**: Once the base hosts were ready, I followed up: "Plan a three-node Pigsty cluster for apps A, B, and C, with one database per service." Just like that, the whole high-availability cluster was up and running.

   ![Pigsty v4.7.0 Grafana overview dashboard (demo.pigsty.cc) managing the three-node pg-pgsty HA cluster, cloud hosts, and the full stack including Nginx, Grafana, VictoriaMetrics, VictoriaLogs, and etcd](pigsty-grafana-overview.webp)
   {caption="A three-node Pigsty HA cluster and full monitoring stack stood up in one go, with every component visible at a glance"}

3. **Off-site backups and routine maintenance**: Every migration and release since then has gone through Codex the same way. Backups took zero fuss—I just told it to provision a Cloudflare R2 bucket and wire up automated off-site database backups.
{.steps}

You never have to memorize sprawling config files or obscure flags. You only need to be clear on three high-level decisions:

- Where your servers live;
- Where your backups go (such as Cloudflare R2);
- Which services need databases on the cluster.

State your intent clearly, and the agent fills in the rest. Even in the worst case—say you actually nuke the database while tinkering—a clean backup is still sitting safely in Cloudflare R2. Just tell the agent: "Follow Pigsty's PITR docs to recover to right before the failure, then audit this setup for security holes and harden it." It will walk through both without a hitch.

I'll bet that running **Pigsty + Codex** yourself beats expensive RDS on both response speed and support quality. When something breaks on a public cloud, you file a ticket and watch it escalate from Tier 1 to Tier 2 to Tier 3—all the way to Tier 7—spending a full day trading canned replies with outsourced support, only to come away with less clarity than Codex gives you in a few exchanges.

## 3. Closing Vibe Coding's Last Mile: A Software Delivery Stack {#last-mile-delivery}

Zoom out a level, and this hits a central fault line in AI-era software engineering: **the gap between writing software and shipping it to production.**

Today's AI agents are absurdly good at writing code. Even non-programmers—the new wave of vibe coders—can chat with Codex and build a respectable app. Yet in the full software lifecycle, writing code is only step one. After that come testing, deployment, launch, DNS and TLS wiring, persistent storage, monitoring and alerting, and continuous delivery. Once the app is written, most beginners and vibe coders are completely in the dark about getting it into real users' hands—and today's AI agents are far less smooth at shipping production services than they are at writing code.

**That last mile is exactly what Pigsty fills in.**

Drop Pigsty onto any cloud VM or VPS and you immediately get a web server, domain and TLS certificate management, databases, observability, object storage, and automated backups. Long past being a standalone database tool, Pigsty is a batteries-included **application delivery stack**. Every public website I run, along with my entire fleet of local and cloud machines, is managed under it.

![Private network topology: 6 local dev machines (100.99.0.0/24) connect via Tailscale through primary gateway PG·R9 and backup SSH entry JP·R8, bridging to 9 cloud nodes (10.99.1.0/24) in a 36-link full-mesh WireGuard network](private-network-topo.webp)
{caption="My private network spanning 6 local dev machines and 9 cloud hosts—both topology design and rollout were handed off to Codex in plain language"}

## 4. The Bigger Payoff Beyond Cost Savings {#beyond-cost-savings}

Saving money is only the most obvious reward of a soft cloud exit. Worse than public cloud being expensive is having no idea what you're actually going to owe.

Public cloud metered pricing is so Byzantine that even an actuary would struggle to predict it—wire up nothing more than object storage behind a CDN, and the month-end invoice can still leave you scratching your head. Harder still to guard against are sudden billing blowups: a full-table scan on Cloudflare D1 running up an RMB 100,000 (~$14,000) tab, or a forgotten serverless function getting caught in an infinite loop and autoscaling your bill through the roof. By contrast, a plain VPS paired with an open-source stack gives you costs clear enough to sleep easy on:

- **Compute and database**: Each of the three RackNerd boxes I mentioned packs 6 vCPUs, 8 GB of RAM, 140 GB of storage, and unmetered bandwidth for around $90 a year (I paid `$94.98/year` each on a Black Friday promo)—$285 total for all three, or under RMB 2,000 a year. You pay upfront for the year, your spend is hard-capped, and you can burn all the bandwidth you want without hovering over quota dashboards worrying about an unexpected spike. Pull up any major cloud provider's pricing page and see what a comparable 6-vCPU, 8 GB, 140 GB high-availability PostgreSQL setup runs you per year: easily several thousand dollars (tens of thousands of RMB).

  ![RackNerd billing screenshot: three 8 GB KVM VPS (Black Friday 2026) instances billed annually at $94.98 USD each](racknerd-billing.webp)
  {caption="Annual invoice for three RackNerd 8 GB KVM VPS instances: $94.98/year each, hard-capped at $284.94 total (under RMB 2,000)"}

- **Object storage and backups**: Pair that with Cloudflare R2, and storing 100 GB runs a buck or two a month—effectively a rounding error.
- **China-bound traffic routing**: If your users are in mainland China, adding a tiny Linode or BandwagonHost VPS as a relay keeps latency low for next to nothing.

Do that math once, and it becomes obvious: more than half of what people hand over to public cloud providers is money wasted purely for lack of information and perspective.

Saving money feels great, sure. From an architect's chair, though, the bigger prize of breaking vendor lock-in is **portability, consistency, simplicity**, and the quiet relief of **predictable bills**.

The moment you aren't welded to a single vendor's proprietary control plane, your architecture turns clean, portable, and free. The exact same Pigsty stack can run on public cloud VMs today and move into a home lab tomorrow. Scale it up and it runs a data center of more than a thousand physical servers; scale it down and the whole stack fits inside a laptop. If one provider raises prices, you can migrate workloads gradually to another with zero drama—the leverage stays in your hands.

> [!IMPORTANT] The Minimalist Core of Data Infrastructure
> At bedrock, data infrastructure boils down to just two primitives: **[PostgreSQL and object storage (PG + S3)](/en/db/pg-s3-md/)**. Nail those two pillars and the rest of the stack composes from them—as the *Tao Te Ching* puts it, one begets two, two begets three, and three begets everything. You reduce every cloud provider to a pure commodity supplier of compute and bandwidth—go wherever it's cheaper and better. Put Cloudflare CDN in front of it, and you have a simple, reliable, rugged data stack that will carry you all the way to IPO.

That is exactly what [Pigsty](/en/pigsty/) is built to give everyone: an open-source, cloud-neutral foundation for data infrastructure.
