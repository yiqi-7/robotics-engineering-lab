# 3. DDS Layer

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/dds_layer.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="dds-layer"></a>
<a id="id1"></a>

*eProsima Fast DDS* exposes two different APIs to interact with the communication service at different levels. The main API is the Data Distribution Service (DDS) Data-Centric Publish-Subscribe (DCPS) Platform Independent Model (PIM) API, or DDS DCPS PIM for short, which is defined by the [Data Distribution Service (DDS) version 1.4 specification](https://www.omg.org/spec/DDS/1.4), to which *Fast DDS* complies. This section is devoted to explain the main characteristics and modes-of-use of this API under *Fast DDS*, providing an in depth explanation of the five modules into which it is divided:

- [Core](core/core.md): It defines the abstract classes and interfaces that are refined by the other modules. It also provides the Quality of Service (QoS) definitions, as well as support for the notification-based interaction style with the middleware.
- [Domain](domain/domain.md): It contains the [`DomainParticipant`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE) class that acts as an entry-point of the Service, as well as a factory for many of the classes. The [`DomainParticipant`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE) also acts as a container for the other objects that make up the Service.
- [Publisher](publisher/publisher.md): It describes the classes used on the publication side, including [`Publisher`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/publisher_class.html#_CPPv4N8eprosima7fastdds3dds9PublisherE) and [`DataWriter`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/datawriter.html#_CPPv4N8eprosima7fastdds3dds10DataWriterE) classes, as well as the [`PublisherListener`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/publisherlistener.html#_CPPv4N8eprosima7fastdds3dds17PublisherListenerE) and [`DataWriterListener`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/datawriterlistener.html#_CPPv4N8eprosima7fastdds3dds18DataWriterListenerE) interfaces.
- [Subscriber](subscriber/subscriber.md): It describes the classes used on the subscription side, including [`Subscriber`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriber_class.html#_CPPv4N8eprosima7fastdds3dds10SubscriberE) and [`DataReader`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#_CPPv4N8eprosima7fastdds3dds10DataReaderE) classes, as well as the [`SubscriberListener`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriberlistener.html#_CPPv4N8eprosima7fastdds3dds18SubscriberListenerE) and [`DataReaderListener`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderlistener.html#_CPPv4N8eprosima7fastdds3dds18DataReaderListenerE) interfaces.
- [Topic](topic/topic.md): It describes the classes used to define communication topics and data types, including [`Topic`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topic_class.html#_CPPv4N8eprosima7fastdds3dds5TopicE) and [`TopicDescription`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicdescription.html#_CPPv4N8eprosima7fastdds3dds16TopicDescriptionE) classes, as well as [`TypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/typesupport.html#_CPPv4N8eprosima7fastdds3dds11TypeSupportE), and the [`TopicListener`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topiclistener.html#_CPPv4N8eprosima7fastdds3dds13TopicListenerE) interface.

- [3.1. Core](core/core.md) [3.1.1. Entity](core/entity/entity.md) [3.1.2. Policy](core/policy/policy.md) [3.1.3. Status](core/status/status.md) [3.1.4. Conditions and Wait-sets](core/waitsets/waitsets.md)

[3.1.1. Entity](core/entity/entity.md)

[3.1.2. Policy](core/policy/policy.md)

[3.1.3. Status](core/status/status.md)

[3.1.4. Conditions and Wait-sets](core/waitsets/waitsets.md)

- [3.2. Domain](domain/domain.md) [3.2.1. DomainParticipant](domain/domainParticipant/domainParticipant.md) [3.2.2. DomainParticipantListener](domain/domainParticipantListener/domainParticipantListener.md) [3.2.3. DomainParticipantFactory](domain/domainParticipantFactory/domainParticipantFactory.md) [3.2.4. Creating a DomainParticipant](domain/domainParticipant/createDomainParticipant.md) [3.2.5. Partitions](domain/domainParticipant/partition.md)

[3.2.1. DomainParticipant](domain/domainParticipant/domainParticipant.md)

[3.2.2. DomainParticipantListener](domain/domainParticipantListener/domainParticipantListener.md)

[3.2.3. DomainParticipantFactory](domain/domainParticipantFactory/domainParticipantFactory.md)

[3.2.4. Creating a DomainParticipant](domain/domainParticipant/createDomainParticipant.md)

[3.2.5. Partitions](domain/domainParticipant/partition.md)

- [3.3. Publisher](publisher/publisher.md) [3.3.1. Publisher](publisher/publisher/publisher.md) [3.3.2. PublisherListener](publisher/publisherListener/publisherListener.md) [3.3.3. Creating a Publisher](publisher/publisher/createPublisher.md) [3.3.4. DataWriter](publisher/dataWriter/dataWriter.md) [3.3.5. DataWriterListener](publisher/dataWriterListener/dataWriterListener.md) [3.3.6. Creating a DataWriter](publisher/dataWriter/createDataWriter.md) [3.3.7. Publishing data](publisher/dataWriter/publishingData.md)

[3.3.1. Publisher](publisher/publisher/publisher.md)

[3.3.2. PublisherListener](publisher/publisherListener/publisherListener.md)

[3.3.3. Creating a Publisher](publisher/publisher/createPublisher.md)

[3.3.4. DataWriter](publisher/dataWriter/dataWriter.md)

[3.3.5. DataWriterListener](publisher/dataWriterListener/dataWriterListener.md)

[3.3.6. Creating a DataWriter](publisher/dataWriter/createDataWriter.md)

[3.3.7. Publishing data](publisher/dataWriter/publishingData.md)

- [3.4. Subscriber](subscriber/subscriber.md) [3.4.1. Subscriber](subscriber/subscriber/subscriber.md) [3.4.2. SubscriberListener](subscriber/subscriberListener/subscriberListener.md) [3.4.3. Creating a Subscriber](subscriber/subscriber/createSubscriber.md) [3.4.4. DataReader](subscriber/dataReader/dataReader.md) [3.4.5. DataReaderListener](subscriber/dataReaderListener/dataReaderListener.md) [3.4.6. Creating a DataReader](subscriber/dataReader/createDataReader.md) [3.4.7. SampleInfo](subscriber/sampleInfo/sampleInfo.md) [3.4.8. Accessing received data](subscriber/dataReader/readingData.md)

[3.4.1. Subscriber](subscriber/subscriber/subscriber.md)

[3.4.2. SubscriberListener](subscriber/subscriberListener/subscriberListener.md)

[3.4.3. Creating a Subscriber](subscriber/subscriber/createSubscriber.md)

[3.4.4. DataReader](subscriber/dataReader/dataReader.md)

[3.4.5. DataReaderListener](subscriber/dataReaderListener/dataReaderListener.md)

[3.4.6. Creating a DataReader](subscriber/dataReader/createDataReader.md)

[3.4.7. SampleInfo](subscriber/sampleInfo/sampleInfo.md)

[3.4.8. Accessing received data](subscriber/dataReader/readingData.md)

- [3.5. Topic](topic/topic.md) [3.5.1. Topics, keys and instances](topic/instances.md) [3.5.2. TopicDescription](topic/topicDescription/topicDescription.md) [3.5.3. Topic](topic/topic/topic.md) [3.5.4. ContentFilteredTopic](topic/contentFilteredTopic/contentFilteredTopic.md) [3.5.5. TopicListener](topic/topicListener/topicListener.md) [3.5.6. Definition of data types](topic/typeSupport/typeSupport.md) [3.5.7. Creating a Topic](topic/topic/createTopic.md) [3.5.8. Filtering data on a Topic](topic/contentFilteredTopic/createContentFilteredTopic.md) [3.5.9. The default SQL-like filter](topic/contentFilteredTopic/defaultFilter.md) [3.5.10. Using custom filters](topic/contentFilteredTopic/customFilters.md) [3.5.11. Where is filtering applied: writer vs reader side](topic/contentFilteredTopic/writerFiltering.md) [3.5.12. Fast DDS-Gen for data types source code generation](topic/fastddsgen/fastddsgen.md)

[3.5.1. Topics, keys and instances](topic/instances.md)

[3.5.2. TopicDescription](topic/topicDescription/topicDescription.md)

[3.5.3. Topic](topic/topic/topic.md)

[3.5.4. ContentFilteredTopic](topic/contentFilteredTopic/contentFilteredTopic.md)

[3.5.5. TopicListener](topic/topicListener/topicListener.md)

[3.5.6. Definition of data types](topic/typeSupport/typeSupport.md)

[3.5.7. Creating a Topic](topic/topic/createTopic.md)

[3.5.8. Filtering data on a Topic](topic/contentFilteredTopic/createContentFilteredTopic.md)

[3.5.9. The default SQL-like filter](topic/contentFilteredTopic/defaultFilter.md)

[3.5.10. Using custom filters](topic/contentFilteredTopic/customFilters.md)

[3.5.11. Where is filtering applied: writer vs reader side](topic/contentFilteredTopic/writerFiltering.md)

[3.5.12. Fast DDS-Gen for data types source code generation](topic/fastddsgen/fastddsgen.md)
