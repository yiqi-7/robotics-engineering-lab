# 15.5. Large Data Rates

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/large_data/large_data.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="large-data-rates"></a>
<a id="use-case-largedata"></a>

When the amount of data exchanged between a [Publisher](../../dds_layer/publisher/publisher.md) and a [Subscriber](../../dds_layer/subscriber/subscriber.md) is large, some extra configuration may be required to compensate for side effects on the network and CPU load. This large amount of data can be a result of the data types being large, a high message rate, or a combination of both.

In this scenario, several approaches can be considered depending on the problem:

- For the cases in which the data samples are large (in the order of MB) such as transmitting raw video frames, point clouds, images, etc. between different hosts, TCP based communications may yield better reception rates with lower message loss, specially in the cases where a best effort transport layer is more susceptible to data loss, such as WiFi. To tackle these cases, [Large Data mode and Fast DDS over TCP](../tcp/tcp_use_case.md) documents several ways to configure Fast DDS to communicate over TCP.
- Network packages could be dropped because the transmitted amount of data fills the socket buffer before it can be processed. The solution is to [increase the buffers size](#tuning-socket-buffer).
- It is also possible to limit the rate at which the Publisher sends data using [Flow Controllers](#flow-controllers), in order to limit the effect of message bursts, and avoid to flood the Subscribers faster than they can process the messages.
- [Congestion Control](#congestion-control) Pro uses a special flow controller that adapts the data rate to the capabilities of the network and the Subscribers.
- On [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE) mode, the overall message rate can be affected due to the retransmission of lost packets. Selecting the Heartbeat period allows to tune between increased meta traffic or faster response to lost packets. See [Tuning Heartbeat Period](#tuning-heartbeat-period).
- Also on [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE) mode, with high message rates, the history of the [DataWriter](../../dds_layer/publisher/dataWriter/dataWriter.md) can be filled up, blocking the publication of new messages. A [non-strict reliable mode](#tuning-nonstrict-reliability) can be configured to avoid this blocking, at the cost of potentially losing some messages on some of the Subscribers.

Warning

*eProsima Fast DDS* defines a conservative default message size of 64kB, which roughly corresponds to TCP and UDP payload sizes. If the topic data is bigger, it will automatically be fragmented into several transport packets.

Warning

The loss of a fragment means the loss of the entire message. This has the most impact on [`BEST_EFFORT_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind27BEST_EFFORT_RELIABILITY_QOSE) mode, where the message loss probability increases with the number of fragments

<a id="increasing-socket-buffers-size"></a>
<a id="tuning-socket-buffer"></a>

## 15.5.1. Increasing socket buffers size

In high rate scenarios or large data scenarios, network packages can be dropped because the transmitted amount of data fills the socket buffer before it can be processed. Using [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE) mode, *Fast DDS* will try to recover lost samples, but with the penalty of retransmission. With [`BEST_EFFORT_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind27BEST_EFFORT_RELIABILITY_QOSE) mode, samples will be definitely lost.

By default *eProsima Fast DDS* creates socket buffers with the system default size. However, these sizes can be modified using the [DomainParticipantQos](../../dds_layer/domain/domainParticipant/domainParticipant.md), as shown in the example below.

C++

```
DomainParticipantQos participant_qos;

// Increase the sending buffer size
participant_qos.transport().send_socket_buffer_size = 1048576;

// Increase the receiving buffer size
participant_qos.transport().listen_socket_buffer_size = 4194304;
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="participant_xml_profile_qos_socketbuffers">
        <rtps>
            <sendSocketBufferSize>1048576</sendSocketBufferSize>
            <listenSocketBufferSize>4194304</listenSocketBufferSize>
        </rtps>
    </participant>
</profiles>
```

<a id="finding-out-system-maximum-values"></a>
<a id="finding-out-maximum-socket-values"></a>

### 15.5.1.1. Finding out system maximum values

Operating systems set a maximum value for socket buffer sizes. If the buffer sizes are tuned with DomainParticipantQos, the values set cannot exceed the maximum value of the system.

<a id="linux"></a>

#### 15.5.1.1.1. Linux

The maximum buffer size values can be retrieved with the command `sysctl`. For socket buffers used to send data, use the following command:

```
$> sudo sysctl -a | grep net.core.wmem_max
net.core.wmem_max = 1048576
```

For socket buffers used to receive data the command is:

```
$> sudo sysctl -a | grep net.core.rmem_max
net.core.rmem_max = 4194304
```

However, these maximum values are also configurable and can be increased if needed. The following command increases the maximum buffer size of sending sockets:

```
$> sudo sysctl -w net.core.wmem_max=12582912
```

For receiving sockets, the command is:

```
$> sudo sysctl -w net.core.rmem_max=12582912
```

Linux also defines per-socket TCP buffer sizes as triplets:

```
$> net.ipv4.tcp_wmem = <min> <default> <max> (TCP send buffer)
$> net.ipv4.tcp_rmem = <min> <default> <max> (TCP receive buffer)
```

The middle value is the default used for most connections. If only the global maxima are raised, sockets may still use a small default and saturate during bursts. Set the current values for sending sockets with:

```
$> sudo sysctl -w net.ipv4.tcp_wmem="4096 12582912 12582912"
```

For receiving sockets, the command is:

```
$> sudo sysctl -w net.ipv4.tcp_rmem="4096 12582912 12582912"
```

<a id="windows"></a>

#### 15.5.1.1.2. Windows

The following command changes the maximum buffer size of sending sockets:

```
C:\> reg add HKLM\SYSTEM\CurrentControlSet\services\AFD\Parameters /v DefaultSendWindow /t REG_DWORD /d 12582912
```

For receiving sockets, the command is:

```
C:\> reg add HKLM\SYSTEM\CurrentControlSet\services\AFD\Parameters /v DefaultReceiveWindow /t REG_DWORD /d 12582912
```

<a id="increasing-the-transmit-queue-length-of-an-interface-linux-only"></a>

## 15.5.2. Increasing the Transmit Queue Length of an interface (Linux only)

The Transmit Queue Length (`txqueuelen`) is a TCP/UDP/IP stack network interface value. This value sets the number of packets allowed per kernel transmit queue of a network interface device. By default, the `txqueuelen` value for Ethernet interfaces is set to `1000` in Linux. This value is adequate for most Gigabit network devices. However, in some specific cases, the `txqueuelen` setting should be increased to avoid overflows that drop packets. Similarly, choosing a value that is too large can cause added overhead resulting in higher network latencies.

Note that this information only applies to the sending side, and not the receiving side. Also increasing the `txqueuelen` should go together with increasing the buffer sizes of the UDP and/or TCP buffers. (this must be applied for both the sending and receiving sides).

The settings for a specific network adapter can be viewed using the one of the following commands:

`ip`

```
ip link show ${interface}
```

`ifconfig`

```
ifconfig ${interface}
```

This will display the configuration of the adapter, and among the parameters the `txqueuelen`. This parameter can be a value between 1000 and 20000.

Important

If the `ip` command is used, the Transmit Queue Length parameter is called `qlen`.

The `txqueuelen` can be modified for the current session using either the `ifconfig` or `ip` commands. However, take into account that after rebooting the default values will be configured again.

`ip`

```
ip link set txqueuelen ${value} dev ${interface}
```

`ifconfig`

```
ifconfig ${interface} txqueuelen ${size}
```

<a id="flow-controllers"></a>
<a id="id1"></a>

## 15.5.3. Flow Controllers

*eProsima Fast DDS* provides a mechanism to limit the rate at which the data is sent by a DataWriter. These controllers should be registered on the creation of the DomainParticipant using [FlowControllersQos](../../dds_layer/core/policy/eprosimaExtensions.md), and then referenced by the DataWriter whose traffic is to be controlled:

- User DataWriters: The flow controller should be assigned through [PublishModeQosPolicy](../../dds_layer/core/policy/eprosimaExtensions.md) to regulate the transmission of application data.
- Built-in DataWriters: The flow controller can be configured to control meta-traffic generated by built-in DataWriters responsible for PDP and EDP (`DiscoveryProtocol`); WLP ([LivelinessQosPolicy](../../dds_layer/core/policy/standardQosPolicies.md)), and TypeLookupService ([TypeObject representation](../../xtypes/discovery_matching.md)). This allows for fine-grained control over discovery and built-in traffic. The flow controller should be assigned through [WireProtocolConfigQos](../../dds_layer/core/policy/eprosimaExtensions.md).

A new thread is spawned the first time a flow controller is referenced by an asynchronous DataWriter. This thread will be responsible for arbitrating the network output of the samples being transmitted by all the DataWriters referencing the same flow controller.

Flow controllers should be given a name so they can later on be referenced by the DataWriters. A default, unlimited, [`FIFO`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerSchedulerPolicy.html#_CPPv4N8eprosima7fastdds4rtps29FlowControllerSchedulerPolicy4FIFOE) flow controller is always available with name [`FASTDDS_FLOW_CONTROLLER_DEFAULT`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerDescriptor.html#_CPPv4N8eprosima7fastdds4rtps31FASTDDS_FLOW_CONTROLLER_DEFAULTE).

<a id="scheduling-policy"></a>

### 15.5.3.1. Scheduling policy

There are different kinds of flow controllers, depending on the scheduling policy used. All of them will limit the number of bytes sent to the network to no more than [`max_bytes_per_period`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerDescriptor.html#_CPPv4N8eprosima7fastdds4rtps24FlowControllerDescriptor20max_bytes_per_periodE) bytes during [`period_ms`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerDescriptor.html#_CPPv4N8eprosima7fastdds4rtps24FlowControllerDescriptor9period_msE) milliseconds. They only differ in the way they decide the order in which the samples are sent.

- [`FIFO`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerSchedulerPolicy.html#_CPPv4N8eprosima7fastdds4rtps29FlowControllerSchedulerPolicy4FIFOE) will output samples on a first come, first served order.
- [`ROUND_ROBIN`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerSchedulerPolicy.html#_CPPv4N8eprosima7fastdds4rtps29FlowControllerSchedulerPolicy11ROUND_ROBINE) will output one sample from each DataWriter in circular order.
- [`HIGH_PRIORITY`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerSchedulerPolicy.html#_CPPv4N8eprosima7fastdds4rtps29FlowControllerSchedulerPolicy13HIGH_PRIORITYE) will output samples from DataWriters with the highest priority first. The priority of a DataWriter is configured using property `fastdds.sfc.priority`. Allowed values are from -10 (highest priority) to 10 (lowest priority). If the property is not present, it will be set to the lowest priority. Samples for DataWriters with the same priority are handled with FIFO order.
- [`PRIORITY_WITH_RESERVATION`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerSchedulerPolicy.html#_CPPv4N8eprosima7fastdds4rtps29FlowControllerSchedulerPolicy25PRIORITY_WITH_RESERVATIONE) works as the previous one, but allows the DataWriters to reserve part of the output bandwidth. This is done with the property `fastdds.sfc.bandwidth_reservation`. Allowed values are from 0 to 100, and express a percentage of the total flow controller limit. If the property is not present, it will be set to 0 (no bandwidth is reserved for the DataWriter). After the reserved bandwidth has been consumed, the rest of the samples will be handled with the rules of [`HIGH_PRIORITY`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/rtps/flowcontrol/FlowControllerSchedulerPolicy.html#_CPPv4N8eprosima7fastdds4rtps29FlowControllerSchedulerPolicy13HIGH_PRIORITYE).

<a id="example-configuration"></a>

### 15.5.3.2. Example configuration

C++

```
// Limit to 300kb per second.
static const char* flow_controller_name = "example_flow_controller";
auto flow_control_300k_per_sec = std::make_shared<eprosima::fastdds::rtps::FlowControllerDescriptor>();
flow_control_300k_per_sec->name = flow_controller_name;
flow_control_300k_per_sec->scheduler = eprosima::fastdds::rtps::FlowControllerSchedulerPolicy::FIFO;
flow_control_300k_per_sec->max_bytes_per_period = 300 * 1000;
flow_control_300k_per_sec->period_ms = 1000;

// [OPTIONAL] Configure sender thread settings
flow_control_300k_per_sec->sender_thread = eprosima::fastdds::rtps::ThreadSettings{-1, 0, 0, -1};

// Register flow controller on participant
DomainParticipantQos participant_qos;
participant_qos.flow_controllers().push_back(flow_control_300k_per_sec);

// [OPTIONAL] Link builtin writers to any of the registered flow controllers
participant_qos.wire_protocol().builtin.flow_controller_name = "example_flow_controller";

// .... create participant and publisher

// Link writer to the registered flow controller.
// Note that ASYNCHRONOUS_PUBLISH_MODE must be used
DataWriterQos qos;
qos.publish_mode().kind = ASYNCHRONOUS_PUBLISH_MODE;
qos.publish_mode().flow_controller_name = flow_controller_name;
```

XML

```
<?xml version="1.0" encoding="UTF-8" ?>
<profiles xmlns="http://www.eprosima.com">
    <participant profile_name="participant_profile_qos_flowcontroller">
        <rtps>
            <flow_controller_descriptor_list>
                <flow_controller_descriptor>
                    <name>example_flow_controller</name>
                    <scheduler>FIFO</scheduler>
                    <max_bytes_per_period>4096</max_bytes_per_period>
                    <period_ms>500</period_ms>
                    <sender_thread>
                        <scheduling_policy>-1</scheduling_policy>
                        <priority>0</priority>
                        <affinity>0</affinity>
                        <stack_size>-1</stack_size>
                    </sender_thread>
                </flow_controller_descriptor>
            </flow_controller_descriptor_list>

            <builtin> <!-- Optional use of flow controller for participant's meta traffic-->
                <flow_controller_name>example_flow_controller</flow_controller_name>
            </builtin>
        </rtps>
    </participant>

    <data_writer profile_name="writer_profile_qos_flowcontroller">
        <qos>
            <publishMode>
                <kind>ASYNCHRONOUS</kind>
                <flow_controller_name>example_flow_controller</flow_controller_name>
            </publishMode>
        </qos>
    </data_writer>
</profiles>
```

Warning

Specifying a flow controller with a size smaller than the transport buffer size can cause the messages to never be sent.

<a id="congestion-control-pro"></a>
<a id="congestion-control"></a>

## 15.5.4. Congestion Control Pro

When transmitting large amounts of data over a network, it is crucial to manage congestion to ensure optimal performance and prevent packet loss. Fast DDS Pro allows enabling a congestion control mechanism on a participant, which makes every DataWriter use a different bandwidth limitation on each DataReader according to the network conditions.

This feature can be customized through [congestion control plugins](#congestion-control-plugins), which define the algorithm used to adjust the bandwidth based on the detected congestion.

To enable congestion control, the DomainParticipant must be configured with the [appropriate properties](../../property_policies/congestion_control.md).

<a id="congestion-control-plugins-pro"></a>
<a id="congestion-control-plugins"></a>

### 15.5.4.1. Congestion Control Plugins Pro

The congestion control mechanism in Fast DDS Pro can be customized through plugins that define the algorithm used to adjust the bandwidth associated to each DataReader. At the moment, only the `basic` plugin is available.

<a id="the-basic-congestion-control"></a>
<a id="basic-congestion-control-plugin"></a>

#### 15.5.4.1.1. The `basic` Congestion Control

The `basic` congestion control plugin dynamically adjusts the sending rate to each remote DataReader based on observed network feedback. It operates independently per remote DataReader and only applies to **reliable**, non-builtin DataWriters. Best-effort writers are unaffected.

Note

If a DataWriter already has a custom flow controller configured, it will be **overridden** by the congestion control’s internal flow controller.

The `basic` congestion control algorithm is governed by these four properties, that are further detailed [here](../../property_policies/congestion_control.md):

- **Period** (`period_duration_ms`): Time interval, in milliseconds, at which the algorithm evaluates and adjusts the bandwidth limit for each reader.
- **Initial bandwidth** (`initial_target_bytes_per_second`): Starting bandwidth cap, in bytes per second, assigned to each newly discovered DataReader.
- **Increase factor** (`increase_factor`): Multiplier applied to the current bandwidth limit when the algorithm decides to increase it.
- **Decrease factor** (`decrease_factor`): Multiplier applied to the current bandwidth limit when the algorithm decides to decrease it.

At the end of each period, the algorithm evaluates each tracked remote DataReader independently resulting in three possible cases:

- **Decrease**: If the DataWriter had to retransmit data to the reader during the period (signaling packet loss or network congestion), the current bandwidth limit is multiplied by the `decrease_factor`. Note that the first repair attempt for a given sequence number is not counted to avoid overreacting to isolated packet losses. Note The bandwidth limit has a lower bound equal to the participant’s maximum datagram size, ensuring that at least one message can always be sent per period regardless of how many times the limit is decreased.
- **Increase**: If no retransmissions occurred and the reader’s acknowledged throughput exceeded 80% of the current bandwidth limit, the limit is multiplied by the `increase_factor`. The 80% threshold allows the limit to grow before full saturation, preserving some space to absorb traffic bursts.
- **No change**: If neither condition is met, the bandwidth limit remains unchanged.

<a id="tuning-heartbeat-period"></a>
<a id="id2"></a>

## 15.5.5. Tuning Heartbeat Period

On [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE) ([ReliabilityQosPolicy](../../dds_layer/core/policy/standardQosPolicies.md)), RTPS protocol can detect which messages have been lost and retransmit them. This mechanism is based on meta-traffic information exchanged between DataWriters and DataReaders, namely, Heartbeat and Ack/Nack messages.

A smaller Heartbeat period increases the CPU and network overhead, but speeds up the system response when a piece of data is lost. Therefore, users can customize the Heartbeat period to match their needs. This can be done with the DataWriterQos.

```
DataWriterQos qos;
qos.reliable_writer_qos().times.heartbeat_period.seconds = 0;
qos.reliable_writer_qos().times.heartbeat_period.nanosec = 500000000;     //500 ms
```

<a id="using-non-strict-reliability"></a>
<a id="tuning-nonstrict-reliability"></a>

## 15.5.6. Using Non-strict Reliability

When [HistoryQosPolicyKind](../../dds_layer/core/policy/standardQosPolicies.md) is set as [`KEEP_ALL_HISTORY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/historyqospolicykind.html#_CPPv4N8eprosima7fastdds3dds20HistoryQosPolicyKind20KEEP_ALL_HISTORY_QOSE), all samples have to be received (and acknowledged) by all subscribers before they can be overridden by the DataWriter. If the message rate is high and the network is not reliable (i.e., lots of packets get lost), the history of the DataWriter can be filled up, blocking the publication of new messages until any of the old messages is acknowledged by all subscribers.

If this strictness is not needed, [HistoryQosPolicyKind](../../dds_layer/core/policy/standardQosPolicies.md) can be set as [`KEEP_LAST_HISTORY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/historyqospolicykind.html#_CPPv4N8eprosima7fastdds3dds20HistoryQosPolicyKind21KEEP_LAST_HISTORY_QOSE). In this case, when the history of the DataWriter is full, the oldest message that has not been fully acknowledged yet is overridden with the new one. If any subscriber did not receive the discarded message, the publisher will send a GAP message to inform the subscriber that the message is lost forever.

<a id="practical-examples"></a>

## 15.5.7. Practical Examples

<a id="example-sending-a-large-file"></a>
<a id="use-case-largedata-examplefile"></a>

### 15.5.7.1. Example: Sending a large file

Consider the following scenario:

- A Publisher needs to send a file with a size of 9.9 MB.
- The Publisher and Subscriber are connected through a network with a bandwidth of 100 MB/s

With a fragment size of 64 kB, the Publisher has to send about 1100 fragments to send the whole file. A possible configuration for this scenario could be:

- Using [`RELIABLE_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind24RELIABLE_RELIABILITY_QOSE), since a losing a single fragment would mean the loss of the complete file.
- Decreasing the heartbeat period, in order to increase the reactivity of the Publisher.
- Limiting the data rate using a [Flow Controller](#flow-controllers), to avoid this transmission cannibalizing the whole bandwidth. A reasonable rate for this application could be 5 MB/s, which represents only 5% of the total bandwidth.

Note

Using [Shared Memory Transport](../../transport/shared_memory/shared_memory.md) the only limit to the fragment size is the available memory. Therefore, all fragmentation can be avoided in SHM by increasing the size of the shared buffers.

<a id="example-video-streaming"></a>
<a id="use-case-largedata-examplestreaming"></a>

### 15.5.7.2. Example: Video streaming

In this scenario, the application transmits a video stream between a Publisher and a Subscriber, at 50 fps. In real-time audio or video transmissions, it is usually preferred to have a high stable datarate feed, even at the cost of losing some samples. Losing one or two samples per second at 50 fps is more acceptable than freezing the video waiting for the retransmission of lost samples. Therefore, in this case [`BEST_EFFORT_RELIABILITY_QOS`](https://fast-dds.docs.eprosima.com/en/latest/fastdds/api_reference/dds_pim/core/policy/reliabilityqospolicykind.html#_CPPv4N8eprosima7fastdds3dds24ReliabilityQosPolicyKind27BEST_EFFORT_RELIABILITY_QOSE) can be appropriate.
