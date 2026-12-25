---
title: "You Probably Don't Need T3 Code or Orca"
date: 2026-12-24
authors: [vonng]
summary: >
  After testing T3 Code and Orca on real projects, I uninstalled both wrappers and went back to native Codex, Claude Code, and Antigravity. Orchestrators might nudge 100x productivity to 110x, but the real jump from 1x to 100x comes from putting your project constitution, ADRs, and specs on a shared blackboard—once context is managed well, cross-agent handover happens on its own.
tags: [AI, Agent, Software Engineering, Documentation]
---

Lately, quite a few friends have asked me: since you run so many agents in parallel, are you using a multi-agent orchestrator like Orca or [T3 Code](/en/db/t3-code-drama/) underneath to coordinate them?

The honest answer is no.

I actually installed both T3 Code and Orca recently and gave them a real run. To their credit, both have clever interaction ideas and polished UIs. Still, after putting them through their paces, the practical payoff was thin, and they often got in my way—heavy-handed and over-engineered.

In the end, I stripped the wrappers back off and returned to native **Codex, Claude Code, and Antigravity**.

The vast majority of developers don't need third-party agent schedulers or orchestrators at all. The native "Big Three" are plenty—pick whichever one fits your workflow, pair two of them, or run all three side by side. The reason is simple: worldwide, only three labs sit in the top tier of foundation models anyway.

Their native CLIs and agents also share the exact same core abstraction: a set of directories as context, an `AGENTS.md` file, and a loop of reading context, calling tools to read and write files, and running shell commands to verify the result. When the underlying abstraction is already that uniform and clean, why pile another middleman layer on top of it?

## From 100x to 110x {#from-100x-to-110x}

Plenty of people buy into an illusion about multi-agent workbenches: install a slick "mission control" dashboard, unlock multi-agent collaboration on the spot, and watch engineering productivity take off.

Peel back the UI and look at what T3 Code or Orca actually does, and you find a very narrow downstream niche: **assuming you have already mastered native tools like Claude Code and Codex**, it wraps `git worktree` to isolate directories automatically and gives you a split-pane dashboard to watch progress—handy for racing parallel runs against each other, reviewing diffs in one place, or handing tasks off between agents.

There are two sides to this ledger that most people never tally up.

**First, the upside: it is marginal polish, never the main leap.** Even tuned to perfection, an orchestrator can only nudge **100x productivity up by 10%, to 110x**. The jump that actually decides the outcome—**getting from 1x to 100x with AI agents**—is something no orchestrator can give you. Fiddling with a 100-to-110 wrapper before you have nailed the 1-to-100 engineering loop is mistaking the packaging for the product.

**Second, the cost: overbuilt abstractions drag you down and leave a mess all over your project.** That is the direct reason I dropped Orca. Native agent workflows are minimal and transparent by default; heavy orchestrators pile on hooks everywhere and inject opaque, pre-packaged context of their own into every session. Introducing a thick black box that pollutes both your workspace and your context window just to save a couple of shell commands and some copy-pasting is usually a net loss.

Which flashy orchestrator you run has never been an engineer's edge. **The real edge is solid software engineering and disciplined context management: how you design your docs and your specs.**

## From 1x to 100x, the Real Work Lives Outside the Tool {#outside-the-tool}

I talked about this last month at both the **China Enterprise AI Conference** and the [**Tsinghua Software Forum**](/ai/thu-opc-talk/). On real, complex systems, the battle-tested AI software engineering practices that actually deliver order-of-magnitude speedups are decidedly unglamorous:

1. **[Spec-driven development (SDD)](/en/ai/sdd-discuss/)**: Code is downstream of the spec. Lock down a clear specification first, then turn the agent loose.
2. **Adversarial review**: Never trust a single model's confidence in its own output. Pit different models against one another—red team versus blue team—to poke holes in every change.
3. **Brute-force testing**: Build dense, automated test guardrails and lock the agent inside that test harness to prove its code holds up, instead of babysitting ten split-screen terminals with your own eyes.
4. **Regular complexity paydown**: Agents write code fast, and architectural entropy piles up just as fast. Refactor proactively on a regular cadence to take weight off the system.
5. **Ambitious, big-swing prompts**: Once your boundaries and guardrails are solid, stop micromanaging and hand down large, high-level engineering goals directly.

Getting from 1x to 100x has nothing to do with which shiny dispatcher you install. It comes down to **whether you have your project's context under control**. All of that hard work sits outside the orchestrator.

Writing good documentation, for instance, is the highest-leverage software engineering habit you can build. It sounds simple enough in theory, yet if you have never seen a working setup up close, getting it right is harder than it looks.

## Build a Shared Blackboard for Your Amnesiac Geniuses {#shared-blackboard}

A big reason people latch onto orchestrators is the hope that the tool will handle cross-agent communication and automatic memory sync. Others look for a shortcut in flashy "AI memory frameworks," expecting software to compress and summarize every chat automatically and manage memory for them.

