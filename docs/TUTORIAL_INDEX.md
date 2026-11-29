# 教程总入口：从 Fast DDS 到 SLAM

这套教程服务一个目标：用工程师的方式理解机器人软件系统，并最终完成一个可复现的 `Nav2 + SLAM` 室内自主导航项目。

它不是知识点百科，而是一条以系统问题为线索的学习路径。每个章节都按下面的顺序组织：

1. **先建立直觉**：用几句话知道它解决什么问题；
2. **再看核心原理**：只展开影响设计和排障的部分；
3. **然后做实验**：得到代码、日志、曲线或地图等证据；
4. **最后工程化**：考虑接口、指标、故障、资源和可维护性。

## 阅读顺序

| 顺序 | 教程 | 学习深度 | 重点结果 |
|---:|---|---|---|
| 1 | [`01-fastdds.md`](tutorials/01-fastdds.md) | 必须深入 | 能解释消息为什么到达或不匹配，能做 QoS 实验 |
| 2 | [`02-ros2.md`](tutorials/02-ros2.md) | 必须深入 | 能用 ROS 2 组织节点、参数、TF、bag 和通信 |
| 3 | [`03-sim-robot.md`](tutorials/03-sim-robot.md) | 必须深入 | 能运行差速机器人仿真并检查传感器数据 |
| 4 | [`04-nav2.md`](tutorials/04-nav2.md) | 必须深入 | 能从地图、定位、规划、控制一路排查目标点导航 |
| 5 | [`05-slam.md`](tutorials/05-slam.md) | 必须深入 | 能理解并验证 SLAM 前端、后端、回环和评价指标 |
| 6 | [`06-planning-control.md`](tutorials/06-planning-control.md) | 分层深入 | A*、Dijkstra、PID 深入，其他算法经典够用或二选一 |
| 7 | [`07-capstone.md`](tutorials/07-capstone.md) | 必须深入 | 能完成并复现 Nav2 + SLAM 综合项目 |
| 8 | [`08-engineering-practice.md`](tutorials/08-engineering-practice.md) | 贯穿全程 | 用测试、日志、指标和 Git 维护学习成果 |

## 每章的学习方法

第一次阅读一章时，不要试图记住所有名词。先回答四个问题：

- 这个模块的输入是什么？
- 它维护了什么状态？
- 它输出什么，谁消费这个输出？
- 出错时我能从哪里观察到？

第二次阅读时，完成章节中的“最小实验”。第三次阅读时，对照“工程验收”检查自己是否能独立复现。

## 主线与选学

主线必须完成：Fast DDS、ROS 2、仿真机器人、Nav2、SLAM、规划控制和综合项目。工程排障时配合 [`TROUBLESHOOTING.md`](TROUBLESHOOTING.md)，遇到名词时配合 [`GLOSSARY.md`](GLOSSARY.md)。

MoveIt 2 只在机械臂方向需要时学习，见 [`OPTIONAL_TRACKS.md`](OPTIONAL_TRACKS.md)。百度 Apollo 和 Autoware 当前不占用学习计划。

## 资料使用规则

官方文档、源码和论文用于回答具体问题，不作为无目标的阅读清单。遇到版本差异时，以实际安装版本的官方文档和运行结果为准，并把版本号写入周记录。
