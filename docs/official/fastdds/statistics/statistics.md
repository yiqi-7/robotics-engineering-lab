# 13. Statistics Module

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/statistics.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="statistics-module"></a>
<a id="statistics"></a>

The *Fast DDS Statistics module* is an extension of Fast DDS that enables the recollection of data concerning the DDS communication. The collected data is published using DDS over dedicated topics using builtin DataWriters within the *Statistics module*. Consequently, by default, Fast DDS does not compile this module because it may entail affecting the application’s performance. Nonetheless, the Statistics module and the Monitor Service can be activated using the `-DFASTDDS_STATISTICS=ON` at CMake configuration step. For more information about *Fast DDS* compilation, see [Linux installation from sources](../installation/sources/sources_linux.md) and [Windows installation from sources](../installation/sources/sources_windows.md).

Besides enabling the *Statistics Module* compilation, the user must enable those DataWriters that are publishing data on the topics of interest for the user’s application. Therefore, the standard [DDS Layer](../dds_layer/dds_layer.md) has been extended. The following section explains this DDS extended API.

Note

Please refer to [Statistics QoS Troubleshooting](dds_layer/troubleshooting.md) for any problems related to the statistics module.

- [13.1. Statistics Module DDS Layer](dds_layer/statistics_dds_layer.md) [13.1.1. Statistics Topic names](dds_layer/topic_names.md) [13.1.2. Statistics Domain Participant](dds_layer/domainParticipant.md) [13.1.3. Statistics recommended QoS](dds_layer/qos.md) [13.1.4. Troubleshooting](dds_layer/troubleshooting.md)

[13.1.1. Statistics Topic names](dds_layer/topic_names.md)

[13.1.2. Statistics Domain Participant](dds_layer/domainParticipant.md)

[13.1.3. Statistics recommended QoS](dds_layer/qos.md)

[13.1.4. Troubleshooting](dds_layer/troubleshooting.md)

- [13.2. Monitor Service](monitor_service/monitor_service.md) [13.2.1. Introduction](monitor_service/intro.md) [13.2.2. Monitor Service Topics](monitor_service/monitor_service_topics.md) [13.2.3. Monitor Service Configuration](monitor_service/monitor_service_configuration.md)

[13.2.1. Introduction](monitor_service/intro.md)

[13.2.2. Monitor Service Topics](monitor_service/monitor_service_topics.md)

[13.2.3. Monitor Service Configuration](monitor_service/monitor_service_configuration.md)
