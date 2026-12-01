# 16.1. Configuring Fast DDS in ROS 2

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/ros2/ros2_configure.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="configuring-fast-dds-in-ros-2"></a>
<a id="ros2-configure"></a>

ROS 2 only allows for the configuration of certain middleware QoS (see [ROS 2 QoS policies](https://index.ros.org/doc/ros2/Concepts/About-Quality-of-Service-Settings/#qos-policies)). However, *rmw_fastrtps* offers extended configuration capabilities to take full advantage of the features in *Fast DDS*. This section describes how to specify this extended configuration.

<a id="changing-publication-mode"></a>
<a id="ros2-configure-publication-mode"></a>

## 16.1.1. Changing publication mode

*rmw_fastrtps* in ROS 2 uses synchronous publication by default. This can be easily changed setting the environment variable `RMW_FASTRTPS_PUBLICATION_MODE` to one of the following allowed values:

- **ASYNCHRONOUS**: asynchronous publication mode. Setting this mode implies that when the publisher invokes the write operation, the data is copied into a queue, a background thread (asynchronous thread) is notified about the addition to the queue, and control of the thread is returned to the user before the data is actually sent. The background thread is in charge of consuming the queue and sending the data to every matched reader.
- **SYNCHRONOUS**: synchronous publication mode. Setting this mode implies that the data is sent directly within the context of the user thread. This entails that any blocking call occurring during the write operation would block the user thread, thus preventing the application from continuing its operation. It is important to note that this mode typically yields higher throughput rates at lower latencies, since there is no notification nor context switching between threads.
- **AUTO**: let Fast DDS select the publication mode. This implies using the publication mode set in the [XML file](#ros2-configure-xml), or otherwise, the default value set in Fast DDS (see [PublishModeQosPolicy](../dds_layer/core/policy/eprosimaExtensions.md)).

*rmw_fastrtps* defines two configurable parameters in addition to [ROS 2 QoS policies](https://index.ros.org/doc/ros2/Concepts/About-Quality-of-Service-Settings/#qos-policies). Said parameters, and their default values under ROS 2, are:

| Parameter | Description | Default ROS 2 value |
|---|---|---|
| [MemoryManagementPolicy](../dds_layer/core/policy/eprosimaExtensions.md) | *Fast DDS* preallocates memory for the publisher and subscriber histories. When those histories fill up, a reallocation occurs to reserve more memory. | [`PREALLOCATED_WITH_REALLOC_MEMORY_MODE`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/resources/MemoryManagementPolicy.html#_CPPv4N8eprosima7fastdds4rtps22MemoryManagementPolicy37PREALLOCATED_WITH_REALLOC_MEMORY_MODEE) |
| [PublishModeQosPolicy](../dds_layer/core/policy/eprosimaExtensions.md) | User calls to publication method add the messages in a queue that is managed in a different thread, meaning that the user thread is available right after the call to send data. | [`SYNCHRONOUS_PUBLISH_MODE`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/publishmodeqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24PublishModeQosPolicyKind24SYNCHRONOUS_PUBLISH_MODEE) |

<a id="xml-configuration"></a>
<a id="ros2-configure-xml"></a>

## 16.1.2. XML configuration

To use specific *Fast-DDS* features within a ROS 2 application, XML configuration files can be used to configure a wide set of *QoS*. Please refer to [XML profiles](../xml_configuration/xml_configuration.md) to see the whole list of configuration options available in *Fast DDS*.

When configuring *rmw_fastrtps* using XML files, there are certain points that have to be taken into account:

- ROS 2 QoS contained in [rmw_qos_profile_t](http://docs.ros2.org/latest/api/rmw/structrmw__qos__profile__t.html) are always honored, unless set to `*_SYSTEM_DEFAULT`. In that case, XML values, or Fast DDS default values in the absences of XML ones, are applied. This means that if any QoS in `rmw_qos_profile_t` is set to something other than `*_SYSTEM_DEFAULT`, the corresponding value in the XML is ignored.
- By default, *rmw_fastrtps* overrides the values for [MemoryManagementPolicy](../dds_layer/core/policy/eprosimaExtensions.md) and [PublishModeQosPolicy](../dds_layer/core/policy/eprosimaExtensions.md). This means that the values configured in the XML for these two parameters will be ignored. Instead, [`PREALLOCATED_WITH_REALLOC_MEMORY_MODE`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/resources/MemoryManagementPolicy.html#_CPPv4N8eprosima7fastdds4rtps22MemoryManagementPolicy37PREALLOCATED_WITH_REALLOC_MEMORY_MODEE) and [`ASYNCHRONOUS_PUBLISH_MODE`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/publishmodeqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24PublishModeQosPolicyKind25ASYNCHRONOUS_PUBLISH_MODEE) are used respectively.
- The override of MemoryManagementPolicy and PublishModeQosPolicy can be avoided by setting the environment variable `RMW_FASTRTPS_USE_QOS_FROM_XML` to `1` (its default value is `0`). This will make *rmw_fastrtps* use the values defined in the XML for MemoryManagementPolicy and PublishModeQosPolicy. Bear in mind that setting this environment variable but not setting these policies in the XML results in using the default values in *Fast DDS*. These are different from the aforementioned *rmw_fastrtps* default values (see [MemoryManagementPolicy](../dds_layer/core/policy/eprosimaExtensions.md) and [PublishModeQosPolicy](../dds_layer/core/policy/eprosimaExtensions.md)).
- Setting `RMW_FASTRTPS_USE_QOS_FROM_XML` effectively overrides whatever configuration was set with `RMW_FASTRTPS_PUBLICATION_MODE`, setting the publication mode to the value specified in the XML, or to the *Fast DDS* default publication mode if none is set in the XML.

The following table summarizes which values are used or ignored according to the configured variables:

| RMW_FASTRTPS_USE_QOS_FROM_XML | `rmw_qos_profile_t` | Fast DDS XML QoS | Fast DDS XML history memory policy and publication mode |
|---|---|---|---|
| 0 (default) | Default values | Overridden by `rmw_qos_profile_t` | Overridden by *rmw_fastrtps* default value |
| 0 (default) | Non system default | overridden by `rmw_qos_profile_t` | Overridden by *rmw_fastrtps* default value |
| 0 (default) | System default | Used | Overridden by *rmw_fastrtps* default value |
| 1 | Default values | Overridden by `rmw_qos_profile_t` | Used |
| 1 | Non system default | Overridden by *rmw_qos_profile_t* | Used |
| 1 | System default | Used | Used |

<a id="xml-configuration-file-location"></a>

### 16.1.2.1. XML configuration file location

There are two possibilities for providing *Fast DDS* with XML configuration files:

- **Recommended**: Setting the location with environment variable `FASTDDS_DEFAULT_PROFILES_FILE` to contain the path to the XML configuration file (see [Environment variables](../env_vars/env_vars.md)). export FASTDDS_DEFAULT_PROFILES_FILE=<path_to_xml_file>
- **Alternative**: Placing the XML file in the running application directory under the name *DEFAULT_FASTDDS_PROFILES.xml*.

For example:

```
export FASTDDS_DEFAULT_PROFILES_FILE=<path_to_xml_file>
export RMW_FASTRTPS_USE_QOS_FROM_XML=1
ros2 run <package> <application>
```

<a id="applying-different-profiles-to-different-entities"></a>

### 16.1.2.2. Applying different profiles to different entities

*rmw_fastrtps* allows for the configuration of different entities with different QoS using the same XML file. For doing so, *rmw_fastrtps* locates profiles in the XML based on topic names.

<a id="creating-publishers-subscribers-with-different-profiles"></a>

#### 16.1.2.2.1. Creating publishers/subscribers with different profiles

- To configure a publisher, define a `<data_writer>` profile with attribute `profile_name=topic_name`, where `topic_name` is the name of the topic prepended by the node namespace (which defaults to “” if not specified), i.e. the node’s namespace followed by topic name used to create the publisher. Mind that topic names always start with `/` (it is added when creating the topic if not present), and that namespace and topic name are always separated by one `/`. If such profile is not defined, *rmw_fastrtps* attempts to load the `<data_writer>` profile with attribute `is_default_profile="true"`.
- To configure a subscriber, define a `<data_reader>` profile with attribute `profile_name=topic_name`, where `topic_name` is the name of the topic prepended by the node namespace (which defaults to “” if not specified), i.e. the node’s namespace followed by topic name used to create the subscriber. Mind that topic names always start with `/` (it is added when creating the topic if not present), and that namespace and topic name are always separated by one `/`. If such profile is not defined, *rmw_fastrtps* attempts to load the `<data_reader>` profile with attribute `is_default_profile="true"`.

The following table presents different combinations of node namespaces and user specified topic names, as well as the resulting topic names and the suitable profile names:

| User specified topic name | Node namespace | Final topic name | Profile name |
|---|---|---|---|
| chatter | DEFAULT (“”) | /chatter | /chatter |
| chatter | test_namespace | /test_namespace/chatter | /test_namespace/chatter |
| chatter | /test_namespace | /test_namespace/chatter | /test_namespace/chatter |
| /chatter | test_namespace | /chatter | /chatter |
| /chatter | /test_namespace | /chatter | /chatter |

Important

Node namespaces are NOT prepended to user specified topic names starting with /, a.k.a Fully Qualified Names (FQN). For a complete description of topic name remapping please refer to [Remapping Names](http://design.ros2.org/articles/static_remapping.html).

<a id="creating-services-with-different-profiles"></a>

#### 16.1.2.2.2. Creating services with different profiles

ROS 2 services contain a subscriber for receiving requests, and a publisher to reply to them. *rmw_fastrtps* allows for configuring each of these endpoints separately in the following manner:

- To configure the request subscriber, define a `<data_reader>` profile with attribute `profile_name=topic_name`, where `topic_name` is the name of the service after mangling. For more information on name mangling, please refer to [Topic and Service name mapping to DDS](https://design.ros2.org/articles/topic_and_service_names.html). If such profile is not defined, *rmw_fastrtps* attempts to load a `<data_reader>` profile with attribute `profile_name="service"`. If neither of the previous profiles exist, *rmw_fastrtps* attempts to load the `<data_reader>` profile with attribute `is_default_profile="true"`.
- To configure the reply publisher, define a `<data_writer>` profile with attribute `profile_name=topic_name`, where `topic_name` is the name of the service after mangling. If such profile is not defined, *rmw_fastrtps* attempts to load a `<data_writer>` profile with `attribute profile_name="service"`. If neither of the previous profiles exist, *rmw_fastrtps* attempts to load the `<data_writer>` profile with attribute `is_default_profile="true"`.

<a id="creating-clients-with-different-profiles"></a>

#### 16.1.2.2.3. Creating clients with different profiles

ROS 2 clients contain a publisher to send requests, and a subscription to receive the service’s replies. *rmw_fastrtps* allows for configuring each of these endpoints separately in the following manner:

- To configure the requests publisher, define a `<data_writer>` profile with attribute `profile_name=topic_name`, where `topic_name` is the name of the service after mangling. If such profile is not defined, *rmw_fastrtps* attempts to load a `<data_writer>` profile with attribute `profile_name="client"`. If neither of the previous profiles exist, *rmw_fastrtps* attempts to load the `<data_writer>` profile with attribute `is_default_profile="true"`.
- To configure the reply subscription, define a `<data_reader>` profile with `attribute profile_name=topic_name`, where `topic_name` is the name of the service after mangling. If such profile is not defined, *rmw_fastrtps* attempts to load a `<data_reader>` profile with attribute `profile_name="client"`. If neither of the previous profiles exist, *rmw_fastrtps* attempts to load the `<data_reader>` profile with attribute `is_default_profile="true"`.

<a id="creating-ros-contexts-and-nodes"></a>

#### 16.1.2.2.4. Creating ROS contexts and nodes

ROS *context* and *node* entities are mapped to *Fast DDS* Participant entity, according to the following table:

| ROS entity | *Fast DDS* entity since *Foxy* | *Fast DDS* entity in *Eloquent & below* |
|---|---|---|
| Context | Participant | *Not DDS direct mapping* |
| Node | *Not DDS direct mapping* | Participant |

This means that on *Foxy* and later releases, contexts can be configured using a `<Participant>` profile with attribute `is_default_profile="true"`. The same profile will be used in *Eloquent* and below to configure nodes.

For example, a profile for a ROS 2 context on *Foxy* and later releases would be specified as:

| **XML** |
|---|
| <?xml version="1.0" encoding="UTF-8" ?> <profiles xmlns="http://www.eprosima.com"> <participant profile_name="participant_profile_ros2" is_default_profile="true"> <rtps> <name>profile_for_ros2_context</name> </rtps> </participant> </profiles> |

<a id="example"></a>
<a id="ros2-example"></a>

## 16.1.3. Example

The following example uses the ROS 2 talker/listener demo, configuring *Fast DDS* to publish synchronously, and to have dynamically allocated publisher and subscriber histories.

1. Create a XML file ros_example.xml and save it in path/to/xml/ **XML** <?xml version="1.0" encoding="UTF-8" ?> <profiles xmlns="http://www.eprosima.com"> <participant profile_name="participant_profile_ros2" is_default_profile="true"> <rtps> <name>profile_for_ros2_context</name> </rtps> </participant> <!-- Default publisher profile --> <data_writer profile_name="default publisher profile" is_default_profile="true"> <qos> <publishMode> <kind>SYNCHRONOUS</kind> </publishMode> </qos> <historyMemoryPolicy>DYNAMIC</historyMemoryPolicy> </data_writer> <!-- Default subscriber profile --> <data_reader profile_name="default subscriber profile" is_default_profile="true"> <historyMemoryPolicy>DYNAMIC</historyMemoryPolicy> </data_reader> <!-- Publisher profile for topic helloworld --> <data_writer profile_name="helloworld"> <qos> <publishMode> <kind>SYNCHRONOUS</kind> </publishMode> </qos> </data_writer> <!-- Request subscriber profile for services --> <data_reader profile_name="service"> <historyMemoryPolicy>DYNAMIC</historyMemoryPolicy> </data_reader> <!-- Request publisher profile for clients --> <data_writer profile_name="client"> <qos> <publishMode> <kind>ASYNCHRONOUS</kind> </publishMode> </qos> </data_writer> <!-- Request subscriber profile for server of service "add_two_ints" --> <data_reader profile_name="rq/add_two_intsRequest"> <historyMemoryPolicy>DYNAMIC</historyMemoryPolicy> </data_reader> <!-- Reply subscriber profile for client of service "add_two_ints" --> <data_reader profile_name="rr/add_two_intsReply"> <historyMemoryPolicy>DYNAMIC</historyMemoryPolicy> </data_reader> </profiles>
2. Open one terminal and run: export RMW_IMPLEMENTATION=rmw_fastrtps_cpp export FASTDDS_DEFAULT_PROFILES_FILE=path/to/xml/ros_example.xml export RMW_FASTRTPS_USE_QOS_FROM_XML=1 ros2 run demo_nodes_cpp talker
3. Open one terminal and run: export RMW_IMPLEMENTATION=rmw_fastrtps_cpp export FASTDDS_DEFAULT_PROFILES_FILE=path/to/xml/ros_example.xml export RMW_FASTRTPS_USE_QOS_FROM_XML=1 ros2 run demo_nodes_cpp listener
