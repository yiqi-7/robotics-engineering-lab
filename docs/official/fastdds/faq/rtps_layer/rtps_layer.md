# 19.3. RTPS LAYER Frequently Asked Questions

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/faq/rtps_layer/rtps_layer.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="rtps-layer-frequently-asked-questions"></a>
<a id="freq-rtps-layer-questions"></a>

What is the primary function of the RTPS Layer in eprosima Fast DDS, and how does it differ from the DDS Layer? The lower level RTPS Layer of eprosima Fast DDS serves as an implementation of the protocol defined in the RTPS standard. This layer provides more control over the internals of the communication protocol than the DDS Layer, so advanced users have finer control over the library’s functionalities. For further information, refer to [RTPS Layer](../../rtps_layer/rtps_layer.md).

What is the primary responsibility of an "RTPSParticipant" in the context of the RTPS Layer? As the RTPS standard specifies, `RTPSWriters` and `RTPSReaders` are always associated with a `History` element. In the DDS Layer, its creation and management is hidden, but in the RTPS Layer, you have full control over its creation and configuration. For further information, refer to [RTPS Layer](../../rtps_layer/rtps_layer.md).

What is the purpose of creating a "WriterHistory" when creating an RTPS Writer? Writers are created with [`RTPSDomain::createRTPSWriter()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/RTPSDomain.html#_CPPv4N8eprosima7fastdds4rtps10RTPSDomain16createRTPSWriterEP15RTPSParticipantR16WriterAttributesP13WriterHistoryP14WriterListener) and configured with a `WriterAttributes` structure. They also need a `WriterHistory` which is configured with a `HistoryAttributes` structure. For further information, refer to [RTPS Layer](../../rtps_layer/rtps_layer.md).

What is the purpose of using the "History" element in the RTPS Layer? In the RTPS Protocol, Readers and Writers save the data about a topic in their associated Histories. Each piece of data is represented by a Change, which *eprosima Fast DDS* implements as `CacheChange_t`. Changes are always managed by the History. For further information, refer to [RTPS Layer](../../rtps_layer/rtps_layer.md).

How can a custom Payload Pool improve the performance of Writers and Readers in RTPS, and what should be considered when implementing one? A custom payload pool can improve the performance of writers and readers in RTPS by optimizing memory usage and reducing costly memory allocation operations, especially when dealing with large or variable-sized data. When implementing one, it is essential to ensure that the payload size accommodates the serialized user data plus metadata, and to choose a strategy (e.g., preallocated, dynamic) that balances memory usage and allocation efficiency based on application needs. For further information, refer to [Using a custom Payload Pool](../../rtps_layer/rtps_layer.md).
