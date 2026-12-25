---
title: "几个配置文件也要上 SaaS？Terraform Cloud 遭入侵，停服 133 小时"
date: 2026-12-15
authors: [vonng]
summary: >
  Terraform Cloud 停服 133 小时，客户被锁在自家账本门外近六天。花大价钱铺了三朵云做容灾，怎么一到改生产，还是共用着别人手里的一把开关？
tags: [云计算, 下云, 故障复盘, 安全]
---

有朋友在微信上催更，让我写写 Terraform 这次的事故。

我第一反应是没转过弯：Terraform 不是个本地命令行工具吗，怎么还能全球一起停服？

Terraform 本身是个好东西。在本地写几个 `.tf` 文件，跑 `terraform plan` 看要改什么，确认没问题再敲 `terraform apply`，它就通过 Provider 调云厂商的 API 把资源建起来，顺手把当前家底记进一个 JSON 文件，默认就是本地的 `terraform.tfstate`。这本账记着代码里每个资源对应云上哪台实例——只要你自己电脑没冒烟，它凭什么停摆？

翻开安全通报才明白，停的是 HashiCorp 的托管服务 **HCP Terraform**，也就是原来的 **Terraform Cloud**。

HashiCorp 在这套 SaaS 里发现了未授权访问，只能主动拉闸停服。按[官方状态页](https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W)的时间算，从 12 月 9 日 16:13 到 12 月 15 日 05:33（UTC，下同），前后 **133 小时 20 分钟**，将近六天。

![HashiCorp Services Status：HCP Terraform 遭遇未授权访问全面停服及 12 月 15 日恢复后的加固措施](hashicorp-status.webp)
{caption="HashiCorp 官方状态页：HCP Terraform 因未授权访问全面停服 133 小时 20 分钟，并于 12 月 15 日恢复"}

这六天里，你的云主机照跑，数据库也没挂，停掉的是变更。假设这时业务流量暴涨，急着给数据库加两台只读副本，平时靠 Terraform Cloud 干活的那条流水线突然跑不了了。你说这还不简单，先去云控制台手工加两台，回头再补账呗？

问题是，**你连自家的账本都拿不回来。**

## 卖保险柜的，栽在自家机器人手上 {#compromised-bots}

事情先发生在 12 月 5 日的 HashiCorp 持续集成系统（CI）里。

打头阵的是一个名叫 `hc-github-team-secure-vault-core` 的 GitHub 机器账号。一家卖密钥保险柜的公司，给机器人起名时把 `secure` 和 `vault` 占了个全，结果偏偏是它被拿来往 Vault 仓库里推了恶意工作流。[StepSecurity 翻了两个涉事账号的公开记录](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline)：俩账号分别建于 2021 年和 2020 年，都不是权限收敛、方便审计的 GitHub App，而是拿普通 GitHub 用户账号改成的机器用户。前者平时甚至直接往 Vault 的主干和发布分支推代码，另一个 `hashibot-web` 长期负责文档同步。

![StepSecurity 复盘报告：两个涉事账号均为 2020–2021 年创建的普通机器用户账号，并非 GitHub App](stepsecurity-bots.webp)
{caption="StepSecurity 调查报告：两个涉事机器人账号均为 2020–2021 年创建的普通机器用户，而非权限收敛的 GitHub App"}

据 [Aikido 的调查](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk)，不到六个小时，这两个账号往 12 个仓库推送了恶意工作流和测试代码，伪装成 `docs-check` 一类的常规检查，涉及 Vault、Packer、开发者门户，以及 AWS、Azure、Google Cloud 的官方 Provider。部分任务被拦下等待审批后，攻击者在约 80 分钟内连换几种手法，其中一招是把凭据经 Base64 或十六进制编码后打进公开日志，绕过日志脱敏；至少 6 个仓库的 CI 环境出现了凭据外传的迹象。

12 月 7 日，Aikido 公开披露此事，HashiCorp 当天发布公告 [HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)，限制新版本发布。好在随后核查了签名与发行记录，没发现签名密钥 `Signore1` 失陷或外泄的证据，受查的官方发行包和 Provider 也通过了完整性校验。

