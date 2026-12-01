# 13.2.3. Monitor Service Configuration

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/monitor_service/monitor_service_configuration.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="monitor-service-configuration"></a>
<a id="id1"></a>

The [Monitor Service](monitor_service.md) can be activated using the `-DFASTDDS_STATISTICS=ON` at CMake configuration step (for further information regarding the *Fast DDS* compilation, see [Linux installation from sources](../../installation/sources/sources_linux.md) and [Windows installation from sources](../../installation/sources/sources_windows.md)). Once the [Monitor Service](monitor_service.md) feature is activated, it can be programmatically enabled in both [DDS Layer](../../dds_layer/dds_layer.md) and [RTPS Layer](../../rtps_layer/rtps_layer.md) through the `enable_monitor_service()` and `disable_monitor_service()` calls. In addition, leveraging the [`PropertyPolicyQos`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/propertypolicyqos.html#_CPPv4N8eprosima7fastdds3dds17PropertyPolicyQosE) there is new `Property` defined for the purpose: `fastdds.enable_monitor_service`.

The following table depicts the different ways in which the *Monitor Service* can be enabled or disabled:

C++ API

```
DomainParticipant* participant = DomainParticipantFactory::get_instance()->create_participant(0,
                PARTICIPANT_QOS_DEFAULT);

// Obtain pointer to child class
eprosima::fastdds::statistics::dds::DomainParticipant* statistics_participant =
        eprosima::fastdds::statistics::dds::DomainParticipant::narrow(participant);


// Enable Fast DDS Monitor Service through API
statistics_participant->enable_monitor_service();

// Disable Fast DDS Monitor Service through API
statistics_participant->disable_monitor_service();
```

C++ Property

```
DomainParticipantQos pqos;

// Enable Fast DDS Monitor Service through properties
pqos.properties().properties().emplace_back("fastdds.enable_monitor_service",
        "true");

// Enable Fast DDS Monitor Service through statistics properties (other way)
pqos.properties().properties().emplace_back("fastdds.statistics",
        "MONITOR_SERVICE_TOPIC");

DomainParticipant* participant_with_mon_srv = DomainParticipantFactory::get_instance()->create_participant(0,
                pqos);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
<participant profile_name="monitor_service_participant_xml_profile">
    <rtps>
        <propertiesPolicy>
            <properties>
                <!-- Enable Monitor Service -->
                <property>
                    <name>fastdds.enable_monitor_service</name>
                    <value>true</value>
                </property>
                <!-- Include Monitor Service in the Fast DDS Statistics (other way to enable it) -->
                <property>
                    <name>fastdds.statistics</name>
                    <value>MONITOR_SERVICE_TOPIC</value>
                </property>
            </properties>
        </propertiesPolicy>
    </rtps>
</participant>
</profiles>
```

Env. Variable Linux

```
export FASTDDS_STATISTICS="MONITOR_SERVICE_TOPIC"
```

Env. Variable Windows

```
set FASTDDS_STATISTICS=MONITOR_SERVICE_TOPIC
```

<a id="endpoints-qos"></a>

## 13.2.3.1. Endpoints QoS

For any consumer application of the [Monitor Service](monitor_service.md), the following endpoint QoS of the [Monitor Service Status Topic](monitor_service_topics.md) DataWriter should be taken into consideration:

| **Endpoint** | **QoS** | **Value** |
|---|---|---|
| MONITOR_STATUS_WRITER | [`ReliabilityQosPolicyKind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKindE) | [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE) |
| [`HistoryQosPolicyKind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/historyqospolicykind.html#_CPPv4N8eprosima7fastdds3dds20HistoryQosPolicyKindE) | [`KEEP_LAST_HISTORY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/historyqospolicykind.html#_CPPv4N8eprosima7fastdds3dds20HistoryQosPolicyKind21KEEP_LAST_HISTORY_QOSE) 1 |  |
| [`DurabilityQosPolicyKind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/durabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds23DurabilityQosPolicyKindE) | [`TRANSIENT_LOCAL_DURABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/durabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds23DurabilityQosPolicyKind30TRANSIENT_LOCAL_DURABILITY_QOSE) |  |
