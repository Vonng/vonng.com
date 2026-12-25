---
title: "微软 Azure 全球大故障：存储代理崩溃，九成区域告警"
date: 2026-12-14
authors: [vonng]
summary: >
  微软 Azure 爆发全球性存储大故障，九成公有云区域同时告警，虚拟机、Azure SQL Database、Cosmos DB 等 11 项核心服务受波及。8小时后，微软仍在抢修。
tags: [云计算, 下云, 故障复盘, 技术评论]
---

一个月前，微软刚刚奉献了一场 [Exchange Online 与 Microsoft 365 全球宕机](/cloud/ms-exchange-down/)。这才刚过满月，轮到 **Microsoft Azure** 自己的底层存储在全球翻车。

北京时间 **2026 年 12 月 14 日凌晨 01:30（12 月 13 日 17:30 UTC）**，Azure Storage 爆发**全球性大故障**（`YG6T-SK8`）。从美洲、欧洲到亚太、中东和非洲，**全球 64 个公有云区域中有 58 个同时亮起告警（90.6%）**。

这场故障直接打穿了 Azure 的**存储数据面**，波及虚拟机、Azure SQL Database、Cosmos DB、Key Vault、容器注册表、服务总线等 **11 项核心服务**。截至北京时间 **09:00** 截稿，故障已持续 **7 个半小时**，微软仍在抢修。

![Azure 官方状态页 00:07 UTC 通告与 58 个商业云区域告警矩阵](azure-status.webp)
{caption="Azure 官方状态页（00:07 UTC）：Storage Accounts 与 Virtual Machines 在全球 58 个商业云区域同时亮起告警"}

## 事实核验 {#verified-facts}

