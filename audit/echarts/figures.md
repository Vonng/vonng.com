# 博客静态图表逐图索引

2026-12-01 · [选图依据、首批建议与数据入口](README.md)。待办项的文件名指向原嵌图，已完成项指向新图表的围栏，括号内的“英”指向同一篇英文稿的对应位置。个别英文图是拼图中拆出的数值面板。

**已重做**表示图表已在中英文正文中替换。**可重做**表示数值已定位，**先核数据**表示还要取历史明细或复核统计口径，**保留截图**表示图像还承担现场记录或来源核对的作用。每个复选框跟踪同一篇里可一起重做的一组图。同一张图多次出现会分别标记。个别问卷的结果表和图并列，列在同一组方便取数。

[AI](#ai) · [云计算](#cloud) · [数据库](#db) · [杂谈](#misc) · [PostgreSQL](#pg) · [Pigsty](#pigsty) · [旅行](#trip)

<a id="ai"></a>

## AI

### [三个月翻 100 倍：Agent 时代的流量画像](../../content/ai/agent-traffic-100x/index.md)

- **保留截图 · 访问量与读者构成**　拿到同一日期窗口的统计导出后，再补请求量、页面响应或用户趋势。
  [02.webp · L17](../../content/ai/agent-traffic-100x/index.md#L17)（[英 L17](../../content/ai/agent-traffic-100x/index.en.md#L17)）、[03.webp · L25](../../content/ai/agent-traffic-100x/index.md#L25)（[英 L25](../../content/ai/agent-traffic-100x/index.en.md#L25)）、[04.webp · L27](../../content/ai/agent-traffic-100x/index.md#L27)（[英 L27](../../content/ai/agent-traffic-100x/index.en.md#L27)）。

### [AGI 已经来了，但你有船票吗？](../../content/ai/agi-is-coming/index.md)

- [ ] **先核数据 · AI 模型基准和成本**　取截图所引榜单版本、模型标签和截取日期。成本与分数用散点，单项任务分数用并列横条。保留测试集和评测方。
  [mythos-preview.jpg · L29](../../content/ai/agi-is-coming/index.md#L29)（[英 L27](../../content/ai/agi-is-coming/index.en.md#L27)）。

### [10年后的世界：什么便宜什么贵？](../../content/ai/ai-after-10-years/index.md)

- [ ] **先核数据 · 晶体管、AI 能力与数据中心用电**　分别回到图注所列来源与报告版本。晶体管用对数散点，能力指数用原标度，用电图将历史观测与 IEA 各预测情景分段展示。
  [moore-law.webp · L20](../../content/ai/ai-after-10-years/index.md#L20)、[ai-capabilities.webp · L38](../../content/ai/ai-after-10-years/index.md#L38)、[data-center-power.webp · L96](../../content/ai/ai-after-10-years/index.md#L96)。
- [ ] **可重做 · 企业生成式 AI 支出**　按图中有标注的年度金额转录 Menlo 报告快照，用年度柱形图。悬停列出金额、单位及估算年份。
  [enterprise-ai.webp · L72](../../content/ai/ai-after-10-years/index.md#L72)。

### [大模型有情绪：Claude 内部发现可干预的“情绪向量”](../../content/ai/ai-emotion/index.md)

- [ ] **先核数据 · 模型情绪研究的实验结果**　先从 Anthropic 原研究取得各条件下的向量激活、偏好或发生率及误差范围，再补交互比较。译文保留实验出处、模型快照与原图说明。
  [emotion2.webp · L59](../../content/ai/ai-emotion/index.md#L59)（[英 L61](../../content/ai/ai-emotion/index.en.md#L61)）、[emotion3.webp · L63](../../content/ai/ai-emotion/index.md#L63)（[英 L65](../../content/ai/ai-emotion/index.en.md#L65)）、[emotion9.webp · L104](../../content/ai/ai-emotion/index.md#L104)（[英 L105](../../content/ai/ai-emotion/index.en.md#L105)）、[emotion11.webp · L125](../../content/ai/ai-emotion/index.md#L125)（[英 L126](../../content/ai/ai-emotion/index.en.md#L126)）。

### [用AI当由头裁了4000人，但程序员的需求涨了11%](../../content/ai/ai-sack/index.md)

- [ ] **先核数据 · 软件岗位与 AI 工具使用**　分别取正文所引就业时间序列、Anthropic 分类统计的当期数据，图注列出调查对象与时间范围。
  [jobs.webp · L44](../../content/ai/ai-sack/index.md#L44)（[英 L47](../../content/ai/ai-sack/index.en.md#L47)）、[anthropic-se-usage-50.png · L77](../../content/ai/ai-sack/index.md#L77)（[英 L82](../../content/ai/ai-sack/index.en.md#L82)）。

### [Claude 新模型 Fable 体验：风水轮流转](../../content/ai/claude-fable-impression/index.md)

- [ ] **先核数据 · 模型 API 价格比较**　按截图当时的价格口径重制横条，保留模型、每百万 token 的币种、输入与输出如何加权。
  [api-price.webp · L85](../../content/ai/claude-fable-impression/index.md#L85)（[英 L91](../../content/ai/claude-fable-impression/index.en.md#L91)）。

### [务必抓住 Coding Plan 窗口期红利](../../content/ai/coding-plan/index.md)

- [ ] **先核数据 · 订阅用量折算的 API 价值**　找到同一时段的用量与价目，复核各账号、每周分组与折算方法后作并列柱。
  [ai-plan-value.webp · L27](../../content/ai/coding-plan/index.md#L27)（[英 L27](../../content/ai/coding-plan/index.en.md#L27)）。

### [$200 能吃 50x 的 AI 大重置时代结束了](../../content/ai/end-of-reset-era/index.md)

- **保留截图 · 账单与 Token 使用实录**　文章已另有两张原生 ECharts。这里的支出与用量截图以原账期为准，只有拿到同口径导出才可拆出图中的统计。
  [spending.webp · L109](../../content/ai/end-of-reset-era/index.md#L109)（[英 · spending-en.webp L108](../../content/ai/end-of-reset-era/index.en.md#L108)）、[usage.webp · L113](../../content/ai/end-of-reset-era/index.md#L113)（[英 · usage-en.webp L112](../../content/ai/end-of-reset-era/index.en.md#L112)）。

### [AI 深透率，可能没那么高](../../content/ai/funnel/index.md)

- [ ] **可重做 · AI 使用深度的五层估计**　用文章逐层列出的五个估计人数做对数轴点图，悬停给出门槛与原始人数。保留估计属性和快照月份。
  [fig1-funnel-2026-10-zh.webp · L45](../../content/ai/funnel/index.md#L45)（[英 · fig1-funnel-2026-10-en.webp L41](../../content/ai/funnel/index.en.md#L41)）。
- [ ] **可重做 · AI 五层用户随时间变化**　七个快照在图上逐格标了人数。按原图精度转录，做分层对数时序，用离散点标出实际估算日期。
  [fig2-funnel-timeline-zh.webp · L125](../../content/ai/funnel/index.md#L125)（[英 · fig2-funnel-timeline-en.webp L124](../../content/ai/funnel/index.en.md#L124)）。
- [ ] **先核数据 · AI 渗透率的拐点与增长倍数**　这张总结图有六项事实和解释。用图 1、图 2 的估计复算相应比率后，按原图保留文字注解，只重制数字部分。
  [fig3-funnel-growth-zh.webp · L134](../../content/ai/funnel/index.md#L134)（[英 · fig3-funnel-growth-en.webp L132](../../content/ai/funnel/index.en.md#L132)）。

### [北美大豆包翻身了](../../content/ai/gemini-is-back/index.md)

- [ ] **先核数据 · AI 模型基准和成本**　取截图所引榜单版本、模型标签和截取日期。成本与分数用散点，单项任务分数用并列横条。保留测试集和评测方。
  [aa-index.webp · L40](../../content/ai/gemini-is-back/index.md#L40)（[英 L40](../../content/ai/gemini-is-back/index.en.md#L40)）、[aa-coding.webp · L44](../../content/ai/gemini-is-back/index.md#L44)（[英 L44](../../content/ai/gemini-is-back/index.en.md#L44)）。

### [推断统计：p值的前生今世](../../content/ai/inferential-stats/index.md)

- [ ] **先核数据 · 假设检验的功效**　按文中的分布、效应量、样本量与检验方向计算两条曲线及拒绝域。核对 α、β 和 power 后可交互查看临界点。
  [statistic-power.png · L97](../../content/ai/inferential-stats/index.md#L97)（[英 L97](../../content/ai/inferential-stats/index.en.md#L97)）。

### [无嘴模型：AI 的 OLTP 时刻](../../content/ai/jev-shutup-model/index.md)

- [ ] **可重做 · 本地判断延迟估算**　图下硬件 × 模型规模表可直接画热力图。毫秒、实测锚点与其余估算均应标出。装不下的组合保留单独状态。
  [device-latency.webp · L179](../../content/ai/jev-shutup-model/index.md#L179)（[英 · device-latency-en.webp L133](../../content/ai/jev-shutup-model/index.en.md#L133)）。

### [WinStudio，一万块在本地跑200B大模型？](../../content/ai/local-200b/index.md)

- [ ] **先核数据 · 本地机器的 pgbench 吞吐对照**　原图按机器和连接数比较只读、读写吞吐。先取这台机器各并发数的原始结果，保留负载与缓存设置，再做上下两图。
  [10.webp · L88](../../content/ai/local-200b/index.md#L88)。

### [记忆是环境的补集，Agent 没有壁垒](../../content/ai/memory-vs-context/index.md)

- **保留截图 · 访问量与读者构成**　拿到同一日期窗口的统计导出后，再补请求量、页面响应或用户趋势。
  [agent-traffic.png · L55](../../content/ai/memory-vs-context/index.md#L55)（[英 L50](../../content/ai/memory-vs-context/index.en.md#L50)）。
- [ ] **先核数据 · 记忆方案与问答正确率**　正文只列三项聚合比例。按条件、模型和评测投入还原散点，需要原论文的逐条件结果。
  [wiki-accuracy.jpg · L116](../../content/ai/memory-vs-context/index.md#L116)（[英 L105](../../content/ai/memory-vs-context/index.en.md#L105)）。

### [神经网络基本原理](../../content/ai/neuron-network/index.md)

- [ ] **先核数据 · 损失函数与过拟合示例**　损失图按文中函数、坐标与示范样本重算。拟合图需要同一批样本和拟合设置再画散点及曲线。保留两图并排的比较关系。
  [mse.png · L552](../../content/ai/neuron-network/index.md#L552)（[英 L553](../../content/ai/neuron-network/index.en.md#L553)）、[cross-entropy.png · L552](../../content/ai/neuron-network/index.md#L552)（[英 L553](../../content/ai/neuron-network/index.en.md#L553)）、[overfit-3.png · L610](../../content/ai/neuron-network/index.md#L610)（[英 L611](../../content/ai/neuron-network/index.en.md#L611)）、[overfit-10.png · L610](../../content/ai/neuron-network/index.md#L610)（[英 L611](../../content/ai/neuron-network/index.en.md#L611)）。

### [应用层塌缩：当 Agent 吃掉软件，护城河退守数据库](../../content/ai/sor-harness/index.md)

- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [stars.webp · L15](../../content/ai/sor-harness/index.md#L15)。
- **保留截图 · 访问量与读者构成**　拿到同一日期窗口的统计导出后，再补请求量、页面响应或用户趋势。
  [traffic.webp · L20](../../content/ai/sor-harness/index.md#L20)、[users.webp · L25](../../content/ai/sor-harness/index.md#L25)。
- [ ] **先核数据 · 项目星数与生态排行**　取发文当时的同一张榜或可核对的标注，区分 Star 数与上游综合排名，沿用原排序与截止日。
  [ranking.webp · L291](../../content/ai/sor-harness/index.md#L291)。

### [SOTA: Fable 5.2 与 Gemini Carbon 初体验](../../content/ai/sota-fable52-carbon/index.md)

- [ ] **先核数据 · AI 模型基准和成本**　取截图所引榜单版本、模型标签和截取日期。成本与分数用散点，单项任务分数用并列横条。保留测试集和评测方。
  [rank.webp · L15](../../content/ai/sota-fable52-carbon/index.md#L15)（[英 L15](../../content/ai/sota-fable52-carbon/index.en.md#L15)）。

<a id="cloud"></a>

## 云计算

### [重新拿回计算机硬件的红利](../../content/cloud/bonus/index.md)

- [ ] **先核数据 · 存储 I/O 与网络带宽演进**　按产品世代／年份与原单位取图中带年份的规格点。核实对数刻度。对照不同技术的时间跨度时标出未覆盖年份。
  [bonus-io-bandwidth.png · L27](../../content/cloud/bonus/index.md#L27)（[英 L32](../../content/cloud/bonus/index.en.md#L32)）、[bonus-ethernet.png · L35](../../content/cloud/bonus/index.md#L35)（[英 L42](../../content/cloud/bonus/index.en.md#L42)）。

### [Cloudflare 11-18 故障复盘报告](../../content/cloud/cf-ck-down/index.md)

- **保留截图 · 故障现场与运行监控**　保留带时间窗与指标口径的现场截图。有原始指标时另加可缩放的时序与事件标注。
  [cf-3.webp · L50](../../content/cloud/cf-ck-down/index.md#L50)（[英 L47](../../content/cloud/cf-ck-down/index.en.md#L47)）、[cf-9.webp · L186](../../content/cloud/cf-ck-down/index.md#L186)（[英 L97](../../content/cloud/cf-ck-down/index.en.md#L97)）。

### [半年下云省千万，DHH下云FAQ](../../content/cloud/cloud-exit-faq/index.md)

- [ ] **先核数据 · 37signals 云账单支出**　按原作者列出的账单月份与费用分类取数，可画按月堆叠柱。保留币种及图中月份，避免把柱高估读为精确金额。
  [cloud-exit-faq.png · L26](../../content/cloud/cloud-exit-faq/index.md#L26)。

### [云盘是不是杀猪盘？](../../content/cloud/ebs/index.md)

- [ ] **先核数据 · 云厂商营收增速**　追溯原图的财报／研究机构历史系列与季度口径，按供应商画线。跨文章出现多个文件名。同比增速与营收金额分开标。
  [ebs-13.png · L194](../../content/cloud/ebs/index.md#L194)（[英 · ebs-13-en.webp L195](../../content/cloud/ebs/index.en.md#L195)）。

### [剖析阿里云服务器算力成本](../../content/cloud/ecs/index.md)

- **保留截图 · 价格与存储构成**　[纯算力 · L51](../../content/cloud/ecs/index.md#L51)（[英 L51](../../content/cloud/ecs/index.en.md#L51)）、[每核加 64 GiB PL3 · L90](../../content/cloud/ecs/index.md#L90)（[英 L90](../../content/cloud/ecs/index.en.md#L90)）、[算力与云盘成本 · L100](../../content/cloud/ecs/index.md#L100)（[英 L100](../../content/cloud/ecs/index.en.md#L100)）、[七种付款期 · L171](../../content/cloud/ecs/index.md#L171)（[英 L171](../../content/cloud/ecs/index.en.md#L171)）。
- **保留截图 · 包月价格明细**　[实例族 × 核数 · L179](../../content/cloud/ecs/index.md#L179)（[英 L179](../../content/cloud/ecs/index.en.md#L179)）、[内存 × 核数 · L193](../../content/cloud/ecs/index.md#L193)（[英 L193](../../content/cloud/ecs/index.en.md#L193)）、[全球地域 · L210](../../content/cloud/ecs/index.md#L210)（[英 L210](../../content/cloud/ecs/index.en.md#L210)）、[中国大陆地域 · L214](../../content/cloud/ecs/index.md#L214)（[英 L214](../../content/cloud/ecs/index.en.md#L214)）。[原图说明](README.md#ecs)

### [FinOps终点是下云](../../content/cloud/finops/index.md)

- [ ] **先核数据 · 云厂商营收增速**　追溯原图的财报／研究机构历史系列与季度口径，按供应商画线。跨文章出现多个文件名。同比增速与营收金额分开标。
  [finops-5.png · L115](../../content/cloud/finops/index.md#L115)（[英 · finops-5-en.webp L116](../../content/cloud/finops/index.en.md#L116)）。
- [ ] **先核数据 · 自建与云服务的成本增长情景**　先还原原图的费率、增长假设与横轴周期，按模型绘制情景曲线或堆叠柱。正文中的个别报价不足以还原全时段。
  [finops-7.png · L169](../../content/cloud/finops/index.md#L169)（[英 · finops-7-en.webp L172](../../content/cloud/finops/index.en.md#L172)）。

### [DBA还是一份好工作吗？](../../content/cloud/is-dba-good-job/index.md)

- [ ] **可重做 · 五年数据库成本**　原图给出 RDS、云服务器、自建 IDC 三种方案的 81／31／15 万元。重做费用横条，中文拼图里的说明与报价依据保留。
  [cost-sec.webp · L65](../../content/cloud/is-dba-good-job/index.md#L65)（[英 · cost-chart-en.webp L69](../../content/cloud/is-dba-good-job/index.en.md#L69)）。

### [DHH：下云省下千万美元，比预想的还要多！](../../content/cloud/odyssey-done/index.md)

- [ ] **先核数据 · 计划迁回本地的企业比例**　原图来自 Barclays CIO 调查，各年份标注可录入。重画并列柱时列出受访者分母与两组答项。
  [dell-media.webp · L61](../../content/cloud/odyssey-done/index.md#L61)（[英 L21](../../content/cloud/odyssey-done/index.en.md#L21)）。

### [云计算为啥还没挖沙子赚钱？](../../content/cloud/profit/index.md)

- [ ] **先核数据 · 云厂商利润率**　取报告期对应的财报指标与公司口径，按季度画折线。与同篇营收增速分开。
  [profit-1.png · L31](../../content/cloud/profit/index.md#L31)（[英 · profit-1-en.webp L31](../../content/cloud/profit/index.en.md#L31)）。
- [ ] **先核数据 · 云厂商营收增速**　追溯原图的财报／研究机构历史系列与季度口径，按供应商画线。跨文章出现多个文件名。同比增速与营收金额分开标。
  [profit-3.png · L51](../../content/cloud/profit/index.md#L51)（[英 · profit-3-en.webp L51](../../content/cloud/profit/index.en.md#L51)）。

### [云数据库是不是智商税](../../content/cloud/rds/index.md)

- [ ] **先核数据 · 自建与云服务的成本增长情景**　先还原原图的费率、增长假设与横轴周期，按模型绘制情景曲线或堆叠柱。正文中的个别报价不足以还原全时段。
  [rds-9.png · L277](../../content/cloud/rds/index.md#L277)（[英 · rds-9.en.webp L277](../../content/cloud/rds/index.en.md#L277)）。

### [草台班子唱大戏，阿里云PG翻车记](../../content/cloud/rds-failure/index.md)

- **保留截图 · 故障现场与运行监控**　保留带时间窗与指标口径的现场截图。有原始指标时另加可缩放的时序与事件标注。
  [memory.png · L64](../../content/cloud/rds-failure/index.md#L64)（[英 L64](../../content/cloud/rds-failure/index.en.md#L64)）。

### [如无影响，请忽略](../../content/cloud/rds-mysql-crash/index.md)

- **保留截图 · 故障现场与运行监控**　保留带时间窗与指标口径的现场截图。有原始指标时另加可缩放的时序与事件标注。
  [incident-20260723-overview.png · L38](../../content/cloud/rds-mysql-crash/index.md#L38)（[英 L38](../../content/cloud/rds-mysql-crash/index.en.md#L38)）。

<a id="db"></a>

## 数据库

### [今天会是最后一个程序员节吗？](../../content/db/1024-festival/index.md)

- [ ] **可重做 · AI 使用深度的五层估计**　用文章逐层列出的五个估计人数做对数轴点图，悬停给出门槛与原始人数。保留估计属性和快照月份。
  [funnel.webp · L94](../../content/db/1024-festival/index.md#L94)（[英 · funnel-en.webp L90](../../content/db/1024-festival/index.en.md#L90)）。

### [MongoDB没有未来：好营销救不了烂芒果](../../content/db/bad-mongo/index.md)

- [ ] **先核数据 · 数据库工作负载对照**　原文链接了测评或展示面板。先取逐组合结果、配置、版本与硬件，只重制能与实验对应的柱或线。
  [mongo-pg-bench.png · L89](../../content/db/bad-mongo/index.md#L89)（[英 L95](../../content/db/bad-mongo/index.en.md#L95)）。
- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [db-engine.webp · L101](../../content/db/bad-mongo/index.md#L101)（[英 L107](../../content/db/bad-mongo/index.en.md#L107)）。
- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [sf-metric.png · L105](../../content/db/bad-mongo/index.md#L105)（[英 L111](../../content/db/bad-mongo/index.en.md#L111)）。
- [ ] **先核数据 · 当前使用与未来意愿流向**　从当年问卷的同一批受访者重算“已用 × 想用”交叉人数。用桑基图或热力图，保留分组与方向。两列边际百分比推不回交叉人数。 [数据说明](README.md#survey)
  [transition.png · L112](../../content/db/bad-mongo/index.md#L112)（[英 L118](../../content/db/bad-mongo/index.en.md#L118)）。

### [MySQL正确性竟如此垃圾？](../../content/db/bad-mysql/index.md)

- [ ] **先核数据 · 数据库工作负载对照**　原文链接了测评或展示面板。先取逐组合结果、配置、版本与硬件，只重制能与实验对应的柱或线。
  [mysql-pgbench.png · L191](../../content/db/bad-mysql/index.md#L191)（[英 L202](../../content/db/bad-mysql/index.en.md#L202)）。
- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [mysql-sf2023.png · L201](../../content/db/bad-mysql/index.md#L201)（[英 · mysql-sf2023-en.webp L212](../../content/db/bad-mysql/index.en.md#L212)）。

### [MySQL还有机会赶上PostgreSQL吗？](../../content/db/can-mysql-catchup/index.md)

- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [db-engine.png · L26](../../content/db/can-mysql-catchup/index.md#L26)。

### [国产数据库到底能不能打？](../../content/db/db-china/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [db-china-1.png · L22](../../content/db/db-china/index.md#L22)（[英 L23](../../content/db/db-china/index.en.md#L23)）、[db-china-4.png · L42](../../content/db/db-china/index.md#L42)（[英 L45](../../content/db/db-china/index.en.md#L45)）、[db-china-19.png · L124](../../content/db/db-china/index.md#L124)（[英 · db-china-19.en.webp L131](../../content/db/db-china/index.en.md#L131)）。
- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [db-china-2.png · L26](../../content/db/db-china/index.md#L26)（[英 L27](../../content/db/db-china/index.en.md#L27)）、[db-china-5.png · L46](../../content/db/db-china/index.md#L46)（[英 · db-china-5.en.webp L49](../../content/db/db-china/index.en.md#L49)）、[db-china-14.png · L96](../../content/db/db-china/index.md#L96)（[英 · db-china-14.en.webp L101](../../content/db/db-china/index.en.md#L101)）、[db-china-15.png · L102](../../content/db/db-china/index.md#L102)（[英 · db-china-15.en.webp L107](../../content/db/db-china/index.en.md#L107)）、[db-china-16.png · L108](../../content/db/db-china/index.md#L108)（[英 · db-china-16.en.webp L113](../../content/db/db-china/index.en.md#L113)）、[db-china-18.png · L120](../../content/db/db-china/index.md#L120)（[英 · db-china-18.en.webp L127](../../content/db/db-china/index.en.md#L127)）。
- [ ] **先核数据 · 墨天轮国产数据库排行**　使用与文章同期的墨天轮榜单，复核排名、分值和月份。与文中另两份数据独立。
  [db-china-6.png · L50](../../content/db/db-china/index.md#L50)（[英 · db-china-6.en.webp L53](../../content/db/db-china/index.en.md#L53)）。
- [ ] **先核数据 · DB-Engines 分组及国产数据库对比**　逐月分数已定位。复核原文采用的 46 款产品名单、别名、排除项与比较基准后，可重做归并面积、分差和单库曲线。 [数据说明](README.md#engine)
  [db-china-7.png · L60](../../content/db/db-china/index.md#L60)（[英 · db-china-7.en.webp L63](../../content/db/db-china/index.en.md#L63)）、[db-china-8.png · L64](../../content/db/db-china/index.md#L64)（[英 · db-china-8.en.webp L67](../../content/db/db-china/index.en.md#L67)）、[微信外链图 · L66](../../content/db/db-china/index.md#L66)、[db-china-9.png · L70](../../content/db/db-china/index.md#L70)（[英 · db-china-9.en.webp L73](../../content/db/db-china/index.en.md#L73)）、[db-china-10.png · L74](../../content/db/db-china/index.md#L74)（[英 · db-china-10.en.webp L77](../../content/db/db-china/index.en.md#L77)）、[db-china-12.png · L84](../../content/db/db-china/index.md#L84)（[英 · db-china-12.en.webp L89](../../content/db/db-china/index.en.md#L89)）、[db-china-13.png · L88](../../content/db/db-china/index.md#L88)（[英 L93](../../content/db/db-china/index.en.md#L93)）。

### [别争了，AI时代数据库已经尘埃落定](../../content/db/db-for-ai/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [trend.webp · L46](../../content/db/db-for-ai/index.md#L46)（[英 L46](../../content/db/db-for-ai/index.en.md#L46)）。

### [数据库应该放入K8S里吗？](../../content/db/db-in-k8s/index.md)

- [ ] **先核数据 · 数据库工作负载对照**　原文链接了测评或展示面板。先取逐组合结果、配置、版本与硬件，只重制能与实验对应的柱或线。
  [performence.webp · L74](../../content/db/db-in-k8s/index.md#L74)（[英 L79](../../content/db/db-in-k8s/index.en.md#L79)）。

### [计算机名著《DDIA》野猪书第二版来了](../../content/db/ddia-v2-announce/index.md)

- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [04.webp · L30](../../content/db/ddia-v2-announce/index.md#L30)。

### [分布式数据库是不是伪需求？](../../content/db/distributive-bullshit/index.md)

- [ ] **可重做 · sysbench 吞吐**　文中列出各引擎的原始 QPS 与核心数。分原值、每核两图，沿用生产配置和各测试项。筛选引擎能减轻长图负担。 [数据说明](README.md#bench)
  [wxmp-distributed-db-02.webp · L50](../../content/db/distributive-bullshit/index.md#L50)（[英 · distributive-bullshit-2-en.webp L63](../../content/db/distributive-bullshit/index.en.md#L63)）。

### [国产数据库是大炼钢铁吗？](../../content/db/great-leap-db/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [11.webp · L77](../../content/db/great-leap-db/index.md#L77)。

### [HTAP数据库，一场无人鼓掌的演出](../../content/db/htap-no-applause/index.md)

- [ ] **先核数据 · HTAP 事务与查询吞吐**　在原论文实验的相同负载、参数下取各方案的两列吞吐，按原坐标画线与实测点。
  [06.webp · L173](../../content/db/htap-no-applause/index.md#L173)。

### [MinIO 周年祭：如何让死掉的开源项目重生](../../content/db/minio-silo-1year/index.md)

- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [stars.webp · L182](../../content/db/minio-silo-1year/index.md#L182)（[英 L162](../../content/db/minio-silo-1year/index.en.md#L162)）。

### [MySQL安魂九霄，PostgreSQL驶向云外](../../content/db/mysql-is-dead/index.md)

- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [db-engine.webp · L90](../../content/db/mysql-is-dead/index.md#L90)（[英 L91](../../content/db/mysql-is-dead/index.en.md#L91)）。
- [ ] **先核数据 · 上游版本性能对照**　按图边的上游评测，取发文时的版本、测试集、硬件及并发结果。用线或分组柱展示。写入、点查和相对倍数分别标单位。
  [mysql-perf-bench.jpg · L127](../../content/db/mysql-is-dead/index.md#L127)、[mysql-perf.png · L131](../../content/db/mysql-is-dead/index.md#L131)、[pg-mysql-write-qps.png · L145](../../content/db/mysql-is-dead/index.md#L145)、[pg-vs-mysql-qps.jpg · L149](../../content/db/mysql-is-dead/index.md#L149)（[英 · pg-vs-mysql-qps-en.jpg L125](../../content/db/mysql-is-dead/index.en.md#L125)）。
- [ ] **先核数据 · ClickBench 数据库比较**　取原文对应的 ClickBench 结果版本、机器与存储类别、运行轮次和相对耗时基线。横向条形图可展示引擎与实际值。
  [clickbench-en.png · L137](../../content/db/mysql-is-dead/index.md#L137)。
- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [so-rank.jpg · L191](../../content/db/mysql-is-dead/index.md#L191)（[英 L173](../../content/db/mysql-is-dead/index.en.md#L173)）、[so-trend.jpg · L197](../../content/db/mysql-is-dead/index.md#L197)（[英 · so-trend-en.webp L179](../../content/db/mysql-is-dead/index.en.md#L179)）。

### [MySQL vs PostgreSQL @ 2025](../../content/db/mysql-vs-pgsql/index.md)

- [ ] **先核数据 · 上游版本性能对照**　按图边的上游评测，取发文时的版本、测试集、硬件及并发结果。用线或分组柱展示。写入、点查和相对倍数分别标单位。
  [mysql-perf-bench.jpg · L82](../../content/db/mysql-vs-pgsql/index.md#L82)、[mysql-perf.png · L86](../../content/db/mysql-vs-pgsql/index.md#L86)、[pg-mysql-write-qps.png · L104](../../content/db/mysql-vs-pgsql/index.md#L104)、[pg-vs-mysql-qps.jpg · L108](../../content/db/mysql-vs-pgsql/index.md#L108)。
- [ ] **先核数据 · ClickBench 数据库比较**　取原文对应的 ClickBench 结果版本、机器与存储类别、运行轮次和相对耗时基线。横向条形图可展示引擎与实际值。
  [clickbench-en.png · L94](../../content/db/mysql-vs-pgsql/index.md#L94)。
- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [trend-used-prof.png · L235](../../content/db/mysql-vs-pgsql/index.md#L235)、[so-rank.jpg · L239](../../content/db/mysql-vs-pgsql/index.md#L239)、[so-rank.jpg · L315](../../content/db/mysql-vs-pgsql/index.md#L315)、[so-trend.jpg · L321](../../content/db/mysql-vs-pgsql/index.md#L321)。

### [Omarchy：桌面 Linux 发行版有救了吗？](../../content/db/omarchy-desktop/index.md)

- **保留截图 · 桌面 Linux 调查原图版**　[桌面 OS 趋势 · L125](../../content/db/omarchy-desktop/index.md#L125)（[英 L125](../../content/db/omarchy-desktop/index.en.md#L125)）、[原生 Linux 与 WSL · L127](../../content/db/omarchy-desktop/index.md#L127)（[英 L127](../../content/db/omarchy-desktop/index.en.md#L127)）、[发行版占比 · L129](../../content/db/omarchy-desktop/index.md#L129)（[英 L129](../../content/db/omarchy-desktop/index.en.md#L129)）、[工作与个人 · L131](../../content/db/omarchy-desktop/index.md#L131)（[英 L131](../../content/db/omarchy-desktop/index.en.md#L131)）、[国家分布 · L133](../../content/db/omarchy-desktop/index.md#L133)（[英 L133](../../content/db/omarchy-desktop/index.en.md#L133)）、[薪酬溢价 · L135](../../content/db/omarchy-desktop/index.md#L135)（[英 L135](../../content/db/omarchy-desktop/index.en.md#L135)）。[原图说明](README.md#linux)

### [Oracle最终还是杀死了MySQL](../../content/db/oracle-kill-mysql/index.md)

- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [db-engine.png · L49](../../content/db/oracle-kill-mysql/index.md#L49)。

### [数据库火星撞地球：当PG爱上DuckDB](../../content/db/pg-kiss-duckdb/index.md)

- [ ] **先核数据 · ClickBench 数据库比较**　取原文对应的 ClickBench 结果版本、机器与存储类别、运行轮次和相对耗时基线。横向条形图可展示引擎与实际值。
  [clickbench.png · L39](../../content/db/pg-kiss-duckdb/index.md#L39)（[英 · clickbench-en.webp L35](../../content/db/pg-kiss-duckdb/index.en.md#L35)）。
- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [duck-star.png · L53](../../content/db/pg-kiss-duckdb/index.md#L53)（[英 L50](../../content/db/pg-kiss-duckdb/index.en.md#L50)）。

### [MySQL性能越来越差，Sakila将何去何从？](../../content/db/sakila-where-are-you-going/index.md)

- [ ] **先核数据 · MySQL 版本采用趋势**　向原作者追溯按版本的采用率序列及分母。下文的 TPC-C 与 sysbench 数据属于另一项实验。
  [mysql_versions_adoption_trend.png · L16](../../content/db/sakila-where-are-you-going/index.md#L16)。
- [ ] **先核数据 · 各版本 MySQL 与 Percona 压测**　译文链接原作者的 Sakila 测试仓库。分别提取 sysbench、TPC-C 的数据量、隔离级别、配置与事务吞吐差值的对照基准，保留作者署名。
  [mysql_default_small.png · L62](../../content/db/sakila-where-are-you-going/index.md#L62)、[mysql_optimized_small.png · L66](../../content/db/sakila-where-are-you-going/index.md#L66)、[mysql_default_large.png · L70](../../content/db/sakila-where-are-you-going/index.md#L70)、[mysql_optimized_large.png · L74](../../content/db/sakila-where-are-you-going/index.md#L74)、[tpcc-rr-optimized.png · L97](../../content/db/sakila-where-are-you-going/index.md#L97)、[tpcc-rc-optimized.png · L101](../../content/db/sakila-where-are-you-going/index.md#L101)、[vs-percona-small.png · L111](../../content/db/sakila-where-are-you-going/index.md#L111)、[vs-percona-large.png · L115](../../content/db/sakila-where-are-you-going/index.md#L115)、[tpcc-rr-optimized-all.png · L124](../../content/db/sakila-where-are-you-going/index.md#L124)、[tpcc-rc-optimized-all.png · L128](../../content/db/sakila-where-are-you-going/index.md#L128)、[tpcc_trx_lost_rr.jpg · L145](../../content/db/sakila-where-are-you-going/index.md#L145)、[tpcc_trx_lost_rc.jpg · L149](../../content/db/sakila-where-are-you-going/index.md#L149)、[tpcc_trx_lost_rr-1.jpg · L157](../../content/db/sakila-where-are-you-going/index.md#L157)、[tpcc_trx_lost_rc-1.jpg · L161](../../content/db/sakila-where-are-you-going/index.md#L161)。

### [小数据的失落十年：分布式分析的错付](../../content/db/smalldata-decade/index.md)

- [ ] **先核数据 · 查询扫描数据量分布**　译文引了 Fivetran 对 Redshift、Snowflake 的调查。使用原研究各尺寸区间的查询占比，保持横轴分桶与各自分母。
  [query-size.png · L22](../../content/db/smalldata-decade/index.md#L22)。

### [StackOverflow 2022数据库年度调查](../../content/db/so2022-db/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [01.webp · L31](../../content/db/so2022-db/index.md#L31)、[02.webp · L35](../../content/db/so2022-db/index.md#L35)、[03.webp · L39](../../content/db/so2022-db/index.md#L39)、[04.webp · L51](../../content/db/so2022-db/index.md#L51)、[01.webp · L55](../../content/db/so2022-db/index.md#L55)。
- [ ] **先核数据 · 当前使用与未来意愿流向**　从当年问卷的同一批受访者重算“已用 × 想用”交叉人数。用桑基图或热力图，保留分组与方向。两列边际百分比推不回交叉人数。 [数据说明](README.md#survey)
  [05.webp · L69](../../content/db/so2022-db/index.md#L69)、[06.webp · L73](../../content/db/so2022-db/index.md#L73)。
- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [07.webp · L79](../../content/db/so2022-db/index.md#L79)。

### [专用向量数据库凉了吗？](../../content/db/svdb-is-dead/index.md)

- [ ] **先核数据 · 向量数据库的公开关注度**　一张图拼了搜索趋势与 GitHub 星数。按当时关键词、仓库和时间窗分别作图，保留两种度量的含义。
  [svdb-trends.png · L25](../../content/db/svdb-is-dead/index.md#L25)（[英 · svdb-trends-en.webp L24](../../content/db/svdb-is-dead/index.en.md#L24)）。
- [ ] **先核数据 · 数据库工作负载对照**　原文链接了测评或展示面板。先取逐组合结果、配置、版本与硬件，只重制能与实验对应的柱或线。
  [svdb-bench.webp · L91](../../content/db/svdb-is-dead/index.md#L91)（[英 L90](../../content/db/svdb-is-dead/index.en.md#L90)）。

<a id="misc"></a>

## 杂谈

### [AMD YES? 老冯的数码退烧记](../../content/misc/amd-yes/index.md)

- [ ] **先核数据 · 迷你主机待机功耗**　原图署名 RobtechYT。转录各机型标注的墙插瓦数，按功耗排序，保留评测条件与出处。
  [02-power-media.webp · L44](../../content/misc/amd-yes/index.md#L44)。

### [M5 Max 顶配拉满，六万块的电脑长啥样](../../content/misc/apple-m5-max/index.md)

- [ ] **先核数据 · Apple 工作负载性能对比**　逐图对照所引 Apple 发布材料里的实际负载、机型、基准机与倍数，再画分组条。文件名不足以确定指标。
  [memory.webp · L59](../../content/misc/apple-m5-max/index.md#L59)（[英 L47](../../content/misc/apple-m5-max/index.en.md#L47)）、[cpu.webp · L61](../../content/misc/apple-m5-max/index.md#L61)（[英 L53](../../content/misc/apple-m5-max/index.en.md#L53)）、[gpu.webp · L63](../../content/misc/apple-m5-max/index.md#L63)（[英 L55](../../content/misc/apple-m5-max/index.en.md#L55)）、[neural.webp · L65](../../content/misc/apple-m5-max/index.md#L65)（[英 L61](../../content/misc/apple-m5-max/index.en.md#L61)）、[storage.webp · L67](../../content/misc/apple-m5-max/index.md#L67)（[英 L63](../../content/misc/apple-m5-max/index.en.md#L63)）、[ai.webp · L69](../../content/misc/apple-m5-max/index.md#L69)（[英 L69](../../content/misc/apple-m5-max/index.en.md#L69)）。

### [撸一下官方疫情数据](../../content/misc/covid-official-data/index.md)

- [ ] **先核数据 · 2020 年 2 月疫情时间序列与分布**　查找文章提及的腾讯／卫健委当时归档，取到 2 月 12 日凌晨为止。累计、当日新增、地区构成分别画图，保留当时报送口径。
  [01.webp · L17](../../content/misc/covid-official-data/index.md#L17)、[05.webp · L33](../../content/misc/covid-official-data/index.md#L33)、[06.webp · L39](../../content/misc/covid-official-data/index.md#L39)、[08.webp · L55](../../content/misc/covid-official-data/index.md#L55)、[09.webp · L57](../../content/misc/covid-official-data/index.md#L57)、[10.webp · L61](../../content/misc/covid-official-data/index.md#L61)、[11.webp · L63](../../content/misc/covid-official-data/index.md#L63)。

### [互联网之冬](../../content/misc/internet-winter/index.md)

- [ ] **先核数据 · 历史宏观或市场走势**　逐图核对资料出处、时间区间和单位，分别取 GDP、M2／外汇占款、煤炭库存或股价跌幅等对应序列，固定发文当时的窗口。
  [winter-power-media.webp · L165](../../content/misc/internet-winter/index.md#L165)（[英 · winter-power-en-media.webp L177](../../content/misc/internet-winter/index.en.md#L177)）、[winter-faang.jpg · L174](../../content/misc/internet-winter/index.md#L174)（[英 · winter-faang-en.webp L186](../../content/misc/internet-winter/index.en.md#L186)）。

### [ISD数据集：分析全球120年气候变化](../../content/misc/isd/index.md)

- [ ] **先核数据 · 拉萨气象站的时序**　根据 ISD 项目按原图的站号、日期范围和观测粒度取数，再按气温、降水等分别作图。保留用于演示查询界面的截图上下文。
  [isd-daily.png · L117](../../content/misc/isd/index.md#L117)（[英 · isd-daily.en.webp L115](../../content/misc/isd/index.en.md#L115)）。

### [Pigsty 出海记：百万流量，“颗粒无收”？](../../content/misc/pigsty-opc/index.md)

- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [github-stars.webp · L48](../../content/misc/pigsty-opc/index.md#L48)（[英 L58](../../content/misc/pigsty-opc/index.en.md#L58)）。
- [ ] **先核数据 · 项目星数与生态排行**　取发文当时的同一张榜或可核对的标注，区分 Star 数与上游综合排名，沿用原排序与截止日。
  [pg-project-comparison.webp · L64](../../content/misc/pigsty-opc/index.md#L64)（[英 L79](../../content/misc/pigsty-opc/index.en.md#L79)）。

### [新年随想](../../content/misc/reverie/index.md)

- [ ] **先核数据 · 历史宏观或市场走势**　逐图核对资料出处、时间区间和单位，分别取 GDP、M2／外汇占款、煤炭库存或股价跌幅等对应序列，固定发文当时的窗口。
  [reverie-GDP.png · L48](../../content/misc/reverie/index.md#L48)（[英 · reverie-GDP.en.webp L55](../../content/misc/reverie/index.en.md#L55)）、[reverie-m2.jpg · L60](../../content/misc/reverie/index.md#L60)（[英 · reverie-m2.en.webp L69](../../content/misc/reverie/index.en.md#L69)）。

### [三十三岁生日小记](../../content/misc/year-33/index.md)

- **保留截图 · 访问量与读者构成**　拿到同一日期窗口的统计导出后，再补请求量、页面响应或用户趋势。
  [06.webp · L76](../../content/misc/year-33/index.md#L76)（[英 L76](../../content/misc/year-33/index.en.md#L76)）、[07.webp · L78](../../content/misc/year-33/index.md#L78)（[英 L78](../../content/misc/year-33/index.en.md#L78)）、[08.webp · L82](../../content/misc/year-33/index.md#L82)（[英 L82](../../content/misc/year-33/index.en.md#L82)）、[09.webp · L84](../../content/misc/year-33/index.md#L84)（[英 L84](../../content/misc/year-33/index.en.md#L84)）。
- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [10.webp · L90](../../content/misc/year-33/index.md#L90)（[英 L90](../../content/misc/year-33/index.en.md#L90)）。

<a id="pg"></a>

## PostgreSQL

### [PostgreSQL 吞噬数据库世界后，巨头开始吞噬 PG 公司](../../content/pg/clickhouse-got-xata/index.md)

- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [stars.svg · L83](../../content/pg/clickhouse-got-xata/index.md#L83)（[英 L83](../../content/pg/clickhouse-got-xata/index.en.md#L83)）。

### [2023年度数据库：PostgreSQL (DB-Engine)](../../content/pg/dbengines-2023/index.md)

- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [04.webp · L43](../../content/pg/dbengines-2023/index.md#L43)。

### [故障档案：快慢不匀雪崩](../../content/pg/download-failure/index.md)

- **保留截图 · 故障现场与运行监控**　保留带时间窗与指标口径的现场截图。有原始指标时另加可缩放的时序与事件标注。
  [download-failure-cpu.jpg · L29](../../content/pg/download-failure/index.md#L29)（[英 L32](../../content/pg/download-failure/index.en.md#L32)）、[download-failure-pg-conn.png · L33](../../content/pg/download-failure/index.md#L33)（[英 L36](../../content/pg/download-failure/index.en.md#L36)）、[download-failure-pgb-time.png · L37](../../content/pg/download-failure/index.md#L37)（[英 L40](../../content/pg/download-failure/index.en.md#L40)）、[download-failure-tps.png · L41](../../content/pg/download-failure/index.md#L41)（[英 L44](../../content/pg/download-failure/index.en.md#L44)）、[download-failure-functime.png · L45](../../content/pg/download-failure/index.md#L45)（[英 L48](../../content/pg/download-failure/index.en.md#L48)）、[download-failure-pgb-active-conn.png · L75](../../content/pg/download-failure/index.md#L75)（[英 L78](../../content/pg/download-failure/index.en.md#L78)）、[download-failure-pgb-wait-conn.png · L79](../../content/pg/download-failure/index.md#L79)（[英 L82](../../content/pg/download-failure/index.en.md#L82)）、[download-failure-pg-conn.png · L83](../../content/pg/download-failure/index.md#L83)（[英 L86](../../content/pg/download-failure/index.en.md#L86)）、[download-failure-functime.png · L113](../../content/pg/download-failure/index.md#L113)（[英 L115](../../content/pg/download-failure/index.en.md#L115)）。
- [ ] **先核数据 · 并发数与函数 QPS**　正文给出测试背景。找到逐并发结果再画线。压测点与本篇同场事故监控是两份数据。
  [download-failure-degenerate.png · L117](../../content/pg/download-failure/index.md#L117)（[英 L118](../../content/pg/download-failure/index.en.md#L118)）。

### [人人可用的 PG 扩展](../../content/pg/extensions-for-everyone/index.md)

- [ ] **可重做 · PG 扩展星标与目录访问**　原演示 HTML 内嵌项目星数和按扩展的浏览量。取报告当期快照，用可查值的排序横条，保留图边的演示链接和统计期。 [数据说明](README.md#extensions)
  [06.webp · L109](../../content/pg/extensions-for-everyone/index.md#L109)（[英 L109](../../content/pg/extensions-for-everyone/index.en.md#L109)）、[16.webp · L233](../../content/pg/extensions-for-everyone/index.md#L233)（[英 L235](../../content/pg/extensions-for-everyone/index.en.md#L235)）。
- [ ] **先核数据 · PG 软件仓库下载**　原幻灯片含面板截图和汇总说明。取当期仓库统计后仅重制数值区域，标明 RPM/DEB、时间窗与统计覆盖。
  [18.webp · L257](../../content/pg/extensions-for-everyone/index.md#L257)（[英 L259](../../content/pg/extensions-for-everyone/index.en.md#L259)）、[19.webp · L267](../../content/pg/extensions-for-everyone/index.md#L267)（[英 L269](../../content/pg/extensions-for-everyone/index.en.md#L269)）。

### [立足中国，面向全球的 PostgreSQL 发行版](../../content/pg/forge-a-pg-distro/index.md)

- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [star-history.webp · L131](../../content/pg/forge-a-pg-distro/index.md#L131)。

### [AI大模型与向量库 PGVector](../../content/pg/llm-and-pgvector/index.md)

- [ ] **先核数据 · 向量索引的召回与吞吐**　按原 ANN-Benchmarks 的数据集、维度、距离函数、索引版本取得每个测点。保留对数轴与召回率，图例支持选算法。
  [llm-pgvector-7.png · L117](../../content/pg/llm-and-pgvector/index.md#L117)（[英 L121](../../content/pg/llm-and-pgvector/index.en.md#L121)）。

### [老冯又接盘新开源项目了](../../content/pg/maintain-vchord/index.md)

- [ ] **先核数据 · 项目星数与生态排行**　取发文当时的同一张榜或可核对的标注，区分 Star 数与上游综合排名，沿用原排序与截止日。
  [postgresql-ecosystem-ranking.webp · L25](../../content/pg/maintain-vchord/index.md#L25)（[英 · postgresql-ecosystem-ranking-en.webp L30](../../content/pg/maintain-vchord/index.en.md#L30)）。

### [如何看待 MySQL vs PGSQL 直播闹剧](../../content/pg/mysql-pg-live-drama/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [08.webp · L160](../../content/pg/mysql-pg-live-drama/index.md#L160)、[09.webp · L172](../../content/pg/mysql-pg-live-drama/index.md#L172)。
- [ ] **先核数据 · 搜索热度与地域差异**　原图有 Google Trends、百度及 Yandex 等不同来源。按原词、地区、比较组合、日期窗口取得当期序列，保留各平台归一化方式及复合图的来源。
  [12.webp · L204](../../content/pg/mysql-pg-live-drama/index.md#L204)、[22.webp · L288](../../content/pg/mysql-pg-live-drama/index.md#L288)、[23.webp · L296](../../content/pg/mysql-pg-live-drama/index.md#L296)、[24.webp · L300](../../content/pg/mysql-pg-live-drama/index.md#L300)、[25.webp · L306](../../content/pg/mysql-pg-live-drama/index.md#L306)、[26.webp · L318](../../content/pg/mysql-pg-live-drama/index.md#L318)、[27.webp · L322](../../content/pg/mysql-pg-live-drama/index.md#L322)、[28.webp · L326](../../content/pg/mysql-pg-live-drama/index.md#L326)、[30.webp · L336](../../content/pg/mysql-pg-live-drama/index.md#L336)、[31.webp · L342](../../content/pg/mysql-pg-live-drama/index.md#L342)、[32.webp · L346](../../content/pg/mysql-pg-live-drama/index.md#L346)、[33.webp · L354](../../content/pg/mysql-pg-live-drama/index.md#L354)、[34.webp · L358](../../content/pg/mysql-pg-live-drama/index.md#L358)。
- [ ] **先核数据 · 调查样本与加权使用率**　按 2023 年原始问卷核对国别、从业年限和抽样口径。加权情景单独呈现，标明作者对缺席样本的假设。
  [13.webp · L216](../../content/pg/mysql-pg-live-drama/index.md#L216)、[15.webp · L232](../../content/pg/mysql-pg-live-drama/index.md#L232)、[16.webp · L238](../../content/pg/mysql-pg-live-drama/index.md#L238)。
- [ ] **先核数据 · 当前使用与未来意愿流向**　从当年问卷的同一批受访者重算“已用 × 想用”交叉人数。用桑基图或热力图，保留分组与方向。两列边际百分比推不回交叉人数。 [数据说明](README.md#survey)
  [17.webp · L244](../../content/pg/mysql-pg-live-drama/index.md#L244)。
- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [20.webp · L266](../../content/pg/mysql-pg-live-drama/index.md#L266)。
- [ ] **可重做 · PG 与 MySQL 使用率的相关性**　取文章对应六年、同群体的两列调查占比，以年度为点标注，重算相关系数。散点展示的是年度相关，交叉流向另需受访者级别数据。 [数据说明](README.md#survey)
  [37.webp · L378](../../content/pg/mysql-pg-live-drama/index.md#L378)。

### [OpenHalo：MySQL线缆兼容的PostgreSQL来了！](../../content/pg/openhalo-mysql/index.md)

- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [db-engine.png · L18](../../content/pg/openhalo-mysql/index.md#L18)（[英 L16](../../content/pg/openhalo-mysql/index.en.md#L16)）。

### [OrioleDB来了！4x性能，消除顽疾，存算分离](../../content/pg/orioledb-is-coming/index.md)

- [ ] **先核数据 · 上游版本性能对照**　按图边的上游评测，取发文时的版本、测试集、硬件及并发结果。用线或分组柱展示。写入、点查和相对倍数分别标单位。
  [bench.png · L20](../../content/pg/orioledb-is-coming/index.md#L20)（[英 · bench.en.webp L18](../../content/pg/orioledb-is-coming/index.en.md#L18)）。

### [PostgreSQL取得对MySQL的压倒性优势](../../content/pg/pg-beats-mysql/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [02.webp · L18](../../content/pg/pg-beats-mysql/index.md#L18)、[06.webp · L50](../../content/pg/pg-beats-mysql/index.md#L50)。

### [PostgreSQL荣获2024年度数据库之王！（第五次）](../../content/pg/pg-dbeng-2024/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [wxmp-pg-dbeng-2024-03.webp · L23](../../content/pg/pg-dbeng-2024/index.md#L23)、[wxmp-pg-dbeng-2024-04.webp · L29](../../content/pg/pg-dbeng-2024/index.md#L29)。
- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [wxmp-pg-dbeng-2024-05.webp · L41](../../content/pg/pg-dbeng-2024/index.md#L41)、[wxmp-pg-dbeng-2024-06.webp · L43](../../content/pg/pg-dbeng-2024/index.md#L43)、[wxmp-pg-dbeng-2024-09.webp · L55](../../content/pg/pg-dbeng-2024/index.md#L55)、[wxmp-pg-dbeng-2024-10.webp · L59](../../content/pg/pg-dbeng-2024/index.md#L59)、[wxmp-pg-dbeng-2024-11.webp · L63](../../content/pg/pg-dbeng-2024/index.md#L63)。
- [ ] **可重做 · DB-Engines 年度变化矩形树图**　从月度分数计算原报告时段的变化，先核对原图矩形面积的定义，颜色保留增减方向。若改用发散条形，可直接读出分差。 [数据说明](README.md#engine)
  [wxmp-pg-dbeng-2024-08.webp · L51](../../content/pg/pg-dbeng-2024/index.md#L51)。
- [ ] **先核数据 · DB-Engines 分组及国产数据库对比**　逐月分数已定位。复核原文采用的 46 款产品名单、别名、排除项与比较基准后，可重做归并面积、分差和单库曲线。 [数据说明](README.md#engine)
  [wxmp-pg-dbeng-2024-12.webp · L67](../../content/pg/pg-dbeng-2024/index.md#L67)。

### [用PG的开发者，年薪比MySQL多赚四成？](../../content/pg/pg-dev-salary/index.md)

- [ ] **可重做 · 开发者薪酬**　文章给出 2023 年调查的 SQL、汇率与样本筛选。按国家、PG/MySQL 与分位数平行展示，注明可同时使用多个数据库。 [数据说明](README.md#survey)
  [01.webp · L23](../../content/pg/pg-dev-salary/index.md#L23)、[04.webp · L73](../../content/pg/pg-dev-salary/index.md#L73)、[07.webp · L87](../../content/pg/pg-dev-salary/index.md#L87)。
- [ ] **可重做 · 开发者调查使用率变化**　使用 2017–2023 年同口径调查序列，沿用原图的受访者选择，鼠标悬停看单年值。 [数据说明](README.md#survey)
  [09.webp · L103](../../content/pg/pg-dev-salary/index.md#L103)、[10.webp · L107](../../content/pg/pg-dev-salary/index.md#L107)。

### [谁整合好DuckDB，谁赢得OLAP世界](../../content/pg/pg-duckdb/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [used-prof-2023-2024.png · L34](../../content/pg/pg-duckdb/index.md#L34)（[英 L34](../../content/pg/pg-duckdb/index.en.md#L34)）。
- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [db-engine-duckdb.png · L38](../../content/pg/pg-duckdb/index.md#L38)（[英 L38](../../content/pg/pg-duckdb/index.en.md#L38)）。

### [PostgreSQL 正在吞噬数据库世界](../../content/pg/pg-eat-db-world/index.md)

- [ ] **先核数据 · ClickBench 数据库比较**　取原文对应的 ClickBench 结果版本、机器与存储类别、运行轮次和相对耗时基线。横向条形图可展示引擎与实际值。
  [clickbench.png · L17](../../content/pg/pg-eat-db-world/index.md#L17)（[英 · clickbench-en.png L20](../../content/pg/pg-eat-db-world/index.en.md#L20)）。
- [ ] **先核数据 · 存储 I/O 与网络带宽演进**　按产品世代／年份与原单位取图中带年份的规格点。核实对数刻度。对照不同技术的时间跨度时标出未覆盖年份。
  [io-bandwidth.png · L45](../../content/pg/pg-eat-db-world/index.md#L45)（[英 L48](../../content/pg/pg-eat-db-world/index.en.md#L48)）。
- [ ] **先核数据 · PostgreSQL 社区问卷**　对照原年度 State of PostgreSQL 报告的题目、分母与多选方式。可将带数值的项目画成横条或按年分组，保留发布方和年度。
  [survey.png · L67](../../content/pg/pg-eat-db-world/index.md#L67)（[英 L70](../../content/pg/pg-eat-db-world/index.en.md#L70)）。
- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [sf-survey.png · L107](../../content/pg/pg-eat-db-world/index.md#L107)（[英 L106](../../content/pg/pg-eat-db-world/index.en.md#L106)）、[sf-trend.jpg · L111](../../content/pg/pg-eat-db-world/index.md#L111)（[英 · sf-trend-en.webp L110](../../content/pg/pg-eat-db-world/index.en.md#L110)）。

### [为什么PostgreSQL是未来数据库的事实标准？](../../content/pg/pg-for-everything/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [pg-for-everything-2.png · L60](../../content/pg/pg-for-everything/index.md#L60)、[pg-for-everything-3.png · L66](../../content/pg/pg-for-everything/index.md#L66)。
- [ ] **先核数据 · PostgreSQL 社区问卷**　对照原年度 State of PostgreSQL 报告的题目、分母与多选方式。可将带数值的项目画成横条或按年分组，保留发布方和年度。
  [pg-for-everything-4.png · L72](../../content/pg/pg-for-everything/index.md#L72)。

### [PostgreSQL 高可用到底怎么做？](../../content/pg/pg-ha-sota/index.md)

- [ ] **先核数据 · 故障恢复时间 RTO**　Pigsty 文档已有总图、主动与被动故障的 ECharts。沿用分组／分阶段堆叠结构，核旧参数、最好／平均／最坏秒数。拼图里的流程和公式仍有用。 [数据说明](README.md#rto)
  [rto-chart.webp · L175](../../content/pg/pg-ha-sota/index.md#L175)（[英 · rto-chart-en.webp L149](../../content/pg/pg-ha-sota/index.en.md#L149)）、[active.webp · L207](../../content/pg/pg-ha-sota/index.md#L207)（[英 L176](../../content/pg/pg-ha-sota/index.en.md#L176)）、[passive.webp · L209](../../content/pg/pg-ha-sota/index.md#L209)（[英 L178](../../content/pg/pg-ha-sota/index.en.md#L178)）。

### [为什么PostgreSQL是最成功的数据库？](../../content/pg/pg-is-best/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [pg-is-best-2.png · L22](../../content/pg/pg-is-best/index.md#L22)（[英 · pg-is-best-2-en.webp L22](../../content/pg/pg-is-best/index.en.md#L22)）、[pg-is-best-3.png · L37](../../content/pg/pg-is-best/index.md#L37)（[英 L37](../../content/pg/pg-is-best/index.en.md#L37)）、[pg-is-best-4.png · L45](../../content/pg/pg-is-best/index.md#L45)（[英 · pg-is-best-4-en.webp L45](../../content/pg/pg-is-best/index.en.md#L45)）、[pg-is-best-5.png · L62](../../content/pg/pg-is-best/index.md#L62)（[英 · pg-is-best-5-en.webp L62](../../content/pg/pg-is-best/index.en.md#L62)）、[pg-is-best-6.png · L93](../../content/pg/pg-is-best/index.md#L93)（[英 · pg-is-best-6-en.webp L91](../../content/pg/pg-is-best/index.en.md#L91)）。
- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [pg-is-best-7.png · L115](../../content/pg/pg-is-best/index.md#L115)（[英 L113](../../content/pg/pg-is-best/index.en.md#L113)）。

### [PostgreSQL好处都有啥](../../content/pg/pg-is-good/index.md)

- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [pg-is-good-4.png · L118](../../content/pg/pg-is-good/index.md#L118)（[英 L120](../../content/pg/pg-is-good/index.en.md#L120)）。

### [为什么PostgreSQL前途无量？](../../content/pg/pg-is-great/index.md)

- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [pg-is-great-1.png · L19](../../content/pg/pg-is-great/index.md#L19)（[英 L19](../../content/pg/pg-is-great/index.en.md#L19)）。

### [PostgreSQL：最成功的数据库](../../content/pg/pg-is-no1/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [pg-is-no1-1.png · L12](../../content/pg/pg-is-no1/index.md#L12)（[英 · pg-is-no1-1.en.webp L11](../../content/pg/pg-is-no1/index.en.md#L11)）、[pg-is-no1-2.png · L42](../../content/pg/pg-is-no1/index.md#L42)（[英 L35](../../content/pg/pg-is-no1/index.en.md#L35)）、[pg-is-no1-4.png · L73](../../content/pg/pg-is-no1/index.md#L73)（[英 L61](../../content/pg/pg-is-no1/index.en.md#L61)）、[pg-is-no1-5.png · L81](../../content/pg/pg-is-no1/index.md#L81)（[英 L67](../../content/pg/pg-is-no1/index.en.md#L67)）、[pg-is-no1-6.png · L96](../../content/pg/pg-is-no1/index.md#L96)（[英 L81](../../content/pg/pg-is-no1/index.en.md#L81)）、[pg-is-no1-8.png · L115](../../content/pg/pg-is-no1/index.md#L115)（[英 L97](../../content/pg/pg-is-no1/index.en.md#L97)）。
- [ ] **可重做 · 数据库调查动态气泡图**　正文写明 X 轴为使用率、Y 轴为净喜爱度，气泡大小按使用率与喜爱度的几何平均数。用 2017–2023 年同口径数据，给中文动图与英文静态图加年份切换。
  [pg-is-no1-3.gif · L51](../../content/pg/pg-is-no1/index.md#L51)（[英 · pg-is-no1-3.en.webp L43](../../content/pg/pg-is-no1/index.en.md#L43)）。
- [ ] **先核数据 · PostgreSQL 社区问卷**　对照原年度 State of PostgreSQL 报告的题目、分母与多选方式。可将带数值的项目画成横条或按年分组，保留发布方和年度。
  [pg-is-no1-7.png · L100](../../content/pg/pg-is-no1/index.md#L100)（[英 L85](../../content/pg/pg-is-no1/index.en.md#L85)）、[pg-is-no1-10.png · L156](../../content/pg/pg-is-no1/index.md#L156)（[英 L121](../../content/pg/pg-is-no1/index.en.md#L121)）。

### [StackOverflow 2024调研：PostgreSQL已经杀疯了](../../content/pg/pg-is-no1-again/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [database-used-prof.png · L19](../../content/pg/pg-is-no1-again/index.md#L19)（[英 L18](../../content/pg/pg-is-no1-again/index.en.md#L18)）、[trend-used-prof.png · L27](../../content/pg/pg-is-no1-again/index.md#L27)（[英 L26](../../content/pg/pg-is-no1-again/index.en.md#L26)）、[used-prof-2023-2024.png · L32](../../content/pg/pg-is-no1-again/index.md#L32)（[英 L31](../../content/pg/pg-is-no1-again/index.en.md#L31)）、[database-admire-desire.png · L40](../../content/pg/pg-is-no1-again/index.md#L40)（[英 L39](../../content/pg/pg-is-no1-again/index.en.md#L39)）、[trend-loved.png · L46](../../content/pg/pg-is-no1-again/index.md#L46)（[英 L45](../../content/pg/pg-is-no1-again/index.en.md#L45)）、[loved-2023-2024.png · L54](../../content/pg/pg-is-no1-again/index.md#L54)（[英 L53](../../content/pg/pg-is-no1-again/index.en.md#L53)）、[trend-wanted.png · L58](../../content/pg/pg-is-no1-again/index.md#L58)（[英 L57](../../content/pg/pg-is-no1-again/index.en.md#L57)）。

### [PostgreSQL 吞噬数据库世界](../../content/pg/pg-is-the-database/index.md)

- [ ] **先核数据 · ClickBench 数据库比较**　取原文对应的 ClickBench 结果版本、机器与存储类别、运行轮次和相对耗时基线。横向条形图可展示引擎与实际值。
  [clickbench.png · L33](../../content/pg/pg-is-the-database/index.md#L33)（[英 · clickbench-en.png L21](../../content/pg/pg-is-the-database/index.en.md#L21)）。
- [ ] **先核数据 · 存储 I/O 与网络带宽演进**　按产品世代／年份与原单位取图中带年份的规格点。核实对数刻度。对照不同技术的时间跨度时标出未覆盖年份。
  [io-bandwidth.png · L63](../../content/pg/pg-is-the-database/index.md#L63)（[英 L49](../../content/pg/pg-is-the-database/index.en.md#L49)）。
- [ ] **先核数据 · PostgreSQL 社区问卷**　对照原年度 State of PostgreSQL 报告的题目、分母与多选方式。可将带数值的项目画成横条或按年分组，保留发布方和年度。
  [survey.png · L92](../../content/pg/pg-is-the-database/index.md#L92)（[英 L71](../../content/pg/pg-is-the-database/index.en.md#L71)）。
- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [sf-survey.png · L143](../../content/pg/pg-is-the-database/index.md#L143)（[英 L107](../../content/pg/pg-is-the-database/index.en.md#L107)）、[sf-trend.jpg · L147](../../content/pg/pg-is-the-database/index.md#L147)（[英 L111](../../content/pg/pg-is-the-database/index.en.md#L111)）。

### [PostgreSQL的KPI](../../content/pg/pg-load/index.md)

- **保留截图 · 数据库负载监控示例**　图用于解释 PG Load 的定义。保留采样窗口及量纲，取到 TPS、事务耗时和 CPU 核数的同期序列后再补联动曲线。
  [pg-load-fig.png · L86](../../content/pg/pg-load/index.md#L86)（[英 L85](../../content/pg/pg-load/index.en.md#L85)）。
- **保留截图 · 故障现场与运行监控**　保留带时间窗与指标口径的现场截图。有原始指标时另加可缩放的时序与事件标注。
  [pg-load-compare.png · L184](../../content/pg/pg-load/index.md#L184)（[英 L182](../../content/pg/pg-load/index.en.md#L182)）、[pg-load-cluster.png · L196](../../content/pg/pg-load/index.md#L196)（[英 L194](../../content/pg/pg-load/index.en.md#L194)）。

### [PostgreSQL 中文版来了](../../content/pg/pg-nls/index.md)

- [x] **已重做 · PG 19 翻译快照**　[17 种语言完成率 · L34](../../content/pg/pg-nls/index.md#L34)（[英 L38](../../content/pg/pg-nls/index.en.md#L38)）、[28 个目录、条数和 80% 打包线 · L51](../../content/pg/pg-nls/index.md#L51)（[英 L57](../../content/pg/pg-nls/index.en.md#L57)）。 [数据说明](README.md#nls)

### [PostgreSQL 到底有多强？](../../content/pg/pg-performence/index.md)

- [x] **已重做 · pgbench**　[五配置读写 · L51](../../content/pg/pg-performence/index.md#L51)（[英 L52](../../content/pg/pg-performence/index.en.md#L52)）、[读写随并发变化 · L62](../../content/pg/pg-performence/index.md#L62)（[英 L63](../../content/pg/pg-performence/index.en.md#L63)）、[五配置点查 · L82](../../content/pg/pg-performence/index.md#L82)（[英 L83](../../content/pg/pg-performence/index.en.md#L83)）、[点查随并发变化 · L93](../../content/pg/pg-performence/index.md#L93)（[英 L94](../../content/pg/pg-performence/index.en.md#L94)）。
- [x] **已重做 · sysbench**　[极限点查 · L155](../../content/pg/pg-performence/index.md#L155)（[英 L156](../../content/pg/pg-performence/index.en.md#L156)）、[四负载对比 · L179](../../content/pg/pg-performence/index.md#L179)（[英 L180](../../content/pg/pg-performence/index.en.md#L180)）、[十负载总 QPS（旧图 11） · L227](../../content/pg/pg-performence/index.md#L227)（[英 L228](../../content/pg/pg-performence/index.en.md#L228)）、[八负载每核 QPS（旧图 10） · L247](../../content/pg/pg-performence/index.md#L247)（[英 L248](../../content/pg/pg-performence/index.en.md#L248)）。
- [x] **已重做 · TPC-H**　[十二组 QPH · L314](../../content/pg/pg-performence/index.md#L314)（[英 L315](../../content/pg/pg-performence/index.en.md#L315)）。
- **保留截图 · 六年数据库调查**　[Stack Overflow 2017–2022 调查 · L339](../../content/pg/pg-performence/index.md#L339)（[英 L338](../../content/pg/pg-performence/index.en.md#L338)）。
- [ ] **保留截图 · 厂商对照、压测现场与论文原图**　MySQL 5.7/8.0 与论文中的 HTAP 吞吐前沿缺少完整同批坐标。Grafana 截图记录现场。[pg-performence-6.png](../../content/pg/pg-performence/index.md#L147)、[pg-performence-8.png](../../content/pg/pg-performence/index.md#L171)、[pg-performence-13.png](../../content/pg/pg-performence/index.md#L331)。[数据与差异](README.md#bench)

### [PostgreSQL可以替代微软SQL Server吗？](../../content/pg/pg-replace-mssql/index.md)

- [ ] **先核数据 · Gartner 数据库市场份额排名**　取 Gartner 同期的排名序列作排名折线，保留年度、厂商映射与并列规则。
  [marketshare.png · L20](../../content/pg/pg-replace-mssql/index.md#L20)（[英 L20](../../content/pg/pg-replace-mssql/index.en.md#L20)）。
- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [dbengine.png · L75](../../content/pg/pg-replace-mssql/index.md#L75)（[英 · dbengine.en.webp L76](../../content/pg/pg-replace-mssql/index.en.md#L76)）。

### [令人惊叹的PostgreSQL可伸缩性](../../content/pg/pg-scalability/index.md)

- [ ] **先核数据 · 全球互联网流量**　历史报告中的流量曲线需要同一监测机构、时间范围与指标口径。取得当时的序列后可放大查看关键年份。
  [scalability-1.jpg · L14](../../content/pg/pg-scalability/index.md#L14)（[英 L13](../../content/pg/pg-scalability/index.en.md#L13)）。

### [PostgreSQL 2024 社区现状调查报告](../../content/pg/pg-survey-2024/index.md)

- [ ] **先核数据 · PostgreSQL 社区问卷**　对照原年度 State of PostgreSQL 报告的题目、分母与多选方式。可将带数值的项目画成横条或按年分组，保留发布方和年度。
  [02.webp · L33](../../content/pg/pg-survey-2024/index.md#L33)、[03.webp · L35](../../content/pg/pg-survey-2024/index.md#L35)、[04.webp · L45](../../content/pg/pg-survey-2024/index.md#L45)、[07.webp · L63](../../content/pg/pg-survey-2024/index.md#L63)、[08.webp · L65](../../content/pg/pg-survey-2024/index.md#L65)、[09.webp · L69](../../content/pg/pg-survey-2024/index.md#L69)、[10.webp · L79](../../content/pg/pg-survey-2024/index.md#L79)、[11.webp · L85](../../content/pg/pg-survey-2024/index.md#L85)、[12.webp · L95](../../content/pg/pg-survey-2024/index.md#L95)。

### [PostgreSQL，三十而立](../../content/pg/pg-turns-30/index.md)

- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [07.webp · L101](../../content/pg/pg-turns-30/index.md#L101)（[英 L101](../../content/pg/pg-turns-30/index.en.md#L101)）。

### [PostgreSQL vs MySQL 2026](../../content/pg/pg-vs-mysql-2026/index.md)

- [ ] **可重做 · PG 与 MySQL 的四项调查指标**　图内是 2025 年两者在四项指标上的条形比较。按实际图意重做并改图注。真正的意向流向图在 so2025-pg 的 sf-flow.jpg。
  [survey.webp · L21](../../content/pg/pg-vs-mysql-2026/index.md#L21)（[英 L22](../../content/pg/pg-vs-mysql-2026/index.en.md#L22)）。
- **保留截图 · JetBrains 配图来源待核**　正文归为 JetBrains，图内却写 Used (Professional Developer @ 2025)、Loved、Wanted，读数也与同年 Stack Overflow 图相符。JetBrains 的官方图表展示使用率及其历史趋势，重做前按原出处核对。[JetBrains 2025 调查](https://devecosystem-2025.jetbrains.com/tools-and-trends)
  [jetbrains.webp · L27](../../content/pg/pg-vs-mysql-2026/index.md#L27)（[英 L28](../../content/pg/pg-vs-mysql-2026/index.en.md#L28)）。
- [ ] **可重做 · Docker Hub 每周拉取量**　正文给出了该周两项近似值 2800 万和 740 万。用双横条保留“约”、截取时间与周口径。此指标按镜像拉取计。
  [docker.webp · L33](../../content/pg/pg-vs-mysql-2026/index.md#L33)（[英 L34](../../content/pg/pg-vs-mysql-2026/index.en.md#L34)）。
- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [dbengines.webp · L97](../../content/pg/pg-vs-mysql-2026/index.md#L97)（[英 L98](../../content/pg/pg-vs-mysql-2026/index.en.md#L98)）。

### [为什么要做 PostgreSQL 汉化？](../../content/pg/pg-zh-tw/index.md)

- [ ] **先核数据 · PG 18 与 19 翻译变化**　用 2026-10-10 的 Babel 状态或当日两分支消息目录。组件 × 语言用热力图，两版本用哑铃图。逐项核对截图，保留缺失与零的区别。
  [coverage.webp · L22](../../content/pg/pg-zh-tw/index.md#L22)（[英 L22](../../content/pg/pg-zh-tw/index.en.md#L22)）、[languages.webp · L32](../../content/pg/pg-zh-tw/index.md#L32)（[英 L32](../../content/pg/pg-zh-tw/index.en.md#L32)）。

### [PostgreSQL 12 过保，PG 17 上位](../../content/pg/pg12-eol-pg17-up/index.md)

- [ ] **先核数据 · 上游版本性能对照**　按图边的上游评测，取发文时的版本、测试集、硬件及并发结果。用线或分组柱展示。写入、点查和相对倍数分别标单位。
  [pg17-qps.png · L59](../../content/pg/pg12-eol-pg17-up/index.md#L59)（[英 L59](../../content/pg/pg12-eol-pg17-up/index.en.md#L59)）。

### [PostgreSQL 宏观查询优化之 pg_stat_statements](../../content/pg/pgss/index.md)

- **保留截图 · 故障现场与运行监控**　保留带时间窗与指标口径的现场截图。有原始指标时另加可缩放的时序与事件标注。
  [pgss-4.png · L156](../../content/pg/pgss/index.md#L156)（[英 L156](../../content/pg/pgss/index.en.md#L156)）、[pgss-5.png · L170](../../content/pg/pgss/index.md#L170)（[英 L170](../../content/pg/pgss/index.en.md#L170)）、[pgss-6.png · L180](../../content/pg/pgss/index.md#L180)（[英 L180](../../content/pg/pgss/index.en.md#L180)）、[pgss-7.png · L194](../../content/pg/pgss/index.md#L194)（[英 L194](../../content/pg/pgss/index.en.md#L194)）、[pgss-8.png · L206](../../content/pg/pgss/index.md#L206)（[英 L206](../../content/pg/pgss/index.en.md#L206)）、[pgss-9.png · L216](../../content/pg/pgss/index.md#L216)（[英 L216](../../content/pg/pgss/index.en.md#L216)）、[pgss-10.png · L228](../../content/pg/pgss/index.md#L228)（[英 L228](../../content/pg/pgss/index.en.md#L228)）、[pgss-11.png · L238](../../content/pg/pgss/index.md#L238)（[英 L238](../../content/pg/pgss/index.en.md#L238)）、[pgss-12.png · L272](../../content/pg/pgss/index.md#L272)（[英 L272](../../content/pg/pgss/index.en.md#L272)）、[pgss-13.png · L284](../../content/pg/pgss/index.md#L284)（[英 L284](../../content/pg/pgss/index.en.md#L284)）、[pgss-14.png · L292](../../content/pg/pgss/index.md#L292)（[英 L292](../../content/pg/pgss/index.en.md#L292)）、[pgss-15.png · L310](../../content/pg/pgss/index.md#L310)（[英 L310](../../content/pg/pgss/index.en.md#L310)）、[pgss-16.png · L320](../../content/pg/pgss/index.md#L320)（[英 L320](../../content/pg/pgss/index.en.md#L320)）、[pgss-17.png · L334](../../content/pg/pgss/index.md#L334)（[英 L334](../../content/pg/pgss/index.en.md#L334)）。

### [PostgreSQL主宰数据库世界，而谁来吞噬PG？](../../content/pg/proprity-pg/index.md)

- [ ] **可重做 · 使用 PostgreSQL 的公司所在行业**　按原图署名 Enlyft 的带数值行业柱逐项转录。标出统计范围与快照期，保留样本来源。
  [postgresql_industry.png · L28](../../content/pg/proprity-pg/index.md#L28)（[英 L28](../../content/pg/proprity-pg/index.en.md#L28)）。
- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [mongo-trend.jpg · L52](../../content/pg/proprity-pg/index.md#L52)（[英 L51](../../content/pg/proprity-pg/index.en.md#L51)）。

### [驳《MySQL：这个星球最成功的数据库》](../../content/pg/rebut-mysql-best/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [02.webp · L17](../../content/pg/rebut-mysql-best/index.md#L17)。
- [ ] **先核数据 · 搜索热度与地域差异**　原图有 Google Trends、百度及 Yandex 等不同来源。按原词、地区、比较组合、日期窗口取得当期序列，保留各平台归一化方式及复合图的来源。
  [05.webp · L41](../../content/pg/rebut-mysql-best/index.md#L41)、[15.webp · L107](../../content/pg/rebut-mysql-best/index.md#L107)、[16.webp · L111](../../content/pg/rebut-mysql-best/index.md#L111)、[17.webp · L113](../../content/pg/rebut-mysql-best/index.md#L113)、[18.webp · L117](../../content/pg/rebut-mysql-best/index.md#L117)、[19.webp · L121](../../content/pg/rebut-mysql-best/index.md#L121)、[20.webp · L129](../../content/pg/rebut-mysql-best/index.md#L129)、[21.webp · L133](../../content/pg/rebut-mysql-best/index.md#L133)、[22.webp · L135](../../content/pg/rebut-mysql-best/index.md#L135)。
- [ ] **先核数据 · 调查样本与加权使用率**　按 2023 年原始问卷核对国别、从业年限和抽样口径。加权情景单独呈现，标明作者对缺席样本的假设。
  [06.webp · L51](../../content/pg/rebut-mysql-best/index.md#L51)、[08.webp · L63](../../content/pg/rebut-mysql-best/index.md#L63)、[09.webp · L67](../../content/pg/rebut-mysql-best/index.md#L67)。
- [ ] **先核数据 · 当前使用与未来意愿流向**　从当年问卷的同一批受访者重算“已用 × 想用”交叉人数。用桑基图或热力图，保留分组与方向。两列边际百分比推不回交叉人数。 [数据说明](README.md#survey)
  [10.webp · L71](../../content/pg/rebut-mysql-best/index.md#L71)。
- [ ] **可重做 · DB-Engines 月度热度**　按发布时点取月分数，沿用原图的基期、单位与坐标。可筛选引擎。 [数据说明](README.md#engine)
  [13.webp · L95](../../content/pg/rebut-mysql-best/index.md#L95)。
- [ ] **可重做 · PG 与 MySQL 使用率的相关性**　取文章对应六年、同群体的两列调查占比，以年度为点标注，重算相关系数。散点展示的是年度相关，交叉流向另需受访者级别数据。 [数据说明](README.md#survey)
  [25.webp · L151](../../content/pg/rebut-mysql-best/index.md#L151)。

### [PG慢查询诊断方法论](../../content/pg/slow-query/index.md)

- **保留截图 · 故障现场与运行监控**　保留带时间窗与指标口径的现场截图。有原始指标时另加可缩放的时序与事件标注。
  [slow-query-1.jpg · L96](../../content/pg/slow-query/index.md#L96)、[slow-query-2.png · L102](../../content/pg/slow-query/index.md#L102)、[slow-query-3.jpg · L112](../../content/pg/slow-query/index.md#L112)。

### [PostgreSQL 已主宰数据库世界](../../content/pg/so2025-pg/index.md)

- [ ] **可重做 · Stack Overflow 使用率、喜爱度与需求**　按文章年份和受访群体取数。排名用横条，跨年比较用折线。 [数据说明](README.md#survey)
  [sf-used.png · L22](../../content/pg/so2025-pg/index.md#L22)（[英 L19](../../content/pg/so2025-pg/index.en.md#L19)）、[sf-used-prof.png · L30](../../content/pg/so2025-pg/index.md#L30)（[英 L25](../../content/pg/so2025-pg/index.en.md#L25)）、[sf-used-trend.jpg · L34](../../content/pg/so2025-pg/index.md#L34)（[英 L29](../../content/pg/so2025-pg/index.en.md#L29)）、[sf-used-delta.png · L43](../../content/pg/so2025-pg/index.md#L43)（[英 L35](../../content/pg/so2025-pg/index.en.md#L35)）、[sf-want-love.png · L63](../../content/pg/so2025-pg/index.md#L63)（[英 L51](../../content/pg/so2025-pg/index.en.md#L51)）、[sf-loved-trend.png · L72](../../content/pg/so2025-pg/index.md#L72)（[英 L57](../../content/pg/so2025-pg/index.en.md#L57)）、[sf-want-love.png · L90](../../content/pg/so2025-pg/index.md#L90)（[英 L71](../../content/pg/so2025-pg/index.en.md#L71)）、[sf-wanted-trend.png · L96](../../content/pg/so2025-pg/index.md#L96)（[英 L75](../../content/pg/so2025-pg/index.en.md#L75)）。
- [ ] **先核数据 · 当前使用与未来意愿流向**　从当年问卷的同一批受访者重算“已用 × 想用”交叉人数。用桑基图或热力图，保留分组与方向。两列边际百分比推不回交叉人数。 [数据说明](README.md#survey)
  [sf-flow.jpg · L106](../../content/pg/so2025-pg/index.md#L106)（[英 L83](../../content/pg/so2025-pg/index.en.md#L83)）。

### [TimescaleDB 快速上手](../../content/pg/timescale-install/index.md)

- [ ] **先核数据 · 上游版本性能对照**　按图边的上游评测，取发文时的版本、测试集、硬件及并发结果。用线或分组柱展示。写入、点查和相对倍数分别标单位。
  [timescale-vs-postgres-insert-1B.jpg · L254](../../content/pg/timescale-install/index.md#L254)（[英 L254](../../content/pg/timescale-install/index.en.md#L254)）。

<a id="pigsty"></a>

## Pigsty

### [更好的开源RDS替代：Pigsty](../../content/pigsty/better-rds-alternative/index.md)

- [ ] **可重做 · 演讲中的 PostgreSQL 吞吐对比**　这两页复用了 pg-performence 的 sysbench 和 pgbench。可用同一份 pgtpc 数据重做数值面板，保留演讲稿的说明与排版语境。 [数据说明](README.md#bench)
  [31.webp · L187](../../content/pigsty/better-rds-alternative/index.md#L187)、[32.webp · L193](../../content/pigsty/better-rds-alternative/index.md#L193)。
- [ ] **先核数据 · 自建与云服务的成本增长情景**　先还原原图的费率、增长假设与横轴周期，按模型绘制情景曲线或堆叠柱。正文中的个别报价不足以还原全时段。
  [43.webp · L245](../../content/pigsty/better-rds-alternative/index.md#L245)、[44.webp · L249](../../content/pigsty/better-rds-alternative/index.md#L249)。

### [Pigsty Star 破 5000，一个人的 PG 发行版](../../content/pigsty/star-5000/index.md)

- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [02.webp · L15](../../content/pigsty/star-5000/index.md#L15)（[英 L15](../../content/pigsty/star-5000/index.en.md#L15)）。

### [PG与Pigsty用户需求问卷调研结果](../../content/pigsty/user-survey-2022/index.md)

- [ ] **可重做 · 受访者岗位、从业年限与团队规模**　按原题各选项的人数做横条，保留岗位、年限和规模三种分类。同题的结果表与比例图可合并。
  [01.webp · L17](../../content/pigsty/user-survey-2022/index.md#L17)、[02.webp · L19](../../content/pigsty/user-survey-2022/index.md#L19)、[03.webp · L23](../../content/pigsty/user-survey-2022/index.md#L23)、[04.webp · L25](../../content/pigsty/user-survey-2022/index.md#L25)、[05.webp · L29](../../content/pigsty/user-survey-2022/index.md#L29)、[06.webp · L31](../../content/pigsty/user-survey-2022/index.md#L31)。
- [ ] **可重做 · 受访公司数据量**　保留从 GB 到 PB 的原始容量档位，横条同时显示人数和比例。
  [07.webp · L37](../../content/pigsty/user-survey-2022/index.md#L37)、[08.webp · L39](../../content/pigsty/user-survey-2022/index.md#L39)。
- [ ] **可重做 · 使用的数据库与管理工具**　数据库使用是多选题。按数据库和管理工具分别作图，显示各选项人数与该题有效样本数。
  [09.webp · L45](../../content/pigsty/user-survey-2022/index.md#L45)、[10.webp · L47](../../content/pigsty/user-survey-2022/index.md#L47)、[11.webp · L53](../../content/pigsty/user-survey-2022/index.md#L53)。
- [ ] **可重做 · 功能需求优先级**　用原图的加权分作排序横条，保留选出五项能力的题意，悬停显示分值。
  [12.webp · L59](../../content/pigsty/user-survey-2022/index.md#L59)、[13.webp · L61](../../content/pigsty/user-survey-2022/index.md#L61)。
- [ ] **可重做 · 用户知晓、了解渠道与使用**　77 人中 70 人听说过、其中 40 人用过。知晓和使用可共用一张分阶段人数图，了解渠道另列。
  [14.webp · L67](../../content/pigsty/user-survey-2022/index.md#L67)、[15.webp · L69](../../content/pigsty/user-survey-2022/index.md#L69)、[16.webp · L71](../../content/pigsty/user-survey-2022/index.md#L71)。
- [ ] **可重做 · 净推荐值 NPS**　按 40 名实际用户的评分分布作柱状图，汇总 33 名推荐者、6 名中立者、1 名贬损者，NPS 为 80。
  [18.webp · L83](../../content/pigsty/user-survey-2022/index.md#L83)。

### [Pigsty v2.6：PG 踢馆 OLAP](../../content/pigsty/v2.6/index.md)

- [ ] **先核数据 · ClickBench 数据库比较**　取原文对应的 ClickBench 结果版本、机器与存储类别、运行轮次和相对耗时基线。横向条形图可展示引擎与实际值。
  [olap.jpg · L25](../../content/pigsty/v2.6/index.md#L25)（[英 · olap-en.webp L25](../../content/pigsty/v2.6/index.en.md#L25)）。

### [Pigsty v3.5：4K Star，PG18支持，421个扩展](../../content/pigsty/v3.5/index.md)

- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [4k-star.jpg · L17](../../content/pigsty/v3.5/index.md#L17)（[英 L17](../../content/pigsty/v3.5/index.en.md#L17)）。

### [Pigsty v4.0 发布：进入 AI 时代](../../content/pigsty/v4.0/index.md)

- [ ] **先核数据 · 故障恢复时间 RTO**　Pigsty 文档已有总图、主动与被动故障的 ECharts。沿用分组／分阶段堆叠结构，核旧参数、最好／平均／最坏秒数。拼图里的流程和公式仍有用。 [数据说明](README.md#rto)
  [rto-chart.webp · L224](../../content/pigsty/v4.0/index.md#L224)（[英 · rto-chart-en.webp L313](../../content/pigsty/v4.0/index.en.md#L313)）。

### [Pigsty是什么？](../../content/pigsty/what-is-pigsty/index.md)

- [ ] **可重做 · 五年数据库成本**　原图给出 RDS、云服务器、自建 IDC 三种方案的 81／31／15 万元。重做费用横条，中文拼图里的说明与报价依据保留。
  [23.webp · L205](../../content/pigsty/what-is-pigsty/index.md#L205)。

### [Pigsty@2024：今年没啥财运，但事儿整的还不赖](../../content/pigsty/year-2024/index.md)

- [ ] **先核数据 · GitHub Star 历史**　按当时仓库与截止日期复原，沿用各仓库曲线或堆叠口径。只有首尾数字时保留历史图。
  [07.webp · L55](../../content/pigsty/year-2024/index.md#L55)。
- **保留截图 · 访问量与读者构成**　拿到同一日期窗口的统计导出后，再补请求量、页面响应或用户趋势。
  [09.webp · L63](../../content/pigsty/year-2024/index.md#L63)、[10.webp · L69](../../content/pigsty/year-2024/index.md#L69)。

<a id="trip"></a>

## 旅行

### [珠峰东坡：嘎玛沟徒步](../../content/trip/2018-gamagou/index.md)

- [ ] **先核数据 · 嘎玛沟徒步的海拔剖面**　路线图下沿有海拔曲线。14 个营地／垭口可直接作节点高度图。要按里程还原沿途起伏，需要带高度的原始轨迹。现有照片地图可配合阅读。
  [1-route.jpg · L12](../../content/trip/2018-gamagou/index.md#L12)（[英 L12](../../content/trip/2018-gamagou/index.en.md#L12)）。