只用本地版 Terraform 的同行也别急着看热闹，平时拉下来的官方 Provider 走的正是这条发行链。当年分叉出去的 OpenTofu 反应比谁都快，首份 CI 公告发出约 2 小时 37 分钟后，社区就[合并了 PR #6972](https://github.com/opentofu/registry/pull/6972)，干脆利落地暂停同步 `hashicorp` 和 `opentofu` 两个命名空间下的 Provider 与模块元数据。

![GitHub opentofu/registry PR #6972：HCSEC-2026-64 发布约 2 小时 37 分钟后合并，暂停上游同步](opentofu-pr.webp)
{caption="OpenTofu 社区反应迅速：在 HCSEC-2026-64 发布仅 2 小时 37 分钟后合并 PR #6972 暂停上游同步"}

所有人刚松半口气，两天后的 12 月 9 日，HashiCorp 在同一份公告里又更新了第二件事：HCP Terraform 发现未授权访问，暂停服务。

平台直到 12 月 15 日 05:33 才重新上线。按官方公告列出的善后清单，这几天他们重建了托管和部署 HCP Terraform 的基础设施，轮换了相关凭据和密钥，调整了服务之间的网络分段和信任策略，把自家 GitHub 组织里的机器人全清了，恢复时还顺手关掉了所有工作区的 `auto-apply`，由客户自己决定什么时候复工。

这笔重建的账有多大，大家看得见。可那两个账号最早是怎么丢的，CI 的事跟 HCP 的事到底有没有关系，客户的 state 有没有被人翻过，截至恢复公告仍未交代。

## 门外的 133 小时：定期通报与消失的周末 {#locked-out-133h}

HashiCorp 在停服公告里答应会“定期通报恢复进展”。把官方公告的更新时间抄下来算算间隔，数字自己会说话：

| 时间（UTC） | 公告内容 | 距上次通报 |
| --- | --- | ---: |
| 12 月 9 日 16:13 | 通报未授权访问，暂停服务 | — |
| 12 月 11 日 18:25 | 一小部分客户受到影响，已单独通知，继续停服 | 50 小时 12 分 |
| 12 月 14 日 19:31 | 预计 12 月 15 日 01:00 前恢复 | 73 小时 6 分 |
| 12 月 15 日 05:33 | 宣布恢复，关闭所有工作区的 `auto-apply` | 10 小时 2 分 |
{.wide caption="HCP Terraform 133 小时停服期间的官方公告时间与间隔"}

这就是大厂眼里的“定期”。头一等，50 小时 12 分；再一等，73 小时 6 分。**这份公告头一回给出预计恢复时间，离宣布停服已经过去了 123 小时 18 分。** 连早已离开公司的联合创始人 [Mitchell Hashimoto](https://x.com/mitchellh/status/2131409696053461387) 都忍不住出来说，这次沟通“烂透了”（absolutely horrible）。

查清入侵路径得花时间，我理解。可今晚的变更是往后挪两个钟头，还是现在就叫人回来另搭一套环境？这个决定，等不了五天。

顺便说一句，公告里“一小部分客户受到影响”指的是入侵核查结果；停服波及的是全球所有客户，状态页上挂的是 `Full outage`。

12 月 10 日，有客户在 [HashiCorp 官方论坛](https://discuss.hashicorp.com/t/discussion-of-hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78875)上催问 API 什么时候恢复。他们公司有一大批工作区，想核对 state 里到底存了哪些凭据好安排轮换，可门锁死了，连 state 都读不到。用过 Terraform 的人都清楚，哪怕平台加密存 state，哪怕代码里给变量打了 `sensitive` 标记，数据库密码、API 密钥和证书私钥照样可能原样记在账本里。

![HashiCorp Discuss 客户原帖：停服锁死后无法读取 state 文件，无从核查哪些凭据需要轮换](discuss-lockout.webp)
{caption="HashiCorp 官方论坛客户反馈：平台锁死导致连 state 都读不到，无法盘点需要轮换的凭据"}

数据管理公司 Ataccama 是另一个活生生的例子。他们的 CTO Jiří Brunclík 接受 [TechTarget 采访](https://www.techtarget.com/news/hashicorps-sparse-crisis-comms-erode-customer-trust/877236/)时说，停服几小时内，团队就撤掉了 HCP 对自家 AWS 和 Azure 环境的访问权；到 12 月 13 日上午，可能受影响的密钥全部轮换完毕，也没查到滥用证据。可平台依然没恢复，state 拿不回来，他们只好自己重建，不少同事的周末就这么搭进去了。

猜猜他们接下来怎么办？已经在换供应商了，新选的服务支持客户自带加密密钥，还打算把关键基础设施数据自己另存一份。

老冯对后面这半句尤其在意：**钥匙在你手里，可门关了，账本拿得出来吗？** 自带密钥防的是别人偷看，这次坑人的是平台停服时你自己读不到，这只能靠手里另留一份来解。

代码都在 Git 里，重建 state 为什么还是这么折腾？因为代码里的资源名和云上真实实例 ID 的对应关系，只记在 state 这本账里。拿着空账本跑 `plan`，Terraform 就可能把已经跑在云上的机器列成待新建资源。回到开头那两台只读副本：要是你等不及先在云控制台手工建了两台，事后只在 Git 里补上配置，Terraform 怎么知道你写的就是刚建好的那两台？不把现有实例导入 state、把状态漂移对平，下一次变更照样会打架。所以恢复服务时官方先关掉全局 `auto-apply`，这一点我赞成——六天没见，复工前确实得先对账。

## 都选了 Local，怎么还得等你上线？ {#local-mode-trap}

“几个配置文件”这话是有点刻薄。几十个团队一起改生产，审批流、权限控制、策略检查和合规审计都是实打实的需求，为治理付费没毛病。但很多团队以为自己留了后手，最后才发现最要命的那本账依然攥在别人手里。

比如代码放内网 Git，CI 是自建的，连 HCP 工作区的执行模式都特意选了 `Local`，心想命令都在自家机器上跑，这下总稳了吧？翻一下[官方文档](https://developer.hashicorp.com/terraform/cloud-docs/workspaces/run/remote-operations)：`Local` 模式下，**state 的读写依然要经过 HCP**。换成在自己机房部署 HCP Agent 也一样，干活的是自家服务器，派活儿的还是外面的 SaaS。代码自己管、变更自己跑，唯独把这本 JSON 账本托管出去了，上游一关门，照样连个 `plan` 都跑不动。

厂商当然有足够的动力把你往托管服务里带。翻开 HashiCorp 的 [2024 财年年报](https://www.sec.gov/Archives/edgar/data/1720671/000162828024012350/hcp-20240131.htm)，Terraform 和 Vault 两款产品贡献了超过 88% 的营收；全公司的云托管服务当时只占 13%，一年却涨了 62%，被年报列为重要增长方向。再串一下这几年的动作：2023 年推出按托管资源数计费，同年改用 [BSL 协议](https://www.hashicorp.com/en/bsl)限制特定竞争性托管业务，逼出了 OpenTofu；去年 2 月，IBM 以 [64 亿美元企业估值收购 HashiCorp](https://newsroom.ibm.com/2025-02-27-ibm-completes-acquisition-of-hashicorp,-creates-comprehensive,-end-to-end-hybrid-cloud-platform)；今年 3 月底，按用户数算的老免费套餐退场，新免费档保留 500 个托管资源额度。换你当 CEO，你想把客户往哪儿带？

买方也有自己的算盘。采购一套自带 SOC 2 审计材料的服务，通常比跟审计师解释半天自建流程省事。IT 圈有句老话，“没人因为买 IBM 被开除”，现在买 Terraform Cloud 倒真成了买 IBM。会不会被开除老冯不知道，但看 Ataccama 的遭遇，**买 IBM，保不住你的周末。**

## 兔死狐悲：日常可以外包，自救开关不能 {#recovery-switch}

聊起这件事，身边几个做云服务的朋友都挺紧张。两个月前，[TiDB Cloud 刚披露过一起服务账号凭据失窃事件](https://www.pingcap.com/trust-hub/security/security-update-october-2026/)，波及部分内部系统及客户账户、账单元信息；这次轮到以 Vault 和 Terraform 立足的老牌基础设施厂商，停服六天、重建底座才缓过一口气。我在[《当云被打成筛子》](/cloud/blackwall/)和[《当互联网真被打成筛子》](/cloud/net-attack/)里写过，攻防失衡正在放大集中式 SaaS 的连带风险。去年的 [Salesloft Drift 事件](https://www.cybersecuritydive.com/news/hackers-steal-data-salesforce-instances/758676/)就是前车之鉴：上游失守、OAuth 令牌外泄，Google 威胁情报分析师估计受影响的组织可能超过 700 家。

针对这类风险，用 [OIDC 动态凭据](https://developer.hashicorp.com/terraform/cloud-docs/dynamic-provider-credentials) 替代长期云密钥完全应该，在内网部署 Agent 也确实省掉了公网入站端口。但这些防的是凭据泄露，管不了可用性。就算你把安全最佳实践全做满——没有长期密钥，不开入站端口，Agent 也跑在自己机房——我只问一句：HCP Terraform 停服这 133 个小时里，你们还能正常改生产吗？机房里那台 Agent，明天照样得上外面领活儿。

这回 HashiCorp 明确确认，自托管的 Terraform（包括本地开源版与 Terraform Enterprise）未受 HCP 未授权访问影响；Aikido 的记录也提到，12 月 5 日的 CI 攻击里，HashiCorp 内部 CI 使用的 Vault 拒绝了来自 GitHub 托管 Runner 的连接。

自建当然也不自带免死金牌。自己搭一套 GitLab、CI 和 PostgreSQL，搞不好一样攒出个内部单点，照样可能因为手滑或凭据泄露停摆。区别在于：自家系统挂了，谁来接管、从哪恢复、要不要重建，决定权还在自己手里，不用坐等别人的公告。**你可以把日常运维外包出去，但别把出事时自救的能力也一并外包了。**

## 下云的第一步，是拿回控制面 {#reclaim-control-plane}

这几年聊下云，大家习惯先算经济账。HashiCorp 这 133 个小时算的是另一笔账：哪怕算力和带宽暂时还租在公有云上，控制面也得留出独立接管的退路——包括代码、流水线、state 和生产授权。

对已经有内网 Git、CI 和数据库的团队来说，把 state 收回来并没有多复杂，审批与权限直接复用现有的 MR 流程就行。Terraform 原生支持 [`pg` backend](https://developer.hashicorp.com/terraform/language/backend/pg)，用 PostgreSQL 的咨询锁防并发写入，用数据库事务保证 state 完整落盘；习惯对象存储的可以选 [`S3` backend](https://developer.hashicorp.com/terraform/language/backend/s3)，显式打开桶版本控制和 `use_lockfile`，并拿自己当前的版本实测一遍并发抢锁和误删恢复。

比如我自己维护的开源项目 [Pigsty](https://pigsty.cc/) 和 [Silo](https://silo.pigsty.cc/)，就分别可以用来搭这两种后端。至于高可用、备份恢复和并发锁到底靠不靠谱，别听任何厂商吹，老冯说的也一样，自己拉闸测一次才算数。

暂时离不开 Terraform Cloud 的团队，至少给关键工作区的 state 留一份能独立取用的加密备份。老冯干数据库的，听到“平台有历史版本备份”习惯多问一句：**原平台挂了，你的备份还拿得出来吗？** HCP 里存的历史版本，得等它重新开门才能下载，停服那六天里解不了近渴。

> [!WARNING] 应急接管前的双锁警告
> 备份能捞出昨天的账本，**云上的机器可不会跟着回到昨天。** 真要拿独立备份应急接管，跟数据库主备切换一个道理。两份 state 各有各的锁，谁也锁不住谁，管的却是同一批资源；接管前务必确认原流水线已停止写入、且没有仍在执行的变更，等平台恢复后先把两边的账对平再切回去。

下回做多云容灾演练，先别忙着拔机房网线，拿今天的真题演一遍就行：假设 Terraform Cloud 登不上，API 不通，业务又催着要加开头那两台只读副本。值班的同事从哪儿拿账本？谁来审批，走哪条备用通道去建？六天后平台恢复，怎么把这两台副本认回来？掐着表，真走一遍。

要是演练的第一步就只能坐等厂商开门，那你花大价钱给生产买了三朵云，**给变更留的还是一个开关。**

## 参考阅读 {#further-reading}

### 云安全、AI 漏洞与 SaaS 控制权 {#reading-saas}

- [当云被打成筛子](/cloud/blackwall/)
- [当互联网真被打成筛子](/cloud/net-attack/)
- [你的 SaaS，别人的开关](/cloud/slack-exit/)
- [单租户时代：SaaS 范式转移](/cloud/single-tenant-saas/)
- [开源渡劫：PG 小版本发布，修复 52 个漏洞](/pg/minor-earthquake/)
- [聊聊开源软件供应链信任问题](/db/tuna-mirror-site/)
{.cards .td-cards-list}

### 公有云与核心服务故障复盘 {#reading-outages}

- [微软 Azure 全球大故障：存储代理崩溃，九成区域告警](/cloud/azure-failure/)
- [微软邮箱全球宕机：故障近十小时](/cloud/ms-exchange-down/)
- [Cloudflare 11-18 故障复盘报告](/cloud/cf-ck-down/)
- [一次 AWS DNS 故障如何级联瘫痪半个互联网](/cloud/aws-dns-failure/)
- [带瘫全球互联网，Google 云 / Cloudflare 全球故障](/cloud/gcp-cf-outage/)
{.cards .td-cards-list}

### 开源断供、SLA 与下云实践 {#reading-cloud-exit}

- [Redis 不开源是“开源”之耻，更是公有云之耻](/db/redis-oss/)
- [KubeSphere：开源断供背后的信任危机](/cloud/kubesphere-rugpull/)
- [MinIO 周年祭：如何让死掉的开源项目重生](/db/minio-silo-1year/)
- [云 SLA 是不是安慰剂？](/cloud/sla/)
- [云下高可用秘诀：拒绝复杂度自慰](/cloud/uptime/)
- [下云数据库自建：从手艺活到工业化](/cloud/self-hosting-industrialized/)
- [专栏：云计算泥石流](/cloud/exit/)
{.cards .td-cards-list}
