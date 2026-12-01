# 17.1.1. RPC Service

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/rpc_dds/request_reply/rpc_service.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="rpc-service"></a>
<a id="id1"></a>

A Service is the RPC entity used to register all RPC entities involved in an RPC communication, both on the client side ([Requesters](rpc_requester.md)) and on the server side ([Repliers](rpc_replier.md)). Two or more participants can communicate with each other via RPC if they register the same service and create Requesters and Repliers in it.

A service is represented by its name and a Service type, so that two [`Service`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4N8eprosima7fastdds3dds3rpc7ServiceE) instances represent the same RPC service if they have the same name and type. The name of the Service and the name of its type can be obtained through the methods [`get_service_name()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4NK8eprosima7fastdds3dds3rpc7Service16get_service_nameEv) and [`get_service_type_name()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4NK8eprosima7fastdds3dds3rpc7Service21get_service_type_nameEv) respectively.

Similarly to the rest of the RPC entities, [`Service`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4N8eprosima7fastdds3dds3rpc7ServiceE) instances can be enabled or disabled, according to whether they contain DDS entities or not:

- Each active Service contains at least two DDS entities: a Request [Topic](../../dds_layer/topic/topic.md), which is used to publish and receive Request samples, and a Reply [Topic](../../dds_layer/topic/topic.md), which is used to publish and receive Reply samples. If it also contains enabled Requesters and Repliers, it also includes their respective internal [DataWriters](../../dds_layer/publisher/dataWriter/dataWriter.md) and [DataReaders](../../dds_layer/subscriber/dataReader/dataReader.md). Therefore, an enabled [`Service`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4N8eprosima7fastdds3dds3rpc7ServiceE) instance can also be understood as the subset of DDS entities associated with a [DomainParticipant](../../dds_layer/domain/domainParticipant/domainParticipant.md) that participate in the same communication through RPC.
- Each disabled Replier does not contain any DDS entity and is ignored by the middleware. Therefore, it cannot take requests nor send replies.

<a id="service-types"></a>

## 17.1.1.1. Service types

