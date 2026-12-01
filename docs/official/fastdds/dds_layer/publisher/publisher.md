# 3.3. Publisher

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/publisher/publisher.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="publisher"></a>
<a id="dds-layer-publisher"></a>

A publication is defined by the association of a [DataWriter](dataWriter/dataWriter.md) to a [Publisher](publisher/publisher.md). To start publishing the values of a data instance, the application creates a new DataWriter in a Publisher. This DataWriter will be bound to the [Topic](../topic/topic.md) that describes the data type that is being transmitted. Remote subscriptions that match with this Topic will be able to receive the data value updates from the DataWriter.

[3.3.1. Publisher](publisher/publisher.md) [3.3.1.1. PublisherQos](publisher/publisher.md) [3.3.1.1.1. Default PublisherQos](publisher/publisher.md) [3.3.2. PublisherListener](publisherListener/publisherListener.md) [3.3.3. Creating a Publisher](publisher/createPublisher.md) [3.3.3.1. Profile based creation of a Publisher](publisher/createPublisher.md) [3.3.3.2. Deleting a Publisher](publisher/createPublisher.md) [3.3.4. DataWriter](dataWriter/dataWriter.md) [3.3.4.1. DataWriterQos](dataWriter/dataWriter.md) [3.3.4.1.1. Default DataWriterQos](dataWriter/dataWriter.md) [3.3.4.2. Type support context](dataWriter/dataWriter.md) [3.3.5. DataWriterListener](dataWriterListener/dataWriterListener.md) [3.3.5.1. on_unacknowledged_sample_removed callback](dataWriterListener/dataWriterListener.md) [3.3.6. Creating a DataWriter](dataWriter/createDataWriter.md) [3.3.6.1. Profile based creation of a DataWriter](dataWriter/createDataWriter.md) [3.3.6.2. Creating a DataWriter with a custom PayloadPool](dataWriter/createDataWriter.md) [3.3.6.3. Deleting a DataWriter](dataWriter/createDataWriter.md) [3.3.7. Publishing data](dataWriter/publishingData.md) [3.3.7.1. Blocking of the write operation](dataWriter/publishingData.md) [3.3.7.2. Borrowing a data buffer](dataWriter/publishingData.md) [3.3.7.3. Prefiltering out DataReaders](dataWriter/publishingData.md)
