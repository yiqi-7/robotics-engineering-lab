# 教程 04：仿真机器人——先造一个可观察、可重复的实验对象

> 定位：算法需要对象。真机贵、慢、不可重复，所以先用仿真把“坐标、时间、传感器、接口”这四件事做对。这一章的目标不是做一个好看的机器人，而是做一个**数据可信**的机器人。

## 0. 读完能做到什么

- 用 URDF/xacro 描述一个差速车，并解释每类标签的工程作用；
- 让机器人在 Gazebo 中按 `cmd_vel` 运动，且方向、速度、里程计一致；
- 检查并证明 TF 链、时间戳、传感器参数正确；
- 保存一份可反复用于 SLAM/Nav2 的 bag；
- 判断“仿真结果不可信”是模型问题、时间问题还是传感器问题。

## 1. 工程问题：为什么必须先有可信的仿真对象

没有可信仿真时，典型困境：

- 算法在仿真里能跑，上真机就崩，因为仿真里程计是完美的；
- 地图总是歪，但不知道是 SLAM 问题还是激光外参错了；
- 同一个参数，两次运行结果不同，因为仿真时间没同步；
- 换了机器人模型，Nav2 参数全部失效，因为 footprint 和轮距变了。

核心问题：**仿真里的“真值”是你自己造的。造错了，后面所有算法验证都建立在错误基础上。**

所以这一章的验收标准不是“能跑”，而是“数据能对得上”：命令速度 vs 实际速度、里程计增量 vs 真实位移、激光点 vs 环境几何。

## 2. 系统位置

```text
/cmd_vel ──→ 差速驱动插件 ──→ 轮子关节 ──→ Gazebo 物理
                                    ↓
                              /odom + TF(odom→base_link)
激光插件 ──→ /scan（带 frame_id 和时间戳）
                            ↓
                    TF(base_link→laser) 静态
                            ↓
                    下游：SLAM / Nav2 / RViz2
```

| 项目 | 内容 |
|---|---|
| 输入 | `/cmd_vel`（线速度、角速度）、仿真世界、初始位姿 |
| 输出 | `/scan`、`/odom`、`/tf`、`/tf_static`、`/clock` |
| 内部状态 | 关节位置/速度、物理引擎状态、传感器采样相位 |
| 依赖 | URDF 正确、插件配置、`use_sim_time`、Gazebo 版本 |
| 下游 | SLAM、Nav2、rosbag |
| 失败信号 | 不动、方向反、激光位置错、TF 断、时间跳变 |

## 3. 核心机制

### 3.1 URDF 的三层模型必须分开

初学者最常见的错误是把三个模型混在一起：

| 模型 | 标签 | 作用 | 配错的后果 |
|---|---|---|---|
| 视觉 | `<visual>` | 看起来什么样 | 只影响显示，不影响物理 |
| 碰撞 | `<collision>` | 能不能穿过 | 用视觉模型做碰撞 → 计算慢或穿模 |
| 惯性 | `<inertial>` | 动力学响应 | 质量/惯量为 0 → 抖动、飞走、穿模 |

工程做法：视觉用精细 mesh，碰撞用简化几何（box/cylinder），惯性用近似值但必须 > 0。

### 3.2 差速运动学：参数的物理来源

```text
v = (v_r + v_l) / 2
ω = (v_r - v_l) / b
```

反过来，给定 `cmd_vel`：

```text
v_l = v - ω·b/2
v_r = v + ω·b/2
```

这里 `b` 是**轮距**（两轮中心距），不是车宽。工程含义：

- `b` 配大 → 同样角速度下轮速差更大 → 实际转弯更急；
- `b` 配小 → 转弯不足，里程计角度偏小；
- 轮半径配错 → 直线距离系统性偏大或偏小。

这两个参数错误会直接导致 SLAM 地图整体缩放或弯曲，而且**看起来像算法问题**。所以必须先用“走 1 米、转 90 度”验证。

### 3.3 里程计为什么不能完美

真实里程计的误差来源：

- 轮子打滑（地面摩擦、加速过猛）；
- 轮径磨损、左右不一致；
- 轮距测量误差；
- 编码器分辨率。

仿真默认是完美的。工程上应该主动加噪声：

```xml
<noise>
  <type>gaussian</type>
  <mean>0.0</mean>
  <stddev>0.01</stddev>
</noise>
```

理由：**用完美里程计调出来的 SLAM 参数，上真机一定失效**。仿真阶段就要面对漂移。

### 3.4 时间：仿真里最容易错的一件事

Gazebo 用 `/clock` 发布仿真时间。规则：

1. 所有节点必须设 `use_sim_time: true`；
2. 传感器消息时间戳来自仿真时间；
3. TF 查询用仿真时间；
4. 混用系统时间 → extrapolation error、TF 查不到、bag 时间错乱。

验证方法：

```bash
ros2 topic echo /clock --once
ros2 topic echo /scan --field header.stamp --once
```

两个时间应该同源且接近。

### 3.5 激光雷达的关键参数

| 参数 | 影响 | 配错的后果 |
|---|---|---|
| 角度范围 | 视野 | 太窄 → SLAM 退化 |
| 距离范围 | 有效探测 | 太短 → 远墙缺失；太长 → 噪声点 |
| 分辨率 | 点数 | 太低 → 匹配失败 |
| 噪声 | 真实性 | 无噪声 → 算法过拟合 |
| `frame_id` | 坐标归属 | 拼错 → 点云位置全错 |

## 4. 参数与取舍

