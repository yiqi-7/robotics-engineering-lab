# 3.1. Core

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/core.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="core"></a>
<a id="dds-layer-core"></a>

This module defines the infrastructure classes and types that will be used by the other ones. It contains the definition of Entity class, QoS policies, and Statuses.

- **Entity:** An *Entity* is a DDS communication object that has a *Status* and can be configured with *Policies*.
- **Policy:** Each of the configuration objects that govern the behavior of an *Entity*.
- **Status:** Each of the objects associated with an *Entity*, whose values represent the *communication status* of that *Entity*.

- [3.1.1. Entity](entity/entity.md) [3.1.1.1. Types of Entities](entity/entity.md) [3.1.1.2. Common Entity Characteristics](entity/entity.md) [3.1.1.2.1. Entity Identifier](entity/entity.md) [3.1.1.2.2. QoS policy](entity/entity.md) [3.1.1.2.3. Listener](entity/entity.md) [3.1.1.2.4. Status](entity/entity.md) [3.1.1.2.5. StatusCondition](entity/entity.md) [3.1.1.2.6. Enabling Entities](entity/entity.md)

[3.1.1.1. Types of Entities](entity/entity.md)

[3.1.1.2. Common Entity Characteristics](entity/entity.md) [3.1.1.2.1. Entity Identifier](entity/entity.md) [3.1.1.2.2. QoS policy](entity/entity.md) [3.1.1.2.3. Listener](entity/entity.md) [3.1.1.2.4. Status](entity/entity.md) [3.1.1.2.5. StatusCondition](entity/entity.md) [3.1.1.2.6. Enabling Entities](entity/entity.md)

- [3.1.2. Policy](policy/policy.md) [3.1.2.1. Standard QoS Policies](policy/standardQosPolicies.md) [3.1.2.1.1. DeadlineQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.2. DestinationOrderQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.3. DurabilityQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.4. DurabilityServiceQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.5. EntityFactoryQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.6. GroupDataQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.7. HistoryQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.8. LatencyBudgetQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.9. LifespanQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.10. LivelinessQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.11. OwnershipQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.12. OwnershipStrengthQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.13. PartitionQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.14. PresentationQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.15. ReaderDataLifecycleQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.16. ReliabilityQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.17. ResourceLimitsQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.18. TimeBasedFilterQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.19. TopicDataQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.20. TransportPriorityQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.21. UserDataQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.22. WriterDataLifecycleQosPolicy](policy/standardQosPolicies.md) [3.1.2.2. eProsima Extensions](policy/eprosimaExtensions.md) [3.1.2.2.1. DataSharingQosPolicy](policy/eprosimaExtensions.md) [3.1.2.2.2. DisablePositiveACKsQosPolicy](policy/eprosimaExtensions.md) [3.1.2.2.3. RTPSReliableReaderQos](policy/eprosimaExtensions.md) [3.1.2.2.4. RTPSReliableWriterQos](policy/eprosimaExtensions.md) [3.1.2.2.5. FlowControllersQos](policy/eprosimaExtensions.md) [3.1.2.2.6. ParticipantResourceLimitsQos](policy/eprosimaExtensions.md) [3.1.2.2.7. PropertyPolicyQos](policy/eprosimaExtensions.md) [3.1.2.2.8. PublishModeQosPolicy](policy/eprosimaExtensions.md) [3.1.2.2.9. ReaderResourceLimitsQos](policy/eprosimaExtensions.md) [3.1.2.2.10. WriterResourceLimitsQos](policy/eprosimaExtensions.md) [3.1.2.2.11. RTPSEndpointQos](policy/eprosimaExtensions.md) [3.1.2.2.12. ThreadSettings](policy/eprosimaExtensions.md) [3.1.2.2.13. TransportConfigQos](policy/eprosimaExtensions.md) [3.1.2.2.14. WireProtocolConfigQos](policy/eprosimaExtensions.md) [3.1.2.3. XTypes Extensions](policy/xtypesExtensions.md) [3.1.2.3.1. DataRepresentationQosPolicy](policy/xtypesExtensions.md) [3.1.2.3.2. TypeConsistencyEnforcementQosPolicy](policy/xtypesExtensions.md)

[3.1.2.1. Standard QoS Policies](policy/standardQosPolicies.md) [3.1.2.1.1. DeadlineQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.2. DestinationOrderQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.3. DurabilityQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.4. DurabilityServiceQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.5. EntityFactoryQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.6. GroupDataQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.7. HistoryQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.8. LatencyBudgetQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.9. LifespanQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.10. LivelinessQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.11. OwnershipQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.12. OwnershipStrengthQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.13. PartitionQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.14. PresentationQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.15. ReaderDataLifecycleQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.16. ReliabilityQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.17. ResourceLimitsQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.18. TimeBasedFilterQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.19. TopicDataQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.20. TransportPriorityQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.21. UserDataQosPolicy](policy/standardQosPolicies.md) [3.1.2.1.22. WriterDataLifecycleQosPolicy](policy/standardQosPolicies.md)

