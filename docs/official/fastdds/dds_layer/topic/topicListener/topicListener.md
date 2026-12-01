# 3.5.5. TopicListener

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topicListener/topicListener.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="topiclistener"></a>
<a id="dds-layer-topic-topiclistener"></a>

[`TopicListener`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topiclistener.html#_CPPv4N8eprosima7fastdds3dds13TopicListenerE) is an abstract class defining the callbacks that will be triggered in response to state changes on the [Topic](../topic/topic.md). By default, all these callbacks are empty and do nothing. The user should implement a specialization of this class overriding the callbacks that are needed on the application. Callbacks that are not overridden will maintain their empty implementation.

TopicListener has the following callback:

- [`on_inconsistent_topic()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topiclistener.html#_CPPv4N8eprosima7fastdds3dds13TopicListener21on_inconsistent_topicEP5Topic23InconsistentTopicStatus): A remote Topic is discovered with the same name but different characteristics as another locally created Topic.

Warning

Currently [`on_inconsistent_topic()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topiclistener.html#_CPPv4N8eprosima7fastdds3dds13TopicListener21on_inconsistent_topicEP5Topic23InconsistentTopicStatus) is not implemented (it will never be called), and will be implemented on a future release of *Fast DDS*.

```
class CustomTopicListener : public TopicListener
{

public:

    CustomTopicListener()
        : TopicListener()
    {
    }

    virtual ~CustomTopicListener()
    {
    }

    void on_inconsistent_topic(
            Topic* topic,
            InconsistentTopicStatus status) override
    {
        static_cast<void>(topic);
        static_cast<void>(status);
        std::cout << "Inconsistent topic received discovered" << std::endl;
    }

};
```