Due to the fact that a Service represents a Request/Reply communication, a Service type is represented by a pair of topic types: the Request topic type and the Reply topic type. A new Service type can be defined creating an instance of [`ServiceTypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/servicetypesupport.html#_CPPv4N8eprosima7fastdds3dds3rpc18ServiceTypeSupportE) class, which is constructed using [`TypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/typesupport.html#_CPPv4N8eprosima7fastdds3dds11TypeSupportE) instances of both Request and Reply types.

[`DomainParticipant`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipantE) class have [`register_service_type()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipant21register_service_typeEN3rpc18ServiceTypeSupportERKNSt6stringE) and [`unregister_service_type()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipant23unregister_service_typeERKNSt6stringE) methods to register and unregister a [`ServiceTypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/servicetypesupport.html#_CPPv4N8eprosima7fastdds3dds3rpc18ServiceTypeSupportE) instance, respectively.

Note

Request and Reply types associated with a service type named `<service_type_name>` are registered in the participant with the names `<service_type_name>_Request`` and `<service_type_name>_Reply`, respectively.

A registered [`ServiceTypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/servicetypesupport.html#_CPPv4N8eprosima7fastdds3dds3rpc18ServiceTypeSupportE) can be found by name using [`find_service_type()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4NK8eprosima7fastdds3dds17DomainParticipant17find_service_typeERKNSt6stringE) method; if a Service type with the provided name is not found, an empty [`ServiceTypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/servicetypesupport.html#_CPPv4N8eprosima7fastdds3dds3rpc18ServiceTypeSupportE) is returned.

Note

Trying to register a different [`ServiceTypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/servicetypesupport.html#_CPPv4N8eprosima7fastdds3dds3rpc18ServiceTypeSupportE) instance with a `service_type_name` already registered will return a `ReturnCode_t` error.

Registering and unregistering a [`ServiceTypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/servicetypesupport.html#_CPPv4N8eprosima7fastdds3dds3rpc18ServiceTypeSupportE) instance involves registering and unregistering the Request and Reply types in the participant, respectively. If a [`ServiceTypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/servicetypesupport.html#_CPPv4N8eprosima7fastdds3dds3rpc18ServiceTypeSupportE) contains a Request or Reply type with the same name as a previously registered type but with a different [`TypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/typesupport.html#_CPPv4N8eprosima7fastdds3dds11TypeSupportE), the [`register_service_type()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipant21register_service_typeEN3rpc18ServiceTypeSupportERKNSt6stringE) method will fail. Similarly, attempting to unregister a [`ServiceTypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/servicetypesupport.html#_CPPv4N8eprosima7fastdds3dds3rpc18ServiceTypeSupportE) instance with a Request or Reply type that is used by a DDS endpoint on a topic not created by the Service will fail. To avoid these issues, it is recommended to make sure that the Request and Reply types are reserved for RPC communication though a unique service and not used by external DDS entities which are not part of the Service.

<a id="creating-and-deleting-a-service"></a>

## 17.1.1.2. Creating and deleting a Service

A DomainParticipant can create and register a [`Service`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4N8eprosima7fastdds3dds3rpc7ServiceE) instance using [`DomainParticipant::create_service()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipant14create_serviceERKNSt6stringERKNSt6stringER12ReturnCode_t) method. Respectively, a [`Service`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4N8eprosima7fastdds3dds3rpc7ServiceE) can be unregistered and deleted using [`DomainParticipant::delete_service()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipant14delete_serviceEPKN3rpc7ServiceE) method. Each registered Service can be found by name using [`DomainParticipant::find_service()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4NK8eprosima7fastdds3dds17DomainParticipant12find_serviceERKNSt6stringE) method.

Note

Before creating a new Service, user must register the [`ServiceTypeSupport`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/servicetypesupport.html#_CPPv4N8eprosima7fastdds3dds3rpc18ServiceTypeSupportE) instance associated with the Service type. If there is no Service type registered with the `service_type_name` provided, Service is not created and [`DomainParticipant::create_service()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipant14create_serviceERKNSt6stringERKNSt6stringER12ReturnCode_t) method will return a null pointer.

When a new Service is created, it is enabled by default. It means that DomainParticipant creates the topics used for publishing and receiving Request and Reply samples.

Note

If the DomainParticipant is unable to enable the Service when it is created, it is considered an error. The instance is destroyed, and [`DomainParticipant::create_service()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/domain/domainparticipant.html#_CPPv4N8eprosima7fastdds3dds17DomainParticipant14create_serviceERKNSt6stringERKNSt6stringER12ReturnCode_t) returns `nullptr`.

Only the DomainParticipant that created the [`Service`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4N8eprosima7fastdds3dds3rpc7ServiceE) instance can delete it. Attempting to delete a [`Service`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4N8eprosima7fastdds3dds3rpc7ServiceE) instance from a different DomainParticipant will result in a `ReturnCode_t` error.

<a id="enabling-and-disabling-a-service"></a>

## 17.1.1.3. Enabling and disabling a Service

[`Service`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4N8eprosima7fastdds3dds3rpc7ServiceE) instances can be enabled or disabled using [`enable()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/rpcentity.html#_CPPv4N8eprosima7fastdds3dds3rpc9RPCEntity6enableEv) and [`close()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/rpcentity.html#_CPPv4N8eprosima7fastdds3dds3rpc9RPCEntity5closeEv) methods, respectively.

When a disabled [`Service`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/service.html#_CPPv4N8eprosima7fastdds3dds3rpc7ServiceE) instance is enabled, new Request and Reply topics are created in the DomainParticipant using the registered Service type. It also creates the content filtered topic used for Reply samples. Additionally, if it contains Requesters and Repliers, an attempt will be made to enable all possible entities.

Note

Request and Reply topics are created with names `<service_name>_Request` and `<service_name>_Reply`, respectively. The [`ContentFilteredTopic`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/topic/contentfilteredtopic.html#_CPPv4N8eprosima7fastdds3dds20ContentFilteredTopicE) instance is also created from the Reply topic instance with name `<service_name>_ReplyFiltered`.

Note

If some of the RPCEntities within the Service cannot be enabled, an error log is displayed. However, [`enable()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/rpcentity.html#_CPPv4N8eprosima7fastdds3dds3rpc9RPCEntity6enableEv) ignores this failure and returns `RETCODE_OK`` as long as the topics have been created successfully.

Reciprocally, when an enabled Service is disabled, all the DDS entities that the Service contains are destroyed, making the Service not participate in the communication through RPC. It implies disabling all containing Requesters and Repliers and deleting the Request and Reply topics.

Note

If some of the RPCEntities within the Service cannot be disabled, [`close()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/rpc/rpcentity.html#_CPPv4N8eprosima7fastdds3dds3rpc9RPCEntity5closeEv) returns an error code.

<a id="example"></a>

## 17.1.1.4. Example

The following code snippet shows how to create and delete a Service instance:

```
TypeSupport request_type_support = TypeSupport(new CustomDataType());
TypeSupport reply_type_support = TypeSupport(new CustomDataType());
DomainParticipant* participant =
    DomainParticipantFactory::get_instance()->create_participant(0, PARTICIPANT_QOS_DEFAULT);

// Create a new ServiceTypeSupport instance
ServiceTypeSupport service_type_support(request_type_support, reply_type_support);

// Register the ServiceTypeSupport instance in a DomainParticipant
ReturnCode_t ret;
ret = participant->register_service_type(service_type_support, "ServiceType");
if (RETCODE_OK != ret)
{
    // Error
    return;
}

// Create a new Service instance
Service* service = participant->create_service("Service", "ServiceType");
if (!service)
{
    // Error
    return;
}

// ... Create Requesters and Repliers here

// Delete the created Service
ret = participant->delete_service(service);
if (RETCODE_OK != ret)
{
    // Error
    return;
}
```
