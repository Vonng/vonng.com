---
title: "Go or Rust? Who Wins the AI Coding Meta"
date: 2026-12-09
authors: [vonng]
summary: >
  Should AI coding agents write Go or Rust? Now that the bottleneck has shifted from writing fast to verifying reliably, Rust bets on front-loaded compile-time checks while Go bets on rapid runtime test loops. No single language sweeps the AI meta; runtime boundaries decide which workstation an agent gets.
tags: [AI, Agent, Software Engineering, Commentary]
---

Should AI write code in Go or Rust? Since the middle of last year, what used to be an old-fashioned religious war over syntax has turned into a much sharper engineering debate: which language is the best host for AI coding agents?

In one corner, Microsoft ported the entire TypeScript compiler to Go, delivering a 10x build speedup in [TypeScript 7](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/), and Google published an [essay](https://developers.googleblog.com/en/why-go-is-an-ideal-language-for-ai-assisted-software-engineering/) in August arguing that Go is purpose-built for AI-assisted software engineering. In the other corner, Bun's creator spun up dozens of parallel Claude sessions and [ported over 500,000 lines of Zig to Rust](https://bun.com/blog/bun-in-rust) in just 11 days, while GitHub used Copilot to [rewrite Copilot's own runtime into more than 800,000 lines of Rust](https://github.blog/ai-and-ml/migrating-the-github-copilot-runtime-to-rust-using-copilot/).

```gallery
![Microsoft announces native Go port of TypeScript 7 with 10x faster builds](shot-ts7-go.webp) # TypeScript 7: full compiler port to Go yields a 10x build speedup
![Google Developers blog post arguing why Go is ideal for AI-assisted software engineering](shot-google-go-ai.webp) # Google Developers: why Go is an ideal language for AI-assisted software engineering
![Bun creator's write-up on porting the Zig codebase to Rust in 11 days with parallel Claude sessions](shot-bun-in-rust.webp) # Bun write-up: dozens of parallel Claude sessions port 500k+ lines of Zig to Rust in 11 days
![GitHub blog post on migrating the Copilot runtime to 800k lines of Rust using Copilot](shot-copilot-rust.webp) # GitHub Copilot: rewriting its own runtime into 800k+ lines of Rust with coding agents
```

Partisans on both sides have been arguing nonstop online. From where I sit, most of that fighting misses the point. I use both languages heavily every day. The entire infrastructure toolchain around [Pigsty](https://github.com/pgsty/pigsty) is written in Go: the package manager [`pig`](https://github.com/pgsty/pig), the repo manager `sow`, the VM manager `barn`, the metrics collector [`pg_exporter`](https://github.com/pgsty/pg_exporter), and [Silo](https://github.com/pgsty/silo), the object storage fork we maintain. Step inside the PostgreSQL process, though, and the nearly one hundred `pgrx` extensions I maintain, along with the PG extensions I recently took over ([VectorChord](https://github.com/pgsty/vchord), Mooncake, and PGS3), are all written in Rust.

My take is straightforward: Go and Rust are the two biggest winners of the AI coding boom, yet neither is a universal meta pick that sweeps the board. What you actually have is a division of labor drawn by hard physical boundaries.

## The New Bottleneck: From Writing Fast to Verifying Right

Before getting into where Go and Rust diverge, look at why both of them earned a seat at the table in the first place.

For the past decade or two, dynamic languages like Python and JavaScript dominated because human keystrokes were the most expensive part of building software. Whichever language let people type less and glue components together fast had the edge. AI moved that bottleneck completely. Generating a few thousand lines of code now costs next to nothing. **Verification is the expensive part: proving that what the model cobbled together actually runs and implements the right logic.**

Systems software has always been defined by verification costs that far exceed generation costs. In the AI era, almost every non-trivial engineering project obeys that same law. Dynamic languages still feel great for a hundred-line throwaway script. Drop them into a large multi-agent codebase without static type guardrails, however, and casual type mismatches or typos planted by an AI routinely detonate at runtime, miles away from the root cause. Dynamic typing is fun for an afternoon; refactoring it is a funeral. C and C++, meanwhile, carry too much historical baggage. CMake quirks and cross-platform header tangles alone can burn half an agent's session.

That is the first shared dividend Go and Rust collect: **strong static typing paired with an out-of-the-box official toolchain.** Go ships with `go build`, `go test`, `gofmt`, and `go vet`; Rust ships with `cargo`, `clippy`, and `rustfmt`. Projects do not have to stitch together bespoke build tooling before an agent can run a deterministic feedback loop. In last year's GitHub [Octoverse](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/) report, TypeScript overtook both Python and JavaScript to claim the top spot on GitHub for the exact same reason: AI is pushing the entire software industry onto strongly typed ground.

![GitHub Octoverse annual report showing AI pushing TypeScript past Python and JavaScript to #1](shot-octoverse-ts.webp)
{caption="GitHub Octoverse: AI and coding agents are pushing the entire software industry toward statically typed languages"}

## Compute vs. Guardrails: Two Opposing Bets on Verification

If nobody wants to read hundreds of thousands of lines of AI-generated code line by line, how does an automated pipeline verify that an agent's output actually holds up? Engineering gives you two gates: **Gate 1 is compile-time static checking; Gate 2 is live runtime testing.**

The core difference between Go and Rust is which gate gets most of their chips:

- **Rust bets heavily on Gate 1, front-loading verification into compile time.** Strict ownership rules, borrow checking, and exhaustive pattern matching catch null pointers, out-of-bounds memory access, data races, and unhandled branches before the program ever executes, while detailed compiler diagnostics coach the agent on how to fix them. OpenAI president Greg Brockman [has called](https://www.infoq.com/presentations/rust-ai-symposium-agent-client-protocol/) Rust an ideal language for agents on this premise: once it compiles, it usually works.
- **Go bets heavily on Gate 2, maximizing runtime test-loop velocity.** Go keeps its type system plain, trading type-level expressiveness for flat code structure and sub-second build-and-test cycles. People often assume Go's austere syntax and single idiomatic style exist mainly to help human reviewers. In reality, the biggest beneficiary is **the agent itself**. Coding agents spend most of their context window reading existing code and fixing bugs. Because Go has no macro expansion or hidden control flow, the code reads straight down the page; an AI searching and patching across files rarely gets tangled up. Right behind that, `go build` and `go test -race` run in a blink, flushing out bugs through rapid live execution. And if a production failure eventually forces a human on call to step in, a quick scan is enough to trace the data flow rather than confronting an unmaintainable mudslide of AI code that nobody dares touch.

![Two verification gates for AI coding agents comparing Rust's front-loaded compile-time checks with Go's rapid runtime test loop](verification-gates-en.webp)
{caption="Two opposing verification bets: Rust front-loads static checks at compile time; Go maximizes live test-loop velocity at runtime"}

Taken purely as a pitch, Rust's "if it compiles, it works" story sounds much sexier. After all, the two biggest barriers that held Rust back in the past, its steep learning curve and scarce hiring pool, are the exact friction AI flattens best. In the early days of TiKV, PingCAP had to give new hires [a full month](https://pingcap.com/blog/deep-dive-into-tikv) just to wrestle with the Rust compiler; now AI handles all of that grunt work. Some people have grown optimistic enough to think human review is obsolete altogether once `rustc` stands guard. After migrating Bun to Rust, its creator predicted open-source projects would move toward [rejecting human contributions](https://theregister.com/software/2026/05/05/anthrophics-bun-team-trials-port-from-zig-to-rust/5222094), only for Zig's creator to fire back that unreviewed AI ports like that are ["garbage"](https://www.theregister.com/a/5270743).

Why is blind faith in "compiles equals correct" a trap? Anyone who has run a fleet of background agents on a real engineering pipeline eventually hits a cold wall of physics: **type-correct does not mean logic-correct, and the moment you enter dynamic testing, compile and link speeds throttle your verification throughput.**

The [PGEXT](https://pgext.cloud) repository I maintain packages over 600 PostgreSQL extensions: several hundred in C, plus several dozen Rust extensions built in recent years. Run clean release builds across our build farm (with LTO enabled across multiple PostgreSQL major versions) and the contrast is brutal. A typical C extension compiles in a couple hundred milliseconds. A Rust extension routinely takes 10 to 20 minutes. In the time it takes to compile a single Rust extension, you can build more than a hundred C extensions end to end. Go sits at the other extreme: rebuilding a full object storage server on the scale of Silo takes just a few seconds after an edit, and ordinary CLI tools finish almost instantly.

![PGEXT.CLOUD PostgreSQL extension catalog showing 2,930 cataloged extensions and 632 packaged C and Rust extensions across a multi-version build matrix](shot-pgext-cloud-en.webp)
{caption="PGEXT.CLOUD, the extension repository I maintain: packaging 632 C and Rust extensions across 16 Linux targets and 5 PostgreSQL major versions"}

Seasoned Rust developers will point out that full LTO packaging is a release artifact, whereas an agent's inner loop runs incremental `cargo check` and gets an answer in seconds. That is true, up to the halfway mark. **Rust's real bottleneck is fast `check`, slow `test`.**

Type and borrow checking are fast, yet they only guarantee memory safety and data-race freedom. **They cannot tell whether you and the AI misread the business requirements.** Miss a rule in a state machine or miscalculate a boundary offset, and the compiler gives you a green light anyway. Verifying business logic always comes down to Gate 2: running tests.

Once you run tests, Rust cannot avoid code generation and heavy linking (and for `pgrx` extensions, booting a Postgres instance for integration tests), exposing its build latency right away. For one human sitting in front of an IDE, waiting 0.5 seconds versus 20 seconds barely amounts to a sip of water. When a dozen agents are running parallel edit–compile–test–read-error–patch loops in the background, **compile and link latency stops being a developer-experience metric and becomes a compute-turnover metric.**

Go polices Gate 1 loosely, then tears through dozens of edge-case test runs every minute. Rust polices Gate 1 tightly with pinpoint error messages, yet once it stalls on linking and integration tests, the entire agent cluster sits idle, burning compute and money.

```echarts {height="290px"}
tooltip:
  trigger: axis
  axisPointer:
    type: shadow
  formatter: "{b}: ~{c} s"
grid:
  left: 16
  right: 48
  top: 24
  bottom: 28
  containLabel: true
xAxis:
  type: log
  min: 0.1
  max: 2000
  logBase: 10
  name: "Duration (seconds, log scale)"
  nameLocation: middle
  nameGap: 22
yAxis:
  type: category
  inverse: true
  data:
    - "Standard PG C extension build"
    - "Go CLI build (pig / sow)"
    - "Go object store rebuild (Silo)"
    - "Rust incremental check (cargo check)"
    - "Rust link & integration test (cargo test / pgrx)"
    - "PGEXT Rust extension clean release build (LTO)"
series:
  - name: "Typical Duration"
    type: bar
    barWidth: 20
    label:
      show: true
      position: right
      formatter: "{c} s"
    data:
      - value: 0.2
        itemStyle:
          color: "#64748b"
      - value: 0.8
        itemStyle:
          color: "#0284c7"
      - value: 3
        itemStyle:
          color: "#0284c7"
      - value: 4
        itemStyle:
          color: "#f59e0b"
      - value: 60
        itemStyle:
          color: "#ea580c"
      - value: 900
        itemStyle:
          color: "#be123c"
```

Both tracks also carry AI failure modes that no compiler can catch:

- **Go's hazard is shallow static guardrails.** With no algebraic data types (sum types) or exhaustive matching, unhandled states that should fail at compile time slip through to runtime. An AI coding at full speed will easily skip a `nil` check, forget to thread a `context` through, or leak a goroutine in the background. Any path missed by dynamic tests ships to production as a hidden landmine.
- **Rust's hazard is how desperately an AI will contort code just to appease the borrow checker.** Hit a tangled lifetime error and models love wrapping types in `Arc<Mutex<T>>` and scattering `.clone()` calls everywhere, turning a clean design into line noise that even the next agent turn struggles to read. Worse yet is dropping a synchronous blocking call inside an async `tokio` function: the compiler says nothing at all, and under production load it locks up the event loop.

Late last year, Cheng Huang shared a [case study](https://zfhuang99.github.io/rust/claude%20code/codex/contracts/spec-driven%20development/2025/12/01/rust-with-ai.html) on using AI to rewrite RSL, Azure's Multi-Paxos consensus library, producing over 100,000 lines of Rust in about six weeks and lifting throughput from 23,000 to 300,000 operations per second. Plenty of people held it up as proof of `rustc`'s magic, yet his postmortem tells a more sober story: what caught the fatal Paxos safety bugs was not `rustc`, but explicit pre- and post-condition contracts written ahead of time and the property-based tests generated from them. Neither strict static checks nor fast dynamic test loops can replace explicit domain contracts and solid test coverage.

![Cheng Huang's postmortem on rewriting Azure's Multi-Paxos consensus library RSL into 100k lines of Rust using AI and code contracts](shot-rsl-paxos.webp)
{caption="Cheng Huang's 100k-line Rust consensus rewrite: fatal Paxos safety bugs were caught by code contracts and property-based tests, not rustc"}

## The Physical Fault Line: Can Your Code Carry a Runtime?

If each language has real superpowers and real blind spots, where do you draw the line? A common rule of thumb says applications and control planes belong to Go, while low-level systems and data planes belong to Rust. TiDB is often cited as the textbook example.

Look closer at TiDB, though, and you find a more accurate boundary. TiDB's SQL parser and distributed execution engine sit right on the data path, and they are written in Go. Only TiKV, the bottom-layer key-value store, is written in Rust. Read PingCAP's late-2015 [architecture notes](https://www.pingcap.com/blog/why-choose-rust-to-develop-tikv/) and the rationale is disarmingly direct: Go was the language the team knew best and preferred most. After evaluating pure Go, `Go + cgo`, C++11, and Rust, they gritted their teeth and picked an early-stage Rust anyway. Pure Go had no competitive LSM-tree engine, and calling C++ RocksDB at high frequency over `cgo` incurred too much cross-language boundary overhead.

![PingCAP engineering blog post on why they chose Rust for TiKV despite favoring Go](shot-tikv-rust.webp)
{caption="PingCAP's TiKV decision record: Go stayed in the SQL engine above, while the storage engine adopted Rust to avoid cgo boundary overhead"}

That makes the real fault line clear: **can your code afford to carry its own runtime (garbage collector plus goroutine scheduler), and does it need zero-overhead coexistence with C?**

PostgreSQL puts this law on full display. A Postgres extension must live directly inside Postgres's C host process, allocate memory through Postgres's `MemoryContext`, and follow its multi-process architecture, signal handling, and `longjmp`-style error handling. Forcing Go's garbage collector and GMP scheduler into that C process causes friction everywhere; nobody runs that setup in production. Inside the Postgres process, aside from traditional C, Rust is the only viable modern option. When GitHub migrated the Copilot runtime to Rust, one explicit driver was the same FFI boundary: sharing a single native core across six language SDKs (C#, TypeScript, Python, Go, Java, and Rust).

Cut across the PostgreSQL ecosystem along this line and the map divides cleanly:

| Ecosystem Position | Representative Projects | Primary Language | Reason |
| --- | --- | --- | --- |
| Outside the PG process (control plane, backup, HA, monitoring, CLIs) | [WAL-G](https://github.com/wal-g/wal-g), [etcd](https://github.com/etcd-io/etcd), [vip-manager](https://github.com/cybertec-postgresql/vip-manager), [pg_exporter](https://github.com/pgsty/pg_exporter), Pigsty toolchain | Go | Standalone processes carry a GC effortlessly and reap full concurrent networking and delivery dividends |
| Data-path proxies (connection poolers, sharding gateways) | [PgCat](https://github.com/postgresml/pgcat), [PgDog](https://github.com/pgdogdev/pgdog) | Rust | Tail-latency critical; avoids periodic GC pause interference |
| Inside the PG process (extensions, storage, indexing) | [PostGIS](https://postgis.net), [pgvector](https://github.com/pgvector/pgvector); [VectorChord](https://github.com/pgsty/vchord), [pg_search](https://github.com/paradedb/paradedb) | C / Rust | Must coexist with Postgres's C process and `MemoryContext` at zero overhead |
{.wide caption="Language map of the PostgreSQL ecosystem divided by runtime boundaries"}

![Diagram showing PostgreSQL and distributed systems divided by runtime and C FFI boundaries](runtime-boundary-en.webp)
{caption="The physical fault line: standalone processes that can carry a GC and scheduler are Go's home turf; tail-latency hot paths and C host processes belong to Rust and C"}

Apply that same line to the blockbuster AI migrations of the past year: Bun moved from Zig to Rust, the Copilot runtime and Codex CLI moved over from Node.js, and a Microsoft research project is exploring AI-driven migration of legacy C and C++ codebases [to Rust](https://www.theregister.com/2025/12/24/microsoft_rust_codebase_migration). **Not one of them migrated off Go.** Even the rare older Go-to-Rust migrations, such as Discord's [Read States](https://discord.com/blog/why-discord-is-switching-from-go-to-rust) service, happened because GC pauses on a hot cache path were causing latency spikes every few minutes—still the exact same line.

The territory Rust is actually taking over used to belong to C, C++, and Zig, supplemented by command-line tools fleeing heavy Node.js or Python distributions. Rust and Go are not fighting over the same trench.

To put it bluntly: people online chant "Rewrite It in Rust" every day, yet **how much low-level systems software does the world actually need written?** Code that genuinely must strip out garbage collection and wrestle raw C memory layouts makes up a tiny slice of the software industry. Replacing Ubuntu's `sudo` and `coreutils` with Rust rewrites generated plenty of noise and changed very little in practice. Most engineering systems have no reason to fight the borrow checker every day just to save a sliver of GC latency that was never their bottleneck. All of that territory is Go's home turf.

## Ecosystem and Delivery: Why Go Wins Wherever a Runtime Fits

Once you step outside that narrow zero-runtime zone and return to standalone services, control planes, and infrastructure tooling—the vast majority of real projects—I always reach for Go first on a new repo. Beyond fast compile-and-test cycles, Go has two advantages that the AI era magnifies enormously: **ecosystem convergence** and **its delivery model**.

Start with the ecosystem. When judging how productive a language is for real work, syntax aesthetics come dead last; library quality decides life or death. Go's standard library is rock-solid. Production-grade HTTP, JSON, TLS, and concurrency primitives come built in, so you can assemble a dependable service without pulling a single third-party package. Core community libraries have also converged tightly: when talking to Postgres, [`pgx`](https://github.com/jackc/pgx) is the single de facto choice.

Rust, by contrast, keeps its standard library tiny by design. Building a routine backend service begins by pulling an entire dependency tree around `tokio`, `serde`, and `axum`. Because no async runtime lives in the standard library, synchronous and asynchronous ecosystems coexist uneasily, and many critical crates remain on `0.x` for years with macros and trait bounds shifting between releases. I have heard tison complain more than once that even basic Rust Postgres drivers were rough enough that he ended up maintaining a patched fork himself.

When humans wrote every line by hand, ecosystem fragmentation was mostly an annoyance while reading docs. In the AI era, **a convergent standard library is zero-hallucination infrastructure.** Code generation depends heavily on how stable a model's training corpus stays over time. Backed by more than a decade of the Go 1 compatibility promise, networking and concurrency code written straight from a model's weights usually works on the first run. Your context window stays clean, and you avoid the supply-chain poisoning risk of an agent pulling in obscure, outdated packages. Against a dependency tree with heavy version drift, stale patterns in the model's weights constantly slam into changed trait bounds.

Now look at delivery. Development is only the first half of software engineering; operations is the second half, **and AI agents are much worse at ops than they are at writing code.**

Rust can compile down to a single binary too (`ripgrep` and `uv` ship this way), right up until your project pulls in a `-sys` C binding crate like OpenSSL, or needs cross-compilation across architectures and older Linux distros, where `glibc` symbol versions and `musl` static-linking quirks turn into a tar pit. Just getting target linkers and toolchains configured can eat half a day. In Go, setting `CGO_ENABLED=0` with `GOOS` and `GOARCH` emits a pure static binary with zero host-library dependencies in a single command. Drop it onto a decade-old Linux server or a minimal container and it runs on the spot.

Agents are increasingly taking over the entire end-to-end loop: compiling, distributing, and booting binaries inside sandboxes for verification. Simpler artifacts mean fewer environment failures and a higher end-to-end pass rate for the agent. Across the operational half of the job, that blunt reliability is worth more than any zero-cost abstraction.

![Six-axis engineering scorecard comparing Go and Rust as AI agent workstations alongside 2025–2026 industry language migration flows](agent-workstation-compare-en.webp)
{caption="Agent workstation scorecard: an end-to-end comparison across code navigation, compile guardrails, test turnover, zero-hallucination stdlib, and static binary delivery"}

## More Than a Tool: When Languages Become Agent Workstations

Zoom out far enough, and both Go and Rust are pre-AI compromises built around human typing and reading. Go gave up too much type expressiveness to keep code easy for humans to scan; Rust dragged plenty of ordinary applications into an ownership bog just to avoid a garbage collector. Earlier this year, Flask creator Armin Ronacher wrote [A Language For Agents](https://lucumr.pocoo.org/2026/2/9/a-language-for-agents/), listing what an agent-friendly language ought to have: explicit types, errors returned as values rather than thrown as exceptions, greppable structure, local reasoning, and minimal macros. Extrapolate along that line, and a language designed from scratch for "humans define the contracts, AI fills in the implementation" would probably look like either a trimmed-down Rust with GC and builds that finish in seconds, or an upgraded Go with algebraic data types and built-in contracts.

![Screenshot of Flask creator Armin Ronacher's blog post A Language For Agents](shot-armin-agents.webp)
{caption="Armin Ronacher's A Language For Agents: explicit types, value-based errors, greppability, and minimal macros point the way for agent-oriented language design"}

Until that purpose-built language shows up, fighting holy wars on behalf of existing languages makes very little sense.

More than ten years ago, I used to relish programming-language debates myself. I tried just about every mainstream and niche language around and settled on Go as my favorite, writing several Go SDKs and plenty of internal tools during my early years at Alibaba. One day, while talking language preferences with a senior colleague, he offered me a four-character phrase from Confucius's *Analects*: **"The accomplished person is not a mere utensil"** (*junzi bu qi*, meaning an engineer shouldn't be defined by a single-purpose tool). "You're not writing a database kernel," he said. "What real difference does it make whether you use C++, Java, or Python? When all is said and done, aren't you just connecting to a database and slinging SQL for CRUD anyway?"

I chewed on that for a while and realized he was right. My enthusiasm for language wars faded out for good. I still favor Go, though strictly as a practical preference rather than a religion.

Today, that old Confucian line has gained a new twist.

Why did programmers treat languages like religions in the past? Because human brain bandwidth is limited. Mastering a language and its ecosystem cost years of your career; with sunk costs that high, turning your livelihood into a faith was the only way to justify the hair you lost along the way. AI just drove the marginal cost of switching languages through the floor. One person directing a squad of agents can rewrite half a million lines of systems code in another language in eleven days; Microsoft ported the entire TypeScript compiler to Go in a little over a year. When switching is that affordable, welding a language onto your forehead as an identity badge becomes a joke.

Programmers love quoting Wittgenstein—"The limits of my language mean the limits of my world"—to defend their language of choice. In the AI era, that quote fits coding agents much better than humans: **languages matter less to people now, and far more to AI, because a language has turned from an instrument of human expression into an agent's workstation.** Compile speed, diagnostic precision, and standard-library stability directly set an agent's yield rate and your compute bill at that station.

Once you see it in those terms, arguing over which language is more noble looks comical. Translated plainly for today, *not being a mere tool* means one thing: **the agent is the tool now, so stop fighting it for the micro-level steering wheel.**

![An architect on an upper terrace holding contract blueprints, overlooking AI agent robots working at blue control-plane workstations and orange precision-gear workstations above a database foundation](agent-workstations.webp)
{caption="More than a tool: humans set the contracts and assign Go and Rust workstations by physical boundaries, while the database anchors state and order below"}

In an era when 500,000 lines of code can be regenerated in a new language inside two weeks, code itself has gone from a family heirloom to a consumable. Let Go move fast wherever a runtime fits, and let Rust fight at close quarters wherever zero-runtime C coexistence is required. What syntactic skin sits on the outside no longer matters much. Strip away that regenerable layer of application logic, and what still holds everything up underneath are tight test contracts, along with the state and SQL sitting quietly inside the database.

So who actually wins the AI meta? Not Go, and not Rust. The real winners are the clear-headed engineers willing to put down their favorite hammer and assign agent workstations according to physical laws—and, at the bottom of the stack, the database still keeping state and order intact for humans and AIs alike.
