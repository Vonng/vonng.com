---
title: "Microsoft Azure Global Outage: Storage Host Agent Crash Hits 90% of Regions"
date: 2026-12-14
authors: [vonng]
summary: >
  Microsoft Azure suffered a global storage outage, triggering alerts across 90% of its public cloud regions and disrupting 11 core services including Virtual Machines, Azure SQL Database, and Cosmos DB. Eight hours in, Microsoft was still working through recovery.
tags: [Cloud, Cloud-Exit, Incident, Commentary]
---

Just a month ago, Microsoft served up a [global Exchange Online and Microsoft 365 outage](/en/cloud/ms-exchange-down/). Barely thirty days later, **Microsoft Azure's** own underlying storage layer went down worldwide.

Starting at **17:30 UTC on December 13, 2026 (01:30 Beijing time on December 14)**, Azure Storage suffered a **global outage** (`YG6T-SK8`). Across the Americas, Europe, Asia-Pacific, the Middle East, and Africa, **58 of Microsoft's 64 public cloud regions (90.6%) lit up with warnings at once**.

The failure hit Azure's **storage data plane** directly, rippling across **11 core services**, including Virtual Machines, Azure SQL Database, Cosmos DB, Key Vault, Container Registry, and Service Bus. As of press time at **01:00 UTC (09:00 Beijing time)**—**seven and a half hours** into the incident—Microsoft was still working on recovery.

