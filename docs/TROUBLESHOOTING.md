# 跨模块排障手册

遇到“系统不工作”时，不要从算法细节开始。先按照从外到内的顺序确认：环境 → 进程 → 通信 → 时间/坐标 → 数据 → 算法 → 执行器。

## 1. 环境与进程

```bash
which ros2
printenv | grep -E 'ROS|RMW'
ros2 pkg list
ros2 node list
```

确认 ROS 2 发行版、工作空间 source 顺序和 RMW 实现正确。Windows 的纯 CMake 实验与 Ubuntu 的 ROS 2 实验环境不同，不要把一套命令混用。

## 2. 通信

```bash
ros2 topic list
ros2 topic info /topic -v
ros2 topic hz /topic
ros2 service list
ros2 action list
```

重点查看 Topic 名、Type、QoS、发布频率和订阅数量。节点存在但数据为空，优先检查 Domain、QoS、Topic 和 Type。

## 3. 时间与坐标

```bash
ros2 run tf2_tools view_frames
ros2 run tf2_ros tf2_echo map base_link
```

检查仿真时间、时间戳、Frame ID、TF 方向、静态外参和重复发布。SLAM/Nav2 大多数“地图错位”问题优先从这里查。

## 4. 数据质量

查看激光范围、无效值、里程计单位、协方差、消息频率和延迟。记录一小段 rosbag 后重复播放，用固定输入隔离算法变化和实时环境变化。

## 5. 算法和参数

只改变一个参数，保存修改前后结果。每次对比至少记录一个指标：延迟、路径长度、成功率、轨迹误差、CPU 或内存。

## 6. 执行器和仿真

若规划有路径但机器人不动，确认 Controller 输出、`cmd_vel` 接收、底盘方向、速度限制和仿真插件。若机器人运动方向错误，先查坐标和轮子符号，不要先调 PID。

## 7. 故障记录模板

```text
现象：
环境/版本：
运行命令：
预期：
实际：
最小复现：
已检查：
当前假设：
下一次只改变的变量：
修复后指标：
```
