# Fast DDS 学习地图：A/B/C 每一项去哪读、怎么练、留什么证据

> 这份文档解决一个具体问题：教程里的「A 必须深入 / B 经典够用 / C 知道边界」是**我们按工程重要性做的判断**，官方文档不会这样组织。没有这张地图，你只知道"要学什么"，不知道"打开哪个页面、跑什么命令、留下什么东西才算学完"。

> **只想快速点开官方页面**：见 [`FASTDDS_DOC_LINKS.md`](FASTDDS_DOC_LINKS.md)，一页列全 29 个链接，按 A→B→C 顺序编号，直接点。

> **想离线阅读**：全部讲解页（含安装和 HelloWorld，不含 API 参考）已抓成本地快照，见 [`../official/fastdds/README.md`](../official/fastdds/README.md)。

## 0. 怎么用这张地图

每个条目固定四栏：

| 栏位 | 含义 |
|---|---|
| **去哪读** | 官方文档的具体页面（已验证可访问），不是让你通读 |
| **怎么练** | 一个能产生证据的动作，而不是"看一遍" |
| **验收** | 可检查的完成标准 |
| **停在哪** | 到什么程度就够，避免无限下钻 |

**读法**：A 档按顺序做；B 档做"怎么练"里的一个实验就够；C 档只做"怎么练"里的官方示例 + 一次边界确认。

工具准备（能跑通一次真实 pub/sub，后面所有实验才有意义）：

