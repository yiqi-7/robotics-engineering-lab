# 10. XML profiles

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/xml_configuration.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。

---

*eProsima Fast DDS* allows for loading XML configuration files, each one containing one or more XML profiles. In addition to the API functions for loading user XML files, *Fast DDS* tries to locate and load several XML files upon initialization. *Fast DDS* offers the following options:

- Load an XML file named *DEFAULT_FASTDDS_PROFILES.xml* located in the current execution path.
- Load an XML file which location is defined using the environment variable `FASTDDS_DEFAULT_PROFILES_FILE` (see [FASTDDS_DEFAULT_PROFILES_FILE](https://fast-dds.docs.eprosima.com/en/latest/fastdds/env_vars/env_vars.html#env-vars-fastdds-default-profiles-file)).
- Load the configuration parameters directly from the classes’ definitions without looking for the *DEFAULT_FASTDDS_PROFILES.xml* in the working directory (see [SKIP_DEFAULT_XML](https://fast-dds.docs.eprosima.com/en/latest/fastdds/env_vars/env_vars.html#env-vars-skip-default-xml)).
- Load directly the XML as a string data buffer.

An XML profile is defined by a unique name that is used to reference the XML profile during the creation of an [Entity](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/entity/entity.html#dds-layer-core-entity), the [Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport.html#comm-transports-configuration) configuration, or the [DynamicTypes](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/typeSupport/typeSupport.html#dds-layer-topic-dynamic-data-types) definition.

Both options can be complemented, i.e. it is possible to load multiple XML files but these must not have XML profiles with the same name. This section explains how to configure DDS entities using XML profiles. This includes the description of all the configuration values available for each of the XML profiles, as well as how to create complete XML files.

- [10.1. Creating an XML profiles file](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/making_xml_profiles.html) [10.1.1. Loading and applying profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/making_xml_profiles.html#loading-and-applying-profiles) [10.1.2. Get QoS from raw XML profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/making_xml_profiles.html#get-qos-from-raw-xml-profiles) [10.1.3. Rooted vs Standalone profiles definition](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/making_xml_profiles.html#rooted-vs-standalone-profiles-definition) [10.1.4. Modifying predefined XML profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/making_xml_profiles.html#modifying-predefined-xml-profiles) [10.1.5. Dynamic content by leveraging environment variables](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/making_xml_profiles.html#dynamic-content-by-leveraging-environment-variables)

[10.1.1. Loading and applying profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/making_xml_profiles.html#loading-and-applying-profiles)

[10.1.2. Get QoS from raw XML profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/making_xml_profiles.html#get-qos-from-raw-xml-profiles)

[10.1.3. Rooted vs Standalone profiles definition](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/making_xml_profiles.html#rooted-vs-standalone-profiles-definition)

[10.1.4. Modifying predefined XML profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/making_xml_profiles.html#modifying-predefined-xml-profiles)

[10.1.5. Dynamic content by leveraging environment variables](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/making_xml_profiles.html#dynamic-content-by-leveraging-environment-variables)

- [10.2. DomainParticipantFactory profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipantfactory.html) [10.2.1. DomainParticipantFactory XML attributes](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipantfactory.html#domainparticipantfactory-xml-attributes) [10.2.2. DomainParticipantFactory configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipantfactory.html#domainparticipantfactory-configuration)

[10.2.1. DomainParticipantFactory XML attributes](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipantfactory.html#domainparticipantfactory-xml-attributes)

[10.2.2. DomainParticipantFactory configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipantfactory.html#domainparticipantfactory-configuration)

- [10.3. DomainParticipant profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipant.html) [10.3.1. DomainParticipant XML attributes](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipant.html#domainparticipant-xml-attributes) [10.3.2. DomainParticipant configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipant.html#domainparticipant-configuration)

[10.3.1. DomainParticipant XML attributes](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipant.html#domainparticipant-xml-attributes)

[10.3.2. DomainParticipant configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/domainparticipant.html#domainparticipant-configuration)

- [10.4. DataWriter profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datawriter.html) [10.4.1. DataWriter XML attributes](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datawriter.html#datawriter-xml-attributes) [10.4.2. DataWriter configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datawriter.html#datawriter-configuration)

[10.4.1. DataWriter XML attributes](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datawriter.html#datawriter-xml-attributes)

[10.4.2. DataWriter configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datawriter.html#datawriter-configuration)

- [10.5. DataReader profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datareader.html) [10.5.1. DataReader XML attributes](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datareader.html#datareader-xml-attributes) [10.5.2. DataReader configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datareader.html#datareader-configuration)

[10.5.1. DataReader XML attributes](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datareader.html#datareader-xml-attributes)

[10.5.2. DataReader configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/datareader.html#datareader-configuration)

- [10.6. Topic profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/topic.html) [10.6.1. Topic XML attributes](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/topic.html#topic-xml-attributes) [10.6.2. Topic configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/topic.html#topic-configuration)

[10.6.1. Topic XML attributes](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/topic.html#topic-xml-attributes)

[10.6.2. Topic configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/topic.html#topic-configuration)

- [10.7. Transport descriptors](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/transports.html) [10.7.1. TLS Configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/transports.html#tls-configuration)

[10.7.1. TLS Configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/transports.html#tls-configuration)

- [10.8. Intra-process delivery profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/library_settings.html) [10.8.1. Intra-process delivery configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/library_settings.html#intra-process-delivery-configuration)

[10.8.1. Intra-process delivery configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/library_settings.html#intra-process-delivery-configuration)

- [10.9. Log profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/log.html) [10.9.1. ConsumerDataType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/log.html#consumerdatatype) [10.9.2. PropertyType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/log.html#propertytype)

[10.9.1. ConsumerDataType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/log.html#consumerdatatype)

[10.9.2. PropertyType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/log.html#propertytype)

- [10.10. Dynamic Types profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/dynamic_types.html) [10.10.1. XML Structure](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/dynamic_types.html#xml-structure) [10.10.2. Type definition](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/dynamic_types.html#type-definition) [10.10.3. Loading XML Types profile in *Fast DDS* application](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/dynamic_types.html#loading-xml-types-profile-in-fast-dds-application)

[10.10.1. XML Structure](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/dynamic_types.html#xml-structure)

[10.10.2. Type definition](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/dynamic_types.html#type-definition)

[10.10.3. Loading XML Types profile in *Fast DDS* application](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/dynamic_types.html#loading-xml-types-profile-in-fast-dds-application)

- [10.11. Common](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html) [10.11.1. LocatorListType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#locatorlisttype) [10.11.2. ExternalLocatorListType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#externallocatorlisttype) [10.11.3. PropertiesPolicyType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#propertiespolicytype) [10.11.4. DurationType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#durationtype) [10.11.5. TopicType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#topictype) [10.11.6. ThreadSettings](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#threadsettings) [10.11.7. BuiltinTransports](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#builtintransports) [10.11.8. QoS](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#qos) [10.11.9. HistoryMemoryPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#historymemorypolicy) [10.11.10. Allocation Configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#allocation-configuration) [10.11.11. Flow Controller Descriptors](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#flow-controller-descriptors)

[10.11.1. LocatorListType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#locatorlisttype)

[10.11.2. ExternalLocatorListType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#externallocatorlisttype)

[10.11.3. PropertiesPolicyType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#propertiespolicytype)

[10.11.4. DurationType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#durationtype)

[10.11.5. TopicType](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#topictype)

[10.11.6. ThreadSettings](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#threadsettings)

[10.11.7. BuiltinTransports](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#builtintransports)

[10.11.8. QoS](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#qos)

[10.11.9. HistoryMemoryPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#historymemorypolicy)

[10.11.10. Allocation Configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#allocation-configuration)

[10.11.11. Flow Controller Descriptors](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/common.html#flow-controller-descriptors)

- [10.12. Example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/example.html)
