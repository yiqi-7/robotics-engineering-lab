# 17. RPC over DDS Pro

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/rpc_dds/rpc_dds_intro.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="rpc-over-dds-pro"></a>
<a id="rpc-dds-intro"></a>

*Remote Procedure Calls* (see [RPC over DDS specification](https://www.omg.org/spec/DDS-RPC/1.0/PDF)), also known as RPC, is a type of bidirectional communication, used in a request-reply pattern, that can be implemented using DDS entities such as DomainParticipants, Topics, DataWriters and DataReaders.

The RPC architecture is based on the client-server model: the client sends a request to the server, and the server sends one response (reply) back to the client.

The RPC specification provides two different APIs to build RPC over DDS applications:

- *A low-level request/reply API* (see [RPC over DDS Request-Reply API overview](request_reply/request_reply_api_intro.md)), which is based on the DDS API. Clients and Servers are modeled by a *Requester* or *Replier* entities, respectively, and created from a DomainParticipant. Each *Requester* and *Replier* contains a DataWriter and DataReader to send and receive samples. Requester sends request samples to the the Replier through a request topic, and the Replier, after processing the data and computing the result of the operation, sends reply samples back to the Requester through a different topic (reply topic). This API is intended to be used internally by the *Fast DDS-Gen* tool, so it is not recommended to be used directly by the user.
- *A high-level function-call style based API*, built on top of the request/reply API, and generated automatically by the *Fast DDS-Gen* tool from an IDL file, containing an interface with the operations to be used by both client and server (see [IDL interfaces](../fastddsgen/interfaces/introduction.md)). This high level API is intended to be used to implement RPC applications with multiple data flows, including data streaming in both client and server sides, as described in [RPC Data Streaming](data_streaming/rpc_data_streaming_intro.md). Once the user declares the methods in the IDL file, *Fast DDS-Gen* generates the source code required to make remote invokations in a function-call, user-friendly style, and provides a source file to allow the user to implement the operations in the server side:

![RPC over DDS API comparison](../assets/rpc_diagrams.png)

- [17.1. RPC over DDS Request-Reply API overview](request_reply/request_reply_api_intro.md) [17.1.1. RPC Service](request_reply/rpc_service.md) [17.1.2. RPC Replier](request_reply/rpc_replier.md) [17.1.3. RPC Requester](request_reply/rpc_requester.md)

[17.1.1. RPC Service](request_reply/rpc_service.md)

[17.1.2. RPC Replier](request_reply/rpc_replier.md)

[17.1.3. RPC Requester](request_reply/rpc_requester.md)

- [17.2. Exceptions](exceptions/rpc_exceptions.md)
- [17.3. RPC Data Streaming](data_streaming/rpc_data_streaming_intro.md) [17.3.1. Data Streaming scenarios](data_streaming/rpc_data_streaming_intro.md) [17.3.2. Data Streaming interfaces](data_streaming/rpc_data_streaming_intro.md)

[17.3.1. Data Streaming scenarios](data_streaming/rpc_data_streaming_intro.md)

[17.3.2. Data Streaming interfaces](data_streaming/rpc_data_streaming_intro.md)
