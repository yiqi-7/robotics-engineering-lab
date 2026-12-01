# 10.5. DataReader profiles

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datareader.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="datareader-profiles"></a>
<a id="subscriberprofiles"></a>

The DataReader profiles allow declaring [DataReaders](../dds_layer/subscriber/dataReader/dataReader.md) from an XML file. These profiles are defined within the `<data_reader>` XML tags.

<a id="datareader-xml-attributes"></a>

## 10.5.1. DataReader XML attributes

The `<data_reader>` element has two attributes defined: `profile_name` and `is_default_profile`.

| Name | Description | Use |
|---|---|---|
| `profile_name` | Sets the name under which the `<data_reader>` profile is registered in the DDS Domain, so that it can be loaded later by the [DomainParticipant](../dds_layer/domain/domainParticipant/domainParticipant.md), as shown in [Loading and applying profiles](making_xml_profiles.md). | Mandatory |
| `is_default_profile` | Sets the `<data_reader>` profile as the default profile. Thus, if a default profile exists, it will be used when no other DataReader profile is specified at the DataReader’s creation. | Optional |

<a id="datareader-configuration"></a>

## 10.5.2. DataReader configuration

The DataReader configuration is performed through the XML elements listed in the following table.

| Name | Description | Values | Default |
|---|---|---|---|
| `<topic>` | [TopicType](common.md) configuration of the DataReader. | [TopicType](common.md) |  |
| `<qos>` | Subscriber [QoS](common.md) configuration. | [QoS](common.md) |  |
| `<times>` | It allows configuring some time related parameters of the DataReader. | [ReaderTimes](#subtimes) |  |
| `<unicastLocatorList>` | List of input unicast locators. It expects a [LocatorListType](common.md). | List of [LocatorListType](common.md) |  |
| `<multicastLocatorList>` | List of input multicast locators. It expects a [LocatorListType](common.md). | List of [LocatorListType](common.md) |  |
| `<external_unicast_locators>` | List of [External Locators](../transport/announced_locators.md) to announce for the communication with this DataReader. | [ExternalLocatorListType](common.md) |  |
| `<ignore_non_matching_locators>` | Whether to ignore locators received on announcements from other entities when they don’t match with any of the locators announced by this DataReader. | `bool` | false |
| `<expects_inline_qos>` | It indicates if QoS is expected inline. | `bool` | `false` |
| `<historyMemoryPolicy>` | Memory allocation kind for DataReaders’s history. | [HistoryMemoryPolicy](common.md) | [`PREALLOCATED`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/resources/MemoryManagementPolicy.html#_CPPv4N8eprosima7fastdds4rtps22MemoryManagementPolicy24PREALLOCATED_MEMORY_MODEE) |
| `<propertiesPolicy>` | Additional configuration properties. | [PropertiesPolicyType](common.md) |  |
| `<userDefinedID>` | Used for StaticEndpointDiscovery. | `int16_t` | -1 |
| `<entityID>` | Set the [`entity_id`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/rtpsendpointqos.html#_CPPv4N8eprosima7fastdds3dds15RTPSEndpointQos9entity_idE) of the [RTPSEndpointQos](../dds_layer/core/policy/eprosimaExtensions.md) class. | `int16_t` | -1 |
| `<matchedPublishersAllocation>` | Sets the limits of the collection of matched DataWriters. See [ParticipantResourceLimitsQos](../dds_layer/core/policy/eprosimaExtensions.md). | [Allocation Configuration](common.md) |  |

**Example**

```
<?xml version="1.0" encoding="UTF-8" ?>
<dds xmlns="http://www.eprosima.com">
    <profiles>
        <data_reader profile_name="data_reader_profile_name">
            <topic>
                <historyQos>
                    <kind>KEEP_LAST</kind>
                </historyQos>
            </topic>

            <qos>
                <!-- QOS -->
            </qos>

            <times> <!-- readerTimesType -->
                <initial_acknack_delay>
                    <nanosec>70</nanosec>
                </initial_acknack_delay>

                <heartbeat_response_delay>
                    <nanosec>5</nanosec>
                </heartbeat_response_delay>
            </times>

            <unicastLocatorList>
                <!-- LOCATOR_LIST -->
                <locator>
                    <udpv4>
                        <address>192.168.0.1</address>
                    </udpv4>
                </locator>
            </unicastLocatorList>

            <multicastLocatorList>
                <!-- LOCATOR_LIST -->
                <locator>
                    <udpv4>
                        <address>192.168.0.1</address>
                    </udpv4>
                </locator>
            </multicastLocatorList>

            <external_unicast_locators>
                <!-- EXTERNAL_LOCATOR_LIST -->
                <udpv4 externality="1" cost="0" mask="24">
                    <address>100.100.100.10</address>
                    <port>12345</port>
                </udpv4>
            </external_unicast_locators>

            <ignore_non_matching_locators>true</ignore_non_matching_locators>

            <expects_inline_qos>true</expects_inline_qos>

            <historyMemoryPolicy>DYNAMIC</historyMemoryPolicy>

            <!-- PROPERTIES_POLICY -->
            <propertiesPolicy>
                <properties>
                    <property>
                        <name>PropertyName</name>
                        <value>PropertyValue</value>
                    </property>
                </properties>
            </propertiesPolicy>

            <userDefinedID>55</userDefinedID>

            <entityID>66</entityID>

            <matchedPublishersAllocation>
                <initial>0</initial>
                <maximum>0</maximum>
                <increment>1</increment>
            </matchedPublishersAllocation>
        </data_reader>
    </profiles>
</dds>
```

Note

- `LOCATOR_LIST` means it expects a [LocatorListType](common.md).
- `EXTERNAL_LOCATOR_LIST` means a [ExternalLocatorListType](common.md) is expected.
- `PROPERTIES_POLICY` means that the label is a [PropertiesPolicyType](common.md) block.
- For `QOS` details, please refer to [QoS](common.md).
- `TOPIC_TYPE` is detailed in section [TopicType](common.md).

<a id="readertimes"></a>
<a id="subtimes"></a>

### 10.5.2.1. ReaderTimes

These parameters are included within [RTPSReliableReaderQos](../dds_layer/core/policy/eprosimaExtensions.md) in the [ReaderTimes](../dds_layer/core/policy/eprosimaExtensions.md) structure.

| Name | Description | Values | Default |
|---|---|---|---|
| `<initial_acknack_delay>` | Initial ACKNACK delay. | [DurationType](common.md) | 70 ms |
| `<heartbeat_response_delay>` | Response time delay when receiving a Heartbeat. | [DurationType](common.md) | 5 ms |
