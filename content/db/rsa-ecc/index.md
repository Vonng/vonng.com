---
title: "密码学大厦要塌了吗？聊聊 NSA 紧急预警、后量子密码与基础设施升级"
date: 2026-12-03
authors: [vonng]
summary: >
  NSA 罕见催促立即加速后量子密码迁移，八大科技巨头集体站台，Cloudflare CEO 一句“比破解 RSA-2048 更糟”直接把币圈砸崩。剥开恐慌，从数据库与基础设施工程视角聊聊到底出了什么事、为什么当务之急是建连握手，以及软硬件该升到什么基线。
tags: [PostgreSQL, Pigsty, AI, 安全]
---

密码学大厦要塌了吗？

这两天整个科技圈和安全圈的气氛确实有点微妙。先是 12 月 2 日，美国国家安全局（NSA）发了一份措辞相当罕见的新闻稿，同时配发技术通告《[Immediate Actions to Push Toward Post-Quantum](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)》（PP-26-4956），要求国家安全系统（NSS）的所有者、运营方和供应商“立即加速”向后量子密码学（PQC）迁移。

同一天，白宫国家网络总监办公室（ONCD）、NSA 和 CISA 罕见地发了一份[三方联合声明](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)，披露美国公司的“前沿 SI 模型”（官方原文用的就是 SI，超级智能）已经解出了一些此前悬而未决的复杂数学难题，并向政府通报了“影响部分现役密码系统安全”的发现：

> [!QUOTE] ONCD、NSA 与 CISA 三方联合声明核心摘录（2026-12-02）
>
> 美国公司开发的最新一代超级智能（SI）前沿模型，已经展现出解决数学领域一些最复杂、此前未曾解决的问题的能力。这些能力对保障通信系统与其他数字基础设施安全的密码系统具有切实影响。
>
> 近期，美国前沿超级智能公司向政府披露了一些影响当前部分密码技术安全性的发现。经与相关科技公司协商，我们目前的评估是：**近期超级智能技术的进展并不对这些密码技术构成直接且广泛的威胁**；但随着相关能力迅速涌现，政企各界必须携手加速数字基础设施现代化与后量子密码过渡。

