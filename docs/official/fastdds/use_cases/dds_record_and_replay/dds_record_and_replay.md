# 15.13. How to use eProsima DDS Record and Replay

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/dds_record_and_replay/dds_record_and_replay.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="how-to-use-eprosima-dds-record-and-replay"></a>
<a id="dds-record-and-replay"></a>

[eProsima DDS Record and Replay](https://github.com/eProsima/DDS-Record-Replay) is an end-user software application that efficiently saves DDS data published into a DDS environment in a MCAP format database. Thus, the exact playback of the recorded network events is possible as the data is linked to the timestamp at which the original data was published. This facilitates the debugging of DDS networks.

<a id="getting-started"></a>

## 15.13.1. Getting started

eProsima DDS Record & Replay includes the following tools:

- **DDS Recorder tool**: This tool’s primary function is to store data in an MCAP database, including the publication timestamp, serialized data, and its format. The output MCAP file can be read by any compatible tool, as it contains all necessary information for data reproduction.
- **DDS Remote Controller tool**: This application enables remote control of the recording tool, allowing a user to start, stop, or pause data recording from another device.
- **DDS Replay tool**: This application allows replay of DDS traffic recorded with a DDS Recorder. Users can select messages to replay by setting a time range or by blocking/whitelisting specific topics. They can also adjust the playback rate and use different topic QoS settings from the original recording.

<a id="prerequisites"></a>

### 15.13.1.1. Prerequisites

[eProsima DDS Record and Replay](https://github.com/eProsima/DDS-Record-Replay) depends on eProsima Fast DDS library and certain Debian packages. For further information, please refer to the [installation guide](https://dds-recorder.readthedocs.io/en/latest/rst/installation/docker.html#docker).

Furthermore, the example provided in this section requires [ShapesDemo](https://eprosima-shapes-demo.readthedocs.io/en/latest/index.html) to publish and subscribe shapes of different colors and sizes.

<a id="example-of-usage-recording-application"></a>

## 15.13.2. Example of usage: Recording Application

This example will serve as a hands-on tutorial, aimed at introducing some of the key concepts and features that eProsima DDS Record & Replay recording application offers.

<a id="start-shapesdemo"></a>

### 15.13.2.1. Start ShapesDemo

Let us launch a ShapesDemo instance and start publishing in topics `Square` with default settings.

![recorder_shapesdemo_publisher.png](../../assets/recorder_shapesdemo_publisher.png)

<a id="recorder-configuration"></a>

### 15.13.2.2. Recorder configuration

`ddsrecorder` runs with default configuration settings. This default configuration records all messages of all DDS Topics found in DDS Domain `0` in the `output_YYYY-MM-DD-DD_hh-mm-ss.mcap` file.

Additionally, it is possible to change the default configuration parameters by means of a YAML configuration file.

Note

Please refer to [Configuration](https://dds-recorder.readthedocs.io/en/latest/rst/recording/usage/configuration.html#recorder-usage-configuration) for more information on how to configure a `ddsrecorder`.

<a id="recorder-execution"></a>

### 15.13.2.3. Recorder execution

To start recording, execute the following command:

```
ddsrecorder
```

In order to know all the possible arguments supported by this tool, use the command:

```
ddsrecorder --help
```

Let us launch a ShapesDemo instance and start publishing in topics `Square` with default settings.

Stop the recorder with `Ctrl+C` and check that the MCAP file exists.

<a id="next-steps"></a>

Once having finished a recording session, it is possible to play it back by using **DDS Replay tool**, as shown in [this tutorial](https://dds-recorder.readthedocs.io/en/latest/rst/replaying/getting_started/usage_example.html).

For further information, please refer to the [eProsima DDS Record and Replay documentation](https://dds-recorder.readthedocs.io/en/latest/index.html).