On complex engineering projects, that simply isn't realistic. Lossy auto-compression inevitably drops critical technical details, implicit state passed behind the scenes drifts and rots over time, and none of it keeps multiple heterogeneous agents tightly aligned.

The right mental model for coding agents is simple: **treat every agent as a world-class genius with amnesia.**

They reason sharply and write code at blistering speed, yet the moment you open a fresh window, they remember nothing about how the project got here. As the architect and lead, your core job is to **maintain the external memory that this amnesiac genius is missing**.

What context actually needs to be externalized on an engineering project? Look closely and there are several layers: a system architecture blueprint at the top, **ADRs (Architecture Decision Records)** at the decision layer, and various types of **issues** down at the execution layer.

If you want the leanest practical starting point, you need at least two things: **a global "project constitution" and an indexable issue log.** From there, break your records down by engineering scenario:

- **Idea brainstorms** and feasibility assessments;
- **Formal architecture reviews and design decisions (ADRs)**—recording both what was decided and why the competing options were rejected;
- **Deep-dive investigations** into gnarly bugs or production incidents, all the way through root cause and closure;
- **Test plans, test reports, and verification sign-offs**.

Writing all of that down in black and white—organized into structured, searchable engineering docs—comes down to an old piece of common sense: **a dull pencil beats a sharp memory.** Only when the lessons you learned the hard way and the rules you set are written into an indexable record will the next agent stop falling into the exact same traps.

## Handover Is Just a Natural Byproduct {#handover-byproduct}

Once that documentation and context system is in place, something neat happens: **cross-agent handover—the headache you thought required an orchestrator—starts working smoothly on its own.**

How does it work in practice? Write that "constitution" in `AGENTS.md` at the repository root, explicitly declaring that the project uses a **spec-anchored** workflow: all specifications, architectural decisions, and issue logs live together in a **companion docs site**, with clear rules for how to index, read, and write them.

That gives you the classic **Blackboard Pattern** from computer science: the codebase and its companion docs site form an always-on public blackboard, and `AGENTS.md` is the operating manual for using it.

When **Codex** finishes the first half of a task, you have it write the design changes, test results, and open issues back to the matching anchors on the companion docs site. The next moment, you switch straight to native **Claude Code** or **Gemini (Antigravity)** for the second half—or have it immediately run an adversarial review of what Codex just wrote.

The two tools need no inter-process communication and no scheduler shuttling state in the middle. The incoming agent reads the `AGENTS.md` constitution, follows the spec anchor straight to the companion docs blackboard, picks up the full thread of context, and gets right back to work.

## A Concrete Example {#mimus-example}

