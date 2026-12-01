# 3.5.3. Topic

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topic/topic.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。

---

A [`Topic`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topic_class.html#_CPPv4N8eprosima7fastdds3dds5TopicE) is a specialization of the broader concept of [TopicDescription](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topicDescription/topicDescription.html#dds-layer-topic-topicdescription). A Topic represents a single data flow between [Publisher](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/publisher/publisher/publisher.html#dds-layer-publisher-publisher) and [Subscriber](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/subscriber/subscriber/subscriber.html#dds-layer-subscriber-subscriber), providing:

- The name to identify the data flow.
- The data type that is transmitted on that flow.
- The QoS values related to the data itself.

The behavior of the Topic can be modified with the QoS values specified on [TopicQos](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topic/topic.html#dds-layer-topic-topicqos). The QoS values can be set at the creation of the Topic, or modified later with the [`Topic::set_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topic_class.html#_CPPv4N8eprosima7fastdds3dds5Topic7set_qosERK8TopicQos) member function.

Like other Entities, Topic accepts a Listener that will be notified of status changes on the Topic.

Please refer to [Creating a Topic](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topic/createTopic.html#dds-layer-topic-creation) for more information about how to create a [`Topic`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topic_class.html#_CPPv4N8eprosima7fastdds3dds5TopicE).

## 3.5.3.1. TopicQos

[`TopicQos`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4N8eprosima7fastdds3dds8TopicQosE) controls the behavior of the Topic. Internally it contains the following [`QosPolicy`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/qospolicy.html#_CPPv4N8eprosima7fastdds3dds9QosPolicyE) objects:

| QosPolicy class | Accessor | Mutable |
|---|---|---|
| [TopicDataQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#topicdataqospolicy) | [`topic_data()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos10topic_dataEv) | Yes |
| [DurabilityQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#durabilityqospolicy) | [`durability()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos10durabilityEv) | Yes |
| [DurabilityServiceQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#durabilityserviceqospolicy) | [`durability_service()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos18durability_serviceEv) | Yes |
| [DeadlineQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#deadlineqospolicy) | [`deadline()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos8deadlineEv) | Yes |
| [LatencyBudgetQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#latencybudgetqospolicy) | [`latency_budget()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos14latency_budgetEv) | Yes |
| [LivelinessQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#livelinessqospolicy) | [`liveliness()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos10livelinessEv) | Yes |
| [ReliabilityQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#reliabilityqospolicy) | [`reliability()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos11reliabilityEv) | Yes |
| [DestinationOrderQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#destinationorderqospolicy) | [`destination_order()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos17destination_orderEv) | Yes |
| [HistoryQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#historyqospolicy) | [`history()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos7historyEv) | Yes |
| [ResourceLimitsQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#resourcelimitsqospolicy) | [`resource_limits()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos15resource_limitsEv) | Yes |
| [TransportPriorityQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#transportpriorityqospolicy) | [`transport_priority()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos18transport_priorityEv) | Yes |
| [LifespanQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#lifespanqospolicy) | [`lifespan()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos8lifespanEv) | Yes |
| [OwnershipQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/standardQosPolicies.html#ownershipqospolicy) | [`ownership()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos9ownershipEv) | Yes |
| [DataRepresentationQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/xtypesExtensions.html#datarepresentationqospolicy) | [`representation()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4NK8eprosima7fastdds3dds8TopicQos14representationEv) | Yes |

Refer to the detailed description of each QosPolicy-api class for more information about their usage and default values.

The QoS value of a previously created Topic can be modified using the [`Topic::set_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topic_class.html#_CPPv4N8eprosima7fastdds3dds5Topic7set_qosERK8TopicQos) member function.

```
// Create a DomainParticipant in the desired domain
DomainParticipant* participant =
        DomainParticipantFactory::get_instance()->create_participant(0, PARTICIPANT_QOS_DEFAULT);
if (nullptr == participant)
{
    // Error
    return;
}

// Create a Topic with default TopicQos
Topic* topic =
        participant->create_topic("TopicName", "DataTypeName", TOPIC_QOS_DEFAULT);
if (nullptr == topic)
{
    // Error
    return;
}

// Get the current QoS or create a new one from scratch
TopicQos qos = topic->get_qos();

// Modify QoS attributes
// (...)

// Assign the new Qos to the object
topic->set_qos(qos);
```

### 3.5.3.1.1. Default TopicQos

The default [TopicQos](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/topic/topic/topic.html#dds-layer-topic-topicqos) refers to the value returned by the [`get_default_topic_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4NK8eprosima7fastdds3dds17DomainParticipant21get_default_topic_qosEv) member function on the [DomainParticipant](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/domain/domainParticipant/domainParticipant.html#dds-layer-domainparticipant) instance. The special value `TOPIC_QOS_DEFAULT` can be used as QoS argument on [`create_topic()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipant12create_topicERKNSt6stringERKNSt6stringERK8TopicQosR12ReturnCode_tP13TopicListenerRK10StatusMask) or [`Topic::set_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topic_class.html#_CPPv4N8eprosima7fastdds3dds5Topic7set_qosERK8TopicQos) member functions to indicate that the current default TopicQos should be used.

When the system starts, the default TopicQos is equivalent to the default constructed value [`TopicQos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4N8eprosima7fastdds3dds8TopicQos8TopicQosEv). The default TopicQos can be modified at any time using the [`get_default_topic_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4NK8eprosima7fastdds3dds17DomainParticipant21get_default_topic_qosEv) member function on the DomainParticipant instance. Modifying the default TopicQos will not affect already existing Topic instances.

```
// Create a DomainParticipant in the desired domain
DomainParticipant* participant =
        DomainParticipantFactory::get_instance()->create_participant(0, PARTICIPANT_QOS_DEFAULT);
if (nullptr == participant)
{
    // Error
    return;
}

// Get the current QoS or create a new one from scratch
TopicQos qos_type1 = participant->get_default_topic_qos();

// Modify QoS attributes
// (...)

// Set as the new default TopicQos
if (participant->set_default_topic_qos(qos_type1) != RETCODE_OK)
{
    // Error
    return;
}

// Create a Topic with the new default TopicQos.
Topic* topic_with_qos_type1 =
        participant->create_topic("TopicName", "DataTypeName", TOPIC_QOS_DEFAULT);
if (nullptr == topic_with_qos_type1)
{
    // Error
    return;
}

// Get the current QoS or create a new one from scratch
TopicQos qos_type2;

// Modify QoS attributes
// (...)

// Set as the new default TopicQos
if (participant->set_default_topic_qos(qos_type2) != RETCODE_OK)
{
    // Error
    return;
}

// Create a Topic with the new default TopicQos.
Topic* topic_with_qos_type2 =
        participant->create_topic("TopicName", "DataTypeName", TOPIC_QOS_DEFAULT);
if (nullptr == topic_with_qos_type2)
{
    // Error
    return;
}

// Resetting the default TopicQos to the original default constructed values
if (participant->set_default_topic_qos(TOPIC_QOS_DEFAULT)
        != RETCODE_OK)
{
    // Error
    return;
}

// The previous instruction is equivalent to the following
if (participant->set_default_topic_qos(TopicQos())
        != RETCODE_OK)
{
    // Error
    return;
}
```

[`get_default_topic_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4NK8eprosima7fastdds3dds17DomainParticipant21get_default_topic_qosEv) member function also accepts the value `TOPIC_QOS_DEFAULT` as input argument. This will reset the current default TopicQos to default constructed value [`TopicQos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4N8eprosima7fastdds3dds8TopicQos8TopicQosEv).

```
// Create a DomainParticipant in the desired domain
DomainParticipant* participant =
        DomainParticipantFactory::get_instance()->create_participant(0, PARTICIPANT_QOS_DEFAULT);
if (nullptr == participant)
{
    // Error
    return;
}

// Create a custom TopicQos
TopicQos custom_qos;

// Modify QoS attributes
// (...)

// Create a topic with a custom TopicQos
Topic* topic = participant->create_topic("TopicName", "DataTypeName", custom_qos);
if (nullptr == topic)
{
    // Error
    return;
}

// Set the QoS on the topic to the default
if (topic->set_qos(TOPIC_QOS_DEFAULT) != RETCODE_OK)
{
    // Error
    return;
}

// The previous instruction is equivalent to the following:
if (topic->set_qos(participant->get_default_topic_qos())
        != RETCODE_OK)
{
    // Error
    return;
}
```

Note

The value `TOPIC_QOS_DEFAULT` has different meaning depending on where it is used:

- On [`create_topic()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipant12create_topicERKNSt6stringERKNSt6stringERK8TopicQosR12ReturnCode_tP13TopicListenerRK10StatusMask) and [`Topic::set_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topic_class.html#_CPPv4N8eprosima7fastdds3dds5Topic7set_qosERK8TopicQos) it refers to the default TopicQos as returned by [`get_default_topic_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4NK8eprosima7fastdds3dds17DomainParticipant21get_default_topic_qosEv).
- On [`get_default_topic_qos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4NK8eprosima7fastdds3dds17DomainParticipant21get_default_topic_qosEv) it refers to the default constructed [`TopicQos()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/topicqos.html#_CPPv4N8eprosima7fastdds3dds8TopicQos8TopicQosEv).
