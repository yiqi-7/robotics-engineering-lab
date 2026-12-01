# 19.1. Frequently Asked Getting Started Questions

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/faq/getting_started/getting_started.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="frequently-asked-getting-started-questions"></a>
<a id="freq-getting-started-questions"></a>

What is DDS? The Data Distribution Service (DDS) is a data-centric communication protocol used for distributed software application communications. For further information, refer to [What is DDS?](../../getting_started/definitions.md).

What are the key entities of a DDS? These are the basic entities of a DDS: [Publisher](../../dds_layer/publisher/publisher/publisher.md), [Subscriber](../../dds_layer/subscriber/subscriber/subscriber.md), [DataReader](../../dds_layer/subscriber/dataReader/dataReader.md), [DataWriter](../../dds_layer/publisher/dataWriter/dataWriter.md), [Topic](../../dds_layer/topic/topic.md), [domain](../../dds_layer/domain/domain.md). For further information, refer to [What is DDS?](../../getting_started/definitions.md).

What is the primary purpose of using Quality of Service (QoS) in DDS? DDS uses QoS to define the behavioral characteristics of DDS Entities. QoS are comprised of individual QoS policies (objects of type deriving from QoSPolicy). For further information, refer to [What is DDS?](../../getting_started/definitions.md).

What is the primary responsibility of a DDS Publisher entity? [`Publisher`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/publisher_class.html#_CPPv4N8eprosima7fastdds3dds9PublisherE). It is the Data-Centric Publish Subscribe entity in charge of the creation and configuration of the DataWriters it implements. The [`DataWriter`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/datawriter.html#_CPPv4N8eprosima7fastdds3dds10DataWriterE) is the entity in charge of the actual publication of the messages. Each one will have an assigned Topic under which the messages are published. For further information, refer to [Publisher](../../dds_layer/publisher/publisher.md).

What is the primary responsibility of a DDS Subscriber entity? [`Subscriber`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriber_class.html#_CPPv4N8eprosima7fastdds3dds10SubscriberE). It is the DCPS [Entity](../../dds_layer/core/entity/entity.md) in charge of receiving the data published under the topics to which it subscribes. It serves one or more [`DataReader`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#_CPPv4N8eprosima7fastdds3dds10DataReaderE) objects, which are responsible for communicating the availability of new data to the application. For further information, refer to [Subscriber](../../dds_layer/subscriber/subscriber.md).

What is the primary function of a DDS Domain? [domain](../../dds_layer/domain/domain.md). This is the concept used to link all publishers and subscribers, belonging to one or more applications, which exchange data under different topics. These individual applications that participate in a domain are called [`DomainParticipant`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE). The DDS Domain is identified by a domain ID. Domains create logical separations among the entities that share a common communication infrastructure. They isolate applications running in the same domain from applications running on different domains. For further information, refer to [Domain](../../dds_layer/domain/domain.md).

What is RTPS? The Real-Time Publish Subscribe (RTPS) protocol, developed to support DDS applications, is a publication-subscription communication middleware over transports such as UDP/IP. RTPS supports unicast and multicast communications, organizing communication within independent domains containing RTPSParticipants, which use RTPSWriters to send data and RTPSReaders to receive data, all centered around Topics that label exchanged data. For further information, refer to [What is RTPS?](../../getting_started/definitions.md).

What type of communication does RTPS support? It is designed to support both unicast and multicast communications. For further information, refer to [What is RTPS?](../../getting_started/definitions.md).

What is the maximum number of endpoints that a single RTPSParticipant can have? A `RTPSParticipant` can have any number of writer and reader endpoints. For further information, refer to [What is RTPS?](../../getting_started/definitions.md).

What is the primary mechanism by which RTPS participants exchange data, and what role do topics play in this process? Communication revolves around Topics, which define and label the data being exchanged. The topics do not belong to a specific participant. The participant, through the RTPSWriters, makes changes in the data published under a topic, and through the RTPSReaders receives the data associated with the topics to which it subscribes. The communication unit is called Change, which represents an update in the data that is written under a Topic. RTPSReaders/RTPSWriters register these changes on their History, a data structure that serves as a cache for recent changes. For further information, refer to [What is RTPS?](../../getting_started/definitions.md).
