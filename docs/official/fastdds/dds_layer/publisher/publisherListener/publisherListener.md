# 3.3.2. PublisherListener

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/publisher/publisherListener/publisherListener.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="publisherlistener"></a>
<a id="dds-layer-publisher-publisherlistener"></a>

[`PublisherListener`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/publisherlistener.html#_CPPv4N8eprosima7fastdds3dds17PublisherListenerE) is an abstract class defining the callbacks that will be triggered in response to state changes on the [Publisher](../publisher/publisher.md). By default, all these callbacks are empty and do nothing. The user should implement a specialization of this class overriding the callbacks that are needed on the application. Callbacks that are not overridden will maintain their empty implementation.

[`PublisherListener`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/publisherlistener.html#_CPPv4N8eprosima7fastdds3dds17PublisherListenerE) inherits from [DataWriterListener](../dataWriterListener/dataWriterListener.md). Therefore, it has the ability to react to all events that are reported to the [DataWriter](../dataWriter/dataWriter.md). Since events are always notified to the most specific Entity Listener that can handle the event, callbacks that [`PublisherListener`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/publisherlistener.html#_CPPv4N8eprosima7fastdds3dds17PublisherListenerE) inherits from DataWriterListener will only be called if the triggering DataWriter has no Listener attached, or if the callback is disabled by the [`StatusMask`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/status/statusmask.html#_CPPv4N8eprosima7fastdds3dds10StatusMaskE) on the DataWriter.

[`PublisherListener`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/publisherlistener.html#_CPPv4N8eprosima7fastdds3dds17PublisherListenerE) does not add any new callback. Please, refer to the [DataWriterListener](../dataWriterListener/dataWriterListener.md) for the list of inherited callbacks and override examples.
