# 6.9. Listening Locators

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。

---

Listening [Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport_api.html#transport-transportapi-locator) are used to receive incoming traffic on the [DomainParticipant](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html#dds-layer-domainparticipant). These Locators can be classified according to the communication type and to the nature of the data.

According to the communication type we have:

- **Multicast locators**: Listen to multicast communications.
- **Unicast locators**: Listen to unicast communications.

According to the nature of the data we have:

- **Metatraffic locators**: Used to receive metatraffic information, usually used by built-in endpoints to perform discovery.
- **User locators**: Used by the endpoints created by the user to receive user [Topic](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topic/topic.html#dds-layer-topic-topic) data changes.

Applications can [provide their own Listening Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html#listening-locators-adding), or use the [Default Listening Locators](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html#listening-locators-default) provided by *eProsima Fast DDS*.

## 6.9.1. Adding Listening Locators

Users can add custom Listening Locators to the DomainParticipant using the [DomainParticipantQos](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html#dds-layer-domainparticipantqos). Depending on the field where the Locator is added, it will be treated as a *multicast*, *unicast*, *user* or *metatraffic* Locator.

Note

Both UDP and TCP unicast Locators support to have a null address. In that case, *Fast DDS* automatically gets and uses local network addresses.

Note

Both UDP and TCP Locators support to have a zero port. In that case, *Fast DDS* automatically calculates and uses well-known ports for that type of traffic. See [Well Known Ports](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html#listening-locators-defaultports) for details about the well-known ports.

Warning

TCP does not support multicast scenarios, so the network architecture must be carefully planned.

### 6.9.1.1. Metatraffic Multicast Locators

Users can set their own metatraffic multicast locators within the [WireProtocolConfigQos](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/eprosimaExtensions.html#wireprotocolconfigqos): [`builtin.metatrafficMulticastLocatorList`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/BuiltinAttributes.html#_CPPv4N8eprosima7fastdds4rtps17BuiltinAttributes31metatrafficMulticastLocatorListE).

C++

```
DomainParticipantQos qos;

// This locator will open a socket to listen network messages
// on UDPv4 port 22222 over multicast address 239.255.0.1
eprosima::fastdds::rtps::Locator_t locator;
IPLocator::setIPv4(locator, 239, 255, 0, 1);
locator.port = 22222;

// Add the locator to the DomainParticipantQos
qos.wire_protocol().builtin.metatrafficMulticastLocatorList.push_back(locator);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="CustomMetatrafficMulticastParticipant">
        <rtps>
            <builtin>
                <metatrafficMulticastLocatorList>
                    <!-- LOCATOR_LIST -->
                    <locator>
                        <udpv4>
                            <address>239.255.0.1</address>
                            <port>22222</port>
                        </udpv4>
                    </locator>
                </metatrafficMulticastLocatorList>
            </builtin>
        </rtps>
    </participant>
</profiles>
```

### 6.9.1.2. Metatraffic Unicast Locators

Users can set their own metatraffic unicast locators within the [WireProtocolConfigQos](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/eprosimaExtensions.html#wireprotocolconfigqos): [`builtin.metatrafficUnicastLocatorList`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/BuiltinAttributes.html#_CPPv4N8eprosima7fastdds4rtps17BuiltinAttributes29metatrafficUnicastLocatorListE).

C++

```
DomainParticipantQos qos;

// This locator will open a socket to listen network messages
// on UDPv4 port 22223 over address 192.168.0.1
eprosima::fastdds::rtps::Locator_t locator;
IPLocator::setIPv4(locator, 192, 168, 0, 1);
locator.port = 22223;

// Add the locator to the DomainParticipantQos
qos.wire_protocol().builtin.metatrafficUnicastLocatorList.push_back(locator);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="CustomMetatrafficUnicastParticipant">
        <rtps>
            <builtin>
                <metatrafficUnicastLocatorList>
                    <!-- LOCATOR_LIST -->
                    <locator>
                        <udpv4>
                            <address>192.168.0.1</address>
                            <port>22223</port>
                        </udpv4>
                    </locator>
                </metatrafficUnicastLocatorList>
            </builtin>
        </rtps>
    </participant>
</profiles>
```

### 6.9.1.3. User-traffic Multicast Locators

Users can set their own user-traffic multicast locators within the [WireProtocolConfigQos](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/eprosimaExtensions.html#wireprotocolconfigqos): [`default_multicast_locator_list`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/wireprotocolconfigqos.html#_CPPv4N8eprosima7fastdds3dds21WireProtocolConfigQos30default_multicast_locator_listE).

C++

```
DomainParticipantQos qos;

// This locator will open a socket to listen network messages
// on UDPv4 port 22224 over multicast address 239.255.0.1
eprosima::fastdds::rtps::Locator_t locator;
IPLocator::setIPv4(locator, 239, 255, 0, 1);
locator.port = 22224;

// Add the locator to the DomainParticipantQos
qos.wire_protocol().default_multicast_locator_list.push_back(locator);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="CustomUsertrafficMulticastParticipant">
        <rtps>
            <defaultMulticastLocatorList>
                <!-- LOCATOR_LIST -->
                <locator>
                    <udpv4>
                        <address>239.255.0.1</address>
                        <port>22224</port>
                    </udpv4>
                </locator>
            </defaultMulticastLocatorList>
        </rtps>
    </participant>
</profiles>
```

### 6.9.1.4. User-traffic Unicast Locators

Users can set their own user-traffic unicast locators within the [WireProtocolConfigQos](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/eprosimaExtensions.html#wireprotocolconfigqos): [`default_unicast_locator_list`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/wireprotocolconfigqos.html#_CPPv4N8eprosima7fastdds3dds21WireProtocolConfigQos28default_unicast_locator_listE).

C++

```
DomainParticipantQos qos;

// This locator will open a socket to listen network messages
// on UDPv4 port 22225 over address 192.168.0.1
eprosima::fastdds::rtps::Locator_t locator;
IPLocator::setIPv4(locator, 192, 168, 0, 1);
locator.port = 22225;

// Add the locator to the DomainParticipantQos
qos.wire_protocol().default_unicast_locator_list.push_back(locator);
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="CustomUsertrafficUnicastParticipant">
        <rtps>
            <defaultUnicastLocatorList>
                <!-- LOCATOR_LIST -->
                <locator>
                    <udpv4>
                        <address>192.168.0.1</address>
                        <port>22225</port>
                    </udpv4>
                </locator>
            </defaultUnicastLocatorList>
        </rtps>
    </participant>
</profiles>
```

## 6.9.2. Default Listening Locators

If the application does not define any Listening Locators, *eProsima Fast DDS* automatically enables a set of listening UDPv4 locators by default. This allows out-of-the-box communication in most cases, without the need of further configuring the [Transport Layer](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/transport.html#comm-transports-configuration).

- If the application does not define any *metatraffic* Locator (neither *unicast* nor *multicast*), *Fast DDS* enables one *multicast* Locator that will be used during [Discovery](https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/discovery.html#discovery), and one *unicast* Locator that will be used for peer-to-peer communication with already discovered DomainParticipants.
- If the application does not define any *user-traffic* Locator (neither *unicast* nor *multicast*), *Fast DDS* enables one *unicast* Locator that will be used for peer-to-peer communication of [Topic](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topic/topic.html#dds-layer-topic-topic) data.
- If the application does not define any **participantId**, *Fast DDS* will use the value given by the [DomainParticipantFactory](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipantFactory/domainParticipantFactory.html#dds-layer-domainparticipantfactory), which will try always to provide the lowest available value per DomainParticipantFactory (per process).

For example, it is possible to prevent *multicast* traffic adding a single *metatraffic unicast* Locator as described in [Disabling all Multicast Traffic](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/disabling_multicast.html#transport-disablemulticast).

Default Listening Locators always use [Well Known Ports](https://fast-dds.docs.eprosima.com/en/latest/fastdds/transport/listening_locators.html#listening-locators-defaultports).

## 6.9.3. Well Known Ports

The [DDSI-RTPS V2.2](https://www.omg.org/spec/DDSI-RTPS/2.2/PDF) standard (Section 9.6.1.1) defines a set of rules to calculate well-known ports for default Locators, so that DomainParticipants can communicate with these default Locators. Well-known ports are also selected automatically by *Fast DDS* when a Locator is configured with port number 0.

Well-known ports are calculated using the following predefined rules:

| Traffic type | Well-known port expression |
|---|---|
| Metatraffic multicast | `PB` + `DG` * *domainId* + `offsetd0` |
| Metatraffic unicast | `PB` + `DG` * *domainId* + `offsetd1` + `PG` * *participantId* |
| User multicast | `PB` + `DG` * *domainId* + `offsetd2` |
| User unicast | `PB` + `DG` * *domainId* + `offsetd3` + `PG` * *participantId* |
| Discovery Server (Easy Mode) | `PB` + `DG` * *domainId* + `offsetd4` |

The values used in these rules are explained on the following table. The default values can be modified using the [`port`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/wireprotocolconfigqos.html#_CPPv4N8eprosima7fastdds3dds21WireProtocolConfigQos4portE) member of the [WireProtocolConfigQos](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/eprosimaExtensions.html#wireprotocolconfigqos) on the [DomainParticipantQos](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html#dds-layer-domainparticipantqos).

Note

>
> Deployments where multiple DomainParticipants are created within the same host can lead into denying available ports for them if the amount of DomainParticipants created reaches the value of [`BuiltinAttributes::mutation_tries`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/attributes/BuiltinAttributes.html#_CPPv4N8eprosima7fastdds4rtps17BuiltinAttributes14mutation_triesE) (100 by default). When that happens, the DomainParticipants will not be able to create the listening ports (this is notified with a log warning) and will be created without unicast locators configured.
>

Refer to [this example](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/eprosimaExtensions.html#wireprotocolconfigqos-example) for configuring both the *mutation_tries* values.

| Symbol | Meaning | Default value | QoS field |
|---|---|---|---|
| `DG` | DomainID gain | 250 | [`wire_protocol().port.domainIDGain`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/PortParameters/PortParameters.html#_CPPv4N8eprosima7fastdds4rtps14PortParameters12domainIDGainE) |
| `PG` | ParticipantId gain | 2 | [`wire_protocol().port.participantIDGain`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/PortParameters/PortParameters.html#_CPPv4N8eprosima7fastdds4rtps14PortParameters17participantIDGainE) |
| `PB` | Port Base number | 7400 | [`wire_protocol().port.portBase`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/PortParameters/PortParameters.html#_CPPv4N8eprosima7fastdds4rtps14PortParameters8portBaseE) |
| `offsetd0` | Additional offset | 0 | [`wire_protocol().port.offsetd0`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/PortParameters/PortParameters.html#_CPPv4N8eprosima7fastdds4rtps14PortParameters8offsetd0E) |
| `offsetd1` | Additional offset | 10 | [`wire_protocol().port.offsetd1`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/PortParameters/PortParameters.html#_CPPv4N8eprosima7fastdds4rtps14PortParameters8offsetd1E) |
| `offsetd2` | Additional offset | 1 | [`wire_protocol().port.offsetd2`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/PortParameters/PortParameters.html#_CPPv4N8eprosima7fastdds4rtps14PortParameters8offsetd2E) |
| `offsetd3` | Additional offset | 11 | [`wire_protocol().port.offsetd3`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/PortParameters/PortParameters.html#_CPPv4N8eprosima7fastdds4rtps14PortParameters8offsetd3E) |
| `offsetd4` | Additional offset | 2 | [`wire_protocol().port.offsetd4`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/common/PortParameters/PortParameters.html#_CPPv4N8eprosima7fastdds4rtps14PortParameters8offsetd4E) |