- 官方入门示例：[Writing a simple C++ publisher and subscriber application](https://fast-dds.docs.eprosima.com/en/latest/fastdds/getting_started/simple_app/simple_app.html)
- 安装手册：Windows 见 [Windows installation from binaries](https://fast-dds.docs.eprosima.com/en/latest/installation/binaries/binaries_windows.html)，Linux 见 [Linux installation from binaries](https://fast-dds.docs.eprosima.com/en/latest/installation/binaries/binaries_linux.html)

> 说明：本仓库的 `fastdds_pubsub_demo` 是**不依赖 SDK 的消息模型**，用来先建立直觉；`cdr_idl_demo` 是**真实 CDR 字节规则**的实现，可以独立验证序列化。二者都不等于真实 DDS 通信，真实通信必须用上面的官方示例。

---

## 1. A 档：必须深入

### A1. Domain / Topic / Type / QoS 四条件

**去哪读**

- Domain 与参与者：[Domain and DomainParticipant](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html)
- Topic 与类型：[Topic](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topic/topic.html)、[Definition of data types](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/typeSupport/typeSupport.html)
- QoS 策略全表：[Standard QoS Policies](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html)
- 匹配状态：[Status](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/status/status.html)（重点看 `IncompatibleQosStatus`、`PublicationMatchedStatus`、`SubscriptionMatchedStatus`）

**怎么练**

写一个 pub + 一个 sub，分别只改一个变量：Domain ID / Topic 名 / Type 名 / 可靠性 QoS。每次记录"收不到"还是"收到但错"。四组都要跑。

**验收**

- [ ] 能说清四条件是**与**关系，并解释为什么排障要按 Domain → Topic → Type → QoS 顺序查
- [ ] 四组失败各有一次可复现的记录（含实际命令和现象）
- [ ] 能从 `IncompatibleQosStatus` 指出是哪条 QoS 不兼容

**停在哪**：能解释匹配规则 + 能定位不匹配原因即可。不用背 QoS 策略表全部 30 多条。

---

### A2. 发现流程（SPDP / SEDP）

**去哪读**

- 发现总览：[Discovery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/discovery.html)
- 默认的 SIMPLE 协议：[SIMPLE Discovery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/simple.html)
- 匹配的回调证据：[DomainParticipantListener Discovery Callbacks](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/disc_callbacks.html)
- 组播不可用时的工程方案：[Fast DDS over WIFI](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/wifi/initial_peers.html)、[Disabling all Multicast Traffic](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/disabling_multicast.html)

**怎么练**

1. 打开 [Logging Configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html) 里的 `DISCOVERY` 日志分类，跑一次 pub/sub，把发现过程的日志行贴进笔记；
2. 记录**匹配建立耗时**（从启动到 `on_publication_matched` 触发）；
3. 反向实验：先启动 pub 再启动 sub vs 先 sub 再 pub，观察第一条消息是否丢。

**验收**

- [ ] 能画出 SPDP 宣告参与者、SEDP 交换端点信息的流程
- [ ] 有匹配建立耗时实测值，以及"先启动谁"对首条消息的影响结论
- [ ] 能解释为什么"发现是异步的"会导致第一条消息丢

**停在哪**：能说清"双方如何互相找到"、能定位发现失败即可。不用读 RTPS 报文字段定义（那是 C 档）。

---

### A3. 写入路径与历史缓存

**去哪读**

- 发布数据：[Publishing data](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/publisher/dataWriter/publishingData.html)
- 读取数据：[Accessing received data](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/subscriber/dataReader/readingData.html)、[SampleInfo](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/subscriber/sampleInfo/sampleInfo.html)
- `HistoryQosPolicy` 与 `ResourceLimitsQosPolicy`：见 [Standard QoS Policies](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html)

**怎么练**

1. 把 `History` 设成 `KEEP_LAST depth=1`，pub 以 100Hz 发，sub 故意阻塞 1 秒再读，算丢失比例；
2. 改成 `depth=100` 重跑，对比；
3. 用 `SampleInfo` 打印 `sample_state` 和 `rejected_sample_count`，区分"被覆盖"和"被资源限制拒绝"。

**验收**

- [ ] 能画出 `write → 历史缓存 → 序列化 → 传输 → 接收缓存 → 回调` 的完整链路
- [ ] 有 `depth` 与丢失比例的两组数据，能解释 `max_samples` 为什么仍会丢
- [ ] 能区分 `KEEP_LAST` 覆盖丢失和资源限制拒绝丢失（`SampleRejectedStatus`）

**停在哪**：能预测"改哪个参数能减少丢包"即可。

---

### A4. 匹配失败诊断

**去哪读**

- 排障总入口：[Troubleshooting](https://fast-dds.docs.eprosima.com/en/latest/fastdds/troubleshooting/troubleshooting.html)
- 日志模块：[Logging](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/intro.html)、[Log Entry Specification](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_spec.html)、[Filters](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_filtering.html)
- 环境变量调参：[Environment variables](https://fast-dds.docs.eprosima.com/en/latest/fastdds/env_vars/env_vars.html)
- 统计指标：[Statistics Module](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/statistics.html)

**怎么练**

建一张自己的排障表，列固定为：`现象 | 假设 | 验证命令/日志 | 实际结果 | 结论`。至少填 5 行，覆盖：收不到、收得到但错、只收到最后几条、延迟升高、内存持续涨。

**验收**

- [ ] 排障表每行都有"验证命令"和"实际结果"，不是只有猜测
- [ ] 至少一次是靠**日志分类**而不是靠猜定位到问题
- [ ] 能解释"完全收不到"要先二分（没匹配 vs 匹配后丢数据）

**停在哪**：能独立定位 4 类常见故障即可。

---

### A5. 序列化与 Type 一致性（IDL / CDR）

**去哪读**

- 类型定义与 TypeSupport：[Definition of data types](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/typeSupport/typeSupport.html)
- 代码生成：[Fast DDS-Gen for data types source code generation](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/fastddsgen/fastddsgen.html)
- 类型一致性策略：[TypeConsistencyEnforcementQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.html)
- XTypes 的类型发现：[Remote Data Types Discovery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xtypes/discovery_matching.html)

**怎么练**

1. 运行本仓库 `cdr_idl_demo`，看懂打印的十六进制字节和字段偏移；
2. 自己在 `cdr_idl_demo.cpp` 里加一个字段，观察偏移怎么变；
3. 用 `fastddsgen` 从一份 `.idl` 生成类型，改 `.idl` 的字段顺序再生成一次，对比生成代码里的序列化顺序。

**验收**

- [ ] 能手算 `struct { uint32 id; double x; string label; double y; }` 的每个字段偏移和总长度
- [ ] 能解释"字段顺序变了但类型名没变"为什么不会报错，且能指出具体错在哪几个字节
- [ ] 能说明同一份 IDL 生成是硬规则，以及契约测试（固定样本字节比对）怎么防回归

**停在哪**：能算偏移、能复现静默错位、能说清防御手段即可。不用深挖 CDR 规范的每个附录。

---

## 2. B 档：经典够用（会配、会判断、会选型即可）

### B1. 静态发现

**去哪读**：[STATIC Discovery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/static.html)

**怎么练**：写一份静态发现配置（XML 或代码），固定双方 locator 和 endpoint，不依赖组播，让两端成功匹配。

**验收**：能说清"什么场景必须用静态发现"（跨网段、组播被禁、大规模固定拓扑），并给出一份可用配置。

**停在哪**：配置能跑通 + 知道适用边界就够。不读协议实现。

---

### B2. 共享内存配置

**去哪读**

- [Shared Memory Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html)
- [Data-sharing delivery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html)（进程内零拷贝，和共享内存不是一回事，别混）
- [Intra-process delivery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/intraprocess.html)

**怎么练**：同机 pub/sub，对比启用/禁用共享内存时的吞吐和延迟；同时故意配错共享内存段大小，观察是否回退到 UDP 且不报错。

**验收**

- [ ] 能区分**进程内交付 / 数据共享 / 共享内存传输**三者差别和各自适用场景
- [ ] 能解释"配置错误会静默回退 UDP"以及怎么发现回退了（看传输层日志）
- [ ] 有同机共享内存 vs UDP 的至少一组延迟/吞吐数据

**停在哪**：知道怎么配、什么时候用、坏了怎么看日志。不读传输插件源码。

---

### B3. XML Profile

**去哪读**

- [XML profiles 总览](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/xml_configuration.html)
- [DomainParticipant profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipant.html)、[DataWriter](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datawriter.html)、[DataReader](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datareader.html)、[Transport descriptors](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/transports.html)
- [完整示例](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/example.html)

**怎么练**：把教程里的 pub/sub 的 QoS 从代码搬到一份 XML profile，验证行为完全一致。

**验收**：能说清 XML profile 与代码配置二选一还是可叠加、profile_id 怎么匹配，以及为什么"配置外置"更适合团队协作。

**停在哪**：能读懂官方 example 并改出自己的一份即可。

---

### B4. 多网卡绑定

**去哪读**

- [Interfaces configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html)
- [Interface Whitelist](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/whitelist.html)
- [Listening Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html)

**怎么练**：在多网卡机器上（或用虚拟网卡）限制只走某个接口，验证发现和数据都走指定网卡。

**验收**：能指出"默认会走哪块网卡""白名单配错的现象是什么"。

**停在哪**：会配白名单 + 会用 `ipconfig`/日志确认走对了网卡。

---

## 3. C 档：知道边界（先能说清它做什么、什么时候需要看）

### C1. RTPS 报文格式

**去哪读**：[RTPS Layer](https://fast-dds.docs.eprosima.com/en/latest/fastdds/rtps_layer/rtps_layer.html)

**怎么练**：用 Wireshark 抓一次 DDS 流量，能在包里指出 RTPS 头、消息子类型、Payload 的大致位置。

**验收**：能说清"RTPS 是 DDS 的线缆级实现，UDP 之上跑"，以及为什么跨厂商 DDS 能互通。

**停在哪**：能在抓包里指认结构即可。不用背字段偏移表。

### C2. 发现协议的字段级实现

**去哪读**：[Discovery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/discovery.html) 下的 [Discovery Server](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/discovery_server.html)

**怎么练**：读一遍 Discovery Server 的**使用场景和配置方式**，知道它解决什么问题（大规模组播不可用时的集中式发现）。

**验收**：能回答"什么时候该从 SIMPLE 换成 Discovery Server"。

**停在哪**：知道存在、知道何时用。遇到大规模部署问题再深入。

### C3. 传输插件内部线程模型

**去哪读**：[Transport Layer](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport.html)、[ThreadSettings（RTPS 层）](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/ThreadSettings.html)

**怎么练**：**不做实验**。只记录：收发各由哪些线程驱动、异步发布和同步发布的区别。

**验收**：能回答"回调在哪个线程执行、能不能在里面做耗时操作"。

**停在哪**：只到"能提出正确问题"的程度。出现 CPU 抢占或优先级问题再回来看。

---

## 4. 停止线速查

| 档位 | 做到这里就够 | 不要做 |
|---|---|---|
| A | 能解释 + 能实现最小版本 + 能排障 + 能给出量化结论 | 通读官方 API Reference |
| B | 会配 + 做过一次对比实验 + 知道适用边界 | 背配置项全部默认值 |
| C | 能说清它解决什么问题 + 知道什么时候升级为 B/A | 源码级阅读、逐字段解析 |

**升级规则**：当某个 C 档内容成为你当前项目的瓶颈或故障来源时，把它升级为 B 档；当它直接影响系统正确性或性能指标时，升级为 A 档。**升级时再补文档，不要提前预支。**

---

## 5. 资料优先级

1. **官方文档**（本表所有链接）—— 唯一事实来源；
2. **源码** —— 只在 A 档某一项需要确认实现细节时定点读，不通读；
3. **博客/视频** —— 只用来帮你第一次跑通，不作为知识依据；
4. **RTPS 规范原文（[RTI Connext DDS RTPS](https://www.omg.org/spec/DDS/1.4/) 等）** —— C 档阶段知道存在即可。

> 官方文档版本会变（当前 `latest` 对应 3.6.2 / 3.7.0.1 Pro）。如果你固定使用某个版本，把本表链接里的 `latest` 换成具体版本号，避免看到不同版本的界面而困惑。
