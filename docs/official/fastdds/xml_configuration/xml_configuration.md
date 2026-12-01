# 10. XML profiles

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/xml_configuration.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="xml-profiles"></a>
<a id="id1"></a>

*eProsima Fast DDS* allows for loading XML configuration files, each one containing one or more XML profiles. In addition to the API functions for loading user XML files, *Fast DDS* tries to locate and load several XML files upon initialization. *Fast DDS* offers the following options:

- Load an XML file named *DEFAULT_FASTDDS_PROFILES.xml* located in the current execution path.
- Load an XML file which location is defined using the environment variable `FASTDDS_DEFAULT_PROFILES_FILE` (see [FASTDDS_DEFAULT_PROFILES_FILE](../env_vars/env_vars.md)).
- Load the configuration parameters directly from the classes’ definitions without looking for the *DEFAULT_FASTDDS_PROFILES.xml* in the working directory (see [SKIP_DEFAULT_XML](../env_vars/env_vars.md)).
- Load directly the XML as a string data buffer.

An XML profile is defined by a unique name that is used to reference the XML profile during the creation of an [Entity](../dds_layer/core/entity/entity.md), the [Transport](../transport/transport.md) configuration, or the [DynamicTypes](../dds_layer/topic/typeSupport/typeSupport.md) definition.

Both options can be complemented, i.e. it is possible to load multiple XML files but these must not have XML profiles with the same name. This section explains how to configure DDS entities using XML profiles. This includes the description of all the configuration values available for each of the XML profiles, as well as how to create complete XML files.

- [10.1. Creating an XML profiles file](making_xml_profiles.md) [10.1.1. Loading and applying profiles](making_xml_profiles.md) [10.1.2. Get QoS from raw XML profiles](making_xml_profiles.md) [10.1.3. Rooted vs Standalone profiles definition](making_xml_profiles.md) [10.1.4. Modifying predefined XML profiles](making_xml_profiles.md) [10.1.5. Dynamic content by leveraging environment variables](making_xml_profiles.md)

[10.1.1. Loading and applying profiles](making_xml_profiles.md)

[10.1.2. Get QoS from raw XML profiles](making_xml_profiles.md)

[10.1.3. Rooted vs Standalone profiles definition](making_xml_profiles.md)

[10.1.4. Modifying predefined XML profiles](making_xml_profiles.md)

[10.1.5. Dynamic content by leveraging environment variables](making_xml_profiles.md)

- [10.2. DomainParticipantFactory profiles](domainparticipantfactory.md) [10.2.1. DomainParticipantFactory XML attributes](domainparticipantfactory.md) [10.2.2. DomainParticipantFactory configuration](domainparticipantfactory.md)

[10.2.1. DomainParticipantFactory XML attributes](domainparticipantfactory.md)

[10.2.2. DomainParticipantFactory configuration](domainparticipantfactory.md)

- [10.3. DomainParticipant profiles](domainparticipant.md) [10.3.1. DomainParticipant XML attributes](domainparticipant.md) [10.3.2. DomainParticipant configuration](domainparticipant.md)

[10.3.1. DomainParticipant XML attributes](domainparticipant.md)

[10.3.2. DomainParticipant configuration](domainparticipant.md)

- [10.4. DataWriter profiles](datawriter.md) [10.4.1. DataWriter XML attributes](datawriter.md) [10.4.2. DataWriter configuration](datawriter.md)

[10.4.1. DataWriter XML attributes](datawriter.md)

[10.4.2. DataWriter configuration](datawriter.md)

- [10.5. DataReader profiles](datareader.md) [10.5.1. DataReader XML attributes](datareader.md) [10.5.2. DataReader configuration](datareader.md)

[10.5.1. DataReader XML attributes](datareader.md)

[10.5.2. DataReader configuration](datareader.md)

- [10.6. Topic profiles](topic.md) [10.6.1. Topic XML attributes](topic.md) [10.6.2. Topic configuration](topic.md)

[10.6.1. Topic XML attributes](topic.md)

[10.6.2. Topic configuration](topic.md)

- [10.7. Transport descriptors](transports.md) [10.7.1. TLS Configuration](transports.md)

[10.7.1. TLS Configuration](transports.md)

- [10.8. Intra-process delivery profiles](library_settings.md) [10.8.1. Intra-process delivery configuration](library_settings.md)

[10.8.1. Intra-process delivery configuration](library_settings.md)

- [10.9. Log profiles](log.md) [10.9.1. ConsumerDataType](log.md) [10.9.2. PropertyType](log.md)

[10.9.1. ConsumerDataType](log.md)

[10.9.2. PropertyType](log.md)

- [10.10. Dynamic Types profiles](dynamic_types.md) [10.10.1. XML Structure](dynamic_types.md) [10.10.2. Type definition](dynamic_types.md) [10.10.3. Loading XML Types profile in *Fast DDS* application](dynamic_types.md)

[10.10.1. XML Structure](dynamic_types.md)

[10.10.2. Type definition](dynamic_types.md)

[10.10.3. Loading XML Types profile in *Fast DDS* application](dynamic_types.md)

- [10.11. Common](common.md) [10.11.1. LocatorListType](common.md) [10.11.2. ExternalLocatorListType](common.md) [10.11.3. PropertiesPolicyType](common.md) [10.11.4. DurationType](common.md) [10.11.5. TopicType](common.md) [10.11.6. ThreadSettings](common.md) [10.11.7. BuiltinTransports](common.md) [10.11.8. QoS](common.md) [10.11.9. HistoryMemoryPolicy](common.md) [10.11.10. Allocation Configuration](common.md) [10.11.11. Flow Controller Descriptors](common.md)

[10.11.1. LocatorListType](common.md)

[10.11.2. ExternalLocatorListType](common.md)

[10.11.3. PropertiesPolicyType](common.md)

[10.11.4. DurationType](common.md)

[10.11.5. TopicType](common.md)

[10.11.6. ThreadSettings](common.md)

[10.11.7. BuiltinTransports](common.md)

[10.11.8. QoS](common.md)

[10.11.9. HistoryMemoryPolicy](common.md)

[10.11.10. Allocation Configuration](common.md)

[10.11.11. Flow Controller Descriptors](common.md)

- [10.12. Example](example.md)
