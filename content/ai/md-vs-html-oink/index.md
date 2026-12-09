---
title: "别让 AI 直接吐 HTML 了，那是渲染器的活"
date: 2026-12-08
authors: [vonng]
summary: >
  Claude Code 团队推崇让 AI 直接吐 HTML，问题诊断我认同，但药方开歪了。交换格式留在 Markdown，高密度呈现交给渲染器——借 OINK 1.9 发布，聊聊多版本、多角色受众空间与构建性能优化。
tags: [AI, Agent, 文档, 开源]
---

今年 5 月，Claude Code 团队的 Thariq Shihipar 写了篇博客《[Using Claude Code: The Unreasonable Effectiveness of HTML](https://claude.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html/)》。他越来越习惯让 Claude 直接吐 HTML——计划、评审、报告、设计稿全是如此。理由很直白：HTML 信息密度高，图表配色交互都能塞；Markdown 长文难读（他自己很少读完百行以上的 `.md`），浏览器渲染难看也不好分享；既然文档基本都由 AI 来改，Markdown「好编辑」的优势也没那么重要了。

![Claude Code 团队 Thariq Shihipar 博客《Using Claude Code: The unreasonable effectiveness of HTML》截图](claude-html-blog.webp)
{caption="Thariq Shihipar 在 claude.dev 撰文主张让 Claude Code 直接输出 HTML 以提升信息密度"}

他的诊断我认同：**直接看 Markdown 文本，或者在简陋编辑器里看渲染结果，体验确实很差。** 看一份架构方案或评审报告，人需要对齐的表格、清晰的图表、带重点的排版和顺手的目录，而不是满屏井号和星号。

但他开出的药方，我不同意。让模型直接输出 HTML，至少有三个硬伤：

1. **噪音极大。** 一大半字符是标签和样式，正文淹没在 `<div>` 和 `class` 里。人改不动，模型下次读回来还得先把噪音嚼一遍。
2. **浪费 token。** 同样一份内容，HTML 明显比 Markdown 费 token。偶尔写一份无所谓，几十个 Agent 天天产方案、写报告，这是实打实的时间和账单。
3. **丢了纯文本的红利。** Markdown 能进 Git、看 diff、逐行 review、合并分支。就算修改权交给了 AI，人也得看得懂它改了什么。HTML 报告基本是一次性快照：改一个字，diff 里是一坨标签；改一段，往往整份重写，难以分享、复用和调整。

更根本的问题在于：**让模型每次手搓一份 HTML，等于让每个写报告的人兼职排版印刷。** 今天蓝色卡片，明天暗黑主题，后天换套表格样式——内容没变，形式天天变，人的注意力全被形式耗掉了。

| 对比维度 | 让 AI 直接输出 HTML | Markdown + OINK 渲染器 |
| --- | --- | --- |
| Token 与信噪比 | 大量 `<div>`、内联样式与脚本噪音，读写双向耗费 token | 极轻标记承载核心语义，省 token 且模型二次读写干净 |
| Git Diff 与评审 | 改一字牵动成片标签，改一段往往整页重写 | 天然纯文本，逐行 diff、PR review、分支合并开箱即用 |
| 视觉与排版一致性 | 每次生成随机换皮肤，读者注意力被形式消耗 | 全站统一设计系统与 12 套主题，内容与表现彻底解耦 |
| 图表与高密度呈现 | 每次手搓 SVG / 内联 JS，易出错难微调 | 原生围栏驱动 Mermaid、ECharts、地图、表格与告警块 |
| 复用与多读者分发 | 一次性静态快照，换 Agent 难接手 | 同一源码同时产出人类 HTML、`index.md` 与 `llms.txt` |
{.full-width .expand caption="让模型直接吐 HTML 与「Markdown + 渲染器」两种交付路线的核心差异"}

回头看他列的 Markdown 罪状：画不了图、长文难读、渲染难看、不便分享——**这哪是 Markdown 的毛病，分明是渲染器的毛病。**

![OINK 原生 Markdown 组件体系总览：写作与排版、图表与公式、媒体与展示共 27 个组件](oink-components.webp)
{caption="OINK 把 27 类高密度排版、图表与媒体组件收敛成原生 Markdown 围栏与属性行"}

其实在半年前，老冯也经常用吐 HTML 格式报告的形式来听取汇报。但是我很快就切换到了另外一种实践：让 Agent 吐出 Markdown，然后用 Markdown 文档框架 **[Hugo](https://gohugo.io/) + [OINK](https://oink.pgsty.com/zh/)** 将它渲染成美观的报告，而不是直接吐 HTML。

我的判断很简单：**交换格式留在 Markdown，高密度呈现交给渲染器。**

老冯在《[AI 时代三大数据标准：PG、S3 与 MD](/db/pg-s3-md/)》里聊过，MD 是当下的三大数据标准之一：人能读，模型能写，Git 能管。它的精髓本来就是用最轻的标记承载最高的密度：一段 [`mermaid`](https://oink.pgsty.com/zh/docs/components/mermaid/) 出流程图，一段 YAML 出[地图](https://oink.pgsty.com/zh/docs/components/map/)和[统计图](https://oink.pgsty.com/zh/docs/components/echarts/)，一个 [`> [!WARNING]`](https://oink.pgsty.com/zh/docs/components/callout/) 出醒目告警，[表格](https://oink.pgsty.com/zh/docs/components/table/)挂一行属性就能换皮肤。源文件在编辑器里清清爽爽，渲染出来照样是高密度的页面。[Notion 的托管 MCP](https://www.notion.com/blog/notions-hosted-mcp-server-an-inside-look) 也是同路——内部是 Block，给 AI 的接口却专门设计了 Notion-flavored Markdown，**写给模型的是 Markdown，给人看的是渲染结果**，殊途同归。

也正因如此，在 [Spec-Driven 开发（SDD）](/ai/sdd/)里，Hugo + OINK 渲染器成了我管理 Agent 的[交付底座](/ai/oink-intro2/)。我管几十个 Agent，不追着看代码 diff，而是看它们写进文档站的方案、决策记录和验收报告。OINK 从同一份源文件同时输出给人看的 HTML、给 Agent 读的 `index.md` 和整站检索用的 [`llms.txt`](https://oink.pgsty.com/zh/docs/customize/agents/)——**一份源码，两种读者，各取所需。**

```mermaid
flowchart LR
    Src["Markdown 源文件<br/>Git 版本管理 · 人机共读"] --> Oink["Hugo + OINK 1.9<br/>单次构建渲染器"]
    Oink --> Human["人类读者 · HTML<br/>12 套主题 · 图表 · 双列对照"]
    Oink --> Agent["AI Agent · 机器接口<br/>单页 index.md · 整站 llms.txt"]
    Oink --> Search["本地检索与 SEO<br/>BM25 离线索引 · 版本规范页"]
```

比如下面这个图，在 OINK 中就是嵌入在页面里的 [ECharts](https://oink.pgsty.com/zh/docs/components/echarts/) 图表（出自 [Pigsty RTO 时序图文档](https://doc.pigsty.io/zh/concept/ha/rto/)），比起让 Claude 直接手搓 HTML/SVG，省 token，更准确，方便微调修改，更能直接发布。

![Pigsty RTO 时序图：在 OINK 中通过声明式 ECharts 围栏直接渲染的交互式堆叠柱状图](oink-echarts-rto.webp)
{caption="Pigsty 文档中的 RTO 时序图：几十行声明式 YAML 即可在 OINK 中渲染出可交互、跟随明暗配色的 ECharts 图表"}

> [!DETAILS] 查看这张 ECharts 图表在 Markdown 里的声明式源码（节选）
> ```yaml {title="rto.md · echarts 围栏节选"}
> tooltip: { trigger: axis, axisPointer: { type: shadow } }
> legend: { top: 0, data: [租约过期, 故障检测, 重启超时, 从库检测, 抢锁提拔, 健康检查] }
> xAxis: { type: value, name: 秒, max: 160 }
> yAxis: { type: category, data: [wide-passive-max, "...", fast-active-min] }
> series:
>   - { name: 租约过期, type: bar, stack: main, itemStyle: { color: "#e15759" }, data: [120, 110, 100, "..."] }
>   - { name: 重启超时, type: bar, stack: main, itemStyle: { color: "#f28e2c" }, data: ["-", "-", "-", 95, "..."] }
>   - { name: RTO预算, type: bar, barGap: "-100%", itemStyle: { color: "rgba(0,0,0,0.08)" }, data: [150, "...", 30] }
> ```
> 数据就是纯文本 YAML：改一个超时数值只需改一个数字，Git diff 一目了然，无需让模型重写几百行 SVG 与脚本。

Markdown + 渲染器的好处是，产出的报告可以同时面向人类 Reviewer、不同 Agent，以及外部用户与读者。而且更妙的是，这种方式其实等效于为项目外挂了记忆，任何任务都可以随时切换不同的 Harness / Agent 来接手，你都不需要用 [T3 Code](https://github.com/pingdotgg/t3code) / [Orca](https://github.com/stablyai/orca) 这样的编排器，都能起到类似于 Agent Team 的效果。

那么，具体怎么弄呢？当然是用 Hugo + OINK 啦。这两天，我刚发布了一系列更新，[OINK 发布了 1.9 版本](https://oink.pgsty.com/zh/release/1.9.0/)（[`github.com/pgsty/oink`](https://github.com/pgsty/oink)），达到了一个我自己也感觉很满意、做到头的状态了。

## 多版本：一次构建，几十册手册 {#multi-version}

文档写久了，总会撞上一道多版本问题墙。软件往前跑，老用户还停在三年前的版本上，你得让他查得到当年的手册。

过去的做法非此即彼：要么只留一份最新的「活文档」，老用户自求多福；要么一版一分支、一版一流水线、一版一子域名，版本一多就配置漂移、搜索割裂、链接串门，维护成灾。

![doc.pg.center 上的 Patroni 4.1.5 中文文档，右上角展开原生版本切换菜单（v4.1 至 v1.4）](patroni-versions.webp)
{caption="doc.pg.center 托管的 Patroni 多版本手册：导航、目录、搜索与语言切换全部锁定在当前版本"}

OINK 1.9 基于 [Hugo 原生版本维度](https://oink.pgsty.com/zh/docs/customize/versions/)，**一次构建发布当前版与全部历史版**：

- **上下文锁定**：站内链接、全文搜索、语言切换、Markdown 导出全部锁在当前版本，看 v3.0 不会被搜索甩去 v4.6；
- **双列对照**：按 {{< kbd "V" >}} 并排对照新旧两版（按 {{< kbd "B" >}} 则是语言对照），同一页改了什么一目了然，还可以自由切换不同语言与版本组合进行对比；
- **固定版本分享**：分享菜单一键复制「锁定版本链接」，发给别人的永远是你眼前这一版；
- **SEO 不串版**：旧版页面 canonical 自动指向新版同页，搜索引擎优先引流到最新版，而仅存于旧版的页面仍可被搜到；
- **增量更新**：发布一个新版本时，你可以在新版本目录里只放修改过的文件，以增量补丁覆盖基线版本，而不是全量复制一份旧版本。对于那些小步快跑的大文档库，尤为实用。

![doc.pigsty.io 双列视图（Duo View）：左侧简体中文 v4.4 与右侧简体中文 v2.0 并排对照并开启同步滚动](pigsty-duo-versions.webp)
{caption="按下 V 键开启版本双列对照：同一篇《快速上手》横跨 v4.4 与 v2.0 并排呈现，支持同步滚动与原地切换版本/语言"}

为了把多版本踩实，我们做了两个示范站。

**第一个是 [doc.pigsty.io](https://doc.pigsty.io/zh/)。** 我把 Pigsty 从 v1.0 到 v4.6 的 29 册正式手册按各线最终补丁从历史提交里逐册恢复、校勘，加上 v4.7 开发快照，共 **30 个版本、中英双语、1.3 万个 Markdown 源文件**，一次构建全部发布。随时能翻回 v1.0 看当年模样，也能按 {{< kbd "V" >}} 跨大版本比对配置变迁。

![doc.pigsty.io 首页：按 v4、v3、v2、v1 四个大版本系列完整收录 Pigsty 从 v1.0 到 v4.7 共 30 册手册](doc-pigsty-io.webp)
{caption="doc.pigsty.io：30 个版本、中英双语、1.3 万份 Markdown 源文件由 OINK 1.9 一次构建全部发布"}

**第二个是更有标杆意义的 [doc.pg.center](https://doc.pg.center/zh/)。** 我们用 OINK 重做了一遍 PG 生态文档：首页按内核、工具、扩展收录 33 个项目，其中 23 个组件的手册直接托管（含 [TimescaleDB](https://doc.pg.center/timescale/) 34 版、[Apache AGE](https://doc.pg.center/age/) 33 版、[PostGIS](https://doc.pg.center/postgis/) / [PgBouncer](https://doc.pg.center/pgbouncer/) / [pg_search](https://doc.pg.center/pg_search/) 各 27 版），合计 **304 个手册版本、644 个「语言 × 版本」组合、7.4 万个 HTML 页面**，支持包括阿拉伯语（RTL）在内的 8 种界面语言，多个核心组件的当前手册也配齐了八语。

![doc.pg.center PostgreSQL 文档中心中文首页：按数据库内核、运维工具、扩展三栏收录 23 个组件与 304 个手册版本，底部提供八种阅读语言切换](doc-pg-center.webp)
{caption="doc.pg.center 八语门户首页：23 个托管组件、304 个手册版本、7.4 万个 HTML 页面，完整支持包括阿拉伯语（RTL）在内的 8 种语言"}

开源作者如果正愁多版本和多语言文档怎么管，去这两个站逛一圈，OINK 的成色一眼就能看明白。这里是老冯闲置 Token 的无底洞。

> [!NOTE] 单次构建的边界与混合方案
> 单次构建也有边界：耗时与内存随「版本 × 语言」增长，历史版本也默认随新主题渲染。如果某个老版本需要冻结当年样貌，或体量超出了构建预算，把它做成独立静态归档即可——OINK 的版本菜单支持把原生版本和外部归档混排。[`doc.pg.center`](https://doc.pg.center/zh/) 就是混合方案：23 个组件各自独立构建全部版本，再由一个八语门户串成一体。

## 人有多大胆，地有多大产 {#performance}

版本一多，构建性能绕不过去。常规优化是先算预算、超了就砍功能；这次我用了一个“野心勃勃的提示词”——**人有多大胆，地有多大产**，让 Neon 把这个框架的性能优化 100 倍。当然这是不可能的，但优化个几倍还是可以的。

12 月 2 日，我们体检了一份 5 版本、中英双语的 Pigsty 手册：生产构建耗时 62 秒，CPU 时间 179 秒，峰值内存 5.7 GB，产出 1 万多文件、1.2 GB。18 核的机器，平均只跑满不到 3 个核。

Neon 做了很多扎实的优化：

- **搜索索引并行化**：每页渲染时顺手提取自己的搜索记录，全站渲染完毕再用 Hugo 的 [`templates.Defer`](https://gohugo.io/functions/templates/defer/) 一次性汇总，页面和索引互不阻塞。
- **Markdown 单次渲染**：单页 `index.md` 与整节 `llms-full.txt` 复用同一份渲染结果，去掉重复劳动。
- **样式按需拆分**：把 Landing、Expo、双列对照和扩展风格从核心样式表剥离。普通文档页 CSS 从 655 KB 降至 529 KB，gzip 体积少两成，且不增加额外请求。

下面是交替配对实测下，三个真实生产站点在后端全量构建（`hugo --minify`）上的耗时对比——直接用 OINK 内置的 ECharts 围栏画出来，悬停即可看具体数值：

```echarts {height="300px"}
tooltip:
  trigger: axis
  axisPointer:
    type: shadow
  formatter: "{b}<br/>{a0}：{c0} s<br/>{a1}：{c1} s"
legend:
  top: 0
  data: [优化前 Baseline, 优化后 Optimized]
grid:
  left: 16
  right: 24
  top: 40
  bottom: 42
  containLabel: true
xAxis:
  type: value
  name: 耗时（秒）
  nameLocation: middle
  nameGap: 24
yAxis:
  type: category
  inverse: true
  data:
    - "pgdoc 全量构建 (3,310 页)"
    - "pgdoc Print 阶段 (20.3×)"
    - "pigsty.io 全量构建"
    - "pigsty.io Print 阶段 (8.4×)"
    - "oink.pgsty.com 全量构建"
    - "oink.pgsty.com Print 阶段 (8.8×)"
series:
  - name: 优化前 Baseline
    type: bar
    barMaxWidth: 14
    itemStyle:
      color: "#94a3b8"
    data: [45.73, 33.18, 15.72, 4.74, 8.98, 2.53]
  - name: 优化后 Optimized
    type: bar
    barMaxWidth: 14
    itemStyle:
      color: "#2563eb"
    data: [18.60, 1.64, 11.48, 0.57, 6.86, 0.29]
```

![OINK 1.9 实测性能对比报告：涵盖 pgdoc、pigsty.io、oink.pgsty.com 的后端全量构建耗时与前端 LCP/CLS/交互延迟实测](oink-perf-benchmark.webp)
{caption="交替配对实测 Before vs After：Print 阶段提速 8.4×–20.3×，大型站全量构建提速至 2.46×，前端 CLS 最高降低 64×"}

当然，最后还要由 Astra 6.2 来善后，总体效果没那么离谱，但是构建时间减半还是可以立竿见影感受到的。

## 多角色：门面与账本，合二为一 {#multi-role}

多版本解决时间问题，多角色解决受众问题。开源用户、企业客户、内部研发看的往往不是同一套文档，过去只能拆成几个站，各养一套配置、导航和搜索。

我在做 SDD 时痛点最深。在《[SDD 实战：我怎么给 Mimus 写规格](/ai/sdd-practice/)》里，我给项目配了两个 Hugo 站：`docs/` 是给用户看的门面，`spec/` 是留给我和 Agent 的账本，记 Idea、Spec 和 ADR。两站分家，配置双份维护，互引只能写死绝对地址，Agent 切来切去还得记两套规矩。

```gallery {.gallery-2col}
![Mimus 内部规格站（SPEC）：面向人与 Agent 的工程记忆，追踪 50 条 SPEC 与 17 条 ADR 决策](mimus-spec.webp) # 账本（/spec/）：内部工程与规格记录站，追踪 Idea、SPEC 与 ADR
![PGSTY Mimus 公开文档首页：面向外部用户的多协议 PostgreSQL 19.x 门面站点](mimus-docs.webp) # 门面（/）：面向外部用户的公开多协议文档站
```

OINK 1.9 把 Hugo 原生的 roles 做成了 [**受众空间**](https://oink.pgsty.com/zh/docs/customize/roles/)：同一仓库、一次构建，公开手册挂根路径，内部规格放 `/spec/`，企业版手册放 `/enterprise/`。顶栏带空间切换器，按 {{< kbd "C" >}} 即可跨空间跳转并尽量落到对应页面。

几个关键细节：

- **矩阵允许不对称**：公开站可以是双语多版本，内部规格可以只保留中文最新版。OINK 按实际内容推导每个空间的矩阵，空格子自动从菜单、搜索和 `hreflang` 里剔除。
- **隐藏与隔离**：`listed: false` 隐藏公开入口，`index: false` 自动加 `noindex` 并清空对应 sitemap；带前缀空间的搜索索引、`llms.txt` 与浏览历史全部独立隔离。
- **防泄漏告警**：公开页一旦误链到内部空间，构建时直接报警，精确指出源文件和链接地址。

发布支持两条路线：用 `production` 和 `internal` 环境拆开构建、各自部署；或合并发布，在网关或 CDN 层给 `/spec/` 加鉴权。

> [!WARNING] 静态文件本身不是访问控制
> 隐藏菜单和 `noindex` 只防误入和爬虫，真机密必须靠网关或 CDN 鉴权，或者直接拆成独立的私有构建。

至此，SDD 的「门面」和「账本」终于进了同一个仓库：用户看干净的公开文档，我和 Agent 在 `/spec/` 写规格、记决策，互引只需一个普通站内链接。OINK 自己的文档站就带了现成样例，本地跑一遍 `make spec` 就能在 `/spec/` 下读到中文设计稿。

老冯用这套框架，已经量产了几十个站点了。

![终端 ls pub/* 截图：老冯本地维护的数十个基于 OINK 构建的文档、书籍、门户与博客站点目录](oink-sites-fleet.webp)
{caption="老冯本地 pub/ 目录下的数十个 OINK 站点矩阵：涵盖 pg.center、pgsql.cc、pgsty.com 与个人书稿博客"}

## 为什么说 1.9 到头了 {#why-1-9-is-the-end}

发完 OINK 1.9，我认真想过：作为一个静态文档主题，还有什么是我想要、它却没有的？

想了半天，没什么可挑的了。**语言 × 版本 × 受众**三维矩阵全齐了；搜索、双列对照、Markdown 导出、SEO、打印、富文本复制、快捷键，这几个月攒下的需求也全部落地。再往静态主题里塞功能，边际收益已经极低。

如果有 2.0，那一定是**形态上的跃迁**，而不是继续堆砌静态特性：比如在主题之外做一个 CLI，收拢建站、检查、预览、升级；再比如引入动态渲染，直接从 Git 或数据库按需渲染，去扛 PostgreSQL 那种几百个版本的巨型手册，顺带补齐跨版本全文检索、登录、评论和访问控制这些静态站的天花板。

但单论静态文档主题，1.9 就是它该有的终点。

## 你不需要读 OINK 的文档 {#no-need-to-read-docs}

最后说句反直觉的话：功能越来越强，但你其实不用读 OINK 的文档。

建站和写文档，直接交给你的 Coding Agent。把下面提示词里的尖括号替换成你的需求发给它：

![OINK 官网「用 AI Agent 帮你建站」提示词卡片截图](oink-agent-prompt.webp)
{caption="直接把建站技能链接交给 Coding Agent，无需手啃配置文档"}

```text {tab="新建站点提示词" group="oink-start" value="new" title="发给 Coding Agent 的提示词"}
请基于 Hugo 和 OINK 主题建站，遵循 OINK 建站技能：https://oink.pgsty.com/skill.zh.md
参考 OINK 文档（https://oink.pgsty.com/zh/docs/）及其中的各种样例，充分利用 OINK 的特性。
站点信息：<名称、目录、内容与受众、版本与语言、是否需要内部空间、风格偏好、域名、托管平台……>
```

```sh {tab="升级现有站点到 v1.9.0" value="upgrade" title="Terminal"}
hugo mod get github.com/pgsty/oink@v1.9.0
hugo mod tidy
hugo mod graph
hugo --environment production --minify --printPathWarnings
```

它会自己读[技能文档](https://oink.pgsty.com/skill.zh.md)、翻[案例库](https://oink.pgsty.com/zh/case/)，把版本、语言和受众空间配妥，再拉起本地预览等你验收。老站点直接让它升到 [`v1.9.0`](https://oink.pgsty.com/zh/release/1.9.0/) 就行。

我越来越觉得，这套工具远不止服务技术文档——博客、读书笔记、个人知识库，乃至一个人一辈子的[数字沉淀](/misc/cyber-tombstone/)，底层逻辑都一样：**人负责把有价值的东西写成 Markdown，Agent 负责搬砖，渲染器负责让它好看。**

前端框架两三年换一茬，模型半年换一代，但你写下的 Markdown，值得活得比它们都久。Markdown 写给 AI，HTML 留给人看，中间这一步，交给 OINK 就好了。

## 相关资源 {#resources}

- [OINK 1.9.0 发布说明](https://oink.pgsty.com/zh/release/1.9.0/)

  原生多版本手册、受众空间、双列对照与性能优化总览。

- [OINK GitHub 仓库](https://github.com/pgsty/oink)

  本地优先、零外部依赖的 Hugo 工程文档与博客主题源码。

- [Pigsty 历代手册](https://doc.pigsty.io/zh/)

  30 个版本、中英双语、1.3 万份 Markdown 一次构建示范站。

- [PostgreSQL 文档中心](https://doc.pg.center/zh/)

  23 个 PG 生态组件、304 个手册版本、八国语言示范门户。

- [OINK 建站技能](https://oink.pgsty.com/skill.zh.md)

  直接喂给 Coding Agent 的建站、迁移与验收指南。

- [OINK 组件参考](https://oink.pgsty.com/zh/docs/components/)

  27 类原生 Markdown 组件语法速查与全网真实案例。
{.cards}
