---
title: "Go 还是 Rust？AI 时代谁是版本之子"
date: 2026-12-09
authors: [vonng]
summary: >
  AI 写代码该用 Go 还是 Rust？当瓶颈从“写得快”变成“验得准”，Rust 押注编译期前置拦截，Go 押注极速动态闭环。AI 时代没有通吃的版本之子，只有运行时物理边界决定的工位分工。
tags: [AI, Agent, 软件工程, 技术评论]
---

AI 写代码该用 Go 还是 Rust？从去年年中到现在，这个话题已经从早年的语法宗教战争，彻底演变成了“谁才是 AI Coding Agent 的最佳宿主语言”之争。

一边是微软把 TypeScript 编译器整个移植到 Go，[TypeScript 7](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) 拿到了十倍构建提速，Google 官方在 8 月专门发了篇[长文](https://developers.googleblog.com/en/why-go-is-an-ideal-language-for-ai-assisted-software-engineering/)，论证 Go 是 AI 辅助软件工程的理想语言；另一边是 Bun 创始人拉起几十路并行的 Claude，只花 11 天就把五十多万行 Zig 代码[搬到了 Rust](https://bun.com/blog/bun-in-rust)，GitHub 也用 Copilot 把 Copilot 自己的运行时[改写成了 80 多万行 Rust](https://github.blog/ai-and-ml/migrating-the-github-copilot-runtime-to-rust-using-copilot/)。

```gallery
![微软官方宣布 TypeScript 7 原生移植至 Go，获得 10 倍构建提速](shot-ts7-go.webp) # TypeScript 7：编译器整体迁往 Go，全量构建提速 10 倍
![Google 开发者官方博客论证 Go 是 AI 辅助软件工程的理想语言](shot-google-go-ai.webp) # Google 官方长文：为什么 Go 是 AI 辅助软件工程的理想语言
![Bun 创始人复盘用并行 Claude 在 11 天内将 Zig 代码库迁往 Rust](shot-bun-in-rust.webp) # Bun 复盘：几十路并行 Claude，11 天把五十多万行 Zig 搬到 Rust
![GitHub 官方博客复盘借助 Copilot 将运行时改写为 80 万行 Rust](shot-copilot-rust.webp) # GitHub Copilot：用 Agent 把自身运行时改写成 80 多万行 Rust
```

两派支持者在社区里吵得不可开交。但在老冯看来，吵得实在有点多余。我自己两边都重度用。[Pigsty](https://github.com/pgsty/pigsty) 周边那一整套基础设施工具链——包管理器 [`pig`](https://github.com/pgsty/pig)、仓库管理器 `sow`、虚拟机管理器 `barn`、监控采集器 [`pg_exporter`](https://github.com/pgsty/pg_exporter)，再加上我们维护的对象存储分支 [Silo](https://github.com/pgsty/silo)，清一色全是 Go；但一进到 PostgreSQL 内部，我自己维护的近一百个 pgrx 扩展，以及最近接盘维护的 PG 扩展 [VectorChord](https://github.com/pgsty/vchord)，Mooncake，PGS3，用的也全是 Rust。

我自己的感觉是：Go 和 Rust 都是这波 AI 编程红利里最大的赢家，但 AI 时代没有通吃的版本之子，只有物理边界决定的分工。

## 瓶颈转移：从“写得快”到“验得准”

聊分歧之前，先看它们为什么能一块儿上桌。

过去十几年动态语言（Python、JavaScript）大行其道，是因为那时候人敲代码是最贵的环节，谁写得快、胶水粘得顺手，谁就占便宜。AI 把这个瓶颈彻底挪了位置：现在生成几千行代码几乎不要钱，**贵的是验证——怎么确认 AI 糊出来的东西真能跑、逻辑真没错。**

基础软件就是验证成本远远超过生成成本的软件。到了 AI 时代，几乎所有稍具规模的工程都变成了这个逻辑。动态语言写个百来行的一次性脚本确实爽，可一旦放进多 Agent 协作的大工程，没有静态类型护栏，AI 随手埋下的类型错误和拼写错误，往往要在运行时、离根因十万八千里的地方才炸出来。动态类型一时爽，代码重构火葬场。C/C++ 则历史包袱太重，光是 CMake 和跨平台头文件，就够 Agent 折腾半天。

Go 和 Rust 吃到的第一份共同红利就在这儿：**静态强类型，加上开箱即用的官方工具链。** Go 有 `go build`、`go test`、`gofmt`、`go vet`，Rust 有 `cargo`、`clippy`、`rustfmt`，不用每个项目自己东拼西凑，Agent 拿过来就能跑通确定性的反馈闭环。GitHub 去年的 [Octoverse](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/) 里，TypeScript 反超 Python 和 JavaScript 登顶，也是同一个趋势：AI 正在把整个软件工业往强类型的岸上推。

![GitHub Octoverse 年度报告：AI 推动 TypeScript 反超 Python 与 JavaScript 登顶第一](shot-octoverse-ts.webp)
{caption="GitHub Octoverse 报告：AI 与智能体浪潮正把整个软件工业推向静态强类型语言"}

## 算力与护栏：两种相反的验证押注

既然没人愿意逐行去审几十万行 AI 代码，那在自动化流水线里，怎么确认 Agent 写出来的东西靠谱？工程上无非两道关口：**第一道是编译期的静态检查，第二道是跑起来的动态测试。**

Go 和 Rust 的核心差异，就是把筹码压在了不同的关口上：

- **Rust 重仓第一道关，走的是“编译期前置拦截”路线。** 靠严苛的所有权、借用检查和穷尽模式匹配，把空指针、内存越界、并发数据竞争和未处理的分支，尽可能在代码运行前就死死按在编译期，再靠保姆级的编译器报错教 Agent 怎么改。OpenAI 总裁 Greg Brockman 就[说过](https://www.infoq.com/presentations/rust-ai-symposium-agent-client-protocol/) Rust 是 Agent 的完美语言：只要编译能过，基本就八九不离十。
- **Go 重仓第二道关，走的是“极速动态闭环”路线。** Go 在类型系统上没搞太多花活，换来的是极简扁平的代码结构和秒级的构建测试速度。很多人以为 Go 语法克制、写法唯一只是为了方便人类审代码，其实它最大的受益者是 **Agent 自己**——Agent 干活大半的上下文花在读旧代码和改 Bug 上，Go 没有宏展开和隐式控制流，代码平铺直叙，AI 跨文件检索和改写时极少把自己绕晕；紧接着 `go build` 和 `go test -race` 抬手就来，直接靠高频的真机实测把问题撞出来。就算真出了线上故障需要人下场兜底，扫一眼也能看穿数据流，不至于面对一坨没人敢动的“AI 泥石流”。

![AI Coding Agent 的两道验证关口：Rust 编译期前置拦截与 Go 极速动态闭环对比示意图](verification-gates.webp)
{caption="两道验证关口的相反押注：Rust 重仓编译期静态拦截，Go 重仓运行期极速测试闭环"}

单听故事，Rust 那套 “编译过就稳了” 显然更性感。毕竟 Rust 过去最大的两座大山——学习曲线陡、招人难——恰好是 AI 最擅长抹平的。PingCAP 当年要让新人先[花一个月](https://pingcap.com/blog/deep-dive-into-tikv)跟 Rust 编译器搏斗，现在这份苦力活被 AI 全包了。甚至有人乐观到觉得有了 `rustc` 把关，人类连看都不用看：Bun 的作者在迁完 Rust 后就放言开源项目以后会走向[“不接受人类贡献”](https://theregister.com/software/2026/05/05/anthrophics-bun-team-trials-port-from-zig-to-rust/5222094)，结果转头就被 Zig 的作者痛骂这种未经审视的 AI 移植是[“垃圾”](https://www.theregister.com/a/5270743)。

为什么不能迷信“编译即正确”？只要你真在后台挂过一队 Agent 跑研发流水线，就会撞上一堵冷酷的物理墙：**类型正确不等于逻辑正确；一旦进入动态测试关，编译和链接速度就直接卡死了验证吞吐。**

老冯维护的 [PGEXT](https://pgext.cloud) 扩展仓库打包了六百多个 PostgreSQL 扩展，几百个 C 扩展，外加大几十个近年冒出来的 Rust 扩展。放到构建农场里跑干净的发行构建（开 LTO、跨多个 PG 大版本），对比极其惨烈：一个普通 C 扩展百来毫秒就编完，一个 Rust 扩展动辄十几二十分钟。编一个 Rust 扩展的工夫，够把上百个 C 扩展全编一轮。反观 Go，Silo 这种完整对象存储体量的项目，改完代码重新构建也就几秒钟，普通 CLI 小工具更是秒出。

![PGEXT.CLOUD 扩展仓库：收录 2,930 个 PG 扩展、打包 632 个 C 与 Rust 扩展的跨版本构建矩阵](shot-pgext-cloud.webp)
{caption="老冯维护的 PGEXT.CLOUD 扩展仓库：横跨 16 个 Linux 目标与 5 个 PG 大版本打包 632 个 C 与 Rust 扩展"}

熟悉 Rust 的朋友肯定会说：那是全量打包，Agent 日常开发跑的是增量 `cargo check`，几秒钟就回来了。这话没错，但只说了上半截——**Rust 真正的痛点是 `check` 快、`test` 慢。**

编译器那套类型和借用检查确实快，可它只能保证内存安全和没有数据竞争，**管不了你和 AI 有没有把业务需求理解歪**。状态机漏了业务规则、边界条件算错了偏移量，编译器照样一路绿灯。业务逻辑对不对，最终一个都逃不掉，全得过第二道关——跑测试。

而一进测试环节，Rust 就绕不开代码生成和重度链接（写 `pgrx` 扩展还得拉起 PG 实例跑集成测试），慢的短板立刻暴露。一个人在 IDE 前写代码，编译等 0.5 秒还是 20 秒，无非是喝口水的差别；可当后台挂着十几个 Agent 跑“修改—编译—测试—读报错—再修改”的闭环时，**编译与链接延迟就从“开发者体验指标”变成了“算力周转率指标”**。

Go 在第一道关管得宽，但一分钟能把几十组边界测试跑个底朝天；Rust 在第一道关卡得严、报错指路准，可一旦卡在链接和集成测试上，整个 Agent 集群只能干等着空转烧钱。

```echarts {height="290px"}
tooltip:
  trigger: axis
  axisPointer:
    type: shadow
  formatter: "{b}：约 {c} 秒"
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
  name: 耗时（秒，对数刻度）
  nameLocation: middle
  nameGap: 22
yAxis:
  type: category
  inverse: true
  data:
    - "PG 普通 C 扩展编译"
    - "Go CLI 工具构建 (pig / sow)"
    - "Go 对象存储重编 (Silo)"
    - "Rust 增量检查 (cargo check)"
    - "Rust 链接与集成跑测 (cargo test / pgrx)"
    - "PGEXT Rust 扩展全量发行构建 (LTO)"
series:
  - name: 典型耗时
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

更何况，两条路线各自都有编译器兜不住的“AI 雷区”：

- **Go 的隐患是静态护栏太矮**：没有代数数据类型（Sum Type）和穷尽匹配，不少本该在编译期拦住的状态漏判滑到了运行时；AI 写顺了手很容易漏掉 `nil` 检查、忘传 `context`，或者搞出隐蔽的 goroutine 泄漏——只要动态测试没覆盖到，雷就留到了线上。
- **Rust 的隐患是 AI 为了讨好编译器会走火入魔**：一撞上复杂的生命周期报错，AI 最爱满地乱套 `Arc<Mutex<T>>`、到处 `.clone()`，把本该清爽的结构堆成天书，下一轮连 Agent 自己读起来都费劲；更致命的是在 `tokio` 的异步函数里塞进同步阻塞调用——编译器一个字都不报，一上线直接卡死事件循环。

Cheng Huang 去年底分享过一个[实战](https://zfhuang99.github.io/rust/claude%20code/codex/contracts/spec-driven%20development/2025/12/01/rust-with-ai.html)：用 AI 重写 Azure 的 Multi-Paxos 共识库 RSL，六周左右写了十几万行 Rust，吞吐从每秒 2.3 万次提到 30 万次。很多人拿这事吹 Rust 编译器，但细看复盘就会发现，帮他抓住致命 Paxos 安全性 Bug 的不是 `rustc`，而是让模型预先写好的前置/后置契约（Contracts），以及由契约自动生成的属性测试。说到底，不管是严苛的静态检查还是飞快的动态跑测，谁也替代不了明确的业务契约和扎实的测试覆盖。

![Cheng Huang 复盘用 AI 与代码契约重写 10 万行 Rust 版 Azure Multi-Paxos 共识库 RSL](shot-rsl-paxos.webp)
{caption="Cheng Huang 的 10 万行 Rust 共识库实战：真正揪出致命 Paxos 安全性 Bug 的不是 rustc，而是代码契约与属性测试"}

## 物理分界线：能不能背着运行时

既然两边各有神通、各有死穴，该怎么选？有条粗略的经验法则：应用和控制面是 Go 的天下，底层和数据面是 Rust 的天下。TiDB 就是很有代表性的例子。

但细抠 TiDB，会看到一条更准的线。TiDB 的 SQL 解析和执行同样在数据路径上，用的照样是 Go；只有最底层的 KV 存储 TiKV 是 Rust 写的。翻回 2015 年底 PingCAP 的[选型记录](https://www.pingcap.com/blog/why-choose-rust-to-develop-tikv/)，原因很直白：团队最熟、最偏爱的就是 Go，权衡了纯 Go、`Go + cgo`、C++11 和 Rust 之后，还是咬牙选了当时尚早期的 Rust。纯 Go 生态里没有能打的 LSM-Tree 实现，而用 `cgo` 高频调用 C++ 的 RocksDB，跨语言边界的开销又扛不住。

![PingCAP 工程博客：为什么在偏爱 Go 的前提下仍然选择 Rust 开发底层存储引擎 TiKV](shot-tikv-rust.webp)
{caption="PingCAP 当年的 TiKV 选型记录：上层 SQL 引擎继续用 Go，最底层 KV 存储为避开 cgo 跨语言开销而咬牙选了 Rust"}

这条线就清楚了：**你的代码能不能背着一个自己的运行时（GC 加协程调度器），需不需要和 C 的世界零开销共处。**

PostgreSQL 把这条定律演绎得淋漓尽致。PG 扩展得直接活在 Postgres 的 C 进程里，老老实实用 PG 的 `MemoryContext`，跟着它的多进程模型、信号机制和 `longjmp` 式的错误处理走。Go 背着垃圾回收器和 GMP 调度器，硬塞进去也是处处排异，没人会在生产里这么干。所以在 PG 进程内部，除了传统的 C，Rust 是唯一的现代选项。GitHub 把 Copilot 运行时迁到 Rust，一个明确的诉求也是通过 FFI，让 C#、TypeScript、Python、Go、Java、Rust 六种 SDK 共用同一个内核。

按这条线一刀切下去，PG 生态的版图泾渭分明：

| 生态位置 | 代表项目 | 主力语言 | 原因 |
| --- | --- | --- | --- |
| PG 进程外围（管控、备份、高可用、监控、CLI） | [WAL-G](https://github.com/wal-g/wal-g)、[etcd](https://github.com/etcd-io/etcd)、[vip-manager](https://github.com/cybertec-postgresql/vip-manager)、[pg_exporter](https://github.com/pgsty/pg_exporter)、Pigsty 工具链 | Go | 独立进程，背着 GC 毫无压力，吃满并发网络与交付红利 |
| 数据通路代理（连接池、分片网关） | [PgCat](https://github.com/postgresml/pgcat)、[PgDog](https://github.com/pgdogdev/pgdog) | Rust | 对尾延迟极敏感，不想受 GC 停顿干扰 |
| PG 进程内部（扩展、存储与索引） | [PostGIS](https://postgis.net)、[pgvector](https://github.com/pgvector/pgvector)；[VectorChord](https://github.com/pgsty/vchord)、[pg_search](https://github.com/paradedb/paradedb) | C / Rust | 必须和 PG 的 C 进程与 `MemoryContext` 零开销共生 |
{.wide caption="PostgreSQL 生态按运行时边界切分的语言版图"}

![PostgreSQL 与分布式系统按运行时与 C FFI 边界切分的语言版图示意图](runtime-boundary.webp)
{caption="物理分界线：独立进程能背 GC 与调度器的地方是 Go 主场；尾延迟热路径与 C 进程内部则是 Rust 与 C 的领地"}

拿这条线回头看今年那几场轰动一时的 AI 大迁移：Bun 从 Zig 迁到 Rust，Copilot 运行时和 Codex CLI 从 Node.js 迁过来，微软有个研究项目在探索用 AI 把存量 C/C++ [迁到 Rust](https://www.theregister.com/2025/12/24/microsoft_rust_codebase_migration)——**没有一个是从 Go 迁走的。** 少数从 Go 迁去 Rust 的老案例，比如 Discord 的 [Read States](https://discord.com/blog/why-discord-is-switching-from-go-to-rust) 服务，原因恰恰是 GC 在热路径上每隔几分钟制造一次延迟尖刺——还是同一条线。

Rust 真正攻城略地抢下的，是原本属于 C、C++、Zig 的底层疆域，外加一批嫌 Node/Python 分发太重的命令行工具。它和 Go 压根儿不在同一个战壕里抢食。

说句不中听的大实话：网上天天有人喊“用 Rust 重写一切”，可**这世界上哪有那么多底层基础软件给你写？** 真正需要抠掉 GC、贴着 C 内存布局肉搏的代码，在整个软件工业里只占一小撮。给 Ubuntu 换个 Rust 版的 `sudo` 和 coreutils，热闹半天也就那么回事。绝大多数工程系统，犯不着为了省那点本就不构成瓶颈的 GC 延迟，天天跟借用检查器死磕。而这些地方，恰恰是 Go 的主场。

## 生态与交付：能背运行时的地方，为什么首选 Go

一旦跨出那片窄窄的“零运行时禁区”，回到独立服务、管控平台和基础设施工具这些占绝大多数的场景，老冯开新项目总是会优先选 Go。Go 除了编译试错快，还有两个在 AI 时代被急剧放大的杀手锏：**生态收敛度**和**交付模型**。

先说生态。一门语言好不好干活，语法美丑排在最末，真正决定生死的是库硬不硬。Go 标准库质量极高，HTTP、JSON、TLS、并发原语全是生产级，不引第三方依赖就能糊出一个相当扎实的服务；第三方核心组件也高度收敛，比如连 Postgres，社区认准一个 [`pgx`](https://github.com/jackc/pgx) 就能打天下。

Rust 则刻意把标准库压得极小。写个常规后端服务，起步就得拉 `tokio`、`serde`、`axum` 一整棵依赖树；异步运行时不进标准库，同步、异步两套生态并存；不少关键 crate 常年停在 `0.x`，版本之间的宏和 trait 约束说变就变。我就听 tison 不止一次吐槽过，连连 PG 这么基础的驱动都做得一言难尽，最后只能自己下场魔改一个。

在人手写代码的年代，生态碎片化顶多是查文档烦一点；在 AI 时代，**高收敛的标准库本质上是“零幻觉基础设施”**。AI 写代码高度依赖训练语料的稳定性，Go 1 的兼容性承诺守了十几年，AI 凭记忆写出来的网络和并发代码大概率一把跑通，上下文干干净净，也少了 AI 乱引冷门过期包带来的供应链投毒风险。反观版本漂移严重的依赖树，AI 脑子里的旧语料很容易在 trait 约束里反复撞墙。

再说交付。软件工程的前半段是研发，后半段是运维，**而 AI Agent 干运维的水平，比研发差了一大截。**

Rust 当然也能编出单个二进制（`ripgrep`、`uv` 都是这么发的），但只要工程里沾上一点 `-sys` 结尾的 C 绑定库（比如 OpenSSL），或者要跨架构、跨老发行版（`glibc` 版本和 `musl` 静态链接的泥潭）交叉编译，光配齐目标平台的链接器和工具链就能折腾掉半条命。Go 只要设个 `CGO_ENABLED=0`，再加上 `GOOS` 和 `GOARCH`，一条命令就吐出不依赖任何系统库的静态二进制，扔进十年前的老系统还是极简容器里，抬手就能跑。

现在 Agent 自己都在接管“编译—分发—扔进沙箱拉起验收”的全流程。交付物越简单，环境幺蛾子越少，Agent 端到端闭环的成功率就越高。在运维这后半程，这种简单粗暴的可靠性，比什么零成本抽象都金贵。

![Go 与 Rust 作为 AI Agent 工位的六维工程能力对比与 2025–2026 业界语言迁移流向图](agent-workstation-compare.webp)
{caption="Agent 工位体检表：从代码检索、编译护栏、测试周转到零幻觉标准库与静态二进制交付的全链路对比"}

## 君子不器：当语言退化为 Agent 的工位

退一步看，Go 和 Rust 其实都是前 AI 时代为“人类手写”设计的妥协产物：Go 为了迁就人类阅读砍掉了太多类型表达力，Rust 为了不要 GC，把许多普通工程也拖进了所有权的心智泥潭。Flask 作者 Armin Ronacher 今年专门写过一篇 [A Language For Agents](https://lucumr.pocoo.org/2026/2/9/a-language-for-agents/)，列了 Agent 友好的语言该有的特性：显式类型、用返回值而不是异常表达错误、能 grep、能局部推理、少用宏。顺着这个方向推下去，专为“人类定契约、AI 填实现”设计的语言，八成会长成“带 GC 和秒级编译的精简版 Rust”，或者“补齐了代数类型和内置契约的加强版 Go”。

![Flask 作者 Armin Ronacher 博客文章《A Language For Agents》截图](shot-armin-agents.webp)
{caption="Armin Ronacher《A Language For Agents》：显式类型、返回值错误处理、易检索、少用宏，才是面向 Agent 的语言设计方向"}

但在那门天选语言出现之前，真没必要再替现有的语言打什么圣战了。

十多年前老冯也热衷过语言优劣之争，主流非主流的语言基本都摸过一遍，最后最喜欢的是 Go。早年在阿里写过好几个 Go SDK，也顺手用 Go 写过不少内部工具。后来有回跟师兄聊起编程语言偏好，师兄送了我四个字：**“君子不器”**。他说你又不是写数据库，用 C++、Java 还是 Python 写东西有啥本质区别？折腾到最后，不他妈的都是连上数据库拼 SQL 做增删改查吗？

我琢磨了一下，确实是这么个理，从此对编程语言的狂热就退潮了。我依然偏爱 Go，但那只是干活顺手的 preference，不再是 religion。

到了今天，“君子不器”这四个字又多了一层意味。

以前程序员为什么热衷语言宗教？因为人脑带宽有限，吃透一门语言和它的生态要砸进去好几年青春，沉没成本太高，不把饭碗上升成信仰都对不起掉的头发。现在 AI 把切换语言的边际成本打穿了：一个人指挥一队 Agent，十来天就能把五十万行底层代码换门语言重写一遍；微软把整个 TypeScript 编译器搬到 Go，也就一年多。既然随时都换得起，再把某门语言焊在脑门上当身份标签，就成了笑话。

程序员爱引维特根斯坦那句“语言的边界就是世界的边界”，给自己的语言站台。这话放到 AI 时代，安在 Agent 头上反而更贴切：**语言对人不再重要，对 AI 却更重要了，因为它已经从“人的表达工具”变成了“Agent 的工位”。** 编译够不够快、报错准不准、标准库稳不稳，直接决定了 Agent 在这个工位上出活的良品率和算力账单。

想通了这一层，再去争哪门语言高贵就有点滑稽了。所谓的“君子不器”，放在今天最直白的翻译就是：Agent 才是那个“器”，你别跟它抢微观方向盘。

![架构师在二层露台手持契约蓝图，俯瞰下方分别在蓝色控制面工位与橙色精密齿轮工位忙碌的 AI Agent 机器人，底部连通数据库基石](agent-workstations.webp)
{caption="君子不器：人类定契约，按物理边界给 Agent 排好 Go 与 Rust 的工位，底层由数据库兜底状态与秩序"}

在这个十来天就能把五十万行代码换门语言重刷一遍的年代，代码本身早已从传家宝变成了易耗品。能背运行时的地方让 Go 跑马圈地，不能背运行时的地方让 Rust 贴身肉搏；外面套什么语法的皮无所谓，反正穿透了那层随时能重生成的逻辑，底下撑着场面的还是严丝合缝的测试契约，以及老老实实躺在数据库里的状态与 SQL。

所以，AI 时代谁才是版本之子？Go 不是，Rust 也不是。真正的版本之子，是终于肯放下手里的锤子，学会按物理规律给 Agent 排工位的明白人——以及最后替所有人类和 AI 兜底的数据库。