[3.1.2.2. eProsima Extensions](policy/eprosimaExtensions.md) [3.1.2.2.1. DataSharingQosPolicy](policy/eprosimaExtensions.md) [3.1.2.2.2. DisablePositiveACKsQosPolicy](policy/eprosimaExtensions.md) [3.1.2.2.3. RTPSReliableReaderQos](policy/eprosimaExtensions.md) [3.1.2.2.4. RTPSReliableWriterQos](policy/eprosimaExtensions.md) [3.1.2.2.5. FlowControllersQos](policy/eprosimaExtensions.md) [3.1.2.2.6. ParticipantResourceLimitsQos](policy/eprosimaExtensions.md) [3.1.2.2.7. PropertyPolicyQos](policy/eprosimaExtensions.md) [3.1.2.2.8. PublishModeQosPolicy](policy/eprosimaExtensions.md) [3.1.2.2.9. ReaderResourceLimitsQos](policy/eprosimaExtensions.md) [3.1.2.2.10. WriterResourceLimitsQos](policy/eprosimaExtensions.md) [3.1.2.2.11. RTPSEndpointQos](policy/eprosimaExtensions.md) [3.1.2.2.12. ThreadSettings](policy/eprosimaExtensions.md) [3.1.2.2.13. TransportConfigQos](policy/eprosimaExtensions.md) [3.1.2.2.14. WireProtocolConfigQos](policy/eprosimaExtensions.md)

[3.1.2.3. XTypes Extensions](policy/xtypesExtensions.md) [3.1.2.3.1. DataRepresentationQosPolicy](policy/xtypesExtensions.md) [3.1.2.3.2. TypeConsistencyEnforcementQosPolicy](policy/xtypesExtensions.md)

- [3.1.3. Status](status/status.md) [3.1.3.1. InconsistentTopicStatus](status/status.md) [3.1.3.2. DataOnReaders](status/status.md) [3.1.3.3. DataAvailable](status/status.md) [3.1.3.4. LivelinessChangedStatus](status/status.md) [3.1.3.5. RequestedDeadlineMissedStatus](status/status.md) [3.1.3.6. RequestedIncompatibleQosStatus](status/status.md) [3.1.3.6.1. QosPolicyCountSeq](status/status.md) [3.1.3.6.2. QosPolicyCount](status/status.md) [3.1.3.7. SampleLostStatus](status/status.md) [3.1.3.8. SampleRejectedStatus](status/status.md) [3.1.3.8.1. SampleRejectedStatusKind](status/status.md) [3.1.3.9. SubscriptionMatchedStatus](status/status.md) [3.1.3.10. LivelinessLostStatus](status/status.md) [3.1.3.11. OfferedDeadlineMissedStatus](status/status.md) [3.1.3.12. OfferedIncompatibleQosStatus](status/status.md) [3.1.3.13. PublicationMatchedStatus](status/status.md)

[3.1.3.1. InconsistentTopicStatus](status/status.md)

[3.1.3.2. DataOnReaders](status/status.md)

[3.1.3.3. DataAvailable](status/status.md)

[3.1.3.4. LivelinessChangedStatus](status/status.md)

[3.1.3.5. RequestedDeadlineMissedStatus](status/status.md)

[3.1.3.6. RequestedIncompatibleQosStatus](status/status.md) [3.1.3.6.1. QosPolicyCountSeq](status/status.md) [3.1.3.6.2. QosPolicyCount](status/status.md)

[3.1.3.7. SampleLostStatus](status/status.md)

[3.1.3.8. SampleRejectedStatus](status/status.md) [3.1.3.8.1. SampleRejectedStatusKind](status/status.md)

[3.1.3.9. SubscriptionMatchedStatus](status/status.md)

[3.1.3.10. LivelinessLostStatus](status/status.md)

[3.1.3.11. OfferedDeadlineMissedStatus](status/status.md)

[3.1.3.12. OfferedIncompatibleQosStatus](status/status.md)

[3.1.3.13. PublicationMatchedStatus](status/status.md)

- [3.1.4. Conditions and Wait-sets](waitsets/waitsets.md) [3.1.4.1. GuardCondition](waitsets/waitsets.md) [3.1.4.2. StatusCondition](waitsets/waitsets.md) [3.1.4.3. ReadCondition](waitsets/waitsets.md)

[3.1.4.1. GuardCondition](waitsets/waitsets.md)

[3.1.4.2. StatusCondition](waitsets/waitsets.md)

[3.1.4.3. ReadCondition](waitsets/waitsets.md)
