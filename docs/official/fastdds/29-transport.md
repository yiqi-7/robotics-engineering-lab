# 6. Transport Layer

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：指向本次已镜像页面的链接已改为本地文件，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

The transport layer provides communication services between DDS entities, being responsible of actually sending and receiving messages over a physical transport. The DDS layer uses this service for both user data and discovery traffic communication. However, the DDS layer itself is transport independent, it defines a transport API and can run over any transport plugin that implements this API. This way, it is not restricted to a specific transport, and applications can choose the one that best suits their requirements, or create their own.

*eProsima Fast DDS* comes with five transports already implemented:

- **UDPv4**: UDP Datagram communication over IPv4. This transport is created by default on a new [DomainParticipant](01-domain-participant.md) if no specific transport configuration is given (see [UDP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#transport-udp-udp)).
- **UDPv6**: UDP Datagram communication over IPv6 (see [UDP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#transport-udp-udp)).
- **TCPv4**: TCP communication over IPv4 (see [TCP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#transport-tcp-tcp)).
- **TCPv6**: TCP communication over IPv6 (see [TCP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#transport-tcp-tcp)).
- **SHM**: Shared memory communication among entities running on the same host. This transport is created by default on a new [DomainParticipant](01-domain-participant.md) if no specific transport configuration is given (see [Shared Memory Transport](19-shared-memory.md)).

Although it is not part of the transport module, [intraprocess data delivery](21-intraprocess.md) and [data sharing delivery](20-data-sharing.md) are also available to send messages between entities on some settings. The figure below shows a comparison between the different transports available in *Fast DDS*.

- [6.1. Transport API](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html) [6.1.1. TransportDescriptorInterface](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html#transportdescriptorinterface) [6.1.2. TransportInterface](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html#transportinterface) [6.1.3. Locator](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html#locator) [6.1.4. Chaining of transports](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html#chaining-of-transports)

[6.1.1. TransportDescriptorInterface](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html#transportdescriptorinterface)

[6.1.2. TransportInterface](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html#transportinterface)

[6.1.3. Locator](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html#locator)

[6.1.4. Chaining of transports](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html#chaining-of-transports)

- [6.2. UDP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html) [6.2.1. UDPTransportDescriptor](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#udptransportdescriptor) [6.2.2. Enabling UDP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#enabling-udp-transport)

[6.2.1. UDPTransportDescriptor](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#udptransportdescriptor)

[6.2.2. Enabling UDP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#enabling-udp-transport)

- [6.3. TCP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html) [6.3.1. TCPTransportDescriptor](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#tcptransportdescriptor) [6.3.2. Enabling TCP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#enabling-tcp-transport) [6.3.3. WAN or Internet Communication over TCPv4](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#wan-or-internet-communication-over-tcpv4) [6.3.4. Delivery Mechanisms example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#delivery-mechanisms-example)

[6.3.1. TCPTransportDescriptor](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#tcptransportdescriptor)

[6.3.2. Enabling TCP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#enabling-tcp-transport)

[6.3.3. WAN or Internet Communication over TCPv4](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#wan-or-internet-communication-over-tcpv4)

[6.3.4. Delivery Mechanisms example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#delivery-mechanisms-example)

- [6.4. Shared Memory Transport](19-shared-memory.md) [6.4.1. Definition of Concepts](19-shared-memory.md) [6.4.2. SharedMemTransportDescriptor](19-shared-memory.md) [6.4.3. Enabling Shared Memory Transport](19-shared-memory.md) [6.4.4. Delivery Mechanisms example](19-shared-memory.md)

[6.4.1. Definition of Concepts](19-shared-memory.md)

[6.4.2. SharedMemTransportDescriptor](19-shared-memory.md)

[6.4.3. Enabling Shared Memory Transport](19-shared-memory.md)

[6.4.4. Delivery Mechanisms example](19-shared-memory.md)

- [6.5. Data-sharing delivery](20-data-sharing.md) [6.5.1. Overview](20-data-sharing.md) [6.5.2. Constraints](20-data-sharing.md) [6.5.3. Data-sharing delivery configuration](20-data-sharing.md) [6.5.4. DataReader and DataWriter history coupling](20-data-sharing.md)

[6.5.1. Overview](20-data-sharing.md)

[6.5.2. Constraints](20-data-sharing.md)

[6.5.3. Data-sharing delivery configuration](20-data-sharing.md)

[6.5.4. DataReader and DataWriter history coupling](20-data-sharing.md)

- [6.6. Intra-process delivery](21-intraprocess.md) [6.6.1. GUID Prefix considerations for intra-process delivery](21-intraprocess.md)

[6.6.1. GUID Prefix considerations for intra-process delivery](21-intraprocess.md)

- [6.7. TLS over TCP](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html) [6.7.1. TLS Verification Mode](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-verification-mode) [6.7.2. TLS Options](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-options) [6.7.3. TLS Handshake Role](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-handshake-role)

[6.7.1. TLS Verification Mode](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-verification-mode)

[6.7.2. TLS Options](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-options)

[6.7.3. TLS Handshake Role](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-handshake-role)

- [6.8. Low Bandwidth Transports Pro](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html) [6.8.1. Payload Compression Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#payload-compression-transport) [6.8.2. Header Reduction Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#header-reduction-transport) [6.8.3. Full example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#full-example)

[6.8.1. Payload Compression Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#payload-compression-transport)

[6.8.2. Header Reduction Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#header-reduction-transport)

[6.8.3. Full example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#full-example)

- [6.9. Listening Locators](26-listening-locators.md) [6.9.1. Adding Listening Locators](26-listening-locators.md) [6.9.2. Default Listening Locators](26-listening-locators.md) [6.9.3. Well Known Ports](26-listening-locators.md)

[6.9.1. Adding Listening Locators](26-listening-locators.md)

[6.9.2. Default Listening Locators](26-listening-locators.md)

[6.9.3. Well Known Ports](26-listening-locators.md)

- [6.10. Announced Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html) [6.10.1. Default Announced Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html#default-announced-locators) [6.10.2. External Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html#external-locators)

[6.10.1. Default Announced Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html#default-announced-locators)

[6.10.2. External Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html#external-locators)

- [6.11. Interface Whitelist](25-whitelist.md)
- [6.12. Interfaces configuration](24-interfaces.md) [6.12.1. Netmask filtering](24-interfaces.md) [6.12.2. Allowlist](24-interfaces.md) [6.12.3. Blocklist](24-interfaces.md)

[6.12.1. Netmask filtering](24-interfaces.md)

[6.12.2. Allowlist](24-interfaces.md)

[6.12.3. Blocklist](24-interfaces.md)

- [6.13. Disabling all Multicast Traffic](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/disabling_multicast.html)
