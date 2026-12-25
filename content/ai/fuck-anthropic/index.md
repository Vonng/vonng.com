---
title: "Anthropic 终于活成了最讨人厌的样子"
date: 2026-12-21
authors: [vonng]
summary: >
  Anthropic 宣布从下一代 Claude Opus 起封杀外部用户的 LLM 预训练研究，同时内部研究模型不受限制，48 小时内引爆全球开发者 #DeClaude 退订潮与 MIT + NO CLAUDE 抗议许可证。梳理 72 小时群嘲现场的原始出处与经典截图，以及老冯的务实应对。
tags: [AI, Claude, 开源, 技术评论]
---

刚刚过去的这个周末，全球开发者社区把 Anthropic 骂穿了。

如果你这两天刷过 X、Hacker News 或者 Reddit，满屏都是怒火和 **#DeClaude**（去 Claude 化）的退订截图。12 月 19 日的 Hacker News 首页前十，批斗 Anthropic 的帖子直接霸占了三个席位，单帖评论动辄飙破八九百条（[主贴一](https://news.ycombinator.com/item?id=50965083)已冲上 2,900+ 赞、950+ 条评论，[官方公告讨论贴](https://news.ycombinator.com/item?id=50960304)也超 800 赞）；工程师 [Tejas Kumar 抽样统计了三大社区 374 条高热评论](https://tej.as/blog/who-controls-ai)，结果惨不忍睹：**291 条痛骂反对，只有 8 条支持；X 上点赞最高的 90 条热评里，支持率干脆是零。**

![Tejas Kumar 对 X、Hacker News 与 Reddit 三大社区 374 条高热评论的立场统计：291 条反对、75 条中立、仅 8 条支持，其中 X 平台前 90 条热评支持率为 0%](tejas-sentiment.webp)
{caption="Tejas Kumar 抽样统计三大社区 374 条热评：291 条反对、8 条支持，X 平台前 90 条高热回复支持率为 0%（图源：tej.as）"}

