# 02 ROS 2 接入

本阶段只补足 Nav2 和 SLAM 所需的 ROS 2 工程能力：rclcpp、话题/服务/动作、参数、launch、colcon、rosbag2、TF2、时间戳和 QoS。

## 工程骨架

已创建 `robot_intro_pkg` ROS 2 包骨架，包含 Topic 示例源文件、参数模板和 launch 模板。源文件故意保留 TODO，需要在 Ubuntu 22.04 + ROS 2 Humble 环境完成并实现 `docs/practice/EXERCISES.md` 中阶段 03 的 03-R1~03-R7 练习。

## 工程验收

- [ ] 能创建并构建一个 ROS 2 C++ 包
- [ ] 能用 launch 启动节点和参数
- [ ] 能录制、播放和检查一份 bag
- [ ] 能用 `tf2_tools` 或 RViz2 检查 TF 树
- [ ] 能说明 ROS 2 QoS 与 Fast DDS QoS 的映射关系
