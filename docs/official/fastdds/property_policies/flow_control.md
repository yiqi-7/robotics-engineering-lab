# 12.2. Flow Controller Settings

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/property_policies/flow_control.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="flow-controller-settings"></a>
<a id="property-policies-flow-control"></a>

When using [Flow Controllers](../use_cases/large_data/large_data.md), the DataWriter may need specific parameters to be set. Properties related with this feature lie on the `fastdds.sfc` namespace.

- Property `fastdds.sfc.priority` is used to set the priority of the DataWriter for [`HIGH_PRIORITY`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerSchedulerPolicy.html#_CPPv4N8eprosima7fastdds4rtps29FlowControllerSchedulerPolicy13HIGH_PRIORITYE) and [`PRIORITY_WITH_RESERVATION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerSchedulerPolicy.html#_CPPv4N8eprosima7fastdds4rtps29FlowControllerSchedulerPolicy25PRIORITY_WITH_RESERVATIONE) flow controllers. Allowed values are from -10 (highest priority) to 10 (lowest priority). If the property is not present, it will be set to the lowest priority.
- Property `fastdds.sfc.bandwidth_reservation` is used to set the percentage of the bandwidth that the DataWriter is requesting for [`PRIORITY_WITH_RESERVATION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerSchedulerPolicy.html#_CPPv4N8eprosima7fastdds4rtps29FlowControllerSchedulerPolicy25PRIORITY_WITH_RESERVATIONE) flow controllers. Allowed values are from 0 to 100, and express a percentage of the total flow controller limit. If the property is not present, it will be set to 0 (no bandwidth is reserved for the DataWriter).
