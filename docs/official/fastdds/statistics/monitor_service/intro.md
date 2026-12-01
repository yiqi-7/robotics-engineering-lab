# 13.2.1. Introduction

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/statistics/monitor_service/intro.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="introduction"></a>
<a id="monitor-intro"></a>

The `Monitor Service` targets any application implementing the subscription side of the [Monitor Service Status Topic](monitor_service_topics.md), giving the possibility of retrieving the [Monitoring Information](#monitor-service-keywords) of the local entities (incompatible QoS, deadlines missed, active connections,…).

<a id="keywords"></a>
<a id="monitor-service-keywords"></a>

## 13.2.1.1. Keywords

- **Proxy**: An entity that acts on behalf of another entity.
- **Proxy Data**: The way in which a Proxy can be described.
- **Monitoring Information**: The collection of different sources of information and statuses of an entity, including: the Proxy Data, incompatible QoS, connections, liveliness, deadlines missed, inconsistent topics and lost sample status.

<a id="description"></a>

## 13.2.1.2. Description

Enabling the service makes each [DomainParticipant](../../dds_layer/domain/domainParticipant/domainParticipant.md) publish its local entities, each one with its related `Monitoring Information`.

The [Monitor Service](monitor_service.md) is disabled by default, as it may entail a performance cost. Further information on the [Monitor Service](monitor_service.md) topics and how to configure it is described in the following sections.

The [Monitor Service](monitor_service.md) is available in both the [DDS Layer](../../dds_layer/dds_layer.md) and [RTPS Layer](../../rtps_layer/rtps_layer.md).

Note

If the service is activated within a [RTPS](../../rtps_layer/rtps_layer.md) context, not all the `Monitoring Information` may be published by the service.

<a id="use-cases"></a>

## 13.2.1.3. Use Cases

The [Monitor Service](monitor_service.md) can be particularly useful in the following scenarios:

- Collecting the `Monitoring Information` of any local entity of a remote [DomainParticipant](../../dds_layer/domain/domainParticipant/domainParticipant.md) in order to extend the default discovery information (see [Discovery](../../discovery/discovery.md)) about it.
- Troubleshooting issues regarding discovery or entity-matching, leveraging the information of the current locators in use, for example.
- Recreating an entity graph of a certain domain given that all participants are able to discover each other.
