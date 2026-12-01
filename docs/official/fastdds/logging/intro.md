# 9. Logging

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/intro.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="logging"></a>
<a id="dds-layer-log-intro"></a>

*eProsima Fast DDS* provides an extensible built-in logging module that exposes the following main functionalities:

- Three different logging levels: [`Log::Kind::Info`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind4InfoE), [`Log::Kind::Warning`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind7WarningE), and [`Log::Kind::Error`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind5ErrorE) (see [Logging Messages](logging_messages.md)).
- Message filtering according to different criteria: category, content, or source file (see [Filters](logging_filtering.md)).
- Output to STDOUT, STDERR and/or log files (see [Consumers](consumer.md)).

This section is devoted to explain the use, configuration, and extensibility of Fast DDS’ logging module.

- [9.1. Module Structure](logging_module.md)
- [9.2. Log Entry Specification](logging_spec.md)
- [9.3. Logging Thread](logging_thread.md)
- [9.4. Logging Messages](logging_messages.md)
- [9.5. Module Configuration](logging_configuration.md) [9.5.1. Log Entry](logging_configuration.md) [9.5.1.1. Timestamp](logging_configuration.md) [9.5.1.2. Category](logging_configuration.md) [9.5.1.3. Verbosity Level](logging_configuration.md) [9.5.1.4. Message](logging_configuration.md) [9.5.1.5. File Context](logging_configuration.md) [9.5.1.6. Function Name](logging_configuration.md) [9.5.2. Register Consumers](logging_configuration.md) [9.5.3. Reset Configuration](logging_configuration.md) [9.5.4. XML Configuration](logging_configuration.md)

[9.5.1. Log Entry](logging_configuration.md) [9.5.1.1. Timestamp](logging_configuration.md) [9.5.1.2. Category](logging_configuration.md) [9.5.1.3. Verbosity Level](logging_configuration.md) [9.5.1.4. Message](logging_configuration.md) [9.5.1.5. File Context](logging_configuration.md) [9.5.1.6. Function Name](logging_configuration.md)

[9.5.2. Register Consumers](logging_configuration.md)

[9.5.3. Reset Configuration](logging_configuration.md)

[9.5.4. XML Configuration](logging_configuration.md)

- [9.6. Filters](logging_filtering.md) [9.6.1. Category Filtering](logging_filtering.md) [9.6.2. File Name Filtering](logging_filtering.md) [9.6.3. Content Filtering](logging_filtering.md) [9.6.4. Reset Logging Filters](logging_filtering.md)

[9.6.1. Category Filtering](logging_filtering.md)

[9.6.2. File Name Filtering](logging_filtering.md)

[9.6.3. Content Filtering](logging_filtering.md)

[9.6.4. Reset Logging Filters](logging_filtering.md)

- [9.7. Consumers](consumer.md) [9.7.1. StdoutConsumer](consumer.md) [9.7.2. StdoutErrConsumer](consumer.md) [9.7.3. FileConsumer](consumer.md)

[9.7.1. StdoutConsumer](consumer.md)

[9.7.2. StdoutErrConsumer](consumer.md)

[9.7.3. FileConsumer](consumer.md)

- [9.8. Disable Logging Module](disable_module.md)
- [9.9. Old Log macros disable](disable_module.md)
