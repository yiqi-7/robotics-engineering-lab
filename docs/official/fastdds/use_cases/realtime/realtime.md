# 15.7. Real-time behavior

> 来源：https://fast-dds.docs.eprosima.com/en/latest/fastdds/use_cases/realtime/realtime.html
> 抓取日期：2026-12-01
> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。本文件是离线快照，仅供本地阅读，以官网为准。
> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；指向未镜像页面的链接仍为官网地址。

---

<a id="real-time-behavior"></a>
<a id="use-case-realtime"></a>

Real-time applications have very tight constraints on data processing times. In order to comply with these constraints, *Fast DDS* can be configured to guarantee responses within a specified time. This is achieved with the following restraints:

- Allocating all the required memory during entity initialization, so that all the data processing tasks are heap allocation free (see [Tuning allocations](allocations.md)).
- Returning from blocking functions if the provided timeout is reached (see [Non-blocking calls](blocking.md)).

This section explains how to configure *Fast DDS* to achieve this behavior.

- [15.7.1. Tuning allocations](allocations.md) [15.7.1.1. Parameters on the participant](allocations.md) [15.7.1.2. Parameters on the DataWriter](allocations.md) [15.7.1.3. Parameters on the DataReader](allocations.md) [15.7.1.4. Full example](allocations.md)

[15.7.1.1. Parameters on the participant](allocations.md)

[15.7.1.2. Parameters on the DataWriter](allocations.md)

[15.7.1.3. Parameters on the DataReader](allocations.md)

[15.7.1.4. Full example](allocations.md)

- [15.7.2. Non-blocking calls](blocking.md)
