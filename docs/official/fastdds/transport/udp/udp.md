# 6.2. UDP Transport

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="udp-transport"></a>
<a id="transport-udp-udp"></a>

UDP is a connectionless transport, where the receiving [DomainParticipant](../../dds_layer/domain/domainParticipant/domainParticipant.md) must open a UDP port listening for incoming messages, and the sending DomainParticipant sends messages to this port.

Warning

This documentation assumes the reader has basic knowledge of UDP/IP concepts, since terms like Time To Live (TTL), socket buffers, and port numbering are not explained in detail. However, it is possible to configure a basic UDP transport on *Fast DDS* without this knowledge.

<a id="udptransportdescriptor"></a>
<a id="transport-udp-transportdescriptor"></a>

## 6.2.1. UDPTransportDescriptor

*eProsima Fast DDS* implements UDP transport for both UDPv4 and UDPv6. Each of these transports is independent from the other, and has its own [`TransportDescriptorInterface`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/transport_descriptor_interface.html#_CPPv4N8eprosima7fastdds4rtps28TransportDescriptorInterfaceE). However, all their [`TransportDescriptorInterface`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/transport_descriptor_interface.html#_CPPv4N8eprosima7fastdds4rtps28TransportDescriptorInterfaceE) data members are common.

The following table describes the common data members for both UDPv4 and UDPv6.

| Member | Data type | Default | Description |
|---|---|---|---|
| [`sendBufferSize`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor14sendBufferSizeE) | `uint32_t` | 0 | Size of the sending buffer of the socket (octets). |
| [`receiveBufferSize`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor17receiveBufferSizeE) | `uint32_t` | 0 | Size of the receiving buffer of the socket (octets). |
| [`netmask_filter`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor14netmask_filterE) | `NetmaskFilterKind` | `AUTO` | See [Netmask filtering](../interfaces.md). |
| [`allowlist`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor19interface_allowlistE) | `vector<pair<string, NetmaskFilterKind>>` | Empty vector | List of allowed interfaces with netmask filter configuration. See [Allowlist](../interfaces.md). |
| [`blocklist`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor19interface_blocklistE) | `vector<string>` | Empty vector | List of blocked interfaces. See [Blocklist](../interfaces.md). |
| [`interfaceWhiteList`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor18interfaceWhiteListE) | `vector<string>` | Empty vector | List of allowed interfaces. See [Interface Whitelist](../whitelist.md). |
| [`TTL`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor3TTLE) | `uint8_t` | 1 | Time to live, in number of hops. |
| [`m_output_udp_socket`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/udp_transport/udp_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps22UDPTransportDescriptor19m_output_udp_socketE) | `uint16_t` | 0 | Port number for the outgoing messages. |
| [`non_blocking_send`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/udp_transport/udp_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps22UDPTransportDescriptor17non_blocking_sendE) | `bool` | `false` | Do not block on send operations (*). |
| [`default_reception_threads`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/port_based_transport_descriptor.html#_CPPv4NK8eprosima7fastdds4rtps28PortBasedTransportDescriptor25default_reception_threadsEv) | [ThreadSettings](../../dds_layer/core/policy/eprosimaExtensions.md) |  | Default [ThreadSettings](../../dds_layer/core/policy/eprosimaExtensions.md) for the reception threads. |
| [`reception_threads`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/port_based_transport_descriptor.html#_CPPv4NK8eprosima7fastdds4rtps28PortBasedTransportDescriptor17reception_threadsEv) | `std::map<uint32_t, ThreadSettings>` |  | [ThreadSettings](../../dds_layer/core/policy/eprosimaExtensions.md) for the reception threads on specific ports. |

Note

When [`non_blocking_send`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/udp_transport/udp_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps22UDPTransportDescriptor17non_blocking_sendE) is set to true, send operations will return immediately if the buffer is full, but no error will be returned to the upper layer. This means that the application will behave as if the datagram is sent and lost. This value is specially useful on high-frequency best-effort writers.

When set to `false`, send operations will block until the network buffer has space for the datagram. This may hinder performance on high-frequency writers.

<a id="udpv4transportdescriptor"></a>
<a id="transport-udp-v4transportdescriptor"></a>

### 6.2.1.1. UDPv4TransportDescriptor

[`UDPv4TransportDescriptor`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/udp_transport/udpv4_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps24UDPv4TransportDescriptorE) has no additional data members from the common ones described in [UDPTransportDescriptor](#transport-udp-transportdescriptor).

Note

The [`kind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/transport_interface.html#_CPPv4NK8eprosima7fastdds4rtps18TransportInterface4kindEv) value for a [`UDPv4TransportDescriptor`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/udp_transport/udpv4_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps24UDPv4TransportDescriptorE) is given by the value [`LOCATOR_KIND_UDPv4`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/Locator/defines.html#c.LOCATOR_KIND_UDPv4).

<a id="udpv6transportdescriptor"></a>
<a id="transport-udp-v6transportdescriptor"></a>

### 6.2.1.2. UDPv6TransportDescriptor

[`UDPv6TransportDescriptor`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/udp_transport/udpv6_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps24UDPv6TransportDescriptorE) has no additional data members from the common ones described in [UDPTransportDescriptor](#transport-udp-transportdescriptor).

Note

The [`kind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/transport_interface.html#_CPPv4NK8eprosima7fastdds4rtps18TransportInterface4kindEv) value for a [`UDPv6TransportDescriptor`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/udp_transport/udpv6_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps24UDPv6TransportDescriptorE) is given by the value [`LOCATOR_KIND_UDPv6`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/Locator/defines.html#c.LOCATOR_KIND_UDPv6).

<a id="enabling-udp-transport"></a>
<a id="transport-udp-enabling"></a>

## 6.2.2. Enabling UDP Transport

*Fast DDS* enables a UDPv4 transport by default. Nevertheless, the application can enable other UDP transports if needed. To enable a new UDP transport in a [DomainParticipant](../../dds_layer/domain/domainParticipant/domainParticipant.md), first create an instance of [UDPv4TransportDescriptor](#transport-udp-v4transportdescriptor) (for UDPv4) or [UDPv6TransportDescriptor](#transport-udp-v6transportdescriptor) (for UDPv6), and add it to the user transport list of the [DomainParticipant](../../dds_layer/domain/domainParticipant/domainParticipant.md).

The examples below show this procedure in both C++ code and XML file.

C++

```
DomainParticipantQos qos;

// Create a descriptor for the new transport.
auto udp_transport = std::make_shared<UDPv4TransportDescriptor>();
udp_transport->sendBufferSize = 9216;
udp_transport->receiveBufferSize = 9216;
udp_transport->non_blocking_send = true;

// [OPTIONAL] ThreadSettings configuration
udp_transport->default_reception_threads(eprosima::fastdds::rtps::ThreadSettings{2, 2, 2, 2});
udp_transport->set_thread_config_for_port(12345, eprosima::fastdds::rtps::ThreadSettings{3, 3, 3, 3});

// Link the Transport Layer to the Participant.
qos.transport().user_transports.push_back(udp_transport);

// Avoid using the default transport
qos.transport().use_builtin_transports = false;
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<dds>
    <profiles xmlns="http://www.eprosima.com">
        <transport_descriptors>
            <transport_descriptor>
                <transport_id>udp_transport</transport_id>
                <type>UDPv4</type>
                <sendBufferSize>9216</sendBufferSize>
                <receiveBufferSize>9216</receiveBufferSize>
                <non_blocking_send>true</non_blocking_send>
                <default_reception_threads>
                    <scheduling_policy>2</scheduling_policy>
                    <priority>2</priority>
                    <affinity>2</affinity>
                    <stack_size>2</stack_size>
                </default_reception_threads>
                <reception_threads>
                    <reception_thread port="12345">
                        <scheduling_policy>3</scheduling_policy>
                        <priority>3</priority>
                        <affinity>3</affinity>
                        <stack_size>3</stack_size>
                    </reception_thread>
                </reception_threads>
            </transport_descriptor>
        </transport_descriptors>

        <participant profile_name="UDPParticipant">
            <rtps>
                <userTransports>
                    <transport_id>udp_transport</transport_id>
                </userTransports>
                <useBuiltinTransports>false</useBuiltinTransports>
            </rtps>
        </participant>
    </profiles>
<dds>
```
