# 深度阅读与权威参考

这份清单回答一个问题：当教程标为 **A 必须深入** 时，应该继续读什么、推导什么、做什么实验，才能从“会用”走到“能解释和排障”。

## 深度判据

A 档主题至少要同时满足四件事：

1. **能推导**：能从模型或协议规则解释关键公式、约束和边界；
2. **能实现**：能写出缩小后的最小版本，而不是只会调用 API；
3. **能排障**：能根据失败信号把问题定位到输入、状态、依赖或输出链路；
4. **能验收**：能用延迟、误差、成功率、资源占用或复现一致性给出数字。

网络资料优先使用项目官方文档、标准组织、作者主页和论文原文。博客只用于寻找线索，不作为结论依据。书籍中的推导要和仓库实验对应起来：每读完一个主题，至少留下一个公式推导、一组边界测试或一条失败复盘。

## 阶段 01：Fast DDS 通信基础

- **必读官方**：[Fast DDS Documentation](https://fast-dds.docs.eprosima.com/en/latest/)，重点看 DDS Layer、QoS、发现和数据写入路径。
- **必读规范**：[OMG DDS 1.4 Specification](https://www.omg.org/spec/DDS/1.4/)，用于核对 QoS 请求/提供兼容性、实体状态和发现语义。
- **逐条学习地图**：[`FASTDDS_LEARNING_MAP.md`](../fastdds/FASTDDS_LEARNING_MAP.md) 给出 A/B/C 每个条目的具体页面、实验和验收清单；只想点链接看 [`FASTDDS_DOC_LINKS.md`](../fastdds/FASTDDS_DOC_LINKS.md)。
- **深度任务**：解释 Domain/Topic/Type/QoS 为什么是匹配条件；区分“端点未匹配”和“已匹配但缓存/传输丢样本”；用发送频率与最长卡顿时间推导 history depth；手算 CDR 字段偏移并复现 Type 不一致的静默错位。
- [回到教程 01](../tutorials/01-fastdds.md)

## 阶段 02：Fast DDS 工程进阶

- **必读官方**：[Fast DDS Documentation](https://fast-dds.docs.eprosima.com/en/latest/) 的 QoS、RTPS、Transports、Discovery、Data-sharing 和 XML 配置章节。
- **必读官方**：[ROS 2 DDS tuning](https://docs.ros.org/en/humble/How-To-Guides/DDS-tuning.html) 与 [multiple RMW implementations](https://docs.ros.org/en/humble/How-To-Guides/Working-with-multiple-RMW-implementations.html)。
- **规范边界**：需要查看 RTPS wire protocol 时，从 [OMG Specifications](https://www.omg.org/spec/) 进入对应版本，不把实现细节误当成 ROS 2 保证。
- **深度任务**：用 p50/p99 延迟、丢包数、内存峰值比较 RELIABLE/BEST_EFFORT；证明 KEEP_ALL 必须配资源上限；验证共享内存失效时是否回退到 UDP。
- [回到教程 02](../tutorials/02-fastdds-advanced.md)

## 阶段 03：ROS 2 接入

- **必读官方**：[ROS 2 Humble Tutorials](https://docs.ros.org/en/humble/Tutorials.html) 和 [ROS 2 Concepts](https://docs.ros.org/en/humble/Concepts.html)，重点看 executors、callback groups、lifecycle、QoS、launch 和 rosbag2。
- **必读官方**：[TF2 Tutorials](https://docs.ros.org/en/humble/Tutorials/Intermediate/Tf2/Tf2-Main.html) 与 [rosbag2 QoS override](https://docs.ros.org/en/humble/How-To-Guides/Overriding-QoS-Policies-For-Recording-And-Playback.html)。
- **经典够用**：可用 *Robotics, Vision and Control*（Peter Corke, Springer）补充机器人软件系统中的坐标、时间和控制闭环直觉。
- **深度任务**：构造一个单线程 executor 中的回调阻塞案例；说明 Action 的取消/反馈语义；用同一 bag 验证参数、QoS 和时间源变化如何影响复现。
- [回到教程 03](../tutorials/03-ros2.md)

## 阶段 04：仿真机器人基础

- **必读官方**：[URDF tutorial](https://docs.ros.org/en/humble/Tutorials/Intermediate/URDF/URDF-Main.html) 与 [Gazebo simulation tutorial](https://docs.ros.org/en/humble/Tutorials/Advanced/Simulators/Gazebo/Simulation-Gazebo.html)。
- **必读基础**：[Modern Robotics 配套课程](https://modernrobotics.northwestern.edu/)，重点看刚体变换、移动机器人运动学和坐标约定。
- **经典够用**：*Introduction to Autonomous Mobile Robots*（Siegwart, Nourbakhsh, Scaramuzza, MIT Press），用于差速底盘、里程计和传感器模型的系统理解。
- **深度任务**：从左右轮速度推导 `v=(v_r+v_l)/2` 与 `ω=(v_r-v_l)/b`；验证轮距、轮径、惯性、collision 和仿真时间任一错误如何改变 `/odom` 或 TF。
- [回到教程 04](../tutorials/04-sim-robot.md)

## 阶段 05：Nav2 架构与导航

- **必读官方**：[Nav2 Documentation](https://docs.nav2.org/)，重点看 Costmap、AMCL、Planner/Controller、Behavior Tree 和 Lifecycle。
- **必读官方**：[TF2 Tutorials](https://docs.ros.org/en/humble/Tutorials/Intermediate/Tf2/Tf2-Main.html)，重点看时间戳、缓存、外推和 MessageFilter。
- **必读经典**：*Probabilistic Robotics*（Thrun, Burgard, Fox, MIT Press），重点读粒子滤波定位、运动模型和观测模型。
- **深度任务**：解释 footprint、inflation radius 和 obstacle layer 的关系；追踪一次行为树失败返回路径；说明 AMCL 发散是传感器、地图、初始位姿还是 TF 问题。
- [回到教程 05](../tutorials/05-nav2.md)

## 阶段 06：SLAM 前端

- **必读官方**：[GTSAM Tutorials](https://gtsam.org/tutorials/)，用于理解前端约束、因子、初值和协方差如何进入后端。
- **必读经典**：[Computer Vision: Algorithms and Applications](https://szeliski.org/Book/)（Richard Szeliski），重点读特征匹配、PnP、多视图几何和鲁棒估计。
- **必读经典**：*Probabilistic Robotics*（Thrun, Burgard, Fox, MIT Press），重点读观测模型、里程计模型和数据关联。
- **深度任务**：推导 ICP 去质心后的 SVD 解；构造 PnP 共面/共线退化；用匹配残差、内点比例和协方差判断“应接受还是拒绝”一次位姿估计。
- [回到教程 06](../tutorials/06-slam-frontend.md)

## 阶段 07：SLAM 后端与工程实现

- **必读官方**：[GTSAM Documentation and Tutorials](https://gtsam.org/)，重点看 factor graph、pose graph、smoothing、IMU preintegration 和 iSAM2 边界。
- **选读工具文档**：[Ceres Solver documentation](https://ceres-solver.readthedocs.io/en/latest/)，需要使用 Ceres 时再看非线性最小二乘、Loss function 和参数化。
- **必读经典**：*State Estimation for Robotics*（Timothy D. Barfoot, Cambridge University Press），重点读 SE(3)、协方差传播、EKF/因子图关系和可观性。
- **成熟系统三选一**：Cartographer、ORB-SLAM3、[LIO-SAM](https://arxiv.org/abs/2007.00258) 选一个跑通并读主流程；其余只写传感器、前端、后端、回环、线程和适用场景，不要求源码级阅读。
- **深度任务**：推导二维位姿图残差与雅可比；解释信息矩阵为何是协方差的逆；比较滤波、全局位姿图和滑窗优化的状态边界；用错误回环实验验证鲁棒核的影响。
- [回到教程 07](../tutorials/07-slam-backend.md)

## 阶段 08：规划算法

- **必读理论**：[Planning Algorithms](https://planning.cs.uiuc.edu/)（Steven M. LaValle），重点读图搜索、采样规划、完备性和最优性。
- **必读基础**：[Modern Robotics 配套课程](https://modernrobotics.northwestern.edu/)，重点看构型空间、约束和移动机器人规划。
- **工程对照**：[Nav2 Documentation](https://docs.nav2.org/)，把 A*/Dijkstra 的算法输出和 Planner 插件的输入输出对应起来。
- **A 档深度任务**：解释启发式的可采纳性/一致性、八邻域对角穿越和 A* 最优性，并完成边界测试。
- **B 档深度任务（二选一）**：选择 DWA 或 RRT* 做一个代表性实验；另一个算法只写输入、代价/采样思想、适用场景和一个结构性失败，不要求完整证明或源码实现。
- [回到教程 08](../tutorials/08-planning.md)

## 阶段 09：控制算法

- **必读基础**：[Modern Robotics 配套课程](https://modernrobotics.northwestern.edu/)，重点看轨迹生成、PID、状态反馈和 LQR。
- **经典教材**：*Feedback Control of Dynamic Systems*（Franklin, Powell, Emami-Naeini）；用于离散控制、稳定性、采样和延迟分析。
- **工程基础**：*Robotics, Vision and Control*（Peter Corke, Springer），用于把控制模型放回移动机器人和传感器闭环。
- **A 档深度任务**：写出离散 PID 的实际 `dt` 版本，处理积分和输出饱和，并用一次延迟/周期故障解释振荡。
- **B 档深度任务（二选一）**：选择 LQR 或 MPC 做一个小仿真；另一个算法只说明模型、输入/状态、代价或约束和适用边界，不要求完整推导或实现优化器。
- [回到教程 09](../tutorials/09-control.md)

## 阶段 10：SLAM + Nav2 集成

- **必读官方**：[Nav2 Documentation](https://docs.nav2.org/)，重点看 Getting Started、SLAM integration、Lifecycle、地图和定位链路。
- **必读官方**：[ROS 2 launch for large projects](https://docs.ros.org/en/humble/Tutorials/Intermediate/Launch/Using-ROS2-Launch-For-Large-Projects.html)。
- **复现工具**：[rosbag2 QoS override](https://docs.ros.org/en/humble/How-To-Guides/Overriding-QoS-Policies-For-Recording-And-Playback.html)，用于把集成故障固定为可重复输入。
- **深度任务**：画出建图、保存地图、AMCL 定位和 Nav2 导航四种模式的 TF 发布者矩阵；证明同一时刻只能有一个 `map→odom` 发布者；记录 5 个目标点的成功率、耗时和失败归因。
- [回到教程 10](../tutorials/10-integration.md)

## 阶段 11：综合项目

- **必读官方**：[Nav2 Documentation](https://docs.nav2.org/) 与 [ROS 2 large-project launch tutorial](https://docs.ros.org/en/humble/Tutorials/Intermediate/Launch/Using-ROS2-Launch-For-Large-Projects.html)。
- **工程方法**：沿用前面阶段的实验记录、版本锁定、指标基线和失败复盘，不再添加新的算法主线。
- **深度任务**：让新终端只依据 README 完成冷启动；进行至少 3 轮、每轮 5 个目标点的统计；记录一个可控失败并完整写出“现象→证据→根因→修复→回归测试”。
- [回到教程 11](../tutorials/11-project.md)

## 阶段 12：MoveIt 2 选学

- **选读官方**：[MoveIt 2 Humble Documentation](https://moveit.picknik.ai/humble/index.html)，只看 URDF/SRDF、Planning Scene、MoveGroup、规划器插件和控制器接口的职责边界。
- **选读基础**：[Modern Robotics](https://modernrobotics.northwestern.edu/)，只补机械臂运动学和构型空间概念。
- **C 档停止线**：跑通一个官方示例，能区分规划失败与执行失败，记录一个常见故障即可；不要求算法实现、源码阅读或完整 Pick & Place。
- [回到教程 12](../tutorials/12-moveit2-optional.md)

## 贯穿附录

- **工程实践**：把测试、日志、指标、Git 提交和可复现环境当作所有阶段的公共依赖。
- **建议阅读**：先读本仓库的 [`LEARNING_METHOD.md`](../guides/LEARNING_METHOD.md)，再按每章的参考资料和自检问题推进。
- [回到工程实践附录](../tutorials/appendix-engineering-practice.md)

## 使用方式

每条任务都应留下与档位匹配的证据：A 档保留推导、最小实现、边界实验和量化验收；B 档保留经典机制、选型说明和一个代表性实验；C/选学保留官方示例、组件边界和一个常见故障记录。没有证据的“看过资料”不算完成对应档位学习。
