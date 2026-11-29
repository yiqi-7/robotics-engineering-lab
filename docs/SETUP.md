# 环境与构建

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
cmake --build build --config Release
```

运行：

```bash
./build/fastdds_pubsub_demo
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
