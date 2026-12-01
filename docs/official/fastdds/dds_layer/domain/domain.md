# 3.2. Domain

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domain.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="domain"></a>
<a id="dds-layer-domain"></a>

A domain represents a separate communication plane. It creates a logical separation among the Entities that share a common communication infrastructure. Conceptually, it can be seen as a *virtual network* linking all applications running on the same domain and isolating them from applications running on different domains. This way, several independent distributed applications can coexist in the same physical network without interfering, or even being aware of each other.

Every domain has a unique identifier, called domainId, that is implemented as a `uint32` value. Applications that share this domainId belong to the same domain and will be able to communicate.

For an application to be added to a domain, it must create an instance of [DomainParticipant](domainParticipant/domainParticipant.md) with the appropriate domainId. Instances of DomainParticipant are created through the [DomainParticipantFactory](domainParticipantFactory/domainParticipantFactory.md) singleton.

[Partitions](domainParticipant/partition.md) introduce another entity isolation level within the domain. While DomainParticipant will be able to communicate with each other if they are in the same domain, it is still possible to isolate their [Publishers](../publisher/publisher/publisher.md) and [Subscribers](../subscriber/subscriber/subscriber.md) assigning them to different [Partitions](domainParticipant/partition.md).

Domain class diagram

- [3.2.1. DomainParticipant](domainParticipant/domainParticipant.md) [3.2.1.1. DomainParticipantQos](domainParticipant/domainParticipant.md) [3.2.1.1.1. Default DomainParticipantQos](domainParticipant/domainParticipant.md) [3.2.1.2. DomainParticipantExtendedQos](domainParticipant/domainParticipant.md)

[3.2.1.1. DomainParticipantQos](domainParticipant/domainParticipant.md) [3.2.1.1.1. Default DomainParticipantQos](domainParticipant/domainParticipant.md)

[3.2.1.2. DomainParticipantExtendedQos](domainParticipant/domainParticipant.md)

- [3.2.2. DomainParticipantListener](domainParticipantListener/domainParticipantListener.md)
- [3.2.3. DomainParticipantFactory](domainParticipantFactory/domainParticipantFactory.md) [3.2.3.1. DomainParticipantFactoryQos](domainParticipantFactory/domainParticipantFactory.md) [3.2.3.2. Loading profiles from an XML file](domainParticipantFactory/domainParticipantFactory.md)

[3.2.3.1. DomainParticipantFactoryQos](domainParticipantFactory/domainParticipantFactory.md)

[3.2.3.2. Loading profiles from an XML file](domainParticipantFactory/domainParticipantFactory.md)

- [3.2.4. Creating a DomainParticipant](domainParticipant/createDomainParticipant.md) [3.2.4.1. Profile based creation of a DomainParticipant](domainParticipant/createDomainParticipant.md) [3.2.4.2. Default profile DomainParticipant creation](domainParticipant/createDomainParticipant.md) [3.2.4.3. Deleting a DomainParticipant](domainParticipant/createDomainParticipant.md)

[3.2.4.1. Profile based creation of a DomainParticipant](domainParticipant/createDomainParticipant.md)

[3.2.4.2. Default profile DomainParticipant creation](domainParticipant/createDomainParticipant.md)

[3.2.4.3. Deleting a DomainParticipant](domainParticipant/createDomainParticipant.md)

- [3.2.5. Partitions](domainParticipant/partition.md) [3.2.5.1. Wildcards in Partitions](domainParticipant/partition.md) [3.2.5.2. Full example](domainParticipant/partition.md)

[3.2.5.1. Wildcards in Partitions](domainParticipant/partition.md)

[3.2.5.2. Full example](domainParticipant/partition.md)
