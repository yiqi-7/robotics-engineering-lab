# 15.11. Statistics module

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/statistics_module/statistics_module.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="statistics-module"></a>
<a id="id1"></a>

*eProsima Fast DDS* [Statistics Module](../../statistics/statistics.md) allows the user to monitor the data being exchanged by its application. In order to use this module, the user must enable it in the monitored application, and create another application that receives the data being published by the statistics DataWriters. The user can also use for the latter the [eProsima Fast DDS Statistics Backend](https://fast-dds-statistics-backend.readthedocs.io/en/latest/) which already implements the collection and aggregation of the data coming from the statistics topics.

<a id="enable-statistics-module"></a>

## 15.11.1. Enable Statistics module

The Statistics module has to be enabled both at build and runtime. On the one hand, [CMake option](../../installation/configuration/cmake_options.md) `FASTDDS_STATISTICS` must be enabled when building the library (since Fast DDS v2.9.0 this CMake option is enabled by default). On the other hand, the desired statistics DataWriters should be enabled using the [Statistics Module DDS Layer](../../statistics/dds_layer/statistics_dds_layer.md).

The statistics DataWriters can be enabled automatically using the [PropertyPolicyQos](../../dds_layer/core/policy/eprosimaExtensions.md) `fastdds.statistics` and the [FASTDDS_STATISTICS](../../env_vars/env_vars.md) environment variable. They can also be enabled manually following the next example:

```
// Create a DomainParticipant
DomainParticipant* participant =
        DomainParticipantFactory::get_instance()->create_participant(0, PARTICIPANT_QOS_DEFAULT);
if (nullptr == participant)
{
    // Error
    return;
}

// Obtain pointer to child class
eprosima::fastdds::statistics::dds::DomainParticipant* statistics_participant =
        eprosima::fastdds::statistics::dds::DomainParticipant::narrow(participant);

// Enable statistics DataWriter
if (statistics_participant->enable_statistics_datawriter(eprosima::fastdds::statistics::GAP_COUNT_TOPIC,
        eprosima::fastdds::statistics::dds::STATISTICS_DATAWRITER_QOS) != RETCODE_OK)
{
    // Error
    return;
}

// Use the DomainParticipant to communicate
// (...)

// Disable statistics DataWriter
if (statistics_participant->disable_statistics_datawriter(eprosima::fastdds::statistics::GAP_COUNT_TOPIC) !=
        RETCODE_OK)
{
    // Error
    return;
}

// Delete DomainParticipant
if (DomainParticipantFactory::get_instance()->delete_participant(participant) != RETCODE_OK)
{
    // Error
    return;
}
```

<a id="create-monitoring-application"></a>

## 15.11.2. Create monitoring application

Once the monitored application is publishing the collected data within the statistics topics enabled by the user, another application should be configured to subscribe to those topics. This application is a DDS standard application where the statistics DataReaders should be created. In order to create these statistics DataReaders, the user should follow the next steps:

- Using the [statistics IDL](https://github.com/eProsima/Fast-DDS/blob/3.6.x/include/fastdds/statistics/types.idl) provided in the public API, generate the [`TopicDataTypes`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicdatatype.html#_CPPv4N8eprosima7fastdds3dds13TopicDataTypeE) with [Fast DDS-Gen](../../fastddsgen/usage/usage.md).
- Create the [`DomainParticipant`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE) and register the [`TopicDataTypes`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicdatatype.html#_CPPv4N8eprosima7fastdds3dds13TopicDataTypeE) and the corresponding statistics [`Topics`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topic_class.html#_CPPv4N8eprosima7fastdds3dds5TopicE).
- Create the statistics DataReaders using the corresponding statistics topic.
