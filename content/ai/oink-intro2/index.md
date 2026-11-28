---
title: "为什么一个文档框架，成了我的交付底座"
date: 2026-11-28
authors: [vonng]
summary: >
  Oink 解决了我自己看文档，写文档，发布文档/博客/书籍的痛点，也成了我爆兵量产开源项目的底座。它是一个文档框架，但我把它当作产品来做。
tags: [Oink, 文档, Agent, 开源]
---

前阵子去清华软件论坛做了一场分享，聊[《人月神话之后：一个人的数据库公司能走多远？》](/ai/thu-opc-talk/)。
被人问得最多的，是手底下几十个 Coding Agent 同时写代码、译书、修 Bug，一个人到底怎么管得过来。
我分享了几条实践心得，排在最前面的经验就是 **[文档驱动](/ai/sdd/)** 。

理念是理念，真正每天帮我把这套流程托起来的，其实是我三个月前写出来的 Hugo 文档框架 —— **[OINK](https://oink.pgsty.com/zh/)**。

![oink18.webp](oink18.webp)

## 为什么把文档框架当主力产品来做

当初做 [OINK](/db/oink-release/) 的想法很简单：我维护着十几个文档/博客/书籍站点，
但是又受够了 Docsy 又旧又重，绑着一大堆依赖，也不想为了写几篇文档被 MDX 和 Next.js 锁死。

但我发现，它还解决了 AI 编程时代的两个硬需求。


### 省注意力：用文档来验收，而不是读代码

AI 工程里最稀缺的不是算力，而是人的注意力带宽。*Attention is all you need.*

一个人同时管几十个 Agent，最累也最蠢的做法，就是追在后面一行行看 diff，或者在项目根目录里翻它们随手留下的 `PLAN.md`、`NOTES.md`、`REVIEW_FINAL_v3.md`。
人的眼睛一天看不了多少散装文本，精力很快就会被琐碎细节耗干。

我的办法是：**把文档站变成自己和 Agent 之间的沟通界面。** 架构方案、决策记录（ADR）、安全审计、验收台账不再乱丢成一堆草稿，而是直接按目录树写进伴生文档站 —— 
左边有目录，右边有反链，中间有表有图。浏览器打开扫一眼，思路不对直接打回重写。我不会去逐行看代码，而是通过文档站阅读设计与报告。

接盘 MinIO 做 [Silo](/db/long-live-silo/)、重写 Vagrant 做 [Barn](/db/barn-intro/)、收编几个 PG 扩展、译完三十多本数据库专著，
每个项目从第一天起就配一个干净的 Oink 伴生站，整套节奏才算真正跑顺，真正开始爆兵之旅。

![openbao.webp](openbao.webp)


### 信任硬通货：文档写给人看，更写给 Agent 看

文档是软件的重要组成部分，软件终归是要拿出去给别人用的。如果一个开源项目的手册写得一团糟，老冯基本不太信它的代码能有多好。

到了今天，这条规律依然成立，甚至更直接 —— **人可能懒得逐页翻文档了，但 Agent 会替人去读。** 

我现在看一个第三方开源项目靠不靠谱，第一步就是派 Agent 把它的文档站通读一遍：概念清不清楚，边界有没有交代明白，示例能不能跑通。
一套清爽、准确、打开飞快，还 Agent 友好能直接吐出 `.md` 原文和 `llms.txt` 索引的文档站，大概是开源作者攒信任最划算的办法了。



## 从 50 个自用站到全网破百

8 月刚发布时，我先把自己的 [18 个网站迁了过去](/ai/oink-intro/)；三个半月过去，自己手里跑在 OINK 上的站已经滚到了 **50 多个**，
从 Pigsty 全家桶、`pg.center`、三十多本多语言译著，到个人博客 `vonng.com` 都在上面。每次发新版，我就让 Agent 把这几十个生产站全升一遍，同时也相当于一组覆盖面很广的回归测试。

我从没在 Hacker News、Reddit 或 V2EX 这些站上宣传过，最多自己写了两三篇公众号。但外部用户自己长起来了。GitHub 攒了 176 颗星，悄悄挤进全球 Hugo 主题前 150；
最近两周的克隆数超过 **3,400 次**，独立克隆者也有 **1,400 多人**。

![report.webp](report.webp)

前两天让 Agent 顺着 GitHub、Google 和各大主题目录扫了一圈，[`oink.pgsty.com` 案例库](https://oink.pgsty.com/zh/case/) 里已经收了 **79 个真实上线的站点**，其中 **48 个是完全独立的第三方社区项目**；算上还没来得及收录的，全网已知的线上站点已经**突破 100 个**。

这些用户的覆盖面比我预想的宽得多：[**Apache HugeGraph**](https://hugegraph.apache.org/) 迁入三百来页中英双语文档，一路紧跟更新，刚升完 1.5.1 的双列视图，这周又在 PR 里测 1.6 的纯 CSS 和 BM25 搜索；
[**Red Hat AI Services (CAI)**](https://rh-aiservices-bu.github.io/cai/) 搭了十国语言门户，还基于 OINK 封装出一套企业共享模块 `Shell` 和多仓书架 `Library`；
也有不少博主从 Docusaurus 3、Blowfish、Docsy、Jekyll 迁过来——有人迁完爬了一万多条链接零断链，还有人在 AI 产品经理课程 CC4PM 里专门开了第 24.9 课讲《OINK 内容站》。

```gallery
![Apache HugeGraph](case-apache-hugegraph.webp) # Apache HugeGraph：ASF 顶级图数据库项目，300 页中英双语文档并持续跟进新版本
![Red Hat AI Services](case-redhat-cai.webp) # Red Hat AI Services (CAI)：红帽 AI 团队十国语言门户
![Red Hat CAI 手册库](case-cai-field-manual-library.webp) # Red Hat CAI Library：基于 OINK 封装的企业级多仓手册书架
![SSG Book 开源教材](case-ssg-book.webp) # SSG Book：海外大学讲师 Polla Fattah 用 OINK 出版的三本开源教材之一
![Cortrix AI 文档](case-cortrix.webp) # Cortrix：AI Agent 语义记忆系统文档，专程提 PR 恢复页脚 OINK 署名
![GPUWorks 文档](case-gpuworks.webp) # GPUWorks：GPU 算力平台文档，首个 Read the Docs 多版本部署案例
![OPIC 算力平台](case-opic.webp) # OPIC 开放智能算力平台：从 Docusaurus 3 完整迁移至单二进制 Hugo + OINK
![大规模并行处理器编程第5版](case-pmpp5-zh.webp) # 《大规模并行处理器编程》第 5 版：用 Duo View 对齐 27 章、230 个中英锚点
![张暮川个人博客](case-zhangmuchuan.webp) # 张暮川博客：基于 OINK Token 定制的「纸·墨·朱」东方视觉风格
```

更让我意外的是，这套设计思路已经开始往别的生态里溢出了：

- Python **MkDocs NG** 的官方主题 **[Sumi](https://sumi.mkdocs-ng.org/zh/)** 在发布文里直接致谢，说它的「原生 Markdown 组件、字体搜索图表全本地交付、零 CDN」正是借鉴了 OINK；
- JS **Astro 7** 生态冒出了复刻 OINK 风格与本地检索的多语言博客模板 **[uniblog](https://github.com/AzoteGwei/uniblog)**；
- **Obsidian** 社区主题市场上架了 **[OINK Terminal](https://community.obsidian.md/themes/oink-terminal)**，已经有一百多次下载；
- Hugo 社区也长出了只覆写十个模板、就能继承上游升级链的博客子主题 `ft-oink-blog-theme`。



## 小版本三连击，补齐几块短板

这周有点空，连发三个小版本 **1.6.0、1.7.0、1.8.0** 三个版本，把早期留下的几块硬短板补上。

### 1.6 清理底座，甩掉 Sass，中文搜索终于顺手了

Hugo 0.170 正式移除了 LibSass 和 Extended 版，需要一个外部 CSS 编译器。这让我浑身难受，一个文档框架还敢让我装个 Dart sass 才能编？
所以 1.6 索性把 Sass 彻底砍掉，整套样式拆成纯 CSS 分层，编译出来的成品和最后一次 Sass 编译逐字节一致。
没有 SASS 依赖，干净清爽，Bootstrap JS 和 Lunr 也一并清理干净，每页加载的核心脚本 `core.js` 从 **92 KB 瘦身到不足 9 KB**。

性能上也有显著优化，几处白费流量的地方优化掉了。像 ECharts、Mermaid、Markmap、Asciinema 和 Giscus 评论，以前进页面就跟着拉，现在改成**滚到附近才按需加载**，不再拖慢首屏。
KaTeX 只保留 `woff2` 字体，带公式的站点静态资源直接从 1.1 MB 降到 0.3 MB；没在当前路径里的侧栏分支每次构建只渲染一次，一个 449 页的文档站构建时间从 4.3 秒降到了 1.7 秒。
顶栏窄屏自动缩成图标再收进溢出菜单，32 份原生界面语言包也顺手通校了一遍。

搜索这块也彻底换血了。以前靠 Lunr 搜英文、中文用子串硬凑，大站第一次点开搜索，浏览器还得卡一下建倒排索引。
1.6 换成 **扫描式 BM25 本地搜索引擎**：不用打包中文词典，靠重叠二元组就能做**不加空格的中文精准检索**，

搜「数据库连接池超时」直接出结果；英文按整词边界匹配，搜 `port` 不会再把 `support` 翻出来；像 `top_k`、`->>` 这类代码标识符也能字面命中。
现在还补上了参数级锚点，搜一个配置项直接跳到那一行定义，而不是只落到上一级标题。站点太大、索引超过 **2 MiB** 时，会自动把正文拆出去按需加载，不卡首屏。



### 1.7 ：新的组件，快捷键重做

1.7 一口气补齐了六个高频组件：**地图（Map）、社交帖子（Social）、更新条目（Update）、时间轴（Timeline）、视频（Video）和音频（Audio）**。设计这些组件时我只死守一条原则：**能不破坏原生 Markdown 的可读性，就绝不造私有语法。** 哪怕哪天离开 OINK，在 GitHub 或者 Obsidian 里打开源文件，也得清清爽爽、一眼能看懂。

先看**地图（`map` 围栏）**。只要在 Markdown 里写一小段 YAML，列出地名、经纬度、图注、照片和正文锚点，加上 `route=true` 就能自动连成路线。主题不硬编码任何地图瓦片服务：没配瓦片源时零 JS、零外链，退化成带 OpenStreetMap 链接的编号地点列表；配好瓦片源后，才按需懒加载内置的 Leaflet 1.9.4，还支持暗色瓦片和点击同意后再加载。

这种声明式纯文本特别适合扔给 Agent 去批量填数据。我的博客 [`trip/` 专栏](/trip/)里攒了十来年的二十多篇游记、几百张照片，我直接让 Agent 去扫照片 EXIF、比对本机 Apple Photos 里的拍摄元数据，再拿公开徒步轨迹校准坐标，一个小时并行跑完，给 **23 篇老游记**全配上了交互照片地形图。
看看《[珠峰东坡：嘎玛沟徒步](/trip/2018-gamagou/)》的效果：

![Agent 提取照片元数据自动生成的嘎玛沟交互照片地图，点开编号标记即可预览实拍照片并跳转正文](map-gamagou.webp)

再说 **社交帖子（`> [!SOCIAL]`）** 。写技术评论免不了引用 X、微博、知乎上的帖子：用官方嵌入脚本，一断网就变空白还塞满追踪器；贴截图又糊、暗色模式下白晃晃刺眼，做双语博客时图片里的字既搜不到也没法翻译。于是我就做了个 Social 组件。

没有发明新语法，就是用的 Markdown 原生的 **`> [!SOCIAL]` 提示块**，加一行块属性，嵌套引用就是多写一层 `> > [!SOCIAL]`。卡片零 JS、不发外部平台请求，还能自动适配 12 套主题。改完我让 Codex 扫了我的博客 4,600 多张图，把 209 张（32.8 MB）社交截图，转成了 **149 篇文章里的 492 张离线卡片**。

剩下几个组件也都是这个路数。**Update** 在普通标题末尾挂个 `{.update date="2026-11-28" tags="新增, 变更"}`，立刻长出日期和标签条，目录、锚点、搜索和 `J`/`K` 跳转照常继承；**Timeline** 用原生定义列表加 `{.timeline}`，纯 CSS 就能画出时间轴；

**Video / Audio** 一行 `![标题](demo.mp4)` 搞定，YouTube 和 Bilibili 链接默认只渲染零请求卡片，需要内嵌再按平台开启点击加载，关掉 JS 时也会安静退回浏览器原生控件。

```gallery
![SOCIAL 提示块源码与渲染效果](comp-social.webp) # 原生 > [!SOCIAL] 提示块：纯 Markdown 可读，渲染后自动适配 12 款主题并支持嵌套引用
![vonng.com 博客实战效果](vonng-social.webp) # vonng.com 实战：492 张离线社交卡片替代了过去笨重的白底截图
![Update 更新日志组件](comp-update.webp) # Update 更新条目：普通标题末尾加 {.update}，秒变带日期标签的 Changelog 且保留目录锚点
![音视频统一单进度条](comp-media.webp) # 1.8 统一音视频控件栏：一行 Markdown 渲染，三色单轨进度条适配六套主题配色
```

值得一提的是快捷键。 1.7 版本里我把先零散攒出来的快捷键推倒重做了一遍，排成一张工整的 **3 × 10（29 个单键）热键表**。按单引号 `'`，或者点底栏的 `?` 就能弹出热键指南：

![按单引号 ' 呼出的 3×10 热键说明弹窗：导航、操作、样式三栏并排，左下角可一键关闭单键快捷键](shortcuts-sheet.webp)

常用操作全在一只手够得着的键位上：`W`/`S`/`A`/`D` 逛侧栏，`Q`/`E` 翻页，`K`/`J` 上下跳锚点，`O` 一键展开或折叠所有，`-`/`=` 按 100 px 步长调整正文宽度，`B` 打开双语对照模式，`Z` 进入禅模式（隐藏周围组件），`M` 看纯 Markdown 源码，`[`/`]` 直接把当前页甩给 ChatGPT 或 Claude 问问题总结。

这套快捷键底下还有一些细节，考虑到不是所有人都用美式键盘，德语 QWERTZ 之类布局敲 `/`、`\` 很别扭，中文读者还常开着全角输入法，所以我给 `/`、`\` 配了字母等价键 `F`、`C`，把常见中文全角标点一并映射了进来，如果不习惯单键热键，点弹窗左下角的「启用快捷键」就能一键关掉。

另外还加了个按 **`H` 呼出站内浏览历史** 的功能。它按站点路径隔离存在浏览器本地的 `localStorage` 里，倒序记着最近访问的 100 页，而且刻意把当前页排掉了——也就是说，**敲一下 `H` 再按 `Enter`，就能直接跳回上一页**。

![按 H 呼出的本地浏览历史浮层：倒序列出站内最近访问的 100 页，支持即时过滤与单条删除](history-overlay.webp)

最后在 1.7.0 里，还治好了一个写公众号的老毛病：**排版富文本复制**。以前从网页复制正文往微信公众号后台贴，浏览器总爱顺手带过去一坨灰底框、暗色黑背景、标题 `#` 锚点、行号和复制按钮，还得一点点手删。
现在复制正文时会直接按当前预设的打印调色板生成干净内联 HTML，连汉字源码换行多出来的空格都帮你抹平，代码高亮和有序列表起始序号照样保留，贴过去复制到微信公众号和知乎就能直接发。




### 1.8： 6 套风格，12 款主题

OINK 原来只有 4 套风格（Paper、Slate、Ink、Terminal）。 **1.8.0** 把整套视觉重新理了一遍：新增了两种风格： Github 与 News。

现在外观菜单整整齐齐排成两排三列，一共 **6 种风格 × 明暗双色 = 12 款主题**。平时看文档按 `T` 换风格、按 `Y` 切明暗：

![OINK 1.8 外观菜单：上排 Paper / Slate / GitHub，下排 Ink / News / Terminal，按 T 切风格、Y 切明暗](appearance-menu.webp)

上排的 **Paper、Slate、GitHub** 保持克制，兜住日常技术文档和博客，下排三套则各有特色，有鲜明的气质。**Ink** 走手写宣纸卷的路子，**News** 是干脆利落的铅印报栏，**Terminal** 则是 Hacker 习惯的终端风格，深色模式还特意做成了黑客帝国风格的黑绿色调。

这 12 套主题的暗色模式与亮色模式在字体和版式是一样的，但颜色上绝不是机械反相，每套都有自己的配色风格

```gallery {.gallery-2col}
![Paper 浅色](theme-paper-light.webp) # Paper · 浅色：回归经典的暖白纸面与蓝链，IBM Plex Sans 配系统黑体
![Paper 深色](theme-paper-dark.webp) # Paper · 深色：暖炭灰夜纸配柔蓝链接，延续相同的字体与版式
![Slate 浅色](theme-slate-light.webp) # Slate · 浅色：冷灰蓝技术极客风，清晰克制的工程手册质感
![Slate 深色](theme-slate-dark.webp) # Slate · 深色：深蓝灰面板配高亮青蓝强调，适合长时间翻查手册
![GitHub 浅色](theme-github-light.webp) # GitHub · 浅色：基于 github-markdown-css 调校，还原 README 阅读感
![GitHub 深色](theme-github-dark.webp) # GitHub · 深色：忠实对应 GitHub Dark 默认配色与斑马纹表格
![Ink 写本浅色](theme-ink-light.webp) # Ink 写本 · 浅色：暖宣纸面、Palatino 西文、楷体标题配仿宋与朱砂着重号
![Ink 写本深色](theme-ink-dark.webp) # Ink 写本 · 深色：紫青绀纸金银写经，深靛紫底配泥银正文与泥金标题
![News 印本浅色](theme-news-light.webp) # News 印本 · 浅色：铅印报栏风，灰色新闻纸、全站零圆角与粗重双线
![News 印本深色](theme-news-dark.webp) # News 印本 · 深色：暗房意象，纯黑底色配银盐文字与一抹安全灯橙
![Terminal 浅色](theme-terminal-light.webp) # Terminal · 浅色：浅灰绿纸面配纯等宽正文，干脆利落的纯文本终端感
![Terminal 深色](theme-terminal-dark.webp) # Terminal · 深色：克制的黑客帝国荧光屏，微光荧光绿标题与淡扫描线
```

有意思的是，这 12 款主题全编进同一份纯 CSS 里，**既不打包中文字体，也不发任何外部字体请求**。
中文楷体和仿宋是通过限定 CJK 字符集的 `local()` 别名直接借用系统自带字体 —— 汉字强调终于不用被浏览器强行拉成难看的伪斜体，西文又依然保持真正的斜体。



## 下一步：静态/动态/单二进制/原生App

做到现在，Oink 本身的功能已经很完善了，下一步的重点是 **把 OINK 的多版本服务和原生阅读器做起来**。

纯静态的 Hugo 撑几千页其实毫无压力，像八语言的 `doc.pg.center` 近五千个文件，几秒钟就能编完。
但如果要做多版本的巨型文档，比如 550 个版本的 PostgreSQL 文档，十几个GB 的文本，纯静态渲染就扛不住了。

所以后面，我准备做一个动态 Serve 版本，可以从 Git/SQLite/PG 里面按需动态渲染。
有个数据库做底座，可以提供更好的跨版本全文检索，内置登陆，评论，流浪统计，访问控制等功能。

我甚至还做了一个 MacOS App，叫 [Crib](https://crib.pgsty.com) （还没正式发布），
可以把一个 Oink 站点和索引打包成 `.oink` 文件，用浏览器或者 Crib App 直接打开，原生阅读，离线全文检索。

![crib.webp](crib.webp)



## 五、你其实不需要学会 OINK

有读者可能会觉得：六套风格、29 个快捷键、二十多个组件，学起来岂不是很费劲？其实正相反，OINK 功能越攒越多，上手门槛反而越来越低了。 这年头，这些细节哪里还需要自己操心？
想要建一个站点，直接用下面这个提示词，把下面的 `<尖括号>` 里的信息换成自己的，发给你的 Coding Agent 就行了：

```text
请基于 Hugo 和 OINK 主题建站，遵循 OINK 建站技能：https://oink.pgsty.com/skill.zh.md
参考 OINK 文档（https://oink.pgsty.com/zh/docs/）及其中的各种样例，充分利用 OINK 的特性。
站点信息：【名称、目录、内容与受众、主题、栏目、形式、风格偏好、域名、托管平台……】
```

剩下的活全交由 Agent 去跑：它会自己读最新的 [`skill.zh.md`](https://oink.pgsty.com/skill.zh.md)，从案例库真实站点里挑最像的照着搭，把目录、样式、搜索和部署流水线配齐，最后拉起本地预览让你验收。
人真正需要管的只有两件事：**把有价值的内容写进 Markdown，对着成品验收拍板。**

Oink 给了软件工程一个文档底座，使用它没什么学习成本。使用原生 Markdown，也不会被锁死在某个框架里。 
前端框架两三年就会换一茬，但你沉淀下来的文档、书稿和工程记录，值得活得比任何框架都久。

如果你正好要给自己的项目、博客或者知识库安一个干净省心的家，不妨把上面那段提示词扔给 Agent 试试看。

**把 Markdown 喂进去。剩下的，交给这头猪。**


---

- OINK 官网与 79 个真实案例：<https://oink.pgsty.com/zh/>
- OINK GitHub 仓库：<https://github.com/pgsty/oink>
- 一句提示词建站技能：<https://oink.pgsty.com/skill.zh.md>

## 延伸阅读

- [人月神话之后：一个人的数据库公司能走多远？](/ai/thu-opc-talk/)
- [文档驱动：AI 软件工程的第一秘籍](/ai/sdd/)
- [OINK：文档框架这件事，折腾了六年，终于靠 Codex 毕业了](/db/oink-release/)
- [Oink：用 Markdown 快速创建美观的现代网站](/ai/oink-intro/)
- [珠峰东坡：嘎玛沟徒步（交互照片地图实战）](/trip/2018-gamagou/)
- [再见 Vagrant，你好 Barn](/db/barn-intro/)
