# 14.1. Remote Data Types Discovery

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/xtypes/discovery_matching.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：指向本次已镜像页面的链接已改为本地文件，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

[DDS-XTypes specification](https://www.omg.org/spec/DDS-XTypes/1.3) defines an internal mechanism to discover the remote data types at runtime and match depending on the extensible types compatibility rules configured using the [TypeConsistencyEnforcementQosPolicy](https://fast-dds.docs.eprosima.com/en/latest/fastdds/dds_layer/core/policy/xtypesExtensions.html#typeconsistencyenforcementqospolicy).

Note

*eProsima Fast DDS* does not support XTypes compatibility check yet.

The remote data type discovery mechanism is based on the exchange of the data type information optimized in order to reduce the required bandwidth. On the one hand, `TypeInformation` structure defined in the IDL below (extracted from Annex B of the [DDS-XTypes specification](https://www.omg.org/spec/DDS-XTypes/1.3)), is used to communicate the Topic Data Type and its dependencies.

```
@extensibility(APPENDABLE) @nested
struct TypeIdentfierWithSize
{
    TypeIdentifier      type_id;
    unsigned long       typeobject_serialized_size;
};

@extensibility(APPENDABLE) @nested
struct TypeIdentifierWithDependencies
{
    TypeIdentfierWithSize           typeid_with_size;
    long                            dependent_type_id_count;
    sequence<TypeIdentfierWithSize> dependent_typeids;
};

@extensibility(MUTABLE) @nested
struct TypeInformation
{
    @id(0x1001) TypeIdentifierWithDependencies minimal;
    @id(0x1002) TypeIdentifierWithDependencies complete;
};
```

`TypeInformation` includes the `TypeIdentifier`, the data type information hashed which identifies almost univocally the data type. The data type information is contained in the `TypeObject` union:

```
@extensibility(APPENDABLE) @nested
union TypeObject switch(octet)
{
    case EK_COMPLETE:
        CompleteTypeObject  complete;
    case EK_MINIMAL:
        MinimalTypeObject   minimal;
};
```

The `CompleteTypeObject` includes the data type full description. On the other hand, `MinimalTypeObject` only includes the minimum required information in order to check type compatibility.

Important

Current TypeObject representation implementation does not support forward declarations or recursive data types defined using the `@external` annotation. Please, remember to disable TypeObject generation code using `-no-typeobjectsupport` option when generating the code using Fast DDS-Gen.

## 14.1.1. Prerequisites

The remote data type discovery feature only works if some requisites are met:

1. The local data types must be registered into the [`ITypeObjectRegistry`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/xtypes/typeobjectregistry.html#_CPPv4N8eprosima7fastdds3dds6xtypes19ITypeObjectRegistryE). The types are automatically registered when calling [`register_type()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipant13register_typeE11TypeSupportRKNSt6stringE) / [`register_type()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/typesupport.html#_CPPv4NK8eprosima7fastdds3dds11TypeSupport13register_typeEP17DomainParticipant) if the code required for registration has been generated using [eProsima Fast DDS-Gen](https://fast-dds.docs.eprosima.com/en/latest/fastddsgen/introduction/introduction.html#fastddsgen-intro). Fast DDS-Gen generates the required files (*<IDLFileName>TypeObjectSupport.cxx/.hpp*) by default. Note `-no-typeobjectsupport` option disables the generation of these files and effectively disables the discovery of remote types.
2. `TypeInformation` should be received with the DomainParticipant’s endpoint discovery information. A DomainParticipant that does not inform about its `TypeInformation` would not trigger the remote data type discovery mechanism.

If the prerequisites are not met, endpoint matching relies on type name and topic name in order to match the discovered endpoints.

## 14.1.2. Configuration

The level of propagation of local data types can be configured as specified in [Type Propagation](https://fast-dds.docs.eprosima.com/en/latest/fastdds/property_policies/non_consolidated_qos.html#property-type-propagation).

## 14.1.3. Remote types discovery example

Please, refer to [Remote type discovery and endpoint matching](https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/remote_type_discovery_matching/remote_type_discovery_matching.html#use-case-remote-type-discovery-and-matching) for more information about how to leverage this feature.
