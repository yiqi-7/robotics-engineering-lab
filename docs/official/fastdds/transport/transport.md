# 6. Transport Layer

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="transport-layer"></a>
<a id="comm-transports-configuration"></a>

The transport layer provides communication services between DDS entities, being responsible of actually sending and receiving messages over a physical transport. The DDS layer uses this service for both user data and discovery traffic communication. However, the DDS layer itself is transport independent, it defines a transport API and can run over any transport plugin that implements this API. This way, it is not restricted to a specific transport, and applications can choose the one that best suits their requirements, or create their own.

*eProsima Fast DDS* comes with five transports already implemented:

- **UDPv4**: UDP Datagram communication over IPv4. This transport is created by default on a new [DomainParticipant](../dds_layer/domain/domainParticipant/domainParticipant.md) if no specific transport configuration is given (see [UDP Transport](udp/udp.md)).
- **UDPv6**: UDP Datagram communication over IPv6 (see [UDP Transport](udp/udp.md)).
- **TCPv4**: TCP communication over IPv4 (see [TCP Transport](tcp/tcp.md)).
- **TCPv6**: TCP communication over IPv6 (see [TCP Transport](tcp/tcp.md)).
- **SHM**: Shared memory communication among entities running on the same host. This transport is created by default on a new [DomainParticipant](../dds_layer/domain/domainParticipant/domainParticipant.md) if no specific transport configuration is given (see [Shared Memory Transport](shared_memory/shared_memory.md)).

Although it is not part of the transport module, [intraprocess data delivery](intraprocess.md) and [data sharing delivery](datasharing.md) are also available to send messages between entities on some settings. The figure below shows a comparison between the different transports available in *Fast DDS*.

- [6.1. Transport API](transport_api.md) [6.1.1. TransportDescriptorInterface](transport_api.md) [6.1.2. TransportInterface](transport_api.md) [6.1.3. Locator](transport_api.md) [6.1.4. Chaining of transports](transport_api.md)

[6.1.1. TransportDescriptorInterface](transport_api.md)

[6.1.2. TransportInterface](transport_api.md)

[6.1.3. Locator](transport_api.md)

[6.1.4. Chaining of transports](transport_api.md)

- [6.2. UDP Transport](udp/udp.md) [6.2.1. UDPTransportDescriptor](udp/udp.md) [6.2.2. Enabling UDP Transport](udp/udp.md)

[6.2.1. UDPTransportDescriptor](udp/udp.md)

[6.2.2. Enabling UDP Transport](udp/udp.md)

- [6.3. TCP Transport](tcp/tcp.md) [6.3.1. TCPTransportDescriptor](tcp/tcp.md) [6.3.2. Enabling TCP Transport](tcp/tcp.md) [6.3.3. WAN or Internet Communication over TCPv4](tcp/tcp.md) [6.3.4. Delivery Mechanisms example](tcp/tcp.md)

[6.3.1. TCPTransportDescriptor](tcp/tcp.md)

[6.3.2. Enabling TCP Transport](tcp/tcp.md)

[6.3.3. WAN or Internet Communication over TCPv4](tcp/tcp.md)

[6.3.4. Delivery Mechanisms example](tcp/tcp.md)

- [6.4. Shared Memory Transport](shared_memory/shared_memory.md) [6.4.1. Definition of Concepts](shared_memory/shared_memory.md) [6.4.2. SharedMemTransportDescriptor](shared_memory/shared_memory.md) [6.4.3. Enabling Shared Memory Transport](shared_memory/shared_memory.md) [6.4.4. Delivery Mechanisms example](shared_memory/shared_memory.md)

[6.4.1. Definition of Concepts](shared_memory/shared_memory.md)

[6.4.2. SharedMemTransportDescriptor](shared_memory/shared_memory.md)

[6.4.3. Enabling Shared Memory Transport](shared_memory/shared_memory.md)

[6.4.4. Delivery Mechanisms example](shared_memory/shared_memory.md)

- [6.5. Data-sharing delivery](datasharing.md) [6.5.1. Overview](datasharing.md) [6.5.2. Constraints](datasharing.md) [6.5.3. Data-sharing delivery configuration](datasharing.md) [6.5.4. DataReader and DataWriter history coupling](datasharing.md)

[6.5.1. Overview](datasharing.md)

[6.5.2. Constraints](datasharing.md)

[6.5.3. Data-sharing delivery configuration](datasharing.md)

[6.5.4. DataReader and DataWriter history coupling](datasharing.md)

- [6.6. Intra-process delivery](intraprocess.md) [6.6.1. GUID Prefix considerations for intra-process delivery](intraprocess.md)

[6.6.1. GUID Prefix considerations for intra-process delivery](intraprocess.md)

- [6.7. TLS over TCP](tcp/tls.md) [6.7.1. TLS Verification Mode](tcp/tls.md) [6.7.2. TLS Options](tcp/tls.md) [6.7.3. TLS Handshake Role](tcp/tls.md)

[6.7.1. TLS Verification Mode](tcp/tls.md)

[6.7.2. TLS Options](tcp/tls.md)

[6.7.3. TLS Handshake Role](tcp/tls.md)

- [6.8. Low Bandwidth Transports Pro](low-bandwidth-transports.md) [6.8.1. Payload Compression Transport](low-bandwidth-transports.md) [6.8.2. Header Reduction Transport](low-bandwidth-transports.md) [6.8.3. Full example](low-bandwidth-transports.md)

[6.8.1. Payload Compression Transport](low-bandwidth-transports.md)

[6.8.2. Header Reduction Transport](low-bandwidth-transports.md)

[6.8.3. Full example](low-bandwidth-transports.md)

- [6.9. Listening Locators](listening_locators.md) [6.9.1. Adding Listening Locators](listening_locators.md) [6.9.2. Default Listening Locators](listening_locators.md) [6.9.3. Well Known Ports](listening_locators.md)

[6.9.1. Adding Listening Locators](listening_locators.md)

[6.9.2. Default Listening Locators](listening_locators.md)

[6.9.3. Well Known Ports](listening_locators.md)

- [6.10. Announced Locators](announced_locators.md) [6.10.1. Default Announced Locators](announced_locators.md) [6.10.2. External Locators](announced_locators.md)

[6.10.1. Default Announced Locators](announced_locators.md)

[6.10.2. External Locators](announced_locators.md)

- [6.11. Interface Whitelist](whitelist.md)
- [6.12. Interfaces configuration](interfaces.md) [6.12.1. Netmask filtering](interfaces.md) [6.12.2. Allowlist](interfaces.md) [6.12.3. Blocklist](interfaces.md)

[6.12.1. Netmask filtering](interfaces.md)

[6.12.2. Allowlist](interfaces.md)

[6.12.3. Blocklist](interfaces.md)

- [6.13. Disabling all Multicast Traffic](disabling_multicast.md)
