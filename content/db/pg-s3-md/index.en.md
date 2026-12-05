---
title: "The Three Data Standards of the AI Era: PostgreSQL, S3, and Markdown"
date: 2026-12-04
authors: [vonng]
summary: >
  The war over foundational data standards in the AI era is already over. Neither specialized vector databases nor bloated lakehouse suites won; three plain de facto standards did: PostgreSQL, S3, and Markdown.
tags: [PostgreSQL, AI, Object Storage, Documentation]
---

Right now, the tech industry has eyes only for foundation models, inference frameworks, GPU clusters, and AI infrastructure. Everyone is counting GPUs, megawatts, and tokens per second, as if stacking enough silicon and parameters repeals the old laws of software engineering.

After more than a decade working on databases, watching the AI wave has only made me more certain of a plain truth: **compute is the fuel, models are the engine, and what ultimately decides everything is the cargo—data.**

Spend enough years around databases, and you lose any mystique about database software itself. Nothing about a database engine is sacred; it has held the center of system software for half a century simply because it sits **closest to the data**. The LLM era is no different. Labs happily open-source model weights, inference code, and training frameworks, yet not one frontier player is willing to share its **training data recipe**.

Even DeepSeek, practically the patron saint of open-weights AI, publishes its weights and frameworks while keeping its data recipe under lock and key. Plainly put, a model is just a lossy compression of a specific data recipe at a single point in time. Models depreciate and get replaced every six months, and compute will eventually flatten into an undifferentiated utility like electricity. Only state and data stay put and resist replacement.

In the data world, once a standard crosses a tipping point, its gravity compounds on itself. Here is the call I want to make today: **the war over foundational data standards in the AI era is already over. Neither specialized vector databases nor bloated lakehouse suites won. Three plain de facto standards did: PostgreSQL, S3, and Markdown.**

![Watercolor illustration of the three data standards: S3, PostgreSQL, and Markdown](featured.webp)

## 1. Three Forms of State: Why These Three?

A relational database, an object storage protocol, and a plain-text markup language look like an odd trio on the same table. Yet strip cloud components, enterprise software, and today's AI agents down to the bedrock, and ask one basic question: **what does a digital system actually need to remember?**

Core state largely collapses into three things:

- **Structured mutable state (PG)**: accounts, transactions, permissions, metadata catalogs, and live vector indexes. It demands point reads and writes under strict ACID transactions, answering *"What are the exact facts of the system right now?"*
- **Unstructured immutable payloads (S3)**: multimodal audio and video, raw logs, backup archives, model weights, and columnar Parquet files. Instead of in-place mutation, it optimizes for massive throughput, durability, and rock-bottom cost, answering *"Where does bulk raw data live?"*
- **Human- and machine-readable semantic state (Markdown)**: architecture specs, domain knowledge, prompts, agent skill definitions, and contextual memory. Humans can grasp it at a glance and track its evolution in Git, while LLMs read and write it natively, answering *"What are the system's intent, rules, and context?"*

Structure, payload, and semantics map neatly onto the solid, liquid, and gas phases of digital information. Message queues, caches, and telemetry (such as the converging OpenTelemetry stack) have their own standards too, of course, but those are components you pull in only once architectural complexity crosses a threshold. These three are different: every serious system in the AI era starts with them.

[Open Data Standards: Postgres, OTel, and Iceberg](/db/open-data-standard/) (in Chinese)

## 2. First Standard, PG: Protocols Can Be Bolted On, Ecosystems Can't Be Faked

