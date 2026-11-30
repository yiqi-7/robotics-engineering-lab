# 04 Nav2

## A 档重点

先理解系统链路：地图/定位提供位姿，Costmap 表示可通行代价，Planner 产生路径，Controller 产生速度，行为树和生命周期管理任务。

## 工程骨架

已创建 `params.yaml` 和 `launch/nav2_bringup_template.py`。参数文件包含 AMCL、全局/局部 Costmap 和 Controller 的关键字段，具体插件和机器人启动节点需要按你选择的仿真平台补全。

## 工程验收

- [ ] 能画出 map→odom→base_link 与传感器数据流
- [ ] 能启动 AMCL 或对应定位模块
- [ ] 能发送目标点并观察规划、控制和反馈
- [ ] 能记录一次成功和一次失败导航
- [ ] 能从话题、TF、参数和日志逐步缩小故障范围
