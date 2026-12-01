# 13. Statistics Module

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/statistics.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：指向本次已镜像页面的链接已改为本地文件，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

The *Fast DDS Statistics module* is an extension of Fast DDS that enables the recollection of data concerning the DDS communication. The collected data is published using DDS over dedicated topics using builtin DataWriters within the *Statistics module*. Consequently, by default, Fast DDS does not compile this module because it may entail affecting the application’s performance. Nonetheless, the Statistics module and the Monitor Service can be activated using the `-DFASTDDS_STATISTICS=ON` at CMake configuration step. For more information about *Fast DDS* compilation, see [Linux installation from sources](https://fast-dds.docs.eprosima.com/en/latest/installation/sources/sources_linux.html#linux-sources) and [Windows installation from sources](https://fast-dds.docs.eprosima.com/en/latest/installation/sources/sources_windows.html#windows-sources).

Besides enabling the *Statistics Module* compilation, the user must enable those DataWriters that are publishing data on the topics of interest for the user’s application. Therefore, the standard [DDS Layer](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/dds_layer.html#dds-layer) has been extended. The following section explains this DDS extended API.

Note

Please refer to [Statistics QoS Troubleshooting](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/troubleshooting.html#statistics-troubleshooting) for any problems related to the statistics module.

- [13.1. Statistics Module DDS Layer](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/statistics_dds_layer.html) [13.1.1. Statistics Topic names](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/topic_names.html) [13.1.2. Statistics Domain Participant](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/domainParticipant.html) [13.1.3. Statistics recommended QoS](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/qos.html) [13.1.4. Troubleshooting](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/troubleshooting.html)

[13.1.1. Statistics Topic names](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/topic_names.html)

[13.1.2. Statistics Domain Participant](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/domainParticipant.html)

[13.1.3. Statistics recommended QoS](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/qos.html)

[13.1.4. Troubleshooting](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/dds_layer/troubleshooting.html)

- [13.2. Monitor Service](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/monitor_service/monitor_service.html) [13.2.1. Introduction](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/monitor_service/intro.html) [13.2.2. Monitor Service Topics](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/monitor_service/monitor_service_topics.html) [13.2.3. Monitor Service Configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/monitor_service/monitor_service_configuration.html)

[13.2.1. Introduction](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/monitor_service/intro.html)

[13.2.2. Monitor Service Topics](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/monitor_service/monitor_service_topics.html)

[13.2.3. Monitor Service Configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/monitor_service/monitor_service_configuration.html)
