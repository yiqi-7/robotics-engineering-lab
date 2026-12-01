# 9.2. Log Entry Specification

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_spec.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="log-entry-specification"></a>
<a id="dds-layer-log-logging-spec"></a>

Log entries created by [StdoutConsumer](consumer.md), [StdoutErrConsumer](consumer.md) and [FileConsumer](consumer.md) (*eProsima Fast DDS* built-in [Consumers](consumer.md)) adhere to the following structure:

```
<Timestamp> [<Category> <Verbosity Level>] <Message> (<File Name>:<Line Number>) -> Function <Function Name>
```

An example of such log entry is given by:

```
2020-05-27 11:45:47.447 [DOCUMENTATION_CATEGORY Error] This is an error message (example.cpp:50) -> Function main
```

Note

File Name and Line Number, as well as Function Name are only present when enabled. See [Module Configuration](logging_configuration.md) for details.
