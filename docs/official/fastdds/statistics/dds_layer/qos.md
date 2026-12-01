# 13.1.3. Statistics recommended QoS

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/qos.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="statistics-recommended-qos"></a>
<a id="statistics-qos"></a>

Although the statistics DataWriters can be enabled using any valid QoS profile, the recommended profile is presented below. Also, the DataReaders created by the user to receive the data being published by the statistics DataWriters can use any compatible QoS profile. However, a recommended DataReader QoS profile is also provided.

<a id="statistics-datawriter-recommended-qos"></a>
<a id="statistics-datawriter-qos"></a>

## 13.1.3.1. Statistics DataWriter recommended QoS

The following table shows the recommended [`DataWriterQos`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/datawriterqos.html#_CPPv4N8eprosima7fastdds3dds13DataWriterQosE) profile for enabling the statistics DataWriters. This profile enables the `pull mode` [operating mode](../../property_policies/non_consolidated_qos.md) on the statistics DataWriters. This entails that the DataWriters will only send information upon the reception of acknack submessages sent by the monitoring DataReader. This QoS profile is always used when the statistics DataWriters are [auto-enabled](domainParticipant.md). The recommended profile can be accessed through the constant [`STATISTICS_DATAWRITER_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/datawriter_qos.html#_CPPv4N8eprosima7fastdds10statistics3dds25STATISTICS_DATAWRITER_QOSE).

| Qos Policy | Value |
|---|---|
| [`ReliabilityQosPolicyKind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKindE) | [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE) |
| [`DurabilityQosPolicyKind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/durabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds23DurabilityQosPolicyKindE) | [`TRANSIENT_LOCAL_DURABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/durabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds23DurabilityQosPolicyKind30TRANSIENT_LOCAL_DURABILITY_QOSE) |
| [`PublishModeQosPolicyKind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/publishmodeqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24PublishModeQosPolicyKindE) | [`ASYNCHRONOUS_PUBLISH_MODE`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/publishmodeqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24PublishModeQosPolicyKind25ASYNCHRONOUS_PUBLISH_MODEE) |
| [`flow_controller_name`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/publishmodeqospolicy.html#_CPPv4N8eprosima7fastdds3dds20PublishModeQosPolicy20flow_controller_nameE) | [`FASTDDS_STATISTICS_FLOW_CONTROLLER_DEFAULT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerDescriptor.html#_CPPv4N8eprosima7fastdds4rtps42FASTDDS_STATISTICS_FLOW_CONTROLLER_DEFAULTE) |
| [`HistoryQosPolicyKind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/historyqospolicykind.html#_CPPv4N8eprosima7fastdds3dds20HistoryQosPolicyKindE) | [`KEEP_LAST_HISTORY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/historyqospolicykind.html#_CPPv4N8eprosima7fastdds3dds20HistoryQosPolicyKind21KEEP_LAST_HISTORY_QOSE) |
| [`history_depth`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/durabilityserviceqospolicy.html#_CPPv4N8eprosima7fastdds3dds26DurabilityServiceQosPolicy13history_depthE) | 10 |
| [`PropertyPolicyQos`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/propertypolicyqos.html#_CPPv4N8eprosima7fastdds3dds17PropertyPolicyQosE) name = value | `"fastdds.push_mode"` = `"false"` |

<a id="statistics-datareader-recommended-qos"></a>
<a id="statistics-datareader-qos"></a>

## 13.1.3.2. Statistics DataReader recommended QoS

The following table shows the recommended [`DataReaderQos`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQosE) profile for creating the monitoring DataReaders. The recommended profile can be accessed through constant [`STATISTICS_DATAREADER_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/datareader_qos.html#_CPPv4N8eprosima7fastdds10statistics3dds25STATISTICS_DATAREADER_QOSE).

| Qos Policy | Value |
|---|---|
| [`ReliabilityQosPolicyKind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKindE) | [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE) |
| [`DurabilityQosPolicyKind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/durabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds23DurabilityQosPolicyKindE) | [`TRANSIENT_LOCAL_DURABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/durabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds23DurabilityQosPolicyKind30TRANSIENT_LOCAL_DURABILITY_QOSE) |
| [`HistoryQosPolicyKind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/historyqospolicykind.html#_CPPv4N8eprosima7fastdds3dds20HistoryQosPolicyKindE) | [`KEEP_LAST_HISTORY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/historyqospolicykind.html#_CPPv4N8eprosima7fastdds3dds20HistoryQosPolicyKind21KEEP_LAST_HISTORY_QOSE) |
| [`history_depth`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/durabilityserviceqospolicy.html#_CPPv4N8eprosima7fastdds3dds26DurabilityServiceQosPolicy13history_depthE) | 100 |
| [`MemoryManagementPolicy`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/resources/MemoryManagementPolicy.html#_CPPv4N8eprosima7fastdds4rtps22MemoryManagementPolicyE) | [`PREALLOCATED_WITH_REALLOC_MEMORY_MODE`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/resources/MemoryManagementPolicy.html#_CPPv4N8eprosima7fastdds4rtps22MemoryManagementPolicy37PREALLOCATED_WITH_REALLOC_MEMORY_MODEE) |
