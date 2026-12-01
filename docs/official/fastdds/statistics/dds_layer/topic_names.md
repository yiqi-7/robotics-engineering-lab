# 13.1.1. Statistics Topic names

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/topic_names.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="statistics-topic-names"></a>
<a id="id1"></a>

Data collected by the *Fast DDS Statistics module* is published in one of the topics listed below. In order to simplify its use, the API provides aliases for the different statistics topics (see Statistics topic names). The following table shows the correlation between the topic name and the corresponding alias.

| **Topic name** | **Alias** |
|---|---|
| `_fastdds_statistics_history2history_latency` | [`HISTORY_LATENCY_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics21HISTORY_LATENCY_TOPICE) |
| `_fastdds_statistics_network_latency` | [`NETWORK_LATENCY_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics21NETWORK_LATENCY_TOPICE) |
| `_fastdds_statistics_publication_throughput` | [`PUBLICATION_THROUGHPUT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics28PUBLICATION_THROUGHPUT_TOPICE) |
| `_fastdds_statistics_subscription_throughput` | [`SUBSCRIPTION_THROUGHPUT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics29SUBSCRIPTION_THROUGHPUT_TOPICE) |
| `_fastdds_statistics_rtps_sent` | [`RTPS_SENT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics15RTPS_SENT_TOPICE) |
| `_fastdds_statistics_rtps_lost` | [`RTPS_LOST_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics15RTPS_LOST_TOPICE) |
| `_fastdds_statistics_heartbeat_count` | [`HEARTBEAT_COUNT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics21HEARTBEAT_COUNT_TOPICE) |
| `_fastdds_statistics_acknack_count` | [`ACKNACK_COUNT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics19ACKNACK_COUNT_TOPICE) |
| `_fastdds_statistics_nackfrag_count` | [`NACKFRAG_COUNT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics20NACKFRAG_COUNT_TOPICE) |
| `_fastdds_statistics_gap_count` | [`GAP_COUNT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics15GAP_COUNT_TOPICE) |
| `_fastdds_statistics_data_count` | [`DATA_COUNT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics16DATA_COUNT_TOPICE) |
| `_fastdds_statistics_resent_datas` | [`RESENT_DATAS_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics18RESENT_DATAS_TOPICE) |
| `_fastdds_statistics_sample_datas` | [`SAMPLE_DATAS_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics18SAMPLE_DATAS_TOPICE) |
| `_fastdds_statistics_pdp_packets` | [`PDP_PACKETS_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics17PDP_PACKETS_TOPICE) |
| `_fastdds_statistics_edp_packets` | [`EDP_PACKETS_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics17EDP_PACKETS_TOPICE) |
| `_fastdds_statistics_discovered_entity` | [`DISCOVERY_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics15DISCOVERY_TOPICE) |
| `_fastdds_statistics_physical_data` | [`PHYSICAL_DATA_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics19PHYSICAL_DATA_TOPICE) |

<a id="history-latency-topic"></a>

## 13.1.1.1. [`HISTORY_LATENCY_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics21HISTORY_LATENCY_TOPICE)

The `_fastdds_statistics_history2history_latency` statistics topic collects data related with the latency between any two matched endpoints. This measurement provides information about the DDS overall latency independent of the user’s application overhead. Specifically, the measured latency corresponds to the time spent between the instant when the sample is written to the DataWriter’s history and the time when the sample is added to the DataReader’s history and the notification is issued to the corresponding user’s callback.

<a id="network-latency-topic"></a>

## 13.1.1.2. [`NETWORK_LATENCY_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics21NETWORK_LATENCY_TOPICE)

The `_fastdds_statistics_network_latency` statistics topic collects data related with the network latency (expressed in *ns*) between any two communicating locators. This measurement provides information about the transport layer latency. The measured latency corresponds to the time spent between the message being written until the message being received in the `MessageReceiver`.

Important

In the case of [TCP Transport](../../transport/tcp/tcp.md), the reported latency also includes the time spent on the datagram’s CRC related operations. Mind that is possible to disable CRC operations when defining the [TCPTransportDescriptor](../../transport/tcp/tcp.md).

<a id="publication-throughput-topic"></a>

## 13.1.1.3. [`PUBLICATION_THROUGHPUT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics28PUBLICATION_THROUGHPUT_TOPICE)

The `_fastdds_statistics_publication_throughput` statistics topic collects the amount of data (expressed in *B/s*) that is being sent by each DataWriter. This measurement provides information about the publication’s throughput.

<a id="subscription-throughput-topic"></a>

## 13.1.1.4. [`SUBSCRIPTION_THROUGHPUT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics29SUBSCRIPTION_THROUGHPUT_TOPICE)

The `_fastdds_statistics_subscription_throughput` statistics topic collects the amount of data (expressed in *B/s*) that is being received by each DataReader. This measurement provides information about the subscription’s throughput.

<a id="rtps-sent-topic"></a>

## 13.1.1.5. [`RTPS_SENT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics15RTPS_SENT_TOPICE)

The `_fastdds_statistics_rtps_sent` statistics topic collects the number of RTPS packets and bytes that are being sent from each DDS entity to each locator.

<a id="rtps-lost-topic"></a>

## 13.1.1.6. [`RTPS_LOST_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics15RTPS_LOST_TOPICE)

The `_fastdds_statistics_rtps_lost` statistics topic collects the number of RTPS packets and bytes that are being lost in the transport layer (dropped somewhere in between) in the communication between each DDS entity and locator.

<a id="heartbeat-count-topic"></a>

## 13.1.1.7. [`HEARTBEAT_COUNT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics21HEARTBEAT_COUNT_TOPICE)

