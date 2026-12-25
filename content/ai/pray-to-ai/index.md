---
title: "跪着向 AI 之神许愿，出不了下一个 VictoriaMetrics"
date: 2026-12-25
authors: [vonng]
summary: >
  VictoriaMetrics 作者 @valyala 在 X 上呼吁别用 AI 替代软件工程大脑，引来超 200 万浏览与一片群嘲。但编码打字已死，软件工程长存：代码越来越便宜，信任依然昂贵；能超越大师的，从来不是嘴皮子更利索的看客，而是拿起了新武器的下一位大师。
tags: [AI, 软件工程, 开源, 技术评论]
---

12 月 23 日，[VictoriaMetrics](https://github.com/VictoriaMetrics/VictoriaMetrics) 的作者兼 CTO Aliaksandr Valialkin（[`@valyala`](https://x.com/valyala)）在 X 上[发了一条帖子](https://x.com/valyala/status/2135641799796384028)，收获了超过 200 万浏览——以及评论区铺天盖地的嘲讽。

> [!SOCIAL] Aliaksandr Valialkin `@valyala`
>
> If you use AI for code generation because you believe it writes code better than you, there are bad news for you: you lost control of the code and you are quickly becoming useless as a software engineer.
>
> AI is good for learning of a new codebase - ask questions, validate answers and quickly learn from it.
>
> AI is good for quick running various experiments - ask AI for generating the code for the experiment and for running it.
>
> AI is good for quick vibe coding throwaway prototypes.
>
> AI is good as an additional linter for reviewing your own code.
>
> But AI is bad as a replacement for your own brain and software engineering skills. The more you rely on AI for generating the code, the dumber you become as a software engineer. If you have skill issues with writing good code, then use AI for improving the missing skills, not for forgetting the remaining skills.
{avatar="avatar-valyala.webp" date="2026-12-23" url="https://x.com/valyala/status/2135641799796384028" platform="x"}

他的原话很直白：如果你因为觉得 AI 写代码比你好而用 AI 生成代码，那你已经失去了对代码的控制，正在迅速变成一个废柴工程师；AI 适合拿来学习新代码库、跑实验、做一次性原型，或者当个额外的 Linter，但不适合替代你的大脑和软件工程技能。

结果评论区瞬间炸了锅。几条点赞最高的回复，火药味一个比一个浓：大网红 Theo 直接[甩出一句](https://x.com/theo/status/2135994611537727789)“这在 2024 年还挺有说服力，放今天只会让你听起来像个蠢货”；有人[宣称前沿模型早已超越全人类](https://x.com/JagTheHero/status/2135831344626413657)，他的观点至少过时了半年；更有人[直接宣判](https://x.com/aguerrieri/status/2135781117294961026)“还在手写代码的工程师才是废物”。传到中文圈，立党也顺手来了一波[经典反串](https://x.com/lidangzzz/status/2136425133396857043)：声称现在三本文科宝妈在家副业都是给壳牌、波音写操作系统，年入四千万，程序员已经彻底沦为“街边一条”。

翻完这些批判的评论，老冯心里感觉不是滋味。

## 一、先亮底牌：老冯自己也是抡 AI 大锤的“异端” {#laying-my-cards-down}

在有人给我扣上“守旧派”“没用过最新模型”的帽子之前，我先把底牌亮出来。

老冯绝不是什么抗拒 AI 的原教旨主义者。恰恰相反，过去这一年，老冯自己就是把 AI 当大锤、哐哐哐往死里抡的那批人。拿我[接手维护的 MinIO 分支 SILO 对象存储来说](/db/long-live-silo/)，Docker 镜像累计拉取量已经逼近两千万，最近两个月均都超过八百万。但你要问我这背后亲眼看了多少行代码？实话实说：**一行没看**，纯纯是在那挥舞大锤。谁要是敢把我的 Codex 和 Claude 拿走，逼我回去一行一行手敲代码，我第一个跟他急。

![PGSTY SILO 官网首页截图：显示 19,163,203 次 Docker 拉取、5,123 个 GitHub Star、26 份安全公告、57 个发布版本，以及 852 个公开采用或引用 SILO 的项目](silo-home.webp)
{caption="PGSTY SILO 官网实时指标：累计 Docker 拉取量逼近两千万，852 个公开项目采用（图源：silo.pgsty.com）"}

所以，评论区里有一层意思我其实是认的：**单就 Coding（手打代码）这件事而言，绝大多数编码工作确实正在消失。**

其实翻翻 VictoriaMetrics 官方的贡献指南就会发现，人家专门写了 [AI Policy](https://docs.victoriametrics.com/victoriametrics/contributing/#ai-policy)，明确允许用 AI 写代码、补测试、查问题，连披露都不用，唯一的要求是提交者必须理解自己的修改并为此负责。Valialkin 这条帖子之所以被抓着痛打，主要是因为他第一句话就把话说绝了——从“你觉得 AI 写代码比你好”，一步跳到了“你已经失去了对代码的控制”。这显然是个巨大的逻辑跳跃，等于把靶子直接递到了对手手里。老冯现在就觉得，在绝大多数编码任务上 AI 确实比我写得又快又好，但这跟我牢牢攥着系统的控制权，完全是两码事。

但话又说回来，就因为这一处表达过猛，一群人围着一个顶级基础软件作者指指点点，张嘴就是“蠢货”“废物”“过时了”——这股风气，老冯还是觉得坏透了。

## 二、别喝着牛奶骂奶牛：跑分“赢”了，你会换吗？ {#benchmarks-vs-production}

喷子们在敲键盘前，最好先搞清楚自己在喷谁。

Aliaksandr Valialkin 不是什么靠 PPT 混饭吃的嘴炮 CTO。在人工编程的黄金年代，这哥们几乎是单枪匹马用 Go 从零写出了 [VictoriaMetrics](/db/victoria-stack/)。当年在探探，我们手上有五千万左右的时间序列，硬生生堆了十二台 64 核 256GB 的物理机才扛住 Prometheus；后来换成三节点的 VictoriaMetrics，轻轻松松就接了下来，甚至一台顶配物理机都能扛住——内存和磁盘占用直接干到原来的四分之一，查询性能反倒飙到了原来的四倍。

老冯用了他的软件七八年，我是知道他有多牛逼的。**我对这个人的敬意，是可以按台算的。**

[Victoria：吊打业界的可观测性全家桶来了](/db/victoria-stack/)

今天的前沿大模型之所以能顺手写出漂亮的 Go 高性能代码，底子正是几代开源宗师积累下来的海量优秀代码。**不能因为 AI 吃透了前人留下的武功秘籍，你就转头觉得写秘籍的祖师爷是路边一条。** 难道你能使唤 Codex “用 Rust 重写 PG”，就觉得写 PostgreSQL 的那帮人一文不值吗？**AI 能汲取全世界最优秀程序员的智慧，是这个时代的伟大奇观；但如果因此觉得自己就比这些程序员伟大，那实在是滑天下之大稽。** 喝着牛奶嘲笑奶牛落伍，这是技术圈最廉价的傲慢。

肯定有人不服气：老冯你少在这替别人挽尊，VictoriaMetrics 社区版是开源的，源码、设计思路和过去八年的 Issue 全摆在明面上，现在配齐最顶级的模型去“洗”一遍，难道还做不出一个更猛的替代品？

巧了，还真有人这么干了。今年 7 月就冒出来一个叫 [EsMetrics](https://github.com/softalink/esmetrics) 的项目，直接搬出 Claude 当主力工程贡献者，沿用 VictoriaMetrics 的核心数据结构和算法，用 Rust 重写了一遍。单看项目方贴出来的单机自测跑分，确实好像“猛得一塌糊涂”：写入吞吐从 373 万/秒干到了 500 万/秒，写入期间峰值内存从 751 MiB 压到了 179 MiB，十类 TSBS 查询延迟全线下降。

![GitHub 上 softalink/esmetrics 仓库主页截图：README 宣称在 TSBS 基准测试中全面超越 Go 版 VictoriaMetrics，而仓库本身仅有 2 个 Star、1 个 Fork、5 次提交且已 5 个月未更新](esmetrics-github.webp)
{caption="GitHub 上的 EsMetrics 仓库：README 跑分相当亮眼，但现实是 2 个 Star、1 个 Fork、5 次提交，已 5 个月没有动静（图源：github.com/softalink/esmetrics）"}

看跑分，AI 好像已经替人类完成对前辈的翻篇了是吧？但老冯作为一个跟生产环境打了十年交道的 DBA，只问一句实在的话：**现在我手上有五千万条时间序列的生产监控大盘，你觉得我该不该换？你觉得我是否应该把 [Pigsty](https://pigsty.io/) 里面的默认时序数据库换成它？**

除非脑袋被驴踢了，否则我怎么可能干这种事？[PGRUST 也是一个道理。](/ai/rewrite-pg-in-rust/)

特定版本、特定单机负载下的实验室跑分是一回事；存储格式兼不兼容、集群分片稳不稳定、成千上万种刁钻的边缘查询会不会踩雷、出了事有没有人能持续兜底十年，完全是另一回事。借助史上最强的插值机器去刷单点跑分，和做出一个在真实生产负载下经得起长期毒打、值得企业承担迁移成本的工业级替代品，中间隔着一道深不见底的鸿沟。

即使真到了程序员全军覆没的终局，**以 Valialkin 为代表、能定义底层问题并死磕系统物理极限的这批人，也依然是最后一批下牌桌的。**

## 三、编码打字已死，软件工程长存 {#engineering-endures}

这场口水战里最耐人寻味的一幕，其实藏在那些高赞反对者自己身上。仔细扒一下时间线就会发现：双方吵得脸红脖子粗，结果在最核心的底牌上，居然是殊途同归的。

就拿带头嘲讽 Valialkin“听起来像个蠢货”的 Theo 来说。就在他开喷的整整六个小时前，他刚[发帖复盘](https://x.com/theo/status/2135899342976512427)了自己是怎么把 T3 Code（在他自己的重度使用负载下）的 SQLite 存储空间砍掉 80% 的：他先把 Opus、Astra 等顶级模型轮番试了个遍，最好也只能压下来 30%；最后怎么啃下这块硬骨头的？还是他自己亲自上阵——加监控、做性能剖析、翻代码、提假设、拿真实负载跑实验、指挥不同模型交叉查边界，这才干掉了 80%。

> [!SOCIAL] Theo - t3.gg `@theo`
>
> Opus, Astra and Neon were unable to propose changes that made the wins we wanted here. The best they could do was ~30%, and it came with lots of compromises.
>
> To get to my 80% target, I had to:
> - Deeply analyze where space was being used
> - Instrument debug monitoring tools to check what's actually being used
> - Read code (yes really)
> - Come up with my own hypotheses
> - Create test environments where I could confirm my ideas
> - Validate the work against my own real usage
>
> The whole time, Opus and Astra rotated between "but that data is important!" and "I looked at your usage data. You're right. We can trim this."
>
> > [!SOCIAL] Theo - t3.gg `@theo`
> >
> > Been making a bunch of changes to how we store things in sqlite for T3 Code. Result is ~80% reduction in space used for the heaviest users (sample size: me)
> >
> > Live in nightly now. New toggle to delete old tool call outputs in labs. Going to keep making this better!
> {avatar="avatar-theo.webp" date="2026-12-24" url="https://x.com/theo/status/2135891929061863631"}
{avatar="avatar-theo.webp" date="2026-12-24" url="https://x.com/theo/status/2135899342976512427" platform="x"}

更有意思的是，Theo 不仅[庆幸自己是个真懂工程的程序员](https://x.com/theo/status/2135899554205835415)，随后还[主动拿这个案例去反驳 Valialkin](https://bsky.app/profile/theo-mirr.selfhosted.social/post/4g4an45csx422)，抛出了他的核心观点：差劲的工程师搞 Vibe Coding，优秀的工程师听起来像 Valialkin，而顶尖工程师知道，**“只要清楚自己在干什么，就能借助 AI 把产出放大一百倍”**。

这话老冯完全同意。可整场争论最要命的盲区，恰恰就藏在这句轻描淡写的前提里——**你凭什么“清楚自己在干什么”？**

[我在 X 上聊起这事](https://x.com/RonVonng/status/2136380338670796963)的时候，[汪源](https://x.com/wangyuanzju/status/2136419291688050993)在下面留了一句一针见血的评论：**“我们没法想象在没有软件工程的情况下会做得怎么样，因为这都已经成为本能了。”**

> [!SOCIAL] WY `@wangyuanzju`
>
> 我们评价不了这个，因为软工已经深入到我们的骨子里了，所以我们没法体验没有软工会是什么结果
>
> > [!SOCIAL] Vonng `@RonVonng`
> >
> > VictoriaMetrics 的作者/CTO 发了个贴说 AI 不适合替代你自己的软件工程技能，然后下面一堆人在瞎喷他。我觉得他说的没毛病。对着窗口大吼大叫可以让你做出个鹈鹕骑自行车的 Demo，但产出高质量基础软件，即使在 AI Agent 时代靠的还是扎实的软件工程技巧。
> {avatar="img/vonng.jpg" date="2026-12-25" url="https://x.com/RonVonng/status/2136380338670796963"}
{avatar="avatar-wangyuanzju.webp" date="2026-12-25" url="https://x.com/wangyuanzju/status/2136419291688050993" platform="x"}

对干了十几二十年的老炮来说，软件工程就像鱼周围的水，早已内化成呼吸般的条件反射。你觉得自己只是随便动动嘴，其实你随口抛给 AI 的几条约束、对架构边界的直觉、闻到烂代码味道时的警觉，背后压着的都是过去十几年生产事故里血淋淋的教训。

回到我维护 [SILO](/db/minio-silo-1year/) 的经历，一模一样。老冯确实一行代码没看，甚至比过去手写代码时更严苛地执行设计文档、ADR（架构决策记录）和差分测试。但你猜猜，花在 SILO 上的海量 Token 都烧哪儿去了？**整整八成，全砸在了测试和验证上。** 即便有 AI 昼夜不停地干活，维护 SILO 依然占掉了我大约五分之一的工作时间。

[其实没必要上 T3 Code 和 Orca](/ai/orca-overkill/)

说到底，把自己已经炉火纯青的技能外包给 AI，和从头到尾压根没掌握过这些技能，完全是两码事。

Valialkin 真正戳中痛点的，其实是那句拷问：如果你把思考本身都彻底外包了，那你自己还有什么价值？我们这代人现在还能吃过去十几年踩坑攒下的老本——品味与判断力；如果年轻人从第一天起就把思考、调试、验证全外包出去，下一代能扛事的工程师又从哪儿来？他们的品味和判断力又从何而来？

> [!SOCIAL] lidang 立党 `@lidangzzz`
>
> 我觉得他被喷得没毛病，程序员这个职业已经被替代了一年多了，任何技术都没有秘密，AI已经可以写任何代码了，
>
> 现在很多民办三本文科宝妈在家的副业，就是给壳牌、埃克森美孚、波音这种大公司在家远程写操作系统、写大型工业软件，或者给可口可乐这种超大型企业做办公软件，一年收入4000多万。
>
> 程序员已经彻底成为街边一条了，没有任何价值。
>
> > [!SOCIAL] Vonng `@RonVonng`
> >
> > VictoriaMetrics 的作者/CTO 发了个贴说 AI 不适合替代你自己的软件工程技能，然后下面一堆人在瞎喷他。我觉得他说的没毛病。对着窗口大吼大叫可以让你做出个鹈鹕骑自行车的 Demo，但产出高质量基础软件，即使在 AI Agent 时代靠的还是扎实的软件工程技巧。
> {avatar="img/vonng.jpg" date="2026-12-25" url="https://x.com/RonVonng/status/2136380338670796963"}
{avatar="avatar-lidangzzz.webp" date="2026-12-25" url="https://x.com/lidangzzz/status/2136425133396857043" platform="x"}

## 四、代码越来越便宜，信任依然昂贵 {#cheap-code-expensive-trust}

不过老冯觉得，评论区之所以吵成一锅粥，还因为大家把两种物理规律截然不同的软件混为一谈了。

AI 时代，软件正在发生一次彻底的物种分裂：

第一类是**轻验证的应用软件**。小工具、展示页、独立游戏、一次性内部系统。这类软件过去的瓶颈是开发速度和人力成本，看一眼就能验收，崩了大不了明天发个热修。以后动动嘴就能把这类软件批产出来，数量大爆炸，一点毛病没有。

第二类是**基础设施与核心系统**。数据库、存储引擎、操作系统、时序库、支付清算。在这个世界里，**验证成本、可靠性成本和长期兜底的信任成本，往往占据了整个生命周期成本的绝对大头。**

![AI 时代两类软件相对成本结构上下对比图：轻验证应用总成本大幅坍缩，而核心基础设施虽降低了代码生成和单次验证开销，兜底与信任成本依然占据大头](software-split.webp)
{caption="代码越来越便宜，信任依然昂贵（两类软件相对成本结构示意）"}

有人可能会问：AI 不是也能帮你写测试、查 Bug、做形式化验证吗？

没错，AI 确实大幅拉低了单次验证的成本，效率高得惊人；**但问题在于，代码生成的速度膨胀得更快。** 过去花十天写代码、两天做验证；今天十分钟就能倾泻出过去一年才写得完的代码，哪怕花半天做验证，验证也已经从配角变成了卡死整个交付流程的决定性瓶颈。当你一天能生成十几万行代码的时候，你凭什么敢拍胸脯说它们全都能正常工作？

现在 GitHub 上热闹得很，三天两头冒出来一个[“用 Rust 重写 PostgreSQL”](/ai/rewrite-pg-in-rust/)或者“AI 三天重写某某数据库”的项目，轻轻松松刷出几千个 Star，看着好像旧世界明天就要被推翻了。

老冯就问一个最朴素的问题：**这么多高星仓库里，有几个真正扛起了严肃企业的核心生产主库？吹得天花乱坠的各位，自己最要命的生产数据库，切过去了吗？**

[AI 用 Rust 重写 PostgreSQL？别逗了](/ai/rewrite-pg-in-rust/)

你可以让一千个 Agent 连夜并行跑测试，但你没法让一千个 Agent 替你在一千家千奇百怪的企业机房里安稳跑上十年。用 AI 3 天糊出 100 万行能跑起来的代码，今天早已经不再稀奇；难的是在断电、网络分区、磁盘静默损坏、突发流量洪峰的极端炼狱里，守住最后一条数据不丢，难的是三十年如一日地对生产结果兜底负责。**代码正在变得像自来水一样便宜，但建立信任的成本，依然昂贵，而且会越来越贵。**

我们现在最该警惕的，是从一个极端滑向另一个极端。

过去是抱残守缺，把敲键盘当成工匠精神的全部；现在是一群人直接跪在地上，对着提示词框向[“AI 之神”](/ai/ai-cult/)焚香许愿，觉得只要嘴皮子够利索，全世界的软件都能靠许愿许出来，顺手还要踩上一脚那些曾经亲手打下地基的前辈。

Coding 作为一项体力活，确实正在退场。但**高品位（Taste）、硬核的工程纪律，以及对复杂系统做权衡的判断力（Judgment）**，不仅没有贬值，反而在 AI 把噪声和代码泡沫无限放大的今天，变得比以往任何时候都更值钱。

站在两个时代的交界口上，老冯反而比过去更敬重 Valialkin 这样的老派匠人。在那个一砖一瓦全靠双手的黄金年代，是他们用极致的克制与智慧，摸清了基础软件的物理边界，也替今天的大模型写下了最扎实的那批教科书。今天搭着 AI 的顺风车嘲笑他们“过时”，就像坐在喷气式客机里嘲笑莱特兄弟不会造涡扇发动机一样荒唐。

未来的某一天，也许真会诞生一个全方位超越 VictoriaMetrics 的后来者，而且它九成九的代码大概率都是 AI 写出来的。但老冯敢打赌，造出它的人，绝不会是直播间里对着聊天框大呼小叫的网红，也不会是连测试矩阵和架构权衡都懒得搞的“许愿党”。真正能用 AI 砸出下一个奇迹的，依然是那些把软件工程老手艺吃透、线上出了事敢拍胸脯兜底的硬核工程师。

说到底，AI 放大的是人的底色，而不是替你无中生有。跪着向 AI 之神许愿，许不出下一个 VictoriaMetrics；能超越大师的，从来不是嘴皮子更利索的看客，而是拿起了新武器的下一位大师。
