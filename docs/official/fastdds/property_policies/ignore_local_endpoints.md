# 12.7. Ignore Local Endpoints

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/property_policies/ignore_local_endpoints.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="ignore-local-endpoints"></a>
<a id="property-ignore-local-endpoints"></a>

By default, Fast DDS will automatically match all the endpoints (meaning [DataReaders](../dds_layer/subscriber/dataReader/dataReader.md) and [DataWriters](../dds_layer/publisher/dataWriter/dataWriter.md)) belonging to a given [DomainParticipant](../dds_layer/domain/domainParticipant/domainParticipant.md) as soon as they share the same [Topic](../dds_layer/topic/topic.md) and have compatible Qos. This however can result in undesired feedback whenever an application creates a [DataReader](../dds_layer/subscriber/dataReader/dataReader.md) and a [DataWriter](../dds_layer/publisher/dataWriter/dataWriter.md) under the same [DomainParticipant](../dds_layer/domain/domainParticipant/domainParticipant.md) on a shared [Topic](../dds_layer/topic/topic.md). Although this feedback can be filtered out at the application level upon data reception by filtering out messages coming from a [DataWriter](../dds_layer/publisher/dataWriter/dataWriter.md) belonging to the same [DomainParticipant](../dds_layer/domain/domainParticipant/domainParticipant.md) on the [DataReader](../dds_layer/subscriber/dataReader/dataReader.md) receiving the data (by looking at the [`GuidPrefix_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/GuidPrefix_t/GuidPrefix_t.html#_CPPv4N8eprosima7fastdds4rtps12GuidPrefix_tE)), this entails for a data sample to go all the way to the [DataReaderListener](../dds_layer/subscriber/dataReaderListener/dataReaderListener.md) just to be discarded by an overcomplicated application business logic. For this reason, Fast DDS offers the possibility of instructing the [DomainParticipant](../dds_layer/domain/domainParticipant/domainParticipant.md) to avoid the matching of local endpoints through the following property:

| PropertyPolicyQos name | PropertyPolicyQos value | Default value |
|---|---|---|
| `"fastdds.ignore_local_endpoints"` | `"true"`/`"false"` | `"false"` |

C++

```
DomainParticipantQos participant_qos;

// Avoid local matching of this participant's endpoints
participant_qos.properties().properties().emplace_back(
    "fastdds.ignore_local_endpoints",
    "true");
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<dds xmlns="http://www.eprosima.com">
    <profiles>
        <participant profile_name="ignore_local_endpoints_domainparticipant_xml_profile">
            <rtps>
                <propertiesPolicy>
                    <properties>
                        <!-- Avoid local matching of this participant's endpoints -->
                        <property>
                            <name>fastdds.ignore_local_endpoints</name>
                            <value>true</value>
                        </property>
                    </properties>
                </propertiesPolicy>
            </rtps>
        </participant>
    </profiles>
</dds>
```

Note

An invalid value of `fastdds.ignore_local_endpoints` results in the default behaviour.
