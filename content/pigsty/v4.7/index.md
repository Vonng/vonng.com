---
title: "Pigsty v4.7 发布：让 PG 19 进入全盛状态"
linkTitle: "Pigsty v4.7 发布"
date: 2026-12-16
authors: [vonng]
summary: >
  Pigsty v4.7 正式发布，也是 4.x 系列的收官之作：PostgreSQL 19 纳入稳定仓库，637 个已打包扩展中 563 个已在 PG 19 就位，7 个兼容内核齐步跟进并迎来多协议透明加密内核 Mimus 19；VAULT、KAFKA、MYSQL、JUICE 四大模块全面进入 RC；默认落地混合后量子 TLS 与 ECDSA P-384，Silo 对象存储深度修复 250 多个问题，PIG 1.14 推出 pig sty setup 与 pig sty deploy 一体化交付体验。
series: [Pigsty]
tags: [Pigsty, PostgreSQL, 安全, 对象存储]
---

> [**GitHub Release**](https://github.com/pgsty/pigsty/releases/tag/v4.7.0) | [**发布注记**](https://pigsty.cc/docs/about/release/#v470) | [**扩展目录**](https://pgext.cloud) | [**历代文档**](https://doc.pigsty.io/zh/)

2026 年 12 月 16 日，**Pigsty v4.7** 正式发布。

先说结论：**PostgreSQL 19，全面就绪（PG 19 READY）。**

距离 11 月 13 日发布 v4.6 过去 **33 天**。这一个月工作格外密集：11 月 19 日 [PostgreSQL 19 正式发布](/pg/pg19-released/)，12 月初赶上 [NSA 后量子密码紧急预警](/db/rsa-ecc/)，上周末眼看都要封版了，结果 [Astra 6.3 一下场](/ai/astra-63-shock/)，硬生生把老冯拽回深水区又扫了一整轮雷，顺手把多协议内核 Mimus 和对象存储 Silo 一起推上了新台阶。

先摊一下这 33 天的工程账单：Pigsty 主仓库合入 **198 次提交**（其中 177 个非合并提交，改动 569 个文件，+43,222 / −46,793 行，12 月 13 日单日冲到 28 次提交），周边 **7 个组件合计发布 40 个版本**。

照例先拉一张清单，看看 v4.7 到底装了些什么干货：

- **PG 19 全面就绪**：PG 19 进入稳定仓库，**637 个**已打包扩展里已有 **563 个**支持 PG 19（覆盖率 88%），**7 个**兼容内核齐步跟进。
- **Mimus 19 与四大 RC 模块**：多协议透明加密内核 **Mimus 19.0.2** 登场；**VAULT、KAFKA、MYSQL、JUICE** 四个模块全线进入 **RC**。
- **安全基线全面加固**：现代系统上 PG 18+ 默认启用混合后量子密钥交换 **`X25519MLKEM768`**，SSH 与 ACME 证书统一切至 **ECDSA P-384**，管理员 SSH 互信默认关闭，离线包校验改用 **SHA-256**。
- **Silo 深度大修与生态刷新**：Silo 在 33 天连发 6 版、534 次提交、修复 **250+ 深水区问题**；周边 7 组件发版 **40 次**，30 册历代双语文档站 [**doc.pigsty.io**](https://doc.pigsty.io/zh/) 正式上线。
- **CLI 交付体验重做**：PIG 1.14 推出 **`pig sty setup`** 与 **`pig sty deploy`**，四栏实时 TUI + 自动协议级验货一步到位，并新增 59 条模块化集群运维命令。
- **底座全面打磨**：公网证书签发用 **`lego`** 取代 Certbot，PGSQL（512 项）与 INFRA（102 项）软件大刷新，PITR 恢复闭环，68 套 Grafana 13.4 面板与 14 台主库全平台验收全部落地。

下面顺着这条主线，一项一项展开。

## 一、PostgreSQL 19 全面就绪：扩展与内核齐步到位 {#pg19-ready}

一个 PostgreSQL 大版本真正能进生产，从来不只是内核发没发布。每个大版本都会调整服务端内部接口和头文件，大批在 PG 18 上编得顺顺当当的扩展，一换上 PG 19 就会编译报错。用户看到的结果很朴素：新内核装上了，手里常用的扩展没有包，最后还是没法迁。

### 637 个扩展，563 个已在 PG 19 就位 {#pg19-extensions}

解决扩展兼容没有什么黑魔法，办法很笨：**一个一个编，一个一个修，修好再把补丁提回上游。** 这 33 天里，我们给各个扩展项目提交了 **100 多个 PR**，又在 PIG 1.12.1 里把 PG 19 最后剩下的 26 个缺包组合（包括 EL 9/10 上的 `jsquery`、`pg_failover_slots`、PL/Lua、PL/Profiler 以及 Debian/Ubuntu 上的 `pg_variables`）逐一补齐。

![Pigsty v4.7 适配 PG 19 扩展矩阵示意：在 637 个扩展的初期构建中，大量在 PG 18 上正常工作的扩展在 PG 19 上出现 159 个编译失败，需要逐一修补并回馈上游](pg19-ext-wip.webp)
{caption="PG 18 上编得顺顺当当的扩展，刚切到 PG 19 时一大片红叉——只能一个一个修补并提回上游"}

截至 v4.7.0 发布，Pigsty 可直接安装的已打包扩展从 625 个增至 **637 个**，其中 **563 个**已在 PG 19 就位（覆盖率 **88%**）；整个 [**pgext.cloud**](https://pgext.cloud) 收录数从 2,737 增至 **2,956 个**（+219）。除去 73 个内置 contrib 模块，466 个独立包族横跨 8 个 Linux 大版本 × 双架构（**16 个平台**）× PG 15–19 五个大版本，扣除不适用组合后实际可用构建达到 **33,965 个**。

![pgext.cloud 实时构建矩阵截图：横跨 el8 至 u24 双架构与 PG 15 至 19 共 80 个构建目标，PGDG 蓝色与 Pigsty 绿色方块铺满矩阵，Missing 数量为 0](pgext-matrix.webp)
{caption="修完之后的效果：pgext.cloud 跨平台构建矩阵里，PG 15–19 × 16 个 Linux 目标全绿/全蓝就位（Missing 0）"}

这一个月里，扩展目录新增 **12 个新扩展**，另有 **120 个既有扩展**完成升级：

- **12 个新扩展**：
  - **执行计划护栏**：PG 19 新增的两个 contrib 模块 `pg_plan_advice`（描述、复现并约束查询计划）与 `pg_stash_advice`（按 Query ID 暂存并自动套用建议），搭配第三方 `pg_plan_guard`（记录关键查询基线、计划漂移即告警），升大版本最怕的“老 SQL 悄悄换计划”总算有了成套工具。
  - **运维与队列**：`pg_promise_guard`（从系统目录揪出未生效约束、无效索引、被禁用触发器等“假装还在干活”的对象）、`pg_lock_tree`（直观展示锁等待树）、`aiven_extras`（安全向普通用户开放部分受限操作）、`pgq_node`（管理级联 PgQ 队列节点）。
  - **检索与分析**：`bm25_native`（原生 BM25/BM25F 索引）、`pg_pinecone` 0.15.0（Pinecone 兼容向量接口，依赖 `vector`）、`pg_lake_spatial`（为 `pg_lake` 补齐空间格式与函数）。
  - **校验类型**：`iban`（国际银行账号校验）与 `postcode`（邮编校验与前缀查询）。
- **重量级既有扩展跨过关键版本**：
  - **向量与检索**：`pgvector` 正式迈入 **`1.0.0`**；`VectorChord` 升至 **`1.5.0`**（`vchord_bm25` / `pg_tokenizer` 同步至 `1.3.0`）；ParadeDB `pg_search` 升至 **`0.28.0`**；`DocumentDB` 升至 **`1.2`**。
  - **分布式与时序**：`Citus` 迈入 **`15.0`**（PG 17–19）；`TimescaleDB` 升至 **`2.32.3`** 并备齐 PG 19 包（上游对 PG 19 仍标注为实验性）。
  - **湖仓与安全**：`pg_lake 3.7.5`、`pg_duckdb 1.2.3`（内嵌 DuckDB 2.0.1）、`pg_mooncake 0.3.5`、`pg_ducklake 1.1.0`（支持 PG 19）；透明加密 `pg_tde` 升至 **`2.3.0`**，多主复制 `Spock` 升至 **`5.0.15`**。

原生支持矩阵同步收口至 **PG 15–19**（`15.20`、`16.16`、`17.12`、`18.7`、`19.0`）：EL 9/10、Debian 12/13、Ubuntu 22.04/24.04/26.04 完整覆盖 PG 15–19 双架构，EL 8 止步 PG 18，已 EOL 的原生 PG 14 仓库正式退役。出于稳健考虑，新装默认仍为 **PG 18.7**；想直接上 PG 19，选用 `pg19` 模板或加 `--pg 19` 即可从稳定 `pgsql` 仓库一路装齐内核、PostGIS、pgvector 与 `pg_repack`。

### 7 个兼容内核齐步跟上 PG 19 {#pg19-kernels}

扩展打通之后，兼容内核分支也陆续切上 PG 19。Pigsty 支持的替代内核与方案现已达到 **13 种**（10 个内核分支 + Supabase、Citus、DocumentDB），其中 **7 个**正式完成了 PG 19 支持：

| 内核 / 方案 | v4.7 版本 | 定位 | PG 19 状态与要点 |
|:---|:---|:---|:---|
| **Mimus** | **19.0.2** | 多协议 + TDE + 多主 | 全新加入，基于 PG 19.0，见下文详述 |
| **IvorySQL** | **6.0** | Oracle 兼容 | 基于 PG 19.0，用原生 `REPACK`，连 EL 8 也提供了 PG 19 包 |
| **OpenHalo** | **19.0** | MySQL 兼容 | 从 PG 14 一步跨到 PG 19，客户端直连 3306 端口（[介绍](/pg/openhalo-mysql/)） |
| **Percona** | **19.0.1** | TDE 透明加密 | 配套 `pg_tde 2.3.0`，PG 18 线配套 18.7.1 / `pg_tde 2.2.2` |
| **pgEdge** | **PG 19** | Spock 多主复制 | 新增 `pgedge-19`，PG 15–19 全线配套 Spock 5.0.15 并启用 LLVM JIT |
| **Citus** | **15.0** | 分布式分片 | PG 17–19 使用 15.0.0，`demo/kernel` 切至 PG 19 |
| **DocumentDB** | **1.2** | MongoDB 兼容 | 覆盖 PG 16–19（EL 8 最高 PG 18） |
| Babelfish | 7.0（预览 α） | SQL Server 兼容 | 生产模板默认仍用 PG 18（6.2.0），PG 19 提供 7.0.0-alpha1 预览包 |
| PolarDB | 17.12.1.0 | 共享存储兼容 | 基于 PG 17.12，新集群改用 16 MiB WAL 段并启用备份 WAL 切换 |
{.wide .expand caption="Pigsty v4.7 兼容内核与方案的 PG 19 支持矩阵"}

这些内核不是纸面打包就完事了。12 月 11 日，我们在 Rocky Linux 10.3 和 Debian 13.8 的 x86_64 与 ARM64 机器上，逐个拉起实例执行 `SELECT version();`，实机核验了 10 个分支的 25 个内核包和原生 PG 15–19。

## 二、Mimus 19 登场，顺带把四大模块推入 RC {#mimus-and-rc}

上面这张内核表看下来，其实藏着一个老大难问题：以前的兼容分支都是“一枝管一家”——IvorySQL 管 Oracle，OpenHalo 管 MySQL，Babelfish 管 SQL Server，DocumentDB 管 MongoDB。可现实里的企业往往没那么整齐：老 ERP 跑在 MySQL 上，财务报表连着 SQL Server，文档和日志又挂着 MongoDB，以前只能各起一套集群，中间架一堆 ETL 和 CDC 来回搬数据。

### Mimus 19：底层加密、中层多协议、横向多主 {#mimus-19}

这就是第十三种内核方案——[**Mimus 19.0.2**](https://mimus.pgsty.com/zh/docs/) 要解的题（前几天在《[GPT Astra 6.3：大的真来了](/ai/astra-63-shock/)》里刚露过脸）。Mimus 基于 PostgreSQL 19.0，安装在 `/usr/mimus-19`，清单里只需要写 `pg_mode: mimus`。它的设计很克制：内核只为会话型协议留一个统一钩子，语法、函数和类型全部下沉到扩展，自底向上叠出三层能力：

![PGSTY Mimus 19.x 架构图：以 PostgreSQL 19.x 统一 MVCC、WAL 与系统目录为核心，上方接入 MySQL（3306）、MSSQL（1433）、MongoDB（27017），两侧规划 Redis/etcd 与 S3 服务网关，下方集成 PG TDE 透明加密、pgEdge 多主逻辑复制与 PostGIS/pgvector 扩展生态](mimus-arch.webp)
{caption="Mimus 19.x 整体架构：统一 PostgreSQL 19.0 存储底座，向上承接多协议，向下扎根 TDE 与 Spock 多主"}

1. **TDE 透明加密是底座**：内置 `pg_tde 2.3.0` 加密 8 KiB 数据页与 WAL，主密钥交由 **OpenBao（VAULT 模块）** 托管。Pigsty 为 Mimus 和 Percona TDE 补齐了整套运维闭环：pgBackRest 自动切 `checksum-page=n` 防止误报；Patroni 建副本通过 `/pg/bin/pg-tde-basebackup` 按 WAL 密钥历史自动选 `fetch` 或 `stream`；开启 `pgbackrest_tde_wal` 后，加密 WAL 可在归档与恢复时安全解/再加密。
2. **同一份数据原生兼容多协议**：同一个 PG 19 实例里同时接入 **MySQL**（`pg_mysql 1.0`，`:3306`）、**SQL Server**（`Babelfish 7.0`，T-SQL / TDS）与 **MongoDB**（`DocumentDB 1.2`）；Redis、etcd、S3 这类服务型协议规划由独立网关承接。
3. **Spock 多主与 17 个配套扩展**：启用 `mimus-extra` 一次装齐 17 个面向 Mimus 19.0.2 SDK 重建的扩展包，自带 **Spock 5.0.15** 双向多主复制（多节点可写）以及 pgvector 1.0.0、VectorChord 1.5.0、PostGIS 3.7.0、pgaudit 19.0、anon 3.4.0。

在清单里启用 Mimus 只需要四行：

```yaml {title="pigsty.yml"}
pg_mode: mimus
pg_packages: [ mimus, pgsql-common ]   # 内核、contrib 与常用工具
pg_extensions: [ mimus-extra ]         # 17 个配套扩展包
pg_libs: 'pg_tde, pg_mysql, pg_stat_statements, auto_explain'
```

单机模板 `fork/mimus` 直接演示了最直观的一幕：在 `mimus` 库里同时打开 `pg_tde` 和 `pg_mysql`，用标准 `mysql` 客户端从 3306 端口建一张加密表、写一行数据，转头用 `psql` 从 5432 端口直接读回同一张表，顺便验明表已透明加密——中间零 ETL、零同步延迟：

![Mimus 19 跨协议与 TDE 实战示例：左侧使用 mysql 客户端连接 3306 端口在 app 库建表 notes 并写入一行，右侧用 psql 连接 5432 端口直接查询 app.notes 读回数据，并通过 pg_tde_is_encrypted 验证底层数据页与 WAL 已由 OpenBao 主密钥透明加密](mimus-mysql-tde.webp)
{caption="实战示例（fork/mimus）：MySQL 客户端从 3306 写入，psql 从 5432 实时读回同一张 tde_heap 加密表"}

一句话概括 Mimus：**一个 PostgreSQL 19，底下是透明加密，上面接得住 MySQL、SQL Server 和 MongoDB，横向还能多主写入。** 跨协议共享 PostGIS、向量索引等边界组合仍在逐项核验，最新进展同步在 [**Mimus 手册**](https://mimus.pgsty.com/zh/docs/)。

### 四大模块齐步进入 RC：VAULT、KAFKA、MYSQL 与 JUICE {#rc-modules}

刚才讲 Mimus 第一层时已经点出了一个关键拼图——透明加密的主密钥交给谁管？答案是 **VAULT**。

从 [v4.5](/pigsty/v4.5/) 起，Pigsty 把 PostgreSQL 周边最常伴生的四块基础设施陆续收进了同一套声明式编排与监控体系。经过几个月的密集实机打磨，**VAULT、KAFKA、MYSQL、JUICE** 在 v4.7 中全线跨进 **RC（Release Candidate）**：

![Pigsty v4.7 四大 RC 模块生产拓扑图：展示 VAULT（OpenBao 2.7.3 三节点 Raft + 本机 HAProxy 18200）、KAFKA（Kafka 4.4 KRaft 三节点与单节点 minISR 门禁）、MYSQL（MySQL 8.4 LTS 单主 InnoDB Cluster + Router 6446/6447）、JUICE（多节点 POSIX 共享挂载 + PG 元数据 + Silo/S3 块存储）](rc-modules-topo.webp)
{caption="四大 RC 模块的生产拓扑与核心安全机制一览：统一纳管、统一监控、统一证书体系"}

| 模块 | 状态 | 引擎与拓扑 | v4.7 关键落地 |
|:---|:---:|:---|:---|
| **VAULT** | **RC** | OpenBao 2.7.3，3 成员 Raft | 直接监听 `0.0.0.0:8200`，四节点 `demo/vault` 本机代理切流，tmpfs 令牌不落日志，退役逐钥核验 |
| **KAFKA** | **RC** | Kafka 4.4，动态 KRaft | 统一单节点多数派与有效 `minISR` 门禁，支持全集群滚动重启，密钥轮换规避 `KAFKA-20774` |
| **MYSQL** | **RC** | MySQL 8.4 LTS，单主 InnoDB Cluster | Router `6446` 读写 / `6447` 只读，主库故障自动选主与重加，16 项精简参数，原生包支持代理安装 |
| **JUICE** | **RC** | JuiceFS POSIX 共享文件系统 | PG 存元数据 + PG/S3/Silo 存数据块；恢复 EL 9 / Debian 12 / Ansible 2.9+ 兼容，单实例挂载治理 |
{.wide .expand caption="Pigsty v4.7 四大 RC 模块引擎、拓扑与关键变更"}

表格之外，四个模块各扣掉了一批实战硬骨头：

- **VAULT**：新增四节点 `demo/vault` 模板，每台通过本机 HAProxy `127.0.0.1:18200` 访问 Raft 集群，Leader 宕机自动切流（VIP 改为可选并配 `VaultVipDown` 告警）；管理令牌只在 tmpfs `/run/.pigsty-bao-token` 短暂落地，开 `-vvv` 也不泄露；退役时 `bin/vault-rm` 要求复述集群名、逐台核验 `unseal.key`、列出下游依赖并拉走最后一份 Raft 快照。
- **KAFKA**：扩容、入群和滚动重启统一走单节点安全门禁——遇到 `RF == minISR` 这种“动任何一台都会卡死写入”的 Topic，剧本直接以退出码 3 干净退出；全集群滚动重启只需传 `kafka_restart=true`；退役槽位改用密钥轮换而非删除，顺手避开上游删 SCRAM 凭据导致全量丢失的缺陷（`KAFKA-20774`）。
- **MYSQL**：内存按机器规格和是否与 PG 同机自动调优，配每日 XtraBackup 全备与五套监控面板；v4.7 补齐原生 RPM/DEB 安装对 `proxy_env` 的支持，内网经代理也能一路跑通。
- **JUICE**：适合给 Immich 这类只认本地目录的应用接共享 POSIX 存储；v4.7 去掉过严的 Ansible 版本断言，修复格式化选项里空格和 `$VARS` 被拆坏的问题，卸载失败保留配置便于重试。

有了 VAULT 把主密钥锁进高可用保险箱，存储层加密拼图才算严丝合缝。但安全从不是单点问题——落盘加密了，传输链路和运维控制面要是还跑在几十年前的旧密码学默认项上，照样白搭。

## 三、安全加固：后量子 TLS 与全链路椭圆曲线升级 {#security-hardening}

半个月前，NSA 和白宫联合发出加速迁移后量子密码（PQC）的紧急通告。老冯当时写了篇《[密码学大厦要塌了吗？](/db/rsa-ecc/)》，实测了 352 组 OS、架构与内核包组合，并在文末立了四条升级清单。v4.7 直接把最迫切的那几锤写进了代码默认值。

![Pigsty v4.7 安全加固图解：上方展示 pg_ssl_groups: auto 在 OpenSSL 3.5+ 宿主机上对现代客户端协商 X25519MLKEM768、对老客户端平滑回退 X25519 的混合握手路径；下方对比 v4.6 与 v4.7 在 SSH 密钥、管理员互信、公网 ACME 与离线包校验四项默认基线的升级](pqc-tls-hardening.webp)
{caption="v4.7 安全加固全景：pg_ssl_groups: auto 混合后量子握手（上）与四项控制面/供应链默认基线收紧（下）"}

### 混合后量子密钥交换：`pg_ssl_groups: auto` {#pqc-tls}

防量子威胁眼下最现实的风险是“**先截获、后解密**”（Harvest Now, Decrypt Later）：对手今天录下你机房出口的数据库 TLS 流量，将来一旦破解经典椭圆曲线，需要保密十几年的病历、证件号和交易记录就会被秋后算账。

PostgreSQL 18 起引入 `ssl_groups` 配置 TLS 握手密钥交换组。v4.7 新增 **`pg_ssl_groups`**，默认为 `auto`：

```yaml {title="pigsty.yml"}
pg_ssl_groups: auto   # 可选 auto / pqtls / nist / default，或自定义 OpenSSL 组列表
```

在搭载 **OpenSSL 3.5+** 的现代系统（**EL 9.7+、EL 10.1+、Debian 13+、Ubuntu 26.04+**）上，原生 PG 18+ 和 Citus 会自动启用混合后量子密钥交换 **`X25519MLKEM768`**：

```text
?X25519MLKEM768/?X25519:prime256v1:secp384r1
```

经典 X25519 与后量子 ML-KEM-768 同时参与密钥协商，只要两者之一未被攻破，会话即安全；老客户端连上来则平滑回退至 X25519，零中断兼容。混跑 OpenSSL 3.0 与 3.5 的集群设 `nist` 即可保互通，设 `default` 恢复 PG 上游内置值。

顺手还补齐了一块生产常踩的 TLS 痛点：新增 **`pg_sans`** 允许往成员证书追加额外域名与 IPv4/IPv6 SAN，且专用 HAProxy 节点与 VIP 会被自动签进证书——应用经负载均衡域名连库也能安心开启 `sslmode=verify-full`。

### 椭圆曲线全链路升级，顺手堵上横向移动的口子 {#ecc-and-ssh}

- **新建 SSH 与公网证书统一升级 ECDSA P-384**：控制机 `bootstrap`、节点管理员与 PG 系统用户新生成的 SSH 密钥切换为 **ECDSA P-384**（`~/.ssh/id_ecdsa`），公网 ACME 证书默认曲线同样对齐 **`ec384`**；存量机器上的已有 RSA 密钥原样保留不破坏免密访问，Redis 用户也不再生成闲置密钥。
- **节点管理员 SSH 互信默认关闭**：以前为了省事，手握免密 `sudo` 的 `dba` 账号在全集群互相授权，意味着任意边缘节点失陷就能横向登遍全群。v4.7 把 **`node_admin_ssh_exchange`** 默认改为 **`false`**，控制机单向纳管不受任何影响（确需全网互信可显式改回 `true`）。
- **DBSU 互信提速与外围默认项收紧**：`pg_dbsu_ssh_exchange` 保持默认开启但改为本机批量写入 `authorized_keys`，大集群部署显著提速；离线包校验彻底告别 MD5 换用 **SHA-256**；新增 **`grafana_anon_enabled`** 开关（`ha/safe` 安全模板默认关闭）。

## 四、对象存储 Silo 深度大修与生态 40 次发版 {#silo-and-ecosystem}

聊完数据库内核与安全，把镜头切到旁边的对象存储和周边工具链。

### Silo：33 天 6 次发版，修复 250 多个深水区问题 {#silo-overhaul}

自去年接手维护 MinIO 开源分支 [**Silo**](/db/minio-silo-1year/) 以来，它已成为 Pigsty 备份体系的默认底座。在这 33 天里（`RELEASE.2026-11-12` → **`RELEASE.2026-12-16`**），Silo 经历了一次货真价实的深度大修：**6 次发版**（12-07 一次、12-15 连发四次、12-16 一次）、**534 次提交**、改动 591 个文件（+66,461 / −16,852 行），实打实修掉 **250 多个问题**。内嵌 Console 升至 **2.8.5**，Helm Chart 升至 **7.3.5**，`mcli` 与 `kes` 同步到 `20261216`。

这些补丁大多修在平时撞不见、一撞上就要伤数据的深水区，挑六个代表方向看看分量：

| 修复方向 | 具体干了什么 |
|:---|:---|
| **写入一致性** | 写入赶上部分磁盘掉线时，同一对象会在不同盘留下新旧两代分片。新版提交前以定长摘要对齐各盘 manifest，回滚少数派写入和自愈分裂覆写前先逐盘对账，杜绝旧分片反盖新数据。 |
| **列表与可见性** | 根治长期隐蔽的同名前缀遮蔽缺陷：桶内同时存在对象 `reports` 与子键 `reports/2025.csv` 时，新版确保子对象完整进入列举、用量统计与生命周期，目录标记只计一次，分页游标与字节序校齐。 |
| **读取正确性（503 铁律）** | 磁盘先后离线导致在线副本对“最新版本”产生分歧时，直接返回 **`503`**——**宁可报错，绝不读错版本**。同时支持按不可变版本 ID 核实历史读取。 |
| **版本与复制** | 多目标复制下，后台清除源版本前须等**全部已登记目标**分别确认；双向实时镜像通过签名阻止事件往返循环；跨站删桶核对复制组与建桶时间防止误删重建同名桶。 |
| **就绪与退役** | 节点须等存储、桶元数据、IAM 初始化完成且达成写入与分布式锁多数派，才报告就绪；存储池退役在删除源分片前落盘检查点，中断可安全续做。 |
| **密钥与权限** | KES 正式支持 Vault / OpenBao Transit v2 密钥并加固连续重启重连；收紧 SSE-KMS、IAM 与 Object Lock 校验；支持 TLS 证书热重载，对无签名请求体按节点限流返回 `429`。 |
{.wide .expand caption="Silo 20261216 深度大修的六个核心方向"}

至于这 250 多个问题是怎么在几天内一口气啃下来的，直接看现场战报最直观——六路并发拉起 Astra 6.3 Max 逐项核实修复，每一条都经由 Gemini xhigh 或 Claude Opus 5.5 xhigh 交叉 Review 通过后才合并，连跑近 9 个小时，257 项报告拿下 255 项（其中 232 项修复合入、23 项已有修复），全套 57 个测试包一次跑过：

![Codex 并行核实并修复 Silo 安全问题实拍：六路并发调度 296 次 Astra 6.3 Max 任务、耗时 8 小时 58 分 26 秒，经 Gemini xhigh（156 次）与 Claude Opus 5.5 xhigh（84 次）交叉审查，处理完 257 项报告中的 255 项并通过全部 57 个测试包](silo-codex-fixes.webp)
{caption="Silo 大修现场：六路并发 Astra 6.3 Max + Gemini / Opus 交叉 Review，8 小时 58 分拿下 255/257 项安全报告"}

存量生产 Silo 升级到 `20261216` 前有几处硬性操作要求（先停 `mcli mirror`、整群停旧起新、复核同名前缀生命周期规则），详见文末**升级注意事项 #6** 与 [**Silo 20261216 升级检查清单**](https://silo.pgsty.com/zh/release/silo/20261216/#upgrade)。

### 周边 7 大组件，一个月发了 40 个版本 {#companion-releases}

Pigsty 从来不是孤零零一个 Ansible 仓库，背后是一整条自己维护的工具链。从 v4.6 到 v4.7 这 33 天里，周边 7 个组件一共推出了 **40 个版本**：

![Pigsty v4.7 工具链发版时间线：11 月 13 日至 12 月 16 日共 33 天内，PIG（6 次）、PGEXT（10 次）、SILO（6 次）、SOW（4 次）、OINK（5 次）、BARN（5 次）、PG EXPORTER（4 次）合计发布 40 个版本](ecosystem-releases.webp)
{caption="33 天、7 个周边组件、40 次发版的时间线全景"}

| 组件 | 角色 | 发版 | 版本演进 | 关键进展 |
|:---|:---|:---:|:---|:---|
| [**PIG**](https://pig.pgsty.com/zh/) | 包管理器 & CLI | 6 | `1.12.0 → 1.14.1` | PG 19 常规支持、发布方签名源、Mimus 19、`pig sty setup/deploy` 与 59 条模块命令 |
| [**PGEXT**](https://pgext.cloud) | 扩展目录 & 矩阵 | 10 | `1.7.2 → 1.11.2` | 2,956 收录、637 打包、563 支持 PG 19、33,965 可用构建 |
| [**SILO**](https://silo.pgsty.com/zh/) | S3 对象存储 | 6 | `12-07 → 12-16` | 534 次提交、修复 250+ 问题、Console 2.8.5、Chart 7.3.5 |
| [**SOW**](https://sow.pgsty.com) | RPM/DEB 仓库管理 | 4 | `0.8.0 → 0.10.0` | 单仓库 `--trim` / `--protect` 裁剪，14 份离线包压进 1.48–1.72 GiB（[介绍](/db/sow/)） |
| [**OINK**](https://oink.pgsty.com) | 静态文档主题 | 5 | `1.6.0 → 1.9.1` | 原生多版本手册支撑，驱动新版 `doc.pigsty.io`（[介绍](/ai/md-vs-html-oink/)） |
| [**BARN**](https://barn.pgsty.com) | 原生虚拟机沙箱 | 5 | `1.3.0 → 1.7.0` | 跨目录 `barn ps`、快照恢复与多平台验收主力（[介绍](/db/barn-intro/)） |
| [**PG EXPORTER**](https://exp.pgsty.com/zh/) | 监控指标采集 | 4 | `1.7.0 → 1.8.0` | 双 INFRA 并发抓取共享查询消灭 503 断点；备库断流报 `pg_lag=NaN` 配合 `PostgresReceiverDown` |
{.wide .expand caption="Pigsty 周边 7 大组件 33 天发版清单（合计 40 个版本）"}

这里顺便插一句基于 OINK 1.9.1 上线的历代文档站——[**doc.pigsty.io**](https://doc.pigsty.io/zh/)。很多生产集群稳定跑了两三年还停在 v2.7 或 v3.3，照着最新文档改参数很容易踩坑。于是我们把 **v1.0 到 v4.7 全部 30 册手册**完整归档（中英双语合计 **13,376 页**，光 v4.7 就占 850 页），v4.7 的管理门户和 Grafana 帮助链接也会按集群实际安装的版本直达对应那一册。

![doc.pigsty.io 首页截图：完整列出 v4（v4.0 至 v4.7）、v3（v3.0 至 v3.7）、v2（v2.0 至 v2.7）与 v1（v1.0 至 v1.5）共 30 册历代 Pigsty 手册](doc-archive.webp)
{caption="doc.pigsty.io：v1.0 至 v4.7 全部 30 册历代双语手册永久归档，老集群查参数不再张冠李戴"}

## 五、CLI 体验重做：用 `pig sty setup` 和 `pig sty deploy` 丝滑交付 {#cli-redesign}

过去老用户装 Pigsty，最常吐槽的是“前置零碎太多、部署过程像黑盒”：先 `curl | bash` 拉源码，再 `./bootstrap`、`./configure -c ... -g`，最后 `./deploy.yml` 盯着满屏滚动的 Ansible 日志干瞪眼——卡在下包时分不清是在正常下载还是网络挂了，装完还得自己逐个验服务。就算用旧版 `pig sty init`、`boot`、`conf`，光一个 `-p` 参数在三个命令里就分别代表目录、离线包和 SSH 端口，顺手敲错非常烦人。

随 v4.7 发布的 [**PIG v1.14.0**](https://pig.pgsty.com/zh/release/pig-1.14.0/) 与 [**v1.14.1**](https://pig.pgsty.com/zh/release/pig-1.14.1/) 彻底理顺了这件事。围绕 **`pig sty setup`** 和 **`pig sty deploy`**，整套交付收敛为一条可预览、可观测、自动验货的标准流水线：

```bash {title="PIG 1.14 标准交付流水线"}
pig sty template                             # 浏览对比模板（主机数、IP 槽位、PG 版本）
pig sty setup [CONF [IP...]]                 # 一条命令搞定项目、控制端、清单与本地验收
pig inv desc                                 # 逐台核对实例、端口与模块分布
pig sty check                                # 改过清单后复查本地条件（可加 -p network,ssh）
pig sty deploy --plan                        # 静态预览剧本与目标主机范围
pig sty deploy                               # 四栏 TUI 实时部署 + 自动服务健康验收
pig sty status                               # 日后随时独立复查集群各服务健康状态
```

### `pig sty setup`：把部署前的杂碎活一次收口 {#pig-sty-setup}

`pig sty setup [CONF [IP...]]` 把原来的 `init`、`boot`、`conf` 和本地静态验收严丝合缝地串成一步：

```bash {title="pig sty setup 常用示例"}
pig sty setup rich --pg 19 -m                # rich 模板 + PG 19 + 中国镜像
pig sty setup trio 10.0.0.10 10.0.0.11 10.0.0.12
pig sty setup ha/trio 10.0.0.10,10.0.0.11,10.0.0.12 --plan   # 只读预览
```

背后帮你挡掉了所有容易踩坑的脏活：

- **原子解包与防误覆盖**：全新目录在同文件系统临时目录原子解包；复用已有项目时严格保护既有 `pigsty.yml`、`ansible.cfg` 和 PKI 证书，绝不手抖覆盖生产密码。
- **控制端自举与失败回滚**：自动修好 Debian 缺少 `en_US.UTF-8` 导致 Ansible 崩溃的顽疾，按需装齐 Ansible 与签名软件源（失败自动回滚旧源），并生成 **ECDSA P-384** 免密 SSH 密钥。
- **清单硬校验与克制的停止点**：按连续槽位绑定最多 10 个 IPv4，自动生成高强度随机密码并以 `0600` 落盘，过静态校验和 `ansible-inventory` 解析才放行。**`setup` 会在本地验收完成后刻意停下来**——不把“准备控制机”和“变更目标生产主机”混成一次授权，加 `-o json/yaml` 输出结构化 `local_ready` 与 `next_actions`，人、脚本和 Agent 共用同一套接口。

### `pig sty deploy`：告别满屏盲滚，装完自动验货 {#pig-sty-deploy}

用 `pig sty deploy --plan` 核对好剧本和主机范围后，直接跑 `pig sty deploy`。一跑起来不再是眼花缭乱的原始刷屏，而是 **4 栏 24 步的实时 TUI 进度仪表盘**，下方逐台刷新状态、模块和循环进度：

![pig sty deploy 终端实拍截图：顶部展示 01 Prepare、02 Platform、03 Services、04 PostgreSQL 四栏 24 步实时进度，底部在 Build repo 阶段直接打印实时下载增量 51.2 MiB (+24.4)](pig-deploy-tui.webp)
{caption="pig sty deploy 实景：四栏 24 步实时进度仪表盘，Build repo 阶段每 6 秒打印真实下载增量"}

两个实战里极度舒心的细节：

1. **下包不再“盲猜卡死”**：执行到最耗时的 `Build repo` 时，每 6 秒采样本地仓库目录占用，把 `51.2 MiB (+24.4)` 这样的真实增量直接打在屏幕上；日志详略可用 `-qqq` 到 `-vvvv` 调节，完整原始日志带时间戳保存在 `~/.pig/logs/deploy/`（`0600`）。
2. **装完自动跑一轮协议级验收**：剧本跑完后，PIG 直接从控制机对目标主机并发发起免 SSH、无凭据的健康探测——PG/PgBouncer 测协议握手，Patroni 查 `/patroni` 角色与主库数，Grafana 查 `/api/health`，VictoriaMetrics 查 `/health`，etcd 测端口，OpenBao 查 `/v1/sys/health`，Silo 查 `/minio/health/cluster`——最后交出一张按主机分列的健康表。日后随时敲 `pig sty status` 都能独立复查一遍。

顺带一提，PIG 1.14 还开放了五个模块命令家族（`pig pgsql`、`pig node`、`pig infra`、`pig etcd`、`pig redis`），新增 **59 条**日常运维命令（其中 49 条变更命令均支持 `--plan` 和同款进度条）。PIG 1.14.1 还顺手堵掉了一个极隐蔽的 PITR 大坑：`--xid` 现在严格拒绝前导零——以前要是不小心传了 `--xid 02000`，PostgreSQL 会把它当成八进制，回放到事务 **1024** 就提前停下了。

## 六、其他值得顺带一提的打磨 {#foundation-polish}

除了上面五条主线，v4.7 还有五块扎实的基础打磨：

- **`lego` 取代 Certbot 签公网证书**：甩掉整套 Python/Certbot 依赖，全面换用单二进制 Go 客户端 **`lego` v5+**（5.10.3），支持 HTTP-01 与多域名 SAN，默认 **`ec384`** 曲线；`/etc/nginx/link-cert` 持锁换证并确认新 worker 拉起，失败自动回滚；`lego.timer` 每日两次巡检续期，切完自动停用旧 Certbot 定时器并兼容旧配置字段。
- **PGSQL（512 项）与 INFRA（102 项）软件包全面刷新**：Grafana **13.4.0**、VictoriaMetrics **1.158.0**、VictoriaLogs **1.56.0**、etcd **3.7.4 / 3.7.5**、OpenBao **2.7.3**、Vector **0.64.0**、DuckDB **2.0.1**、Valkey **9.2.2** 悉数升至最新稳定版，并新增 `lego`、`obi`（OpenTelemetry eBPF 探针）、`mcp-grafana`、`syft`（SBOM）、`squawk`（PG 迁移 lint）、`wg` 等 26 个实用包；pgRouting、MobilityDB、PGroonga、Omnigres、PL/Ruby 等重依赖扩展移出默认包组，改为按需点名安装。
- **时间点恢复（PITR）真正闭环**：`pgsql-pitr.yml` 先锁定备份集与目标时间线、校验十进制 XID/LSN；回放完读取 `/pg/tmp/recovery.log` 确认确实抵达目标，再核对 Patroni `/primary` 200 与 SQL 可写才交接（未达目标则停在维护态）。新增 `pg_pitr.replica`（`preserve` / `delta` / `basebackup`）支持新主一次增备后各从库并行 delta 还原；共享 S3/Silo 仓库的新集群自动为从库配好 `restore_command`，从库离线一夜也能直接从归档补齐 WAL。
- **可观测性全量刷新（Grafana 13.4）**：全部 **68 套** Grafana 仪表盘逐一适配 Grafana 13.4 及 Mimus/Greenplum 内核，修正日志事件时间 `_time`、实际块大小 I/O 与 PG 16–19 缓冲区/检查点/锁等待指标；Victoria 规则更新至 **791 条记录规则 + 81 条告警**；`dbuser_monitor` 默认关闭 `pg_stat_statements.track`，不再挤占 `pg_query` 的 128 个名额。

![Pigsty v4.7.0 线上演示站 demo.pigsty.cc 的 Grafana 13.4 PGSQL Instance 实时监控面板：展示运行在 PostgreSQL 19.0（Version 190000）上的三节点高可用集群 pg-pgsty、Patroni 40106 与各数据库实时请求速率](grafana13-pg19.webp)
{caption="线上演示站 demo.pigsty.cc 实景：Pigsty v4.7.0 的 Grafana 13.4 面板实时监控三节点 PG 19.0（Version 190000）高可用集群"}

- **应用模板、瘦身离线包与全平台实机验收**：新增 **Keycloak 26.8.2** 单节点模板，Supabase 升至自建版 **0.8.6**（新装改用 `supabase_vault` 取代已弃用的 `pgsodium` 并收紧权限），Dify 升至 **1.20.0**，JumpServer 升至 **5.2.1**。得益于精简默认包组与 SOW 仓库裁剪，14 份 PG 18 离线包瘦身至 **1.48–1.72 GiB**（SHA-256 校验）。发布前在 7 种 OS × 双架构共 **14 台主库**上各写入 512 笔事务（合计 **7,168 笔**），逐台完成 pgBackRest 增量备份与具名恢复点 PITR 精确截断验证，全部过关。

## 升级注意事项 {#upgrade-notes}

> [!WARNING] 从 v4.6 升级到 v4.7 前的六处注意
> 完整对照表见 [**v4.7.0 升级说明**](https://pigsty.cc/docs/about/release/#v470-upgrade)：
>
> 1. **原生 PG 14 仓库已退役**：存量集群升级 Pigsty 前，务必在清单中显式保留原来的 `pg_version`。
> 2. **管理员 SSH 互信默认关闭**：依赖节点管理员互信的存量自动化脚本，请显式设置 `node_admin_ssh_exchange: true`；已有 RSA 密钥和已授权公钥不会被撤销。
> 3. **公网证书切到 `lego`**：旧配置中的 `certbot_sign` 与门户 `certbot` 保持兼容，但旧命令行选项不会自动传给 `lego`，新配置建议使用 `acme` / `acme_sign` / `acme_curve`。
> 4. **TDE 内核切 `checksum-page=n` 后先做全备**：Mimus、Percona TDE 与 AgensGraph 切换该配置后，请先在主库执行一次 `/pg/bin/pg-backup full` 建立新备份链。
> 5. **跨大版本扩展多看一眼升级脚本**：Citus `14.3-1 → 15.0-1` 缺少直接 SQL 升级脚本；VectorChord `1.3.0 → 1.5.0` 需先经 `1.4.0` 过渡；TimescaleDB `2.32.2+` 要求 PG 小版本至少为 `16.16`、`17.12` 或 `18.7`。
> 6. **Silo 升级前先停 `mcli mirror`**：分布式 Silo 不支持跨版本逐节点滚动，需停旧起新统一切换；因同名前缀子键修复后历史被遮蔽对象可能首次进入生命周期扫描，升级前请先过一遍 [**Silo 20261216 升级检查清单**](https://silo.pgsty.com/zh/release/silo/20261216/#upgrade)。

## 获取 Pigsty v4.7 {#get-pigsty}

在全新 Linux 节点上，最推荐用 **PIG 1.14** 一路跑完（中国大陆用户给 `pig sty setup` 加 `-m` 走国内镜像）；经典脚本安装方式同样保留（国内镜像将 `repo.pigsty.io` 换为 `repo.pigsty.cc`）：

```bash {tab="PIG 1.14（推荐）" group="pigsty-install" value="pig" title="全新 Linux 节点快速安装"}
curl -fsSL https://repo.pigsty.io/pig | bash
pig sty setup                  # 准备 v4.7.0 项目、控制端与清单（尝鲜 PG 19 用 pig sty setup pg19）
pig sty deploy                 # 四栏 TUI 实时部署 + 自动服务健康验收
```

```bash {tab="经典脚本安装" value="classic" title="经典引导脚本"}
curl -fsSL https://repo.pigsty.io/get | bash -s v4.7.0
cd ~/pigsty && ./configure -g && ./deploy.yml    # 尝鲜 PG 19 加 -c pg19
```

内网离线交付可直接从 [**GitHub Release**](https://github.com/pgsty/pigsty/releases/tag/v4.7.0) 或 [**国内镜像**](https://pigsty.cc/docs/setup/offline/) 获取源码包、平台离线包与 `SHA256SUMS`，先跑 `sha256sum --check --ignore-missing SHA256SUMS` 确认校验通过后再部署。

## 写在最后 {#closing}

做发行版，大部分功夫都花在用户平时看不见的地方：改头文件、提上百个上游 PR、抠分布式存储的边界一致性、把默认安全策略一点点收紧、把三十册老文档一册不少地归档留存。可也正是这些枯燥的地基打实了，一个全新的大版本才算真正走进全盛状态。

**为 PostgreSQL 19 时代，打好地基。PostgreSQL 19，全面就绪。**

> [!IMPORTANT] 关于 4.x 收官与 5.x 系统支持范围的说明
> **BTW**：v4.7 会是 **4.x 系列的最后一个版本**，也是我们继续支持 **EL 8 / EL 9 / Debian 12 / Ubuntu 22.04 / Ubuntu 24.04** 的最后一个版本。出于安全基线（后量子密码支持）与维护精力考虑，接下来的 **5.x 开源版本**将只提供 **EL 10 / Debian 13 / Ubuntu 26.04** 三系最新小版本的支持。
