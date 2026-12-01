# 5.3.1. General Discovery Settings

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/general_disc_settings.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="general-discovery-settings"></a>
<a id="discovery-general-settings"></a>

Some discovery settings are shared across the different discovery mechanisms. These settings are defined under the [`builtin`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/wireprotocolconfigqos.html#_CPPv4N8eprosima7fastdds3dds21WireProtocolConfigQos7builtinE) public data member of the [`WireProtocolConfigQos`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/wireprotocolconfigqos.html#_CPPv4N8eprosima7fastdds3dds21WireProtocolConfigQosE) class. These are:

| Name | Description | Type | Default |
|---|---|---|---|
| [Discovery Protocol](#discovery-protocol) | The discovery protocol to use (see [Discovery mechanisms](discovery.md)). | [`DiscoveryProtocol`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocolE) | [`SIMPLE`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6SIMPLEE) |
| [Ignore Participant flags](#discovery-ignore-flags) | Filter discovery traffic for [DomainParticipants](../dds_layer/domain/domainParticipant/domainParticipant.md) in the same process, in different processes, or in different hosts. | [`ParticipantFilteringFlags`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/ParticipantFilteringFlags.html#_CPPv4N8eprosima7fastdds4rtps25ParticipantFilteringFlagsE) | [`NO_FILTER`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/ParticipantFilteringFlags.html#_CPPv4N8eprosima7fastdds4rtps25ParticipantFilteringFlags9NO_FILTERE) |
| [Lease Duration](#discovery-lease-dur) | Indicates for how much time should a remote DomainParticipant consider the local DomainParticipant to be alive. | `Duration_t` | 20 s |
| [Announcement Period](#discovery-lease-announ) | The period for the DomainParticipant to send PDP announcements. | `Duration_t` | 3 s |

<a id="discovery-protocol"></a>
<a id="id1"></a>

## 5.3.1.1. Discovery Protocol

Specifies the discovery protocol to use (see [Discovery mechanisms](discovery.md)). The possible values are:

| Discovery Mechanism | Possible values | Description |
|---|---|---|
| Simple | [`SIMPLE`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6SIMPLEE) | Simple discovery protocol as specified in the [RTPS standard](https://www.omg.org/spec/DDSI-RTPS/2.2/PDF). |
| Discovery Server | [`SERVER`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6SERVERE) | The DomainParticipant acts as a hub for discovery traffic, receiving and distributing discovery information. |
| [`CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6CLIENTE) | The DomainParticipant acts as a client for discovery traffic. It sends its discovery information to the server. Pro It receives only the information that is relevant to it; in the open-source version it receives all the discovery information, thus behaving as a [`SUPER_CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol12SUPER_CLIENTE). |  |
| [`SUPER_CLIENT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol12SUPER_CLIENTE) | The DomainParticipant acts as a client for discovery traffic. It sends its discovery information to the server, and it receives all other discovery information from the server. |  |
| [`BACKUP`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol6BACKUPE) | Creates a SERVER DomainParticipant which has a persistent `sqlite` database. A BACKUP server can load the a database on start. This type of sever makes the Discovery Server architecture resilient to server destruction. |  |
| Manual | [`NONE`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/DiscoveryProtocol.html#_CPPv4N8eprosima7fastdds4rtps17DiscoveryProtocol4NONEE) | Disables PDP phase, therefore there is no EDP phase. All matching must be done manually through the `addReaderLocator`, `addReaderProxy`, `addWriterProxy` RTPS layer methods. |

C++

```
DomainParticipantQos pqos;

pqos.wire_protocol().builtin.discovery_config.discoveryProtocol =
        DiscoveryProtocol::SIMPLE;
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<dds xmlns="http://www.eprosima.com">
    <profiles>
        <participant profile_name="participant_discovery_protocol">
            <rtps>
                <builtin>
                    <discovery_config>
                        <discoveryProtocol>SIMPLE</discoveryProtocol>
                    </discovery_config>
                </builtin>
            </rtps>
        </participant>
    </profiles>
</dds>
```

<a id="ignore-participant-flags"></a>
<a id="discovery-ignore-flags"></a>

## 5.3.1.2. Ignore Participant flags

Defines a filter to ignore some discovery traffic when received. This is useful to add an extra level of DomainParticipant isolation. The possible values are:

| Possible values | Description |
|---|---|
| [`NO_FILTER`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/ParticipantFilteringFlags.html#_CPPv4N8eprosima7fastdds4rtps25ParticipantFilteringFlags9NO_FILTERE) | All Discovery traffic is processed. |
| [`FILTER_DIFFERENT_HOST`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/ParticipantFilteringFlags.html#_CPPv4N8eprosima7fastdds4rtps25ParticipantFilteringFlags21FILTER_DIFFERENT_HOSTE) | Discovery traffic from another host is discarded. |
| [`FILTER_DIFFERENT_PROCESS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/ParticipantFilteringFlags.html#_CPPv4N8eprosima7fastdds4rtps25ParticipantFilteringFlags24FILTER_DIFFERENT_PROCESSE) | Discovery traffic from another process on the same host is discarded. |
| [`FILTER_SAME_PROCESS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/ParticipantFilteringFlags.html#_CPPv4N8eprosima7fastdds4rtps25ParticipantFilteringFlags19FILTER_SAME_PROCESSE) | Discovery traffic from DomainParticipant’s own process is discarded. |
| [`FILTER_DIFFERENT_PROCESS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/ParticipantFilteringFlags.html#_CPPv4N8eprosima7fastdds4rtps25ParticipantFilteringFlags24FILTER_DIFFERENT_PROCESSE) \| [`FILTER_SAME_PROCESS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/ParticipantFilteringFlags.html#_CPPv4N8eprosima7fastdds4rtps25ParticipantFilteringFlags19FILTER_SAME_PROCESSE) | Discovery traffic from DomainParticipant’s own host is discarded. |

C++

```
DomainParticipantQos pqos;

pqos.wire_protocol().builtin.discovery_config.ignoreParticipantFlags =
        static_cast<eprosima::fastdds::rtps::ParticipantFilteringFlags>(
    ParticipantFilteringFlags::FILTER_DIFFERENT_PROCESS |
    ParticipantFilteringFlags::FILTER_SAME_PROCESS);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<dds xmlns="http://www.eprosima.com">
    <profiles>
        <participant profile_name="participant_discovery_ignore_flags">
            <rtps>
                <builtin>
                    <discovery_config>
                        <ignoreParticipantFlags>FILTER_DIFFERENT_PROCESS | FILTER_SAME_PROCESS</ignoreParticipantFlags>
                    </discovery_config>
                </builtin>
            </rtps>
        </participant>
    </profiles>
</dds>
```

Note

To configure a [DomainParticipant](../dds_layer/domain/domainParticipant/domainParticipant.md) to not receive data from its own [DataWriters](../dds_layer/publisher/dataWriter/dataWriter.md), please refer to [Ignore Local Endpoints](../property_policies/ignore_local_endpoints.md).

<a id="lease-duration"></a>
<a id="discovery-lease-dur"></a>

## 5.3.1.3. Lease Duration

Indicates for how much time should a remote DomainParticipant consider the local DomainParticipant to be alive. If the liveliness of the local DomainParticipant has not being asserted within this time, the remote DomainParticipant considers the local DomainParticipant dead and destroys all the information regarding the local DomainParticipant and all its endpoints.

The local DomainParticipant’s liveliness is asserted on the remote DomainParticipant any time the remote DomainParticipant receives any kind of traffic from the local DomainParticipant.

The lease duration is specified as a time expressed in seconds and nanosecond using a `Duration_t`.

C++

```
DomainParticipantQos pqos;

pqos.wire_protocol().builtin.discovery_config.leaseDuration = Duration_t(10, 20);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<dds xmlns="http://www.eprosima.com">
    <profiles>
        <participant profile_name="participant_discovery_lease_duration">
            <rtps>
                <builtin>
                    <discovery_config>
                        <leaseDuration>
                            <sec>10</sec>
                            <nanosec>20</nanosec>
                        </leaseDuration>
                    </discovery_config>
                </builtin>
            </rtps>
        </participant>
    </profiles>
</dds>
```

<a id="announcement-period"></a>
<a id="discovery-lease-announ"></a>

## 5.3.1.4. Announcement Period

It specifies the periodicity of the DomainParticipant’s PDP announcements. For liveliness’ sake it is recommend that the announcement period is shorter than the lease duration, so that the DomainParticipant’s liveliness is asserted even when there is no data traffic. It is important to note that there is a trade-off involved in the setting of the announcement period, i.e. too frequent announcements will bloat the network with meta traffic, but too scarce ones will delay the discovery of late joiners.

DomainParticipant’s announcement period is specified as a time expressed in seconds and nanosecond using a `Duration_t`.

C++

```
DomainParticipantQos pqos;

pqos.wire_protocol().builtin.discovery_config.leaseDuration_announcementperiod = Duration_t(1, 2);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<dds xmlns="http://www.eprosima.com">
    <profiles>
        <participant profile_name="participant_discovery_lease_announcement">
            <rtps>
                <builtin>
                    <discovery_config>
                        <leaseAnnouncement>
                            <sec>1</sec>
                            <nanosec>2</nanosec>
                        </leaseAnnouncement>
                    </discovery_config>
                </builtin>
            </rtps>
        </participant>
    </profiles>
</dds>
```
