# 5.3.4. Discovery Server

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/discovery_server.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。

---

This mechanism is based on a client-server discovery paradigm, i.e. the metatraffic (message exchange among [DomainParticipants](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html#dds-layer-domainparticipant) to identify each other) is managed by one or several server DomainParticipants (left figure), as opposed to simple discovery (right figure), where metatraffic is exchanged using a message broadcast mechanism like an IP multicast protocol.

![../../_images/discovery-server.svg](https://fast-dds.docs.eprosima.com/en/latest/_images/discovery-server.svg)

Comparison of Discovery Server and Simple discovery mechanisms

## 5.3.4.1. Discovery Server and Discovery Server Pro

The client-server mechanism described in this page is available in the open-source version of *Fast DDS*. *Fast DDS Pro* uses the same architecture and adds a filtering stage in the *server*, together with further traffic and scalability optimizations, which cut down the discovery traffic that each *client* receives and the time it takes to discover large deployments. The following table summarizes the differences:

|  | Discovery Server | Discovery Server Pro |
|---|---|---|
| Client-server discovery, without multicast | Yes | Yes |
| Deployment topologies (single, redundant, backup, partitioned, TCP/WAN) | Yes | Yes |
| Discovery information delivered to a [`CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6CLIENTE) | All the information known by the *server* | Only the information the *client* needs to match its own endpoints |
| Topic-based filtering (“matching” algorithm) | Not available | The *server* uses the *topics* of each *client* to decide which discovery data it must forward, and leaves unmatched the DomainParticipants that do not share a topic |
| Discovery traffic received by each *client* | Grows with the total number of endpoints in the network | Grows with the endpoints that the *client* actually matches |
| Discovery traffic optimizations | Baseline discovery data exchange | Additional optimizations of the discovery data exchange by the *server* |
| Scalability of the internal matching routines | Baseline implementation | The *server* matching routines are optimized to keep the discovery time and the *server* CPU load low as the number of endpoints grows |
| [Server send rate limiter](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/discovery_server.html#ds-send-period) | Not available | Batches the accumulated discovery changes |
| Difference between a [`CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6CLIENTE) and a [`SUPER_CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol12SUPER_CLIENTE) | None in practice, as every *client* already receives everything the *server* knows | A [`CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6CLIENTE) receives filtered discovery information, while a [`SUPER_CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol12SUPER_CLIENTE) receives all of it |
| [Secure discovery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/discovery_server.html#ds-security) | Not available | Yes |

The rest of this page describes the behavior that is common to both versions. The sections and items that are exclusive to *Fast DDS Pro* are marked with the Pro badge.

## 5.3.4.2. Why use a Discovery Server

- **It does not depend on multicast.** Each *client* only needs to reach the address of its *server*, which makes the mechanism suitable for networks where multicast is unreliable or disabled, such as WiFi, cloud deployments, or container networks.
- **It relies on a central known point for discovery.** With [Simple Discovery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/simple.html#simple-disc-settings) every DomainParticipant announces itself to, and waits for a response from, every other DomainParticipant, so the metatraffic is spread over every link of the network. With a Discovery Server, each DomainParticipant exchanges discovery information only with its *server*. This is convenient in distributed deployments running over unstable or bandwidth-limited links, such as WiFi networks, where the repeated announcements to every peer are expensive and prone to loss. Centralizing discovery does not mean introducing a single point of failure: several *servers* can be deployed and *clients* can connect to all of them at the same time, so discovery keeps working if one of them goes down (see [Redundancy example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/wifi/discovery_server_use_case.html#discovery-server-redundancy-scenario-setup)).
- **It works over WAN and TCP.** As the *server* is reached through explicit locators, the discovery phase can be routed over TCP or across networks (see [TCP Communication with Discovery Server](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/tcp/tcp_with_discovery_server.html#use-case-tcp-discovery-server)).
- **It gives control over who discovers whom.** Only the DomainParticipants connected to the same *server* network discover each other, which can be used to isolate parts of the system (see [UDPv4 partitioning using servers](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/wifi/discovery_server_use_case.html#discovery-server-partitioning-setup)).

## 5.3.4.3. Does the user data go through the server?

**No.** The *server* only mediates the discovery phase. Once two endpoints have discovered each other, they exchange user data directly between them, exactly as they would with any other discovery mechanism.

![../../_images/ds_discovery_vs_user_data.svg](https://fast-dds.docs.eprosima.com/en/latest/_images/ds_discovery_vs_user_data.svg)

The *server* participates in the discovery phase only; user data always flows peer-to-peer

Therefore the *server* is not a data broker: it does not add latency to the user data, and if it becomes unavailable, the DomainParticipants that already discovered each other keep communicating. Only new discovery is affected, which can be mitigated with [redundant](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/wifi/discovery_server_use_case.html#discovery-server-redundancy-scenario-setup) or [backup](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/wifi/discovery_server_use_case.html#discovery-server-persistency-scenario-setup) *servers*.

## 5.3.4.4. Quick start

The fastest way to try the mechanism out is the [fastdds discovery](https://fast-dds.docs.eprosima.com/en/latest/fastddscli/cli/cli.html#cli-discovery) command of the [Fast DDS CLI](https://fast-dds.docs.eprosima.com/en/latest/fastddscli/cli/cli.html#ffastddscli-cli), which ships with Fast DDS and launches a *server* without writing any code:

```
fastdds discovery -l 127.0.0.1 -p 11811
```

Then run the applications that must discover each other, setting the [ROS_DISCOVERY_SERVER](https://fast-dds.docs.eprosima.com/en/latest/fastdds/env_vars/env_vars.html#env-vars-ros-discovery-server) environment variable to the *server* locator. Any DomainParticipant created with the default [`SIMPLE`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6SIMPLEE) discovery protocol is automatically turned into a [`CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6CLIENTE) of that *server*:

```
export ROS_DISCOVERY_SERVER=127.0.0.1:11811
```

That is all that is needed for a local setup. The rest of this page explains how to configure the same behavior permanently, either programmatically or through [XML profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/xml_configuration.html#xml-profiles), and how to tune it.

Note

[DDS Domain](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domain.html#dds-layer-domain) concept does not apply when enabling the default Discovery Server mechanism, but it applies when using [ROS2_EASY_MODE](https://fast-dds.docs.eprosima.com/en/latest/fastdds/env_vars/env_vars.html#env-vars-easy-mode).

## 5.3.4.5. Choosing a deployment

The Discovery Server supports several topologies. The following table summarizes the most common ones and where to find a complete configuration example of each:

| Deployment | When to use it | Where to look |
|---|---|---|
| Single server | Default choice. One *server* handles the discovery of every DomainParticipant in the network. | [Basic example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/wifi/discovery_server_use_case.html#discovery-server-major-scenario-setup) |
| Redundant servers | The system cannot afford to stop discovering new entities if a *server* goes down. *Clients* connect to several *servers* at the same time. | [Redundancy example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/wifi/discovery_server_use_case.html#discovery-server-redundancy-scenario-setup) |
| Backup server | The *server* must recover the network graph after an unexpected shutdown, without waiting for the *clients* to announce themselves again. | [Persistency example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/wifi/discovery_server_use_case.html#discovery-server-persistency-scenario-setup) |
| Partitioned network | Only certain groups of DomainParticipants should discover each other. | [Partitioning example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/wifi/discovery_server_use_case.html#discovery-server-partitioning-setup) |
| TCP / WAN | Discovery must cross network boundaries, or the deployment cannot use UDP. | [TCP with Discovery Server](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/tcp/tcp_with_discovery_server.html#use-case-tcp-discovery-server) |
| ROS 2 | The nodes are ROS 2 nodes, either configured manually or through `ROS2_EASY_MODE`. | [ROS 2 tutorial](https://fast-dds.docs.eprosima.com/en/latest/fastdds/ros2/discovery_server/ros2_discovery_server.html#ros2-discovery-server), [ROS2_EASY_MODE](https://fast-dds.docs.eprosima.com/en/latest/fastdds/env_vars/env_vars.html#env-vars-easy-mode) |

## 5.3.4.6. Key concepts

In this architecture there are several key concepts to understand:

- The Discovery Server mechanism reuses the RTPS discovery messages structure, as well as the standard DDS [DataWriters](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/publisher/dataWriter/dataWriter.html#dds-layer-publisher-datawriter) and [DataReaders](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/subscriber/dataReader/dataReader.html#dds-layer-subscriber-datareader).
- Discovery Server DomainParticipants may be *clients* or *servers*. The only difference between them is how they handle discovery traffic. The user traffic, that is, the traffic among the DataWriters and DataReaders they create, is role-independent.
- A [`SERVER`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6SERVERE) is a participant to which the *clients* (and maybe other *servers*) send their discovery information. The role of the *server* is to redistribute its *clients* discovery information to its known *clients* and *servers*. A *server* also announces the existence of a new *server* to its known *servers*, and vice versa. In this way, a new server can connect to every other existing *server* in the network by just knowing the existence of one of them. In this way, a mesh topology between servers is created with minimal configuration. The discovery information that is redistributed might come from a **direct** *client* connected to the [`SERVER`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6SERVERE), or from another *server* that is redirecting the discovery data from **its** *clients*. Known *servers* will receive all the information from the **direct** *clients* known by the *server* and the participant information of other *servers* (to announce a new server). Pro Known *clients* will only receive the information they need to establish communication, i.e. the information about the DomainParticipants, DataWriters, and DataReaders to which they match. This means that the *server* runs a “matching” algorithm to sort out which information is required by which *client*. This optimized behavior is exclusive to Fast DDS Pro: the open-source version does not implement the “matching” algorithm, so *clients* receive all the discovery information known by the *server*.

The role of the *server* is to redistribute its *clients* discovery information to its known *clients* and *servers*.

A *server* also announces the existence of a new *server* to its known *servers*, and vice versa. In this way, a new server can connect to every other existing *server* in the network by just knowing the existence of one of them. In this way, a mesh topology between servers is created with minimal configuration.

The discovery information that is redistributed might come from a **direct** *client* connected to the [`SERVER`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6SERVERE), or from another *server* that is redirecting the discovery data from **its** *clients*.

Known *servers* will receive all the information from the **direct** *clients* known by the *server* and the participant information of other *servers* (to announce a new server).

Pro Known *clients* will only receive the information they need to establish communication, i.e. the information about the DomainParticipants, DataWriters, and DataReaders to which they match. This means that the *server* runs a “matching” algorithm to sort out which information is required by which *client*. This optimized behavior is exclusive to Fast DDS Pro: the open-source version does not implement the “matching” algorithm, so *clients* receive all the discovery information known by the *server*.

- A [`BACKUP`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6BACKUPE) *server* is a *server* that persists its discovery database into a file. This type of *server* can load the network graph from a file on start-up without the need of receiving any *client’s* information. It can be used to persist the *server* knowledge about the network between runs, thus securing the *server’s* information in case of unexpected shutdowns. It is important to note that the discovery times will be negatively affected when using this type of *server*, since periodically writing to a file is an expensive operation.

This type of *server* can load the network graph from a file on start-up without the need of receiving any *client’s* information.

It can be used to persist the *server* knowledge about the network between runs, thus securing the *server’s* information in case of unexpected shutdowns.

It is important to note that the discovery times will be negatively affected when using this type of *server*, since periodically writing to a file is an expensive operation.

- A [`CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6CLIENTE) is a participant that connects to one or more *servers* from which it receives the discovery information it needs to establish communication with matching endpoints. Pro *Clients* receive only the discovery information they require to establish communication with matching endpoints. Since the open-source version does not implement the *server* “matching” algorithm, every *client* receives all the discovery information known by the *server*, thus behaving as a [`SUPER_CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol12SUPER_CLIENTE). *Clients* require prior knowledge of the *servers* to which they want to link. Basically, it consists of a list of locators where the *servers* are listening, namely, an IP address and a port. These locators also define the transport protocol (UDP or TCP) the client will use to contact the *server*.

Pro *Clients* receive only the discovery information they require to establish communication with matching endpoints. Since the open-source version does not implement the *server* “matching” algorithm, every *client* receives all the discovery information known by the *server*, thus behaving as a [`SUPER_CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol12SUPER_CLIENTE).

*Clients* require prior knowledge of the *servers* to which they want to link. Basically, it consists of a list of locators where the *servers* are listening, namely, an IP address and a port. These locators also define the transport protocol (UDP or TCP) the client will use to contact the *server*.

- A [`SUPER_CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol12SUPER_CLIENTE) is a *client* that receives all the discovery information known by the *server*, in opposition to *clients*, which only receive the information they need. This distinction only applies to Fast DDS Pro, the version implementing the *server* “matching” algorithm. In the open-source version every *client* already receives all the discovery information known by the *server*, and therefore behaves as a [`SUPER_CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol12SUPER_CLIENTE). Note A [`SUPER_CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol12SUPER_CLIENTE) does not behave as a *Server* as it only receives the discovery information through the *Server* to which it is connected. It will not connect to other servers, and it will not redistribute the information it receives. Any DomainParticipant discovered by the *Server* with no endpoints will not be known by the [`SUPER_CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol12SUPER_CLIENTE).
- *Servers* do not require any prior knowledge of their *clients*, but they must listen in the address specified by the locator provided to the *clients*. *Clients* send discovery messages to the *servers* at regular intervals (ping period) until they receive message reception acknowledgement. From then on, the *server* knows about the *client* and will inform it of the relevant discovery information. The same principle applies to a *server* connecting to another *server*.

## 5.3.4.7. Choosing between Client and Server

It is set by the [Discovery Protocol](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/general_disc_settings.html#discovery-protocol) general setting. A participant can only play one role (despite the fact that a *server* may connect to other *servers*). It is mandatory to fill this value because it defaults to [`SIMPLE`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6SIMPLEE). The examples below shows how to set this parameter both programmatically and using XML.

C++

```
DomainParticipantQos pqos;

pqos.wire_protocol().builtin.discovery_config.discoveryProtocol =
        DiscoveryProtocol::CLIENT;
pqos.wire_protocol().builtin.discovery_config.discoveryProtocol =
        DiscoveryProtocol::SUPER_CLIENT;
pqos.wire_protocol().builtin.discovery_config.discoveryProtocol =
        DiscoveryProtocol::SERVER;
pqos.wire_protocol().builtin.discovery_config.discoveryProtocol =
        DiscoveryProtocol::BACKUP;
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="participant_discovery_protocol_alt" >
        <rtps>
            <builtin>
                <discovery_config>
                    <discoveryProtocol>CLIENT</discoveryProtocol>
                    <!-- alternatives
                    <discoveryProtocol>SERVER</discoveryProtocol>
                    <discoveryProtocol>SUPER_CLIENT</discoveryProtocol>
                    <discoveryProtocol>BACKUP</discoveryProtocol>
                    -->
                    </discovery_config>
            </builtin>
        </rtps>
    </participant>
</profiles>
```

## 5.3.4.8. The server locator list

Each *server* must specify valid locators where it can be reached. Any *client* must be given proper locators to reach each of its *servers*. Below are two examples of a *server* and a *client* side setup.

### 5.3.4.8.1. Server side setup

The examples below show how to setup the server locator list and XML tag. Each locator must contain:

- IP address.
- Port.
- Transport protocol (UDPv4/6 or TCPv4/6).

C++

```
Locator_t locator;
// The default locator kind is UDPv4
locator.kind = LOCATOR_KIND_UDPv4;
IPLocator::setIPv4(locator, 192, 168, 1, 133);
locator.port = 64863;

DomainParticipantQos serverQos;
serverQos.wire_protocol().builtin.metatrafficUnicastLocatorList.push_back(locator);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="participant_profile_discovery_server_server_metatraffic">
       <rtps>
            <builtin>
                <metatrafficUnicastLocatorList>
                    <locator>
                        <udpv4>
                           <!-- placeholder server UDP address -->
                            <address>192.168.1.113</address>
                            <port>64863</port>
                        </udpv4>
                    </locator>
                </metatrafficUnicastLocatorList>
            </builtin>
        </rtps>
    </participant>
</profiles>
```

Note that a *server* can connect to other *servers*, thus, the following section may also apply.

### 5.3.4.8.2. Client side setup

Each *client* must keep a list of locators associated to the *servers* to which it wants to link.

Note that providing an unreachable locator will result in the *client* sending ping messages to that direction at regular intervals until it is connected to the same amount of servers that has been configured in the locator list.

C++

```
Locator_t locator;
// The default locator kind is UDPv4
locator.kind = LOCATOR_KIND_UDPv4;
IPLocator::setIPv4(locator, 192, 168, 1, 133);
locator.port = 64863;

DomainParticipantQos clientQos;
clientQos.wire_protocol().builtin.discovery_config.m_DiscoveryServers.push_back(locator);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="participant_profile_discovery_server_client_metatraffic">
       <rtps>
            <builtin>
                <discovery_config>
                    <discoveryServersList>
                        <locator>
                            <udpv4>
                                <!-- placeholder server UDP address -->
                                <address>192.168.1.113</address>
                                <port>64863</port>
                            </udpv4>
                        </locator>
                    </discoveryServersList>
                </discovery_config>
            </builtin>
        </rtps>
    </participant>
</profiles>
```

Note

Additionally, a logical port can be specified in the locator. If this parameters is left empty, Fast DDS will automatically assign a logical port equal to the physical port whenever it is needed. This behavior is coherent with the logic implemented in the [ROS_DISCOVERY_SERVER](https://fast-dds.docs.eprosima.com/en/latest/fastdds/env_vars/env_vars.html#env-vars-ros-discovery-server) environment variable and the [Fast DDS CLI](https://fast-dds.docs.eprosima.com/en/latest/fastddscli/cli/cli.html#cli-discovery) tool.

## 5.3.4.9. Fine tuning discovery server handshake

As explained [above](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/discovery_server.html#ds-key-concepts) the *clients* send discovery messages to the *servers* at regular intervals (ping period) until they receive as many message reception acknowledgement as remote locators (server addresses) were specified. Mind that this period also applies for those *servers* which connect to other *servers*. The default value for this period is 450 ms, but it can be configured to a different value.

C++

```
DomainParticipantQos participant_qos;
participant_qos.wire_protocol().builtin.discovery_config.discoveryServer_client_syncperiod =
        Duration_t(0, 250000000);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="participant_profile_ping" >
        <rtps>
            <builtin>
                <discovery_config>
                    <clientAnnouncementPeriod>
                        <!-- change default to 250 ms -->
                        <nanosec>250000000</nanosec>
                    </clientAnnouncementPeriod>
                </discovery_config>
            </builtin>
        </rtps>
    </participant>
</profiles>
```

## 5.3.4.10. Fine tuning the server send rate limiter Pro

The `fastdds.discovery_server.send_period` property controls the minimum interval (in milliseconds) between consecutive flushes of accumulated discovery changes to the writer histories. When set to a positive integer value (e.g. `"1000"` for one second), the server still processes incoming data on every routine iteration (triggered by `<clientAnnouncementPeriod>`), but defers the send step until at least that many milliseconds have elapsed since the last flush. All changes that accumulate in that window are sent together in one batch.

This is useful in large-scale scenarios where many participants join simultaneously: without rate limiting, the server sends partial discovery data before all endpoints of a participant have been received, requiring redundant retransmissions once the remaining data arrives. A longer send period lets changes accumulate so that sends contain more complete information, reducing overall traffic.

## 5.3.4.11. The GuidPrefix as an optional server unique identifier

The [`GuidPrefix_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/GuidPrefix_t/GuidPrefix_t.html#_CPPv4N8eprosima7fastdds4rtps12GuidPrefix_tE) attribute belongs to the RTPS specification and univocally identifies each RTPSParticipant. It consists on 12 bytes, and in Fast DDS is a key for the DomainParticipant used in the DDS domain. Fast DDS defines the DomainParticipant [`GuidPrefix_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/GuidPrefix_t/GuidPrefix_t.html#_CPPv4N8eprosima7fastdds4rtps12GuidPrefix_tE) as a public data member of the [`WireProtocolConfigQos`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/wireprotocolconfigqos.html#_CPPv4N8eprosima7fastdds3dds21WireProtocolConfigQosE) class. In the new Discovery Server mechanism, it is a completely optional parameter. However, it might be required in specific scenarios to operate with Discovery Server entities of Fast DDS v2.x or older, where the [`GuidPrefix_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/GuidPrefix_t/GuidPrefix_t.html#_CPPv4N8eprosima7fastdds4rtps12GuidPrefix_tE) was mandatory.

### 5.3.4.11.1. Server side setup

The examples below show how to manage the corresponding enum data member and XML tag.

C++ - Option 1

```
// Using the ``>>`` operator and the ``std::istringstream`` type.
DomainParticipantQos serverQos;
std::istringstream("44.53.00.5f.45.50.52.4f.53.49.4d.41") >> serverQos.wire_protocol().prefix;
```

C++ - Option 2

```
// Manual setting of the ``unsigned char`` in ASCII format.
eprosima::fastdds::rtps::GuidPrefix_t serverGuidPrefix;
serverGuidPrefix.value[0] = eprosima::fastdds::rtps::octet(0x44);
serverGuidPrefix.value[1] = eprosima::fastdds::rtps::octet(0x53);
serverGuidPrefix.value[2] = eprosima::fastdds::rtps::octet(0x00);
serverGuidPrefix.value[3] = eprosima::fastdds::rtps::octet(0x5f);
serverGuidPrefix.value[4] = eprosima::fastdds::rtps::octet(0x45);
serverGuidPrefix.value[5] = eprosima::fastdds::rtps::octet(0x50);
serverGuidPrefix.value[6] = eprosima::fastdds::rtps::octet(0x52);
serverGuidPrefix.value[7] = eprosima::fastdds::rtps::octet(0x4f);
serverGuidPrefix.value[8] = eprosima::fastdds::rtps::octet(0x53);
serverGuidPrefix.value[9] = eprosima::fastdds::rtps::octet(0x49);
serverGuidPrefix.value[10] = eprosima::fastdds::rtps::octet(0x4d);
serverGuidPrefix.value[11] = eprosima::fastdds::rtps::octet(0x41);

DomainParticipantQos serverQos;
serverQos.wire_protocol().prefix = serverGuidPrefix;
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="participant_server_guidprefix" >
        <rtps>
            <prefix>44.53.00.5f.45.50.52.4f.53.49.4d.41</prefix>
        </rtps>
    </participant>
</profiles>
```

Important

When selecting a GUID prefix for the *server*, it is important to take into account that Fast DDS also uses this parameter to identify participants in the same host or process and translate locators to localhost or enable intra-process communications. It is recommended to let Fast DDS to automatically generate the GUID prefix to guarantee the correct behavior of these features. Setting two DomainParticipant GUID prefixes as intra-process compatible will result in no communication if the DomainParticipants run in separate processes. For more information, please refer to [GUID Prefix considerations for intra-process delivery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/intraprocess.html#intraprocess-delivery-guids).

Warning

Launching more than one server using the same GUID prefix is undefined behavior.

## 5.3.4.12. Modifying remote servers list at run time

Once a *server* or *client* is running, it is possible to programmatically modify the participant’s list of remote *servers* to which the running *server* or *client* should connect. This is done by calling [`DomainParticipant::set_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4NK8eprosima7fastdds3dds17DomainParticipant7set_qosERK20DomainParticipantQos) with a [`DomainParticipantQos`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipantqos.html#_CPPv4N8eprosima7fastdds3dds20DomainParticipantQosE) which has a modified [`WireProtocolConfigQos`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/wireprotocolconfigqos.html#_CPPv4N8eprosima7fastdds3dds21WireProtocolConfigQosE) (see [WireProtocolConfigQos](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/eprosimaExtensions.html#wireprotocolconfigqos)). This feature allows to include a new remote server into the Discovery Server network or modify the remote server locator in case that the remote server is relaunched with a different listening locator.

Important

The updated list of remote *servers* will modify the ping routine of a *client* or *server*, but it will not affect the already established connections. Hence, deleting a locator from the list will not disconnect the *server* or *client* from the remote server. However, it will impede reconnection if the connection is lost.

Note

The remote server list can also be modified using the `ROS_DISCOVERY_SERVER` environment variable. Please refer to [FASTDDS_ENVIRONMENT_FILE](https://fast-dds.docs.eprosima.com/en/latest/fastdds/env_vars/env_vars.html#env-vars-fastdds-environment-file) for more information.

Warning

It is strongly advised to use either the API or the environment file. Using both at the same time may cause undefined behavior.

C++

```
// Get existing QoS for the server or client
DomainParticipantQos client_or_server_qos;
client_or_server->get_qos(client_or_server_qos);

/* Create a new server entry to which the client or server should connect */
// Set server's listening locator for PDP
Locator_t locator;
IPLocator::setIPv4(locator, 127, 0, 0, 1);
locator.port = 11812;

/* Update list of remote servers for this client or server */
client_or_server_qos.wire_protocol().builtin.discovery_config.m_DiscoveryServers.push_back(locator);
if (RETCODE_OK != client_or_server->set_qos(client_or_server_qos))
{
    // Error
    return;
}
```

## 5.3.4.13. Configure Discovery Server locators using names

All the examples provided in [Discovery Server](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/discovery_server.html#discovery-server) use IPv4 addresses to specify the servers’ listening locators. However, *Fast DDS* also allows to [specify locator addresses using names](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html#transport-transportapi-iplocator).

## 5.3.4.14. Full example

The following constitutes a full example on how to configure *server* and *client* both programmatically and using XML. You may also have a look at the *eProsima Fast DDS* Github repository, which contains [an example](https://github.com/eProsima/Fast-DDS/tree/3.6.x/examples/cpp/discovery_server) similar to the one discussed in this section, as well as multiple other examples for different use cases.

### 5.3.4.14.1. Server side setup

C++

```
// Get default participant QoS
DomainParticipantQos server_qos = PARTICIPANT_QOS_DEFAULT;

// Set participant as SERVER
server_qos.wire_protocol().builtin.discovery_config.discoveryProtocol =
        DiscoveryProtocol::SERVER;

// Set SERVER's listening locator for PDP
Locator_t locator;
IPLocator::setIPv4(locator, 127, 0, 0, 1);
locator.port = 11811;
server_qos.wire_protocol().builtin.metatrafficUnicastLocatorList.push_back(locator);

/* Add a remote serve to which this server will connect */
// Set remote SERVER's listening locator for PDP
Locator_t remote_locator;
IPLocator::setIPv4(remote_locator, 127, 0, 0, 1);
remote_locator.port = 11812;

// Add remote SERVER to SERVER's list of SERVERs
server_qos.wire_protocol().builtin.discovery_config.m_DiscoveryServers.push_back(remote_locator);

// Create SERVER
DomainParticipant* server =
        DomainParticipantFactory::get_instance()->create_participant(0, server_qos);
if (nullptr == server)
{
    // Error
    return;
}
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="participant_profile_server_full_example">
        <rtps>
            <builtin>
                <!-- Set participant as SERVER -->
                <discovery_config>
                    <discoveryProtocol>SERVER</discoveryProtocol>
                    <!--
                        Set a list of remote servers (locators) to which this
                        server connects.
                    -->
                    <discoveryServersList>
                        <!-- Set REMOTE SERVER's listening locator for PDP -->
                        <locator>
                            <udpv4>
                                <address>127.0.0.1</address>
                                <port>11812</port>
                            </udpv4>
                        </locator>
                    </discoveryServersList>
                </discovery_config>
                <!-- Set OWN SERVER's listening locator for PDP -->
                <metatrafficUnicastLocatorList>
                    <locator>
                        <udpv4>
                            <address>127.0.0.1</address>
                            <port>11811</port>
                        </udpv4>
                    </locator>
                </metatrafficUnicastLocatorList>
            </builtin>
        </rtps>
    </participant>
</profiles>
```

### 5.3.4.14.2. Client side setup

C++

```
// Get default participant QoS
DomainParticipantQos client_qos = PARTICIPANT_QOS_DEFAULT;

// Set participant as CLIENT
client_qos.wire_protocol().builtin.discovery_config.discoveryProtocol =
        DiscoveryProtocol::CLIENT;

// Set SERVER's listening locator for PDP
Locator_t locator;
IPLocator::setIPv4(locator, 127, 0, 0, 1);
locator.port = 11811;

// Add remote SERVER to CLIENT's list of SERVERs
client_qos.wire_protocol().builtin.discovery_config.m_DiscoveryServers.push_back(locator);

// Set ping period to 250 ms
client_qos.wire_protocol().builtin.discovery_config.discoveryServer_client_syncperiod =
        Duration_t(0, 250000000);

// Create CLIENT
DomainParticipant* client =
        DomainParticipantFactory::get_instance()->create_participant(0, client_qos);
if (nullptr == client)
{
    // Error
    return;
}
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="participant_profile_client_full_example">
        <rtps>
            <builtin>
                <discovery_config>
                    <!-- Set participant as CLIENT -->
                    <discoveryProtocol>CLIENT</discoveryProtocol>
                    <!--
                        Set a list of remote servers (locators) to which this
                        client connects.
                    -->
                    <discoveryServersList>
                        <!-- Set REMOTE SERVER's listening locator for PDP -->
                        <locator>
                            <udpv4>
                                <address>127.0.0.1</address>
                                <port>11811</port>
                            </udpv4>
                        </locator>
                    </discoveryServersList>
                    <!-- Set ping period to 250 ms -->
                    <clientAnnouncementPeriod>
                        <nanosec>250000000</nanosec>
                    </clientAnnouncementPeriod>
                </discovery_config>
            </builtin>
        </rtps>
    </participant>
</profiles>
```

## 5.3.4.15. Security Pro

Configuring [Security](https://fast-dds.docs.eprosima.com/en/latest/fastdds/security/security.html#security) on *servers* and *clients* is done the same way as for any other participant. This section depicts the limitations imposed by the security enforcement on the communication between *clients* and *servers*, and which discovery information is propagated by a *server* depending on the security configuration of the *clients* and *servers* to which it is connected.

It is important to note that for enabling a secure discovery when using Discovery Server, *Fast DDS* must be compiled with security support (see [CMake options](https://fast-dds.docs.eprosima.com/en/latest/installation/configuration/cmake_options.html#cmake-options)), and the [Domain Governance Document](https://fast-dds.docs.eprosima.com/en/latest/fastdds/security/access_control_plugin/access_control_plugin.html#domain-governance-doc) must explicitly encrypt the discovery.

As in SDP, when using this feature, the Domain Governance Document of all *clients* and *servers* connecting to a *server* must match that of the *server*, which implies that all [DomainParticipants](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html#dds-layer-domainparticipant) belonging to the same Discovery Server network must configure the discovery protection in the same manner.

Although the *server* mediates the discovery process and creates connections between *clients*, the *clients* themselves still go through the PKI (Public Key Infrastructure) exchange in order to have a secure communication between them.

Important

In order to keep the behavior consistent with the QoS Policies, the *server* does not check the [DomainParticipant Permissions Document](https://fast-dds.docs.eprosima.com/en/latest/fastdds/security/access_control_plugin/access_control_plugin.html#domainparticipant-permissions-doc) of the [DomainParticipants](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html#dds-layer-domainparticipant) that it is connecting.

Important

Security support for Discovery Server is only supported in Fast DDS Pro.
