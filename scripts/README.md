# 工程脚本

这里放构建、运行、评估和数据下载脚本。脚本必须：

- 明确输入和输出；
- 能在干净环境中失败并给出原因；
- 不把大数据集或 rosbag 直接提交到仓库；
- 在对应阶段 README 中给出调用方式。

当前检查脚本：

```powershell
python scripts/check_repo.py
powershell -ExecutionPolicy Bypass -File scripts/run_smoke_tests.ps1
```

`check_repo.py` 检查路线约束、教程完整性和 Markdown 链接，可在 Windows/Linux 使用。`run_smoke_tests.ps1` 在 Windows 上构建并运行 4 个 C++ 基础实验；Linux 环境下可直接使用根目录 CMake 命令。

当前 CMake 目标可以直接使用根目录的构建命令运行。ROS 2 脚本在安装 ROS 2 Humble 后按阶段补充。
