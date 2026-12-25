---
title: "SaaS for a Few Config Files? Terraform Cloud Down 133 Hours After Intrusion"
date: 2026-12-15
authors: [vonng]
summary: >
  Terraform Cloud went offline for 133 hours, locking customers out of their own state files for nearly six days. You paid a fortune to spread production across three clouds for resilience—so why does changing it still run through a shared switch in someone else's hands?
tags: [Cloud, Cloud-Exit, Incident, Security]
---

A friend pinged me on WeChat, nudging me to write about the Terraform outage.

My first reaction was a double take: isn't Terraform a local CLI tool? How does a command-line binary go down worldwide?

Terraform itself is a solid piece of software. You write a few `.tf` files locally, run `terraform plan` to preview what will change, and once it looks right, run `terraform apply`. Through its providers, it calls cloud APIs to spin up resources and records your inventory in a JSON file—by default, a local `terraform.tfstate`. That ledger tracks which resource in your code maps to which real instance in the cloud. As long as your laptop hasn't caught fire, how on earth could it go down?

Opening the security advisory cleared things up. What went dark was HashiCorp's hosted SaaS, **HCP Terraform**—formerly known as **Terraform Cloud**.

HashiCorp detected unauthorized access inside the platform and had to pull the plug itself. Going by the [official status page](https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W), the suspension ran from December 9 at 16:13 to December 15 at 05:33 (all timestamps UTC)—**133 hours and 20 minutes**, nearly six full days.

![HashiCorp Services Status page detailing the HCP Terraform full outage after unauthorized access and the post-restoration hardening steps on December 15](hashicorp-status.webp)
{caption="HashiCorp Services Status: HCP Terraform went completely offline for 133h 20m after unauthorized access and returned on December 15"}

Throughout those six days, your cloud VMs kept running and your databases stayed up. What stopped was making changes. Suppose traffic suddenly spikes and you urgently need two extra read replicas for your database—only to discover the Terraform Cloud pipeline you normally use won't run. Simple enough, you think: spin up two replicas by hand in the cloud console and reconcile the config later, right?

The catch: **you can't even get your own ledger back.**

## The Vault Maker Tripped Up by Its Own Bots {#compromised-bots}

The incident began on December 5 inside HashiCorp's continuous integration (CI) systems.

First up was a GitHub machine account named `hc-github-team-secure-vault-core`. A company that sells secrets vaults put both `secure` and `vault` in the bot's name—and that was the exact account used to push malicious workflows into the Vault repository. [StepSecurity dug through the public records of both compromised accounts](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline): created in 2021 and 2020, neither account was a tightly scoped, auditable GitHub App. Both were ordinary GitHub user accounts repurposed as machine users. In normal operation, the first one even pushed commits directly to Vault's main and release branches; the other, `hashibot-web`, had long handled documentation syncs.

![StepSecurity report showing both compromised accounts were long-lived GitHub machine users created in 2020–2021 rather than GitHub Apps](stepsecurity-bots.webp)
{caption="StepSecurity investigation: both compromised bot accounts were long-lived regular GitHub machine users created in 2020–2021, not scoped GitHub Apps"}