The `_fastdds_statistics_heartbeat_count` statistics topic collects the number of heartbeat messages sent by each user’s DataWriter. This topic does not apply to builtin (related to [Discovery](../../discovery/discovery.md)) and statistics DataWriters. Heartbeat messages are only sent if the [ReliabilityQosPolicy](../../dds_layer/core/policy/standardQosPolicies.md) is set to [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE). These messages report the DataWriter’s status.

<a id="acknack-count-topic"></a>

## 13.1.1.8. [`ACKNACK_COUNT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics19ACKNACK_COUNT_TOPICE)

The `_fastdds_statistics_acknack_count` statistics topic collects the number of acknack messages sent by each user’s DataReader. This topic does not apply to builtin DataReaders (related to [Discovery](../../discovery/discovery.md)). Acknack messages are only sent if the [ReliabilityQosPolicy](../../dds_layer/core/policy/standardQosPolicies.md) is set to [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE). These messages report the DataReader’s status.

<a id="nackfrag-count-topic"></a>

## 13.1.1.9. [`NACKFRAG_COUNT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics20NACKFRAG_COUNT_TOPICE)

The `_fastdds_statistics_nackfrag_count` statistics topic collects the number of nackfrag messages sent by each user’s DataReader. This topic does not apply to builtin DataReaders (related to [Discovery](../../discovery/discovery.md)). Nackfrag messages are only sent if the [ReliabilityQosPolicy](../../dds_layer/core/policy/standardQosPolicies.md) is set to [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE). These messages report the data fragments that have not been received yet by the DataReader.

<a id="gap-count-topic"></a>

## 13.1.1.10. [`GAP_COUNT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics15GAP_COUNT_TOPICE)

The `_fastdds_statistics_gap_count` statistics topic collects the number of gap messages sent by each user’s DataWriter. This topic does not apply to builtin (related to [Discovery](../../discovery/discovery.md)) and statistics DataWriters. Gap messages are only sent if the [ReliabilityQosPolicy](../../dds_layer/core/policy/standardQosPolicies.md) is set to [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE). These messages report that some specific samples are not relevant to a specific DataReader.

<a id="data-count-topic"></a>

## 13.1.1.11. [`DATA_COUNT_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics16DATA_COUNT_TOPICE)

The `_fastdds_statistics_data_count` statistics topic collects the total number of user’s data messages and data fragments (in case that the message size is large enough to require RTPS fragmentation) that have been sent by each user’s DataWriter. This topic does not apply to builtin (related to [Discovery](../../discovery/discovery.md)) and statistics DataWriters.

<a id="resent-datas-topic"></a>

## 13.1.1.12. [`RESENT_DATAS_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics18RESENT_DATAS_TOPICE)

The `_fastdds_statistics_resent_data` statistics topic collects the total number of user’s data messages and data fragments (in case that the message size is large enough to require RTPS fragmentation) that have been necessary to resend by each user’s DataWriter. This topic does not apply to builtin (related to [Discovery](../../discovery/discovery.md)) and statistics DataWriters.

<a id="sample-datas-topic"></a>

## 13.1.1.13. [`SAMPLE_DATAS_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics18SAMPLE_DATAS_TOPICE)

The `_fastdds_statistics_sample_datas` statistics topic collects the number of user’s data messages (or data fragments in case that the message size is large enough to require RTPS fragmentation) that have been sent by the user’s DataWriter to completely deliver a single sample. This topic does not apply to builtin (related to [Discovery](../../discovery/discovery.md)) and statistics DataWriters.

<a id="pdp-packets-topic"></a>

## 13.1.1.14. [`PDP_PACKETS_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics17PDP_PACKETS_TOPICE)

The `_fastdds_statistics_pdp_packets` statistics topic collects the number of PDP discovery traffic RTPS packets transmitted by each DDS [`DomainParticipant`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE). PDP packets are the data messages exchanged during the PDP discovery phase (see [Discovery phases](../../discovery/discovery.md) for more information).

<a id="edp-packets-topic"></a>

## 13.1.1.15. [`EDP_PACKETS_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics17EDP_PACKETS_TOPICE)

The `_fastdds_statistics_edp_packets` statistics topic collects the number of EDP discovery traffic RTPS packets transmitted by each DDS [`DomainParticipant`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE). EDP packets are the data messages exchanged during the EDP discovery phase (see [Discovery phases](../../discovery/discovery.md) for more information).

<a id="discovery-topic"></a>
<a id="statistics-topic-names-discovery"></a>

## 13.1.1.16. [`DISCOVERY_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics15DISCOVERY_TOPICE)

The `_fastdds_statistics_discovered_entity` statistics topic reports the time when each local [`DomainParticipant`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE) discovers any remote DDS entity (with the exception of those DDS entities related with the *Fast DDS Statistics module*). This topic also carries the [`PHYSICAL_DATA_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics19PHYSICAL_DATA_TOPICE) information for the case of discovered [`DomainParticipant`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE); if the discovered entity is either a [`DataReader`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#_CPPv4N8eprosima7fastdds3dds10DataReaderE) or [`DataWriter`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/datawriter.html#_CPPv4N8eprosima7fastdds3dds10DataWriterE), then the physical information is empty (see [Physical Data in Discovery Information](../../property_policies/non_consolidated_qos.md) for more information about how to configure the physical data conveyed on the discovery messages).

<a id="physical-data-topic"></a>
<a id="statistics-topic-names-physical"></a>

## 13.1.1.17. [`PHYSICAL_DATA_TOPIC`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/statistics/topic_names.html#_CPPv4N8eprosima7fastdds10statistics19PHYSICAL_DATA_TOPICE)

The `_fastdds_statistics_physical_data` statistics topic reports the host, user and process where the *Fast DDS Statistics module* is running.