| 参数 | 调大 | 调小 | 判断依据 |
|---|---|---|---|
| 物理步长 | 稳定，慢 | 快，可能穿透 | 实时性 vs 精度 |
| 激光点数 | 精度高，CPU 高 | 快，匹配差 | SLAM 需求 |
| 里程计噪声 | 更真实，更难调 | 更理想，易过拟合 | 目标平台 |
| 轮距 | 转弯更急 | 转弯不足 | 实测标定 |
| 更新率 | 平滑，开销大 | 省资源，控制抖 | 控制周期 |

## 5. 最小实验

### 实验 A：模型与运动方向

```bash
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.2}}"
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{angular: {z: 0.5}}"
```

观察点：前进方向对不对、左转还是右转、速度是否接近 0.2 m/s。

### 实验 B：走一米、转九十度（标定验证）

让机器人直行 5 秒（0.2 m/s），检查 `/odom` 的 x 是否约 1.0 m；原地转 π/2，检查 yaw 是否约 1.57 rad。

偏差 > 5% 说明轮径或轮距配错。**这一步必须在做 SLAM 之前完成。**

### 实验 C：TF 与传感器一致性

```bash
ros2 run tf2_tools view_frames
ros2 topic echo /scan --field header.frame_id --once
```

在 RViz2 中叠加激光与环境，检查激光是否贴合墙面。偏 5 cm 以上要查外参。

### 实验 D：故意制造失败（关键）

1. 关掉 `use_sim_time` → 观察 TF 报错；
2. 把 `base_link→laser` 的 x 改 10 cm → 观察 SLAM 建图偏移；
3. 把轮距改 20% → 观察转弯半径和里程计角度误差。

每一条都要记录“现象 + 你如何确认原因”。

### 实验 E：保存可复用 bag

```bash
ros2 bag record /scan /odom /tf /tf_static /clock -o sim_baseline
```

记录元数据：Gazebo 版本、URDF commit、参数文件、录制时长。

## 6. 故障诊断

| 现象 | 可能原因（按概率） | 验证方式 | 修复方向 |
|---|---|---|---|
| 机器人不动 | 插件未加载、话题名不符 | `topic info /cmd_vel` | 检查插件配置 |
| 方向反了 | 关节轴方向、轮子符号 | 小速度单轮测试 | 改 joint axis |
| 原地打转 | 左右轮速符号相同 | 打印轮速 | 修正差速公式 |
| 抖动/飞走 | 惯性为 0、碰撞体错误 | 看 URDF inertial | 设质量惯量 |
| 激光位置错 | 外参、frame_id | RViz 叠加 | 改 static transform |
| TF 查不到 | `use_sim_time`、发布者 | `tf2_echo` | 统一时钟 |
| 建图整体缩放 | 轮径/轮距错 | 走一米测试 | 标定 |
| 穿墙 | 碰撞体缺失 | 看 collision 标签 | 补碰撞几何 |

## 7. 指标与验收

| 指标 | 目标 |
|---|---|
| 直线 1m 误差 | < 2% |
| 90° 转角误差 | < 2° |
| 激光与墙面偏差 | < 2 cm |
| 话题频率偏差 | < 5% |
| bag 回放一致性 | 同输入同轨迹 |

验收清单：

- [ ] URDF 三层模型分离且正确；
- [ ] 走一米、转九十度误差达标；
- [ ] TF 链完整且只有一个发布者；
- [ ] 激光在 RViz 中与环境贴合；
- [ ] 里程计有噪声模型；
- [ ] 保存了带元数据的 bag；
- [ ] 完成实验 D 的三种故障。

## 8. 深度边界

**A 必须深入**：URDF 三层模型、差速运动学、轮距/轮径标定、仿真时间、TF 链、激光参数、bag 录制。

**B 经典够用**：xacro 宏复用、Gazebo 插件参数、传感器噪声模型、多传感器外参。

**C 知道边界**：物理引擎求解器细节、复杂接触模型、真实感渲染。

有了可信的仿真对象，下一章让它在已知地图里导航。

## 9. 深度自检与权威参考

深度自检：

1. 从左右轮速度和轮距推导 `v=(v_r+v_l)/2`、`ω=(v_r-v_l)/b`，再说明轮径不一致时里程计如何产生系统误差；
2. 分别破坏 URDF 的 visual、collision、inertial，预测 RViz、碰撞和物理仿真的不同表现；
3. 让 `/clock` 与 `use_sim_time` 不一致，沿 `sensor→base_link→odom` 观察时间戳如何导致 TF 失败；
4. 比较无噪声和带噪声里程计在相同路径上的漂移，把误差拆成模型误差、测量噪声和时间误差。

权威参考：

- 必读：[ROS 2 URDF tutorial](https://docs.ros.org/en/humble/Tutorials/Intermediate/URDF/URDF-Main.html)；
- 必读：[ROS 2 Gazebo simulation tutorial](https://docs.ros.org/en/humble/Tutorials/Advanced/Simulators/Gazebo/Simulation-Gazebo.html)；
- 经典基础：[Modern Robotics](https://modernrobotics.northwestern.edu/)；需要移动机器人系统背景时阅读 *Introduction to Autonomous Mobile Robots*（Siegwart、Nourbakhsh、Scaramuzza）；
- 资料总表见 [`docs/practice/DEEP_READING.md`](../practice/DEEP_READING.md)。

完成 A 档的证据应包括运动学推导、1m/90°标定数据、一个时间故障和一份带元数据的 bag。
