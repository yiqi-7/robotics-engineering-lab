# 14. XTypes

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/xtypes/xtypes.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="xtypes"></a>
<a id="dynamic-types"></a>

*eProsima Fast DDS* supports the OMG [Extensible and Dynamic Topic Types for DDS](https://www.omg.org/spec/DDS-XTypes/1.3) specification (also known as XTypes). This specification defines the following concepts:

- DDS supported type system, including the concept of extensible types that might evolve in time.
- Type representation, including [IDL](../fastddsgen/dataTypes/dataTypes.md) and [TypeObject](discovery_matching.md) representations.
- Data representation over the wire.
- Language binding, defining both a plain and a dynamic language binding. [eProsima Fast DDS-Gen](../fastddsgen/introduction/introduction.md) generates the plain language binding given an IDL type representation. [Dynamic Language Binding](language_binding.md) section explains the required API to define and set/read the data types.
- DDS builtin mechanism to automatically discover remote data types. More information in [Remote Data Types Discovery](discovery_matching.md) section.

- [14.1. Remote Data Types Discovery](discovery_matching.md) [14.1.1. Prerequisites](discovery_matching.md) [14.1.2. Configuration](discovery_matching.md) [14.1.3. Remote types discovery example](discovery_matching.md)

[14.1.1. Prerequisites](discovery_matching.md)

[14.1.2. Configuration](discovery_matching.md)

[14.1.3. Remote types discovery example](discovery_matching.md)

- [14.2. Dynamic Language Binding](language_binding.md) [14.2.1. Dynamic Language Binding Interfaces](language_binding.md) [14.2.1.1. TypeDescriptor](language_binding.md) [14.2.1.2. AnnotationDescriptor](language_binding.md) [14.2.1.3. MemberDescriptor](language_binding.md) [14.2.1.4. VerbatimTextDescriptor](language_binding.md) [14.2.1.5. DynamicTypeBuilderFactory](language_binding.md) [14.2.1.6. DynamicType](language_binding.md) [14.2.1.7. DynamicTypeMember](language_binding.md) [14.2.1.8. DynamicTypeBuilder](language_binding.md) [14.2.1.9. DynamicDataFactory](language_binding.md) [14.2.1.10. DynamicData](language_binding.md) [14.2.2. Supported Types](language_binding.md) [14.2.2.1. Primitive Types](language_binding.md) [14.2.2.2. String Types](language_binding.md) [14.2.2.3. Enumeration Types](language_binding.md) [14.2.2.4. Bitmask Types](language_binding.md) [14.2.2.5. Alias Types](language_binding.md) [14.2.2.6. Sequence types](language_binding.md) [14.2.2.7. Array types](language_binding.md) [14.2.2.8. Map Types](language_binding.md) [14.2.2.9. Structure Types](language_binding.md) [14.2.2.10. Union Types](language_binding.md) [14.2.2.11. Bitset Types](language_binding.md) [14.2.2.12. Annotations](language_binding.md) [14.2.2.13. Managing Complex Types Data](language_binding.md)

[14.2.1. Dynamic Language Binding Interfaces](language_binding.md) [14.2.1.1. TypeDescriptor](language_binding.md) [14.2.1.2. AnnotationDescriptor](language_binding.md) [14.2.1.3. MemberDescriptor](language_binding.md) [14.2.1.4. VerbatimTextDescriptor](language_binding.md) [14.2.1.5. DynamicTypeBuilderFactory](language_binding.md) [14.2.1.6. DynamicType](language_binding.md) [14.2.1.7. DynamicTypeMember](language_binding.md) [14.2.1.8. DynamicTypeBuilder](language_binding.md) [14.2.1.9. DynamicDataFactory](language_binding.md) [14.2.1.10. DynamicData](language_binding.md)

[14.2.2. Supported Types](language_binding.md) [14.2.2.1. Primitive Types](language_binding.md) [14.2.2.2. String Types](language_binding.md) [14.2.2.3. Enumeration Types](language_binding.md) [14.2.2.4. Bitmask Types](language_binding.md) [14.2.2.5. Alias Types](language_binding.md) [14.2.2.6. Sequence types](language_binding.md) [14.2.2.7. Array types](language_binding.md) [14.2.2.8. Map Types](language_binding.md) [14.2.2.9. Structure Types](language_binding.md) [14.2.2.10. Union Types](language_binding.md) [14.2.2.11. Bitset Types](language_binding.md) [14.2.2.12. Annotations](language_binding.md) [14.2.2.13. Managing Complex Types Data](language_binding.md)

- [14.3. Serialization Utilities](type_serializing.md) [14.3.1. Dynamic Type to IDL](type_serializing.md) [14.3.1.1. Example: Convert a discovered type to IDL format](type_serializing.md) [14.3.2. DynamicData to JSON](type_serializing.md) [14.3.2.1. Supported Types](type_serializing.md) [14.3.2.2. Example: Convert received data into JSON format](type_serializing.md) [14.3.3. JSON to DynamicData](type_serializing.md) [14.3.3.1. Example: Convert JSON data into DynamicData](type_serializing.md)

[14.3.1. Dynamic Type to IDL](type_serializing.md) [14.3.1.1. Example: Convert a discovered type to IDL format](type_serializing.md)

[14.3.2. DynamicData to JSON](type_serializing.md) [14.3.2.1. Supported Types](type_serializing.md) [14.3.2.2. Example: Convert received data into JSON format](type_serializing.md)

[14.3.3. JSON to DynamicData](type_serializing.md) [14.3.3.1. Example: Convert JSON data into DynamicData](type_serializing.md)

- [14.4. Dynamic Types IDL Parsing](idl_parsing.md) [14.4.1. Supported Types](idl_parsing.md) [14.4.2. Create a Dynamic Type from a IDL file](idl_parsing.md) [14.4.2.1. Example](idl_parsing.md) [14.4.3. Iterate over the parsed IDL types](idl_parsing.md) [14.4.3.1. Example](idl_parsing.md)

[14.4.1. Supported Types](idl_parsing.md)

[14.4.2. Create a Dynamic Type from a IDL file](idl_parsing.md) [14.4.2.1. Example](idl_parsing.md)

[14.4.3. Iterate over the parsed IDL types](idl_parsing.md) [14.4.3.1. Example](idl_parsing.md)

Note

Type compatibility rules among evolved types are still unsupported in Fast DDS.
