# 6.11. Interface Whitelist

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/whitelist.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="interface-whitelist"></a>
<a id="whitelist-interfaces"></a>

Using *Fast DDS*, it is possible to limit the network interfaces used by [TCP Transport](tcp/tcp.md) and [UDP Transport](udp/udp.md). This is achieved by adding the interfaces to the [`interfaceWhiteList`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor18interfaceWhiteListE) field in the [TCPTransportDescriptor](tcp/tcp.md) or [UDPTransportDescriptor](udp/udp.md). Thus, the communication interfaces used by the [DomainParticipants](../dds_layer/domain/domainParticipant/domainParticipant.md) whose [`TransportDescriptorInterface`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/transport_descriptor_interface.html#_CPPv4N8eprosima7fastdds4rtps28TransportDescriptorInterfaceE) defines an [`interfaceWhiteList`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor18interfaceWhiteListE) is limited to the interfaces’ addresses defined in that list, therefore avoiding the use of the rest of the network interfaces available in the system. The interfaces in [`interfaceWhiteList`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor18interfaceWhiteListE) can be specified both by IP address or interface name. For example:

- Interface whitelist filled with IP address: C++ DomainParticipantQos qos; // Create a descriptor for the new transport. auto tcp_transport = std::make_shared<TCPv4TransportDescriptor>(); // Add loopback to the whitelist by IP address tcp_transport->interfaceWhiteList.emplace_back("127.0.0.1"); // Link the Transport Layer to the Participant. qos.transport().user_transports.push_back(tcp_transport); // Avoid using the builtin transports qos.transport().use_builtin_transports = false; XML <?xml version="1.0" encoding="UTF-8" ?> <profiles xmlns="http://www.eprosima.com"> <transport_descriptors> <transport_descriptor> <transport_id>CustomTcpTransportWhitelistAddress</transport_id> <type>TCPv4</type> <interfaceWhiteList> <address>127.0.0.1</address> </interfaceWhiteList> </transport_descriptor> </transport_descriptors> <participant profile_name="CustomTcpTransportWhitelistAddressParticipant"> <rtps> <useBuiltinTransports>false</useBuiltinTransports> <userTransports> <transport_id>CustomTcpTransportWhitelistAddress</transport_id> </userTransports> </rtps> </participant> </profiles>
- Interface whitelist filled with interface names: C++ DomainParticipantQos qos; // Create a descriptor for the new transport. auto tcp_transport = std::make_shared<TCPv4TransportDescriptor>(); // Add loopback to the whitelist by interface name tcp_transport->interfaceWhiteList.emplace_back("lo"); // Link the Transport Layer to the Participant. qos.transport().user_transports.push_back(tcp_transport); // Avoid using the builtin transports qos.transport().use_builtin_transports = false; XML <?xml version="1.0" encoding="UTF-8" ?> <profiles xmlns="http://www.eprosima.com"> <transport_descriptors> <transport_descriptor> <transport_id>CustomTcpTransportWhitelistName</transport_id> <type>TCPv4</type> <interfaceWhiteList> <interface>lo</interface> </interfaceWhiteList> </transport_descriptor> </transport_descriptors> <participant profile_name="CustomTcpTransportWhitelistNameParticipant"> <rtps> <useBuiltinTransports>false</useBuiltinTransports> <userTransports> <transport_id>CustomTcpTransportWhitelistName</transport_id> </userTransports> </rtps> </participant> </profiles>

Important

If none of the values in the transport descriptor’s whitelist match the interfaces on the host, then all the interfaces in the whitelist are filtered out and therefore no communication will be established through that transport.

Warning

The interface whitelist feature applies to network interfaces. Therefore, it is only available on [TCP Transport](tcp/tcp.md) and [UDP Transport](udp/udp.md).
