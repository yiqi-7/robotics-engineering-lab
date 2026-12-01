# Fast DDS 官方文档直达清单

> 一页打开全部要看的页面，**按顺序点即可**，不需要自己在文档树里翻。
> 全部链接均已验证可访问（HTTP 200）。当前 `latest` 对应 **3.6.2 / 3.7.0.1 Pro**。
>
> **不想逐页点官网**：全部讲解页（不含 API 参考）已抓成本地快照，见 [`../official/fastdds/README.md`](../official/fastdds/README.md)，可完全离线阅读。官网仍是权威来源。

**固定版本**：把链接里的 `latest` 换成具体版本号（例如 `3.6.2`），避免以后文档更新导致界面和内容对不上。
- 学习地图（含"怎么练"和验收标准）：[`FASTDDS_LEARNING_MAP.md`](FASTDDS_LEARNING_MAP.md)
- 教程 01：[`01-fastdds.md`](../tutorials/01-fastdds.md)

---

## 动手前的唯一入口

**官方 HelloWorld 示例**（照着抄最省事，A 档所有实验的起点）

- https://fast-dds.docs.eprosima.com/en/latest/fastdds/getting_started/simple_app/simple_app.html

安装手册：

- Windows：https://fast-dds.docs.eprosima.com/en/latest/installation/binaries/binaries_windows.html
- Linux：https://fast-dds.docs.eprosima.com/en/latest/installation/binaries/binaries_linux.html

---

## A 档：必须深入（按顺序读）

### A1. Domain / Topic / Type / QoS 四条件

1. **Domain 和参与者**
   https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html
2. **Topic**
   https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topic/topic.html
3. **数据类型的定义（Type）**
   https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/typeSupport/typeSupport.html
4. **QoS 策略全表**（只查 Reliability、History、ResourceLimits、Deadline 四条，不用通读）
   https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html
5. **状态（匹配失败看这里）**
   https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/status/status.html

### A2. 发现流程

6. **SIMPLE 发现协议**（默认机制，SPDP/SEDP 就在这页）
   https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/simple.html
7. **发现回调**（`on_publication_matched` 在这）
   https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/disc_callbacks.html
8. **日志配置**（做实验时开这个分类）
   https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html

### A3. 写入路径与历史缓存

9. **发布数据**
   https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/publisher/dataWriter/publishingData.html
10. **读取数据**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/subscriber/dataReader/readingData.html
11. **SampleInfo**（区分"被覆盖丢"和"被资源限制拒"）
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/subscriber/sampleInfo/sampleInfo.html

### A4. 匹配失败诊断

12. **排障总入口**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/troubleshooting/troubleshooting.html
13. **环境变量**（调 QoS / 日志的开关）
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/env_vars/env_vars.html
14. **统计模块**（延迟、丢包等指标）
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/statistics.html

### A5. 序列化 / IDL / CDR

15. **代码生成 fastddsgen**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/fastddsgen/fastddsgen.html
16. **类型一致性策略**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.html
17. **XTypes 类型发现**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/xtypes/discovery_matching.html

---

## B 档：经典够用（会配、会判断、会选型即可）

18. **STATIC 发现**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/static.html
19. **共享内存传输**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html
20. **数据共享（零拷贝，和 SHM 不是一回事）**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html
21. **进程内交付**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/intraprocess.html
22. **XML Profile 总览**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/xml_configuration.html
23. **XML 完整示例**（照着改最快）
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/example.html
24. **网卡接口配置**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html
25. **网卡白名单**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/whitelist.html
26. **监听地址（多网卡绑端口用）**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html

---

## C 档：知道边界（先能说清它做什么、什么时候需要看）

27. **RTPS 层**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/rtps_layer/rtps_layer.html
28. **Discovery Server**（什么时候该从 SIMPLE 换过去）
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/discovery_server.html
29. **传输层总览**
    https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport.html

---

## 读法

| 档位 | 做到这里就够 | 不要做 |
|---|---|---|
| A | 能解释 + 能实现最小版本 + 能排障 + 能给出量化结论 | 通读官方 API Reference |
| B | 会配 + 做过一次对比实验 + 知道适用边界 | 背配置项全部默认值 |
| C | 能说清它解决什么问题 + 知道什么时候升级为 B/A | 源码级阅读、逐字段解析 |

**升级规则**：当某个 C 档内容成为当前项目的瓶颈或故障来源时升级为 B 档；当它直接影响系统正确性或性能指标时升级为 A 档。**升级时再补文档，不要提前预支。**
