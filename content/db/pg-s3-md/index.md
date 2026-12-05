---
title: "AI 时代三大数据标准：PG、S3 与 MD"
date: 2026-12-04
authors: [vonng]
summary: >
  AI 时代数据层的底层标准战争其实早已经打完了。赢到最后的不是花哨的向量专用库，也不是臃肿的大数据湖仓全家桶，而是三个朴素的事实标准——PostgreSQL、S3 与 Markdown。
tags: [PostgreSQL, AI, 对象存储, 文档]
---

今天整个科技圈众星捧月的焦点，无疑是大模型、推理框架、算力集群和 AI Infra。大家都在算卡、算电、算 Token 吞吐率，仿佛只要显卡够多、模型够大，旧世界的软件规律就全都作废了。

和数据库打了十几年交道，在 AI 浪潮中，老冯反而越来越笃定一个朴素的常识：**算力是燃料，模型是引擎，但最终决定一切的是货物——数据。**

做数据库久了，我对数据库软件本身早已祛魅：数据库其实没那么神圣，它之所以半个世纪以来一直稳坐基础软件的核心位置，纯粹是因为它**离数据最近**。到了大模型时代也一样：权重可以开源，推理代码可以开源，训练框架也可以开源，唯独**训练数据的配方（Data Recipe）**，没有任何一家巨头舍得拿出来共享。

即使是大模型开源菩萨 Deepseek，他会开源权重，开源框架，但也绝不会开源数据配方。模型说穿了只是特定数据配方在特定时间点上的一次有损压缩。模型每半年就会贬值换代，算力终究会像电力一样变成无差别的公用事业，唯有状态与数据搬不走、换不掉。

而在数据世界里，标准一旦越过临界点，就会自我膨胀。今天我想聊一个判断：**AI 时代数据层的底层标准战争，其实早已经打完了。赢到最后的不是花哨的向量专用库，也不是臃肿的大数据湖仓全家桶，而是三个朴素的事实标准——PostgreSQL、S3 与 Markdown。**

![S3、PG 与 MD 三大数据标准水彩插画](featured.webp)

## 一、状态的三种形态：为什么偏偏是这三个？

关系型数据库、对象存储协议、纯文本标记语言——把这三样东西摆在同一张桌子上，乍看跨度极大。但如果你把云组件、企业软件和当下的 AI Agent 拆到最底层，只问一个本质问题：**一个数字系统到底需要记住什么？**

你会发现，核心状态大体坍缩在三样东西上：

- **结构化的可变状态（PG）**：账户、交易、权限、元数据目录、实时向量索引。它要求精确读写与严格的 ACID 事务，回答的是“此刻系统的精确事实是什么”。
- **非结构化的不可变载荷（S3）**：多模态音视频、原始日志、备份归档、模型权重、Parquet 列存文件。它不追求原地修改，追求的是海量吞吐、持久可靠与极低成本，回答的是“海量原始数据放在哪里”。
- **人机共读的语义状态（Markdown）**：架构规范、业务知识、提示词、Agent 技能定义、上下文记忆。人能一眼看懂并用 Git 追踪演进，大模型能直接读写，回答的是“系统的意图、规则与上下文是什么”。

结构、载荷、语义，恰似数字信息的固、液、气三态。消息队列、缓存、遥测（比如正在收敛的 OpenTelemetry）当然也各有标准，但那些都是架构复杂到一定程度才按需引入的组件；唯独这三样，是 AI 时代每一个严肃系统都绕不开的底色。

[开放数据标准：Postgres，OTel，与Iceberg](/db/open-data-standard/)

## 二、第一标准 PG：协议可以后补，生态无法伪造

