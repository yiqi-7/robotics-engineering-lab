# 6. Transport Layer

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。

---

The transport layer provides communication services between DDS entities, being responsible of actually sending and receiving messages over a physical transport. The DDS layer uses this service for both user data and discovery traffic communication. However, the DDS layer itself is transport independent, it defines a transport API and can run over any transport plugin that implements this API. This way, it is not restricted to a specific transport, and applications can choose the one that best suits their requirements, or create their own.

*eProsima Fast DDS* comes with five transports already implemented:

- **UDPv4**: UDP Datagram communication over IPv4. This transport is created by default on a new [DomainParticipant](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html#dds-layer-domainparticipant) if no specific transport configuration is given (see [UDP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#transport-udp-udp)).
- **UDPv6**: UDP Datagram communication over IPv6 (see [UDP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#transport-udp-udp)).
- **TCPv4**: TCP communication over IPv4 (see [TCP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#transport-tcp-tcp)).
- **TCPv6**: TCP communication over IPv6 (see [TCP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#transport-tcp-tcp)).
- **SHM**: Shared memory communication among entities running on the same host. This transport is created by default on a new [DomainParticipant](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html#dds-layer-domainparticipant) if no specific transport configuration is given (see [Shared Memory Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html#transport-sharedmemory-sharedmemory)).

Although it is not part of the transport module, [intraprocess data delivery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/intraprocess.html#intraprocess-delivery) and [data sharing delivery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html#datasharing-delivery) are also available to send messages between entities on some settings. The figure below shows a comparison between the different transports available in *Fast DDS*.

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

- [6.4. Shared Memory Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html) [6.4.1. Definition of Concepts](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html#definition-of-concepts) [6.4.2. SharedMemTransportDescriptor](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html#sharedmemtransportdescriptor) [6.4.3. Enabling Shared Memory Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html#enabling-shared-memory-transport) [6.4.4. Delivery Mechanisms example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html#delivery-mechanisms-example)

[6.4.1. Definition of Concepts](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html#definition-of-concepts)

[6.4.2. SharedMemTransportDescriptor](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html#sharedmemtransportdescriptor)

[6.4.3. Enabling Shared Memory Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html#enabling-shared-memory-transport)

[6.4.4. Delivery Mechanisms example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/shared_memory/shared_memory.html#delivery-mechanisms-example)

- [6.5. Data-sharing delivery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html) [6.5.1. Overview](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html#overview) [6.5.2. Constraints](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html#constraints) [6.5.3. Data-sharing delivery configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html#data-sharing-delivery-configuration) [6.5.4. DataReader and DataWriter history coupling](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html#datareader-and-datawriter-history-coupling)

[6.5.1. Overview](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html#overview)

[6.5.2. Constraints](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html#constraints)

[6.5.3. Data-sharing delivery configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html#data-sharing-delivery-configuration)

[6.5.4. DataReader and DataWriter history coupling](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/datasharing.html#datareader-and-datawriter-history-coupling)

- [6.6. Intra-process delivery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/intraprocess.html) [6.6.1. GUID Prefix considerations for intra-process delivery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/intraprocess.html#guid-prefix-considerations-for-intra-process-delivery)

[6.6.1. GUID Prefix considerations for intra-process delivery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/intraprocess.html#guid-prefix-considerations-for-intra-process-delivery)

- [6.7. TLS over TCP](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html) [6.7.1. TLS Verification Mode](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-verification-mode) [6.7.2. TLS Options](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-options) [6.7.3. TLS Handshake Role](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-handshake-role)

[6.7.1. TLS Verification Mode](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-verification-mode)

[6.7.2. TLS Options](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-options)

[6.7.3. TLS Handshake Role](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tls.html#tls-handshake-role)

- [6.8. Low Bandwidth Transports Pro](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html) [6.8.1. Payload Compression Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#payload-compression-transport) [6.8.2. Header Reduction Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#header-reduction-transport) [6.8.3. Full example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#full-example)

[6.8.1. Payload Compression Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#payload-compression-transport)

[6.8.2. Header Reduction Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#header-reduction-transport)

[6.8.3. Full example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/low-bandwidth-transports.html#full-example)

- [6.9. Listening Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html) [6.9.1. Adding Listening Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html#adding-listening-locators) [6.9.2. Default Listening Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html#default-listening-locators) [6.9.3. Well Known Ports](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html#well-known-ports)

[6.9.1. Adding Listening Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html#adding-listening-locators)

[6.9.2. Default Listening Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html#default-listening-locators)

[6.9.3. Well Known Ports](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html#well-known-ports)

- [6.10. Announced Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html) [6.10.1. Default Announced Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html#default-announced-locators) [6.10.2. External Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html#external-locators)

[6.10.1. Default Announced Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html#default-announced-locators)

[6.10.2. External Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html#external-locators)

- [6.11. Interface Whitelist](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/whitelist.html)
- [6.12. Interfaces configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html) [6.12.1. Netmask filtering](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#netmask-filtering) [6.12.2. Allowlist](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#allowlist) [6.12.3. Blocklist](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#blocklist)

[6.12.1. Netmask filtering](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#netmask-filtering)

[6.12.2. Allowlist](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#allowlist)

[6.12.3. Blocklist](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#blocklist)

- [6.13. Disabling all Multicast Traffic](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/disabling_multicast.html)
