# 10.2. DomainParticipantFactory profiles

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipantfactory.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="domainparticipantfactory-profiles"></a>
<a id="participantfactoryprofiles"></a>

The [DomainParticipantFactory](../dds_layer/domain/domainParticipantFactory/domainParticipantFactory.md) profiles allow the definition of the configuration of [`DomainParticipantFactory`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantfactory.html#_CPPv4N8eprosima7fastdds3dds24DomainParticipantFactoryE) through XML files. These profiles are defined within the `<domainparticipant_factory>` XML tags.

<a id="domainparticipantfactory-xml-attributes"></a>
<a id="domainparticipantfactoryattributes"></a>

## 10.2.1. DomainParticipantFactory XML attributes

The `<domainparticipant_factory>` element has two attributes defined: `profile_name` and `is_default_profile`.

| Name | Description | Use |
|---|---|---|
| `profile_name` | Sets the name under which the `<domainparticipant_factory>` profile is registered in the DDS Domain, so that it can be loaded later by the [`DomainParticipantFactory`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantfactory.html#_CPPv4N8eprosima7fastdds3dds24DomainParticipantFactoryE), as shown in [Loading and applying profiles](making_xml_profiles.md). | Mandatory |
| `is_default_profile` | Sets the `<domainparticipant_factory>` profile as the default profile. Thus, if a default profile exists, it will be used when creating the DomainParticipantFactory | Optional |

<a id="domainparticipantfactory-configuration"></a>
<a id="domainparticipantfactoryconfig"></a>

## 10.2.2. DomainParticipantFactory configuration

The `<domainparticipant_factory>` element has the following children elements:

| Name | Description | Values |
|---|---|---|
| `<qos>` | DomainParticipantFactory QoS. | [QoS element type](#domainparticipantfactoryqosconfig) |

<a id="qos-element-type"></a>
<a id="domainparticipantfactoryqosconfig"></a>

### 10.2.2.1. QoS element type

| Name | Description | Values |
|---|---|---|
| `<entity_factory>` | Entity factory QoS Policy. | [Entity Factory](common.md) |
| `<shm_watchdog_thread>` | [ThreadSettings](../dds_layer/core/policy/eprosimaExtensions.md) for the SHM watchdog thread. See [Concurrency and multithreading](../library_overview/library_overview.md). | [ThreadSettings](common.md) |
| `<file_watch_threads>` | [ThreadSettings](../dds_layer/core/policy/eprosimaExtensions.md) for the File watch threads. See [Concurrency and multithreading](../library_overview/library_overview.md). | [ThreadSettings](common.md) |

**Example**

```
<?xml version="1.0" encoding="UTF-8" ?>
<dds>
    <profiles xmlns="http://www.eprosima.com">
        <domainparticipant_factory profile_name="domainparticipant_factory_profile_name">
            <qos>
                <entity_factory>
                    <autoenable_created_entities>true</autoenable_created_entities>
                </entity_factory>
                <shm_watchdog_thread>
                    <scheduling_policy>-1</scheduling_policy>
                    <priority>0</priority>
                    <affinity>0</affinity>
                    <stack_size>-1</stack_size>
                </shm_watchdog_thread>
                <file_watch_threads>
                    <scheduling_policy>-1</scheduling_policy>
                    <priority>0</priority>
                    <affinity>0</affinity>
                    <stack_size>-1</stack_size>
                </file_watch_threads>
            </qos>
        </domainparticipant_factory>
    </profiles>
<dds>
```
