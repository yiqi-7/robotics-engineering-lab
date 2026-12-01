# 3.5.2. TopicDescription

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topicDescription/topicDescription.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="topicdescription"></a>
<a id="dds-layer-topic-topicdescription"></a>

[`TopicDescription`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicdescription.html#_CPPv4N8eprosima7fastdds3dds16TopicDescriptionE) is an abstract class that serves as the base for all classes describing a data flow. Applications will not create instances of [`TopicDescription`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicdescription.html#_CPPv4N8eprosima7fastdds3dds16TopicDescriptionE) directly, they must create instances of one of its specializations instead. At the moment, the only specializations implemented are [Topic](../topic/topic.md), and [ContentFilteredTopic](../contentFilteredTopic/contentFilteredTopic.md).
