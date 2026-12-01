# 5. Discovery

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/discovery/discovery.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="discovery"></a>
<a id="id1"></a>

Fast DDS, as a Data Distribution Service ([DDS](https://www.omg.org/spec/DDS/1.4)) implementation, provides discovery mechanisms that allow for automatically finding and matching [DataWriters](../dds_layer/publisher/dataWriter/dataWriter.md) and [DataReaders](../dds_layer/subscriber/dataReader/dataReader.md) across [DomainParticipants](../dds_layer/domain/domainParticipant/domainParticipant.md) so they can start sharing data. This discovery is performed, for all the mechanisms, in two phases.

<a id="discovery-phases"></a>
<a id="disc-phases"></a>

## 5.1. Discovery phases

1. **Participant Discovery Phase (PDP)**: During this phase the [`DomainParticipants`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE) acknowledge each other’s existence. To do that, each DomainParticipant sends periodic announcement messages, which specify, among other things, unicast addresses (IP and port) where the DomainParticipant is listening for incoming meta and user data traffic. Two given DomainParticipants will match when they exist in the same DDS Domain. By default, the announcement messages are sent using well-known multicast addresses and ports (calculated using the `DomainId`). Furthermore, it is possible to specify a list of addresses to send announcements using unicast (see in [Initial peers](simple.md)). Moreover, it is also possible to configure the periodicity of such announcements (see [Discovery Configuration](../xml_configuration/domainparticipant.md)).
2. **Endpoint Discovery Phase (EDP)**: During this phase, the [`DataWriters`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/datawriter.html#_CPPv4N8eprosima7fastdds3dds10DataWriterE) and [`DataReaders`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#_CPPv4N8eprosima7fastdds3dds10DataReaderE) acknowledge each other. To do that, the DomainParticipants share information about their DataWriters and DataReaders with each other, using the communication channels established during the PDP. This information contains, among other things, the [`Topic`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topic_class.html#_CPPv4N8eprosima7fastdds3dds5TopicE) and data type (see [Topic](../dds_layer/topic/topic.md)). For two endpoints to match, their topic and data type must coincide. Once DataWriter and DataReader have matched, they are ready for sending/receiving user data traffic.

Important

It is possible to use the PDP phase to transmit information about the host, user, and process (physical information) in which the [`DomainParticipant`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE) is running. Please refer to [Physical Data in Discovery Information](../property_policies/non_consolidated_qos.md) for more information about how to configure the transmitted physical data.

<a id="discovery-mechanisms"></a>
<a id="disc-mechanisms"></a>

## 5.2. Discovery mechanisms

Fast DDS provides the following discovery mechanisms:

- [Simple Discovery](simple.md): This is the default mechanism. It upholds the [RTPS standard](https://www.omg.org/spec/DDSI-RTPS/2.2/PDF) for both PDP and EDP, and therefore provides compatibility with any other DDS and RTPS implementations.
- [Static Discovery](static.md): This mechanisms uses the Simple Participant Discovery Protocol (SPDP) for the PDP phase (as specified by the [RTPS standard](https://www.omg.org/spec/DDSI-RTPS/2.2/PDF)), but allows for skipping the Simple Endpoint Discovery Protocol (SEDP) phase when all the DataWriters’ and DataReaders’ IPs and ports, data types, and Topics are known beforehand.
- [Discovery Server](discovery_server.md): This discovery mechanism uses a centralized discovery architecture, where a DomainParticipant, referred as Server, acts as a hub for meta traffic discovery.
- **Manual Discovery**: This mechanism is only compatible with the RTPS layer. It disables the PDP, letting the user to manually match and unmatch [`RTPSParticipants`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/participant/RTPSParticipant.html#_CPPv4N8eprosima7fastdds4rtps15RTPSParticipantE), [`RTPSReaders`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/reader/RTPSReader.html#_CPPv4N8eprosima7fastdds4rtps10RTPSReaderE), and [`RTPSWriters`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/writer/RTPSWriter.html#_CPPv4N8eprosima7fastdds4rtps10RTPSWriterE) using whatever external meta-information channel of its choice. Therefore, the user must access the RTPSParticipant implemented by the DomainParticipant and directly match the RTPS Entities.

<a id="discovery-settings"></a>
<a id="id3"></a>

## 5.3. Discovery settings

The following sections list and describe the settings available for each of the previously defined discovery mechanisms, as well as how to define the [DomainParticipantListener](../dds_layer/domain/domainParticipantListener/domainParticipantListener.md) discovery callbacks.

- [5.3.1. General Discovery Settings](general_disc_settings.md) [5.3.1.1. Discovery Protocol](general_disc_settings.md) [5.3.1.2. Ignore Participant flags](general_disc_settings.md) [5.3.1.3. Lease Duration](general_disc_settings.md) [5.3.1.4. Announcement Period](general_disc_settings.md)

[5.3.1.1. Discovery Protocol](general_disc_settings.md)

[5.3.1.2. Ignore Participant flags](general_disc_settings.md)

[5.3.1.3. Lease Duration](general_disc_settings.md)

[5.3.1.4. Announcement Period](general_disc_settings.md)

- [5.3.2. SIMPLE Discovery](simple.md) [5.3.2.1. Initial Announcements](simple.md) [5.3.2.2. Simple EDP Attributes](simple.md) [5.3.2.3. Initial peers](simple.md)

[5.3.2.1. Initial Announcements](simple.md)

[5.3.2.2. Simple EDP Attributes](simple.md)

[5.3.2.3. Initial peers](simple.md)

- [5.3.3. STATIC Discovery](static.md) [5.3.3.1. STATIC EDP](static.md) [5.3.3.2. STATIC EDP XML Configuration Specification](static.md) [5.3.3.3. Checking STATIC EDP XML Files](static.md) [5.3.3.4. Loading STATIC EDP XML Files](static.md)

[5.3.3.1. STATIC EDP](static.md)

[5.3.3.2. STATIC EDP XML Configuration Specification](static.md)

[5.3.3.3. Checking STATIC EDP XML Files](static.md)

[5.3.3.4. Loading STATIC EDP XML Files](static.md)

- [5.3.4. Discovery Server](discovery_server.md) [5.3.4.1. Discovery Server and Discovery Server Pro](discovery_server.md) [5.3.4.2. Why use a Discovery Server](discovery_server.md) [5.3.4.3. Does the user data go through the server?](discovery_server.md) [5.3.4.4. Quick start](discovery_server.md) [5.3.4.5. Choosing a deployment](discovery_server.md) [5.3.4.6. Key concepts](discovery_server.md) [5.3.4.7. Choosing between Client and Server](discovery_server.md) [5.3.4.8. The server locator list](discovery_server.md) [5.3.4.9. Fine tuning discovery server handshake](discovery_server.md) [5.3.4.10. Fine tuning the server send rate limiter Pro](discovery_server.md) [5.3.4.11. The GuidPrefix as an optional server unique identifier](discovery_server.md) [5.3.4.12. Modifying remote servers list at run time](discovery_server.md) [5.3.4.13. Configure Discovery Server locators using names](discovery_server.md) [5.3.4.14. Full example](discovery_server.md) [5.3.4.15. Security Pro](discovery_server.md)

[5.3.4.1. Discovery Server and Discovery Server Pro](discovery_server.md)

[5.3.4.2. Why use a Discovery Server](discovery_server.md)

[5.3.4.3. Does the user data go through the server?](discovery_server.md)

[5.3.4.4. Quick start](discovery_server.md)

[5.3.4.5. Choosing a deployment](discovery_server.md)

[5.3.4.6. Key concepts](discovery_server.md)

[5.3.4.7. Choosing between Client and Server](discovery_server.md)

[5.3.4.8. The server locator list](discovery_server.md)

[5.3.4.9. Fine tuning discovery server handshake](discovery_server.md)

[5.3.4.10. Fine tuning the server send rate limiter Pro](discovery_server.md)

[5.3.4.11. The GuidPrefix as an optional server unique identifier](discovery_server.md)

[5.3.4.12. Modifying remote servers list at run time](discovery_server.md)

[5.3.4.13. Configure Discovery Server locators using names](discovery_server.md)

[5.3.4.14. Full example](discovery_server.md)

[5.3.4.15. Security Pro](discovery_server.md)

- [5.3.5. DomainParticipantListener Discovery Callbacks](disc_callbacks.md)
