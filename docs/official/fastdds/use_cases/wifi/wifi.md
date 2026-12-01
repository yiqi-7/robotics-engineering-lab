# 15.3. Fast DDS over WIFI

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/wifi/wifi.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="fast-dds-over-wifi"></a>
<a id="use-case-fast-rtps-over-wifi"></a>

The [RTPS v2.2 standard](https://www.omg.org/spec/DDSI-RTPS/2.2/) defines the SIMPLE [Discovery](../../discovery/discovery.md) as the default mechanism for discovering participants in the network. One of the main features of this mechanism is the use of multicast communication in the Participant Discovery Phase (PDP). This can be a problem in cases where WiFi communication is used, since multicast is not as reliable over WiFi as it is over ethernet.

The recommended solution to this challenge is to configure an initial list of remote peers on the [DomainParticipant](../../dds_layer/domain/domainParticipant/domainParticipant.md), so that it can set unicast communication with them. This way, the use of multicast is not needed to discover these initial peers. Furthermore, if all the peers are known and configured beforehand, all multicast communication can be removed.

Alternatively, **Discovery Server** can be used to avoid multicast discovery. A DomainParticipant with a well-know address acts as a discovery server, providing the rest of the participants the information required to connect among them. If all the peers are known and configured beforehand, STATIC discovery can be used instead, completely avoiding the discovery phase. Use-case [Well Known Network Deployments](../well_known_deployments/well_known_deployments.md) provides a detailed explanation on how to configure *Fast DDS* for STATIC discovery.

- [15.3.1. Configuring Initial Peers](initial_peers.md)
- [15.3.2. Disabling multicast discovery](disable_multicast.md)
- [15.3.3. Discovery Server](discovery_server_use_case.md) [15.3.3.1. UDPv4 basic example setup](discovery_server_use_case.md) [15.3.3.2. UDPv4 redundancy example](discovery_server_use_case.md) [15.3.3.3. UDPv4 persistency example](discovery_server_use_case.md) [15.3.3.4. UDPv4 partitioning using servers](discovery_server_use_case.md)

[15.3.3.1. UDPv4 basic example setup](discovery_server_use_case.md)

[15.3.3.2. UDPv4 redundancy example](discovery_server_use_case.md)

[15.3.3.3. UDPv4 persistency example](discovery_server_use_case.md)

[15.3.3.4. UDPv4 partitioning using servers](discovery_server_use_case.md)
