# 9.7. Consumers

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/logging/consumer.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="consumers"></a>
<a id="dds-layer-log-consumer"></a>

Consumers are classes that take a [`Log::Entry`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log5EntryE) and produce a log output accordingly. *eProsima Fast DDS* provides three different log consumers that output log entries to different streams:

- [StdoutConsumer](#dds-layer-ostream-consumer-stdout): Outputs log entries to STDOUT
- [StdoutErrConsumer](#dds-layer-ostream-consumer-stdouterr): Outputs log entries to STDOUT or STDERR depending on the given threshold.
- [FileConsumer](#dds-layer-ostream-consumer-file): Outputs log entries to a user specified file.

<a id="stdoutconsumer"></a>
<a id="dds-layer-ostream-consumer-stdout"></a>

## 9.7.1. StdoutConsumer

[`StdoutConsumer`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/stdout_consumer.html#_CPPv4N8eprosima7fastdds3dds14StdoutConsumerE) outputs log entries to STDOUT stream following the convection specified in [Log Entry Specification](logging_spec.md). It is the default logging module if the CMake option `LOG_CONSUMER_DEFAULT` is set to `STDOUT`. It can be registered and unregistered using the methods explained in [Register Consumers](logging_configuration.md) and [Reset Configuration](logging_configuration.md).

```
// Create a StdoutConsumer consumer that logs entries to stdout stream.
std::unique_ptr<StdoutConsumer> stdout_consumer(new StdoutConsumer());

// Register the consumer.
Log::RegisterConsumer(std::move(stdout_consumer));
```

<a id="stdouterrconsumer"></a>
<a id="dds-layer-ostream-consumer-stdouterr"></a>

## 9.7.2. StdoutErrConsumer

[`StdoutErrConsumer`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/stdouterr_consumer.html#_CPPv4N8eprosima7fastdds3dds17StdoutErrConsumerE) uses a [`Log::Kind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4KindE) threshold to filter the output of the log entries. Those log entries whose [`Log::Kind`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4KindE) is equal to or more severe than the given threshold output to STDERR. Other log entries output to STDOUT. It is the default and only log consumer of the logging module if the CMake option `LOG_CONSUMER_DEFAULT` is set to `AUTO`, `STDOUTERR`, or not set at all. By default, the threshold is set to [`Log::Kind::Warning`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log4Kind7WarningE). [`StdoutErrConsumer::stderr_threshold()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/stdouterr_consumer.html#_CPPv4N8eprosima7fastdds3dds17StdoutErrConsumer16stderr_thresholdERKN3Log4KindE) allows the user to modify the default threshold.

Additionally, if CMake option `LOG_CONSUMER_DEFAULT` is set to `STDOUTERR`, the logging module will use this consumer as the default log consumer.

```
// Create a StdoutErrConsumer consumer that logs entries to stderr only when the Log::Kind is equal to ERROR
std::unique_ptr<StdoutErrConsumer> stdouterr_consumer(new StdoutErrConsumer());
stdouterr_consumer->stderr_threshold(Log::Kind::Error);

// Register the consumer
Log::RegisterConsumer(std::move(stdouterr_consumer));
```

<a id="fileconsumer"></a>
<a id="dds-layer-ostream-consumer-file"></a>

## 9.7.3. FileConsumer

[`FileConsumer`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/file_consumer.html#_CPPv4N8eprosima7fastdds3dds12FileConsumerE) provides the logging module with log-to-file logging capabilities. Applications willing to hold a persistent execution log record can specify a logging file using this consumer. Furthermore, the application can choose whether the file stream should be in “write” or “append” mode, according to the behaviour defined by `std::fstream::open()`.

```
// Create a FileConsumer consumer that logs entries in "archive_1.log", opening the file in "write" mode.
std::unique_ptr<FileConsumer> write_file_consumer(new FileConsumer("archive_1.log", false));

// Create a FileConsumer consumer that logs entries in "archive_2.log", opening the file in "append" mode.
std::unique_ptr<FileConsumer> append_file_consumer(new FileConsumer("archive_2.log", true));

// Register the consumers.
Log::RegisterConsumer(std::move(write_file_consumer));
Log::RegisterConsumer(std::move(append_file_consumer));
```
