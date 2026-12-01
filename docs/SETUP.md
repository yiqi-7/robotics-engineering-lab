# 环境与构建

## 环境分工：Windows 和 Linux 各跑什么

结论先说：**算法 demo 在 Windows 上够用；真实 DDS、ROS 2、Gazebo、Nav2、SLAM 必须在 Linux 上跑。**

| 实验 | 在哪跑 | 原因 |
|---|---|---|
| `fastdds_pubsub_demo` | Windows 或 Linux | 纯 C++17，无外部依赖 |
| `cdr_idl_demo` | Windows 或 Linux | 纯 C++17，自己实现 CDR 规则，不需要 SDK |
| `astar_grid_demo` / `pid_demo` / `icp_1d_demo` | Windows 或 Linux | 纯 C++17 |
| 真实 Fast DDS 发布订阅 | **Linux** | Windows 本机未安装 Fast DDS SDK |
| ROS 2 / TF2 / rosbag | **Linux** | ROS 2 Humble 主线平台 |
| Gazebo 仿真 | **Linux** | 图形与驱动在 Linux 上更完整 |
| Nav2 / SLAM / MoveIt 2 | **Linux** | 依赖 ROS 2 生态 |

### Windows 已具备的条件

- CMake 与 MSVC 可用；
- 5 个不依赖 SDK 的 C++ demo 均已编译并通过冒烟测试；
- **不需要**为了跑这些 demo 去装 Fast DDS。

### Windows 缺少的条件

- 没有安装 Fast DDS（PATH、注册表、vcpkg、Python 包均未检测到）；
- 没有 WSL 发行版，没有 Docker；
- 因此**真实 DDS 通信实验在 Windows 上无法直接进行**。

想在 Windows 上做真实 DDS 实验，需要从 [官方仓库](https://github.com/eProsima/Fast-DDS) 安装 SDK 并自行编译示例。除非你明确要长期在 Windows 上开发，否则**不建议重复装一遍**，直接用 Linux 虚拟机更省事。

### Linux 虚拟机注意事项

当前 `E:\Ubuntu22` 是 VMware 上的 Ubuntu 22.04，配置为 4 vCPU / 4GB 内存 / NAT 网络。用它之前注意：

1. **内存偏小**：4GB 跑 Gazebo + Nav2 + RViz 会吃紧，建议调到 8GB；
2. **图形性能有限**：VMware 的 OpenGL 能力弱于物理机，Gazebo 可能出现掉帧，这是环境限制不是代码问题；
3. **NAT 网络**：同一台虚拟机内部的 pub/sub 不受影响；跨机器 DDS 发现需要改成桥接或配置 `initialPeers`；
4. **ROS 2 是否已安装需要确认**：虚拟机默认自带 Fast DDS 的前提是装过 ROS 2 Humble。

进入虚拟机后先执行下面三条确认环境，再决定是否需要安装：

```bash
ls /opt/ros/            # 看有没有 humble/jazzy
source /opt/ros/humble/setup.bash
ros2 doctor --report | grep -A3 -i rmw
ls /opt/ros/humble/lib/libfastdds*.so
```

> 说明：本仓库的 `fastdds_pubsub_demo` 和 `cdr_idl_demo` 都**不是**真实 DDS 通信，它们只验证消息模型和字节布局。真实通信能力必须用官方示例验证。

## 推荐环境

主线默认使用 Ubuntu 22.04 + ROS 2 Humble + C++17。Windows 可以先完成不依赖 ROS 2 的 C++ 实验，再通过 WSL2 或 Ubuntu 机器完成 ROS 2、Nav2、SLAM 实验。

建议工具：

- GCC 11+ 或 Clang 14+；CMake 3.20+
- Git、GDB、clang-format、（可选）Docker
- ROS 2 Humble、Gazebo、RViz2、rosbag2
- Eigen、OpenCV、PCL、Ceres 或 g2o/GTSAM（按阶段安装）
- Fast DDS 源码与官方文档

## 构建基础实验

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug
cmake --build build -j
```

Windows Visual Studio：

```powershell
cmake -S . -B build
cmake --build build --config Debug
```

运行：

```bash
./build/fastdds_pubsub_demo
./build/cdr_idl_demo
./build/astar_grid_demo
./build/pid_demo
./build/icp_1d_demo
```

## ROS 2 阶段

从 Ubuntu 22.04 开始安装 ROS 2 Humble，随后建立工作空间：

```bash
mkdir -p ~/robot_ws/src
cd ~/robot_ws
colcon build --symlink-install
source install/setup.bash
```

每个 ROS 2 实验都应记录：发行版、依赖版本、启动命令、终端输出、RViz/Gazebo 截图或数据文件位置。

## Fast DDS 阶段

先完成本仓库中的消息模型练习，再安装 Fast DDS 并运行官方 HelloWorld / Shapes 示例。真实 Fast DDS 实验的版本、安装方式和 API 以官方仓库为准：

- <https://github.com/eProsima/Fast-DDS>
- <https://fast-dds.docs.eprosima.com/>

不要把第三方源码整体复制进本仓库；使用外部依赖、链接方式和版本号记录即可。
