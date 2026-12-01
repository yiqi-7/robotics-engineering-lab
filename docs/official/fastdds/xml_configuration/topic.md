# 10.6. Topic profiles

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/topic.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="topic-profiles"></a>
<a id="topic"></a>

The topic profiles allow for configuring [Topic](../dds_layer/topic/topic.md) from an XML file. These profiles are defined within the `<topic>` XML tags.

<a id="topic-xml-attributes"></a>

## 10.6.1. Topic XML attributes

The `<topic>` element has two attributes defined: `profile_name` and `is_default_profile`.

| Name | Description | Use |
|---|---|---|
| `profile_name` | Sets the name under which the `<topic>` profile is registered in the DDS Domain, so that it can be loaded later by the [DataWriter](../dds_layer/publisher/dataWriter/dataWriter.md) or the [DataReader](../dds_layer/subscriber/dataReader/dataReader.md) | Mandatory |
| `is_default_profile` | Sets the `<topic>` profile as the default profile. Thus, if a default profile exists, it will be used when no other Topic profile is specified at the Topic’s creation. | Optional |

<a id="topic-configuration"></a>

## 10.6.2. Topic configuration

This XML element allows the configuration of the [TopicQos](../dds_layer/topic/topic/topic.md).

| Name | Description | Values |
|---|---|---|
| `<historyQos>` | It controls the behavior of *Fast DDS* when the value of an instance changes before it is finally communicated to some of its existing DataReaders. | [HistoryQoS](common.md) |
| `<resourceLimitsQos>` | It controls the resources that *Fast DDS* can use in order to meet the requirements imposed by the application and other QoS settings. | [ResourceLimitsQos](common.md) |

**Example**

```
<topic profile_name="topic_example">
    <historyQos>
        <kind>KEEP_LAST</kind>
        <depth>20</depth>
    </historyQos>
    <resourceLimitsQos>
        <max_samples>5</max_samples>
        <max_instances>2</max_instances>
        <max_samples_per_instance>1</max_samples_per_instance>
        <allocated_samples>20</allocated_samples>
        <extra_samples>10</extra_samples>
    </resourceLimitsQos>
</topic>
```
