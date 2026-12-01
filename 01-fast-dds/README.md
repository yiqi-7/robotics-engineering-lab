# 01 Fast DDS

## A 档目标

重点是工程通信链路：知道发布者、订阅者、Topic、Type、Domain、发现和 QoS 如何共同决定消息能否到达，以及延迟、可靠性和资源使用的取舍。

## 实验顺序

1. 运行根目录的 `fastdds_pubsub_demo`，先建立发布订阅、序列号和历史缓存的直觉；
2. 运行根目录的 `cdr_idl_demo`，看清 CDR 字节布局，并复现“类型不一致但静默错位”；
3. 安装 Fast DDS 后运行官方 HelloWorld；
4. 修改可靠性、历史深度、截止时间和资源限制，记录匹配与丢包现象；
5. 做一次发现方式或共享内存的经典实验；
6. 画出 ROS 2 `rclcpp → rmw_fastrtps_cpp → Fast DDS → transport` 链路。

每个 A/B/C 条目具体去哪读、怎么练、留什么证据，见 [`../docs/fastdds/FASTDDS_LEARNING_MAP.md`](../docs/fastdds/FASTDDS_LEARNING_MAP.md)。只想快速点开官方页面，见 [`../docs/fastdds/FASTDDS_DOC_LINKS.md`](../docs/fastdds/FASTDDS_DOC_LINKS.md)。

## 工程验收

- [ ] 能解释 QoS 不兼容导致的收不到消息
- [ ] 能通过日志或配置定位发现失败
- [ ] 能比较可靠与尽力而为的延迟、吞吐或丢包
- [ ] 能手算 CDR 字段偏移并解释类型不一致为何不报错
- [ ] 记录版本、命令和结果
- [ ] 说明当前实验代码与真实 Fast DDS SDK 的差异
