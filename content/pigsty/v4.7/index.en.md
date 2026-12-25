---
title: "Pigsty v4.7: PostgreSQL 19 at Full Strength"
linkTitle: "Pigsty v4.7 Released"
date: 2026-12-16
authors: [vonng]
summary: >
  Pigsty v4.7 closes out the 4.x series with PostgreSQL 19 in the stable repo, 563 of 637 packaged extensions ready, and seven compatible kernels updated alongside the new multi-protocol TDE kernel Mimus 19. VAULT, KAFKA, MYSQL, and JUICE reach RC; hybrid post-quantum TLS and ECDSA P-384 become defaults; Silo lands 250+ deep fixes; and PIG 1.14 unifies delivery around pig sty setup and pig sty deploy.
series: [Pigsty]
tags: [Pigsty, PostgreSQL, Security, Object Storage]
---

> [**GitHub Release**](https://github.com/pgsty/pigsty/releases/tag/v4.7.0) | [**Release Notes**](https://pigsty.io/docs/about/release/#v470) | [**Extension Catalog**](https://pgext.cloud) | [**Doc Archive**](https://doc.pigsty.io/)

**Pigsty v4.7** was released on December 16, 2026.

Short version first: **PostgreSQL 19 is production-ready (PG 19 READY).**

It has been **33 days** since v4.6 shipped on November 13, and the pace rarely let up: [PostgreSQL 19 landed](/pg/pg19-released/) on November 19, early December brought the [NSA post-quantum cryptography alert](/en/db/rsa-ecc/), and right as I was getting ready to tag the release last weekend, [GPT Astra 6.3 dropped](/en/ai/astra-63-shock/). That pulled me back into the weeds for another deep bug-hunting pass, pushing both the Mimus multi-protocol kernel and Silo object storage onto much firmer ground.

Here is the engineering tally for those 33 days: **198 commits** merged into the main Pigsty repo (177 non-merge commits touching 569 files, +43,222 / -46,793 lines, peaking at 28 commits on December 13), alongside **40 releases across 7 companion projects**.

As usual, here is the checklist of what ships in v4.7:

- **PG 19 Ready**: PG 19 enters the stable repository. **563 of 637** packaged extensions already support PG 19 (88% coverage), and **7** compatible kernels have caught up alongside it.
- **Mimus 19 and four RC modules**: **Mimus 19.0.2**, a multi-protocol transparent-encryption kernel, joins the lineup, while **VAULT, KAFKA, MYSQL, and JUICE** graduate to **RC**.
- **Hardened security baseline**: Modern systems running PG 18+ enable hybrid post-quantum key exchange (**`X25519MLKEM768`**) by default. New SSH keys and ACME certificates standardize on **ECDSA P-384**, node-admin SSH mesh trust is off by default, and offline bundles switch to **SHA-256** verification.
- **Deep Silo overhaul and ecosystem refresh**: Silo shipped 6 releases in 33 days across 534 commits, fixing **250+ deep edge-case bugs**. The 7 companion tools put out **40 releases**, and [**doc.pigsty.io**](https://doc.pigsty.io/) launched with 30 archived bilingual manuals.
- **Redesigned CLI delivery**: PIG 1.14 introduces **`pig sty setup`** and **`pig sty deploy`**, pairing a four-column live TUI with automatic protocol-level verification, plus 59 new modular cluster-ops commands.
- **Base-layer polish**: **`lego`** replaces Certbot for public certificates, PGSQL (512 items) and INFRA (102 items) packages get a full refresh, PITR closes its verification loop, all 68 Grafana 13.4 dashboards are updated, and 14 primary hosts pass full cross-platform validation.

Let's walk through each piece in order.

## 1. PostgreSQL 19 Ready: Extensions and Kernels in Lockstep {#pg19-ready}

A major PostgreSQL release becomes usable in production only when its extension ecosystem catches up. Every major cycle refactors internal server APIs and headers, breaking extensions that compiled cleanly on PG 18. For operators, the outcome is blunt: you can install the new engine, look for the packages you depend on, come up empty, and shelve the upgrade.

### 563 of 637 Extensions Ready on PG 19 {#pg19-extensions}

There is no trick to fixing extension compatibility. It is pure grunt work: **build them one by one, patch the breakages, and send the fixes upstream.** Over those 33 days, we submitted **over 100 PRs** to upstream extension repos and closed the last 26 missing PG 19 package targets in PIG 1.12.1, including `jsquery`, `pg_failover_slots`, PL/Lua, and PL/Profiler on EL 9/10, plus `pg_variables` on Debian and Ubuntu.

![Initial Pigsty v4.7 build pass for 637 extensions against PostgreSQL 19, showing 404 passing builds and 159 compilation failures requiring individual patches and upstream PRs](pg19-ext-wip.webp)
{caption="Extensions that built cleanly on PG 18 turned into a sea of red crosses on PG 19: nothing to do but patch them one by one and push fixes upstream"}

By the v4.7.0 tag, Pigsty's directly installable packaged extensions grew from 625 to **637**, with **563** already shipping for PG 19 (**88%** coverage). Across [**pgext.cloud**](https://pgext.cloud), the catalog expanded from 2,737 to **2,956** entries (+219). Setting aside 73 built-in contrib modules, 466 standalone package families span 8 major Linux releases × 2 architectures (**16 platforms**) × 5 PostgreSQL major versions (PG 15–19), yielding **33,965** usable builds after excluding non-applicable targets.

![Live build matrix on pgext.cloud covering 80 Linux-by-PostgreSQL targets (EL 8 through Ubuntu 24.04 on x86_64 and aarch64 across PG 15 to 19), filled with PGDG blue and Pigsty green squares and 0 missing builds](pgext-matrix.webp)
{caption="After the patching marathon: the pgext.cloud build matrix across PG 15–19 and 16 Linux targets is solid green and blue (Missing: 0)"}

Over the past month, **12 new extensions** entered the catalog and **120 existing ones** received updates:

- **12 new extensions**:
  - **Query-plan guardrails**: PG 19's two new contrib modules, `pg_plan_advice` (describe, reproduce, and constrain query plans) and `pg_stash_advice` (stash and auto-apply advice by Query ID), paired with third-party `pg_plan_guard` (record baselines for critical queries and alert on plan drift). Major upgrades finally have a proper toolkit for catching old SQL that silently flips execution plans.
  - **Operations and queuing**: `pg_promise_guard` (scans system catalogs for unvalidated constraints, invalid indexes, disabled triggers, and other objects only pretending to work), `pg_lock_tree` (visualizes lock-wait trees), `aiven_extras` (safely exposes selected restricted operations to non-superusers), and `pgq_node` (manages cascaded PgQ queue nodes).
  - **Search and analytics**: `bm25_native` (native BM25/BM25F indexing), `pg_pinecone` 0.15.0 (Pinecone-compatible vector API requiring `vector`), and `pg_lake_spatial` (spatial formats and functions for `pg_lake`).
  - **Validation types**: `iban` (International Bank Account Number validation) and `postcode` (postal-code validation and prefix queries).
- **Major milestones across existing extensions**:
  - **Vector and search**: `pgvector` hits **`1.0.0`**; `VectorChord` moves to **`1.5.0`** (with `vchord_bm25` and `pg_tokenizer` at `1.3.0`); ParadeDB `pg_search` reaches **`0.28.0`**; `DocumentDB` upgrades to **`1.2`**.
  - **Distributed and time-series**: `Citus` reaches **`15.0`** (PG 17–19); `TimescaleDB` moves to **`2.32.3`** with PG 19 packages ready (upstream still marks PG 19 support as experimental).
  - **Lakehouse and security**: `pg_lake 3.7.5`, `pg_duckdb 1.2.3` (embedding DuckDB 2.0.1), `pg_mooncake 0.3.5`, and `pg_ducklake 1.1.0` (with PG 19 support); transparent encryption `pg_tde` moves to **`2.3.0`**, and multi-master replication `Spock` reaches **`5.0.15`**.

The native PostgreSQL matrix is now **PG 15–19** (`15.20`, `16.16`, `17.12`, `18.7`, `19.0`): EL 9/10, Debian 12/13, and Ubuntu 22.04/24.04/26.04 cover all five versions on both architectures, EL 8 caps at PG 18, and the EOL native PG 14 repo is retired. To stay conservative, fresh installs still default to **PG 18.7**. If you want PG 19 right away, pick the `pg19` template or pass `--pg 19` to pull the kernel, PostGIS, pgvector, and `pg_repack` from the stable `pgsql` repository.

### Seven Compatible Kernels Catch Up to PG 19 {#pg19-kernels}

With extensions cleared, the compatible kernel forks followed suit. Pigsty now supports **13** alternative kernels and database stacks (10 kernel forks plus Supabase, Citus, and DocumentDB), and **7** of them now support PG 19:

| Kernel / Stack | v4.7 Version | Role | PG 19 Status & Notes |
|:---|:---|:---|:---|
| **Mimus** | **19.0.2** | Multi-protocol + TDE + multi-master | New addition based on PG 19.0; details below |
| **IvorySQL** | **6.0** | Oracle compatibility | Based on PG 19.0, uses native `REPACK`, and even ships PG 19 packages for EL 8 |
| **OpenHalo** | **19.0** | MySQL compatibility | Jumps straight from PG 14 to PG 19; clients connect directly on port 3306 ([overview](/en/pg/openhalo-mysql/)) |
| **Percona** | **19.0.1** | Transparent Data Encryption (TDE) | Pairs with `pg_tde 2.3.0`; the PG 18 track pairs 18.7.1 with `pg_tde 2.2.2` |
| **pgEdge** | **PG 19** | Spock multi-master replication | Adds `pgedge-19`; PG 15–19 ship with Spock 5.0.15 and LLVM JIT enabled |
| **Citus** | **15.0** | Distributed sharding | PG 17–19 run 15.0.0; `demo/kernel` moves to PG 19 |
| **DocumentDB** | **1.2** | MongoDB compatibility | Covers PG 16–19 (EL 8 caps at PG 18) |
| Babelfish | 7.0 (alpha preview) | SQL Server compatibility | Production templates stay on PG 18 (6.2.0); PG 19 ships 7.0.0-alpha1 preview packages |
| PolarDB | 17.12.1.0 | Shared-storage compatibility | Based on PG 17.12; new clusters use 16 MiB WAL segments with backup WAL switching enabled |
{.wide .expand caption="PG 19 support matrix across Pigsty v4.7 compatible kernels and stacks"}

These are not paper builds. On December 11, we spun up live instances on Rocky Linux 10.3 and Debian 13.8 across x86_64 and ARM64 and ran `SELECT version();` against every single one: 25 kernel packages across all 10 forks, alongside native PG 15–19.

## 2. Mimus 19 Arrives, and Four Modules Reach RC {#mimus-and-rc}

Look at that kernel table and a familiar headache jumps out: every compatibility fork used to speak only one protocol. IvorySQL covers Oracle, OpenHalo covers MySQL, Babelfish covers SQL Server, and DocumentDB covers MongoDB. Real companies are rarely that tidy. Legacy ERP runs on MySQL, finance reporting talks to SQL Server, and documents and logs sit on MongoDB, forcing teams to run separate clusters and stitch them together with brittle ETL and CDC pipelines.

### Mimus 19: Encrypted at the Base, Multi-Protocol on Top, Multi-Master Across {#mimus-19}

That is the gap our thirteenth kernel stack, [**Mimus 19.0.2**](https://mimus.pgsty.com/docs/), is built to close (it made an early appearance a few days ago in [*GPT Astra 6.3: The Big One Really Is Here*](/en/ai/astra-63-shock/)). Built on PostgreSQL 19.0, Mimus installs under `/usr/mimus-19` and turns on with a single inventory line: `pg_mode: mimus`. The core patch is minimal: the kernel adds one unified hook for session-oriented wire protocols while keeping parsers, functions, and data types in extensions, stacking three capabilities from the ground up:

![Architecture diagram of PGSTY Mimus 19.x: unified PostgreSQL 19.x core (MVCC, WAL, system catalogs) at the center, with MySQL (3306), MSSQL (1433), and MongoDB (27017) wire protocols above, planned Redis/etcd and S3 service gateways on the sides, and PG TDE, pgEdge multi-master logical replication, and the PostGIS/pgvector extension ecosystem underneath](mimus-arch.webp)
{caption="Mimus 19.x architecture: one PostgreSQL 19.0 storage core supporting multiple wire protocols above and TDE plus Spock multi-master underneath"}

1. **TDE as the storage foundation**: Ships with `pg_tde 2.3.0` to encrypt 8 KiB data pages and WAL, delegating master key custody to **OpenBao (the VAULT module)**. Pigsty closes the operational loop for both Mimus and Percona TDE: pgBackRest automatically sets `checksum-page=n` to avoid false positives; Patroni builds replicas via `/pg/bin/pg-tde-basebackup`, choosing `fetch` or `stream` automatically based on WAL key history; and enabling `pgbackrest_tde_wal` safely decrypts and re-encrypts WAL during archiving and recovery.
2. **Multiple wire protocols on the same data**: One PG 19 instance serves **MySQL** (`pg_mysql 1.0`, `:3306`), **SQL Server** (`Babelfish 7.0`, T-SQL / TDS), and **MongoDB** (`DocumentDB 1.2`) side by side. Service-oriented protocols such as Redis, etcd, and S3 are planned for standalone gateways.
3. **Spock multi-master and 17 companion extensions**: Adding `mimus-extra` installs 17 extension packages rebuilt against the Mimus 19.0.2 SDK in one shot, including **Spock 5.0.15** bidirectional multi-master replication (writable across multiple nodes), pgvector 1.0.0, VectorChord 1.5.0, PostGIS 3.7.0, pgaudit 19.0, and anon 3.4.0.

Four lines in your inventory enable Mimus:

```yaml {title="pigsty.yml"}
pg_mode: mimus
pg_packages: [ mimus, pgsql-common ]   # kernel, contrib, and common tools
pg_extensions: [ mimus-extra ]         # 17 companion extension packages
pg_libs: 'pg_tde, pg_mysql, pg_stat_statements, auto_explain'
```

The single-node `fork/mimus` template demonstrates the cleanest test case. With both `pg_tde` and `pg_mysql` enabled in the `mimus` database, a stock `mysql` client connects on port 3306, creates an encrypted table, and inserts a row; `psql` connects on port 5432, reads the exact same row back immediately, and confirms the table is encrypted at rest. Zero ETL, zero replication lag:

![Live Mimus 19.0.2 cross-protocol and TDE example: on the left, a MySQL client connects on TCP port 3306 via pg_mysql 1.0 to create the notes table in database app and insert a row; on the right, psql connects on TCP port 5432 to read app.notes directly and verify via pg_tde_is_encrypted that 8 KiB data pages, indexes, TOAST, and WAL are encrypted with an OpenBao 2.7.3 master key](mimus-mysql-tde.en.webp)
{caption="Live demo (fork/mimus): write over port 3306 with a MySQL client, read the same tde_heap encrypted table back immediately over port 5432 with psql"}

In one sentence: **one PostgreSQL 19 engine with transparent encryption underneath, MySQL, SQL Server, and MongoDB wire protocols on top, and multi-master writes across nodes.** Edge-case combinations, such as sharing PostGIS or vector indexes across protocols, are still being tested case by case; the latest status is tracked in the [**Mimus docs**](https://mimus.pgsty.com/docs/).

### Four Modules Reach RC: VAULT, KAFKA, MYSQL, and JUICE {#rc-modules}

Layer one of Mimus already raised an obvious question: who holds the master keys for transparent encryption? **VAULT.**

Starting in [v4.5](/en/pigsty/v4.5/), Pigsty pulled the four infrastructure systems most often deployed alongside PostgreSQL into the same declarative inventory and observability stack. After months of live testing and hardening, **VAULT, KAFKA, MYSQL, and JUICE** all move to **RC (Release Candidate)** in v4.7:

![Production topologies of the four Pigsty v4.7 RC modules: VAULT (three-member OpenBao 2.7.3 Raft KMS behind local HAProxy on 127.0.0.1:18200), KAFKA (three-node dynamic KRaft 4.4 with single-node quorum and minISR gate), MYSQL (MySQL 8.4 LTS single-primary InnoDB Cluster behind MySQL Router on ports 6446 and 6447), and JUICE (shared POSIX filesystem backed by PostgreSQL metadata and Silo/S3/PG chunk storage)](rc-modules-topo.en.webp)
{caption="Production topologies and safety guardrails for the four RC modules: shared inventory, internal CA, monitoring, and dashboards"}

| Module | Status | Engine & Topology | Key v4.7 Changes |
|:---|:---:|:---|:---|
| **VAULT** | **RC** | OpenBao 2.7.3, 3-member Raft | Listens directly on `0.0.0.0:8200`; four-node `demo/vault` routes via local HAProxy; tmpfs token never hits logs; per-key removal checks |
| **KAFKA** | **RC** | Kafka 4.4, dynamic KRaft | Unified single-node quorum and effective `minISR` gate; cluster-wide rolling restarts; credential rotation avoids `KAFKA-20774` |
| **MYSQL** | **RC** | MySQL 8.4 LTS, single-primary InnoDB Cluster | Router `6446` RW / `6447` RO; automatic primary election and rejoin on recovery; 16 streamlined params; `proxy_env`-aware native installs |
| **JUICE** | **RC** | JuiceFS shared POSIX filesystem | PG metadata + PG/S3/Silo chunk storage; restores EL 9 / Debian 12 / Ansible 2.9+ support; per-instance mount scoping |
{.wide .expand caption="Engines, topologies, and key v4.7 changes for the four RC modules"}

Beyond the summary table, each module cleared a set of stubborn operational problems:

- **VAULT**: Adds the four-node `demo/vault` template, where every host reaches the Raft cluster through a local HAProxy at `127.0.0.1:18200` and fails over automatically if the leader drops (VIP is now optional, backed by a `VaultVipDown` alert). Admin tokens live briefly in tmpfs at `/run/.pigsty-bao-token` and never leak even under `-vvv`. Removal via `bin/vault-rm` forces you to re-enter the cluster name, verifies every node's `unseal.key`, lists downstream dependents, and pulls one last Raft snapshot before tearing anything down.
- **KAFKA**: Scale-out, member admission, and rolling restarts all pass through a single-node safety gate. If a topic has `RF == minISR` (meaning taking down any single node would stall writes), the playbook exits cleanly with code 3. A full cluster rolling restart now takes just `kafka_restart=true`. Draining a retired slot rotates credentials instead of deleting them, sidestepping an upstream bug (`KAFKA-20774`) where deleting SCRAM credentials can wipe the entire set.
- **MYSQL**: Memory settings auto-tune to host capacity and whether PostgreSQL shares the machine, backed by daily XtraBackup full backups and five dashboards. v4.7 also wires `proxy_env` into native RPM/DEB installation so private networks behind an HTTP proxy install cleanly.
- **JUICE**: Built for apps like Immich that expect a local directory but need shared POSIX storage underneath. v4.7 drops an overly strict Ansible version check, fixes whitespace and literal `$VARS` mangling in format options, and keeps config files intact if an unmount fails so you can retry cleanly.

With VAULT locking master keys into a high-availability store, encryption at rest finally holds together. Security never stops at one layer, though: encrypting disk pages buys little if traffic on the wire and the control plane still run on decades-old cryptographic defaults.

## 3. Security Hardening: Post-Quantum TLS and End-to-End Elliptic Curves {#security-hardening}

Two weeks ago, the NSA and the White House issued an urgent joint call to accelerate post-quantum cryptography (PQC) migration. I wrote [*Is Cryptography Collapsing?*](/en/db/rsa-ecc/) in response, tested 352 combinations of OS, architecture, and kernel packages, and closed with a four-item upgrade checklist. v4.7 turns the most urgent items on that list into code defaults.

![Diagram of Pigsty v4.7 security hardening: top shows pg_ssl_groups: auto on OpenSSL 3.5+ hosts negotiating hybrid X25519MLKEM768 with modern clients and falling back to X25519 for OpenSSL 3.0 clients; bottom compares v4.6 versus v4.7 defaults across SSH keys (RSA to ECDSA P-384), admin SSH trust (full mesh to one-way), public ACME (Certbot to lego v5+ ec384), and offline bundle verification (MD5 to SHA-256)](pqc-tls-hardening.en.webp)
{caption="v4.7 security hardening: hybrid post-quantum TLS via pg_ssl_groups: auto (top) and tightened control-plane and supply-chain defaults (bottom)"}

### Hybrid Post-Quantum Key Exchange: `pg_ssl_groups: auto` {#pqc-tls}

The immediate post-quantum risk is **Harvest Now, Decrypt Later**: an adversary records your database TLS traffic leaving the datacenter today, waits until classical elliptic-curve crypto breaks, and decrypts medical records, ID numbers, and transaction records that still need to stay secret a decade from now.

PostgreSQL 18 added `ssl_groups` to control TLS key-exchange groups. v4.7 exposes **`pg_ssl_groups`**, defaulting to `auto`:

```yaml {title="pigsty.yml"}
pg_ssl_groups: auto   # auto / pqtls / nist / default, or a custom OpenSSL group list
```

On modern hosts shipping **OpenSSL 3.5+** (**EL 9.7+, EL 10.1+, Debian 13+, Ubuntu 26.04+**), native PG 18+ and Citus automatically enable hybrid post-quantum key exchange with **`X25519MLKEM768`**:

```text
?X25519MLKEM768/?X25519:prime256v1:secp384r1
```

Classical X25519 and post-quantum ML-KEM-768 both contribute to the session key, so the handshake holds as long as either primitive remains unbroken. Older clients fall back cleanly to X25519 with zero breakage. Clusters mixing OpenSSL 3.0 and 3.5 hosts can set `nist` for interoperability, or `default` to restore PostgreSQL's upstream built-in setting.

This release also removes a perennial production TLS annoyance: **`pg_sans`** lets you add extra hostnames and IPv4/IPv6 SANs to member certificates, and dedicated HAProxy hosts and VIPs are signed into the cert automatically. Applications connecting through a load-balancer hostname can finally enforce `sslmode=verify-full` without workarounds.

### Elliptic Curves Across the Control Plane, Minus Lateral Movement {#ecc-and-ssh}

- **ECDSA P-384 for new SSH keys and public certs**: Newly generated SSH keys for the admin node `bootstrap`, node admin accounts, and the PostgreSQL OS user now use **ECDSA P-384** (`~/.ssh/id_ecdsa`), and public ACME certs standardize on **`ec384`** as well. Existing RSA keys on current hosts remain untouched so passwordless access does not break, and the Redis OS user no longer generates an unused keypair.
- **Node-admin SSH mesh trust off by default**: Previously, the passwordless-`sudo` `dba` account trusted itself across the whole fleet for convenience, which meant compromising any edge host granted SSH access everywhere else. v4.7 flips **`node_admin_ssh_exchange`** to **`false`** by default. One-way management from the admin node works unchanged, and anyone who explicitly needs full-mesh trust can still set it back to `true`.
- **Faster DBSU trust setup and tighter peripheral defaults**: `pg_dbsu_ssh_exchange` stays on by default but now batch-writes `authorized_keys` locally, cutting deploy time on large clusters. Offline bundles drop MD5 in favor of **SHA-256**, and **`grafana_anon_enabled`** lets you turn off anonymous Grafana access (off by default in the `ha/safe` security template).

## 4. Silo's Deep Overhaul and 40 Companion Releases {#silo-and-ecosystem}

With the database engines and security defaults covered, let's turn to object storage and the surrounding toolchain.

### Silo: 6 Releases in 33 Days, 250+ Deep Fixes {#silo-overhaul}

Since we took over maintaining [**Silo**](/en/db/minio-silo-1year/) (our open-source MinIO fork) last year, it has become the default backing store for Pigsty backups. Over these 33 days (`RELEASE.2026-11-12` → **`RELEASE.2026-12-16`**), Silo went through a serious overhaul: **6 releases** (one on Dec 7, four back-to-back on Dec 15, and one on Dec 16), **534 commits**, and 591 files changed (+66,461 / -16,852 lines), resolving **250+ bugs**. Embedded Console moves to **2.8.5**, the Helm Chart reaches **7.3.5**, and both `mcli` and `kes` bump to `20261216`.

Most of these fixes target low-probability failure modes you never hit in happy-path tests, right up until they silently corrupt data in production. Six areas show the scope:

| Area | What Changed |
|:---|:---|
| **Write consistency** | When a write coincides with partial disk loss, old and new shards for the same object can end up split across drives. Silo now reconciles per-drive manifests with a fixed-length digest before commit, and verifies every drive before rolling back minority writes or healing split overwrites so stale shards can never clobber newer data. |
| **Listing and visibility** | Eliminates the long-standing prefix-shadowing bug: when a bucket contains both an object `reports` and a child key `reports/2025.csv`, child objects now appear properly in listings, usage accounting, and lifecycle scans; directory markers are counted once; pagination cursors and byte ordering are aligned. |
| **Read correctness (the 503 rule)** | If staggered disk outages leave online drives disagreeing on the latest version, Silo now returns **`503`**—**fail closed rather than serve a stale version**. Immutable version-ID verification is also enforced on historical reads. |
| **Versioning and replication** | Under multi-target replication, background deletion of a source version waits until **every registered target** confirms delivery. Bidirectional active-active mirroring uses signatures to stop event ping-pong loops, and cross-site bucket deletion checks replication group and creation timestamp so a recreated bucket with the same name is not wiped by mistake. |
| **Readiness and decommissioning** | Nodes report ready only after storage, bucket metadata, and IAM finish initializing and both write quorum and distributed-lock quorum are established. Pool decommissioning persists checkpoints before deleting source shards so an interrupted drain resumes safely. |
| **Keys and access control** | KES adds full support for Vault / OpenBao Transit v2 keys and hardens reconnect logic across back-to-back restarts. SSE-KMS, IAM, and Object Lock checks are tightened; TLS certificates reload live; and unsigned request bodies are rate-limited per node with `429`. |
{.wide .expand caption="Six core focus areas of the Silo 20261216 overhaul"}

If you are wondering how we cleared 250+ deep bugs in a few days, the run log tells the story directly. We ran six concurrent Astra 6.3 Max workers to verify and patch each report one by one, gating every merge on cross-review by Gemini xhigh or Claude Opus 5.5 xhigh. In just under nine hours, the run resolved 255 of 257 security reports (232 fixes merged, 23 already fixed) and passed all 57 test packages in one sweep:

![Codex session log showing parallel verification and patching of Silo security reports: 6 concurrent workers executing 296 Astra 6.3 Max runs over 8h 58m 26s, cross-reviewed by Gemini xhigh (156 reviews) and Claude Opus 5.5 xhigh (84 reviews), resolving 255 of 257 reports and passing all 57 Go test packages](silo-codex-fixes.webp)
{caption="The Silo triage run: six concurrent Astra 6.3 Max workers + Gemini / Opus cross-review cleared 255 of 257 security reports in 8h 58m"}

Upgrading an existing production Silo cluster to `20261216` has a few mandatory prerequisites (pause `mcli mirror`, perform a stop-all/start-all cutover, and audit lifecycle rules for shadowed prefixes). See **Upgrade Note #6** below and the [**Silo 20261216 upgrade checklist**](https://silo.pgsty.com/release/silo/20261216/#upgrade).

### Seven Companion Tools, 40 Releases in One Month {#companion-releases}

Behind Pigsty sits a whole toolchain we maintain in-house. Between v4.6 and v4.7, those 7 companion projects shipped **40 releases** in 33 days:

![Release timeline across Pigsty's 7 companion components from November 13 to December 16: PIG (6 releases), PGEXT (10), SILO (6), SOW (4), OINK (5), BARN (5), and PG EXPORTER (4), totaling 40 releases in 33 days](ecosystem-releases.webp)
{caption="33 days, 7 companion components, 40 releases"}

| Component | Role | Releases | Version Range | Highlights |
|:---|:---|:---:|:---|:---|
| [**PIG**](https://pig.pgsty.com/) | Package manager & CLI | 6 | `1.12.0 → 1.14.1` | Stable PG 19 support, publisher-signed repos, Mimus 19, `pig sty setup/deploy`, 59 module commands |
| [**PGEXT**](https://pgext.cloud) | Extension catalog & matrix | 10 | `1.7.2 → 1.11.2` | 2,956 cataloged, 637 packaged, 563 on PG 19, 33,965 usable builds |
| [**SILO**](https://silo.pgsty.com/) | S3 object storage | 6 | `12-07 → 12-16` | 534 commits, 250+ fixes, Console 2.8.5, Helm Chart 7.3.5 |
| [**SOW**](https://sow.pgsty.com) | RPM/DEB repo manager | 4 | `0.8.0 → 0.10.0` | Single-repo `--trim` / `--protect` pruning; 14 offline bundles slimmed to 1.48–1.72 GiB ([overview](/en/db/sow/)) |
| [**OINK**](https://oink.pgsty.com) | Static docs theme | 5 | `1.6.0 → 1.9.1` | Native multi-version manual support powering the new `doc.pigsty.io` ([overview](/en/ai/md-vs-html-oink/)) |
| [**BARN**](https://barn.pgsty.com) | Native VM sandbox | 5 | `1.3.0 → 1.7.0` | Cross-directory `barn ps`, snapshot restore, workhorse for multi-platform QA ([overview](/en/db/barn-intro/)) |
| [**PG EXPORTER**](https://exp.pgsty.com/) | Metrics collector | 4 | `1.7.0 → 1.8.0` | Shared query execution eliminates 503 gaps under dual-INFRA concurrent scrapes; stopped replicas report `pg_lag=NaN` for `PostgresReceiverDown` |
{.wide .expand caption="40 releases across Pigsty's 7 companion projects in 33 days"}

OINK 1.9.1 also powers our new versioned documentation archive at [**doc.pigsty.io**](https://doc.pigsty.io/). Plenty of production clusters run steadily for years on v2.7 or v3.3, and consulting the latest manual to tune an older cluster is an easy way to break things. We archived all **30 release manuals from v1.0 through v4.7** (**13,376 bilingual pages** in total, with v4.7 alone accounting for 850 pages). Help links inside the v4.7 admin portal and Grafana now point directly to the manual matching the cluster's installed version.

![Homepage of doc.pigsty.io listing all 30 archived Pigsty manuals across v4 (v4.0–v4.7), v3 (v3.0–v3.7), v2 (v2.0–v2.7), and v1 (v1.0–v1.5)](doc-archive.webp)
{caption="doc.pigsty.io: all 30 bilingual manuals from v1.0 to v4.7 permanently archived so older clusters always have matching docs"}

## 5. Redesigned CLI Delivery: `pig sty setup` and `pig sty deploy` {#cli-redesign}

Longtime users had two recurring complaints about installing Pigsty: too much setup ceremony up front, and a black-box deploy once it started. First you ran `curl | bash` to fetch the source tree, then `./bootstrap`, `./configure -c ... -g`, and `./deploy.yml`. Once it kicked off, you stared at scrolling Ansible logs with no idea whether package downloads were moving or stuck, then checked every service by hand afterward. Even the older `pig sty init`, `boot`, and `conf` subcommands had a sharp paper cut: `-p` meant path in one command, offline package in the second, and SSH port in the third.

[**PIG v1.14.0**](https://pig.pgsty.com/release/pig-1.14.0/) and [**v1.14.1**](https://pig.pgsty.com/release/pig-1.14.1/), shipping alongside v4.7, untangle all of that. Built around **`pig sty setup`** and **`pig sty deploy`**, delivery becomes one previewable, observable, self-verifying pipeline:

```bash {title="PIG 1.14 delivery workflow"}
pig sty template                             # browse and compare templates (hosts, IP slots, PG version)
pig sty setup [CONF [IP...]]                 # project, admin node, inventory, and local checks in one command
pig inv desc                                 # inspect per-host instances, ports, and module layout
pig sty check                                # re-check local preconditions after editing inventory (add -p network,ssh)
pig sty deploy --plan                        # dry-run preview of playbooks and target host scope
pig sty deploy                               # 4-column live TUI deploy + automatic health verification
pig sty status                               # standalone health check against cluster services anytime later
```

### `pig sty setup`: All Pre-Deploy Prep in One Command {#pig-sty-setup}

`pig sty setup [CONF [IP...]]` fuses the old `init`, `boot`, `conf`, and local static checks into a single step:

```bash {title="pig sty setup examples"}
pig sty setup rich --pg 19 -m                # rich template + PG 19 + China mirrors
pig sty setup trio 10.0.0.10 10.0.0.11 10.0.0.12
pig sty setup ha/trio 10.0.0.10,10.0.0.11,10.0.0.12 --plan   # read-only preview
```

Under the hood, it absorbs the fragile edge cases that used to trip people up:

- **Atomic extraction and overwrite protection**: Fresh directories unpack atomically into a temp directory on the same filesystem. Reusing an existing project strictly preserves your `pigsty.yml`, `ansible.cfg`, and PKI certificates so a mistyped flag cannot wipe production secrets.
- **Admin-node bootstrap with rollback**: Automatically fixes Debian's missing `en_US.UTF-8` locale bug that crashes Ansible, installs Ansible and signed package repos as needed (rolling back repo definitions on failure), and generates an **ECDSA P-384** SSH keypair.
- **Strict inventory validation and a deliberate stop point**: Binds up to 10 IPv4 addresses into sequential slots, generates strong random passwords written with `0600` permissions, and blocks until both static checks and `ansible-inventory` parsing pass. **`setup` deliberately stops once local checks go green**, keeping "prepare the control node" separate from "mutate production hosts." Pass `-o json` or `-o yaml` for structured `local_ready` and `next_actions` output, giving humans, scripts, and agents the exact same contract.

### `pig sty deploy`: No More Blind Log Scrolling, Auto-Verified at the End {#pig-sty-deploy}

Once `pig sty deploy --plan` confirms the playbook and host scope, run `pig sty deploy`. Instead of a wall of raw Ansible logs, you get a **four-column, 24-step live TUI dashboard** with per-host status, active module, and loop progress updating underneath:

![Terminal screenshot of pig sty deploy displaying a 4-column, 24-step live TUI across 01 Prepare, 02 Platform, 03 Services, and 04 PostgreSQL, with the Build repo task printing live download growth of 51.2 MiB (+24.4)](pig-deploy-tui.webp)
{caption="pig sty deploy in action: four-column, 24-step live TUI dashboard printing real download increments every 6 seconds during Build repo"}

Two practical details make deployments much calmer:

1. **No guessing whether package downloads are hung**: During the slowest phase (`Build repo`), PIG samples local repository disk usage every 6 seconds and prints real progress such as `51.2 MiB (+24.4)` directly in the status line. Verbosity scales from `-qqq` to `-vvvv`, and full timestamped raw logs land in `~/.pig/logs/deploy/` (`0600`).
2. **Automatic protocol-level verification**: As soon as the playbook finishes, PIG runs concurrent, SSH-free, credential-free health probes from the control node against every target host: wire handshake for PostgreSQL and PgBouncer, `/patroni` role and primary count for Patroni, `/api/health` for Grafana, `/health` for VictoriaMetrics, port reachability for etcd, `/v1/sys/health` for OpenBao, and `/minio/health/cluster` for Silo. It then prints a per-host health table. Run `pig sty status` anytime afterward to repeat the exact same audit.

PIG 1.14 also opens five module command families (`pig pgsql`, `pig node`, `pig infra`, `pig etcd`, `pig redis`), adding **59** day-to-day operational commands (49 of them mutating commands that support `--plan` and the same TUI progress view). PIG 1.14.1 fixes a nasty PITR trap as well: `--xid` now rejects leading zeros outright. Previously, passing `--xid 02000` caused PostgreSQL to parse the value as octal and stop recovery early at transaction **1024**.

## 6. Foundation Polish Worth Knowing About {#foundation-polish}

Outside those five headline tracks, v4.7 cleans up five foundational pieces:

- **`lego` replaces Certbot for public certificates**: Drops the Python/Certbot dependency tree in favor of the single-binary Go client **`lego` v5+** (5.10.3), supporting HTTP-01, multi-domain SANs, and **`ec384`** keys by default. `/etc/nginx/link-cert` swaps certs under a lock, verifies that new Nginx workers come up cleanly, and rolls back on failure. `lego.timer` checks renewals twice a day, disables legacy Certbot timers on cutover, and stays backward-compatible with old config keys.
- **Full package refresh across PGSQL (512 items) and INFRA (102 items)**: Grafana **13.4.0**, VictoriaMetrics **1.158.0**, VictoriaLogs **1.56.0**, etcd **3.7.4 / 3.7.5**, OpenBao **2.7.3**, Vector **0.64.0**, DuckDB **2.0.1**, and Valkey **9.2.2** move to current stable releases, alongside 26 new utility packages including `lego`, `obi` (OpenTelemetry eBPF probe), `mcp-grafana`, `syft` (SBOM), `squawk` (PG migration linter), and `wg`. Heavy-dependency extensions (pgRouting, MobilityDB, PGroonga, Omnigres, and PL/Ruby) leave the default package groups and become opt-in installs.
- **Closed-loop PITR**: `pgsql-pitr.yml` locks the backup set and target timeline up front and validates decimal XID/LSN inputs. After replay finishes, it reads `/pg/tmp/recovery.log` to confirm recovery actually reached the target, then verifies Patroni `/primary` returns HTTP 200 and SQL accepts writes before handing off (staying in maintenance mode if the target was missed). A new `pg_pitr.replica` option (`preserve` / `delta` / `basebackup`) lets replicas catch up in parallel via delta restore after a single incremental backup on the new primary. New clusters backed by a shared S3/Silo repo automatically configure `restore_command` on replicas so a replica offline overnight can pull missing WAL straight from the archive.
- **Observability refresh for Grafana 13.4**: All **68** Grafana dashboards are updated for Grafana 13.4 plus Mimus and Greenplum kernels, fixing log event `_time` parsing, actual block-size I/O accounting, and PG 16–19 buffer, checkpoint, and lock-wait metrics. Victoria rules expand to **791 recording rules and 81 alerts**, and `dbuser_monitor` disables `pg_stat_statements.track` by default so monitoring queries stop crowding out the 128 tracked `pg_query` slots.

![Live Grafana 13.4 PGSQL Instance dashboard on demo.pigsty.cc monitoring the three-node PostgreSQL 19.0 (Version 190000) HA cluster pg-pgsty running Patroni 40106 and per-database request rates](grafana13-pg19.webp)
{caption="Live on demo.pigsty.cc: Pigsty v4.7.0 Grafana 13.4 monitoring a three-node PG 19.0 (Version 190000) HA cluster"}

- **App templates, slimmer offline bundles, and full-matrix validation**: Adds a single-node **Keycloak 26.8.2** template, updates self-hosted Supabase to **0.8.6** (fresh installs replace deprecated `pgsodium` with `supabase_vault` and tighten privileges), bumps Dify to **1.20.0**, and updates JumpServer to **5.2.1**. With trimmed default extension groups and SOW repository pruning, all 14 PG 18 offline bundles shrink to **1.48–1.72 GiB** (verified with SHA-256). Before tagging, we ran live validation across **14 primary hosts** (7 OSes × 2 architectures), writing 512 transactions per host (**7,168 transactions** total) and verifying pgBackRest incremental backups plus exact named-restore-point PITR truncation on every single one.

## Upgrade Notes {#upgrade-notes}

> [!WARNING] Six Changes to Review Before Upgrading from v4.6 to v4.7
> See the [**v4.7.0 upgrade guide**](https://pigsty.io/docs/about/release/#v470-upgrade) for the full matrix:
>
> 1. **Native PG 14 repo retired**: Before upgrading Pigsty on an existing cluster, pin its current `pg_version` explicitly in your inventory.
> 2. **Admin SSH mesh trust is off by default**: If existing automation relies on host-to-host SSH trust for the admin account, set `node_admin_ssh_exchange: true` explicitly. Existing RSA keys and already-authorized public keys are not revoked.
> 3. **Public certs move to `lego`**: Legacy `certbot_sign` and portal `certbot` settings stay compatible, but old Certbot CLI flags are not forwarded to `lego`. New configs should use `acme`, `acme_sign`, and `acme_curve`.
> 4. **Run a full backup after TDE switches to `checksum-page=n`**: After Mimus, Percona TDE, or AgensGraph picks up this setting, run `/pg/bin/pg-backup full` on the primary to start a clean backup chain.
> 5. **Check upgrade paths for major extension bumps**: Citus `14.3-1 → 15.0-1` has no direct SQL upgrade script; VectorChord `1.3.0 → 1.5.0` must step through `1.4.0` first; and TimescaleDB `2.32.2+` requires PostgreSQL minor versions `16.16`, `17.12`, or `18.7` at minimum.
> 6. **Pause `mcli mirror` before upgrading Silo**: Distributed Silo does not support mixed-version rolling upgrades; stop the cluster on the old binary and start it together on the new one. Because the shadowed-prefix fix may expose previously hidden objects to lifecycle rules for the first time, review the [**Silo 20261216 upgrade checklist**](https://silo.pgsty.com/release/silo/20261216/#upgrade) beforehand.

## Getting Pigsty v4.7 {#get-pigsty}

On a fresh Linux host, the cleanest path is **PIG 1.14** end to end (add `-m` to `pig sty setup` in mainland China to use domestic mirrors); the classic bootstrap script remains available (swap `repo.pigsty.io` for `repo.pigsty.cc` for China mirrors):

```bash {tab="PIG 1.14 (Recommended)" group="pigsty-install" value="pig" title="Quick install on a fresh Linux node"}
curl -fsSL https://repo.pigsty.io/pig | bash
pig sty setup                  # set up v4.7.0 project, admin node, and inventory (use pig sty setup pg19 for PG 19)
pig sty deploy                 # 4-column live TUI deploy + automatic health verification
```

```bash {tab="Classic Bootstrap" value="classic" title="Classic bootstrap script"}
curl -fsSL https://repo.pigsty.io/get | bash -s v4.7.0
cd ~/pigsty && ./configure -g && ./deploy.yml    # add -c pg19 to install PG 19
```

For air-gapped deployments, pull the source tarball, platform offline bundles, and `SHA256SUMS` from [**GitHub Release**](https://github.com/pgsty/pigsty/releases/tag/v4.7.0) or the [**offline mirrors**](https://pigsty.io/docs/setup/offline/), and verify integrity with `sha256sum --check --ignore-missing SHA256SUMS` before deploying.

## Closing Thoughts {#closing}

Most of the work behind a distribution happens where nobody looks: patching C headers, sending a hundred PRs upstream, chasing split-brain edge cases in distributed object storage, tightening security defaults one notch at a time, and archiving thirty old manuals so nothing gets lost. Unexciting foundation work, yet that is what turns a freshly released major version into something you can run at full strength.

**The foundation for PostgreSQL 19 is in place. PG 19 READY.**

> [!IMPORTANT] End of the 4.x Series and the 5.x OS Baseline
> **BTW**: v4.7 is the **final release of the 4.x series**, and the last release that supports **EL 8, EL 9, Debian 12, Ubuntu 22.04, and Ubuntu 24.04**. To maintain our security baseline (specifically post-quantum cryptography support) and keep maintenance focused, upcoming **open-source 5.x releases** will support only the latest point releases of **EL 10, Debian 13, and Ubuntu 26.04**.
