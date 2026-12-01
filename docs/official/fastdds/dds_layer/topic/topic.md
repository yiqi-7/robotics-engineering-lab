# 3.5. Topic

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topic.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="topic"></a>
<a id="dds-layer-topic"></a>

A Topic conceptually fits between publications and subscriptions. Each publication channel must be unambiguously identified by the subscriptions in order to receive only the data flow they are interested in, and not data from other publications. A Topic serves this purpose, allowing publications and subscriptions that share the same Topic to match and start communicating. In that sense, the Topic acts as a description for a data flow.

Publications are always linked to a single [Topic](topic/topic.md), while subscriptions are linked to a broader concept of [TopicDescription](topicDescription/topicDescription.md).

Topic class diagram

- [3.5.1. Topics, keys and instances](instances.md) [3.5.1.1. Instance advantages](instances.md) [3.5.1.2. Instance lifecycle](instances.md) [3.5.1.3. Practical applications](instances.md) [3.5.1.3.1. Commercial flights tracking](instances.md) [3.5.1.3.2. Relational databases](instances.md)

[3.5.1.1. Instance advantages](instances.md)

[3.5.1.2. Instance lifecycle](instances.md)

[3.5.1.3. Practical applications](instances.md) [3.5.1.3.1. Commercial flights tracking](instances.md) [3.5.1.3.2. Relational databases](instances.md)

- [3.5.2. TopicDescription](topicDescription/topicDescription.md)
- [3.5.3. Topic](topic/topic.md) [3.5.3.1. TopicQos](topic/topic.md) [3.5.3.1.1. Default TopicQos](topic/topic.md)

[3.5.3.1. TopicQos](topic/topic.md) [3.5.3.1.1. Default TopicQos](topic/topic.md)

- [3.5.4. ContentFilteredTopic](contentFilteredTopic/contentFilteredTopic.md)
- [3.5.5. TopicListener](topicListener/topicListener.md)
- [3.5.6. Definition of data types](typeSupport/typeSupport.md) [3.5.6.1. Dynamic data types](typeSupport/typeSupport.md) [3.5.6.2. Data types with a key](typeSupport/typeSupport.md) [3.5.6.3. Type support context](typeSupport/typeSupport.md)

[3.5.6.1. Dynamic data types](typeSupport/typeSupport.md)

[3.5.6.2. Data types with a key](typeSupport/typeSupport.md)

[3.5.6.3. Type support context](typeSupport/typeSupport.md)

- [3.5.7. Creating a Topic](topic/createTopic.md) [3.5.7.1. Profile based creation of a Topic](topic/createTopic.md) [3.5.7.2. Deleting a Topic](topic/createTopic.md)

[3.5.7.1. Profile based creation of a Topic](topic/createTopic.md)

[3.5.7.2. Deleting a Topic](topic/createTopic.md)

- [3.5.8. Filtering data on a Topic](contentFilteredTopic/createContentFilteredTopic.md) [3.5.8.1. Creating a ContentFilteredTopic](contentFilteredTopic/createContentFilteredTopic.md) [3.5.8.2. Updating the filter expression and parameters](contentFilteredTopic/createContentFilteredTopic.md) [3.5.8.3. Deleting a ContentFilteredTopic](contentFilteredTopic/createContentFilteredTopic.md)

[3.5.8.1. Creating a ContentFilteredTopic](contentFilteredTopic/createContentFilteredTopic.md)

[3.5.8.2. Updating the filter expression and parameters](contentFilteredTopic/createContentFilteredTopic.md)

[3.5.8.3. Deleting a ContentFilteredTopic](contentFilteredTopic/createContentFilteredTopic.md)

- [3.5.9. The default SQL-like filter](contentFilteredTopic/defaultFilter.md) [3.5.9.1. Grammar](contentFilteredTopic/defaultFilter.md) [3.5.9.2. Like condition](contentFilteredTopic/defaultFilter.md) [3.5.9.3. Match condition](contentFilteredTopic/defaultFilter.md) [3.5.9.4. Type comparisons](contentFilteredTopic/defaultFilter.md) [3.5.9.5. Example](contentFilteredTopic/defaultFilter.md)

[3.5.9.1. Grammar](contentFilteredTopic/defaultFilter.md)

[3.5.9.2. Like condition](contentFilteredTopic/defaultFilter.md)

[3.5.9.3. Match condition](contentFilteredTopic/defaultFilter.md)

[3.5.9.4. Type comparisons](contentFilteredTopic/defaultFilter.md)

[3.5.9.5. Example](contentFilteredTopic/defaultFilter.md)

- [3.5.10. Using custom filters](contentFilteredTopic/customFilters.md) [3.5.10.1. Creating the Custom Filter](contentFilteredTopic/customFilters.md) [3.5.10.2. Creating the Factory for the Custom Filter](contentFilteredTopic/customFilters.md) [3.5.10.3. Registering the Factory](contentFilteredTopic/customFilters.md) [3.5.10.4. Creating a ContentFilteredTopic using the Custom Filter](contentFilteredTopic/customFilters.md)

[3.5.10.1. Creating the Custom Filter](contentFilteredTopic/customFilters.md)

[3.5.10.2. Creating the Factory for the Custom Filter](contentFilteredTopic/customFilters.md)

[3.5.10.3. Registering the Factory](contentFilteredTopic/customFilters.md)

[3.5.10.4. Creating a ContentFilteredTopic using the Custom Filter](contentFilteredTopic/customFilters.md)

- [3.5.11. Where is filtering applied: writer vs reader side](contentFilteredTopic/writerFiltering.md) [3.5.11.1. Conditions for writer side filtering](contentFilteredTopic/writerFiltering.md) [3.5.11.2. Discovery race condition](contentFilteredTopic/writerFiltering.md) [3.5.11.3. Writer side filtering on late joiners Pro](contentFilteredTopic/writerFiltering.md)

[3.5.11.1. Conditions for writer side filtering](contentFilteredTopic/writerFiltering.md)

[3.5.11.2. Discovery race condition](contentFilteredTopic/writerFiltering.md)

[3.5.11.3. Writer side filtering on late joiners Pro](contentFilteredTopic/writerFiltering.md)

- [3.5.12. Fast DDS-Gen for data types source code generation](fastddsgen/fastddsgen.md) [3.5.12.1. Basic usage](fastddsgen/fastddsgen.md) [3.5.12.2. Output files](fastddsgen/fastddsgen.md)

[3.5.12.1. Basic usage](fastddsgen/fastddsgen.md)

[3.5.12.2. Output files](fastddsgen/fastddsgen.md)