I've used [Silo](/en/db/minio-silo-1year/) ([silo.pgsty.com](https://silo.pgsty.com/)) as an example a few times already, so let's skip it and look at a newer one. Recently I put together a PostgreSQL kernel fork called [**Mimus**](/en/ai/sdd-practice/) ([mimus.pgsty.com](https://mimus.pgsty.com/)). In short, it teaches a single PostgreSQL kernel transparent data encryption (TDE), multi-master replication, the MySQL dialect, and SQL Server's wire protocol—a full-scale systems engineering project by any standard.

![PGSTY Mimus public docs homepage (Chinese UI) showing the unified PostgreSQL 19.x kernel architecture diagram and cards for eight wire protocols: PostgreSQL, MySQL, MSSQL, MongoDB, Redis, etcd, S3, and Kafka](mimus-home.webp)
{caption="PGSTY Mimus public documentation site (mimus.pgsty.com, Chinese UI): eight wire protocols backed by a single PostgreSQL 19.x storage layer"}

How is the project organized? I created a top-level workspace directory at `~/mimus` with several subdirectories: `docs` holds the public user documentation, `spec` holds internal engineering specs and issues, and the remaining directories are independent Git repositories for the kernel, patch series, and extensions. Multi-repo setups like this also happen to be the exact scenario where single-repo `git worktree` orchestrators choke the hardest.

```filetree
mimus/
├── AGENTS.md           # Top-level "project constitution" anchoring spec-anchored collaboration rules
├── docs/               # Public user documentation site (Oink)
├── spec/               # Internal spec & engineering-memory blackboard (core / idea / spec / arch / adr / ops)
├── mimus/              # Patched PostgreSQL 19 main kernel repository
├── patch/              # Kernel patch series and manifest (patch/series.json)
├── pg_tde/             # Percona Transparent Data Encryption (TDE) extension repo
├── pg_mysql/           # Standalone MySQL wire-protocol extension repo extracted from OpenHalo
├── babelfish/          # SQL Server T-SQL / TDS wire-protocol extension repo
└── spock/              # pgEdge multi-master logical replication extension repo
```

Here is what the constitution looks like inside the top-level `AGENTS.md`:

![VS Code displaying ~/mimus/AGENTS.md (Chinese UI): multi-repo workspace tree on the left, line 43 highlighted ("The project uses a spec-anchored model; specs evolve continuously alongside the code") and a table listing the six spec-site sections (core, idea, spec, arch, adr, ops) on the right](mimus-agents-md.webp)
{caption="Top-level AGENTS.md project constitution: one sentence anchors the spec-anchored model so every agent shares the same engineering blackboard"}

Look how little it takes: a single sentence pins down the rule and the entry point. Once that is established, Codex, Claude Code, and Antigravity all collaborate cleanly around the same shared blackboard. On my end, I run `hugo serve` locally to watch progress live—leaving comments, steering direction, or stepping in directly to edit an issue myself.

```gallery {.gallery-2col}
![Mimus SPEC companion site homepage on localhost (Chinese UI): six navigation tabs—Charter, Ideas, Architecture, Specs, Decisions, and Ops—above a live status list of 72 specs](mimus-spec-home.webp) # Mimus SPEC homepage: six engineering sections and live progress across 72 specs
![Mimus SPEC Ideas inbox (IDEA-0001 to IDEA-0017, Chinese UI) tracking proposals and feasibility evaluations by status: go, assessing, parked, killed](mimus-spec-ideas.webp) # Ideas: brainstorms, feasibility studies, and go/no-go status
![Mimus SPEC index (SPEC-001 to SPEC-032, Chinese UI) tracking implementation and acceptance status for each kernel patch and extension change](mimus-spec-list.webp) # Specs: anchoring what to build, how to build it, and how to verify it
![Mimus SPEC Architecture Decision Records (ADR-0001 to ADR-0020, Chinese UI), an append-only log of key technical decisions and rejected alternatives](mimus-spec-adr.webp) # ADRs: append-only log of what was decided, why, and what was ruled out
```

## There Are No Shortcuts Here {#no-shortcuts}

At the end of the day, an orchestrator can schedule agents, but it cannot manage context for you. When context is a mess, an orchestrator just lets a room full of amnesiac geniuses run faster—and create chaos faster. When context is clean, the native Big Three plus a shared blackboard already pass the baton smoothly.

To be fair, orchestrators aren't useless. Once your context is in good order and you are running so many agents in parallel that acting as the human "message bus" yourself becomes the bottleneck, go ahead and try them—that 100-to-110 stretch is exactly what they are good at. By then, your existing docs become the orchestrator's specs, so none of the earlier effort goes to waste.

Until then, write the constitution first, log your issues, and stand up a docs site. For my own companion sites I use the open-source Hugo theme [Oink](/en/ai/md-vs-html-oink/): plain Markdown with automatic `llms.txt` index generation, which agents read effortlessly. Which tool you pick doesn't matter; what matters is getting this structure in place one way or another.

> [!IMPORTANT] The First Alignment Principle of AI Software Engineering: Confucius's Golden Rule
> The guiding philosophy of AI software engineering is to treat coding agents like human colleagues, not black-box tools. To me, the primary alignment rule for agents comes down to Confucius's concept of *ren* (empathy and humaneness): **"do not impose on others what you yourself would not want."** Every one of us started out as a junior engineer. Think of the requirements doc and onboarding notes you once wished your tech lead, mentor, or teammate had given you—that is the exact context you should prepare for your agents today.

Put yourself in those shoes. If someone dropped you into an undocumented mess—a sprawling, fragmented codebase paired with an absurd, vague, self-contradictory list of requirements—your first instinct would be to freeze up, or flip the table and start swearing. So why expect a coding agent to make bricks without straw and read your mind?

**If you haven't even written clear docs, buying the team flashier scheduling software won't save you. There are no shortcuts here. Once you do put in that work, though, the native Big Three harnesses are already an army at your command—why bother gilding the lily?**

## Further Reading {#further-reading}

- [Stop Making AI Emit HTML—That's the Renderer's Job](/en/ai/md-vs-html-oink/)
- [Is Spec-Driven Development Just for Show?](/en/ai/sdd-discuss/)
- [Why a Doc Framework Became My Delivery Backbone](/en/ai/oink-intro2/)
- [After The Mythical Man-Month: How Far Can a One-Person Database Company Go?](/ai/thu-opc-talk/) (in Chinese)
- [Oink: Build Modern Websites with Markdown](/en/ai/oink-intro/)
- [The Three Data Standards of the AI Era: PostgreSQL, S3, and Markdown](/en/db/pg-s3-md/)
- [Go or Rust? Who Wins the AI Coding Meta](/en/ai/rust-go/)
- [Anthropic Finally Became Everything Developers Hate](/en/ai/fuck-anthropic/)
- [The Computational Nature of the Universe: If You Were Its Architect](/en/ai/cosmos/)
- [GPT Astra 6.3: The Big One Really Is Here](/en/ai/astra-63-shock/)
{.cards .td-cards-list}