If you start a new project today, what is the default database? The [2026 Stack Overflow Developer Survey](https://survey.stackoverflow.co/2026/technology) gives a clear answer: **57.9% of respondents use PostgreSQL, while MySQL has slipped to 35.1%.** No vendor marketing campaign manufactured that lead; developers worldwide voted with their feet and made Postgres the default choice.

Hard cash is moving the same way. In May 2025, [Databricks paid roughly \$1 billion to acquire serverless Postgres vendor Neon](https://databricks.com/company/newsroom/press-releases/databricks-agrees-acquire-neon-help-developers-deliver-ai-systems); just a month later, [Snowflake bought Crunchy Data for around \$250 million](https://www.techcrunch.com/2025/06/02/snowflake-to-acquire-database-startup-crunchy-data/). Leading AI labs lean on it just as hard in production: [OpenAI serves core stateful workloads for 800 million ChatGPT users](https://openai.com/index/scaling-postgresql/) on a single-primary PostgreSQL deployment backed by nearly 50 read replicas.

Other corners of the data world have their own niche winners: SQLite owns embedded single-node databases, DuckDB owns embedded analytics, Iceberg and DuckLake are duking it out over open table formats, and OpenTelemetry is consolidating observability. Put all of those specialized niches together, though, and they still don't amount to a fraction of the general-purpose operational database market, because the primary database is the source of truth where all business state originates.

Hold domestic Chinese database vendors up to that yardstick over the past few years, and many of them got two consecutive bets wrong. **First, they bet on heavy distributed OLTP**, forcing ordinary workloads to pay the complexity tax of distributed transactions right as multi-core CPUs and NVMe SSDs sent single-machine performance soaring. **Second, they bet on MySQL compatibility**, misreading the global migration toward Postgres. Get one bet wrong and you can still pivot; miss twice in a row and your ceiling is welded shut.

Watch the industry's body language and the trend is unmistakable. This October, TiDB, long the flagship of the distributed MySQL camp, opened a [public preview of PostgreSQL compatibility on TiDB Cloud Starter](https://www.pingcap.com/blog/tidb-cloud-scaile-2026-product-announcements/). PlanetScale, built from day one on MySQL sharding with Vitess, [launched native managed Postgres](https://planetscale.com/blog/planetscale-for-postgres) last year. The founder of a Chinese database vendor told me candidly that coasting on inertia into MySQL protocol compatibility years ago led them straight into a ditch, and turning the ship around now is brutally hard.

[Are Distributed Databases a Solution in Search of a Problem?](/en/db/distributive-bullshit/)

Why did Postgres win? On the surface, the **PG wire protocol** became the lowest common denominator across client drivers, ORMs, and middleware. Deeper down, PostgreSQL's rich type system and **in-process extension architecture** swallowed territory that used to belong to dedicated specialty databases: JSON documents, geospatial (GIS), time-series metrics, full-text search, BM25 ranking, vector search, and graph computing. Whole standalone database categories backed by hundreds of millions in venture funding are often just one `CREATE EXTENSION` away in Postgres.

That points to an unforgiving litmus test: **to tell whether a database is genuinely "Postgres-compatible," don't just check whether it speaks the PG wire protocol; ask whether it can load native PG extensions.** You can stitch together a wire-protocol veneer after the fact, but decades of kernel semantics and extension ecosystem depth cannot be faked.

## 3. Second Standard, S3: Swallowing the File System from Below

Across the entire data world, the only standard that carries the same foundational weight as Postgres is object storage, or more accurately, the **S3 protocol**.

For decades, operating systems taught us to treat the local file system as the default storage abstraction. Today, S3 is quietly replacing it at the storage substrate. Ironically, "files" haven't vanished at the application interface: this April, AWS launched [S3 Files](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-s3-files), layering file-system semantics directly on top of object storage so legacy applications and AI agents can keep reading and writing files the way they always have. **Objects underneath, files on top**—that is how object storage is quietly hollowing out the file system from below.

[Fifty Years of Love and War: File Systems, Databases, and the Agent-Era Storage Endgame](/en/ai/db-fs/)

Look under the hood of the new data systems built over the past few years, and a striking share of them are **combinations of PG + S3**, keeping critical metadata and transactional catalogs in Postgres while dumping bulky hot and cold payloads straight into S3:

- **[Supabase Storage](https://supabase.com/docs/guides/storage/schema)**: actual file objects sit in S3, while permissions and metadata live entirely in Postgres.
- **[DuckLake](https://www.ducklake.select/manifesto)**: hands the transactional catalog straight to a SQL database while storing plain Parquet files on object storage underneath.
- **[Aurora PostgreSQL integration with S3 Tables](https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-s3-tables-preview/)** (announced in preview at AWS re:Invent this year): continuously syncs operational tables from Postgres into analytical Iceberg tables on S3.

My friend Jiang has [burned through tokens building five or six databases of his own](/en/ai/ai-machinegun-for-everyone/), and looking back, every single one came out of the same mold: PG + S3. Postgres holds core metadata; S3 holds the payload.

The detours of traditional big-data lakehouses offer the clearest cautionary tale. As the DuckLake manifesto notes, Iceberg and Delta Lake began from the premise of avoiding any database dependency, forcing them to pile metadata into nested manifest files on object storage, only to come full circle and bolt on an external catalog service anyway to handle concurrency. Once you embrace the cleaner split—**Postgres for a strongly consistent catalog, S3 for immutable Parquet files, and on-demand DuckDB for in-place compute** (even AWS Athena [just rolled out a DuckDB engine preview](https://builder.aws.com/content/3MxF6Q3oUMigIelb03zsXYkaIxB/aws-reinvent-2026-data-and-ai-keynote-what-was-announced))—you can lop off more than half of the lumbering legacy big-data stack overnight.

- [AWS Acquires DuckDB: The Duck Flies into the Amazon Rainforest](/en/db/aws-get-duckdb/)
- [Database Planet Collision: When PG Falls for DuckDB](/en/db/pg-kiss-duckdb/)
- [Whoever Integrates DuckDB Best Wins the OLAP World](/en/pg/pg-duckdb/)

That is why I staked out a blunt claim a few years ago: **PG + S3 is enough to carry a company from its very first line of code all the way to an IPO.**

In his classic essay *[Choose Boring Technology](https://mcfunley.com/choose-boring-technology)*, Dan McKinley proposed the idea of "innovation tokens": a company gets roughly three of them to spend on unproven tech. Burn those scarce tokens on immature specialty databases, brittle sync pipelines, and flashy storage middleware, and your bandwidth for core product work and practical AI drops to zero. The smart play is to let your data substrate converge on the most boring, battle-tested standards available, and put every saved skill point into Codex, Claude, and your own business innovation.

## 4. Third Standard, Markdown: The New Source Code of the AI Era

The first two standards settled machine data. With AI agents, the third standard came into view: **Markdown**.

Programmers have known `.md` files inside out for years, though coding agents are what recently brought Markdown into mainstream awareness.

In traditional software engineering, documentation was strictly a second-class citizen, parked in corporate wikis or Word documents where it started rotting the moment it was saved. In the agent era, the rules have inverted. Walk through frontline engineering workflows today: the [`AGENTS.md`](https://agents.md) and `CLAUDE.md` files that coding agents read on startup, the [`SKILL.md`](https://agentskills.io/) files that attach domain skills, design contracts in spec-driven development, and retrieval chunks in enterprise knowledge bases all end in `.md`. **Every interface where humans and AI exchange context is converging on local-first plain-text Markdown.**

- **[How Do You Sign Off on a Mountain of AI-Generated Slop?](/en/ai/sdd/)**
- **[Why a Doc Framework Became My Delivery Backbone](/en/ai/oink-intro2/)**

That convention is quickly gaining formal institutional backing too: `AGENTS.md` is now [hosted under the Linux Foundation's Agentic AI Foundation](https://apievangelist.com/2026/08/10/markdown-became-the-control-plane-for-ai/index.md), and Agent Skills became an official open standard in December 2025. The game theory behind it is straightforward. JSON suits rigid machine-to-machine field exchange, yet it is painful for humans to read. Word and PDF carry heavy proprietary layout baggage that is hostile to LLMs and impossible to `diff` or merge across branches like code. Markdown alone hits the equilibrium point across **intuitive human reading, high-density LLM reading and writing, and Git version control**.

Once AI agents become first-class citizens in software, Markdown stops being an after-the-fact manual trailing behind the codebase; it becomes the instructions, memory, and executable contract that drive agents directly. **Postgres stores structure, S3 stores payloads, and Markdown stores semantics**—fit those three pieces together, and the workspace of the AI era finally forms a closed loop.

## 5. Why Standards Beat Individual Products

Look back over the arc of cloud computing and infrastructure: the original lowest common denominator of modern infrastructure was **Linux VMs** plus **S3**. Today, **PostgreSQL** supplies the missing cornerstone for stateful data, joined by **Markdown** to wire up agents. Up at the application layer, regimes come and go every day: yesterday it was ERP, CRM, and SaaS; today it is Codex, Claude, and Workbuddy. No matter how wildly the upper layers churn, dig down to the bedrock and the same foundation holds firm: Linux, and the three standards growing on top of it.

That is why I keep coming back to one point: **real dominance belongs to standards, never to any single product.** How substitutability works under the hood, however, differs sharply between them:

- **S3 is a pure HTTP API contract, so the engine underneath can be swapped out wholesale.** Starting last year, MinIO steadily crippled its community edition before [archiving its open-source repository outright](https://itsfoss.com/news/minio-moves-away-from-open-source/) this year in a pivot to closed commercial software. Plenty of teams panicked, yet as long as your applications target the S3 protocol, the sky isn't falling: community forks can step right in, and newer engines like RustFS, which [shipped 1.0 GA this September](https://rustfs.com/blog/announcing-rustfs-1-0-0-ga/), can drop into the stack whenever you want. Storage binaries come and go; the S3 protocol stays.
- **PostgreSQL is different: its standard is anchored in its kernel code lineage and extension ABI.** Within that native Postgres lineage, more than a dozen derivative kernels have emerged for columnar analytics, time-series, multi-model workloads, and even wire compatibility with foreign databases, all sharing the same roots and ecosystem. Step outside that kernel lineage and bolt a PG wire protocol onto an unrelated engine, and the compatibility will always be skin-deep.

Someone will inevitably ask here: if we are talking about de facto infrastructure standards, why leave out Kubernetes (K8s)? Fair enough: K8s is the undisputed king of stateless container orchestration, and plenty of people now run Postgres on K8s too. For the vast majority of teams, though, that is using a sledgehammer to crack a nut.

Reason from first principles: what a team actually wants is rock-solid Postgres, on-demand S3, and plain Linux running directly on bare metal or clean VMs. Sliding a container orchestration platform more sprawling and complex than the database itself underneath a core database just to keep it running is a net loss on the engineering complexity ledger.

- [Database in K8S: Pros & Cons](/en/db/db-in-k8s/)
- [Is Running Postgres in Docker a Good Idea?](/en/db/pg-in-docker/)
- [Don't Run Docker Postgres for Production!](/en/db/no-docker-pg/)

## 6. Skin in the Game: Spot the Nails, Build the Hammers

At this point, plenty of readers will push back: *"Hold on—aren't you elevating PG, S3, Markdown, and Linux into the bedrock of the data world just because you happen to maintain Pigsty, Silo, and Oink and want to pitch your own projects?"* That gets cause and effect backward. I bet all of my engineering bandwidth and capital on forging these specific hammers only because I saw early on that these nails won't budge over the next decade of AI.

Every company gets roughly three innovation tokens. As a solo founder running a craft-driven one-person company (OPC), databases are my core business, so I put every token I have right here. For almost everyone else, foundational software is not your core business, so you shouldn't spend a single token on it.

Once you read the map of standards above, you can trace the single thread behind everything I have built over the years:

1. **At the PG layer ([Pigsty](https://pigsty.io))**: Supabase got one big thing right early on: recognizing that small apps need both database and file-system semantics, and stitching cloud Postgres and object storage together behind a thin API. Self-hosted, private-cloud, and local-first enterprise environments, meanwhile, need a sovereign foundation stripped of cloud lock-in and the Kubernetes complexity tax. That is why Pigsty has never stopped at a single upstream kernel: it packages 12 derivative kernels from the same Postgres lineage alongside 632 extensions, delivered out of the box with high availability, point-in-time backup and recovery, connection pooling, and monitoring.

   [![PIGSTY: Highly available Postgres out of the box](pigsty-en.webp)](https://pigsty.io/)

   [![PGEXT.CLOUD: Find Postgres extensions and packages](pgext-cloud-en.webp)](https://pgext.cloud/)

   [![PG EXPORTER: See inside Postgres](pg-exporter-en.webp)](https://exp.pgsty.com/)

2. **At the S3 layer ([Silo](https://github.com/pgsty/silo) and the S3 cluster abstraction)**: Because any serious self-hosted enterprise stack needs HA object storage built in, Pigsty integrated MinIO deeply from early on. As upstream steadily tightened the screws and ultimately rug-pulled the open-source MinIO community, I stepped in to fork and actively maintain **Silo**, its most active open-source successor. At the same time, **Pigsty v5** will formally integrate **RustFS** and rename the module from MinIO to **S3**, backing up "standards over implementations" in code.

   - [Silo: A Maintained, MinIO-Compatible Object Store](/en/db/long-live-silo/)
   - [MinIO Is Dead, Long Live MinIO](/en/db/minio-resurrect/)

   [![PGSTY Silo: Open-source object storage forked from MinIO](silo-en.webp)](https://silo.pgsty.com/)

3. **At the Markdown layer ([Oink](https://oink.pgsty.com/))**: Now that Markdown is the shared source code for humans and AI agents alike, I ditched the bloated Node/npm frontend dependency chain and built **Oink**, a fast, local-first Markdown knowledge and documentation framework where the technical docs engineers maintain and the local context fed to agents share the same native structure.

   - [Oink: Build Modern Websites with Markdown](/en/ai/oink-intro/)
   - [OINK: After Six Years of Wrestling with Documentation Frameworks, Codex Finally Got Me Over the Line](/en/db/oink-release/)

   [![PGSTY Oink: Create anything with Markdown](oink-en.webp)](https://oink.pgsty.com/)

4. **At the Linux substrate layer**: I deliberately steer clear of Kubernetes and keep every stateful service planted squarely on native Linux.

Talking about trends is cheap; hammering code line by line into the substrate is how an engineer states a conviction. Forging **the Linux substrate together with PostgreSQL, S3, and Markdown** into an out-of-the-box, self-sovereign data foundation is what PGSTY, as a one-person company, is building.

Compute will get cheaper, models will keep turning over, and the froth of buzzwords will eventually clear; protocols and standards are what endure longest. On clean Linux, use Postgres to keep order, S3 to hold everything at scale, and Markdown to carry meaning—that is the endgame I see through the noise of the AI era, and where I have already put all my chips on the table.