紧接着，Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI 和 Oracle 八大科技巨头排着队发了一份[全文只有两句话的联合声明](https://openai.com/index/joint-statement-post-quantum-cryptography/)——核心意思就是别犹豫了，赶紧往 NIST 的后量子密码标准上迁：

> 我们强烈支持美国政府发布的指导意见，敦促各组织机构采用美国国家标准与技术研究院（NIST）后量子密码学（PQC）标准中的算法，并尽快加快迁移进程。我们正努力支持各组织机构和政府在整个互联网上实施这一变革。

说实话，三天前（11 月 30 日）Anthropic 刚放出[四篇格密码论文](https://github.com/anthropics/formal-math/tree/main/lattices)、声称核心结果是用未发布的 Claude 模型做出来的时候，很多人还觉得这又是 AI 大厂熟悉的公关噱头。毕竟狼来了的故事听多了，谁也没太当回事。但随着八大巨头集体署名站台，尤其是 12 月 3 日 Cloudflare CEO Matthew Prince 在 X 上连发的几条推文与回复，事情的性质彻底变了。

> [!SOCIAL] Matthew Prince `@eastdakota`
>
> 不要忽视这件事，也不要低估它。是的，我们确实收到了有关某件事的简报。是的，这事非同小可。不，我们目前还不能透露全部细节。但将加密系统迁移到后量子（或许更恰当地应称为后 AI）标准，已是当务之急。
>
> > [!SOCIAL] Cloudflare `@Cloudflare`
> >
> > Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI、Oracle 与 SpaceX 关于向后量子密码学过渡的联合声明：我们强烈支持美国政府发布的指导意见，敦促各组织采用 NIST 后量子密码学（PQC）标准中的算法，并尽快加快迁移……
> {date="2026-12-03"}
{avatar="avatar-eastdakota.webp" date="2026-12-03 11:25" url="https://x.com/eastdakota/status/2128329678633287903" platform="x"}

有网友直接问他：“所以你们是真的破解了保护互联网的 RSA-2048 吗？”Matthew Prince 回了一句让人后背发凉的话：**“还有比那更糟的事情（There are things worse than that）。”**（这条回复后来[被他删了](https://officechai.com/ai/there-are-things-worse-than-cracking-rsa-2048-dont-underestimate-us-government-guidance-to-move-to-post-quantum-cryptography-cloudflare-ceo-matthew-prince/)。）紧接着又有运维老哥追问到底哪些系统受影响，他直接摊牌：**“假定所有使用 RSA 或椭圆曲线密码学（ECC）的东西都在受影响范围内。”** 他还特意澄清，Cloudflare 收到的简报和 Anthropic 那几篇格密码论文是两回事。

> [!SOCIAL] Matthew Prince `@eastdakota`
>
> 还有比那更糟的事情。
>
> > [!SOCIAL] Leo Mata `@ragelink`
> >
> > 所以你们是真的破解了 RSA-2048 吗？
> {avatar="avatar-ragelink.webp" date="2026-12-03"}
{avatar="avatar-eastdakota.webp" date="2026-12-03" platform="x"}

> [!SOCIAL] Matthew Prince `@eastdakota`
>
> 假定所有使用 RSA 或椭圆曲线密码学的东西都在受影响范围内。
>
> > [!SOCIAL] `@dwjorgeb`
> >
> > 我们这些凡人什么时候才能听到简报、搞清楚到底发生了什么？我们手里也有系统要维护，要是能告知哪些受影响、哪些不受影响就太感激了。
> {avatar="avatar-dwjorgeb.webp" date="2026-12-03"}
{avatar="avatar-eastdakota.webp" date="2026-12-03 11:41" platform="x"}

正如安全圈大 V `tombkeeper` 观察到的那样，NSA 发公告那会儿币圈其实还没反应过来，结果 Matthew Prince 这几条推文一出，整个加密货币圈直接慌了神。比特币先是跌破 57,000 美元，到 12 月 3 日白天继续下探，[一度跌破 53,000 美元](https://www.coindesk.com/markets/2026/12/03/live-updates-bitcoin-nosedives-below-usd53-000-as-quantum-fears-grip-crypto)，24 小时跌幅超过 10%，创两年新低；以太坊、XRP 等主流币种也跌去一成左右，全网杠杆爆仓超过 14 亿美元。

> [!SOCIAL] tombkeeper
>
> 粉丝群里有人问，为什么 NSA 公告发了之后，BTC、ETH 等加密货币隔了好一会儿才开始跌？
>
> 因为 BTC 等可能不是因为 NSA 的公告跌的，而是因为 Matthew Prince 关于此事的一条 X 消息。
>
> Matthew Prince 是 Cloudflare 的 CEO。
{avatar="avatar-tombkeeper.webp" date="2026-12-03" platform="weibo"}

甚至连负责比特币抗量子提案（BIP-360）的开发者 Hunter Beast 都公开发推承认自己刚[卖了一部分币](https://panews.io/articles/01a23a9f-0d26-7233-a765-43d497af59df)避险，理由是“我靠比特币支付日常开销，扛不住这种剧烈波动”。链上同期有四笔大额转账把约 7,315 枚 BTC（约 4.28 亿美元）转进了 Kraken 和 Coinbase Institutional；还有四个休眠了近 17 年的“中本聪时代”早期钱包被唤醒，各把 50 BTC 挪到了不直接暴露公钥的新地址。原因也不难理解——比特币和以太坊的账户体系底层就是 `secp256k1` 椭圆曲线签名，要是椭圆曲线真在数学层面出了大漏子，链上裸露过公钥的钱包就等于没锁门。

说起来挺有意思，老冯上大学的时候读的就是信息安全专业，正经修过密码学，当年推导大整数分解、离散对数和椭圆曲线群运算的印象至今还很深；现在做数据库开源项目和基础设施研发，更是天天跟 TLS 握手、公私钥签名、证书链和哈希算法打交道。借着今天这波大新闻，咱们不贩卖焦虑，也不搞玄学猜测，纯粹从工程与系统维护的视角，把这件事掰开揉碎捋一捋。

## 一、到底出了什么事？ {#what-happened}

密码学大厦塌了吗？应该说，塌掉一半的可能性出现了。传统银行应该不会有太大影响，但加密货币交易所可能要掂量一下了——果然是一代人有一代人的千年虫（2038 年还有一条）。

先把已经确定的事实和外界推测分开。目前确定的事实有三条：

1. **Anthropic 的论文和 RSA、ECC 无关。** 四篇论文研究的是格密码，也就是 `ML-KEM`、`ML-DSA` 这两个后量子标准的数学基础。主结果是一个针对“结构化格”的量子算法，但它的渐近优势只在远大于实际部署参数的规模上才体现，对现行 `ML-KEM` / `ML-DSA` 没有实际威胁；另外三篇反而增强了对非结构化格的信心。Anthropic 自己的表述是，这些结果降低了它对结构化格的“长期信心”。
2. **官方声明没有点名任何具体算法或公司。** 三方声明只说“影响部分现役密码”，同时明确给出定性评估：这些进展“**并不构成立即且广泛的威胁**”。
3. **Prince 让大家假定 RSA 和 ECC 都受影响**，并明确表示这与 Anthropic 刚发的那组格密码论文无关。

![调侃官方一面强烈建议尽快迁离 ECC 与 RSA、一面安抚大家不必担心的猴子斜眼表情包](pqc-safe-meme.webp)
{width="480" caption="“我们强烈建议你尽快换掉 ECC 和 RSA，但别担心，它们很安全”"}

至于技术圈的推测，主要来自 NSA 通告本身的字里行间。通告第一步要求盘点 CNSA 未批准的算法，点名列举了：DSA、P-384 和 P-521 以外的椭圆曲线、EdDSA、过时的 DH 组与配对密码；同时要求过渡期的传统根密钥至少使用 RSA-3072 或 P-384。Go 标准库密码学模块维护者 Filippo Valsorda 据此推断：256 位椭圆曲线（`P-256`、`Curve25519` / `X25519` / `Ed25519`）[很可能已被攻破，或者比想象中弱得多](https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers)；而且整件事没有任何量子硬件突破的迹象，因此更像是经典算法层面的数学捷径，`RSA-4096` 和 `P-384` 暂时还能顶一顶。

要强调的是，这只是从通告措辞推演出的合理猜测，官方并未证实。过去十几年，我们谈“后量子密码”，防的一直是远在 2030 年以后的容错量子计算机——因为量子计算机跑 Shor 算法可以击穿基于大整数分解的 RSA 和基于离散对数的椭圆曲线（ECC）。但如果上述推断成立，2026 年底出现的这个新变量，准确地说叫“**后 AI 密码分析**”：前沿模型在硬啃复杂数学猜想时，大概率在经典公钥密码上找到了降低安全边际的代数新路子。所以密码学大厦塌了吗？没有。但用得最广的那根支柱——256 位椭圆曲线——可能出了裂缝；新换上的格密码柱子，也在理论上被划了一道浅痕。

那受影响最大的是谁？传统银行和普通互联网服务的 TLS 会话密钥是临时的，证书和密钥可以由机构集中轮换、吊销，迁移虽烦琐但路径清晰。区块链不一样：公钥一旦上链就永久公开，换签名算法不仅要改共识规则，还得靠每个用户自己把资产迁到新地址。所以加密货币交易所与早期钱包持有人，比传统银行更得掂量一下。

为什么说工程师不必过度恐慌？除了三方声明“不构成立即且广泛威胁”的定性外，Matthew Prince 下午也补发了一条口风更稳的推文：

> [!SOCIAL] Matthew Prince `@eastdakota`
>
> 眼下最好的建议是遵循美国国家安全局（NSA）的指南，转向后量子密码算法。我们并没有陷入绝境，研究人员一直负责任地开展工作，而且在任何潜在技术公开之前，我们还有时间，但这已不再是演习。
{avatar="avatar-eastdakota.webp" date="2026-12-03 14:52" url="https://x.com/eastdakota/status/2128381823898337691" platform="x"}

更重要的是，哪怕做最极端的推演——就算 RSA 和椭圆曲线明天真的彻底失守，塌的也只是“传统公钥”这一半，另外两大支柱依然稳如泰山：

- **对称加密与哈希函数免疫**：无论是 `AES-256`、`ChaCha20`，还是 `SHA-256`、`SHA-384`、`SHA-512`、基于 HMAC 的消息认证以及 PostgreSQL 用的 `SCRAM-SHA-256` 口令认证，都不依赖大整数分解或椭圆曲线代数结构。即便面对量子计算机的 Grover 算法，安全强度最多折半，只要密钥用到 256 位就是铜墙铁壁。
- **新一代后量子密码（PQC）标准早已就绪**：很多人一听“后量子密码”以为要买量子通信硬件，其实完全不是一回事。NIST 在 2024 年 8 月就正式发布了首批三项标准：[FIPS 203 **ML-KEM**](https://csrc.nist.gov/pubs/fips/203/final)（密钥封装/交换）、[FIPS 204 **ML-DSA**](https://csrc.nist.gov/pubs/fips/204/final)（数字签名）和 [FIPS 205 **SLH-DSA**](https://csrc.nist.gov/pubs/fips/205/final)（纯基于哈希的签名）。它们就是跑在普通 x86/ARM 服务器、走现有 TCP/IP 协议栈的新数学算法，升级成本远比想象中低。考虑到这周格密码也在理论上挨了一刀，工程上最稳妥的做法是：密钥交换采用“传统 + 后量子”混合方案，签名场景再留一手只依赖哈希函数的 `SLH-DSA`。Anthropic 给出的结论也是，`ML-KEM` 和 `ML-DSA` 依然是目前最强的公钥算法之一，无需修改参数。

## 二、为什么当务之急是“建连握手”？ {#why-key-exchange}

今天已经有客户找老冯了，说看到新闻准备安排一波操作系统和数据库的升级计划，问我怎么看。我的态度很明确：**完全支持，趁这个契机把老系统升上来是非常正确的工程决策。**

但动手之前，作为开发者和架构师，得先搞清楚这次升级到底在防什么、要改哪里。NSA 的技术通告针对过渡期给出了 6 个按优先级排序的防御动作：

1. 盘点内外网 TLS、IPsec、SSH、PKI 及代码签名用到的密码算法，揪出 CNSA 未批准的部分（DSA、P-384/P-521 以外的椭圆曲线、EdDSA、过时的 DH 组与配对密码）；
2. 服务器全面升级 **TLS 1.3**，优先开启后量子或混合密钥交换（按 [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024) 配置）；
3. 建设支持后量子的自建 CA 与信任根，过渡期传统根密钥至少使用 RSA-3072 或 P-384；
4. 重新签发 X.509 证书，重新签名固件与软件包，清理旧信任链；
5. 打上厂商的后量子补丁，关掉非后量子的弱默认回退项；
6. 对实在升不动的老旧系统做网络分段隔离，部署流量检测盯住残留弱密码。

看懂这份清单的精髓了吗？**眼下真正十万火急要改的，是网络连接建立时的“密钥交换（Key Exchange）”，而网站的 HTTPS 证书和软件签名反而可以稍缓一步。**

道理很简单：公钥密码在日常系统里干两件事，一件叫**数字签名（防冒充）**，一件叫**密钥交换（协商会话密钥防窃听）**。签名算法就算日后被攻破，后果是攻击者从此能伪造签名冒充你，但他没法穿越回昨天去冒充你的网站。而且公网后量子证书体积肥硕，一条 `ML-DSA` 证书链加上证书透明度（CT）签名动辄十几 KB，Chrome 已经明确表示[暂不打算](https://security.googleblog.com/2026/02/cultivating-robust-and-efficient.html)把传统格式的后量子证书直接塞进根证书库，而是联合 Cloudflare、Let's Encrypt 押注 Merkle Tree Certificates（MTC），按计划要到 2027 年才逐步铺开。

但**密钥交换**完全不同——NSA 反复警告的头号现实威胁叫“**先收集、后解密**”（Harvest Now, Decrypt Later）。如果你的跨机房数据库主从复制、异地备份上传或者 Ansible 自动化运维通道还在跑老旧的经典密钥交换，对手今天就可以把密文流量全盘录下来存进冷库，等手里的新算法或算力一到位，直接回放解开明文。

挡住这一招的办法非常优雅，就是今年 8 月已经成为 IETF 正式标准（[RFC 10024](https://www.rfc-editor.org/rfc/rfc10024)）的**混合后量子密钥交换 `X25519MLKEM768`**：建连握手时把传统的 `X25519` 椭圆曲线和后量子的 `ML-KEM-768` 绑在一起推导会话密钥，攻击者必须把两个算法同时攻破才能还原密钥。这周的新闻恰好印证了混合方案的工程智慧：万一 256 位椭圆曲线真出了问题，还有 `ML-KEM` 顶着；万一哪天格密码出了实用级漏洞，还有 `X25519` 顶着。代价仅仅是每次握手客户端多发约 1.2 KB、服务端多回约 1.1 KB，对数据库连接池这类长连接场景几乎可以忽略不计。

当然也要拎清边界：混合密钥交换解决的是“流量被录下来日后解密”的问题，握手阶段的身份认证目前仍依赖传统证书签名，软件实现层面的漏洞也照样存在，它并非包治百病的万能药。另外补充一个合规细节：NSA 对国家安全系统的 CNSA 2.0 硬性要求是 `ML-KEM-1024`（混合方案对应 `SecP384r1MLKEM1024`），`X25519` 本身也在“P-384/P-521 以外曲线”的清退名单里。对一般商业与互联网企业而言，浏览器与 OpenSSL 默认采用的 `X25519MLKEM768` 已经足够稳妥；若需严格对齐 CNSA 2.0，可以把 `SecP384r1MLKEM1024` 一并加入组列表。

## 三、想用上后量子加密，软硬件得升到什么版本？ {#version-baseline}

不讲虚的概念，落到我们每天伺候的 Linux 服务器、PostgreSQL 数据库、Nginx 网关和业务代码上，想真正开启抗量子建连保护，版本门槛卡得非常死：

| 技术栈层级 | 抗量子推荐版本基线 | 老版本卡点与工程注意事项 |
| --- | --- | --- |
| **OpenSSL 基础库** | **OpenSSL 3.5 LTS 及以上** | 分水岭是 **3.5** 而不是 3.0！[OpenSSL 3.0](https://openssl-library.org/roadmap) 已于 2026 年 9 月 7 日停止上游维护，不会再原生支持 PQC |
| **Linux 发行版** | **Debian 13**、[**Ubuntu 26.04 LTS**](https://discourse.ubuntu.com/t/post-quantum-support-in-the-upcoming-26-04-lts/76840)、**EL 10.1+**、**EL 9.7+** | EL 10.1+ / D13 / U26 默认开启；[EL 9.7+](https://access.redhat.com/security/pqc/rhel) 需手动执行 `update-crypto-policies --set DEFAULT:PQ`；EL 8、Debian 12、Ubuntu 22.04/24.04 的系统 OpenSSL 不支持原生 PQC |
| **PostgreSQL** | **PostgreSQL 18 / PostgreSQL 19** | 需显式配置 `ssl_groups`；PG 17 及以下只有单曲线的 `ssl_ecdh_curve`，不打源码补丁无法启用混合握手 |
| **SSH 远程运维** | [**OpenSSH 10.0+**](https://www.openssh.com/pq.html)（或 EL 10.1+ 的 9.9 补丁版） | 10.0 起默认优先协商 `mlkem768x25519-sha256`（[RFC 10042](https://www.rfc-editor.org/rfc/rfc10042)）；EL 9.8 虽带了 OpenSSH 9.9，但 `PQ` 子策略[漏掉了该算法](https://issues.redhat.com/browse/RHEL-151499)，需用 `ssh -Q kex`、`sshd -T` 自查；后量子身份密钥需等 OpenSSH 10.6（`ssh-mldsa44-ed25519`）普及 |
| **编程语言与网关** | **Go 1.24+**（`ML-DSA` 需 [**1.27+**](https://go.dev/doc/go1.27)）、**Node 24**、链接 OpenSSL 3.5 的 **Nginx** | Go 自带独立 TLS 栈不挑旧系统；Node 官方二进制自带 OpenSSL 3.5，发行版打包的 Node 跟随系统 OpenSSL；Nginx 切记用 `nginx -V` 查实际链接库，并删掉写死的 `ssl_ecdh_curve` |

这里有几个极易踩坑的实战细节，单独拎出来敲黑板：

1. **操作系统这关躲不过去。** 很多人手里还攥着一大把 Debian 12、Ubuntu 22.04/24.04 甚至 EL 8。Debian 12 的常规安全支持已在今年 [7 月 11 日结束](https://www.debian.org/News/2026/20260712)转入社区 LTS，它们自带的 OpenSSL 3.0 连原生后量子算法的影子都没有。新上线的机器建议直接上 **Debian 13、Ubuntu 26.04 或 Rocky / RHEL 10.1+**；如果求稳用企业装机量最大的 **EL 9**，至少滚到 `9.7`（建议 `9.8+`），并打开 `DEFAULT:PQ` 加密策略。

2. **PostgreSQL 必须上 18 或 19，还要显式改配置。** PG 直到 [18](/pg/pg18-production-ready/) 才把底层 OpenSSL 调用改造成支持多算法组列表的 `ssl_groups`（由原来的 `ssl_ecdh_curve` 演进而来），刚发布的 [PG 19](/pg/pg19-released/) 沿用了这一机制。但注意，上游为了兼容性，默认值依然是纯经典的 `X25519:prime256v1`！在 OpenSSL 3.5 的新系统上，必须在 `postgresql.conf` 里显式配好：

   ```ini
   ssl_min_protocol_version = 'TLSv1.3'
   ssl_groups = 'X25519MLKEM768:X25519:prime256v1'
   ```

   其中 `ssl_groups` 才是让混合握手生效的开关，`TLSv1.3` 下限则是防止客户端降级到不支持后量子握手的 TLS 1.2；同时客户端一侧的 `libpq` 也必须链接 OpenSSL 3.5，否则照样协商不上。**千万别在 OpenSSL 3.0 的老系统上硬写这行配置**，否则 PG 和 Nginx 会因为不认识组名在启动时直接报错退出。至于 PG 17 及更早版本，[上游社区代码用不了混合握手](https://www.postgresql.org/message-id/fd4v5ekt6y2ohih4bd3cxymj2pwcsnvc3ivne2yu6tncbhlnoy@eemwsabkkueb)，除非像红帽/AlmaLinux 那样往发行版包里[反向移植专门的 C 补丁](https://git.almalinux.org/rpms/postgresql16/commit/95905e59ffcba2a276d73c338b7d5027f95918cb)。另外，PG 19 刚在 11 月 19 日正式发布，严肃的生产环境老冯还是建议先稳在 18，等 `19.1` 小版本出来再切。

3. **借“安全合规”立项，拿“性能红利”交差。** 跟老板或客户推升级时，账特别好算。PG 14 在 11 月 12 日发完最后一个小版本 `14.25` 后已正式 EOL。今年在 AI 辅助挖洞的冲击下，PG 社区修复的 CVE 数量暴增：到 10 月中旬已有 44 个（2025 年全年仅 7 个），[11 月 12 日这一轮](/pg/minor-earthquake/)又一口气修了 [52 个 CVE](https://phoronix.com/news/PostgreSQL-52-CVEs) 和 140 多个 Bug，全年累计逼近百个漏洞。升到 PG 18 / 19 不仅一步到位搞定了抗量子 TLS，还能顺手白捡真正的异步 I/O（AIO）、原生 `uuidv7()` 以及 `pg_upgrade` 保留统计信息等王牌特性。

   不过老冯必须重复一条老生常谈的铁律：**跨大版本升操作系统（比如 Debian 12 升 13、EL 8 升 10），千万别在跑着数据库实例的机器上原地升级！** `glibc` 版本变动会改变文本排序规则（Collation），导致索引静默损坏。稳妥的正道是开新机器装新系统，用逻辑复制把数据迁过去，让索引在新系统上自然重建；如果走物理流复制，由于索引页是原样字节拷贝过去的，切主之后必须对涉及文本排序的索引执行 `REINDEX`。

4. **Go 写的周边组件反而最省心。** 像 `etcd`、`VictoriaMetrics`，以及我们自己维护的对象存储分支 [Silo](/db/long-live-silo/)、包管理器 [`pig`](/pg/pig/)，只要用 **Go 1.24+** 编译且代码里没手欠写死 `CurvePreferences`，哪怕跑在老内核老系统上，Go 标准库也会默认协商 `X25519MLKEM768` 抗量子握手。我专门翻了一遍源码，`etcd`、`VictoriaMetrics` 和 `Silo` 当前主干均已使用 Go 1.27 构建，且都没有写死曲线。唯一要留心的小细节是：[Go 的 `GODEBUG` 默认值](https://go.dev/doc/godebug)跟着 `go.mod` 里的 `go` 版本指令走——如果 `go.mod` 里还写着 `go 1.23`，哪怕用新工具链编译也会回退到 `tlsmlkem=0`，可以用 `go list -f '{{.DefaultGODEBUG}}'` 检查确认。到了 **Go 1.27**，后量子签名 `ML-DSA` 也已直接进入标准库（`crypto/mldsa`）。

## 四、Pigsty 做了什么，接下来怎么演进？ {#pigsty-roadmap}

这两天我也把 **Pigsty**、包管理器 **[`pig`](/pg/pig/)**、虚拟机管理工具 **[`Barn`](/db/barn-intro/)** 以及手头涉及的所有基础设施项目，对照 NSA 通告与 CNSA 2.0 的要求完整过了一遍。

先说目前底子不错的地方：11 月中旬发布的 [**Pigsty v4.6**](https://github.com/pgsty/pigsty/releases/tag/v4.6.0) 默认采用 PostgreSQL 18.7，并提供了 PG 19 的 Beta 配置模板（PG 19 正式版模板将在下一版本就位）；操作系统矩阵早已覆盖 **Debian 13、Ubuntu 26.04、EL 10 和 EL 9**；Nginx 模板没有写死旧版 `ssl_ecdh_curve`，在 OpenSSL 3.5 的新系统上天然就能协商抗量子握手；`etcd` 与 `Silo` 全程走 Go 1.27 的现代 TLS 栈；`pgBackRest` 物理备份使用天然抗量子的 `AES-256` 加密；内部自建 CA 的根密钥为 `RSA-4096`，满足 NSA 过渡期 `RSA-3072` 的安全下限。

为了摸清各个发行版与数据库内核分支的真实表现，我们在隔离容器里对 **352 个操作系统、CPU 架构与具体软件包组合**做了一轮实测验证：

> [!DETAILS] Pigsty 后量子握手实测矩阵 · 352 个系统、架构与内核软件包组合（2026-12-03）
>
> 截至 2026-12-03，我们在隔离容器中实测了 352 个操作系统、架构（`arm64` 原生运行、`x86_64` 运行实际 Linux 二进制）与具体软件包组合：
>
> - **保留上游默认组配置时**：352 个组合全部拒绝了仅宣告后量子混合组的客户端。
> - **显式配置仅允许 `X25519MLKEM768` 后**：85 个符合基线的组合全部握手成功，且一致拒绝了仅支持经典 `P-256` 的客户端。
> - **发行版回补例外**：社区 PGDG 的 PG 17 及以下版本会将 `ssl_ecdh_curve` 当作单条传统椭圆曲线解析，即使单独升级系统 OpenSSL 也会拒绝混合组；但 RHEL / Rocky 9.9 与 10.3 的 AppStream 仓库为 `PG 15.20`、`PG 16.16` 反向移植了补丁，设 `ssl_ecdh_curve = 'X25519MLKEM768'` 即可成功握手（Pigsty 常规安装默认使用 PGDG 包）。
>
> | Pigsty 平台 | 系统基础库原生支持起点 | PostgreSQL 实测结果 |
> | --- | --- | --- |
> | **Debian** | **13.0 起** | Debian 13 上 PGDG `18.7`、`19.0` 均通过；Debian 13 自带的 PG 17 仍使用旧接口 |
> | **Ubuntu LTS** | **26.04 起** | Ubuntu 26.04.1 上 PGDG `18.7`、`19.0` 均通过；系统自带 PG 18 亦支持 `ssl_groups` |
> | **EL 9** | **9.7 起** | Rocky 9.9 上 PGDG `18.7`、`19.0` 均通过；部分 AppStream PG 15、16 回补包亦可用 |
> | **EL 10** | **10.1 起** | Rocky 10.3 上 PGDG `18.7`、`19.0` 均通过（10.0 仅有可选 `oqsprovider` 技术预览） |
> | **EL 8 / Debian 12 / Ubuntu 22.04–24.04** | 标准系统库缺少目标组 | 已测 PGDG 包即使具备 `ssl_groups` 参数也无法启用混合组；EL 8 无 PGDG 19 包 |
>
> 下表所列 Pigsty 多内核分支均在 Rocky 9.9、Rocky 10.3、Debian 13、Ubuntu 26.04.1 四个系统与双架构上通过原生 PG 协议严格混合握手实测：
>
> | 数据库内核 | 实测通过版本 | 较早版本或其他协议入口说明 |
> | --- | --- | --- |
> | **AgensGraph** | `2.18.6.1`（PG 18.6） | `2.17.0` / PG 17.10 实测拒绝 |
> | **Babelfish** | `6.2.0-2PGSTY`（PG 18.6） | `5.7.0` / PG 17.11 拒绝；PG 端口支持后量子密钥交换，TDS 1433 端口仍最高仅支持 TLS 1.2 |
> | **IvorySQL** | `5.6`（PG 18.6） | `4.4` / PG 17.4、`3.3` / PG 16.3 源码仍使用旧接口 |
> | **OrioleDB** | `1.10.3`（PG 18.6） | 同为 `1.10.3` 的 PG 17.11、PG 16.15 构建均拒绝 |
> | **pgEdge** | `PG 18.7` / Spock `5.0.15` | PG 15、16、17 构建均拒绝 |
> | **OpenHalo** | `19.0.0`（PG 19.0） | `1.0` / PG 14.18 拒绝；MySQL 协议入口未独立实测 |
> | **Percona Server** | `18.7.1` / PG 18.7、`19.0.1` / PG 19.0 | `pg_tde` 负责透明落盘加密，连接层加密由 PG TLS 承担 |
> | **PolarDB for PostgreSQL** | 当前所测版本均拒绝 | 已测 `17.12.1.0` / PG 17.12 及 EL 8 上的 `17.11.1.0` |

如果以“后量子、后 AI 时代负责任的数据库发行版”这个高标准来审视，过去为了照顾内网开箱即用体验而保留的一些宽松默认项，确实到了做一次系统性升级的时候。接下来几个版本，Pigsty 会按节奏推进四件事：

- **明确操作系统分级与平滑清退时间表**：我们将把 **EL 10.1+、EL 9.8+（由 Pigsty 自动开启 `DEFAULT:PQ` 策略）、Debian 13 和 Ubuntu 26.04** 列为一等公民与默认推荐底座。对于停留在 OpenSSL 3.0 及以下的遗留系统（Debian 12、Ubuntu 22.04/24.04、EL 8），将正式标记为淘汰（Deprecated），但仍可继续使用；在彻底清退之前，我们会发布一个最后支持这些旧系统的 **v4.7** 版本。
- **按条件开启后量子 TLS 与全链路默认加固**：检测到宿主机满足 `OpenSSL >= 3.5` 且数据库为 `PG 18+` 时，配置模板将自动写入 `X25519MLKEM768` 优先的 `ssl_groups`，同时彻底清理 Nginx 里的历史兼容协议，推进 Pgbouncer、Patroni 与日志链路的默认 TLS 保护；在控制面上打开 Ansible 管理节点的 SSH 主机密钥核验与抗量子 KEX 检查，并在 `configure -g` 初始化时为每个集群自动生成高强度随机的 `pgBackRest` 备份加密口令。
- **软件源与镜像目录引入后量子签名校验**：我们维护着覆盖 600 多个 PG 扩展的软件源以及 `Barn` 的系统镜像目录。原有的镜像本体虽然有抗量子的 `SHA-256` 摘要兜底，但外层目录与仓库签名仍依赖经典的 `RSA-4096` 与 `Ed25519`——而 `EdDSA` 恰好在 NSA 这次点名盘点的清单里。借着 Go 1.27 标准库原生内置 `ML-DSA` 的东风，我们会在 `pig` CLI 和 `Barn` 中率先引入基于 `ML-DSA`（辅以纯哈希签名 `SLH-DSA`）的元数据签名与严格验签模式，先把软件供应链签名这一环锁死。
- **提供“WireGuard 对称预共享密钥”兜底与一键轮换能力**：针对短期内实在升不动老系统、或者需要跨公网组网的用户，我们计划提供可选的 **WireGuard + `PresharedKey`（256 位对称预共享密钥）** 隧道模块——WireGuard 本身握手基于 `Curve25519`，但叠加上 256 位对称 PSK 后，即便椭圆曲线彻底失守，没有 PSK 也解不开录下的流量（当然前提是 PSK 本身必须走安全通道下发，若走经典密钥交换的旧 SSH 推送，同样存在被“先收集”的风险）。同时，我们会补齐密码、SSH 密钥与内部自建 CA 的无感轮换剧本（缩短超长有效期，预留切换至 `ML-DSA` 根证书的能力——内部 PKI 不必等公网浏览器，现在就能上后量子证书），并新增一条全集群后量子就绪度巡检命令。

回到开头那个问题：密码学大厦要塌了吗？并没有。它只是在超级 AI 与量子计算的双重压力下，开始褪去上世纪七八十年代留下的那批旧公钥外壳。作为手握生产环境的工程师，既不必跟着币圈的情绪一惊一乍，也别再抱着早该退役的 Debian 11/12 和老版本 PG 侥幸裸奔了。把该升的底座升上来，把该补的对称防护补齐，这大概就是未来几年里推动基础设施现代化最充分、也最名正言顺的理由。