短短 48 小时，图灵奖得主 [Yann LeCun 下场喊“去 Claude 化”](https://x.com/ylecun/status/2134295429923676256)，CMU 副教授直接退了整个课题组的订阅，连自家投资方兼核心芯片供应商英伟达都忍不住在官号发帖阴阳怪气；GitHub 上更是冒出了一份点名封杀 Anthropic 的许可证 [MIT + NO CLAUDE](https://github.com/the-shop/mitnc)，两天不到就被 8,900 个仓库挂了上去，主仓库 Star 数一路飙破 1.7 万。

一家市值刚刚站上 2 万亿美元的当红 AI 巨头，到底干了什么天怒人怨的蠢事，能在一个周末里把自己搞成全行业的公敌？

## 一、一句载入史册的混账话 {#one-brazen-sentence}

先把时间线倒回几天前，看看 Anthropic 是怎么亲手点爆这颗雷的。

12 月 15 日，Anthropic 刚兴冲冲地发布报告[《Evidence from scaling agents at Anthropic》](https://www.anthropic.com/institute/scaling-agents)，公布了一组内部数据秀肌肉：今年 2 月，Claude 主导的工作占公司 AI 研发还不到 1%，8 月飙升到了 26%；到了 10 月，公司内部平台上同一时间跑着约 4.3 万个 AI 智能体。

仅仅过了三天，12 月 18 日，Anthropic 联合创始人、负责模型扩展风险（Responsible Scaling Officer）的 Sam McCandlish 在[官网](https://www.anthropic.com/news/expanding-safeguards-ai-research)和 [X](https://x.com/Sam_McCandlish/status/2134118897267728668) 同步发了一篇公告[《扩大我们对 AI 研究的防护措施（Expanding our safeguards on AI research）》](https://www.anthropic.com/news/expanding-safeguards-ai-research)，宣布从下一代 Claude Opus 开始，默认拦截所有外部用户的大语言模型预训练研究请求——精准覆盖 **预训练数据、分词器、模型架构、优化器、规模扩展规律（Scaling）** 五大核心方向。哪怕你只是个高校学生或业余爱好者，打算在家里捣鼓一个一两亿参数的小玩具模型，照拦不误。

真正把全网开发者气到血压拉满的，是公告里白纸黑字写着的那句名言：

> [!QUOTE] Sam McCandlish · Expanding our safeguards on AI research（2026-12-18）
>
> **“Our internal research models do not have these limits.”**（我们内部的研究模型不受这些限制。）

![Anthropic 官方公告《Expanding our safeguards on AI research》原文截图，明确写道：“Our internal research models do not have these limits, for reasons I explain below.”](anthropic-safeguards.webp)
{caption="载入史册的官方原话：“我们内部的研究模型不受这些限制。”（图源：anthropic.com）"}

翻译成人话就是：这玩意儿太危险了，会毁灭人类，所以全世界的外部研究者、开源作者、高校学生和付费客户都不许碰；但我们自己内部开着 4.3 万个智能体疯狂迭代下一代 Claude，那是绝对安全、合情合理、功德无量的。

更绝的打脸来自 Anthropic 自己的 [IPO 招股书（SEC 备案文件）第 4.2.5 节](https://www.sec.gov/Archives/edgar/data/2130357/000162828026073040/anthropicpbc-fwpxeeaprospea.htm)（*Claude is Accelerating Our Ability to Close the Loop*）：写给华尔街投资人看时，它眉飞色舞地吹嘘“每一代 Claude 都能帮我们开发下一代，能跑实验、洗数据、找省算力的算法，不断巩固我们的领先优势”；转身面对掏钱买单的开发者，同一项能力立刻变成了“灾难性扩散风险”。评估风险的是它，划定红线的是它，拥有豁免权的是它，把竞争对手按死在起跑线上赚走两万亿市值的还是它。

而且这根本不是什么偶发失误，而是过去一年半步步紧逼的精准阉割：

2025-06 / 10
: **条款扎篱笆**：先在商业和消费条款里禁止拿输出训练竞争模型。

2026-06
: **静默削弱**：Fable 5 上线时使出最阴损的一招，不弹提示、不告知用户，暗中把回答调烂，直到这个月才在[公告](https://www.anthropic.com/news/expanding-safeguards-ai-research)里轻飘飘认了个错。

2026-11-09
: **权重阉割**：[Fable 5.2 和 Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) 直接在训练阶段把公开模型的研发能力阉割进权重里。

2026-12-18
: **一刀切硬拦截**：官方应用强制降级回老模型，而按现行 API 计费规则，部分被拒请求甚至没吐出一个字照样扣你的钱。
{.timeline}

荒唐到什么地步？斯坦福著名的开源大模型公开课 [CS336（Language Modeling from Scratch）](https://cs336.stanford.edu/)，第一、三、四份作业刚好精准命中全部五项禁令，以后学生交作业还得先过一遍 Anthropic 的政审？AI Toolkit 维护者 [Ostris 吐槽自己每月 200 美元的 Claude 要沦为砖头](https://x.com/ostrisai/status/2134145332175122462)，Anthropic 员工 [Edwin Arbus 跑来回复了一通“得看你图像分词器的具体方法，实在不行用老版本 Opus 5.5 凑合”的官腔](https://x.com/edwinarbus/status/2134350677040374067)，把 Ostris 气得直接[回怼](https://x.com/ostrisai/status/2134369622396903471)：“**我做的是个图像分词器，又不是炸弹！**”

![Anthropic 员工 @edwinarbus 称需要查看图像分词器的具体方法，AI Toolkit 作者 @ostrisai 怒怼：Google 不需要审查我的方法，因为我做的是图像分词器，又不是炸弹](ostris-not-a-bomb.webp)
{caption="年度名场面：Anthropic 员工称“得先看你图像分词器的具体方法”，AI Toolkit 作者 Ostris 直接回怼：“我做的是图像分词器，又不是炸弹！”"}

最让人笑掉大牙的黑色幽默发生在 9 天前：12 月 9 日，Anthropic 自家对齐团队刚发论文[《Pretraining Data Can Play a Large Role in Misalignment》](https://alignment.anthropic.com/2026/pretraining-misalignment/)，说模型异常行为可能源于预训练数据，强烈建议开发者去研究和过滤预训练数据。结果 9 天后，“预训练数据研究”赫然上了封禁清单。自己发的安全论文都不让外部实验室复现，这叫哪门子安全？

## 二、72 小时群嘲现场：社区是怎么把 Anthropic 骂穿的？ {#community-backlash}

这一轮反噬之所以来势汹汹，是因为社区和业界大佬们的炮火精准戳穿了 Anthropic 的每一层画皮。刷完这几天的讨论，精华全在下面这四轮暴击里：

### 1. 扒祖坟式打脸：谁把 Transformer 摊在桌上的？ {#historical-receipts}

冲上 Hacker News 热榜的软件工程师 [Mark Kretschmann（`@mark_k`）](https://x.com/mark_k/status/2134189805395120497) 嘴极损，单条推文狂揽 3.8 万赞、122 万浏览，转到 [Hacker News](https://news.ycombinator.com/item?id=50965083) 后直接飙破 2,900 分、950 条评论。他上来就嘲讽：**Anthropic 真是走了大运，2017 年发明 Transformer 的 Google 研究者没像你们这么担心“发现外传会毁灭世界”！** 照你们这逻辑，递归自我改进好像只在 Anthropic 办公室外面才会威胁人类？既然帮开发者改进模型太危险，那开发者凭什么还要继续帮 Anthropic 改进模型？

![Hacker News 热榜高赞帖《Anthropic is becoming one of the greatest threats to scientific freedom》，获得 2904 points 和 953 条评论，高赞首评翻出 1501 年教皇亚历山大六世试图全面管控印刷机的历史教谕](hn-scientific-freedom.webp)
{caption="Mark Kretschmann 的抨击在 Hacker News 飙破 2,900 赞、950+ 评论；高赞首评直接翻出 1501 年教皇试图全面管控印刷机的教谕，讽刺拉满"}

- [《Attention Is All You Need》](https://arxiv.org/abs/1706.03762)合著者 [Łukasz Kaiser（`@lukaszkaiser`）亲自下场](https://x.com/lukaszkaiser/status/2134130782893699114)，一针见血地指出这事跟安全毫无关系，就是为了排挤潜在竞争者；
- Keras 作者 [François Chollet（`@fchollet`）直接点名](https://x.com/fchollet/status/2134320626232123636) JAX、Transformer 和过去十年的公开发表传统——别忘了前沿是站在巨人肩膀上的；
- 而整个事件里最现世报的巧合，是亲手签发禁令、把 scaling 划进禁区的 Sam McCandlish，恰恰就是 2020 年那篇奠定大模型时代的[《规模定律（Scaling Laws）》论文](https://arxiv.org/abs/2001.08361)的主导作者之一——六年前靠公开论文封神，六年后不准后人研究，这脸打得啪啪响。

Elixir 语言创造者 [José Valim（`@josevalim`）](https://x.com/josevalim/status/2134608786815902004) 把它过去几年的丑事串成了一条线，骂得极其透彻：拿别人知识（包括通过 BT 下载盗版书建藏书库）的时候，支持者说“知识应当自由”；自己疯狂扩张商业规模的时候，说“做有效安全研究必须冲在最前面”；等轮到制定行业规则时，它又摇身一变成了游说华盛顿、呼吁立法强制 [60–90 天等待期](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)的最大推手。总之，无论话术怎么变，最后把权力全攥进自己手里的理由它总能编出来。

### 2. 戳穿“安全”遮羞布：这就是把竞争包装成道德问题 {#safety-fig-leaf}

Redis 作者 [antirez（`@antirez`）转发时只留了一句话](https://x.com/antirez/status/2134296749510406160)，精准得像手术刀：**“How to use more initial GPUs for a lock-in（如何把起跑时多出来的那批 GPU，变成别人永远摆脱不掉的锁定）。”** 懂工程的都明白他在骂什么——算法省一半算力，叠加三次就是八分之一，这是小团队追赶大集群的唯一活路，Anthropic 封杀的根本不是什么末日武器，而是别人追赶它的“算力倍增”机会。

> [!SOCIAL] David Sacks `@DavidSacks`
>
> The greatest trick Anthropic pulled was defining competition (“racing”) as a core safety problem. Once that frame is locked in, every anti-competitive move becomes a safety measure by definition. Their monopoly is necessary for your protection.
>
> （Anthropic 玩得最绝的一招，就是把“竞争”定义成核心安全问题。一旦这个框架钉死，任何反竞争垄断行径就自动成了安全措施——“为了保护你，我们必须垄断”。）
{avatar="avatar-davidsacks.webp" date="2026-12-19" url="https://x.com/DavidSacks/status/2134348402674766170" platform="x"}

- 前白宫 AI 沙皇 [David Sacks 一语道破](https://x.com/DavidSacks/status/2134348402674766170)（第二天还专门发了篇[讽刺祷文“赞美 Dario 神皇”](https://x.com/DavidSacks/status/2134689989976060101)，狂揽 2.4 万赞）；
- Epic Games CEO Tim Sweeney 毫不客气，[斥之为“彻底精神错乱的商业行为（totally unhinged business practice）”](https://x.com/TimSweeneyEpic/status/2134425356446601227)——想象一下 Epic 禁止用虚幻引擎开发竞品是什么德行；他还在[另一条回复里补刀](https://x.com/TimSweeneyEpic/status/2134306571178139792)，称这跟苹果拿产品限制压制竞争如出一辙，但 Anthropic 不会有苹果当年的宽限期；
- 面对 Anthropic 装委屈说“我们少卖订阅自己也吃亏”，开发者 [Daniel Feuling（`@dfeuling_`）直接拆台](https://x.com/dfeuling_/status/2134168098533970059)：少卖几份订阅是小钱，延缓未来竞争对手成长赚的可是大钱，拿前者装圣母骗鬼呢？
- 研究者 [Nathan Lambert（`@natolambert`）直接晒出退订截图](https://x.com/natolambert/status/2134323421626404967)，并在长文[《Anthropic's guardrails against open science》](https://www.interconnects.ai/p/anthropics-guardrails-against-open)里点破了最致命的逻辑死穴：算法便宜一半，大学实验室也能多做一倍的安全对照实验。当外部研究者连训练模型的经验都被剥夺了，以后巨头拿报告糊弄监管机构，谁还有能力拆穿它？（顺便一提，Anthropic 吹嘘请了独立机构 METR 做评估，结果 [METR 报告](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)开篇就自己戳穿了：顶层结论让发了，但支撑结论的最关键证据大部分被 Anthropic 删节了。）

![研究者 Nathan Lambert 晒出的 Claude Max 退订确认邮件截图：“Your Claude Max subscription was canceled”](natolambert-declaude.webp)
{caption="Nathan Lambert 晒出 Claude Max 退订邮件：“Farewell, Claude.”（图源：@natolambert）"}

普通开发者的愤怒则更加扎心。HN 用户 [`dannyw` 退订时吐槽](https://news.ycombinator.com/item?id=50964323)，自己纯粹业余复现论文，最多只训两亿参数的小模型，现在模型再小也没用了；EXO Labs 联合创始人 [Alex Cheema（`@alexocheema`）直接骂它“反人类（misanthropic）”](https://x.com/alexocheema/status/2134183019128947092)，指出以后工程师每次开工前都得提心吊胆猜一猜：我敲下哪个技术名词，助手又会突然罢工？

### 3. 盟友反水、科学界拍案，连“安全派”都拆它的台 {#allies-and-science}

最让 Anthropic 挂不住脸的，是连自家投资方兼核心算力供应商 **英伟达** 都下场暗讽了。[`@NVIDIAAI` 官方账号](https://x.com/NVIDIAAI/status/2134458337437864235)配发黄仁勋力挺开源的访谈视频，留下一句：**“Trying to restrict research confuses us（试图限制研究让我们感到困惑）。”** 播放量瞬间飙破 515 万。[马斯克火速点赞“Good point（说得好）”](https://x.com/elonmusk/status/2134520549023871275)，此前更[补刀痛批 Anthropic 护栏的“爆炸半径太大”](https://x.com/elonmusk/status/2134151355094782252)，连 Tim Sweeney 做数学研究都能被误伤封号，动不动牵连跟它毫无竞争关系的正常软件开发。

![英伟达官方账号 @NVIDIAAI 发布黄仁勋访谈视频并配文“Trying to restrict research confuses us.”，浏览量突破 515 万，马斯克在下方直接回复“Good point”](nvidia-confuses-us.webp)
{caption="英伟达官号下场阴阳怪气（515 万浏览、6.7 万赞），马斯克紧跟一句“Good point”"}

学术界和开源圈更是直接掀桌子：

- 斯坦福教授 [Stefano Ermon（`@StefanoErmon`）截出官方担心“发现扩散”的原文](https://x.com/StefanoErmon/status/2134144679306481854)，回敬了本次风波最有分量的一句话：**“The spread of discoveries is the point of science（传播发现，正是科学的目的）。”** 前 Google 首席科学家 [Jeff Dean 随即公开转发力挺](https://x.com/JeffDean/status/2134743412075024535)；
- CMU 副教授[熊辰炎（`@XiongChenyan`）二话不说直接取消了整个课题组的 Claude 订阅](https://x.com/XiongChenyan/status/2134148604495647143)——学术界本来就不该把研究轨迹白白送给 Anthropic（`ANT`）；
- 图灵奖得主 [Yann LeCun 转发点赞 `Time to declaude 💯`](https://x.com/ylecun/status/2134295429923676256)；Hugging Face CEO [Clément Delangue 警告把极端权力集中在极少数人手里才会让世界更不安全](https://x.com/ClementDelangue/status/2134178008927748568)，联合创始人 [Thomas Wolf 更是气得直接喊着要写一份“全世界免费用、唯独拉黑 Anthropic”的许可证](https://x.com/Thom_Wolf/status/2134292257842884803)。

> [!SOCIAL] Jeff Dean `@JeffDean`
>
> Well said, @StefanoErmon. The spread of scientific discoveries and the ability to discover things more easily is at the heart of our mission at Discovery Loop.
>
> > [!SOCIAL] Stefano Ermon `@StefanoErmon`
> >
> > “Much of the danger comes from the risk of discoveries spreading.”
> >
> > The spread of discoveries is the point of science. Never been a stronger argument for open models and open research.
> {avatar="avatar-stefanoermon.webp"}
{avatar="avatar-jeffdean.webp" date="2026-12-20" url="https://x.com/JeffDean/status/2134743412075024535" platform="x"}

> [!SOCIAL] Yann LeCun `@ylecun`
>
> @alexocheema "Time to declaude"
> 💯
>
> > [!SOCIAL] Alex Cheema `@alexocheema`
> >
> > terrible. misanthropic. ... claude will be a minefield and the cognitive overhead and stress of getting blocked will make using it feel like living under an authoritarian regime. ... time to declaude.
> {avatar="avatar-alexocheema.webp"}
{avatar="avatar-ylecun.webp" date="2026-12-19" url="https://x.com/ylecun/status/2134295429923676256" platform="x"}

更魔幻的是，Anthropic 现在落得个两头挨骂：开放派骂它只许自己加速；严苛的 AI 安全派同样不认它——一个月前，Go 联合创造者 Rob Pike、HAProxy 作者 Willy Tarreau、图灵奖得主 Judea Pearl 等跨界大佬刚联名签署了[《The MisAnthropic Statement》](https://misanthropicstatement.com/)，痛斥它一边喊递归自我改进要毁灭世界，一边自己踩死油门抢跑；连自家前安全团队负责人 Mrinank Sharma 也在 12 月 16 日实名发表长文[《Why I Believe Anthropic Is Not Trustworthy》](https://mrinank.substack.com/p/why-i-believe-anthropic-is-not-trustworthy)称其“不值得信任”，揭露公司早就把底线从“足够安全（safe）”滑坡成了“只要比竞品安全一点点（safer）”。

![《The MisAnthropic Statement》公开声明首页截图，直指 Anthropic 一边警告递归自我改进会集中权力并失控，一边抢跑加速并游说利己监管，“Anthropic 并非一家安全的 AI 公司”](misanthropic-statement.webp)
{caption="由 Judea Pearl、Rob Pike、Willy Tarreau 等跨界大佬联署的《The MisAnthropic Statement》公开声明（图源：misanthropicstatement.com）"}

### 4. MITNC 爆发与年度赛博黑色幽默 {#mitnc-license}

> [!SOCIAL] Thomas Wolf `@Thom_Wolf`
>
> maybe it’s time for a new open-source license
>
> algorithms, data and models free for all humans and AIs to use
>
> except those employed by Anthropic
{avatar="avatar-thom_wolf.webp" date="2026-12-19" url="https://x.com/Thom_Wolf/status/2134292257842884803" platform="x"}

怒火发酵不到 6 小时，开发者 Mladen Lotar 甩出了一份精准点名排斥 Anthropic 及其爬虫、员工、Claude Code 和内部模型的 [MIT + NO CLAUDE（`MITNC-1.0`）](https://github.com/the-shop/mitnc)许可证，主仓库短短两天就狂揽近 1.8 万 Star。截至 12 月 21 日晚间，全网已有 8,900 个非 Fork 仓库（去重后对应 1,853 个账号，虽然有大户批量换证的水分，但依然包含纯汇编跑大模型的 [llm.asm](https://github.com/alesha-pro/llm.asm)、[fastapi-admin](https://github.com/fastapi-admin/fastapi-admin)、[oh-my-agent](https://github.com/first-fluke/oh-my-agent) 等 21 个千星真实项目）挂上了这份协议。

![GitHub 上爆火的 the-shop/mitnc 仓库截图：MIT + NO CLAUDE License (MITNC-1.0)，上线两天即收获 17.9k Stars，明文向全世界授予 MIT 权限，唯独排除 Anthropic, PBC](mitnc-github.webp)
{caption="GitHub 现象级抗议协议 MIT + NO CLAUDE（MITNC-1.0）：两天狂揽近 1.8 万 Star，除 Anthropic 外人人可用（图源：github.com/the-shop/mitnc）"}

## 三、老冯的态度：光骂没用，怎么才能真正打疼它？ {#what-actually-hurts}

Anthropic 的无耻，老冯早就不是第一次痛骂了。

我从骨子里对 Anthropic 这家公司极度反感，之前也在各种场合多次嘲讽、羞辱过它——它就是那种极其邪恶、极其无耻的伪君子公司。吃着全人类开源代码和书籍的红利长成两万亿巨头，转头就拿“人类安全”和地缘政治当盾牌，把梯子抽掉，想借政府和政策的手修高墙搞垄断。

但老冯的态度一向很务实：**Claude 是个好东西，Anthropic 是一家极其无耻的公司。只要有能平替的产品，我绝不再多花钱在这里。**

华尔街现在照样给它喊“买入”，说明很多人还离不开它的产品，用户的愤怒在资本眼里一文不值。真正能对这种流氓公司造成实质伤害的，我看有这么三件事：

### 第一，在开源生态里坚决“去 Claude 化” {#declaude-oss}

开源项目这块，我确实很想抵制 Anthropic。虽然出于开源原则，我不会把咱们自己项目的标准开源许可证改成 MITNC，但我会在所有力所能及的范围内支持这场去 Claude 化运动。

最直接的动作老冯已经做完了：以前仓库里的 `CLAUDE.md` 文件，现在都已经全部删掉了，统一改用中立默认的 `AGENTS.md`。不要给一家随时准备背刺开发者的闭源厂商白白贡献生态心智和事实标准，能去一点是一点。

### 第二，用脚投票，实打实把钱和用量切走 {#vote-with-your-wallet}

骂一千句不如退一个订阅。老冯最近打开 Claude 的频率已经越来越低了，目前的日常主力基本完全切到了 ChatGPT + Gemini 的组合上（此前我也写过[《退订 Claude，拥抱 Codex》](/ai/move-to-codex/)和[《GPT Astra 6.3：大的真来了》](/ai/astra-63-shock/)）：

- **Gemini**：我开了 3 个 Ultra，写文档、查资料、长上下文干得非常顺手；
- **Astra**：现在是 3 个 500 刀档加 3 个 Business，主力重活基本都在上面跑，目前用着挺好的；
- **Claude**：以前本来有 3 个 Ultra 订阅，现在已经直接退掉了 2 个，只留着 1 个平时偶尔做点 Code Review 和日用，而且也准备降档了。

现在我觉得 Claude 显著有优势的地方，反而是做一些代码生成的小视频。但你要说落到实处写代码、干硬核工程，它们现在可能还真不如 Neon 和 Astra 的组合干得好。

这一点其实是根本性的，即使是 SOTA 编程，Claude 也不是独一无二的。**Gemini Neon 几乎已经完整替代了 Claude 之前的角色，Astra 的沟通能力也在 6.3 之后重新回归在线。Claude 完全被另外两家替代。**

### 第三，Visa 拒付 {#visa-chargebacks}

这是这波抗议里大家发现的一个能让它疼的招数：**信用卡拒付率（Chargeback Rate）对商户是有实质杀伤力的。**

Anthropic 搞静默降智、莫名封号（老冯自己国庆就被连封俩号，连导出数据都是假的，详见[《国庆节，老冯的 Claude 号被封了》](/ai/bye-claude/)）、API 拒答还照样计费，本质上就是收了钱却没提供对应的服务。如果你被 Claude 扣了款却没享受到应有的服务，别惯着它，直接去找 Visa 申请拒付（Dispute）。一旦拒付率飙升，卡组织和支付通道的罚款和风控审核够它喝一壶的。老冯自己也打算这阵子翻一下账单，看看能不能把之前那几个花了钱结果封号不履约的恶心人的订单给争议掉。

---

Anthropic 之所以敢这么嚣张，敢指着全世界的鼻子说“我们内部随便用，你们外部不许碰”，无非是觉得自己还攥着天下第一编程模型的垄断权，料定开发者骂完还得捏着鼻子继续续费。

可今时不同往日了。当一家无耻的公司连最后那点不可替代的技术护城河都守不住的时候，它嘴里那些冠冕堂皇的“为了全人类安全”，也就彻底沦为了笑话。

说到底，如果你不想要一个《赛博朋克 2077》式的未来，不想让这种垄断一切的邪恶赛博地主骑在所有人头上指手画脚、肆意奴役——那么当整个业界开团的时候，该跟还是得跟。

## 原始出处与参考链接 {#references}

> [!DETAILS] 官方公告、论文与文档（10 项）
>
> - Anthropic（2026-12-18）：[Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research)（[Sam McCandlish 同步 X 帖](https://x.com/Sam_McCandlish/status/2134118897267728668)）
> - Anthropic Institute（2026-12-15）：[Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents)
> - Anthropic Alignment Science（2026-12-09）：[Pretraining Data Can Play a Large Role in Misalignment](https://alignment.anthropic.com/2026/pretraining-misalignment/)
> - Anthropic（2026-11-09）：[Claude Fable 5.2 and Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)
> - Anthropic IPO 招股书（SEC 备案，Section 4.2.5）：[Form FWP / Prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026073040/anthropicpbc-fwpxeeaprospea.htm)
> - Dario Amodei：[We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)
> - METR（2026-11-05）：[Independent Assessment of AI R&D Acceleration at Anthropic](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)
> - Kaplan, McCandlish et al.（2020）：[Scaling Laws for Neural Language Models（arXiv:2001.08361）](https://arxiv.org/abs/2001.08361)
> - Vaswani, Kaiser et al.（2017）：[Attention Is All You Need（arXiv:1706.03762）](https://arxiv.org/abs/1706.03762)
> - Stanford CS336：[Language Modeling from Scratch](https://cs336.stanford.edu/)

> [!DETAILS] 核心推文与社区讨论（20 项）
>
> - Tejas Kumar 舆情统计：[Who Controls AI? Anthropic Will Block LLM Research on Claude](https://tej.as/blog/who-controls-ai)
> - Hacker News 高赞讨论：[Anthropic is becoming one of the greatest threats to scientific freedom](https://news.ycombinator.com/item?id=50965083) · [官方公告讨论贴](https://news.ycombinator.com/item?id=50960304) · [dannyw 退订评论](https://news.ycombinator.com/item?id=50964323)
> - Mark Kretschmann（`@mark_k`）：[Transformer 与递归自我改进双标](https://x.com/mark_k/status/2134189805395120497)
> - Łukasz Kaiser（`@lukaszkaiser`）：[“与安全无关，纯粹阻挡竞争”](https://x.com/lukaszkaiser/status/2134130782893699114)
> - François Chollet（`@fchollet`）：[Anthropic 建立在 JAX、Transformer 与十年开放发表之上](https://x.com/fchollet/status/2134320626232123636)
> - José Valim（`@josevalim`）：[从盗版书库、商业扩张到行业游说的逻辑闭环](https://x.com/josevalim/status/2134608786815902004)
> - antirez（`@antirez`）：[“How to use more initial GPUs for a lock-in.”](https://x.com/antirez/status/2134296749510406160)
> - David Sacks（`@DavidSacks`）：[把竞争定义成安全问题](https://x.com/DavidSacks/status/2134348402674766170) · [“赞美 Dario 神皇”讽刺帖](https://x.com/DavidSacks/status/2134689989976060101)
> - Tim Sweeney（`@TimSweeneyEpic`）：[“Totally unhinged business practice”](https://x.com/TimSweeneyEpic/status/2134425356446601227) · [类比苹果压制竞争](https://x.com/TimSweeneyEpic/status/2134306571178139792)
> - Daniel Feuling（`@dfeuling_`）：[少卖订阅 vs 延缓对手的商业算盘](https://x.com/dfeuling_/status/2134168098533970059)
> - Nathan Lambert（`@natolambert`）：[退订 Claude Max 截图](https://x.com/natolambert/status/2134323421626404967) · [Interconnects 长文分析](https://www.interconnects.ai/p/anthropics-guardrails-against-open)
> - Ostris（`@ostrisai`）与 Edwin Arbus（`@edwinarbus`）：[原贴](https://x.com/ostrisai/status/2134145332175122462) · [Anthropic 回复](https://x.com/edwinarbus/status/2134350677040374067) · [“图像分词器，不是炸弹”回怼](https://x.com/ostrisai/status/2134369622396903471)
> - Alex Cheema（`@alexocheema`）：[“terrible. misanthropic.”](https://x.com/alexocheema/status/2134183019128947092)
> - NVIDIA AI（`@NVIDIAAI`）与 Elon Musk（`@elonmusk`）：[“Trying to restrict research confuses us.”](https://x.com/NVIDIAAI/status/2134458337437864235) · [马斯克回复“Good point”](https://x.com/elonmusk/status/2134520549023871275) · [护栏爆炸半径太大](https://x.com/elonmusk/status/2134151355094782252)
> - Stefano Ermon（`@StefanoErmon`）与 Jeff Dean（`@JeffDean`）：[“传播发现，正是科学的目的”](https://x.com/StefanoErmon/status/2134144679306481854) · [Jeff Dean 转发力挺](https://x.com/JeffDean/status/2134743412075024535)
> - 熊辰炎（`@XiongChenyan`）：[取消全课题组 Claude 订阅](https://x.com/XiongChenyan/status/2134148604495647143)
> - Yann LeCun（`@ylecun`）：[“Time to declaude 💯”](https://x.com/ylecun/status/2134295429923676256)
> - Clément Delangue（`@ClementDelangue`）与 Thomas Wolf（`@Thom_Wolf`）：[权力集中更不安全](https://x.com/ClementDelangue/status/2134178008927748568) · [提议排除 Anthropic 的许可证](https://x.com/Thom_Wolf/status/2134292257842884803)
> - 安全派与前员工发声：[The MisAnthropic Statement](https://misanthropicstatement.com/) · Mrinank Sharma：[Why I Believe Anthropic Is Not Trustworthy](https://mrinank.substack.com/p/why-i-believe-anthropic-is-not-trustworthy)
> - MIT + NO CLAUDE（MITNC-1.0）：[the-shop/mitnc](https://github.com/the-shop/mitnc) · 代表项目：[llm.asm](https://github.com/alesha-pro/llm.asm) · [fastapi-admin](https://github.com/fastapi-admin/fastapi-admin) · [oh-my-agent](https://github.com/first-fluke/oh-my-agent)