![Azure's official status page showing the 00:07 UTC advisory and warning icons across 58 commercial cloud regions](azure-status.webp)
{caption="Azure Status (00:07 UTC): Storage Accounts and Virtual Machines lit up with warnings across 58 commercial cloud regions"}

## Verified Facts {#verified-facts}

On the [Azure Status page](https://azure.status.microsoft/en-us/status) ([Chinese version](https://azure.status.microsoft/zh-cn/status)) updated at **00:07 UTC (08:07 Beijing time)**, **the rows for Storage Accounts and Virtual Machines showed warnings across all 58 affected regions**. **Azure Government** and **Azure China (operated by 21Vianet)** stayed clear.

Warnings also went up for **Virtual Machine Scale Sets**, **Azure Cosmos DB**, **Azure Data Explorer**, **Key Vault**, **Logic Apps**, **Service Bus**, **Azure SQL Database**, **Container Registry**, and, in a subset of regions, **Web Apps**.

![Timeline of the global Azure Storage outage from 17:30 UTC on December 13 to 00:50 UTC on December 14 (01:30–08:50 Beijing time)](timeline.webp)
{caption="Global Azure Storage outage timeline: from 17:30 UTC on Dec 13 through ongoing phased recovery at 00:50 UTC on Dec 14"}

According to Microsoft's **00:50 UTC (08:50 Beijing time)** [status update](https://azure.status.microsoft/en-us/status/feed/), **roughly 50% of impacted virtual machines had recovered** over the previous 45 minutes, while data platforms such as Azure SQL Database and MySQL continued to improve steadily. Microsoft had begun rolling out its recovery procedure to the next batch of storage stamps, though some still needed additional investigation and manual recovery.

## Ecosystem Fallout {#ecosystem-fallout}

Engineers on [Hacker News (#50880412)](https://news.ycombinator.com/item?id=50880412) and Reddit's `r/AZURE` and `r/sysadmin` threads posted symptoms from the ground.

![Downdetector 24-hour outage report chart for Microsoft Azure](downdetector.webp)
{caption="Downdetector 24-hour Microsoft Azure report spike as the storage outage hit"}

- Around `19:40 UTC`, users found that Microsoft account subscription pages failed to load.
- Operators reported that VMs appeared started in the Azure Portal and disk attachment issues looked resolved, yet boot diagnostics remained stuck on the **Hyper-V boot screen**.
- Developers questioned Microsoft's release discipline outright: was there a wave-based rollout at all, and did it have sufficient bake time?

Status pages across major cloud platforms and SaaS vendors also confirmed the cascading fallout:

1. Starting at `19:12 UTC`, **Azure DevOps** ([`Event #924850830`](https://status.dev.azure.com/_event/924850830)) reported degraded Artifacts across **all 8 geographies**—the United States, Canada, Brazil, Europe, the United Kingdom, Asia-Pacific, Australia, and India. Its incident log stated bluntly: *"There is a global Storage outage impacting many Azure Services."*
2. **Snowflake** ([`INC20000401`](https://stspg.io/zwsswrpn2m61)) opened an incident at `20:18 UTC`, reporting degradation across **18 affected Azure regions**. Customers risked stalled or timed-out queries, and Snowpipe Streaming, Tasks, Replication, and Snowpark Container Services could also be disrupted.
3. [**MongoDB Atlas**](https://stspg.io/0w450jd5ttjm) posted an advisory at `21:45 UTC` noting that the Azure storage-layer outage was affecting multiple regions: impacted clusters were unreachable and could enter **restart loops**, while new cluster deployments might also fail.
4. [**JFrog Cloud Platform**](https://stspg.io/79ky66mss94n) reported an outage in Azure US East at `18:37 UTC`, impacting Xray, JAS, Curation, and Catalog, before announcing recovery at `00:42 UTC` the next day.
5. [**Blackbaud**](https://stspg.io/83gwxyvm2qdg) posted an Azure outage alert as early as `18:10 UTC`. In its `23:05 UTC` update, [**ServiceTitan**](https://stspg.io/ppsg87tthblf) noted that Azure recovery was uneven and some databases remained unstable.
6. **Microsoft 365** tenant service health advisory `MO1590653` (starting at `18:30 UTC`) showed that Azure Storage performance falling below thresholds also impacted Fabric/Power BI, Intune, Viva Engage, Defender for Cloud Apps, and parts of SharePoint and OneDrive access.

India's largest airline, **IndiGo**, publicly confirmed that the global Microsoft service outage caused intermittent failures across some of its systems and online services.

The timing was especially awkward. The outage started at 12:30 PM EST on Sunday (17:30 UTC), dragged past the seven-hour mark, and sent the recovery window crashing straight into the **Monday morning rush across Asia-Pacific**.

## Failure Analysis {#failure-analysis}

1. **Faulty component**: The **Host Agent (`RDAgent`)**, which manages the underlying servers supporting Azure Storage, unexpectedly terminated or failed to start, pushing affected hosts into an unhealthy state where they could no longer serve storage requests.
2. **Failure signature**: Microsoft identified **indications of memory corruption** inside the Host Agent, while its initial analysis found **no evidence of a cybersecurity event**.
3. **Suspected trigger**: After deployment activity was paused, new server failures dropped off. Microsoft suspects a **recent software or configuration change**, though it has not yet confirmed the specific change or root cause.
4. **Recovery procedure**: **Clear the Host Agent's internal state → restart the agent → reset the server's health status**, without requiring a full server reboot.

![Six-layer fault cascade diagram showing how a Host Agent crash propagated across 58 Azure regions](fault-cascade.webp)
{caption="Six-layer fault cascade: how a Host Agent (RDAgent) crash tore through storage stamps across 58 Azure regions and downstream SaaS"}

### History Rhymes {#history-rhymes}

Zoom out on the timeline, and even the failure modes feel uncannily familiar.

2014-11-18
: **Global Azure Storage outage**: Microsoft enabled a configuration toggle meant to save CPU on Table front ends across Blob front ends as well, tripping a latent infinite-loop bug. The change bypassed staggered rollout waves, and the wedged Blob front ends could no longer accept rollback commands, forcing restarts. In its [official postmortem](https://azure.microsoft.com/en-us/blog/final-root-cause-analysis-and-improvement-areas-nov-18-azure-storage-service-interruption/), Microsoft pointedly used **West Europe and North Europe** as its textbook example of why paired disaster-recovery regions must upgrade on staggered schedules. Twelve years later, `Storage Accounts` in West Europe and North Europe lit up with alerts side by side.

2025-10-29
: **Azure Front Door global outage (8 hours, 24 minutes)**: Incompatible configuration metadata triggered delayed crashes that slipped past staged rollouts and even poisoned the "last known good" rollback snapshot, affecting the Azure Portal and Microsoft 365.

2026-02-02
: **Azure storage policy change outage (Feb 2–3)**: A policy update mistakenly disabled anonymous read access on a set of Microsoft-managed storage accounts, hitting VMs, AKS, Azure DevOps, and GitHub Actions.

2026-11-12
: **[Global Exchange Online and M365 outage (Nov 12–13)](/en/cloud/ms-exchange-down/)**: The process responsible for establishing secure connections overloaded, causing servers to stop processing requests.
{.timeline}

[Cherry Servers' 2025 cloud outage report](https://www.cherryservers.com/blog/cloud-outages) compiled public incident disclosures from August 2024 through August 2025. AWS logged 38 incidents averaging 1.5 hours. Google Cloud logged 78 incidents averaging 5.8 hours. **Microsoft Azure logged 9 incidents—averaging 14.6 hours apiece.**

Across the rest of the public cloud industry, the script has been much the same: [Alibaba Cloud's control plane going dark](/en/cloud/aliyun/), [a bad API config propagating across Tencent Cloud](/en/cloud/qcloud/), [a global policy-check cascade hitting GCP](/cloud/gcp-cf-outage/), [an automated DNS race condition wiping DynamoDB records in AWS `us-east-1`](/en/cloud/aws-dns-failure/), and [a permissions change blowing past proxy limits at Cloudflare](/en/cloud/cf-ck-down/).

## My Take {#my-take}

Staring at 58 packed columns of warning icons on Microsoft's status page, I barely even blinked. This is just the latest episode in a three-year run of public-cloud demystification.

With this Azure outage still unfolding, three points are worth spelling out again.

### 1. Mega-Scale Has Its Own Incurable Pathologies {#mega-scale-pathology}

Public cloud sales teams love intimidating small and midsize businesses with "99.99% availability," "global active-active," and "24/7 world-class experts": "How could servers you rack yourself ever be as reliable as a hyperscaler?"

Rent two racks in a conventional colocation facility, run a few primary-replica databases alongside your application servers, and maintain off-site cold backups. Your entire stack comes down to a handful of legible components. A disk dies, you swap it; a process crashes, you restart it.

On a hyperscale public cloud, supporting layers of nested PaaS services forces the provider to pile armies of automated agents, global config-distribution meshes, distributed orchestrators, and health probes underneath. At that scale, complexity turns on the architecture itself—**one small fault cascades everywhere**. Your business only ever needed a few servers, yet moving to the cloud puts you on the hook for the tail risk of a sprawling distributed beast.

### 2. Never Grow Numb to the "Makeshift-Crew" Law {#makeshift-crew-law}

Plenty of people still look at cloud giants through rose-tinted glasses, assuming an outage this big must involve a natural disaster, a cut fiber trunk, or a nation-state cyberattack. Read the actual postmortems from the past few years, though, and **the usual culprits are fat-fingered edits, botched configs, code regressions, and canary rollouts that exist only on paper**.

Parametrix's *Cloud Outage Risk Report* notes that human error has topped the root-cause list for major cloud providers year after year, accounting for 68% of incidents in 2024.

Hyperscale platforms amplify that exposure many times over. If you manage a small colocation cage with a handful of racks, how many low-level infrastructure changes do you make in a year? A few—and you can watch each one land. On a major public cloud, teams push software patches, modify security policies, and ship config updates to the fleet every day. High change velocity meets a massive blast radius; breakage is only a matter of time.

Never grow numb to the "makeshift-crew" law—the basic truth that even the biggest organizations are winging it behind the curtain. No matter how prestigious the brand, the people typing commands, reviewing PRs, and clicking deploy are still fallible humans. **When you buy the turnkey convenience of mega-scale, you inherit the structural risk of its constant stream of changes along with it.**

### 3. Physical Redundancy Can't Fix Common-Mode Failures—and This Went Beyond the Control Plane {#common-mode-failure}

After every big outage, cloud evangelists chime in with the same lecture: "Why weren't you on Multi-AZ? Why didn't you buy cross-region disaster recovery?"

Fine. You paid for it and turned on Geo-Redundant Storage (GRS). So where do you fail over?

Replicas, multiple availability zones, and paired regions genuinely help when a drive dies, a power feed trips, or a data center floods. **Physical redundancy does nothing against a software-layer common-mode failure.** This time, even West Europe and North Europe—each other's designated disaster-recovery pair—lit up simultaneously.

Microsoft itself had to warn customers in its incident updates to check whether the paired region was healthy before failing over. Some backup regions were hit as well, and because cross-region replication is asynchronous, forcing a failover might not restore service—and could cause outright data loss.

Worse still, the damage **went well beyond the control plane**. When Tencent Cloud's control plane and APIs went down in the past, existing VMs and databases at least kept running. Here, Azure broke the underlying storage layer itself: VMs froze on the Hyper-V boot screen, Snowflake queries risked timing out, and MongoDB Atlas clusters became unreachable or fell into restart loops.

Counting on an SLA to cover the damage afterward? I already ran the numbers in [SLA: Placebo or Insurance?](/en/cloud/sla/). Those prorated monthly billing credits aren't even a rounding error next to lost business and engineers burning through the night to put out fires. Serious disaster recovery starts with [rejecting unnecessary complexity](/en/cloud/uptime/) and keeping either a **cross-cloud escape hatch** or **a baseline of self-hosted control off the cloud**.

## Official Status Bulletin (00:50 UTC) {#official-bulletin}

> [!QUOTE]+ Microsoft Status Bulletin (`YG6T-SK8` · 2026-12-14 00:50 UTC / 08:50 Beijing time)
>
> **What happened**
>
> Starting at approximately 17:30 UTC on 13 December 2026, we identified an issue affecting a subset of Azure Storage infrastructure across multiple regions, resulting in some storage resources becoming unavailable and causing failures for customers accessing affected resources. Other Azure services that depend on the impacted storage infrastructure may also experience disruption.
>
> **What we currently understand**
>
> Our investigation has identified failures involving a software component responsible for managing the underlying servers that support Azure Storage. This component, known as the **Host Agent (RDAgent)**, is unexpectedly terminating or failing to start, causing affected servers to enter an unhealthy state and become unavailable to serve storage requests.
>
> Our initial analysis has found **no evidence of a cybersecurity event**. We have identified indications of **memory corruption** within the Host Agent, which may explain why it is failing to start or remain operational.
>
> Based on the timing of the issue and the reduction in new server failures after deployment activity was paused, we believe the failures **may be associated with a recent software or configuration change**. However, we have not yet confirmed the specific change or the underlying root cause, and our investigation is continuing.
>
> **Mitigation and recovery**
>
> We are seeing strong signs of recovery across regions and services, with approximately **50% of impacted VMs recovered** over the past 45 minutes. SQL DB, MySQL, and other data platforms continue to show steady improvements. We have begun rolling out the recovery procedure to the next set of storage stamps. The recovery process is designed to run in parallel across impacted storage stamps, allowing us to accelerate restoration beyond the manual recovery efforts already underway. We will continue to monitor the results closely to confirm that recovered servers remain healthy and that storage availability continues to improve.
>
> **Next steps**
>
> Our immediate priority remains restoring affected storage resources safely and at scale while continuing to investigate the underlying cause of the Host Agent failures.
>
> We are closely monitoring the rollout procedure as resources and services across regions continue to recover. There is a subset of stamps which need additional investigation and manual recovery effort and are being worked in parallel. We will continue to provide updates on overall recovery status or as events warrant.
>
> *This message was last updated at 00:50 UTC on 14 December 2026 (08:50 Beijing time).*

## Further Reading {#further-reading}

### AWS {#reading-aws}

- [How One AWS DNS Failure Cascaded Across Half the Internet](/en/cloud/aws-dns-failure/)
- [AWS's Official DynamoDB Outage Postmortem](/en/cloud/aws-postmotem/)
- [AWS Tokyo Availability Zone Outage Hits 13 Services](/cloud/aws-tokyo-outage/) (Chinese)
{.cards .td-cards-list}

### Alibaba Cloud {#reading-aliyun}

- [What Can We Learn from Alibaba Cloud's Global Outage?](/en/cloud/aliyun/)
- [Alibaba Cloud: The High-Availability Disaster Recovery Myth Shattered](/en/cloud/aliyun-ha/)
- [Major Incident: Alibaba Cloud Had a Core Domain Seized](/cloud/aliyun-domain-seized/) (Chinese)
- [Amateur Hour on Full Display: Alibaba Cloud's PostgreSQL Outage](/en/cloud/rds-failure/)
- [Alibaba Cloud's CDN Went Down—Don't Forget to File Your SLA Claim](/cloud/aliyun-cdn-sla/) (Chinese)
{.cards .td-cards-list}

### Tencent Cloud {#reading-tencent}

- [Tencent Cloud's Second Epic Meltdown](/cloud/tencent-epic-fail-2/) (Chinese)
- [Tencent Cloud: Amateur Hour in Plain Sight](/cloud/tencent-disgrace/) (Chinese)
- [What Can We Learn from Tencent Cloud's Major Outage?](/en/cloud/qcloud/)
- [Wiped Out Over an Unpaid ¥2 Tencent Cloud Bill: How a 100,000-User App Vanished](/cloud/tencent-2yuan/) (Chinese)
{.cards .td-cards-list}

### Azure and the Microsoft Ecosystem {#reading-azure}

- [Ten Hours Without Exchange: Inside Microsoft's Cascading M365 Outage](/en/cloud/ms-exchange-down/)
- [Blue Screen Friday: Amateur Hour on Both Sides](/en/cloud/bsod-friday/)
- [GitHub Sitewide Outage: Did the Database Bite Them Again?](/cloud/github-outage/) (Chinese)
- [OpenAI Global Outage Postmortem: K8S Circular Dependencies](/en/cloud/openai-failure/)
{.cards .td-cards-list}

### Other Cloud Providers {#reading-others}

- [Taking Down Half the Web: The Global Google Cloud and Cloudflare Outage](/cloud/gcp-cf-outage/) (Chinese)
- [Wiped Clean: How Google Cloud Nuked a Major Fund's Entire Cloud Account](/en/cloud/gcp-unisuper/)
- [Cloudflare's Nov 18 Outage, Translated and Dissected](/en/cloud/cf-ck-down/)
- [Huawei Cloud Incident: Was IAM Involved?](/en/cloud/huawei-iam/)
- [Oracle Cloud Fiasco: 6 Million User Authentication Records Reportedly Leaked](/cloud/oracle-cloud-leak/) (Chinese)
- [Claude's Global Outage: Missiles or a Success Tax?](/en/cloud/claude-outage/)
{.cards .td-cards-list}

### SLAs and Cloud Exit {#reading-sla}

- [SLA: Placebo or Insurance?](/en/cloud/sla/)
- [Stop Fetishizing Complexity: Staying Reliable Off the Cloud](/en/cloud/uptime/)
- [Column: Cloud-Exit (A Contrarian Series on the Cloud)](/en/cloud/exit/)
{.cards .td-cards-list}
