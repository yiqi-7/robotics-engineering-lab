# 10.4. DataWriter profiles

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datawriter.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="datawriter-profiles"></a>
<a id="publisherprofiles"></a>

The DataWriter profiles allow for configuring [DataWriters](../dds_layer/publisher/dataWriter/dataWriter.md) from an XML file. These profiles are defined within the `<data_writer>` XML tags.

<a id="datawriter-xml-attributes"></a>

## 10.4.1. DataWriter XML attributes

The `<data_writer>` element has two attributes defined: `profile_name` and `is_default_profile`.

| Name | Description | Use |
|---|---|---|
| `profile_name` | Sets the name under which the `<data_writer>` profile is registered in the DDS Domain, so that it can be loaded later by the [DomainParticipant](../dds_layer/domain/domainParticipant/domainParticipant.md), as shown in [Loading and applying profiles](making_xml_profiles.md). | Mandatory |
| `is_default_profile` | Sets the `<data_writer>` profile as the default profile. Thus, if a default profile exists, it will be used when no other DataWriter profile is specified at the DataWriter’s creation. | Optional |

<a id="datawriter-configuration"></a>

## 10.4.2. DataWriter configuration

The DataWriter configuration is performed through the XML elements listed in the following table.

| Name | Description | Values | Default |
|---|---|---|---|
| `<topic>` | [TopicType](common.md) configuration of the DataWriter. | [TopicType](common.md) |  |
| `<qos>` | DataWriter [QoS](common.md) configuration. | [QoS](common.md) |  |
| `<times>` | It configures some time related parameters of the DataWriter. | [WriterTimes](#pubtimes) |  |
| `<unicastLocatorList>` | List of input unicast locators. It expects a [LocatorListType](common.md). | `<locator>` |  |
| `<multicastLocatorList>` | List of input multicast locators. It expects a [LocatorListType](common.md). | `<locator>` |  |
| `<external_unicast_locators>` | List of [External Locators](../transport/announced_locators.md) to announce for the communication with this DataWriter. | [ExternalLocatorListType](common.md) |  |
| `<ignore_non_matching_locators>` | Whether to ignore locators received on announcements from other entities when they don’t match with any of the locators announced by this DataWriter. | `bool` | false |
| `<historyMemoryPolicy>` | Memory allocation kind for DataWriter’s history. See [HistoryQosPolicyKind](../dds_layer/core/policy/standardQosPolicies.md). | [HistoryMemoryPolicy](common.md) | [`PREALLOCATED`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/resources/MemoryManagementPolicy.html#_CPPv4N8eprosima7fastdds4rtps22MemoryManagementPolicy24PREALLOCATED_MEMORY_MODEE) |
| `<propertiesPolicy>` | Additional configuration properties. | [PropertiesPolicyType](common.md) |  |
| `<userDefinedID>` | Used for `EDPStatic`. | `int16_t` | -1 |
| `<entityID>` | Sets the [`entity_id`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/rtpsendpointqos.html#_CPPv4N8eprosima7fastdds3dds15RTPSEndpointQos9entity_idE) of the [RTPSEndpointQos](../dds_layer/core/policy/eprosimaExtensions.md) class. | `int16_t` | -1 |
| `<matchedSubscribersAllocation>` | Sets the limits of the collection of matched DataReaders. See [ParticipantResourceLimitsQos](../dds_layer/core/policy/eprosimaExtensions.md). | [Allocation Configuration](common.md) |  |

**Example**

```
<?xml version="1.0" encoding="UTF-8" ?>
<dds xmlns="http://www.eprosima.com">
    <profiles>
        <data_writer profile_name="datawriter_profile_name">
            <topic>
                <historyQos>
                    <kind>KEEP_LAST</kind>
                </historyQos>
            </topic>

            <qos>
                <!-- QOS -->
            </qos>

            <times> <!-- writerTimesType -->
                <initial_heartbeat_delay>
                    <nanosec>12</nanosec>
                </initial_heartbeat_delay>

                <heartbeat_period>
                    <sec>3</sec>
                </heartbeat_period>

                <nack_response_delay>
                    <nanosec>5</nanosec>
                </nack_response_delay>

                <nack_supression_duration>
                    <sec>0</sec>
                </nack_supression_duration>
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

            <matchedSubscribersAllocation>
                <initial>0</initial>
                <maximum>0</maximum>
                <increment>1</increment>
            </matchedSubscribersAllocation>

            <!-- reader_filters_allocation cannot be configured using XML (yet) -->
        </data_writer>
    </profiles>
</dds>
```

Note

- `LOCATOR_LIST` means a [LocatorListType](common.md) is expected.
- `EXTERNAL_LOCATOR_LIST` means a [ExternalLocatorListType](common.md) is expected.
- `PROPERTIES_POLICY` means that the label is a [PropertiesPolicyType](common.md) block.
- For `QOS` details, please refer to [QoS](common.md).
- `TOPIC_TYPE` is detailed in section [TopicType](common.md).

<a id="writertimes"></a>
<a id="pubtimes"></a>

### 10.4.2.1. WriterTimes

These parameters are included within [RTPSReliableWriterQos](../dds_layer/core/policy/eprosimaExtensions.md) in the [WriterTimes](../dds_layer/core/policy/eprosimaExtensions.md) structure.

| Name | Description | Values | Default |
|---|---|---|---|
| `<initial_heartbeat_delay>` | Initial heartbeat delay. | [DurationType](common.md) | 12 ms |
| `<heartbeat_period>` | Periodic heartbeat period. | [DurationType](common.md) | 3 s |
| `<nack_response_delay>` | Delay to apply to the response of an ACKNACK message. | [DurationType](common.md) | 5 ms |
| `<nack_supression_duration>` | This time allows the DataWriter to ignore NACK messages for a given period of time right after the data has been sent. | [DurationType](common.md) | 0 ms |
