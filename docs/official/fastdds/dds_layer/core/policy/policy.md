# 3.1.2. Policy

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/policy.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="policy"></a>
<a id="dds-layer-core-policy"></a>

The Quality of Service (QoS) is used to specify the behavior of the Service, allowing the user to define how each entity will behave. To increase the flexibility of the system, the QoS is decomposed in several QoS Policies that can be configured independently. However, there may be cases where several policies conflict. Those conflicts are notified to the user through the ReturnCodes that the QoS setter functions returns.

Each Qos Policy has a unique ID defined in the [`QosPolicyId_t`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/qospolicyid_t.html#_CPPv4N8eprosima7fastdds3dds13QosPolicyId_tE) enumerator. This ID is used in some [Status](../status/status.md) instances to identify the specific Qos Policy to which the Status refers.

There are QoS Policies that are immutable, which means that only can be specified either at the entity creation or before calling the enable operation.

Each DDS Entity has a specific set of QoS Policies that can be a mix of Standard QoS Policies, XTypes Extensions and eProsima Extensions.

- [3.1.2.1. Standard QoS Policies](standardQosPolicies.md) [3.1.2.1.1. DeadlineQosPolicy](standardQosPolicies.md) [3.1.2.1.2. DestinationOrderQosPolicy](standardQosPolicies.md) [3.1.2.1.3. DurabilityQosPolicy](standardQosPolicies.md) [3.1.2.1.4. DurabilityServiceQosPolicy](standardQosPolicies.md) [3.1.2.1.5. EntityFactoryQosPolicy](standardQosPolicies.md) [3.1.2.1.6. GroupDataQosPolicy](standardQosPolicies.md) [3.1.2.1.7. HistoryQosPolicy](standardQosPolicies.md) [3.1.2.1.8. LatencyBudgetQosPolicy](standardQosPolicies.md) [3.1.2.1.9. LifespanQosPolicy](standardQosPolicies.md) [3.1.2.1.10. LivelinessQosPolicy](standardQosPolicies.md) [3.1.2.1.11. OwnershipQosPolicy](standardQosPolicies.md) [3.1.2.1.12. OwnershipStrengthQosPolicy](standardQosPolicies.md) [3.1.2.1.13. PartitionQosPolicy](standardQosPolicies.md) [3.1.2.1.14. PresentationQosPolicy](standardQosPolicies.md) [3.1.2.1.15. ReaderDataLifecycleQosPolicy](standardQosPolicies.md) [3.1.2.1.16. ReliabilityQosPolicy](standardQosPolicies.md) [3.1.2.1.17. ResourceLimitsQosPolicy](standardQosPolicies.md) [3.1.2.1.18. TimeBasedFilterQosPolicy](standardQosPolicies.md) [3.1.2.1.19. TopicDataQosPolicy](standardQosPolicies.md) [3.1.2.1.20. TransportPriorityQosPolicy](standardQosPolicies.md) [3.1.2.1.21. UserDataQosPolicy](standardQosPolicies.md) [3.1.2.1.22. WriterDataLifecycleQosPolicy](standardQosPolicies.md)

[3.1.2.1.1. DeadlineQosPolicy](standardQosPolicies.md)

[3.1.2.1.2. DestinationOrderQosPolicy](standardQosPolicies.md)

[3.1.2.1.3. DurabilityQosPolicy](standardQosPolicies.md)

[3.1.2.1.4. DurabilityServiceQosPolicy](standardQosPolicies.md)

[3.1.2.1.5. EntityFactoryQosPolicy](standardQosPolicies.md)

[3.1.2.1.6. GroupDataQosPolicy](standardQosPolicies.md)

[3.1.2.1.7. HistoryQosPolicy](standardQosPolicies.md)

[3.1.2.1.8. LatencyBudgetQosPolicy](standardQosPolicies.md)

[3.1.2.1.9. LifespanQosPolicy](standardQosPolicies.md)

[3.1.2.1.10. LivelinessQosPolicy](standardQosPolicies.md)

[3.1.2.1.11. OwnershipQosPolicy](standardQosPolicies.md)

[3.1.2.1.12. OwnershipStrengthQosPolicy](standardQosPolicies.md)

[3.1.2.1.13. PartitionQosPolicy](standardQosPolicies.md)

[3.1.2.1.14. PresentationQosPolicy](standardQosPolicies.md)

[3.1.2.1.15. ReaderDataLifecycleQosPolicy](standardQosPolicies.md)

[3.1.2.1.16. ReliabilityQosPolicy](standardQosPolicies.md)

[3.1.2.1.17. ResourceLimitsQosPolicy](standardQosPolicies.md)

[3.1.2.1.18. TimeBasedFilterQosPolicy](standardQosPolicies.md)

[3.1.2.1.19. TopicDataQosPolicy](standardQosPolicies.md)

[3.1.2.1.20. TransportPriorityQosPolicy](standardQosPolicies.md)

[3.1.2.1.21. UserDataQosPolicy](standardQosPolicies.md)

[3.1.2.1.22. WriterDataLifecycleQosPolicy](standardQosPolicies.md)

- [3.1.2.2. eProsima Extensions](eprosimaExtensions.md) [3.1.2.2.1. DataSharingQosPolicy](eprosimaExtensions.md) [3.1.2.2.2. DisablePositiveACKsQosPolicy](eprosimaExtensions.md) [3.1.2.2.3. RTPSReliableReaderQos](eprosimaExtensions.md) [3.1.2.2.4. RTPSReliableWriterQos](eprosimaExtensions.md) [3.1.2.2.5. FlowControllersQos](eprosimaExtensions.md) [3.1.2.2.6. ParticipantResourceLimitsQos](eprosimaExtensions.md) [3.1.2.2.7. PropertyPolicyQos](eprosimaExtensions.md) [3.1.2.2.8. PublishModeQosPolicy](eprosimaExtensions.md) [3.1.2.2.9. ReaderResourceLimitsQos](eprosimaExtensions.md) [3.1.2.2.10. WriterResourceLimitsQos](eprosimaExtensions.md) [3.1.2.2.11. RTPSEndpointQos](eprosimaExtensions.md) [3.1.2.2.12. ThreadSettings](eprosimaExtensions.md) [3.1.2.2.13. TransportConfigQos](eprosimaExtensions.md) [3.1.2.2.14. WireProtocolConfigQos](eprosimaExtensions.md)

[3.1.2.2.1. DataSharingQosPolicy](eprosimaExtensions.md)

[3.1.2.2.2. DisablePositiveACKsQosPolicy](eprosimaExtensions.md)

[3.1.2.2.3. RTPSReliableReaderQos](eprosimaExtensions.md)

[3.1.2.2.4. RTPSReliableWriterQos](eprosimaExtensions.md)

[3.1.2.2.5. FlowControllersQos](eprosimaExtensions.md)

[3.1.2.2.6. ParticipantResourceLimitsQos](eprosimaExtensions.md)

[3.1.2.2.7. PropertyPolicyQos](eprosimaExtensions.md)

[3.1.2.2.8. PublishModeQosPolicy](eprosimaExtensions.md)

[3.1.2.2.9. ReaderResourceLimitsQos](eprosimaExtensions.md)

[3.1.2.2.10. WriterResourceLimitsQos](eprosimaExtensions.md)

[3.1.2.2.11. RTPSEndpointQos](eprosimaExtensions.md)

[3.1.2.2.12. ThreadSettings](eprosimaExtensions.md)

[3.1.2.2.13. TransportConfigQos](eprosimaExtensions.md)

[3.1.2.2.14. WireProtocolConfigQos](eprosimaExtensions.md)

- [3.1.2.3. XTypes Extensions](xtypesExtensions.md) [3.1.2.3.1. DataRepresentationQosPolicy](xtypesExtensions.md) [3.1.2.3.2. TypeConsistencyEnforcementQosPolicy](xtypesExtensions.md)

[3.1.2.3.1. DataRepresentationQosPolicy](xtypesExtensions.md)

[3.1.2.3.2. TypeConsistencyEnforcementQosPolicy](xtypesExtensions.md)
