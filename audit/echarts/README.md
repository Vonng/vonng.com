# 哪些博客配图值得换成 ECharts

2026-12-01 盘点，12 月 2 日更新。中英文各保留 11 处原生 ECharts，分布在 PostgreSQL 性能与中文翻译进度两篇。下表为改造前的全站统计。

[逐图清单](figures.md) 标出了 **106 篇文章**的图片文件名、中英文正文行号、数据来源或缺口，以及建议画法。按栏目可直达 [AI](figures.md#ai)、[云计算](figures.md#cloud)、[数据库](figures.md#db)、[杂谈](figures.md#misc)、[PostgreSQL](figures.md#pg)、[Pigsty](figures.md#pigsty)、[旅行](figures.md#trip)。

| 标记 | 中文正文 | 英文正文 | 如何处理 |
| --- | ---: | ---: | --- |
| 可重做 | 145 处 | 86 处 | 已找到数据文件、正文表格、当期配置，或可逐项转录的数值。 |
| 先核数据 | 187 处 | 97 处 | 找到旧快照、核对统计口径或补齐原始序列后再画。 |
| 保留截图 | 48 处 | 41 处 | 图像记录了故障现场、平台账期，或仍有来源疑点。 |

前两类覆盖 **98 篇**。统计单位是正文中的一次嵌图，中英文、同图跨文、同文重复引用分别计数。一张面板截图有时包含数幅小图。筛查范围为七个博客栏目的 641 篇中文文章及已有的 475 篇英文稿，共 6,518 处 Markdown 图片或 HTML `img` 引用，含少量以图片语法嵌入的视频。候选包括截图、导出的 PNG/SVG 和演讲幻灯片中的数值图。

## 已采用的交互图表

| 文章与位置 | 数据在哪里 | 实际图表 |
| --- | --- | --- |
| <a id="nls"></a>[PostgreSQL 中文版来了](../../content/pg/pg-nls/index.md#L34) · 2 图 | 2026-09-15 的 17 种语言和 28 个简体中文目录，英文 SVG 与中文 PNG 也来自同一份快照。[生成脚本](../../scripts/generate-pg-nls-charts.py#L18) | 两张排序横条。保留目录条数、80% 打包线、9/28 过线、简中整体 66% 和服务端 61%。 |
| <a id="bench"></a>[PostgreSQL 到底有多强？](../../content/pg/pg-performence/index.md#L51) · 9 图 | 2022 年测试记录 `Vonng/pgtpc@9528c00`。[pgbench 汇总和测点](https://github.com/Vonng/pgtpc/blob/9528c00/pgbench/README.md) · [sysbench 记录](https://github.com/Vonng/pgtpc/blob/9528c00/sysbench/ref-mysql.md) | pgbench 四图、sysbench 四图、TPC-H 一图。总 QPS 和每核 QPS 分别对应各自的工作负载和核数。 |

pgbench 用发表原图的汇总表还原。普通 c5d.metal 的 8 并发只读，汇总表列 91,535，单机记录列 177,088。Extreme 的 1,998,580 在汇总表归到 512 并发，在单机记录归到 555 并发（512 并发为 1,975,253）。sysbench 原图的 MySQL 混合读写 780,000 与笔记的 900,000 也有出入，正文在图旁列出。两张外部引用图和 Grafana 压测现场仍保留截图。[普通机明细](https://github.com/Vonng/pgtpc/blob/9528c00/pgbench/aws.c5d.metal.md) · [Extreme 明细](https://github.com/Vonng/pgtpc/blob/9528c00/pgbench/aws.c5d.metal.extreme.md)

## 恢复原图

- <a id="ecs"></a>阿里云 ECS 价格的八张截图保留原配色、三维视角及 Grafana 链接。中文前两张分别对应纯算力和每核加 64 GiB PL3。[纯算力](../../content/cloud/ecs/index.md#L51) · [含盘价格](../../content/cloud/ecs/index.md#L90)
- <a id="linux"></a>Omarchy 附录保留原报告的六张完整图版。[桌面操作系统调查](../../content/db/omarchy-desktop/index.md#L125)
- 性能篇末的 Stack Overflow 六年调查恢复为原排名、趋势及表格拼图。[数据库调查原图](../../content/pg/pg-performence/index.md#L339)

## 下一批候选

| 文章与位置 | 数据在哪里 | 适合怎样重做 |
| --- | --- | --- |
| <a id="pigsty-survey"></a>[PG 与 Pigsty 用户需求问卷](../../content/pigsty/user-survey-2022/index.md#L17) · 问卷结果 | 选项人数、比例或加权分数直接印在截图上，有些题同时贴了结果表和图。全体 77 人，听说过 Pigsty 的 70 人，用过的 40 人。[样本说明](../../content/pigsty/user-survey-2022/index.md#L65) | 每题保留一图。数据库多选题用横条，需求排序显示加权分。NPS 用实际用户的 33 名推荐者、6 名中立者、1 名贬损者，得分 80。[NPS 原图](../../content/pigsty/user-survey-2022/index.md#L83) |
| <a id="extensions"></a>[人人可用的 PG 扩展](../../content/pg/extensions-for-everyone/index.md#L109) · 第 6、16 页 | 原演示已内嵌项目星数和每个扩展的当月目录访问量。[星标 JSON](../../static/work/extensions-for-everyone/06-github-stars.html#L27) · [访问量数组](../../static/work/extensions-for-everyone/16-catalog-page-views.html#L128) | 两组排名各用一张可查值的横条，读者能查看长尾扩展。图注仍可点入演示原页。 |

AI 栏目也有两项成本很低的改造。《无嘴模型》的延迟图下方就是硬件 × 模型规模表，可直接做热力图，把估算值与“装不下”标清。《AI 深透率》的五层人数相差四十万倍，适合用对数轴点图，七个历史快照则可按层查看，并标明它们是作者估计。[延迟图和数据表](../../content/ai/jev-shutup-model/index.md#L179) · [五层人数](../../content/ai/funnel/index.md#L39) · [七个快照](../../content/ai/funnel/index.md#L125)

## 一份数据可以重做多篇

<a id="survey"></a>

**Stack Overflow 开发者调查。** 站内全景报告内嵌 2,413 条观测，带年份、数据库、指标、群体和数据口径。适合一起处理 2022、2023、2024、2025 年系列文章，每篇截在原年份。总体与职业开发者分开，沿用当年对 Used、Loved/Admired、Wanted/Desired 的定义，缺测留空。2025 年文章里同一张喜爱度／需求图出现两次，可以共用一份配置。想做“已用 → 想用”流向图，则需要同一受访者的联合回答。薪酬图另用 2023 年原始回答和文章的分位数 SQL。[站内数据](../../static/work/so2026/index.html#L365) · [2022](../../content/db/so2022-db/index.md#L31) · [2023](../../content/pg/pg-is-no1/index.md#L42) · [2024](../../content/pg/pg-is-no1-again/index.md#L19) · [2025](../../content/pg/so2025-pg/index.md#L22) · [薪酬 SQL](../../content/pg/pg-dev-salary/index.md#L57)

<a id="engine"></a>

**DB-Engines 月度热度。** 本机 `~/pgsty/dbrank/data/db_engine.csv` 有 2012-11 至 2026-10 的 `time,db,score`。按文章截止月取分数，可重画原值、距基期的分差和年度变化。这个指标衡量热度。《国产数据库到底能不能打？》还用了 Stack Overflow、墨天轮两份不同来源，另有一张用微信外链嵌入的比较图。绘制“国产合计”时需要确定原文的 46 款名单与别名。[月分数比较](../../content/pg/pg-vs-mysql-2026/index.md#L97) · [年度变化](../../content/pg/pg-dbeng-2024/index.md#L51) · [国产合计与外链图](../../content/db/db-china/index.md#L66)

<a id="rto"></a>

**Pigsty 故障恢复时间。** 《PostgreSQL 高可用到底怎么做？》有总图、主动故障与被动故障两张分解图，v4.0 发布文又引用了总图。Pigsty 文档三处都有现成的 ECharts，可复用配置和阶段划分。旧博客列出 `fast/normal/slow/safe`，Patroni 默认参数下的主动故障最坏值写作 **324 秒**。现文档列出 `fast/norm/safe/wide`，默认参数表是 **326 秒**。先对齐旧参数和秒数，再把数值面板从流程、公式里拆出来。[旧博客](../../content/pg/pg-ha-sota/index.md#L165) · [v4.0 同图](../../content/pigsty/v4.0/index.md#L224) · [现文档总图](https://pigsty.cc/docs/concept/ha/rto/) · [主动故障](https://pigsty.cc/docs/concept/ha/failure/active/) · [被动故障](https://pigsty.cc/docs/concept/ha/failure/passive/)

## 两类容易画错的截图

- **图注和图意对不上。** 《PostgreSQL vs MySQL 2026》的 `survey.webp` 画的是两种数据库的四项调查指标，图注却写成“迁移流向”。紧接着的 `jetbrains.webp` 标作 JetBrains，但图内列出 Used、Loved、Wanted，数值也与 Stack Overflow 的图吻合。JetBrains 官方报告展示的是历年使用率与 2025 年使用率，重做第二张时应回到这两张原表。另一篇 2025 调查才有真正的使用意向流向图。[四项指标](../../content/pg/pg-vs-mysql-2026/index.md#L21) · [待核来源](../../content/pg/pg-vs-mysql-2026/index.md#L27) · [JetBrains 官方报告](https://devecosystem-2025.jetbrains.com/tools-and-trends) · [意向流向原图](../../content/pg/so2025-pg/index.md#L106)
- **曲线上只有几个可读数字。** 故障 CPU 尖峰、站点流量和徒步海拔都有这种情况。保留现场图，取得同一时间窗的指标或带高度的轨迹后再重画。嘎玛沟一文已有 14 个标高节点，足够画营地与垭口的高度对比，按里程还原沿途起伏另需轨迹。[故障现场](../../content/pg/download-failure/index.md#L29) · [访问量曲线](../../content/ai/agent-traffic-100x/index.md#L17) · [嘎玛沟剖面与路线](../../content/trip/2018-gamagou/index.md#L12)

## OINK 现成范例

生产站锁定 OINK v1.8.0，正文用 `echarts` 围栏写 YAML 或 JSON 即可。本轮改造前，博客的三篇中文稿已有五个图块。时序图最适合照着《大重置时代结束了》做，它把快照日期、来源、序列、数据范围和替换前的图片记在同一份清单里。中英文可共用同一组数值，仅更换图内标签。[版本锁定](../../go.mod#L5) · [OINK 组件文档](https://oink.pgsty.com/zh/docs/components/echarts/) · [双语时序图示例](../../content/ai/end-of-reset-era/index.md#L135) · [快照清单](../../content/ai/end-of-reset-era/chart-sources.json) · [定性散点图](../../content/ai/attention-bottoleneck/index.md#L149) · [概率图](../../content/ai/ai-bubble/index.md#L769)
