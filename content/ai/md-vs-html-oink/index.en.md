---
title: "Stop Making AI Emit HTML—That's the Renderer's Job"
date: 2026-12-08
authors: [vonng]
summary: >
  The Claude Code team advocates having AI emit HTML directly. I agree with the diagnosis, not the prescription: keep Markdown as the interchange format and leave high-density presentation to a renderer. With OINK 1.9 out, here's how we tackled multi-version manuals, audience spaces, and build performance.
tags: [AI, Agent, Documentation, Open Source]
---

Back in May, Thariq Shihipar on the Claude Code team published *[Using Claude Code: The Unreasonable Effectiveness of HTML](https://claude.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html/)*. He increasingly has Claude emit HTML for everything—plans, reviews, reports, and design docs. His case is straightforward: HTML packs higher information density, with room for charts, color coding, and interactive widgets. Long Markdown files, by contrast, are tiring to read (he admits he rarely finishes a `.md` file past a hundred lines), look ugly in a browser, and are awkward to share. And if AI is doing most of the editing anyway, Markdown's ease of editing matters much less.

![Screenshot of Thariq Shihipar's post "Using Claude Code: The unreasonable effectiveness of HTML" on claude.dev](claude-html-blog.webp)
{caption="Thariq Shihipar argues on claude.dev for having Claude Code emit HTML directly to raise information density"}

I agree with his diagnosis: **reading raw Markdown, or viewing it in a bare-bones previewer, is a poor experience.** When you're reading an architecture proposal or review report, you want aligned tables, crisp diagrams, visual hierarchy, and a usable table of contents—not a screen full of `#` and `*` characters.

I disagree with his prescription. Having a model emit HTML directly has at least three structural flaws:

1. **Terrible signal-to-noise ratio.** More than half the bytes are tags and styling, burying the prose inside `<div>` wrappers and `class` attributes. Humans can't easily edit it, and the next time a model reads the file back, it has to chew through all that boilerplate first.
2. **Token waste.** For the exact same content, HTML burns noticeably more tokens than Markdown. That barely registers for a one-off report, but when dozens of agents are generating proposals and reviews every day, it costs real time and real money.
3. **You forfeit the plain-text toolchain.** Markdown lives cleanly in Git: you get readable diffs, line-by-line reviews, and branch merges. Even when agents do the editing, humans still need to see what changed. An HTML report is effectively a disposable snapshot: change one word and the diff is a tangle of tags; change a paragraph and the model often rewrites the entire file, making it hard to share, reuse, or tweak.

The deeper problem is simpler: **asking a model to hand-roll HTML every time is like making every report author double as their own typesetter.** Blue cards today, a dark theme tomorrow, a different table style the day after—the substance doesn't change, the presentation keeps shifting, and your attention gets drained adapting to the wrapper.

| Dimension | Direct AI HTML | Markdown + OINK Renderer |
| --- | --- | --- |
| Tokens & Signal-to-Noise | Heavy `<div>`, inline CSS, and script noise; burns tokens on both write and read | Lightweight markup carries pure semantics; fewer tokens and clean round-trip reads |
| Git Diff & Review | Editing one word drags in blocks of tags; revising a paragraph often rewrites the page | Native plain text; line-by-line diffs, PR reviews, and branch merges out of the box |
| Visual Consistency | Random restyling on every run; shifting chrome drains reader attention | Unified design system with 12 themes; content and presentation stay decoupled |
| Charts & High-Density UI | Hand-rolled SVG and inline JS every time; fragile and painful to tweak | Native fences drive Mermaid, ECharts, maps, styled tables, and callouts |
| Reuse & Distribution | Disposable static snapshot; awkward for another agent to pick up | Single source produces human HTML, per-page `index.md`, and site-wide `llms.txt` |
{.full-width .expand caption="Core trade-offs between having AI emit HTML directly and pairing Markdown with a renderer"}

Look back at his list of grievances against Markdown: no diagrams, hard to read at length, ugly rendering, awkward to share. **None of those are flaws in Markdown. Every single one is a flaw in the renderer.**

![Overview of OINK's 27 native Markdown components across Writing & Layout, Diagrams & Math, and Media & Display](oink-components.webp)
{caption="OINK condenses 27 high-density layout, diagram, and media components into native Markdown fences and attribute lines"}

Six months ago, I also reviewed status updates as agent-generated HTML reports. I dropped the habit quickly and switched workflows: let the agent write Markdown, and let **[Hugo](https://gohugo.io/) + [OINK](https://oink.pgsty.com/)** render it into a readable report.

My rule is simple: **keep Markdown as the interchange format, and leave high-density presentation to the renderer.**

As I argued in *[The Three Data Standards of the AI Era: PostgreSQL, S3, and Markdown](/en/db/pg-s3-md/)*, Markdown is one of the three bedrock data standards today: humans can read it, models write it natively, and Git manages it cleanly. Its whole point is carrying maximum density with minimal syntax: a [`mermaid`](https://oink.pgsty.com/docs/components/mermaid/) fence produces a flowchart, a short YAML block produces a [map](https://oink.pgsty.com/docs/components/map/) or [chart](https://oink.pgsty.com/docs/components/echarts/), a [`> [!WARNING]`](https://oink.pgsty.com/docs/components/callout/) callout flags a risk, and a single attribute line restyles a [table](https://oink.pgsty.com/docs/components/table/). The source stays clean in an editor, while the rendered page stays just as information-dense. [Notion's hosted MCP server](https://www.notion.com/blog/notions-hosted-mcp-server-an-inside-look) arrived at the same design from the other side: internally everything is Blocks, yet the interface they built for AI is Notion-flavored Markdown. **Markdown for the model, rendered UI for the human.** Different paths, same destination.

That is why, in my [spec-driven development (SDD)](/en/ai/sdd/) workflow, Hugo + OINK became the [delivery backbone](/en/ai/oink-intro2/) for managing agents. Running dozens of agents, I don't chase code diffs; I read the proposals, decision records, and acceptance reports they publish to the docs site. From one source file, OINK builds human-facing HTML, agent-facing `index.md`, and site-wide [`llms.txt`](https://oink.pgsty.com/docs/customize/agents/). **One source, two audiences, each getting what it reads best.**

```mermaid
flowchart LR
    Src["Markdown Source<br/>Git-versioned · Human & AI"] --> Oink["Hugo + OINK 1.9<br/>Single-Build Renderer"]
    Oink --> Human["Human Readers · HTML<br/>12 Themes · Charts · Duo View"]
    Oink --> Agent["AI Agents · Machine API<br/>Per-Page index.md · Site llms.txt"]
    Oink --> Search["Local Search & SEO<br/>Offline BM25 Index · Version Canonicals"]
```

Take the figure below: an [ECharts](https://oink.pgsty.com/docs/components/echarts/) chart embedded directly in the page (from the [Pigsty RTO timeline docs](https://doc.pigsty.io/concept/ha/rto/)). Compared to having Claude hand-roll HTML and SVG, it burns far fewer tokens, stays accurate, is trivial to adjust, and publishes straight out of the repo.

![Pigsty RTO timeline chart: an interactive stacked bar chart rendered in OINK from a declarative ECharts fenced block](oink-echarts-rto.webp)
{caption="The RTO timeline chart in Pigsty's docs: a few dozen lines of declarative YAML render an interactive, theme-aware ECharts chart in OINK"}

> [!DETAILS] View the declarative Markdown source for this ECharts chart (excerpt)
> ```yaml {title="rto.md · echarts fence excerpt"}
> tooltip: { trigger: axis, axisPointer: { type: shadow } }
> legend: { top: 0, data: [Lease Expiry, Failure Detection, Restart Timeout, Replica Detection, "Lock & Promote", Health Check] }
> xAxis: { type: value, name: Seconds, max: 160 }
> yAxis: { type: category, data: [wide-passive-max, "...", fast-active-min] }
> series:
>   - { name: Lease Expiry, type: bar, stack: main, itemStyle: { color: "#e15759" }, data: [120, 110, 100, "..."] }
>   - { name: Restart Timeout, type: bar, stack: main, itemStyle: { color: "#f28e2c" }, data: ["-", "-", "-", 95, "..."] }
>   - { name: RTO Budget, type: bar, barGap: "-100%", itemStyle: { color: "rgba(0,0,0,0.08)" }, data: [150, "...", 30] }
> ```
> The data is plain-text YAML: updating a timeout means editing one number, the Git diff is self-evident, and you never have to ask a model to rewrite hundreds of lines of SVG and script.

The payoff of pairing Markdown with a renderer is that the resulting reports serve human reviewers, other agents, and external users and readers alike. Better yet, the docs site works as externalized project memory: any task can be handed off mid-flight to a different harness or agent. You get much of the effect of an agent team without setting up an orchestrator like [T3 Code](https://github.com/pingdotgg/t3code) or [Orca](https://github.com/stablyai/orca).

So how do you actually set this up? With Hugo + OINK. Over the past few days I shipped a fresh batch of updates culminating in **[OINK 1.9](https://oink.pgsty.com/release/1.9.0/)** ([`github.com/pgsty/oink`](https://github.com/pgsty/oink))—a release that finally feels finished.

## Multi-Version Manuals: One Build, Dozens of Editions {#multi-version}

Maintain documentation long enough and you inevitably hit the multi-version wall. Software moves forward while existing users stay on a release from three years ago, and they still need the manual for the version they run.

Until now, the choice was binary: keep a single "living doc" for the latest release and leave older users to fend for themselves, or maintain a separate branch, pipeline, and subdomain per version. Once versions pile up, configs drift, search splinters, links wander into the wrong release, and maintenance turns into a mess.

![Patroni 4.1.5 documentation on doc.pg.center with the native version switcher menu expanded at top right (v4.1 through v1.4)](patroni-versions.webp)
{caption="Multi-version Patroni manuals hosted on doc.pg.center: navigation, TOC, search, and language switching stay scoped to the active edition"}

Built on [Hugo's native version dimension](https://oink.pgsty.com/docs/customize/versions/), OINK 1.9 **publishes the current release and every historical edition in one build**:

- **Edition-scoped context**: Internal links, full-text search, language switching, and Markdown exports all stay locked to the active edition. Reading v3.0 and hitting search won't silently kick you over to v4.6.
- **Side-by-side Duo View**: Press {{< kbd "V" >}} to compare two editions side by side (or {{< kbd "B" >}} to compare two languages). You can see what changed on a page at a glance and freely switch between any language and version combination.
- **Version-pinned sharing**: One click in the share menu copies a pinned version link, ensuring the recipient lands on the exact edition you're looking at.
- **Clean SEO canonicals**: Archived pages automatically point their canonical URL to the matching page in the latest release, steering search traffic to current docs while keeping pages unique to older editions searchable.
- **Incremental overlays**: When cutting a new release, you only place the modified files in the new version directory as an incremental overlay over the baseline instead of copying the entire previous tree—especially handy for large doc repos that ship frequently.

![Duo View on doc.pigsty.io displaying Simplified Chinese v4.4 on the left and v2.0 on the right with Sync Scroll enabled](pigsty-duo-versions.webp)
{caption="Press V for version Duo View: the same Quickstart page across v4.4 and v2.0 side by side, with synchronized scrolling and in-place version/language switching"}

To put multi-version builds through their paces, we launched two reference sites.

**The first is [doc.pigsty.io](https://doc.pigsty.io/).** I recovered and reconciled all 29 release manuals for Pigsty from v1.0 through v4.6 out of Git history (using each minor line's final patch), plus the v4.7 development snapshot—**30 versions, bilingual Chinese and English, 13,000 Markdown source files**, all published in a single build. You can jump back to v1.0 to see what Pigsty looked like years ago, or press {{< kbd "V" >}} to compare configuration changes across major releases.

![doc.pigsty.io homepage indexing all 30 Pigsty manuals from v1.0 to v4.7 across the v4, v3, v2, and v1 major series](doc-pigsty-io.webp)
{caption="doc.pigsty.io: 30 versions, bilingual Chinese and English, and 13,000 Markdown source files published in a single OINK 1.9 build"}

**The second, larger benchmark is [doc.pg.center](https://doc.pg.center/).** We rebuilt the PostgreSQL ecosystem's documentation on OINK: the homepage indexes 33 projects across kernels, tools, and extensions, directly hosting manuals for 23 components (including 34 editions of [TimescaleDB](https://doc.pg.center/timescale/), 33 of [Apache AGE](https://doc.pg.center/age/), and 27 each for [PostGIS](https://doc.pg.center/postgis/), [PgBouncer](https://doc.pg.center/pgbouncer/), and [pg_search](https://doc.pg.center/pg_search/)). In total, that's **304 manual versions, 644 language-by-version combinations, and 74,000 HTML pages**, supporting 8 UI languages including right-to-left Arabic, with current manuals for several core components translated into all 8.

![doc.pg.center PostgreSQL Documentation Hub homepage organizing 23 hosted components and 304 manual versions across Kernels, Tools, and Extensions, with an 8-language switcher at the bottom](doc-pg-center.webp)
{caption="The 8-language doc.pg.center portal: 23 hosted components, 304 manual versions, and 74,000 HTML pages, including full RTL Arabic support"}

If you're an open-source maintainer trying to figure out how to manage versioned, multilingual docs, spend two minutes on those two sites; you'll see right away what OINK can do. They're also the bottomless pit where I burn my spare token quota.

> [!NOTE] Single-Build Limits and the Hybrid Approach
> Single-build versioning has limits: build time and memory scale with `versions × languages`, and historical editions render with the current theme templates by default. If an old release needs its original look frozen, or exceeds your build budget, publish it as a standalone static archive instead. OINK's version menu mixes native editions and external archives seamlessly. [`doc.pg.center`](https://doc.pg.center/) takes that hybrid approach: each of the 23 components builds all of its own editions independently, unified behind one 8-language portal.

## The Bolder the Prompt, the Bigger the Speedup {#performance}

Once versions multiply, build performance stops being optional. Conventional optimization starts with a budget and cuts features when you blow past it. This time I tried an absurdly ambitious prompt, channeling the old Great Leap Forward slogan "*the bolder the ambition, the bigger the yield*", and told Neon to speed the entire framework up by 100×. Obviously 100× isn't possible, but aiming there can still shake loose a multi-fold speedup.

On December 2, we profiled a 5-version, bilingual Pigsty manual: a production build took 62 seconds of wall time, burned 179 seconds of CPU time, peaked at 5.7 GB of RAM, and wrote over 10,000 files totaling 1.2 GB. On an 18-core machine, it averaged fewer than 3 busy cores.

Neon landed several solid optimizations:

- **Parallelized search indexing**: Each page extracts its own search record during rendering, and once all pages finish, Hugo's [`templates.Defer`](https://gohugo.io/functions/templates/defer/) aggregates them in one pass so page rendering and indexing don't block each other.
- **Single-pass Markdown rendering**: Per-page `index.md` and section-wide `llms-full.txt` share the same rendered result, eliminating duplicate work.
- **On-demand CSS splitting**: Landing, Expo, Duo View, and extended preset styles were split out of the core stylesheet. CSS on standard doc pages dropped from 655 KB to 529 KB—about 20% smaller gzipped—without adding extra HTTP requests.

Below are interleaved before-and-after benchmarks for full production builds (`hugo --minify`) across three real sites, plotted directly with OINK's built-in ECharts fence. Hover over any bar for exact figures:

```echarts {height="300px"}
tooltip:
  trigger: axis
  axisPointer:
    type: shadow
  formatter: "{b}<br/>{a0}: {c0} s<br/>{a1}: {c1} s"
legend:
  top: 0
  data: [Baseline, Optimized]
grid:
  left: 16
  right: 24
  top: 40
  bottom: 42
  containLabel: true
xAxis:
  type: value
  name: Time (s)
  nameLocation: middle
  nameGap: 24
yAxis:
  type: category
  inverse: true
  data:
    - "pgdoc Full Build (3,310 pages)"
    - "pgdoc Print Stage (20.3×)"
    - "pigsty.io Full Build"
    - "pigsty.io Print Stage (8.4×)"
    - "oink.pgsty.com Full Build"
    - "oink.pgsty.com Print Stage (8.8×)"
series:
  - name: Baseline
    type: bar
    barMaxWidth: 14
    itemStyle:
      color: "#94a3b8"
    data: [45.73, 33.18, 15.72, 4.74, 8.98, 2.53]
  - name: Optimized
    type: bar
    barMaxWidth: 14
    itemStyle:
      color: "#2563eb"
    data: [18.60, 1.64, 11.48, 0.57, 6.86, 0.29]
```

![OINK 1.9 benchmark report showing full production build times and frontend LCP, CLS, and navigation latency for pgdoc, pigsty.io, and oink.pgsty.com](oink-perf-benchmark.webp)
{caption="Interleaved before-vs.-after benchmarks: 8.4×–20.3× faster Print stage, up to 2.46× faster full builds on large sites, and up to 64× lower frontend CLS"}

In the end, Astra 6.2 still had to step in and clean up the loose ends. The overall gain isn't anything wild like 100×, of course, but cutting build times roughly in half is something you feel immediately.

## Multi-Role Spaces: Storefront and Ledger Under One Roof {#multi-role}

Multi-versioning solves the time axis; multi-role support solves the audience axis. Open-source users, enterprise customers, and internal engineers rarely need the same set of docs. In the past, that meant splitting them into separate sites, each maintaining its own config, navigation, and search.

I felt this sharpest in my SDD workflow. In *[How I Write Specs for a PostgreSQL Kernel](/en/ai/sdd-practice/)*, I maintained two separate Hugo sites for Mimus: `docs/` as the public storefront for users, and `spec/` as the internal ledger for me and my agents to track Ideas, Specs, and ADRs. Splitting them meant double configuration maintenance, hardcoded absolute URLs for cross-links, and agents having to juggle two sets of conventions as they hopped back and forth.

```gallery {.gallery-2col}
![Mimus internal spec site (SPEC): shared engineering memory for humans and agents tracking 50 specs and 17 ADRs](mimus-spec.webp) # Ledger (/spec/): internal engineering and specification site tracking Ideas, SPECs, and ADRs
![PGSTY Mimus public documentation homepage: multi-protocol PostgreSQL 19.x storefront for external users](mimus-docs.webp) # Storefront (/): public multi-protocol documentation site for external users
```

OINK 1.9 wraps Hugo's native roles into **[audience spaces](https://oink.pgsty.com/docs/customize/roles/)**: one repo, one build. The public manual mounts at the root, internal specs live under `/spec/`, and enterprise manuals sit under `/enterprise/`. The navbar gets a space switcher, and pressing {{< kbd "C" >}} jumps across spaces, landing on the corresponding page whenever possible.

A few key details:

- **Asymmetric matrices**: Your public site can be bilingual and multi-version while internal specs keep only the latest Chinese edition. OINK derives each space's matrix from actual content, pruning empty cells from menus, search, and `hreflang`.
- **Unlisted and isolated**: `listed: false` hides public entry points; `index: false` adds `noindex` and empties that space's sitemap. Prefixed spaces keep their search indexes, `llms.txt`, and browsing histories completely isolated.
- **Leak warnings**: If a public page accidentally links into an internal space, the build raises an immediate warning pinpointing the exact source file and URL.

Publishing supports two patterns: build and deploy `production` and `internal` environments separately, or ship them together and put authentication in front of `/spec/` at your gateway or CDN.

> [!WARNING] Static Files Are Not Access Control
> Hiding menus and emitting `noindex` only deter accidental discovery and crawlers. Truly confidential material requires gateway or CDN authentication, or a separate private build.

With that, SDD's storefront and ledger finally live in the same repository: users see clean public docs, my agents and I write specs and record decisions under `/spec/`, and cross-linking is just an ordinary internal link. OINK's own docs repo ships with a working example—run `make spec` locally to browse the Chinese design docs at `/spec/`.

Using this framework, I've already cranked out dozens of sites.

![Terminal output of ls pub/* listing dozens of local OINK-built documentation sites, books, portals, and blogs](oink-sites-fleet.webp)
{caption="My local pub/ fleet of OINK sites spanning pg.center, pgsql.cc, pgsty.com, books, and personal blogs"}

## Why 1.9 Is the End of the Line {#why-1-9-is-the-end}

After releasing OINK 1.9, I asked myself honestly: as a static documentation theme, what else do I want that it doesn't already have?

I thought about it for a while and couldn't name a single thing. The full **language × version × audience** matrix is in place. Search, Duo View, Markdown export, SEO, print view, rich-text copy, and keyboard shortcuts—every item queued up over the last few months has shipped. Stuffing more features into a static theme from here has near-zero marginal return.

If there is ever a 2.0, it will be a **shift in form**, not more static feature creep: a standalone CLI outside the theme to unify scaffolding, checking, previewing, and upgrading; or on-demand dynamic rendering straight from Git or a database to handle massive multi-hundred-version manuals like PostgreSQL itself, while finally tackling cross-version full-text search, login, comments, and real access control where static sites hit a ceiling.

As a static documentation theme, though, 1.9 is its natural endpoint.

## You Don't Need to Read OINK's Docs {#no-need-to-read-docs}

One counterintuitive point to close on: OINK keeps getting more capable, yet you don't actually have to read its documentation.

Hand site creation and doc writing directly to your coding agent. Replace the placeholder inside the angle brackets below with your requirements and send it over:

![Screenshot of the "Build with an AI Agent" prompt card on OINK's homepage](oink-agent-prompt.webp)
{caption="Pass the site-building skill URL directly to your coding agent instead of slogging through config docs"}

```text {tab="New Site Prompt" group="oink-start" value="new" title="Prompt for Your Coding Agent"}
Build a site using Hugo and the OINK theme, following the OINK site-building skill: https://oink.pgsty.com/skill.md
Refer to the OINK documentation (https://oink.pgsty.com/docs/) and its examples to take full advantage of OINK's features.
Site details: <name, directory, content & audience, versions & languages, whether an internal space is needed, style preset, domain, hosting platform...>
```

```sh {tab="Upgrade Existing Site to v1.9.0" value="upgrade" title="Terminal"}
hugo mod get github.com/pgsty/oink@v1.9.0
hugo mod tidy
hugo mod graph
hugo --environment production --minify --printPathWarnings
```

It will read the [skill guide](https://oink.pgsty.com/skill.md), browse the [showcase](https://oink.pgsty.com/case/), wire up your versions, languages, and audience spaces, and spin up a local preview for your review. For an existing site, just have it upgrade to [`v1.9.0`](https://oink.pgsty.com/release/1.9.0/).

Increasingly, I think this stack serves far more than technical docs. Blogs, reading notes, personal knowledge bases, even a lifetime's [digital archive](/en/misc/cyber-tombstone/): the underlying split is the same. **Humans write what matters in Markdown, agents do the grunt work, and the renderer makes it look good.**

Frontend frameworks turn over every two or three years; models turn over every six months. The Markdown you write deserves to outlive all of them. Markdown is for AI, HTML is for humans, and the step in between belongs to OINK.

## Resources {#resources}

- [OINK 1.9.0 Release Notes](https://oink.pgsty.com/release/1.9.0/)

  Native multi-version manuals, audience spaces, Duo View, and build speedups.

- [OINK GitHub Repository](https://github.com/pgsty/oink)

  Local-first, zero-dependency Hugo theme for engineering docs and blogs.

- [Pigsty Versioned Manuals](https://doc.pigsty.io/)

  30 editions, bilingual ZH/EN, and 13,000 Markdown files in one build.

- [PostgreSQL Docs Hub](https://doc.pg.center/)

  23 PG ecosystem components, 304 manual editions, and 8 languages.

- [OINK Site-Building Skill](https://oink.pgsty.com/skill.md)

  Complete build, migration, and verification guide for coding agents.

- [OINK Component Reference](https://oink.pgsty.com/docs/components/)

  Syntax reference for all 27 native Markdown components and live showcases.
{.cards}