According to [Aikido's investigation](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk), in under six hours the two accounts pushed malicious workflows and test code to 12 repositories—disguised as routine checks like `docs-check`—spanning Vault, Packer, the developer portal, and the official AWS, Azure, and Google Cloud providers. After some runs stalled waiting for approval, the attacker cycled through several techniques over roughly 80 minutes, including Base64- and hex-encoding credentials before printing them to public build logs to bypass log masking. CI environments in at least six repositories showed signs of credential exfiltration.

Aikido went public on December 7, and HashiCorp issued [HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) the same day, restricting new releases. Fortunately, a subsequent review of signing and release records found no evidence that the `Signore1` signing key had been compromised or leaked, and the reviewed official release packages and providers passed integrity verification.

If you only run Terraform locally, don't assume you're just a spectator: the official providers you download every day come down that exact release pipeline. OpenTofu, the community fork, reacted faster than anyone. About 2 hours and 37 minutes after the initial CI advisory went out, maintainers [merged PR #6972](https://github.com/opentofu/registry/pull/6972), cleanly pausing metadata syncs for providers and modules under both the `hashicorp` and `opentofu` namespaces.

![GitHub opentofu/registry PR #6972, merged roughly 2 hours and 37 minutes after HCSEC-2026-64 to pause upstream syncs](opentofu-pr.webp)
{caption="OpenTofu reacted within 2h 37m of HCSEC-2026-64, merging PR #6972 to pause upstream provider and module metadata syncs"}

Everyone had barely caught their breath when, two days later on December 9, HashiCorp added a second update to the same advisory: unauthorized access had been detected in HCP Terraform, and the service was being suspended.

The platform didn't come back online until December 15 at 05:33. Going by the remediation list in the official advisory, HashiCorp spent those days rebuilding the infrastructure that hosts and deploys HCP Terraform, rotating the relevant credentials and keys, reworking inter-service network segmentation and trust policies, and removing all bots from its GitHub organization. Upon recovery, it also turned off `auto-apply` across every workspace, leaving customers to decide when to resume automated runs.

The cost of that rebuild is plain to see. Yet as of the restoration notice, HashiCorp still hadn't answered the core questions: how the two bot accounts were compromised in the first place, whether the CI breach and the HCP incident were linked, or whether anyone had accessed customer state files.

## 133 Hours Locked Out: "Regular Updates" and a Lost Weekend {#locked-out-133h}

In its shutdown notice, HashiCorp promised "regular updates" on recovery progress. Pull the timestamps straight from the official advisory and check the gaps—the numbers speak for themselves:

| Time (UTC) | Advisory Update | Gap Since Last Update |
| --- | --- | ---: |
| Dec 9, 16:13 | Unauthorized access reported; service suspended | — |
| Dec 11, 18:25 | Small subset of customers impacted and notified individually; outage continues | 50h 12m |
| Dec 14, 19:31 | Restoration estimated before Dec 15, 01:00 | 73h 6m |
| Dec 15, 05:33 | Service restored; `auto-apply` disabled on all workspaces | 10h 2m |
{.wide caption="Official HCP Terraform status updates and intervals during the 133-hour outage"}

That is what "regular" looks like to a big vendor. First wait: 50 hours and 12 minutes. Second wait: 73 hours and 6 minutes. **By the time the advisory gave its first estimated restoration time, 123 hours and 18 minutes had passed since the shutdown began.** Even co-founder [Mitchell Hashimoto](https://x.com/mitchellh/status/2131409696053461387), who left the company years ago, weighed in to call the communication "absolutely horrible."

Tracing an intrusion path takes time; that much I understand. What cannot wait five days is an operational call: do we push tonight's change back two hours, or do we pull engineers in right now to stand up an alternate environment?

One distinction matters here: the "small subset of customers impacted" line referred only to the breach investigation. The shutdown hit every customer globally—the status page read `Full outage`.

On December 10, a customer posted on the [HashiCorp Discuss forum](https://discuss.hashicorp.com/t/discussion-of-hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78875) asking when API access would return. Their company ran a large number of workspaces and wanted to inspect their state files to see which credentials needed to be rotated—except the doors were locked, and they couldn't even read state. Anyone who has operated Terraform knows the reality: even if the platform encrypts state at rest, and even if variables are flagged `sensitive` in code, database passwords, API keys, and certificate private keys can still sit verbatim inside the state ledger.

![Customer post on HashiCorp Discuss reporting they could not read state files during the lockout to check which credentials required rotation](discuss-lockout.webp)
{caption="Customer post on HashiCorp Discuss: locked out of state files, with no way to audit which credentials needed rotation"}

Data-management vendor Ataccama is another concrete example. Its CTO, Jiří Brunclík, told [TechTarget](https://www.techtarget.com/news/hashicorps-sparse-crisis-comms-erode-customer-trust/877236/) that within hours of the shutdown, the team revoked HCP's access to their AWS and Azure environments. By the morning of December 13, they had rotated every potentially exposed secret and found no evidence of abuse. Yet the platform was still down and their state remained out of reach, forcing them to rebuild it themselves—eating up a good chunk of their engineers' weekend.

Guess what they're doing next? They are already migrating to another vendor whose service supports customer-managed encryption keys, and they plan to maintain an independent copy of their critical infrastructure data.

That second half is the part I care about most: **even if you hold the encryption key, can you get the ledger out once the door slams shut?** Bringing your own key stops someone else from reading your data. What burned customers here was not being able to read it themselves during an outage—and the only fix for that is keeping a separate copy of your own.

If all the code lives in Git, why is rebuilding state such an ordeal? Because the mapping between resource names in code and real instance IDs in the cloud exists *only* in state. Run `plan` against an empty state, and Terraform may queue up brand-new instances for machines already running in production. Back to those two read replicas from the beginning: if you couldn't wait, created them manually in the cloud console, and later added them to Git, how is Terraform supposed to know your code refers to those two live instances? Until you import the existing resources into state and reconcile the drift, the next apply will collide with them. On that point, I agree with HashiCorp's call to disable `auto-apply` globally upon restoration—after six days apart, you really do need to balance the books before automation resumes.

## You Picked "Local" Mode—So Why Are You Still Waiting on Them? {#local-mode-trap}

Calling it "a few config files" is admittedly a bit uncharitable. When dozens of teams are updating production together, approval workflows, access controls, policy checks, and compliance audit trails are real needs; paying for governance makes sense. The problem is that plenty of teams thought they had left themselves a fallback, only to find the most critical file still in someone else's hands.

Take a common setup: code lives in internal Git, CI is self-hosted, and you deliberately set your HCP workspace execution mode to `Local`, figuring every command runs on your own hardware so you're covered. Check the [official documentation](https://developer.hashicorp.com/terraform/cloud-docs/workspaces/run/remote-operations): even in `Local` mode, **state reads and writes still go through HCP.** Running an HCP Agent inside your own data center puts you in the same boat—your own servers do the work, while the external SaaS dispatches the jobs. You manage the code and run the changes yourself, yet you outsourced that single JSON ledger. When upstream shuts its doors, you still can't run a `plan`.

Vendors have every incentive to push you toward hosted services. Look at HashiCorp's [FY2024 annual report](https://www.sec.gov/Archives/edgar/data/1720671/000162828024012350/hcp-20240131.htm): Terraform and Vault generated over 88% of total revenue; cloud-hosted services accounted for just 13% at the time, yet grew 62% in a single year and were highlighted as a key growth driver. Connect the dots over the past few years: per-managed-resource pricing in 2023, followed the same year by the [BSL license change](https://www.hashicorp.com/en/bsl) restricting specific competing hosted offerings—which triggered the OpenTofu fork. In February 2025, IBM [acquired HashiCorp at a $6.4 billion enterprise value](https://newsroom.ibm.com/2025-02-27-ibm-completes-acquisition-of-hashicorp,-creates-comprehensive,-end-to-end-hybrid-cloud-platform). At the end of March 2026, the legacy per-user free plan was retired, leaving the new free tier with a 500-managed-resource allowance. Put yourself in the CEO's seat: where would *you* steer customers?

Buyers have their own calculus, too. Purchasing a service that comes bundled with SOC 2 audit artifacts is usually easier than walking auditors through a homegrown workflow. There is an old saying in IT: "Nobody ever got fired for buying IBM." Today, buying Terraform Cloud quite literally *is* buying IBM. Whether that keeps you from getting fired, I can't say—but judging by Ataccama's ordeal, **buying IBM won't save your weekend.**

## Outsource Daily Ops, Never Your Recovery Switch {#recovery-switch}

When I talked this over with a few friends who run cloud services, none of them looked relaxed—watching a veteran vendor go through this makes every SaaS operator uneasy. Two months earlier, [TiDB Cloud had disclosed a service-account credential theft](https://www.pingcap.com/trust-hub/security/security-update-october-2026/) impacting some internal systems along with customer account and billing metadata. Now it was the turn of the established infrastructure vendor anchored by Vault and Terraform, taking six days offline and an infrastructure rebuild to recover. As I wrote in [When the Cloud Gets Riddled with Holes](/en/cloud/blackwall/) and [The Internet Is Getting Shot Full of Holes](/en/cloud/net-attack/), the offense-defense imbalance is amplifying collateral risk across centralized SaaS. The 2025 [Salesloft Drift incident](https://www.cybersecuritydive.com/news/hackers-steal-data-salesforce-instances/758676/) offered an earlier preview: an upstream breach leaked OAuth tokens, with Google Threat Intelligence analysts estimating that more than 700 organizations may have been affected.

Replacing long-lived cloud keys with [OIDC dynamic credentials](https://developer.hashicorp.com/terraform/cloud-docs/dynamic-provider-credentials) is absolutely the right call for reducing credential risk, and deploying an Agent inside your private network does eliminate public inbound ports. Those defenses address leaked keys, though—they do nothing for availability. Even if you nail every security best practice—no static keys, no open inbound ports, Agents running inside your own racks—I have just one question: during those 133 hours of HCP Terraform downtime, could you still ship production changes? Come tomorrow, that Agent sitting in your data center still has to phone outside for its jobs.

HashiCorp explicitly confirmed that self-hosted Terraform (including the local open-source edition and Terraform Enterprise) was not affected by the HCP unauthorized access. Aikido's write-up also noted that during the December 5 CI attack, the Vault instance used by HashiCorp's internal CI rejected connections from GitHub-hosted runners.

Self-hosting doesn't buy you immunity, either. Spin up your own GitLab, CI, and PostgreSQL, and if you aren't careful you can just as easily build an internal single point of failure that goes down from a bad command or a leaked secret. The difference is agency: when your own system goes down, *you* control who takes over, where to restore from, and whether to rebuild—without sitting around waiting for someone else's advisory. **You can outsource day-to-day operations, but don't outsource your ability to save yourself when things break.**

## The First Step Off the Cloud Is Taking Back the Control Plane {#reclaim-control-plane}

When cloud exit comes up, people usually start with the cost math. HashiCorp's 133 hours force a different calculation: even if your compute and bandwidth stay rented on public clouds for now, your control plane still needs an independent takeover path—covering code, pipelines, state, and production access.

For teams that already run internal Git, CI, and databases, bringing state back in-house isn't hard, and approvals and permissions can reuse your existing merge-request flow. Terraform natively supports the [`pg` backend](https://developer.hashicorp.com/terraform/language/backend/pg), using PostgreSQL advisory locks to block concurrent writes and database transactions to ensure atomic state persistence. If you prefer object storage, reach for the [`S3` backend](https://developer.hashicorp.com/terraform/language/backend/s3)—explicitly enable bucket versioning and `use_lockfile`, and test lock contention and accidental-deletion recovery on your own Terraform version.

For instance, two open-source projects I maintain—[Pigsty](https://pigsty.io/) and [Silo](https://silo.pigsty.io/)—can stand up those two backends respectively. As for whether high availability, backup recovery, and concurrent locking actually work as advertised, don't take any vendor's word for it, mine included: pull the plug and test it yourself.

For teams that can't leave Terraform Cloud right now, at least keep an independently accessible encrypted backup of state for your critical workspaces. Having spent my career in databases, whenever I hear "the platform keeps versioned backups," I always ask one follow-up question: **if the platform goes down, can you still get your backup out?** Historical versions stored inside HCP only become downloadable once HCP reopens, which won't help you during a six-day shutdown.

> [!WARNING] Watch Out for Split State Locks During Emergency Failover
> A backup gives you yesterday's ledger, **but your live cloud instances don't roll back to yesterday with it.** Using an independent backup for an emergency takeover follows the same discipline as a database primary-standby failover. Two copies of state carry two independent locks—neither blocks the other, yet both manage the same infrastructure. Before cutting over, verify that the original pipeline has stopped writing and no runs are still in flight; once the platform recovers, reconcile both ledgers before switching back.

Next time you schedule a multi-cloud disaster-recovery drill, don't start by pulling rack cables—rehearse today's real scenario instead. Assume Terraform Cloud won't load, its API is unreachable, and the business urgently needs those two read replicas from the start of this post. Where does the on-call engineer pull the state file? Who approves the change, and which fallback channel provisions it? Six days later, when the platform returns, how do you import those two replicas and reconcile the state? Start a stopwatch and run it for real.

If step one of your drill is sitting there waiting for a vendor to open the door, then you paid top dollar to put production on three clouds—**and still left your change pipeline on a single switch.**

## Further Reading {#further-reading}

### Cloud Security, AI Vulnerabilities, and SaaS Control {#reading-saas}

- [When the Cloud Gets Riddled with Holes](/en/cloud/blackwall/)
- [The Internet Is Getting Shot Full of Holes](/en/cloud/net-attack/)
- [Your SaaS, Someone Else's Kill Switch](/en/cloud/slack-exit/)
- [The Single-Tenant Era: A Paradigm Shift in SaaS](/cloud/single-tenant-saas/) (Chinese)
- [PostgreSQL Just Patched 52 CVEs in a Single Minor Release](/en/pg/minor-earthquake/)
- [On Trusting Open-Source Supply Chains](/en/db/tuna-mirror-site/)
{.cards .td-cards-list}

### Public Cloud and Core Service Outage Postmortems {#reading-outages}

- [Microsoft Azure Global Outage: Storage Host Agent Crash Hits 90% of Regions](/en/cloud/azure-failure/)
- [Ten Hours Without Exchange: Inside Microsoft's Cascading M365 Outage](/en/cloud/ms-exchange-down/)
- [Cloudflare's Nov 18 Outage, Translated and Dissected](/en/cloud/cf-ck-down/)
- [How One AWS DNS Failure Cascaded Across Half the Internet](/en/cloud/aws-dns-failure/)
- [Taking Down Half the Web: The Global Google Cloud and Cloudflare Outage](/cloud/gcp-cf-outage/) (Chinese)
{.cards .td-cards-list}

### Open-Source Rug Pulls, SLAs, and Cloud Exit {#reading-cloud-exit}

- [Redis Going Non-Open-Source is a Disgrace to "Open-Source" and Public Cloud](/en/db/redis-oss/)
- [KubeSphere: Trust Crisis Behind Open-Source Supply Cut](/en/cloud/kubesphere-rugpull/)
- [MinIO's One-Year Memorial: How to Revive a Dead Open-Source Project](/en/db/minio-silo-1year/)
- [SLA: Placebo or Insurance?](/en/cloud/sla/)
- [Cloud-Exit High Availability Secret: Rejecting Complexity Masturbation](/en/cloud/uptime/)
- [Self-Hosting Databases Off the Cloud: From Artisanal Craft to Industrial Engineering](/en/cloud/self-hosting-industrialized/)
- [Column: Cloud-Exit](/en/cloud/exit/)
{.cards .td-cards-list}
