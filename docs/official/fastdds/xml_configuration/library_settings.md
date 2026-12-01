# 10.8. Intra-process delivery profiles

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/library_settings.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="intra-process-delivery-profiles"></a>
<a id="intra-process-delivery-xml-profile"></a>

This section defines the XML elements available for configuring the [Intra-process delivery](../transport/intraprocess.md) settings parameters in *Fast DDS*. These elements are defined within the XML tag `<library_settings>`.

<a id="intra-process-delivery-configuration"></a>

## 10.8.1. Intra-process delivery configuration

The Intra-process delivery configuration is performed through the XML elements listed in the following table.

| Name | Description | Values | Default |
|---|---|---|---|
| `<intraprocess_delivery>` | Speed up communications between entities within the same process by avoiding any of the overhead involved in the transport layer. | `OFF` `USER_DATA_ONLY` `FULL` | `OFF` |

**Example**

```
    <library_settings>
        <intraprocess_delivery>FULL</intraprocess_delivery> <!-- OFF | USER_DATA_ONLY | FULL -->
    </library_settings>
```
