# 20.1.1.7.43. TypeConsistencyEnforcementQosPolicy

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="typeconsistencyenforcementqospolicy"></a>
<a id="api-pim-typeconsistencyenforcementqospolicy"></a>

**<a id="_CPPv3N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicyE"></a><a id="_CPPv2N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicyE"></a><a id="eprosima::fastdds::dds::TypeConsistencyEnforcementQosPolicy"></a><a id="classeprosima_1_1fastdds_1_1dds_1_1TypeConsistencyEnforcementQosPolicy"></a>class TypeConsistencyEnforcementQosPolicy : public eprosima::fastdds::dds::Parameter_t, public eprosima::fastdds::dds::[QosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/qospolicy.html#_CPPv4N8eprosima7fastdds3dds9QosPolicyE)**

The [TypeConsistencyEnforcementQosPolicy](#classeprosima_1_1fastdds_1_1dds_1_1TypeConsistencyEnforcementQosPolicy) defines the rules for determining whether the type used to publish a given data stream is consistent with that used to subscribe to it. It applies to DataReaders.

Note

Immutable Qos Policy

Public Functions

**<a id="_CPPv3N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy35TypeConsistencyEnforcementQosPolicyEv"></a><a id="_CPPv2N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy35TypeConsistencyEnforcementQosPolicyEv"></a><a id="eprosima::fastdds::dds::TypeConsistencyEnforcementQosPolicy::TypeConsistencyEnforcementQosPolicy"></a><a id="classeprosima_1_1fastdds_1_1dds_1_1TypeConsistencyEnforcementQosPolicy_1aab999328b5bff06320911688f46d7c96"></a>inline TypeConsistencyEnforcementQosPolicy()**

Constructor.

**<a id="_CPPv3N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicyD0Ev"></a><a id="_CPPv2N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicyD0Ev"></a><a id="eprosima::fastdds::dds::TypeConsistencyEnforcementQosPolicy::~TypeConsistencyEnforcementQosPolicy"></a><a id="classeprosima_1_1fastdds_1_1dds_1_1TypeConsistencyEnforcementQosPolicy_1a8f2bb73e459b41d04921d5557199f55e"></a>virtual ~TypeConsistencyEnforcementQosPolicy() override = default**

Destructor.

**<a id="_CPPv3N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy5clearEv"></a><a id="_CPPv2N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy5clearEv"></a><a id="eprosima::fastdds::dds::TypeConsistencyEnforcementQosPolicy::clear"></a><a id="classeprosima_1_1fastdds_1_1dds_1_1TypeConsistencyEnforcementQosPolicy_1afa4b7c9bc201b3cee03df74e9aea75e7"></a>inline virtual void clear() override**

Clears the [QosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/qospolicy.html#classeprosima_1_1fastdds_1_1dds_1_1QosPolicy) object.

Public Members

**<a id="_CPPv3N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy6m_kindE"></a><a id="_CPPv2N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy6m_kindE"></a><a id="eprosima::fastdds::dds::TypeConsistencyEnforcementQosPolicy::m_kind__TypeConsistencyKind"></a><a id="classeprosima_1_1fastdds_1_1dds_1_1TypeConsistencyEnforcementQosPolicy_1a664fdff5ae5022f4be152f44eeb9483e"></a>[TypeConsistencyKind](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/typeconsistencykind.html#_CPPv4N8eprosima7fastdds3dds19TypeConsistencyKindE) m_kind**

TypeConsistencyKind. By default, ALLOW_TYPE_COERCION.

**<a id="_CPPv3N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy24m_ignore_sequence_boundsE"></a><a id="_CPPv2N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy24m_ignore_sequence_boundsE"></a><a id="eprosima::fastdds::dds::TypeConsistencyEnforcementQosPolicy::m_ignore_sequence_bounds__b"></a><a id="classeprosima_1_1fastdds_1_1dds_1_1TypeConsistencyEnforcementQosPolicy_1a6686a3e30f35df48188f86edbe7413e5"></a>bool m_ignore_sequence_bounds**

This option controls whether sequence bounds are taken into consideration for type assignability. If the option is set to TRUE, sequence bounds (maximum lengths) are not considered as part of the type assignability. This means that a T2 sequence type with maximum length L2 would be assignable to a T1 sequence type with maximum length L1, even if L2 is greater than L1. If the option is set to false, then sequence bounds are taken into consideration for type assignability and in order for T1 to be assignable from T2 it is required that L1>= L2. By default, true.

**<a id="_CPPv3N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy22m_ignore_string_boundsE"></a><a id="_CPPv2N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy22m_ignore_string_boundsE"></a><a id="eprosima::fastdds::dds::TypeConsistencyEnforcementQosPolicy::m_ignore_string_bounds__b"></a><a id="classeprosima_1_1fastdds_1_1dds_1_1TypeConsistencyEnforcementQosPolicy_1a915973cc8f8ae247dfd784247c947ada"></a>bool m_ignore_string_bounds**

This option controls whether string bounds are taken into consideration for type assignability. If the option is set to TRUE, string bounds (maximum lengths) are not considered as part of the type assignability. This means that a T2 string type with maximum length L2 would be assignable to a T1 string type with maximum length L1, even if L2 is greater than L1. If the option is set to false, then string bounds are taken into consideration for type assignability and in order for T1 to be assignable from T2 it is required that L1>= L2. By default, true.

**<a id="_CPPv3N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy21m_ignore_member_namesE"></a><a id="_CPPv2N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy21m_ignore_member_namesE"></a><a id="eprosima::fastdds::dds::TypeConsistencyEnforcementQosPolicy::m_ignore_member_names__b"></a><a id="classeprosima_1_1fastdds_1_1dds_1_1TypeConsistencyEnforcementQosPolicy_1a7183240d68afd7a6ce6fe3b2b4b0ed38"></a>bool m_ignore_member_names**

This option controls whether member names are taken into consideration for type assignability. If the option is set to TRUE, member names are considered as part of assignability in addition to member IDs (so that members with the same ID also have the same name). If the option is set to FALSE, then member names are not ignored. By default, false.

**<a id="_CPPv3N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy23m_prevent_type_wideningE"></a><a id="_CPPv2N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy23m_prevent_type_wideningE"></a><a id="eprosima::fastdds::dds::TypeConsistencyEnforcementQosPolicy::m_prevent_type_widening__b"></a><a id="classeprosima_1_1fastdds_1_1dds_1_1TypeConsistencyEnforcementQosPolicy_1a2d5b354193692a13b78c560925905bed"></a>bool m_prevent_type_widening**

This option controls whether type widening is allowed. If the option is set to FALSE, type widening is permitted. If the option is set to TRUE,it shall cause a wider type to not be assignable to a narrower type. By default, false.

**<a id="_CPPv3N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy23m_force_type_validationE"></a><a id="_CPPv2N8eprosima7fastdds3dds35TypeConsistencyEnforcementQosPolicy23m_force_type_validationE"></a><a id="eprosima::fastdds::dds::TypeConsistencyEnforcementQosPolicy::m_force_type_validation__b"></a><a id="classeprosima_1_1fastdds_1_1dds_1_1TypeConsistencyEnforcementQosPolicy_1a9f70fb1e9180b4ca13de14506574673e"></a>bool m_force_type_validation**

This option requires type information to be available in order to complete matching between a [DataWriter](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/publisher/datawriter.html#classeprosima_1_1fastdds_1_1dds_1_1DataWriter) and [DataReader](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/subscriber/datareader.html#classeprosima_1_1fastdds_1_1dds_1_1DataReader)when set to TRUE, otherwise matching can occur without complete type information when set to FALSE. By default, false.