今天启动一个新项目，默认数据库选什么？[Stack Overflow 2026 年开发者调查](https://survey.stackoverflow.co/2026/technology)给出了参考：**57.9% 的受访者在用 PostgreSQL，而 MySQL 已经退到了 35.1%。** 这不是哪家商业公司营销出来的，是全球开发者用脚投出来的头号生态位。

真金白银也在往同一个方向砸。2025 年 5 月，[Databricks 斥资约 10 亿美元收购 Serverless PG 厂商 Neon](https://databricks.com/company/newsroom/press-releases/databricks-agrees-acquire-neon-help-developers-deliver-ai-systems)；仅一个月后，[Snowflake 又以约 2.5 亿美元买下 Crunchy Data](https://www.techcrunch.com/2025/06/02/snowflake-to-acquire-database-startup-crunchy-data/)。最顶级的 AI 巨头自己也在重度依赖它：[OpenAI 仅靠一套单主库加近 50 个只读副本的 PostgreSQL 架构](https://openai.com/index/scaling-postgresql/)，就稳稳扛住了 8 亿 ChatGPT 用户的核心状态负载。

数据库领域当然还有其他细分赢家：嵌入式单机是 SQLite，嵌入式分析是 DuckDB，开放表格式之争，也有 Iceberg，DuckLake 这些争来争去，可观测领域，也有 OpenTelemetry 之类的东西。但这些细分生态位加起来，都无法与通用主数据库世界的零头相比 —— 因为这是一切业务状态的源头，Source of Truth。

拿这把尺子去复盘国内这几年的数据库路线，在我看来不少厂商连续押错了两次宝：**第一次押错了“重型分布式”**，在单机多核与 NVMe 硬件性能狂飙的年代，强行让普通业务去背分布式事务的复杂度税；**第二次又押错了“MySQL 兼容”**，错判了全球技术栈向 PG 迁移的大周期。押错一次尚可调头，两次全错，天花板就已经焊死了。

看看行业的身体语言就明白大势所趋。今年 10 月，分布式 MySQL 阵营的标杆 TiDB 在其 Cloud Starter 上[开放了 PostgreSQL 兼容版的公开预览](https://www.pingcap.com/blog/tidb-cloud-scaile-2026-product-announcements/)；做 Vitess 分片起家的 PlanetScale 也在去年[直接上线了原生 Postgres 服务](https://planetscale.com/blog/planetscale-for-postgres)。一位做国产数据库的老板跟俺感慨，早年顺着惯性选了 MySQL 协议兼容被带进了沟里，如今想转弯已是太难。

[分布式数据库是伪需求吗？](/db/distributive-bullshit/)

为什么赢家偏偏是 PG？表面上看，是 **PG Wire Protocol** 成了客户端、ORM 与中间件的最大公约数；往骨子里看，是 PG 强悍的类型系统与**进程内扩展架构（Extension）**，把原本属于专用数据库的领地全给吞并了——JSON 文档、GIS 时空、时序指标、全文检索、BM25、向量检索、图计算，别人融资几个亿做出来的独立数据库品类，在 PG 里往往只是一个 `CREATE EXTENSION` 的距离。

这也引出了一条极其残酷的试金石：**判断一个数据库是不是真的“PG 兼容”，别只看它讲不讲 PG 的网络协议，要问它能不能装上 PG 的扩展插件。** 协议的外皮可以勉强后天缝补，但几十年沉淀下来的内核语义与扩展生态根本无法伪造。

## 三、第二标准 S3：从底座吞掉文件系统

整个数据世界里，能在生态位分量上与 PG 平起平坐的，是对象存储 —— 更准确地说，是 **S3 协议**。

过去几十年，操作系统教给我们的默认存储抽象是本地文件系统。今天，S3 正在从存储底座这一层把它悄然替换掉。有趣的是，在应用接口层，“文件”并没有消失：AWS 今年 4 月上线 [S3 Files](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-s3-files)，本质上就是在对象存储之上补一层文件系统语义，让传统应用和 AI Agent 继续按习惯读写文件。**底下全是对象，上面看着像文件**，这就是正在发生的底层夺舍。

[相爱相杀五十年：文件系统、数据库，与 Agent 时代的存储终局](/ai/db-fs/)

如果扒开这几年冒出来的新一代数据系统，你会发现很多都是 **PG + S3 的排列组合**——关键元数据和事务目录放进 PG，大块头的冷热数据一股脑丢进 S3：

- **[Supabase Storage](https://supabase.com/docs/guides/storage/schema)**：实际文件对象存在 S3，权限控制与元数据全在 PG；
- **[DuckLake](https://www.ducklake.select/manifesto)**：事务目录直接交给 SQL 数据库管理，底层存储是对象存储上的纯粹 Parquet 文件；
- **[Aurora PostgreSQL 集成 S3 Tables](https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-s3-tables-preview/)**（AWS 在今年 re:Invent 上发布的预览特性）：直接把 PG 里的业务表持续同步成 S3 上的 Iceberg 分析表。

我的朋友[蒋老板烧了可能有五六个自己的数据库](/ai/ai-machinegun-for-everyone/)了，复盘下来，全都是同一个模子，PG + S3。PG 放核心元数据，S3 放载荷。

传统大数据湖仓走过的弯路，恰好是最好的反面教材。正如 DuckLake 宣言所指出的：Iceberg 和 Delta Lake 当初的设计前提就是不依赖数据库，结果只能把元数据做成对象存储上一层套一层的清单文件（Manifest），绕了一大圈，最后还是不得不外挂一个目录服务来管并发。一旦想通了“PG 管强一致目录 + S3 存不可变 Parquet + DuckDB 按需拉起就地计算”（连 AWS Athena 都[上线了 DuckDB 引擎预览](https://builder.aws.com/content/3MxF6Q3oUMigIelb03zsXYkaIxB/aws-reinvent-2026-data-and-ai-keynote-what-was-announced)），原本沉重无比的大数据栈瞬间就能砍掉一大半。

- [AWS 收购 DuckDB：鸭子飞进亚马逊雨林](/db/aws-get-duckdb/)
- [数据库火星撞地球：当 PG 爱上 DuckDB](/db/pg-kiss-duckdb/)
- [谁整合好 DuckDB，谁赢得 OLAP 数据库世界](/pg/pg-duckdb/)

所以老冯几年前就提过一个观点：**PG + S3，足够支撑一家公司从写下第一行代码一路干到 IPO。**

Dan McKinley 在名篇《[Choose Boring Technology](https://mcfunley.com/choose-boring-technology)》里提出过一个经典的“创新代币（Innovation Tokens）”理论：一家公司能用来折腾新技术的预算大约只有三枚。如果你把宝贵的代币全花在不成熟的异构数据库、脆弱的数据同步链路和花里胡哨的存储中间件上，留给核心业务和 AI 落地的带宽就归零了。最聪明的选择，就是让数据底座彻底收敛到最无聊、最稳固的标准上，把省下来的技能点全加在 Codex/Claude 和你自己的业务创新上。

## 四、第三标准 MD：AI 时代的新源代码

前两个标准安顿好了机器的数据，到了 AI Agent 时代，第三个标准浮出了水面：**Markdown**。

程序员自然对 MD 文件格式再熟悉不过，但可能直到最近，托 Coding Agent 的福，它才被大众所熟悉。

在传统软件工程里，文档是彻头彻尾的二等公民，躺在企业 Wiki 或 Word 里，写完的那一刻就开始腐烂过期。但在智能体时代，规则彻底倒转了。去看看今天最一线的工程现场：编程智能体启动必读的 [`AGENTS.md`](https://agents.md) 与 `CLAUDE.md`，给智能体挂载领域技能的 [`SKILL.md`](https://agentskills.io/)，规范驱动开发（Spec-Driven Development）里的设计契约，乃至企业知识库的检索切片，它们的共同点是，都以 MD 结尾 —— **所有人类与 AI 交换上下文的接口，正在全面向本地优先的纯文本 Markdown 收敛。**

- **[如何验收 AI 拉出来的屎山？](/ai/sdd/)**
- **[为什么一个文档框架，成了我的交付底座](/ai/oink-intro2/)**

这层约定本身也在迅速完成制度化加冕：`AGENTS.md` 已经[交由 Linux 基金会旗下的 Agentic AI Foundation 托管](https://apievangelist.com/2026/08/10/markdown-became-the-control-plane-for-ai/index.md)，而 Agent Skills 也在 2025 年 12 月正式确立为开放标准。背后的博弈逻辑非常清晰：JSON 适合机器之间死板的字段交换，人类读起来费劲；Word 和 PDF 裹挟着繁琐的私有排版包袱，既对大模型极不友好，也没法做代码级的 `diff` 与分支合并。唯独 Markdown，精准踩中了**人类直觉阅读、模型高密度读写、Git 版本控制**三者的均衡点。

当 AI Agent 成为软件世界的新一等公民，Markdown 就不再是依附于代码的“事后说明书”，它本身就成了驱动智能体运转的指令、记忆与可执行契约。**PG 存结构，S3 存载荷，Markdown 存语义**——三块拼图合拢，AI 时代完整的工作空间才算真正闭环。

## 五、标准对产品的降维打击

回顾云计算与基础设施的演进，现代基础设施的“最大公约数”最初是 **Linux 虚拟机**与 **S3**，如今 **PG** 补上了状态底座最关键的一块拼图，再加上连接智能体的 **Markdown**。上层的应用每天都在城头变幻大王旗：昨天是 ERP、CRM、SaaS，今天是 Codex、Claude、Workbuddy；但任凭上面怎么翻天覆地，往下一探，稳如磐石的永远是 Linux 这块地基，和长在它上面的这三个标准。

这就是为什么我一直强调：**真正具有统治力的从来不是某一款具体产品，而是标准本身。** 只不过，这几个标准的“可替换机制”大有玄机：

- **S3 是纯粹的 HTTP API 契约，底层实现可以整颗心脏换掉。** MinIO 从去年起一步步收紧社区版，今年干脆[归档了开源仓库](https://itsfoss.com/news/minio-moves-away-from-open-source/)、全面转向封闭商业化，很多人慌了神；但只要上层业务认准的是 S3 协议，天就塌不下来——社区分叉可以无缝顶上，今年 9 月[刚发布 1.0 GA](https://rustfs.com/blog/announcing-rustfs-1-0-0-ga/) 的新锐存储引擎 RustFS 也能随时入局。铁打的 S3 协议，流水的存储二进制。
- **PG 则不同，它的标准锚定在那份内核代码谱系与扩展 ABI 上。** 在同一个原生内核血统之下，可以长出针对列存、时序、多模乃至向上兼容异构数据库协议的十几种衍生内核，同宗同源、共享生态；但脱离了这个内核谱系去外面“硬套协议”，永远只是貌合神离。

聊到这里，一定会有人问：既然谈基础设施的事实标准，为什么不提 Kubernetes（K8s）？平心而论，K8s 早已是无状态容器编排的绝对霸主，甚至也开始有人在 K8s 上跑起 PG。然而对于绝大多数团队而言，杀鸡完全用不上这种牛刀。

回到第一性原理去想：一个团队真正想要的是稳如老狗的 PG、随取随用的 S3，以及直接跑在物理铁皮或纯净虚拟机上的 Linux 本身。为了跑好一个核心数据库，先在底下垫一整套比数据库本身还要庞大复杂的容器编排系统，这笔复杂度账在工程上是净亏损的。

- [数据库应该放入 K8S 里吗？](/db/db-in-k8s/)
- [把数据库放入 Docker 是一个好主意吗？](/db/pg-in-docker/)
- [原地报废：不要在生产环境用 Docker 跑 PostgreSQL！](/db/no-docker-pg/)

## 六、知行合一：看清钉子，去造锤子

文章写到这儿，肯定会有读者挑刺：“老冯，你把 PG、S3、Markdown 和 Linux 捧成数据世界的基石，说穿了不就是因为你手里刚好有 Pigsty、Silo 和 Oink 这几个项目，给自己打广告吗？” 那这里的因果关系就颠倒了 —— 是因为老冯早早看清了这就是 AI 时代未来十年不会动摇的钉子，才敢押上全部的工程带宽与筹码，真金白银地去造这几把锤子。

每家公司大约只有三枚创新代币。作为一个靠手艺吃饭的一人公司（OPC），数据库本来就是老冯的主业，所以我的代币全押在这里；但对绝大多数用户来说，你的主业不是基础软件底座，所以你一枚都不该花在这里。

看懂了上面那张标准地图，你就能一眼看穿我这些年所有动作背后的同一根主线：

1. **在 PG 这一层（[Pigsty](https://pigsty.io)）**：Supabase 当年做对了一件事——看准小微应用同时需要 DB 和 FS 语义，用一层轻量 API 把云上 PG 和对象存储缝在一起；而企业级、私有化与本地优先（Local-First）的世界，需要的是剥离云厂商锁定与 K8s 复杂度税的自主可控底座。所以我做的 Pigsty 从不局限于单一官方内核，而是把 12 种同宗同源的衍生内核与 632 个扩展，连带着高可用，备份恢复，连接池，监控系统一同交付出来；

   [![PIGSTY：开箱即用高可用 PG 集群](pigsty.webp)](https://pigsty.cc/)

   [![PGEXT.CLOUD：查找 PG 扩展与安装包](pgext-cloud.webp)](https://pgext.cloud/zh)

   [![PG EXPORTER：洞察 PG 数据库](pg-exporter.webp)](https://exp.pgsty.com/zh/)

2. **在 S3 这一层（[Silo](https://github.com/pgsty/silo) 与 S3 集群抽象）**：因为笃定企业私有化底座必须配齐高可用对象存储，Pigsty 早年一直深度集成 MinIO。上游一步步收紧、最终在 MinIO 社区 Rug-pull 跑路过程中，站出来接过衣钵，分叉并持续维护了最活跃的开源后继分支 **Silo**；同时也会在 **Pigsty v5** 中正式集成 **RustFS**，并将模块名从 MinIO 统一重命名为 **S3** ——用代码兑现“标准高于具体实现”的承诺。

   - [Silo 发布：兼容 S3/MinIO 的开源对象存储](/db/long-live-silo/)
   - [MinIO 已死，MinIO 复生](/db/minio-resurrect/)

   [![PGSTY Silo：接棒 MinIO 的开源对象存储](silo.webp)](https://silo.pgsty.com/zh/)

3. **在 Markdown 这一层（[Oink](https://oink.pgsty.com/zh/)）**：既然 Markdown 已经是人类与 AI Agent 共享的新源代码，我就彻底抛弃臃肿的前端 Node / NPM 依赖链，做了一套极速、本地优先的 Markdown 知识与文档框架 **Oink**，让工程师维护的技术文档与喂给智能体的本地上下文天然同构。

   - [Oink：用 Markdown 快速创建美观的现代网站](/ai/oink-intro/)
   - [OINK：文档框架这件事，折腾了六年，终于靠 Codex 毕业了](/db/oink-release/)

   [![PGSTY Oink：用 Markdown，创作一切](oink.webp)](https://oink.pgsty.com/zh/)

4. **在 Linux 底座这一层**：我刻意不碰 K8s，坚持让所有有状态服务脚踏实地长在原生 Linux 上；

嘴上谈论趋势是廉价的，把代码一行行砸进底座里，才是一个工程师表达信仰的方式。把 **Linux 底座与 PG、S3、Markdown 三大标准**直接熔铸成一块开箱即用、彻底自主可控的数据基石，这就是 PGSTY 这个一人公司在做的事情。

算力会降价，模型会迭代，漫天的概念泡沫终究会散去；唯有协议与标准留得最久。在纯净的 Linux 之上，用 PG 安放秩序，用 S3 容纳万物，用 Markdown 传递语义——这就是我在喧嚣的 AI 时代里看到的终局，也是我已经押上全部筹码的地方。