北京时间 **08:07（00:07 UTC）** 更新的 [Azure 官方状态页（中文）](https://azure.status.microsoft/zh-cn/status) / [英文页](https://azure.status.microsoft/en-us/status) 上，**存储账户和虚拟机这两行，58 个区域满屏告警**。**Azure Government（美国政务云）** 与 **Azure China（世纪互联运营）** 未挂警。

同样挂警的还有**虚拟机规模集**、**Azure Cosmos DB**、**Azure 数据资源管理器**、**Key Vault**、**逻辑应用**、**服务总线**、**Azure SQL 数据库**、**容器注册表**，以及部分区域的 **Web 应用**。

![Azure 全球存储大故障时间线（北京时间 01:30 至 08:50）](timeline.webp)
{caption="Azure 全球存储大故障时间线：从北京时间 01:30 爆发至 08:50 仍在分批恢复"}

据微软北京时间 **08:50（00:50 UTC）** 的[官方通告](https://azure.status.microsoft/en-us/status/feed/)，过去 45 分钟内，**约 50% 受影响的虚拟机已恢复**，Azure SQL Database、MySQL 等数据平台持续改善。微软已开始向下一批存储集群推广恢复流程，仍有部分集群需要额外排查和人工恢复。



## 生态影响 {#ecosystem-fallout}

在 [Hacker News (#50880412)](https://news.ycombinator.com/item?id=50880412) 以及 Reddit `r/AZURE`、`r/sysadmin` 等一线运维社区中，有工程师贴出了现场症状。

![Downdetector 过去 24 小时 Microsoft Azure 故障报障曲线](downdetector.webp)
{caption="Downdetector 24 小时报障曲线：故障爆发后用户报障量瞬间飙升"}

- 有用户在 `19:40 UTC` 前后发现微软账户订阅页无法打开。
- 有运维反馈，Azure Portal 里虚拟机看似已启动，磁盘连接问题也已修复，启动诊断里却一直卡在 **Hyper-V 启动画面**。
- 也有开发者直接质疑微软的发布纪律——有没有分批发布（wave-based rollout），有没有留足烘焙期（bake time）？

多家云平台与 SaaS 厂商的官方状态页也确认了级联影响。

1. 自 `19:12 UTC` 起，**Azure DevOps**（[`Event #924850830`](https://status.dev.azure.com/_event/924850830)）在美国、加拿大、巴西、欧洲、英国、亚太、澳大利亚、印度 **全部 8 个地理大区**的 Artifacts 服务降级。官方日志直言，“*There is a global Storage outage impacting many Azure Services.*”
2. **Snowflake**（[`INC20000401`](https://stspg.io/zwsswrpn2m61)）于 `20:18 UTC` 立案，受本轮故障波及的 **18 个 Azure 区域**出现降级。客户可能遇到查询停滞或超时，Snowpipe Streaming、Tasks、数据复制与 Snowpark Container Services 也可能受阻。
3. [**MongoDB Atlas**](https://stspg.io/0w450jd5ttjm) 在 `21:45 UTC` 发布公告，Azure 存储层故障波及多个区域，受影响的集群无法连接，还可能**反复重启**，新建集群也可能受阻。
4. [**JFrog Cloud Platform**](https://stspg.io/79ky66mss94n) 在 `18:37 UTC` 通报 Azure 美东区域故障，波及 Xray、JAS、Curation、Catalog，次日 `00:42 UTC` 宣布恢复。
5. [**Blackbaud**](https://stspg.io/83gwxyvm2qdg) 在 `18:10 UTC` 就发出了 Azure 故障告警。[**ServiceTitan**](https://stspg.io/ppsg87tthblf) 在 `23:05 UTC` 的更新中披露，Azure 恢复不均衡，部分数据库仍不稳定。
6. **Microsoft 365** 租户级服务健康通告 `MO1590653`（起始 `18:30 UTC`）显示，Azure Storage 性能跌破阈值还波及了 Fabric/Power BI、Intune、Viva Engage、Defender for Cloud Apps 及部分 SharePoint/OneDrive 访问。

印度最大航空公司 **靛蓝航空（IndiGo）** 公开确认，受微软全球服务故障影响，部分系统与线上服务出现间歇性故障。

更微妙的是时间窗口。故障爆发于美东时间周日中午 12:30，拖过 7 个小时之后，恢复期迎头撞上**亚太区周一早高峰**。

## 故障分析 {#failure-analysis}

1. **故障组件**：管理 Azure Storage 底层服务器的 **Host Agent（`RDAgent`）** 意外终止或无法启动，导致受影响的服务器进入不健康状态，无法响应存储请求。
2. **异常特征**：微软在 Host Agent 中观察到**内存损坏（memory corruption）的迹象**，初步分析**未发现网络安全事件的证据**。
3. **触发线索**：暂停部署后，新增服务器故障减少。微软怀疑与**近期的软件或配置变更**有关，尚未确认具体变更或根因。
4. **恢复手段**：**清除 Host Agent 的内部状态 → 重启 Agent → 重置服务器健康状态**，无需重启整台服务器。

![一次宿主机代理崩溃如何层层击穿全球 58 个云区域的六层传导架构图](fault-cascade.webp)
{caption="六层故障传导链：宿主机代理 RDAgent 崩溃如何从底层存储层层击穿全球 58 个云区域与下游 SaaS"}

### 历史总是押韵 {#history-rhymes}

把时间轴拉长，连“死法”都带着强烈的既视感。

2014-11-18
: **Azure Storage 全球大故障**：微软把一项本意为 Table 前端省 CPU 的配置开关误开到 Blob 前端，触发潜在死循环 Bug。配置变更绕过了分批灰度，陷入死循环的 Blob 前端无法接收回滚指令，只能重启。当时微软在[官方复盘报告](https://azure.microsoft.com/en-us/blog/final-root-cause-analysis-and-improvement-areas-nov-18-azure-storage-service-interruption/)里信誓旦旦地拿**西欧和北欧**举例，解释为什么互为灾备的配对区域要错峰升级。十二年后的今天早上，西欧和北欧的 `Storage Accounts` 一块儿亮起了告警。

2025-10-29
: **Azure Front Door 全球故障 8 小时 24 分钟**：配置元数据不兼容，延迟崩溃穿透灰度，连“last known good”回滚快照都被污染，波及 Azure Portal 和 Microsoft 365。

2026-02-02
: **Azure 存储策略变更故障（2–3 日）**：一次策略变更误将微软自管的部分存储账户设为禁止匿名读取，波及 VM、AKS、Azure DevOps 与 GitHub Actions。

2026-11-12
: **[微软 Exchange Online / M365 全球故障（12–13 日）](/cloud/ms-exchange-down/)**：负责建立安全连接的进程过载，导致服务器停止处理请求。
{.timeline}

[Cherry Servers 2025 年的云厂商故障统计](https://www.cherryservers.com/blog/cloud-outages)收录了 2024 年 8 月至 2025 年 8 月各家的公开故障报告。AWS 38 起，平均持续 1.5 小时。Google Cloud 78 起，平均持续 5.8 小时。**Microsoft Azure 9 起，平均持续 14.6 小时。**

放眼整个公有云行业，这几年我们围观过[阿里云管控面故障](/cloud/aliyun/)、[腾讯云 API 错误配置扩散](/cloud/qcloud/)、[GCP 全局策略检查雪崩](/cloud/gcp-cf-outage/)、[AWS `us-east-1` DynamoDB 自动化 DNS 竞态清空记录](/cloud/aws-dns-failure/)、[Cloudflare 权限变更撑爆代理上限](/cloud/cf-ck-down/)。

## 老冯评论 {#my-take}

看着微软状态页上密密麻麻的 58 列告警，老冯心里毫无波澜 —— 这不过是过去三年公有云故障祛魅大戏的最新一集。

借今天这场 Azure 全球大故障，有三个判断必须再讲透一遍。

### 1. Mega-scale 有自己的绝症 {#mega-scale-pathology}

公有云销售最拿手的话术，是拿“99.99% 可用性”“全球多活”“顶级专家 7×24 护航”去吓唬中小企业：“你们自己买服务器放机房，哪有我们大厂稳？”

如果你在传统 IDC 里租两个机柜，跑几套主从数据库加业务服务器，做好异地冷备，系统里一共就那几个清晰的组件。坏了盘换盘，挂了进程重启。

但在超大规模公有云里，为了撑起层层嵌套的 PaaS 服务，云厂商必须在底下堆出海量自动化代理、全局配置分发网、分布式编排器与健康探针。到了这个体量，复杂度会开始反噬架构本身，**牵一发而动全身**。你的业务本来只需要几台机器，上云之后，却被迫替这个分布式怪兽扛风险。

### 2. 不要对“草台班子定理”脱敏 {#makeshift-crew-law}

很多人对云大厂自带滤镜，总觉得出这么大事肯定是遇到什么天灾人祸、光缆被挖，或者国家级黑客攻击。但翻翻这些年的云故障复盘，**常见的倒是“胖手指”、配置失误、代码回归和形同虚设的灰度发布**。

Parametrix《Cloud Outage Risk Report》指出，头部云厂商的故障按根因分类，人为失误连续几年排第一，2024 年的占比高达 68%。

在超大规模云平台上，这个问题会被成倍放大。你自己管一个小机房、几个机柜，一年才做几次底层变更？每做一次都能盯着看。而在巨头公有云上，每天都有团队往集群里推软件补丁、改安全策略、下发配置更新。高频变更撞上超大规模爆炸半径，翻车只是时间问题。

千万不要对“草台班子定理”脱敏。大厂的招牌再亮，底下敲键盘、审 PR、点发布按钮的依然是会犯错的人类。**当你贪图 Mega-scale 拎包入住的便捷服务时，你顺带继承的，就是它高频变更背后的结构性风险。**

### 3. 物理冗余救不了共因故障，而且这一次还不止是控制面 {#common-mode-failure}

大故障之后，云布道师总爱问，“谁让你没上多可用区（Multi-AZ）？谁让你没买异地容灾？”

好，钱花了，异地冗余存储（GRS）也买了，往哪儿切呢？

硬盘坏了一块、电源烧了一路，甚至一个机房进了水，多副本、多可用区、异地配对区域确实管用。可**物理冗余解决不了软件层的共因故障**。这回，连互为灾备的西欧和北欧都同时亮起了告警。

微软自己在故障通告里都得提醒客户，切之前先看看对面还活着没有。有些备用区域同样受到了影响，而且跨区复制是异步的，强切不仅未必能恢复，还可能直接丢数据。

而且这一次，**不止是控制面出问题**。过去腾讯云管控面和 API 挂了，存量虚拟机和数据库还在跑。今天 Azure 伤的是底层存储——VM 卡在 Hyper-V 启动画面，Snowflake 查询可能超时，MongoDB Atlas 集群连不上，甚至可能反复重启。

至于指望事后靠 SLA 挽回损失？老冯早就在[《云 SLA 是不是安慰剂？》](/cloud/sla/)里算过账，那点按月折算的账单抵扣额，跟业务中断、工程师通宵救火的真实成本比起来，连零头都算不上。真正靠谱的容灾哲学是[拒绝不必要的复杂度](/cloud/uptime/)，保留**跨云逃生通道**或**云下自主可控的底线能力**。

## 公告译文 {#official-bulletin}

> [!QUOTE]+ 微软官方故障通告（`YG6T-SK8` · 2026-12-14 00:50 UTC / 北京时间 08:50）
>
> **发生了什么（What happened）**
>
> 自 2026 年 12 月 13 日约 17:30 UTC 起，我们发现一个影响多个区域部分 Azure Storage 基础设施的问题，导致部分存储资源不可用，客户访问受影响资源时出现失败。依赖受影响存储基础设施的其他 Azure 服务也可能出现中断。
>
> **我们目前掌握的情况（What we currently understand）**
>
> 我们发现，负责管理 Azure Storage 底层服务器的软件组件 **Host Agent（RDAgent）** 意外终止或无法启动，导致受影响的服务器进入不健康状态，无法继续响应存储请求。
>
> 我们的初步分析**未发现网络安全事件的证据**。我们在 Host Agent 中发现了 **内存损坏（memory corruption）** 的迹象，这或许可以解释其为何无法启动或维持运行。
>
> 根据问题出现的时间以及暂停部署后新增服务器故障减少的情况，我们认为这些故障**可能与近期的一次软件或配置变更有关**。但我们尚未确认具体的变更项或根本原因，调查仍在继续。
>
> **缓解与恢复进展（Mitigation and recovery）**
>
> 我们在各个区域和服务中看到了强劲的恢复迹象，过去 45 分钟内约有 **50% 受影响的虚拟机（VM）已恢复**。SQL DB、MySQL 及其他数据平台也在持续稳步改善。我们已开始面向下一批存储集群（storage stamps）推广这套恢复流程。该恢复流程设计为跨受影响存储集群并行执行，以便在现有人工恢复工作的基础上加快整体复原速度。我们将继续密切监控恢复结果，以确认已恢复服务器保持健康且存储可用性持续改善。
>
> **后续步骤（Next steps）**
>
> 我们当前的最高优先级是在继续调查 Host Agent 故障根因的同时，安全、大规模地恢复受影响的存储资源。
>
> 随着各区域资源与服务持续恢复，我们正在密切监控推广流程。目前仍有一部分存储集群需要进一步调查与人工恢复介入，相关工作正在并行推进。我们将继续就整体恢复进展或重大节点发布更新。
>
> *最后更新时间：2026 年 12 月 14 日 00:50 UTC（北京时间 08:50）*

## 参考阅读 {#further-reading}

### AWS {#reading-aws}

- [一次 AWS DNS 故障如何级联瘫痪半个互联网](/cloud/aws-dns-failure/)
- [AWS 故障官方复盘报告](/cloud/aws-postmotem/)
- [AWS 东京可用区故障：影响 13 项服务](/cloud/aws-tokyo-outage/)
{.cards .td-cards-list}

### 阿里云 {#reading-aliyun}

- [我们能从阿里云全球故障中学到什么？](/cloud/aliyun/)
- [阿里云：高可用容灾神话的破灭](/cloud/aliyun-ha/)
- [大故障：阿里云核心域名被拖走了](/cloud/aliyun-domain-seized/)
- [草台班子唱大戏，阿里云 PG 翻车记](/cloud/rds-failure/)
- [阿里云故障，CDN 挂了，记得申请 SLA 赔付](/cloud/aliyun-cdn-sla/)
{.cards .td-cards-list}

### 腾讯云 {#reading-tencent}

- [【腾讯】云计算史诗级二翻车来了](/cloud/tencent-epic-fail-2/)
- [腾讯云：颜面尽失的草台班子](/cloud/tencent-disgrace/)
- [我们能从腾讯云大故障中学到什么？](/cloud/qcloud/)
- [10 万用户的软件，因腾讯云欠费 2 元灰飞烟灭？](/cloud/tencent-2yuan/)
{.cards .td-cards-list}

### Azure 与微软生态 {#reading-azure}

- [微软邮箱全球宕机：故障近十小时](/cloud/ms-exchange-down/)
- [全球 Windows 蓝屏：甲乙双方都是草台班子](/cloud/bsod-friday/)
- [GitHub 全站故障，又是数据库上翻的车？](/cloud/github-outage/)
- [OpenAI 全球宕机复盘：K8S 循环依赖](/cloud/openai-failure/)
{.cards .td-cards-list}

### 其他云厂商 {#reading-others}

- [带瘫全球互联网，Google 云 / Cloudflare 全球故障](/cloud/gcp-cf-outage/)
- [删库：Google 云爆破了大基金的整个云账户](/cloud/gcp-unisuper/)
- [Cloudflare 11-18 断网故障复盘报告](/cloud/cf-ck-down/)
- [华为云国际站故障：疑似 IAM 升级故障](/cloud/huawei-iam/)
- [Oracle 云大翻车：传 6 百万用户认证数据泄漏](/cloud/oracle-cloud-leak/)
- [Claude 全球大宕机复盘：导弹还是成功税？](/cloud/claude-outage/)
{.cards .td-cards-list}

### SLA 与下云 {#reading-sla}

- [云 SLA 是不是安慰剂？](/cloud/sla/)
- [拒绝用复杂度自慰，下云也保稳定运行](/cloud/uptime/)
- [专栏：云计算泥石流](/cloud/exit/)
{.cards .td-cards-list}
