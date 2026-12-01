# 3.4.4. DataReader

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/subscriber/dataReader/dataReader.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="datareader"></a>
<a id="dds-layer-subscriber-datareader"></a>

A [`DataReader`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#_CPPv4N8eprosima7fastdds3dds10DataReaderE) is attached to exactly one [Subscriber](../subscriber/subscriber.md) that acts as a factory for it. Additionally, each DataReader is bound to a single [Topic](../../topic/topic/topic.md) since its creation. This Topic must exist prior to the creation of the DataReader, and must be bound to the data type that the DataReader wants to publish.

The effect of creating a new DataReader in a Subscriber for a specific Topic is to initiate a new subscription with the name and data type described by the Topic.

Once the DataReader is created, the application will be informed when changes in the data value are received from remote publications. These changes can then be retrieved using the [`DataReader::read_next_sample()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#_CPPv4N8eprosima7fastdds3dds10DataReader16read_next_sampleEPvP10SampleInfo) or [`DataReader::take_next_sample()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#_CPPv4N8eprosima7fastdds3dds10DataReader16take_next_sampleEPvP10SampleInfo) member functions of the DataReader.

<a id="datareaderqos"></a>
<a id="dds-layer-subscriber-datareaderqos"></a>

## 3.4.4.1. DataReaderQos

[`DataReaderQoS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQosE) controls the behavior of the [DataReader](#dds-layer-subscriber-datareader). Internally it contains the following [`QosPolicy`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/qospolicy.html#_CPPv4N8eprosima7fastdds3dds9QosPolicyE) objects:

| QosPolicy class | Accessor/Mutator | Mutable |
|---|---|---|
| [DurabilityQosPolicy](../../core/policy/standardQosPolicies.md) | [`durability()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos10durabilityEv) | No |
| [DurabilityServiceQosPolicy](../../core/policy/standardQosPolicies.md) | [`durability_service()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos18durability_serviceEv) | Yes |
| [DeadlineQosPolicy](../../core/policy/standardQosPolicies.md) | [`deadline()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos8deadlineEv) | Yes |
| [LatencyBudgetQosPolicy](../../core/policy/standardQosPolicies.md) | [`latency_budget()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos14latency_budgetEv) | Yes |
| [LivelinessQosPolicy](../../core/policy/standardQosPolicies.md) | [`liveliness()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos10livelinessEv) | No |
| [ReliabilityQosPolicy](../../core/policy/standardQosPolicies.md) | [`reliability()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos11reliabilityEv) | No (*) |
| [DestinationOrderQosPolicy](../../core/policy/standardQosPolicies.md) | [`destination_order()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos17destination_orderEv) | No |
| [HistoryQosPolicy](../../core/policy/standardQosPolicies.md) | [`history()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos7historyEv) | No |
| [ResourceLimitsQosPolicy](../../core/policy/standardQosPolicies.md) | [`resource_limits()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos15resource_limitsEv) | No |
| [LifespanQosPolicy](../../core/policy/standardQosPolicies.md) | [`lifespan()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos8lifespanEv) | Yes |
| [UserDataQosPolicy](../../core/policy/standardQosPolicies.md) | [`user_data()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos9user_dataEv) | Yes |
| [OwnershipQosPolicy](../../core/policy/standardQosPolicies.md) | [`ownership()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos9ownershipEv) | No |
| [PropertyPolicyQos](../../core/policy/eprosimaExtensions.md) | [`properties()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos10propertiesEv) | Yes |
| [RTPSEndpointQos](../../core/policy/eprosimaExtensions.md) | [`endpoint()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos8endpointEv) | Yes |
| [ReaderResourceLimitsQos](../../core/policy/eprosimaExtensions.md) | [`reader_resource_limits()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos22reader_resource_limitsEv) | Yes |
| [RTPSEndpointTimeBasedFilterQosPolicy](../../core/policy/standardQosPolicies.md) | [`time_based_filter()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos17time_based_filterEv) | Yes |
| [ReaderDataLifecycleQosPolicy](../../core/policy/standardQosPolicies.md) | [`reader_data_lifecycle()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos21reader_data_lifecycleEv) | Yes |
| [RTPSReliableReaderQos](../../core/policy/eprosimaExtensions.md) | [`reliable_reader_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos19reliable_reader_qosEv) | Yes (*) |
| [TypeConsistencyEnforcementQosPolicy](../../core/policy/xtypesExtensions.md) | [`type_consistency()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos16type_consistencyEv) | Yes |
| [DataRepresentationQosPolicy](../../core/policy/xtypesExtensions.md) | [`representation()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4NK8eprosima7fastdds3dds13DataReaderQos14representationEv) | Yes |
| [DataSharingQosPolicy](../../core/policy/eprosimaExtensions.md) | [`data_sharing()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos12data_sharingEv) | No |
| `boolean` | [`expects_inline_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4NK8eprosima7fastdds3dds13DataReaderQos18expects_inline_qosEv) | Yes |

The following non-consolidated property-assigned QoS apply to DataReaders:

| Property name | Non-consolidated QoS |
|---|---|
| partitions | [Endpoint Partitions](../../../property_policies/non_consolidated_qos.md) |

Refer to the detailed description of each [`QosPolicy`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/qospolicy.html#_CPPv4N8eprosima7fastdds3dds9QosPolicyE) class for more information about their usage and default values.

Note

Reliability kind (whether the publication is reliable or best effort) is not mutable. However, the [`max_blocking_time`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicy.html#_CPPv4N8eprosima7fastdds3dds20ReliabilityQosPolicy17max_blocking_timeE) data member of [`ReliabilityQosPolicy`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicy.html#_CPPv4N8eprosima7fastdds3dds20ReliabilityQosPolicyE) can be modified any time.

Note

Not all data members of RTPSReliableReaderQos are mutable, please refer to [RTPSReliableReaderQos](../../core/policy/eprosimaExtensions.md) for more information.

The QoS value of a previously created DataReader can be modified using the [`DataReader::set_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#_CPPv4N8eprosima7fastdds3dds10DataReader7set_qosERK13DataReaderQos) member function.

```
// Create a DataReader with default DataReaderQos
DataReader* data_reader =
        subscriber->create_datareader(topic, DATAREADER_QOS_DEFAULT);
if (nullptr == data_reader)
{
    // Error
    return;
}

// Get the current QoS or create a new one from scratch
DataReaderQos qos = data_reader->get_qos();

// Modify QoS attributes
// (...)

// Assign the new Qos to the object
data_reader->set_qos(qos);
```

<a id="default-datareaderqos"></a>
<a id="dds-layer-defaultdatareaderqos"></a>

### 3.4.4.1.1. Default DataReaderQos

The default DataReaderQos refers to the value returned by the [`get_default_datareader_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriber_class.html#_CPPv4NK8eprosima7fastdds3dds10Subscriber26get_default_datareader_qosEv) member function on the [Subscriber](../subscriber/subscriber.md) instance. The special value `DATAREADER_QOS_DEFAULT` can be used as QoS argument on [`create_datareader()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriber_class.html#_CPPv4N8eprosima7fastdds3dds10Subscriber17create_datareaderEP16TopicDescriptionRK13DataReaderQosP18DataReaderListenerRK10StatusMaskNSt10shared_ptrIN7fastdds4rtps12IPayloadPoolEEE) or [`DataReader::set_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#_CPPv4N8eprosima7fastdds3dds10DataReader7set_qosERK13DataReaderQos) member functions to indicate that the current default DataReaderQos should be used.

When the system starts, the default DataReaderQos is equivalent to the default constructed value [`DataReaderQos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos13DataReaderQosEv). The default DataReaderQos can be modified at any time using the [`set_default_datareader_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriber_class.html#_CPPv4N8eprosima7fastdds3dds10Subscriber26set_default_datareader_qosERK13DataReaderQos) member function on the Subscriber instance. Modifying the default DataReaderQos will not affect already existing [DataReader](#dds-layer-subscriber-datareader) instances.

```
// Get the current QoS or create a new one from scratch
DataReaderQos qos_type1 = subscriber->get_default_datareader_qos();

// Modify QoS attributes
// (...)

// Set as the new default DataReaderQos
if (subscriber->set_default_datareader_qos(qos_type1) != RETCODE_OK)
{
    // Error
    return;
}

// Create a DataReader with the new default DataReaderQos.
DataReader* data_reader_with_qos_type1 =
        subscriber->create_datareader(topic, DATAREADER_QOS_DEFAULT);
if (nullptr == data_reader_with_qos_type1)
{
    // Error
    return;
}

// Get the current QoS or create a new one from scratch
DataReaderQos qos_type2;

// Modify QoS attributes
// (...)

// Set as the new default DataReaderQos
if (subscriber->set_default_datareader_qos(qos_type2) != RETCODE_OK)
{
    // Error
    return;
}

// Create a DataReader with the new default DataReaderQos.
DataReader* data_reader_with_qos_type2 =
        subscriber->create_datareader(topic, DATAREADER_QOS_DEFAULT);
if (nullptr == data_reader_with_qos_type2)
{
    // Error
    return;
}

// Resetting the default DataReaderQos to the original default constructed values
if (subscriber->set_default_datareader_qos(DATAREADER_QOS_DEFAULT)
        != RETCODE_OK)
{
    // Error
    return;
}

// The previous instruction is equivalent to the following
if (subscriber->set_default_datareader_qos(DataReaderQos())
        != RETCODE_OK)
{
    // Error
    return;
}
```

[`set_default_datareader_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriber_class.html#_CPPv4N8eprosima7fastdds3dds10Subscriber26set_default_datareader_qosERK13DataReaderQos) member function also accepts the special value `DATAREADER_QOS_DEFAULT` as input argument. This will reset the current default DataReaderQos to default constructed value [`DataReaderQos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos13DataReaderQosEv).

```
// Create a custom DataReaderQos
DataReaderQos custom_qos;

// Modify QoS attributes
// (...)

// Create a DataWriter with a custom DataReaderQos
DataReader* data_reader = subscriber->create_datareader(topic, custom_qos);
if (nullptr == data_reader)
{
    // Error
    return;
}

// Set the QoS on the DataWriter to the default
if (data_reader->set_qos(DATAREADER_QOS_DEFAULT) != RETCODE_OK)
{
    // Error
    return;
}

// The previous instruction is equivalent to the following:
if (data_reader->set_qos(subscriber->get_default_datareader_qos())
        != RETCODE_OK)
{
    // Error
    return;
}
```

Note

The value `DATAREADER_QOS_DEFAULT` has different meaning depending on where it is used:

- On [`create_datareader()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriber_class.html#_CPPv4N8eprosima7fastdds3dds10Subscriber17create_datareaderEP16TopicDescriptionRK13DataReaderQosP18DataReaderListenerRK10StatusMaskNSt10shared_ptrIN7fastdds4rtps12IPayloadPoolEEE) and [`DataReader::set_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#_CPPv4N8eprosima7fastdds3dds10DataReader7set_qosERK13DataReaderQos) it refers to the default DataReaderQos as returned by [`get_default_datareader_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriber_class.html#_CPPv4NK8eprosima7fastdds3dds10Subscriber26get_default_datareader_qosEv).
- On [`set_default_datareader_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/subscriber_class.html#_CPPv4N8eprosima7fastdds3dds10Subscriber26set_default_datareader_qosERK13DataReaderQos) it refers to the default constructed [`DataReaderQos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareaderqos.html#_CPPv4N8eprosima7fastdds3dds13DataReaderQos13DataReaderQosEv).

<a id="type-support-context"></a>
<a id="dds-layer-subscriber-datareader-type-support-context"></a>

## 3.4.4.2. Type support context

A DataReader can be configured with a [type support context](../../topic/typeSupport/typeSupport.md) that is forwarded to the [`TopicDataType`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicdatatype.html#_CPPv4N8eprosima7fastdds3dds13TopicDataTypeE) callbacks on every read operation. This allows the type implementation to rely on per-reader information (e.g., bounded sizes) without resorting to global state.

The context must be set **before** enabling the DataReader using [`DataReader::set_type_support_context()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#_CPPv4N8eprosima7fastdds3dds10DataReader24set_type_support_contextERKNSt10shared_ptrIN13TopicDataType7ContextEEE). Calling this method on an already-enabled DataReader returns `RETCODE_ILLEGAL_OPERATION`.

```
// User-defined context struct carrying per-reader configuration.
struct MyContext : public TopicDataType::Context
{
    uint32_t string_max_length = 0;
    uint32_t sequence_max_length = 0;
};

// Create a DataReader (initially disabled, e.g. via participant QoS).
DataReaderQos reader_qos = DATAREADER_QOS_DEFAULT;
DataReader* reader = subscriber->create_datareader(topic, reader_qos);

// Create a context carrying per-reader configuration.
auto context = std::make_shared<MyContext>();
context->string_max_length = 512;
context->sequence_max_length = 1024;

// Set it before enabling the DataReader.
ReturnCode_t ret = reader->set_type_support_context(context);
assert(ret == RETCODE_OK);

// Then enable the reader (e.g., by enabling its DomainParticipant).
```
