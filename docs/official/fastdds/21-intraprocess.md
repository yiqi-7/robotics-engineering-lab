# 6.6. Intra-process delivery

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/intraprocess.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。

---

eProsima Fast DDS allows to speed up communications between entities within the same process by avoiding any of the overhead involved in the transport layer. Instead, the [Publisher](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/publisher/publisher/publisher.html#dds-layer-publisher-publisher) directly calls the reception functions of the [Subscriber](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/subscriber/subscriber/subscriber.html#dds-layer-subscriber-subscriber). This not only avoids the copy or send operations of the transport, but also ensures the message is received by the Subscriber, avoiding the acknowledgement mechanism.

This feature is enabled by default, and can be configured using [XML profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/xml_configuration.html#xml-profiles) (see [Intra-process delivery profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/library_settings.html#intra-process-delivery-xml-profile)). Currently the following options are available:

- **INTRAPROCESS_OFF**: The feature is disabled.
- **INTRAPROCESS_USER_DATA_ONLY**: Discovery metadata keeps using ordinary transport.
- **INTRAPROCESS_FULL**: Default value. Both user data and discovery metadata using Intra-process delivery.

| **XML** |
|---|
| <library_settings> <intraprocess_delivery>FULL</intraprocess_delivery> <!-- OFF \| USER_DATA_ONLY \| FULL --> </library_settings> |

## 6.6.1. GUID Prefix considerations for intra-process delivery

Fast DDS utilizes the [DomainParticipant](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html#dds-layer-domainparticipant)’s [`GuidPrefix_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/GuidPrefix_t/GuidPrefix_t.html#_CPPv4N8eprosima7fastdds4rtps12GuidPrefix_tE) to identify peers running in the same process. Two participants with identical 8 first bytes on the [`GuidPrefix_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/GuidPrefix_t/GuidPrefix_t.html#_CPPv4N8eprosima7fastdds4rtps12GuidPrefix_tE) are considered to be running in the same process, and therefore intra-process delivery is used. [`is_on_same_process_as()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/Guid/GUID_t.html#_CPPv4NK8eprosima7fastdds4rtps6GUID_t21is_on_same_process_asERK6GUID_t) API is provided to check this condition. This mechanism works out-of-the-box when letting Fast DDS set the GUID prefixes for the created DomainParticipants. However, special consideration is required when setting the [`GuidPrefix_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/GuidPrefix_t/GuidPrefix_t.html#_CPPv4N8eprosima7fastdds4rtps12GuidPrefix_tE) manually, either programmatically or when using XML.

Important

Fast DDS assigns GUID prefixes considering several host parameters. Among them, the network interfaces enabled. Thus, if at runtime, the network interfaces change, any new DomainParticipant will have a different GUID prefix and will be considered to be running on another host.

C++ - ASCII format.

```
eprosima::fastdds::rtps::GuidPrefix_t guid_prefix;
guid_prefix.value[0] = eprosima::fastdds::rtps::octet(0x77);
guid_prefix.value[1] = eprosima::fastdds::rtps::octet(0x73);
guid_prefix.value[2] = eprosima::fastdds::rtps::octet(0x71);
guid_prefix.value[3] = eprosima::fastdds::rtps::octet(0x85);
guid_prefix.value[4] = eprosima::fastdds::rtps::octet(0x69);
guid_prefix.value[5] = eprosima::fastdds::rtps::octet(0x76);
guid_prefix.value[6] = eprosima::fastdds::rtps::octet(0x95);
guid_prefix.value[7] = eprosima::fastdds::rtps::octet(0x66);
guid_prefix.value[8] = eprosima::fastdds::rtps::octet(0x65);
guid_prefix.value[9] = eprosima::fastdds::rtps::octet(0x82);
guid_prefix.value[10] = eprosima::fastdds::rtps::octet(0x82);
guid_prefix.value[11] = eprosima::fastdds::rtps::octet(0x79);

DomainParticipantQos participant_qos;
participant_qos.wire_protocol().prefix = guid_prefix;
// Use modified QoS in the creation of the DomainParticipant entity
participant_ = factory_->create_participant(domain, participant_qos);
```

C++ - Extraction operator.

```
DomainParticipantQos participant_qos;
std::istringstream("77.73.71.85.69.76.95.66.65.82.82.79") >> participant_qos.wire_protocol().prefix;
// Use modified QoS in the creation of the DomainParticipant entity
participant_ = factory_->create_participant(domain, participant_qos);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="participant_guidprefix" >
        <rtps>
            <prefix>77.73.71.85.69.76.95.66.65.82.82.79</prefix>
        </rtps>
    </participant>
</profiles>
```
