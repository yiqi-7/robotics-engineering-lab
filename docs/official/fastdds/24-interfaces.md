# 6.12. Interfaces configuration

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。

---

By default, *Fast DDS* makes use of all active network interfaces found in the system to communicate (note: applies to [UDP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#transport-udp-udp) and [TCP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#transport-tcp-tcp)). However, it is possible for a user to indicate a specific set of network interfaces to be used by the library, and/or configure some of them in a specific manner.

## 6.12.1. Netmask filtering

The standard behaviour in *Fast-DDS* is to attempt data transmission to any remote locator for which a compatible transport (based on [kind](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html#transport-transportapi-kind)) is registered. This may result in a non-optimum resource utilization, as messages could be sent from an interface to an unreachable destination given a particular network architecture. In this situation, a user may decide to enable the netmask filtering feature, which would prevent this behavior by only sending data from a network interface to remote locators within the same subnetwork.

This configuration option can be set at participant, transport and interface levels, and its possible values are:

| Value | Description |
|---|---|
| `ON` | Enable netmask filtering. |
| `OFF` | Disable netmask filtering. |
| `AUTO` | Use container’s netmask filter configuration. |

An `AUTO` netmask filter configuration means that its effective value will be given by that of its “container”, which in the case of an [allowlist](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#interfaces-allowlist) entry would be the [transport descriptor](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/transports.html#transportdescriptors) where it is included, and in the case of a transport descriptor would be the participant where it is registered.

However not all configurations are valid; this is, for example, a transport’s netmask filter configuration cannot be `OFF` if it is `ON` for the participant where this transport is registered. Likewise, the netmask filter configuration for an allowlist entry cannot be `ON` if it is `OFF` for the transport descriptor where this allowlist is defined.

Note

Due to implementation details, it is required to set ignore_non_matching_locators to true (see [Matching algorithm](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html#external-locators-algorithm)) both in [participants](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/eprosimaExtensions.html#wireprotocolconfigqos) and [endpoints](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/eprosimaExtensions.html#rtpsendpointqos) when enabling the netmask filtering feature at participant or transport level without defining an [allowlist](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#interfaces-allowlist) or [blocklist](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#interfaces-blocklist).

Additional considerations need to be taken into account when using netmask filtering in combination with [external locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/announced_locators.html#external-locators). In particular, it is not possible to enable netmask filtering in all entries of an allowlist when a set of local external locators (with an *externality* greater than 0) is defined for a [participant](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/eprosimaExtensions.html#wireprotocolconfigqos) or [endpoint](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/eprosimaExtensions.html#rtpsendpointqos). The reason for this is that a matching remote external locator would then (most likely) be effectively ignored, as no network interface would be able to reach it according to its network mask.

Netmask filtering can be enabled at participant level both via C++ API or XML configuration:

C++

```
// Configure netmask filtering at participant level
qos.transport().netmask_filter = NetmaskFilterKind::AUTO;
qos.wire_protocol().ignore_non_matching_locators = true; // Required if not defining an allowlist or blocklist
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com/XMLSchemas/fastRTPS_Profiles">
    <participant profile_name="CustomTcpParticipantNetmaskFilterParticipant">
        <rtps>
            <ignore_non_matching_locators>true</ignore_non_matching_locators>
            <netmask_filter>ON</netmask_filter>
        </rtps>
    </participant>
</profiles>
```

For socket (UDP/TCP) transport descriptors:

C++

```
// Create a descriptor for the new transport.
auto udp_transport = std::make_shared<UDPv4TransportDescriptor>();

// Configure netmask filtering at transport level
udp_transport->netmask_filter = NetmaskFilterKind::AUTO;
qos.wire_protocol().ignore_non_matching_locators = true; // Required if not defining an allowlist or blocklist
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com/XMLSchemas/fastRTPS_Profiles">
    <transport_descriptors>
        <transport_descriptor>
            <transport_id>CustomTcpTransportNetmaskFilter</transport_id>
            <type>TCPv4</type>
            <netmask_filter>ON</netmask_filter>
        </transport_descriptor>
    </transport_descriptors>

    <participant profile_name="CustomTcpTransportNetmaskFilterParticipant">
        <rtps>
            <useBuiltinTransports>false</useBuiltinTransports>
            <userTransports>
                <transport_id>CustomTcpTransportNetmaskFilter</transport_id>
            </userTransports>
            <ignore_non_matching_locators>true</ignore_non_matching_locators>
        </rtps>
    </participant>
</profiles>
```

See [Allowlist](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#interfaces-allowlist) to learn how to configure netmask filtering for specific network devices.

## 6.12.2. Allowlist

Using *Fast DDS*, it is possible to limit the network interfaces used by [TCP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#transport-tcp-tcp) and [UDP Transport](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#transport-udp-udp). This is achieved by adding the interfaces to the [`allowlist`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor19interface_allowlistE) field in the [TCPTransportDescriptor](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#transport-tcp-transportdescriptor) or [UDPTransportDescriptor](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#transport-udp-transportdescriptor). Thus, the communication interfaces used by the [DomainParticipants](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html#dds-layer-domainparticipant) whose [`TransportDescriptorInterface`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/transport_descriptor_interface.html#_CPPv4N8eprosima7fastdds4rtps28TransportDescriptorInterfaceE) defines an [`allowlist`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor19interface_allowlistE) is limited to the interfaces defined in that list, therefore avoiding the use of the rest of the network interfaces available in the system. The interfaces in [`allowlist`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor19interface_allowlistE) can be specified both by IP address or interface name. Additionally, each entry added to the allowlist may specify a [netmask filter](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#netmask-filtering) configuration value (`AUTO` by default).

For example:

C++

```
DomainParticipantQos qos;

// Create a descriptor for the new transport.
auto udp_transport = std::make_shared<UDPv4TransportDescriptor>();

// Add allowed interface by device name
udp_transport->interface_allowlist.emplace_back("eth0", NetmaskFilterKind::OFF);

// Add allowed interface by IP address (using default netmask filter AUTO)
udp_transport->interface_allowlist.emplace_back("127.0.0.1");

// Add allowed interface with explicit AllowedNetworkInterface construction
AllowedNetworkInterface another_allowed_interface("docker0", NetmaskFilterKind::OFF);
udp_transport->interface_allowlist.emplace_back(another_allowed_interface);

// Link the Transport Layer to the Participant.
qos.transport().user_transports.push_back(udp_transport);

// Avoid using the builtin transports
qos.transport().use_builtin_transports = false;
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com/XMLSchemas/fastRTPS_Profiles">
    <transport_descriptors>
        <transport_descriptor>
            <transport_id>CustomTcpTransportAllowlist</transport_id>
            <type>TCPv4</type>
            <interfaces>
                <allowlist>
                    <interface name="wlp59s0" netmask_filter="ON"/>
                    <interface name="192.168.1.10" netmask_filter="OFF"/>
                </allowlist>
            </interfaces>
        </transport_descriptor>
    </transport_descriptors>

    <participant profile_name="CustomTcpTransportAllowlistParticipant">
        <rtps>
            <useBuiltinTransports>false</useBuiltinTransports>
            <userTransports>
                <transport_id>CustomTcpTransportAllowlist</transport_id>
            </userTransports>
        </rtps>
    </participant>
</profiles>
```

Important

If none of the values in the transport descriptor’s allowlist match the interfaces on the host, then all the interfaces in the allowlist are filtered out and therefore no communication will be established through that transport.

## 6.12.3. Blocklist

Apart from defining a list of [allowed interfaces](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/interfaces.html#interfaces-allowlist), it is also possible to define a list of interfaces that should be blocked. This is accomplished through the [`blocklist`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor19interface_blocklistE) field present in the [TCPTransportDescriptor](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/tcp/tcp.html#transport-tcp-transportdescriptor) or [UDPTransportDescriptor](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/udp/udp.html#transport-udp-transportdescriptor).

Note

This list takes precedence over the allowlist, so if a network interface is in both lists, it will be blocked.

The interfaces in [`blocklist`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/transport/transport_generic_interfaces/socket_transport_descriptor.html#_CPPv4N8eprosima7fastdds4rtps25SocketTransportDescriptor19interface_blocklistE) can be specified both by IP address or interface name.

For example:

C++

```
DomainParticipantQos qos;

// Create a descriptor for the new transport.
auto udp_transport = std::make_shared<UDPv4TransportDescriptor>();

// Add blocked interface by device name
udp_transport->interface_blocklist.emplace_back("docker0");

// Add blocked interface by IP address
udp_transport->interface_blocklist.emplace_back("127.0.0.1");

// Add blocked interface with explicit BlockedNetworkInterface construction
BlockedNetworkInterface another_blocked_interface("eth0");
udp_transport->interface_blocklist.emplace_back(another_blocked_interface);

// Link the Transport Layer to the Participant.
qos.transport().user_transports.push_back(udp_transport);

// Avoid using the builtin transports
qos.transport().use_builtin_transports = false;
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com/XMLSchemas/fastRTPS_Profiles">
    <transport_descriptors>
        <transport_descriptor>
            <transport_id>CustomTcpTransportBlocklist</transport_id>
            <type>TCPv4</type>
            <interfaces>
                <blocklist>
                    <interface name="127.0.0.1"/>
                    <interface name="docker0"/>
                </blocklist>
            </interfaces>
        </transport_descriptor>
    </transport_descriptors>

    <participant profile_name="CustomTcpTransportBlocklistParticipant">
        <rtps>
            <useBuiltinTransports>false</useBuiltinTransports>
            <userTransports>
                <transport_id>CustomTcpTransportBlocklist</transport_id>
            </userTransports>
        </rtps>
    </participant>
</profiles>
```
