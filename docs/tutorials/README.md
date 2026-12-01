# 教程索引

这份仓库的主线按 [`docs/roadmap/ROADMAP.md`](../roadmap/ROADMAP.md) 的 12 个阶段组织：**一阶段一教程**。每章都遵循同一工程化骨架：

`读完能做到什么 → 工程问题 → 系统位置 → 核心机制 → 参数与取舍 → 最小实验 → 故障诊断 → 指标与验收 → 深度边界 → 深度自检与权威参考`

写作模板见 [`TUTORIAL_TEMPLATE.md`](../guides/TUTORIAL_TEMPLATE.md)。按阶段整理的官方教程、经典书籍、论文和深度任务见 [`DEEP_READING.md`](../practice/DEEP_READING.md)。练习清单见 [`EXERCISES.md`](../practice/EXERCISES.md)，失败案例见 [`TROUBLESHOOTING.md`](../reference/TROUBLESHOOTING.md)。

阶段 01 的 A/B/C 每个条目具体“去哪读、怎么练、留什么证据”，见 [`FASTDDS_LEARNING_MAP.md`](../fastdds/FASTDDS_LEARNING_MAP.md)；只想快速点开官方页面，见 [`FASTDDS_DOC_LINKS.md`](../fastdds/FASTDDS_DOC_LINKS.md)。

## 主线教程

| 阶段 | 教程 | 优先级 | 学完应能做到 |
|---|---|---|---|
| 01 | [`01-fastdds.md`](01-fastdds.md) | A 必须深入 | 解释消息为什么到达或不匹配，做 QoS 实验 |
| 02 | [`02-fastdds-advanced.md`](02-fastdds-advanced.md) | A 必须深入 | 按数据语义选 QoS，估算资源与延迟代价 |
| 03 | [`03-ros2.md`](03-ros2.md) | A 必须深入 | 组织节点、参数、通信、生命周期、TF 与 bag |
| 04 | [`04-sim-robot.md`](04-sim-robot.md) | A 必须深入 | 运行差速机器人仿真，验证里程计和传感器 |
| 05 | [`05-nav2.md`](05-nav2.md) | A 必须深入 | 从地图、定位、规划、控制排查目标点导航 |
| 06 | [`06-slam-frontend.md`](06-slam-frontend.md) | A 必须深入 | 实现帧间估计，识别初值、错配、退化与离群 |
| 07 | [`07-slam-backend.md`](07-slam-backend.md) | A 必须深入 | 建立位姿图，使用鲁棒核，跑通并评价一个 SLAM 系统 |
| 08 | [`08-planning.md`](08-planning.md) | A/B 分层 | 深入 Dijkstra/A*，经典理解 DWA/RRT* |
| 09 | [`09-control.md`](09-control.md) | A/B 分层 | 实现稳定 PID，理解 LQR/MPC 边界 |
| 10 | [`10-integration.md`](10-integration.md) | A 必须深入 | 接通 SLAM 建图、AMCL 定位与 Nav2 导航 |
| 11 | [`11-project.md`](11-project.md) | A 必须深入 | 交付可复现、有指标、有失败复盘的作品 |
| 12 | [`12-moveit2-optional.md`](12-moveit2-optional.md) | C 选学 | 知道机械臂规划的入口、组件与边界 |

## 贯穿附录

| 附录 | 用途 |
|---|---|
| [`appendix-engineering-practice.md`](appendix-engineering-practice.md) | 测试、日志、指标、Git、开源阅读的通用规范 |

## 阅读顺序

1. 主线按表格 01→12 顺序阅读；12 为选学，不阻塞主线交付；
2. 每章先读“工程问题”和“系统位置”，再读“核心机制”；
3. 每章实验至少做 A/B 两组，并记录指标；
4. 故障先看该章“故障诊断”，再看 [`TROUBLESHOOTING.md`](../reference/TROUBLESHOOTING.md)；
5. 每完成一阶段，按 [`LEARNING_METHOD.md`](../guides/LEARNING_METHOD.md) 留下一条可追溯结论；可以使用总日志、实验 README、Issue、PR 或周记录，不要求每日或每周固定写 notes；
6. 工程实践附录随时查阅。

## 优先级说明

- **A 必须深入**：主线核心，要求能解释、能实现、能排障、能给出量化结论；
- **B 经典够用**：掌握经典机制、常见配置/API、选型边界和一个代表性实验；不要求完整理论证明或源码级实现；
- **C 知道边界**：掌握组件职责、官方示例和一个常见失败；不要求自行实现算法，除非后续项目把它提升为 A 档。

百度 Apollo、Autoware 当前不安排学习；移动机器人主线优先级见 [`OPTIONAL_TRACKS.md`](../roadmap/OPTIONAL_TRACKS.md)。
