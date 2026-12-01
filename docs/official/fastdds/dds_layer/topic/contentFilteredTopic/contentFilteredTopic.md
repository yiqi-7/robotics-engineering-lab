# 3.5.4. ContentFilteredTopic

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/contentFilteredTopic/contentFilteredTopic.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="contentfilteredtopic"></a>
<a id="dds-layer-topic-contentfilteredtopic"></a>

A [`ContentFilteredTopic`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/contentfilteredtopic.html#_CPPv4N8eprosima7fastdds3dds20ContentFilteredTopicE) is a specialization of the broader concept of [TopicDescription](../topicDescription/topicDescription.md). A ContentFilteredTopic is a Topic with filtering properties. It makes it possible to subscribe to a Topic while at the same time specify interest on a subset of the Topic’s data.

Important

Note that a ContentFilteredTopic can only be used to create a DataReader, not a DataWriter.

A ContentFilteredTopic provides a relationship between a [Topic](../topic/topic.md), called the related topic, and some user-defined filtering properties:

- A **filter expression**, which establishes a logical expression on the content of the related topic. It is similar to the WHERE clause in a SQL statement.
- A list of **expression parameters**, which give values to the parameters present in the filter expression. There must be one parameter string for each parameter in the filter expression.

Note that a ContentFilteredTopic is *not* an Entity, and thus it has neither QoS nor listener. A DataReader created with a ContentFilteredTopic will use the QoS from the related topic. Multiple DataReaders can be created for the same ContentFilteredTopic, and changing the filter properties of a ContentFilteredTopic will affect all DataReaders using it.

Please refer to [Filtering data on a Topic](createContentFilteredTopic.md) and [Where is filtering applied: writer vs reader side](writerFiltering.md) for more information about how to use [`ContentFilteredTopic`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/contentfilteredtopic.html#_CPPv4N8eprosima7fastdds3dds20ContentFilteredTopicE).
