# 9.4. Logging Messages

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_messages.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="logging-messages"></a>
<a id="dds-layer-log-logging"></a>

The logging of messages is handled by three dedicated macros, one for each available verbosity level (see [Verbosity Level](logging_configuration.md)):

- [`EPROSIMA_LOG_INFO`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/loginfo.html#c.EPROSIMA_LOG_INFO): Logs messages with [`Log::Kind::Info`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind4InfoE) verbosity.
- [`EPROSIMA_LOG_WARNING`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/logwarning.html#c.EPROSIMA_LOG_WARNING): Logs messages with [`Log::Kind::Warning`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind7WarningE) verbosity.
- [`EPROSIMA_LOG_ERROR`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/logerror.html#c.EPROSIMA_LOG_ERROR): Logs messages with [`Log::Kind::Error`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind5ErrorE) verbosity.

Said macros take exactly two arguments, a category and a message, and produce a log entry showing the message itself plus some meta information depending on the module’s configuration (see [Log Entry Specification](logging_spec.md) and [Log Entry](logging_configuration.md)).

```
EPROSIMA_LOG_INFO(DOCUMENTATION_CATEGORY, "This is an info message");
EPROSIMA_LOG_WARNING(DOCUMENTATION_CATEGORY, "This is an warning message");
EPROSIMA_LOG_ERROR(DOCUMENTATION_CATEGORY, "This is an error message");
```

There exist some old log macros used in previous versions: `logInfo`, `logWarning` and `logError`. These macros are still available as long as user does not manually disable them by `ENABLE_OLD_LOG_MACROS` CMake option or in-site macro `ENABLE_OLD_LOG_MACROS_` before including *Log* module. See section [Old Log macros disable](disable_module.md) for more information.

Warning

Note that each message level is deactivated when CMake options `LOG_NO_INFO`, `LOG_NO_WARNING` or `LOG_NO_ERROR` are set to `ON` respectively. For more information about how to enable and disable each individual logging macro, please refer to [Disable Logging Module](disable_module.md).
