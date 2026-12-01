# 3.1.2.3. XTypes Extensions

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/xtypesExtensions.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="xtypes-extensions"></a>
<a id="id1"></a>

This section explain those QoS Policy extensions defined in the [XTypes Specification](https://www.omg.org/spec/DDS-XTypes/):

<a id="datarepresentationqospolicy"></a>
<a id="id2"></a>

## 3.1.2.3.1. DataRepresentationQosPolicy

This XTypes QoS Policy states which data representations will be used by the [DataWriters](../../publisher/dataWriter/dataWriter.md) and [DataReaders](../../subscriber/dataReader/dataReader.md).

The DataWriters offer a single data representation that will be used to communicate with the matched DataReaders. The DataReaders can request one or more data representations and in order to have communication with the DataWriter, the offered data representation needs to be contained within the DataReader request. See [`DataRepresentationQosPolicy`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/datarepresentationqospolicy.html#_CPPv4N8eprosima7fastdds3dds27DataRepresentationQosPolicyE).

List of QoS Policy data members:

| Data Member Name | Type | Default Value | DataReader default value | DataWriter default value | Topic default value |
|---|---|---|---|---|---|
| [`m_value`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/datarepresentationqospolicy.html#_CPPv4N8eprosima7fastdds3dds27DataRepresentationQosPolicy7m_valueE) | std::vector<[DataRepresentationId](#datarepresentationid)> | Empty vector | \[[`XCDR_DATA_REPRESENTATION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/datarepresentationid.html#_CPPv4N8eprosima7fastdds3dds20DataRepresentationId24XCDR_DATA_REPRESENTATIONE), [`XCDR2_DATA_REPRESENTATION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/datarepresentationid.html#_CPPv4N8eprosima7fastdds3dds20DataRepresentationId25XCDR2_DATA_REPRESENTATIONE)\] | \[[`XCDR2_DATA_REPRESENTATION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/datarepresentationid.html#_CPPv4N8eprosima7fastdds3dds20DataRepresentationId25XCDR2_DATA_REPRESENTATIONE)\] | \[[`XCDR_DATA_REPRESENTATION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/datarepresentationid.html#_CPPv4N8eprosima7fastdds3dds20DataRepresentationId24XCDR_DATA_REPRESENTATIONE)\] |

Note

This QoS Policy applies to [Topic](../../topic/topic.md), [DataReader](../../subscriber/dataReader/dataReader.md) and [DataWriter](../../publisher/dataWriter/dataWriter.md) entities. It cannot be changed on enabled entities.

<a id="datarepresentationid"></a>
<a id="id3"></a>

### DataRepresentationId

There are three possible values (see [`DataRepresentationId`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/datarepresentationid.html#_CPPv4N8eprosima7fastdds3dds20DataRepresentationIdE)):

- [`XCDR_DATA_REPRESENTATION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/datarepresentationid.html#_CPPv4N8eprosima7fastdds3dds20DataRepresentationId24XCDR_DATA_REPRESENTATIONE): This option corresponds to the first version of the Extended CDR Representation encoding.
- [`XML_DATA_REPRESENTATION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/datarepresentationid.html#_CPPv4N8eprosima7fastdds3dds20DataRepresentationId23XML_DATA_REPRESENTATIONE): This option corresponds to the XML Data Representation.
- [`XCDR2_DATA_REPRESENTATION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/datarepresentationid.html#_CPPv4N8eprosima7fastdds3dds20DataRepresentationId25XCDR2_DATA_REPRESENTATIONE): This option corresponds to the second version of the Extended CDR Representation encoding.

<a id="example"></a>

### Example

<a id="c"></a>

#### C++

```
// This example uses a DataWriter, but it can also be applied to Topic entities.
// DataRepresentationQosPolicy of DataReaders is contained in the TypeConsistencyQos
// (for further details see TypeConsistencyQos section).
DataWriterQos writer_qos;
// Add XCDR v1 data representation to the list of valid representations
writer_qos.representation().m_value.push_back(DataRepresentationId_t::XCDR_DATA_REPRESENTATION);
// Add XML data representation to the list of valid representations
writer_qos.representation().m_value.push_back(DataRepresentationId_t::XML_DATA_REPRESENTATION);
// Use modified QoS in the creation of the corresponding entity
writer_ = publisher_->create_datawriter(topic_, writer_qos);
```

<a id="xml"></a>

#### XML

This QoS Policy cannot be configured using XML for the moment.

<a id="typeconsistencyenforcementqospolicy"></a>
<a id="id4"></a>

## 3.1.2.3.2. TypeConsistencyEnforcementQosPolicy

Warning

This QoS Policy will be implemented in future releases.

This XTypes QoS Policy extension defines the rules for determining whether the data type used in the [DataWriter](../../publisher/dataWriter/dataWriter.md) is consistent with the one used in the [DataReader](../../subscriber/dataReader/dataReader.md). See [`TypeConsistencyEnforcementQosPolicy`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md).

List of QoS Policy data members:

| Data Member Name | Type | Default Value |
|---|---|---|
| [`m_kind`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md) | [TypeConsistencyKind](#typeconsistencykind) | [`ALLOW_TYPE_COERCION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/typeconsistencykind.html#_CPPv4N8eprosima7fastdds3dds19TypeConsistencyKind19ALLOW_TYPE_COERCIONE) |
| [`m_ignore_sequence_bounds`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md) | `bool` | `true` |
| [`m_ignore_string_bounds`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md) | `bool` | `true` |
| [`m_ignore_member_names`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md) | `bool` | `true` |
| [`m_prevent_type_widening`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md) | `bool` | `true` |
| [`m_force_type_validation`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md) | `bool` | `true` |

- [`m_kind`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md): It determines whether the type in the DataWriter type must be equal to the type in the DataReader or not. See [TypeConsistencyKind](#typeconsistencykind) for further details.
- [`m_ignore_sequence_bounds`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md): This data member controls whether the sequence bounds are taken into account for type assignability or not. If its value is true, the sequences maximum lengths are not considered, which means that a sequence T2 with length L2 would be assignable to a sequence T1 with length L1, even if L2 is greater than L1. But if it is false, L1 must be higher or equal to L2 to consider the sequences as assignable.
- [`m_ignore_string_bounds`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md): It controls whether the string bounds are considered for type assignation or not. If its value is true, the strings maximum lengths are not considered, which means that a string S2 with length L2 would be assignable to a string S1 with length L1, even if L2 is greater than L1. But if it is false, L1 must be higher or equal to L2 to consider the strings as assignable.
- [`m_ignore_member_names`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md): This boolean controls whether the member names are taken into consideration for type assignability or not. If it is true, apart from the member ID, the member names are considered as part of assignability, which means that the members with the same ID must also have the same name. But if the value is false, the member names are ignored.
- [`m_prevent_type_widening`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md): This data member controls whether the type widening is allowed or not. If it is false, the type widening is permitted, but if true, a wider type cannot be assignable to a narrower type.
- [`m_force_type_validation`](../../../api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.md): It controls if the service needs the type information to complete the matching between a DataWriter and a DataReader. If it is enabled, it must have the Complete Type Information, otherwise it is not necessary.

Note

This QoS Policy applies to [DataReader](../../subscriber/dataReader/dataReader.md) entities. It cannot be changed on enabled entities.

<a id="typeconsistencykind"></a>
<a id="id5"></a>

### TypeConsistencyKind

There are two possible values:

- [`DISALLOW_TYPE_COERCION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/typeconsistencykind.html#_CPPv4N8eprosima7fastdds3dds19TypeConsistencyKind22DISALLOW_TYPE_COERCIONE): The DataWriter and the DataReader must support the same data type in order to communicate.
- [`ALLOW_TYPE_COERCION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/typeconsistencykind.html#_CPPv4N8eprosima7fastdds3dds19TypeConsistencyKind19ALLOW_TYPE_COERCIONE): The DataWriter and the DataReader do not need to support the same data type in order to communicate as long as the DataReader’s type is assignable from the DataWriter’s type.
