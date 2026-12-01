# 17.1. RPC over DDS Request-Reply API overview

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/rpc_dds/request_reply/request_reply_api_intro.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="rpc-over-dds-request-reply-api-overview"></a>
<a id="request-reply-api-intro"></a>

*Fast DDS* [DomainParticipant](../../dds_layer/domain/domainParticipant/domainParticipant.md) provides a high-level Request-Reply API to create all the DDS entities required for RPC over DDS communication. The API provides methods for creating and deleting three types of entities:

- [`Service`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4N8eprosima7fastdds3dds3rpc7ServiceE): Represents the subset of DDS entities associated with a DomainParticipant that participate in the same RPC Request/Reply communication. This includes the topics where Requests and Replies are published and the endpoints responsible for publishing and receiving Requests and Replies, which are grouped in Requesters and Repliers.
- [`Requester`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/requester.html#_CPPv4N8eprosima7fastdds3dds3rpc9RequesterE): Represents the subset of DDS entities, associated with a Service instance, responsible for processing samples on the client side. This includes a [DataWriter](../../dds_layer/publisher/dataWriter/dataWriter.md) for publishing Request samples and a [DataReader](../../dds_layer/subscriber/dataReader/dataReader.md) for receiving Reply samples.
- [`Replier`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/replier.html#_CPPv4N8eprosima7fastdds3dds3rpc7ReplierE): Represents the subset of DDS entities, associated with a Service instance, responsible for processing samples on the server side. This includes a DataWriter for publishing Reply samples and a DataReader for receiving Request samples.

All these entities inherit from the abstract base class [`RPCEntity`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/rpcentity.html#_CPPv4N8eprosima7fastdds3dds3rpc9RPCEntityE), which represents a generic entity in the context of RPC over DDS communication. According to RPC over DDS Standard, each entity has two different states: enabled and disabled. A disabled entity is an entity that has been created but is ignored by the middleware, so it does not participate in the communication.

User can enable and disable an entity using [`enable()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/rpcentity.html#_CPPv4N8eprosima7fastdds3dds3rpc9RPCEntity6enableEv) and [`close()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/rpcentity.html#_CPPv4N8eprosima7fastdds3dds3rpc9RPCEntity5closeEv) methods, respectively. Internally, when an entity is enabled, the middleware creates the DDS entities associated with it. Similarly, when an entity is disabled, the middleware deletes their DDS entities.

Note

Trying to use an RPC entity (Requester or Replier) for RPC communication when it is disabled will return an error. The user can check if an entity is enabled using [`is_enabled()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/rpcentity.html#_CPPv4NK8eprosima7fastdds3dds3rpc9RPCEntity10is_enabledEv) method.

To match a request with a reply, Requesters and Repliers use a correlation mechanism. When a Request sample is sent, Requester associates a unique identifier to it represented by [`RequestInfo`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/requestinfo.html#_CPPv4N8eprosima7fastdds3dds3rpc11RequestInfoE) struct.

This identifier contains a [`SampleIdentity`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/SampleIdentity/SampleIdentity.html#_CPPv4N8eprosima7fastdds4rtps14SampleIdentityE) instance, which is formed by the Requester’s DataWriter [`Guid_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/Guid/GUID_t.html#_CPPv4N8eprosima7fastdds4rtps6GUID_tE) and a sequence number, and can be accessed through [`related_sample_identity`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo23related_sample_identityE) member. When a Replier takes a new received Request sample, it extracts the [`related_sample_identity`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo23related_sample_identityE) information and uses it to create a new [`RequestInfo`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/requestinfo.html#_CPPv4N8eprosima7fastdds3dds3rpc11RequestInfoE) which is then associated to the Reply sample. The Replier can use the [`has_more_replies`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo16has_more_repliesE) field to indicate that additional replies for the same request will be sent. The Requester can take special actions when that field is set.

[`RequestInfo`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/requestinfo.html#_CPPv4N8eprosima7fastdds3dds3rpc11RequestInfoE) works like a way to match a Reply with a previously sent Request: when a Requester receives a Reply sample, correlation of Requests and Replies is done by comparing both [`RequestInfo`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/requestinfo.html#_CPPv4N8eprosima7fastdds3dds3rpc11RequestInfoE) instances. If they are the same, the Reply sample is associated with the Request sample.

A request/reply communication can be established between different DomainParticipants on the same domain if they have Requesters and Repliers in the same Service. In a multiple Requester scenario (for example, one Requester per DomainParticipant), reply samples sent by each Replier will be received by all Requester’s DataReaders, whether it corresponds to a request sample sent by its associated Requester or not. Replier adds to each reply sample the [`Guid_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/Guid/GUID_t.html#_CPPv4N8eprosima7fastdds4rtps6GUID_tE) of the DataWriter which sent its associated request sample, so reply samples are filtered on Requester side creating a [`ContentFilteredTopic`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/contentfilteredtopic.html#_CPPv4N8eprosima7fastdds3dds20ContentFilteredTopicE) from the Reply Topic. The content filtered topic filters reply samples comparing the DataReader’s [`GuidPrefix_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/GuidPrefix_t/GuidPrefix_t.html#_CPPv4N8eprosima7fastdds4rtps12GuidPrefix_tE) with the [`GuidPrefix_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/GuidPrefix_t/GuidPrefix_t.html#_CPPv4N8eprosima7fastdds4rtps12GuidPrefix_tE) of the received [`related_sample_identity`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo23related_sample_identityE), so only replier samples associated to request samples sent by the same DomainParticipant are received. When a Requester is created, its DataReader is created from this [`ContentFilteredTopic`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/contentfilteredtopic.html#_CPPv4N8eprosima7fastdds3dds20ContentFilteredTopicE) instance.

- [17.1.1. RPC Service](rpc_service.md) [17.1.1.1. Service types](rpc_service.md) [17.1.1.2. Creating and deleting a Service](rpc_service.md) [17.1.1.3. Enabling and disabling a Service](rpc_service.md) [17.1.1.4. Example](rpc_service.md)

[17.1.1.1. Service types](rpc_service.md)

[17.1.1.2. Creating and deleting a Service](rpc_service.md)

[17.1.1.3. Enabling and disabling a Service](rpc_service.md)

[17.1.1.4. Example](rpc_service.md)

- [17.1.2. RPC Replier](rpc_replier.md) [17.1.2.1. Creating a Replier](rpc_replier.md) [17.1.2.2. Enabling and disabling a Replier](rpc_replier.md) [17.1.2.3. Deleting a Replier](rpc_replier.md) [17.1.2.4. Sending and receiving samples](rpc_replier.md) [17.1.2.5. Example](rpc_replier.md)

[17.1.2.1. Creating a Replier](rpc_replier.md)

[17.1.2.2. Enabling and disabling a Replier](rpc_replier.md)

[17.1.2.3. Deleting a Replier](rpc_replier.md)

[17.1.2.4. Sending and receiving samples](rpc_replier.md)

[17.1.2.5. Example](rpc_replier.md)

- [17.1.3. RPC Requester](rpc_requester.md) [17.1.3.1. Creating a Requester](rpc_requester.md) [17.1.3.2. Enabling and disabling a Requester](rpc_requester.md) [17.1.3.3. Deleting a Requester](rpc_requester.md) [17.1.3.4. Sending and receiving samples](rpc_requester.md) [17.1.3.5. Example](rpc_requester.md)

[17.1.3.1. Creating a Requester](rpc_requester.md)

[17.1.3.2. Enabling and disabling a Requester](rpc_requester.md)

[17.1.3.3. Deleting a Requester](rpc_requester.md)

[17.1.3.4. Sending and receiving samples](rpc_requester.md)

[17.1.3.5. Example](rpc_requester.md)
