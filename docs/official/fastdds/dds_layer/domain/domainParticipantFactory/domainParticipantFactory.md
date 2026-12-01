# 3.2.3. DomainParticipantFactory

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipantFactory/domainParticipantFactory.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="domainparticipantfactory"></a>
<a id="dds-layer-domainparticipantfactory"></a>

The sole purpose of this class is to allow the creation and destruction of [DomainParticipant](../domainParticipant/domainParticipant.md) objects. [`DomainParticipantFactory`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantfactory.html#_CPPv4N8eprosima7fastdds3dds24DomainParticipantFactoryE) itself has no factory, it is a singleton object that can be accessed through the [`get_instance()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantfactory.html#_CPPv4N8eprosima7fastdds3dds24DomainParticipantFactory12get_instanceEv) static member function on the [`DomainParticipantFactory`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantfactory.html#_CPPv4N8eprosima7fastdds3dds24DomainParticipantFactoryE) class.

The behavior of the DomainParticipantFactory can be modified with the QoS values specified on [DomainParticipantFactoryQos](#dds-layer-domainparticipantfactoryqos). Since the DomainParticipantFactory is a singleton, its QoS can only be modified with the [`DomainParticipantFactory::set_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantfactory.html#_CPPv4N8eprosima7fastdds3dds24DomainParticipantFactory7set_qosERK27DomainParticipantFactoryQos) member function.

DomainParticipantFactory does not accept any Listener, since it is not an Entity.

<a id="domainparticipantfactoryqos"></a>
<a id="dds-layer-domainparticipantfactoryqos"></a>

## 3.2.3.1. DomainParticipantFactoryQos

DomainParticipantFactoryQos controls the behavior of the [DomainParticipantFactory](#dds-layer-domainparticipantfactory). Internally it contains the following [`QosPolicy`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/qospolicy.html#_CPPv4N8eprosima7fastdds3dds9QosPolicyE) objects:

| QosPolicy class | Accessor/Mutator | Mutable |
|---|---|---|
| [EntityFactoryQosPolicy](../../core/policy/standardQosPolicies.md) | [`entity_factory()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantfactoryqos.html#_CPPv4NK8eprosima7fastdds3dds27DomainParticipantFactoryQos14entity_factoryEv) | Yes |
| [ThreadSettings](../../core/policy/eprosimaExtensions.md) | [`shm_watchdog_thread()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantfactoryqos.html#_CPPv4N8eprosima7fastdds3dds27DomainParticipantFactoryQos19shm_watchdog_threadEv) | No |
| [ThreadSettings](../../core/policy/eprosimaExtensions.md) | [`file_watch_threads()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantfactoryqos.html#_CPPv4N8eprosima7fastdds3dds27DomainParticipantFactoryQos18file_watch_threadsEv) | No |

Since the DomainParticipantFactory is a singleton, its QoS can only be modified with the [`DomainParticipantFactory::set_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantfactory.html#_CPPv4N8eprosima7fastdds3dds24DomainParticipantFactory7set_qosERK27DomainParticipantFactoryQos) member function.

```
DomainParticipantFactoryQos qos;

// Setting autoenable_created_entities to true makes the created DomainParticipants
// to be enabled upon creation
qos.entity_factory().autoenable_created_entities = true;
if (DomainParticipantFactory::get_instance()->set_qos(qos) != RETCODE_OK)
{
    // Error
    return;
}

// Create a DomainParticipant with the new DomainParticipantFactoryQos.
// The returned DomainParticipant is already enabled
DomainParticipant* enabled_participant =
        DomainParticipantFactory::get_instance()->create_participant(0, PARTICIPANT_QOS_DEFAULT);
if (nullptr == enabled_participant)
{
    // Error
    return;
}

// Setting autoenable_created_entities to false makes the created DomainParticipants
// to be disabled upon creation
qos.entity_factory().autoenable_created_entities = false;
if (DomainParticipantFactory::get_instance()->set_qos(qos) != RETCODE_OK)
{
    // Error
    return;
}

// Create a DomainParticipant with the new DomainParticipantFactoryQos.
// The returned DomainParticipant is disabled and will need to be enabled explicitly
DomainParticipant* disabled_participant =
        DomainParticipantFactory::get_instance()->create_participant(0, PARTICIPANT_QOS_DEFAULT);
if (nullptr == disabled_participant)
{
    // Error
    return;
}
```

<a id="loading-profiles-from-an-xml-file"></a>
<a id="dds-layer-domainparticipantfactory-load-profiles"></a>
<a id="dds-layer-domainparticipantfactory-profiles"></a>

## 3.2.3.2. Loading profiles from an XML file

To create Entities based on XML profiles, the file containing such profiles must be loaded first.

If the profile is described in one of the default loaded files, it will be automatically available on initialization. Otherwise, [`load_XML_profiles_file()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantfactory.html#_CPPv4N8eprosima7fastdds3dds24DomainParticipantFactory22load_XML_profiles_fileERKNSt6stringE) member function can be used to load the profiles in the XML. See section [XML profiles](../../../xml_configuration/xml_configuration.md) for more information regarding XML profile format and automatic loading.

Once loaded, the name of the profiles can be used to create Entities that will have QoS settings according to the profile specifications.

```
// Load the XML with the profiles
DomainParticipantFactory::get_instance()->load_XML_profiles_file("profiles.xml");

// Profiles can now be used to create Entities
DomainParticipant* participant_with_profile =
        DomainParticipantFactory::get_instance()->create_participant_with_profile(0, "participant_profile");
if (nullptr == participant_with_profile)
{
    // Error
    return;
}
```
