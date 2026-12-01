# 10.9. Log profiles

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/xml_configuration/log.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="log-profiles"></a>
<a id="logprofiles"></a>

*eProsima Fast DDS* allows for registering and configuring [Log consumers](../logging/consumer.md) using XML configuration files. Please refer to [Logging](../logging/intro.md) for more information on *Fast DDS* extensible Logging built-in module. The logging profiles are defined within the `<log>` XML tags. The `<log>` element has two child elements: `<use_default>` and `<consumer>`. These are described in the following table.

| Name | Description | Values | Default |
|---|---|---|---|
| `<use_default>` | If set to `FALSE`, a call to [`Log::ClearConsumers()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log14ClearConsumersEv) is [`Log::ClearConsumers()`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3Log14ClearConsumersEv) is performed. See [Register Consumers](../logging/logging_configuration.md). | `bool` | `true` |
| `<consumer>` | Defines the class and configuration of the consumer to be registered. Multiple consumers can be registered this way. See [Consumers](../logging/consumer.md). | [ConsumerDataType](#xmllogconsumer) |  |
| `<thread_settings>` | [ThreadSettings](../dds_layer/core/policy/eprosimaExtensions.md) for the logging thread. | [ThreadSettings](../dds_layer/core/policy/eprosimaExtensions.md) |  |

The following constitutes an example of an XML configuration file that sets the [`Log`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/log_class.html#_CPPv4N8eprosima7fastdds3dds3LogE) to use one [`StdoutConsumer`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/stdout_consumer.html#_CPPv4N8eprosima7fastdds3dds14StdoutConsumerE), one [`StdoutErrConsumer`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/stdouterr_consumer.html#_CPPv4N8eprosima7fastdds3dds17StdoutErrConsumerE), and one [`FileConsumer`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/log/file_consumer.html#_CPPv4N8eprosima7fastdds3dds12FileConsumerE):

```
<?xml version="1.0" encoding="UTF-8" ?>
<dds xmlns="http://www.eprosima.com">
    <log>
        <!--
        Clear consumers
        -->
        <use_default>false</use_default>

        <!--
        StdoutConsumer does not have any properties
        -->
        <consumer>
            <class>StdoutConsumer</class>
        </consumer>

        <!--
        StdoutErrConsumer with threshold set to Log::Kind::Error
        -->
        <consumer>
            <class>StdoutErrConsumer</class>
            <property>
                <name>stderr_threshold</name>
                <value>Log::Kind::Error</value>
            </property>
        </consumer>

        <!--
        FileConsumer openning "execution.log" in append mode
        -->
        <consumer>
            <class>FileConsumer</class>
            <property>
                <name>filename</name>
                <value>execution.log</value>
            </property>
            <property>
                <name>append</name>
                <value>true</value>
            </property>
        </consumer>

        <!--
        ThreadSettings for the log's consumer thread
        -->
        <thread_settings>
            <scheduling_policy>-1</scheduling_policy>
            <priority>0</priority>
            <affinity>0</affinity>
            <stack_size>-1</stack_size>
        </thread_settings>
    </log>
</dds>
```

<a id="consumerdatatype"></a>
<a id="xmllogconsumer"></a>

## 10.9.1. ConsumerDataType

| Name | Description | Values |
|---|---|---|
| `<class>` | The class of the consumer. | `StdoutConsumer` |
| `StdoutErrConsumer` |  |  |
| `FileConsumer` |  |  |
| `<property>` | This element is used to configure the log consumer and only applies if `<class>` is set to `StdoutErrConsumer` or `FileConsumer`. | [PropertyType](#xmllogprop) |

<a id="propertytype"></a>
<a id="xmllogprop"></a>

## 10.9.2. PropertyType

| Name | Description | Values | Default |
|---|---|---|---|
| `<name>` | Name of the property to be configured. | `filename` |  |
| `append` |  |  |  |
| `stderr_threshold` |  |  |  |
| `<value>` | The value of the property. |  |  |
| If `<name>` is set to `filename`, then this element contains the name of the log file. This property only applies if `<class>` is set to `FileConsumer` | `string` | output.log |  |
| If `<name>` is set to `append`, then this element defines whether the consumer should, upon creation, open the file for appending or overriding. This property only applies if `<class>` is set to `FileConsumer` | `Boolean` | `false` |  |
| If `<name>` is set to `stderr_threshold`, then this element defines the threshold used by the [Log consumers](../logging/consumer.md). This property only applies if `<class>` is set to `StdoutErrConsumer` | `Log::Kind` | `Log::Kind::Warning` |  |
