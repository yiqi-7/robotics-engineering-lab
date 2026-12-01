# 19.11. Statistics Module Frequently Asked Questions

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/faq/statistics_module/statistics_module.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="statistics-module-frequently-asked-questions"></a>
<a id="freq-statistics-module-questions"></a>

What is the purpose of the statistics module? The Fast DDS Statistics module is an extension of Fast DDS that enables the recollection of data concerning the DDS communication. For further information, refer to [Statistics Module](../../statistics/statistics.md).

How does the statistics module work? The collected data is published using DDS over dedicated topics using builtin DataWriters within the Statistics module. For further information, refer to [Statistics Domain Participant](../../statistics/dds_layer/domainParticipant.md).

What is the consequence of compiling the statistics module? It may entail affecting the application’s performance. For further information, refer to [Statistics Module](../../statistics/statistics.md).

How can we activate the statistics module? It can be activated using the `-DFASTDDS_STATISTICS=ON` at CMake configuration step. For further information, refer to [Statistics Module](../../statistics/statistics.md).

How can we start collecting data? In order to start collecting data in one of the statistics topics, the corresponding statistics DataWriter should be enabled. For further information, refer to [Statistics Domain Participant](../../statistics/dds_layer/domainParticipant.md).

How can we enable the statistics DataWriter? It can either be done automatically or be enabled at run time using one of two methods: `enable_statistics_datawriter()` or `enable_statistics_datawriter_with_profile()`. For further information, refer to [Enable statistics DataWriters](../../statistics/dds_layer/domainParticipant.md).

How is the environment variable "FASTDDS_STATISTICS" used? The environment variable is only used in the case where the CMake option `FASTDDS_STATISTICS` has been enabled. In any other case, the environment variable has no effect. The statistics DataWriters that will be enabled when the [`DomainParticipant`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE) is enabled would be the union between those specified in the `properties()` `fastdds.statistics` and those included with the environment variable. For further information, refer to [FASTDDS_STATISTICS](../../env_vars/env_vars.md).

What is the monitor service? The Monitor Service targets any application implementing the subscription side of the Monitor Service Status Topic, giving the possibility of retrieving the Monitoring Information of the local entities. For further information, refer to [Introduction](../../statistics/monitor_service/intro.md).

What Information can the monitor service carry? It can carry information about the monitoring information of the local entities of a particular DomainParticipant. For further information, refer to [Introduction](../../statistics/monitor_service/intro.md).

How can the monitor service be activated? The Monitor Service can be activated using the `-DFASTDDS_STATISTICS=ON` at CMake configuration step. For further information, refer to [Monitor Service Configuration](../../statistics/monitor_service/monitor_service_configuration.md).

At which layers can the monitor service be enabled? It can be programmatically enabled in both DDS Layer and RTPS Layer through the `enable_monitor_service()` and `disable_monitor_service()` calls. For further information, refer to [Monitor Service Configuration](../../statistics/monitor_service/monitor_service_configuration.md).
