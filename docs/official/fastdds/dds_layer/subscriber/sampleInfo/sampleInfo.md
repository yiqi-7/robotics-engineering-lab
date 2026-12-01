# 3.4.7. SampleInfo

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/subscriber/sampleInfo/sampleInfo.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="sampleinfo"></a>
<a id="dds-layer-subscriber-sampleinfo"></a>

When a sample is retrieved from the [DataReader](../dataReader/dataReader.md), in addition to the sample data, a [`SampleInfo`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfoE) instance is returned. This object contains additional information that complements the returned data value and helps on its interpretation. For example, if the [valid_data](#dds-layer-subscriber-sampleinfo-validdata) value is `false`, the DataReader is not informing the application about a new value in the data instance, but a change on its status, and the returned data value must be discarded.

Please, refer to the section [Accessing received data](../dataReader/readingData.md) for more information regarding how received data can be accessed on the DataReader.

The following sections describe the data members of [`SampleInfo`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfoE) and the meaning of each one in relation to the returned sample data.

- [sample_state](#dds-layer-subscriber-sampleinfo-samplestate)
- [view_state](#dds-layer-subscriber-sampleinfo-viewstate)
- [instance_state](#dds-layer-subscriber-sampleinfo-instancestate)
- [disposed_generation_count](#dds-layer-subscriber-sampleinfo-disposedgenerationcount)
- [no_writers_generation_count](#dds-layer-subscriber-sampleinfo-nowritersgenerationcount)
- [sample_rank](#dds-layer-subscriber-sampleinfo-samplerank)
- [generation_rank](#dds-layer-subscriber-sampleinfo-generationrank)
- [absolute_generation_rank](#dds-layer-subscriber-sampleinfo-absolutegenerationrank)
- [source_timestamp](#dds-layer-subscriber-sampleinfo-sourcetimestamp)
- [instance_handle](#dds-layer-subscriber-sampleinfo-instancehandle)
- [publication_handle](#dds-layer-subscriber-sampleinfo-publicationhandle)
- [valid_data](#dds-layer-subscriber-sampleinfo-validdata)
- [sample_identity](#dds-layer-subscriber-sampleinfo-sampleidentity)
- [related_sample_identity](#dds-layer-subscriber-sampleinfo-relatedsampleidentity)

<a id="sample-state"></a>
<a id="dds-layer-subscriber-sampleinfo-samplestate"></a>

## 3.4.7.1. sample_state

[`sample_state`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo12sample_stateE) indicates whether or not the corresponding data sample has already been read previously. It can take one of these values:

- **READ**: The data sample has already been *read* or *taken* previously.
- **NOT_READ**: This is the first time this data sample has been retrieved.

<a id="view-state"></a>
<a id="dds-layer-subscriber-sampleinfo-viewstate"></a>

## 3.4.7.2. view_state

[`view_state`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo10view_stateE) indicates whether or not this is the very first sample of this data instance that the DataReader retrieves. It can take one of these values:

- **NEW**: This is the first time a sample of this instance is retrieved.
- **NOT_NEW**: Other samples of this instance have been retrieved previously.

<a id="instance-state"></a>
<a id="dds-layer-subscriber-sampleinfo-instancestate"></a>

## 3.4.7.3. instance_state

[`instance_state`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo14instance_stateE) indicates whether the instance is currently in existence or it has been disposed. In the latter case, it also provides information about the reason for the disposal. It can take one of these values:

- **ALIVE**: The instance is currently in existence.
- **NOT_ALIVE_DISPOSED**: A remote [DataWriter](../../publisher/dataWriter/dataWriter.md) disposed the instance.
- **NOT_ALIVE_NO_WRITERS**: The DataReader disposed the instance because no remote DataWriter that was publishing the instance is *alive*.

<a id="disposed-generation-count"></a>
<a id="dds-layer-subscriber-sampleinfo-disposedgenerationcount"></a>

## 3.4.7.4. disposed_generation_count

[`disposed_generation_count`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo25disposed_generation_countE) indicates the number of times the instance had become alive after it was disposed.

<a id="no-writers-generation-count"></a>
<a id="dds-layer-subscriber-sampleinfo-nowritersgenerationcount"></a>

## 3.4.7.5. no_writers_generation_count

[`no_writers_generation_count`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo27no_writers_generation_countE) indicates the number of times the instance had become alive after it was disposed as `NOT_ALIVE_NO_WRITERS`.

<a id="sample-rank"></a>
<a id="dds-layer-subscriber-sampleinfo-samplerank"></a>

## 3.4.7.6. sample_rank

[`sample_rank`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo11sample_rankE) indicates the number of samples of the same instance that have been received after this one. For example, a value of `5` means that there are 5 newer samples available on the DataReader.

Note

Currently the [`sample_rank`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo11sample_rankE) is not implemented, and its value is always set to `0`. It will be implemented on a future release of *Fast DDS*.

<a id="generation-rank"></a>
<a id="dds-layer-subscriber-sampleinfo-generationrank"></a>

## 3.4.7.7. generation_rank

[`generation_rank`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo15generation_rankE) indicates the number of times the instance was disposed and become alive again between the time the sample was received and the time the most recent sample of the same instance that is still held in the collection was received.

Note

Currently the [`generation_rank`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo15generation_rankE) is not implemented, and its value is always set to `0`. It will be implemented on a future release of *Fast DDS*.

<a id="absolute-generation-rank"></a>
<a id="dds-layer-subscriber-sampleinfo-absolutegenerationrank"></a>

## 3.4.7.8. absolute_generation_rank

`absolute_generation_rank` indicates the number of times the instance was disposed and become alive again between the time the sample was received and the time the most recent sample of the same instance (which may not be in the collection) was received.

Note

Currently the `absolute_generation_rank` is not implemented, and its value is always set to `0`. It will be implemented on a future release of *Fast DDS*.

<a id="source-timestamp"></a>
<a id="dds-layer-subscriber-sampleinfo-sourcetimestamp"></a>

## 3.4.7.9. source_timestamp

[`source_timestamp`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo16source_timestampE) holds the time stamp provided by the DataWriter when the sample was published.

<a id="instance-handle"></a>
<a id="dds-layer-subscriber-sampleinfo-instancehandle"></a>

## 3.4.7.10. instance_handle

[`instance_handle`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo15instance_handleE) handles of the local instance.

<a id="publication-handle"></a>
<a id="dds-layer-subscriber-sampleinfo-publicationhandle"></a>

## 3.4.7.11. publication_handle

[`publication_handle`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo18publication_handleE) handles of the DataWriter that published the data change.

<a id="valid-data"></a>
<a id="dds-layer-subscriber-sampleinfo-validdata"></a>

## 3.4.7.12. valid_data

[`valid_data`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo10valid_dataE) is a boolean that indicates whether the data sample contains a change in the value or not. Samples with this value set to false are used to communicate a change in the instance status, e.g., a change in the liveliness of the instance. In this case, the data sample should be dismissed as all the relevant information is in the data members of SampleInfo.

<a id="sample-identity"></a>
<a id="dds-layer-subscriber-sampleinfo-sampleidentity"></a>

## 3.4.7.13. sample_identity

[`sample_identity`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo15sample_identityE) is an extension for requester-replier configuration. It contains the DataWriter and the sequence number of the current message, and it is used by the replier to fill the [related_sample_identity](#dds-layer-subscriber-sampleinfo-relatedsampleidentity) when it sends the reply.

<a id="related-sample-identity"></a>
<a id="dds-layer-subscriber-sampleinfo-relatedsampleidentity"></a>

## 3.4.7.14. related_sample_identity

[`related_sample_identity`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/sampleinfo.html#_CPPv4N8eprosima7fastdds3dds10SampleInfo23related_sample_identityE) is an extension for requester-replier configuration. On reply messages, it contains the [sample_identity](#dds-layer-subscriber-sampleinfo-sampleidentity) of the related request message. It is used by the requester to be able to link each reply to the appropriate request.
