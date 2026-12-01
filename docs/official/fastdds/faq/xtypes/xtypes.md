# 19.12. XTypes Frequently Asked Questions

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/faq/xtypes/xtypes.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="xtypes-frequently-asked-questions"></a>
<a id="freq-xtypes-questions"></a>

What are XTypes? Extensible and Dynamic Topic Types for DDS specification. This specification defines the following concepts: DDS supported type system; type representation, including IDL and [TypeObject representation](../../xtypes/discovery_matching.md) representations; data representation over the wire; language binding; DDS builtin mechanism to automatically discover remote data types. For more information, refer to [XTypes](../../xtypes/xtypes.md)

How does the remote data type discovery mechanism work? The remote data type discovery mechanism is based on the exchange of the data type information optimized in order to reduce the required bandwidth. For more information, refer to [Remote Data Types Discovery](../../xtypes/discovery_matching.md).

What prerequisites are required for the remote data type discovery feature to work? The local data types must be registered into the [`ITypeObjectRegistry`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/xtypes/typeobjectregistry.html#_CPPv4N8eprosima7fastdds3dds6xtypes19ITypeObjectRegistryE). [TypeInformation](../../xtypes/discovery_matching.md) should be received with the DomainParticipant’s endpoint discovery information. A [DomainParticipant](../../dds_layer/domain/domainParticipant/domainParticipant.md) that does not inform about its [TypeInformation](../../xtypes/discovery_matching.md) would not trigger the remote data type discovery mechanism. For more information, refer to [Remote Data Types Discovery](../../xtypes/discovery_matching.md).

What is the purpose of the Dynamic Language Binding API? The Dynamic Language Binding API allows to define data types at runtime instead of having the types predefined as it is required by the Plain Language Binding. For further information, refer to [Dynamic Language Binding](../../xtypes/language_binding.md).

How can complex data types be managed? Dynamic Language Binding provides two possible approaches for managing complex data types: [`DynamicData::get_complex_value`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/xtypes/dynamicdata.html#_CPPv4N8eprosima7fastdds3dds11DynamicData17get_complex_valueERN6traitsI11DynamicDataE8ref_typeE8MemberId) and [`DynamicData::set_complex_value`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/xtypes/dynamicdata.html#_CPPv4N8eprosima7fastdds3dds11DynamicData17set_complex_valueE8MemberIdN6traitsI11DynamicDataE8ref_typeE); [`DynamicData::loan_value`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/xtypes/dynamicdata.html#_CPPv4N8eprosima7fastdds3dds11DynamicData10loan_valueE8MemberId), which allows to loan a reference to a [`DynamicData`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/xtypes/dynamicdata.html#_CPPv4N8eprosima7fastdds3dds11DynamicDataE) to work with preventing the data copy. For further information, refer to [Dynamic Language Binding](../../xtypes/language_binding.md).

What is serialization? Serialization is a crucial process in data distribution services, as it converts complex data structures into a format that can be easily transmitted and reconstructed across different platforms and programming environments. For further information, refer to [Serialization Utilities](../../xtypes/type_serializing.md).

What are the formats supported for the serialization? A Dynamic Type can be serialized to its IDL representation and to JSON (primitives, strings, enumerations, bitmasks, sequences, arrays, maps, structures, unions, bitsets). For further information, refer to [Serialization Utilities](../../xtypes/type_serializing.md).
