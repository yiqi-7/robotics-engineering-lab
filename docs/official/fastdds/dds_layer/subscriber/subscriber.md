# 3.4. Subscriber

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/subscriber/subscriber.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="subscriber"></a>
<a id="dds-layer-subscriber"></a>

A subscription is defined by the association of a [DataReader](dataReader/dataReader.md) to a [Subscriber](subscriber/subscriber.md). To start receiving updates of a publication, the application creates a new DataReader in a Subscriber. This DataReader will be bound to the [Topic](../topic/topic/topic.md) that describes the data type that is going to be received. The DataReader will then start receiving data value updates from remote publications that match this Topic.

When the Subscriber receives data, it informs the application that new data is available. Then, the application can use the DataReader to get the received data.

Subscriber class diagram

- [3.4.1. Subscriber](subscriber/subscriber.md) [3.4.1.1. SubscriberQos](subscriber/subscriber.md) [3.4.1.1.1. Default SubscriberQos](subscriber/subscriber.md)

[3.4.1.1. SubscriberQos](subscriber/subscriber.md) [3.4.1.1.1. Default SubscriberQos](subscriber/subscriber.md)

- [3.4.2. SubscriberListener](subscriberListener/subscriberListener.md)
- [3.4.3. Creating a Subscriber](subscriber/createSubscriber.md) [3.4.3.1. Profile based creation of a Subscriber](subscriber/createSubscriber.md) [3.4.3.2. Deleting a Subscriber](subscriber/createSubscriber.md)

[3.4.3.1. Profile based creation of a Subscriber](subscriber/createSubscriber.md)

[3.4.3.2. Deleting a Subscriber](subscriber/createSubscriber.md)

- [3.4.4. DataReader](dataReader/dataReader.md) [3.4.4.1. DataReaderQos](dataReader/dataReader.md) [3.4.4.1.1. Default DataReaderQos](dataReader/dataReader.md) [3.4.4.2. Type support context](dataReader/dataReader.md)

[3.4.4.1. DataReaderQos](dataReader/dataReader.md) [3.4.4.1.1. Default DataReaderQos](dataReader/dataReader.md)

[3.4.4.2. Type support context](dataReader/dataReader.md)

- [3.4.5. DataReaderListener](dataReaderListener/dataReaderListener.md)
- [3.4.6. Creating a DataReader](dataReader/createDataReader.md) [3.4.6.1. Profile based creation of a DataReader](dataReader/createDataReader.md) [3.4.6.2. Creating a DataWriter with a custom PayloadPool](dataReader/createDataReader.md) [3.4.6.3. Deleting a DataReader](dataReader/createDataReader.md)

[3.4.6.1. Profile based creation of a DataReader](dataReader/createDataReader.md)

[3.4.6.2. Creating a DataWriter with a custom PayloadPool](dataReader/createDataReader.md)

[3.4.6.3. Deleting a DataReader](dataReader/createDataReader.md)

- [3.4.7. SampleInfo](sampleInfo/sampleInfo.md) [3.4.7.1. sample_state](sampleInfo/sampleInfo.md) [3.4.7.2. view_state](sampleInfo/sampleInfo.md) [3.4.7.3. instance_state](sampleInfo/sampleInfo.md) [3.4.7.4. disposed_generation_count](sampleInfo/sampleInfo.md) [3.4.7.5. no_writers_generation_count](sampleInfo/sampleInfo.md) [3.4.7.6. sample_rank](sampleInfo/sampleInfo.md) [3.4.7.7. generation_rank](sampleInfo/sampleInfo.md) [3.4.7.8. absolute_generation_rank](sampleInfo/sampleInfo.md) [3.4.7.9. source_timestamp](sampleInfo/sampleInfo.md) [3.4.7.10. instance_handle](sampleInfo/sampleInfo.md) [3.4.7.11. publication_handle](sampleInfo/sampleInfo.md) [3.4.7.12. valid_data](sampleInfo/sampleInfo.md) [3.4.7.13. sample_identity](sampleInfo/sampleInfo.md) [3.4.7.14. related_sample_identity](sampleInfo/sampleInfo.md)

[3.4.7.1. sample_state](sampleInfo/sampleInfo.md)

[3.4.7.2. view_state](sampleInfo/sampleInfo.md)

[3.4.7.3. instance_state](sampleInfo/sampleInfo.md)

[3.4.7.4. disposed_generation_count](sampleInfo/sampleInfo.md)

[3.4.7.5. no_writers_generation_count](sampleInfo/sampleInfo.md)

[3.4.7.6. sample_rank](sampleInfo/sampleInfo.md)

[3.4.7.7. generation_rank](sampleInfo/sampleInfo.md)

[3.4.7.8. absolute_generation_rank](sampleInfo/sampleInfo.md)

[3.4.7.9. source_timestamp](sampleInfo/sampleInfo.md)

[3.4.7.10. instance_handle](sampleInfo/sampleInfo.md)

[3.4.7.11. publication_handle](sampleInfo/sampleInfo.md)

[3.4.7.12. valid_data](sampleInfo/sampleInfo.md)

[3.4.7.13. sample_identity](sampleInfo/sampleInfo.md)

[3.4.7.14. related_sample_identity](sampleInfo/sampleInfo.md)

- [3.4.8. Accessing received data](dataReader/readingData.md) [3.4.8.1. Loaning and Returning Data and SampleInfo Sequences](dataReader/readingData.md) [3.4.8.2. Processing returned data](dataReader/readingData.md) [3.4.8.3. Accessing data on callbacks](dataReader/readingData.md) [3.4.8.4. Accessing data with a waiting thread](dataReader/readingData.md) [3.4.8.4.1. Wait-sets and DataAvailable status condition](dataReader/readingData.md) [3.4.8.4.2. DataReader non-blocking calls](dataReader/readingData.md)

[3.4.8.1. Loaning and Returning Data and SampleInfo Sequences](dataReader/readingData.md)

[3.4.8.2. Processing returned data](dataReader/readingData.md)

[3.4.8.3. Accessing data on callbacks](dataReader/readingData.md)

[3.4.8.4. Accessing data with a waiting thread](dataReader/readingData.md) [3.4.8.4.1. Wait-sets and DataAvailable status condition](dataReader/readingData.md) [3.4.8.4.2. DataReader non-blocking calls](dataReader/readingData.md)
