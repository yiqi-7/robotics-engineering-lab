# Robotics Engineering Lab：从 Fast DDS 到 SLAM 与机器人综合实践

这是一个面向机器人软件开发的长期学习仓库，依据 `26机器人学习路线-.xlsx` 的第 16 阶段以后内容整理。学习重点按工程重要性分层：关键链路深入，常用算法掌握经典实现，暂时无项目价值的内容只了解边界。

## 当前学习范围

| 范围 | 档位 | 说明 |
|---|---|---|
| Fast DDS 基础与进阶 | A：必须深入 | 发布订阅、QoS、发现、序列化、共享内存边界和 ROS 2 中间件链路 |
| ROS 2、仿真机器人、Nav2 | A：必须深入 | 可运行系统、TF2、Costmap、AMCL、行为树、规划控制插件和故障定位 |
| SLAM | A：必须深入 | 里程计、ICP/PnP、数据关联、图优化/滤波、成熟系统运行与评价；SLAM 已按你的要求从选学升为必学重点 |
| 规划与控制 | A/B：重点分层 | A*、Dijkstra、PID 深入；DWA/RRT* 和 LQR/MPC 各二选一深入，其余经典够用 |
| MoveIt 2 | C：选学 | 机械臂方向需要时再学习，不阻塞主线 |
| 百度 Apollo | 暂不安排 | 当前学习目标不需要，后续岗位或项目明确要求时再开专题 |
| Autoware | 暂不安排 | 当前学习目标不需要，后续岗位或项目明确要求时再开专题 |

## 工程化学习原则

1. 每个 A 档主题都留下可运行、可测试、可复现的代码或实验。
2. 每个知识点先放回系统中：明确输入、状态、输出、依赖、故障信号和指标。
3. 必须深入的内容做最小实现和边界测试；经典够用的内容以运行示例、配置理解和方案比较为主。
4. 每周只保留一个主交付物。时间不足时压缩扩展阅读，不跳过主线验收。
5. 每个阶段留下一条可追溯结论；每日记录和每周复盘按需使用，不要求打卡。

## 目录

完整导航见 [`docs/README.md`](docs/README.md)。`docs/` 按用途分目录：

| 目录 | 内容 |
|---|---|
| [`docs/roadmap/`](docs/roadmap) | [路线图](docs/roadmap/ROADMAP.md)、[18 周计划](docs/roadmap/WEEKLY_PLAN.md)、[选学分流](docs/roadmap/OPTIONAL_TRACKS.md) |
| [`docs/setup/`](docs/setup) | [环境、构建与平台分工](docs/setup/SETUP.md) |
| [`docs/tutorials/`](docs/tutorials) | 12 章教程与附录，入口见[教程索引](docs/tutorials/README.md) |
| [`docs/practice/`](docs/practice) | [练习清单](docs/practice/EXERCISES.md)、[深度阅读](docs/practice/DEEP_READING.md) |
| [`docs/fastdds/`](docs/fastdds) | [学习地图](docs/fastdds/FASTDDS_LEARNING_MAP.md)、[官方文档直达清单](docs/fastdds/FASTDDS_DOC_LINKS.md) |
| [`docs/official/`](docs/official) | [Fast DDS 官方文档离线快照](docs/official/fastdds/README.md)：32 页正文，可离线阅读 |
| [`docs/reference/`](docs/reference) | [术语表](docs/reference/GLOSSARY.md)、[排障手册](docs/reference/TROUBLESHOOTING.md) |
| [`docs/guides/`](docs/guides) | [学习方法](docs/guides/LEARNING_METHOD.md)、[写作模板](docs/guides/TUTORIAL_TEMPLATE.md)、[推送指南](docs/guides/GITHUB_PUSH.md) |
| [`docs/decisions/`](docs/decisions) | 架构决策记录 |

仓库其他部分：

- [`notes/`](notes)：每日/每周记录模板（按需使用）
- [`logs/learning-log.md`](logs/learning-log.md)：按日期追加的学习日志
- [`projects/capstone/README.md`](projects/capstone/README.md)：主线综合项目说明

## 快速开始

```powershell
cmake -S . -B build
cmake --build build --config Debug
.\build\Debug\fastdds_pubsub_demo.exe
.\build\Debug\cdr_idl_demo.exe
```

如果使用 Linux：

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug
cmake --build build -j
./build/fastdds_pubsub_demo
./build/cdr_idl_demo
```

当前仓库中的 `fastdds_pubsub_demo` 是不依赖 Fast DDS SDK 的消息模型练习，用于先掌握发布订阅、序列号、丢包与 QoS 思维。`cdr_idl_demo` 实现真实的 CDR 字节编码规则，可用来验证字段偏移并复现"类型不一致导致静默错位"。安装 Fast DDS 后，再按 `docs/setup/SETUP.md` 和对应阶段文档替换为真实 DDS 实验。

环境分工与限制见 [`docs/setup/SETUP.md`](docs/setup/SETUP.md)：算法 demo 在 Windows 上即可运行，真实 DDS、ROS 2、Gazebo、Nav2 和 SLAM 需要 Linux。

## GitHub 建议

```bash
git init
git add .
git commit -m "chore: initialize robotics engineering lab"
git branch -M main
git remote add origin <你的仓库地址>
git push -u origin main
```

建议在实验或阶段完成时留下一条学习记录；每阶段可建立一个 Issue 和 PR。提交示例：

```text
feat(fastdds): add reliable qos comparison
lab(slam): implement point to point icp baseline
docs(log): record experiment result
```
