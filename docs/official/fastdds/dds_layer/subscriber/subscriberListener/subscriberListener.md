# 3.4.2. SubscriberListener

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/subscriber/subscriberListener/subscriberListener.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="subscriberlistener"></a>
<a id="dds-layer-subscriber-subscriberlistener"></a>

[`SubscriberListener`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriberlistener.html#_CPPv4N8eprosima7fastdds3dds18SubscriberListenerE) is an abstract class defining the callbacks that will be triggered in response to state changes on the [Subscriber](../subscriber/subscriber.md). By default, all these callbacks are empty and do nothing. The user should implement a specialization of this class overriding the callbacks that are needed on the application. Callbacks that are not overridden will maintain their empty implementation.

SubscriberListener inherits from [DataReaderListener](../dataReaderListener/dataReaderListener.md). Therefore, it has the ability to react to all events that are reported to the [DataReader](../dataReader/dataReader.md). Since events are always notified to the most specific Entity Listener that can handle the event, callbacks that SubscriberListener inherits from DataReaderListener will only be called if the triggering DataReader has no Listener attached, or if the callback is disabled by the [`StatusMask`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/status/statusmask.html#_CPPv4N8eprosima7fastdds3dds10StatusMaskE) on the DataReader.

Additionally, SubscriberListener adds the following callback:

- [`on_data_on_readers()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriberlistener.html#_CPPv4N8eprosima7fastdds3dds18SubscriberListener18on_data_on_readersEP10Subscriber): New data is available on any DataReader belonging to this Subscriber. There is no queuing of invocations to this callback, meaning that if several new data changes are received at once, only one callback invocation may be issued for all of them, instead of one per change. If the application is retrieving the received data on this callback, it must keep [reading data](../dataReader/readingData.md) until no new changes are left.

Important

For more information about callbacks and its hierarchy, please refer to [Listener](../../core/entity/entity.md).

```
class CustomSubscriberListener : public SubscriberListener
{

public:

    CustomSubscriberListener()
        : SubscriberListener()
    {
    }

    virtual ~CustomSubscriberListener()
    {
    }

    virtual void on_data_on_readers(
            Subscriber* sub)
    {
        static_cast<void>(sub);
        std::cout << "New data available" << std::endl;
    }

};
```
