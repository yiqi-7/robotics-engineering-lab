# 13.1. Statistics Module DDS Layer

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/statistics_dds_layer.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="statistics-module-dds-layer"></a>
<a id="statistics-dds-layer"></a>

This section explains the extended DDS API provided for the *Statistics Module*. First, the Statistics Topic List is presented together with the corresponding collected data. Next, the methods to enable/disable the corresponding DataWriters are explained. Then, the recommended QoS for enabling the DataWriters and creating the user’s DataReaders that subscribe to the Statistics topics are described. Finally, a guide on how to overcome common problems when using the module are presented.

- [13.1.1. Statistics Topic names](topic_names.md) [13.1.1.1. `HISTORY_LATENCY_TOPIC`](topic_names.md) [13.1.1.2. `NETWORK_LATENCY_TOPIC`](topic_names.md) [13.1.1.3. `PUBLICATION_THROUGHPUT_TOPIC`](topic_names.md) [13.1.1.4. `SUBSCRIPTION_THROUGHPUT_TOPIC`](topic_names.md) [13.1.1.5. `RTPS_SENT_TOPIC`](topic_names.md) [13.1.1.6. `RTPS_LOST_TOPIC`](topic_names.md) [13.1.1.7. `HEARTBEAT_COUNT_TOPIC`](topic_names.md) [13.1.1.8. `ACKNACK_COUNT_TOPIC`](topic_names.md) [13.1.1.9. `NACKFRAG_COUNT_TOPIC`](topic_names.md) [13.1.1.10. `GAP_COUNT_TOPIC`](topic_names.md) [13.1.1.11. `DATA_COUNT_TOPIC`](topic_names.md) [13.1.1.12. `RESENT_DATAS_TOPIC`](topic_names.md) [13.1.1.13. `SAMPLE_DATAS_TOPIC`](topic_names.md) [13.1.1.14. `PDP_PACKETS_TOPIC`](topic_names.md) [13.1.1.15. `EDP_PACKETS_TOPIC`](topic_names.md) [13.1.1.16. `DISCOVERY_TOPIC`](topic_names.md) [13.1.1.17. `PHYSICAL_DATA_TOPIC`](topic_names.md)

[13.1.1.1. `HISTORY_LATENCY_TOPIC`](topic_names.md)

[13.1.1.2. `NETWORK_LATENCY_TOPIC`](topic_names.md)

[13.1.1.3. `PUBLICATION_THROUGHPUT_TOPIC`](topic_names.md)

[13.1.1.4. `SUBSCRIPTION_THROUGHPUT_TOPIC`](topic_names.md)

[13.1.1.5. `RTPS_SENT_TOPIC`](topic_names.md)

[13.1.1.6. `RTPS_LOST_TOPIC`](topic_names.md)

[13.1.1.7. `HEARTBEAT_COUNT_TOPIC`](topic_names.md)

[13.1.1.8. `ACKNACK_COUNT_TOPIC`](topic_names.md)

[13.1.1.9. `NACKFRAG_COUNT_TOPIC`](topic_names.md)

[13.1.1.10. `GAP_COUNT_TOPIC`](topic_names.md)

[13.1.1.11. `DATA_COUNT_TOPIC`](topic_names.md)

[13.1.1.12. `RESENT_DATAS_TOPIC`](topic_names.md)

[13.1.1.13. `SAMPLE_DATAS_TOPIC`](topic_names.md)

[13.1.1.14. `PDP_PACKETS_TOPIC`](topic_names.md)

[13.1.1.15. `EDP_PACKETS_TOPIC`](topic_names.md)

[13.1.1.16. `DISCOVERY_TOPIC`](topic_names.md)

[13.1.1.17. `PHYSICAL_DATA_TOPIC`](topic_names.md)

- [13.1.2. Statistics Domain Participant](domainParticipant.md) [13.1.2.1. Enable statistics DataWriters](domainParticipant.md) [13.1.2.2. Disable statistics DataWriters](domainParticipant.md) [13.1.2.3. Obtain pointer to the extended `DomainParticipant` class](domainParticipant.md) [13.1.2.4. Example](domainParticipant.md) [13.1.2.5. Automatically enabling statistics DataWriters](domainParticipant.md)

[13.1.2.1. Enable statistics DataWriters](domainParticipant.md)

[13.1.2.2. Disable statistics DataWriters](domainParticipant.md)

[13.1.2.3. Obtain pointer to the extended `DomainParticipant` class](domainParticipant.md)

[13.1.2.4. Example](domainParticipant.md)

[13.1.2.5. Automatically enabling statistics DataWriters](domainParticipant.md)

- [13.1.3. Statistics recommended QoS](qos.md) [13.1.3.1. Statistics DataWriter recommended QoS](qos.md) [13.1.3.2. Statistics DataReader recommended QoS](qos.md)

[13.1.3.1. Statistics DataWriter recommended QoS](qos.md)

[13.1.3.2. Statistics DataReader recommended QoS](qos.md)

- [13.1.4. Troubleshooting](troubleshooting.md) [13.1.4.1. Monitoring application is not receiving any statistic data](troubleshooting.md)

[13.1.4.1. Monitoring application is not receiving any statistic data](troubleshooting.md)
