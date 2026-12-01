# 9.5. Module Configuration

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。

---

The logging module offers a variety of configuration options. The different components of a log entry (see [Log Entry Specification](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_spec.html#dds-layer-log-logging-spec)) can be configured as explained in [Log Entry](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-config-entry). Furthermore, the logging module allows for registering several log consumer, allowing applications to direct the logging output to different destinations (see [Register Consumers](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-register-consumers)). In addition, some of the logging features can be configured using *eProsima Fast DDS* XML configuration files (see [XML Configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-xml)).

## 9.5.1. Log Entry

All the different components of a log entry are summarized in the following table (please refer to each component’s section for further explanation):

| Component | Optional | Default |
|---|---|---|
| [Timestamp](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-timestamp) | NO | ENABLED |
| [Category](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-category) | NO | ENABLED |
| [Verbosity Level](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-verbosity-level) | NO | ENABLED |
| [Message](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-message) | NO | ENABLED |
| [File Context](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-file-context) | YES | DISABLED |
| [Function Name](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-function-name) | YES | ENABLED |

### 9.5.1.1. Timestamp

The log timestamp follows the [ISO 8601 standard](https://www.iso.org/iso-8601-date-and-time-format.html) for local timestamps, i.e. *YYYY-MM-DD hh:mm:ss.sss*. This component cannot be further configured or disabled.

### 9.5.1.2. Category

Log entries have a category assigned when producing the log via the macros presented in [Logging Messages](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_messages.html#dds-layer-log-logging). The category component can be used to filter log entries so that only those categories specified in the filter are consumed (see [Filters](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_filtering.html#dds-layer-log-filter)). This component cannot be further configured or disabled.

### 9.5.1.3. Verbosity Level

*eProsima Fast DDS* logging module provides three verbosity levels defined by the [`Log::Kind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4KindE) enumeration, those are:

- [`Log::Kind::Error`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind5ErrorE): Used to log error messages.
- [`Log::Kind::Warning`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind7WarningE): Used to log error and warning messages.
- [`Log::Kind::Info`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind4InfoE): Used to log error, warning, and info messages.

The logging module’s verbosity level defaults to [`Log::Kind::Error`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind5ErrorE), which means that only messages logged with [`EPROSIMA_LOG_ERROR`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/logerror.html#c.EPROSIMA_LOG_ERROR) would be consumed. The verbosity level can be set and retrieved using member functions [`Log::SetVerbosity()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log12SetVerbosityEN3Log4KindE) and [`Log::GetVerbosity()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log12GetVerbosityEv) respectively.

```
// Set log verbosity level to Log::Kind::Info
Log::SetVerbosity(Log::Kind::Info);

// Get log verbosity level
Log::Kind verbosity_level = Log::GetVerbosity();
```

Warning

Setting any of the CMake options `LOG_NO_INFO`, `LOG_NO_WARNING` or `LOG_NO_ERROR` to `ON` will completely disable the corresponding verbosity level. `LOG_NO_INFO` is set to `ON` for Single-Config generators as default value if not in `Debug` mode.

### 9.5.1.4. Message

This component constitutes the body of the log entry. It is specified when producing the log via the macros presented in [Logging Messages](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_messages.html#dds-layer-log-logging). The message component can be used to filter log entries so that only those entries whose message pattern-matches the filter are consumed (see [Filters](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_filtering.html#dds-layer-log-filter)). This component cannot be further configured or disabled.

### 9.5.1.5. File Context

This component specifies the origin of the log entry in terms of file name and line number (see [Logging Messages](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_messages.html#dds-layer-log-logging) for a log entry example featuring this component). This is useful when tracing code flow for debugging purposes. The file context component can be enabled/disabled using the member function [`Log::ReportFilenames()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log15ReportFilenamesEb).

```
// Enable file name and line number reporting
Log::ReportFilenames(true);

// Disable file name and line number reporting
Log::ReportFilenames(false);
```

### 9.5.1.6. Function Name

This component specifies the origin of the log entry in terms of the function name (see [Logging Messages](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_messages.html#dds-layer-log-logging) for a log entry example featuring this component). This is useful when tracing code flow for debugging purposes. The function name component can be enabled/disabled using the member function [`Log::ReportFunctions()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log15ReportFunctionsEb).

```
// Enable function name reporting
Log::ReportFunctions(true);

// Disable function name reporting
Log::ReportFunctions(false);
```

## 9.5.2. Register Consumers

*eProsima Fast DDS* logging module supports zero or more [consumers](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/consumer.html#dds-layer-log-consumer) logging the entries registered in the logging queue with the methods described in [Logging Messages](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_messages.html#dds-layer-log-logging). To register a consumer, the [`Log`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3LogE) class exposes member function [`Log::RegisterConsumer()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log16RegisterConsumerERRNSt10unique_ptrI11LogConsumerEE)

```
// Create a FileConsumer consumer that logs entries in "archive.log"
std::unique_ptr<FileConsumer> file_consumer(new FileConsumer("archive.log"));
// Register the consumer. Log entries will be logged to STDOUT and "archive.log"
Log::RegisterConsumer(std::move(file_consumer));
```

The consumers list can be emptied with member function [`Log::ClearConsumers()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log14ClearConsumersEv).

```
// Clear all the consumers. Log entries are discarded upon consumption.
Log::ClearConsumers();
```

Note

Registering and configuring consumers can also be done using *Fast DDS* XML configuration files. Please refer to [XML Configuration](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-xml) for details.

Warning

[`Log::ClearConsumers()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log14ClearConsumersEv) empties the consumers lists. All log entries are discarded until a new consumer is register via [`Log::RegisterConsumer()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log16RegisterConsumerERRNSt10unique_ptrI11LogConsumerEE), or until [`Log::Reset()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log5ResetEv) is called.

## 9.5.3. Reset Configuration

The logging module’s configuration can be reset to default settings with member function [`Log::Reset()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log5ResetEv).

Warning

Resetting the module’s configuration entails:

- Setting [Verbosity Level](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-verbosity-level) to [`Log::Kind::Error`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind5ErrorE).
- Disabling [File Context](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-file-context) component.
- Enabling [Function Name](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_configuration.html#dds-layer-log-function-name) component.
- Clear all [Filters](https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/logging_filtering.html#dds-layer-log-filter).
- Clear all consumers and reset the default consumer according to CMake option `LOG_CONSUMER_DEFAULT`.

## 9.5.4. XML Configuration

*eProsima Fast DDS* allows for registering and configuring log consumers using XML configuration files. Please refer to [Log profiles](https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/log.html#logprofiles) for details.
