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

`check_repo.py` 检查路线约束、教程完整性和 Markdown 链接，可在 Windows/Linux 使用。`run_smoke_tests.ps1` 在 Windows 上构建并运行 5 个 C++ 基础实验；Linux 环境下可直接使用根目录 CMake 命令。

## 抓取官方文档（离线阅读）

```bash
python scripts/fetch_official_docs.py                                  # 抓全部
python scripts/fetch_official_docs.py --only fastdds/dds_layer/core/status
```

把 Fast DDS 官方文档的**讲解页**抓成本地 Markdown，输出到 `docs/official/fastdds/`，目录结构镜像官网路径。

- 页面清单从官网 `searchindex.js` 自动发现，新增文档无需手工登记；
- **排除 API 参考**（`api_reference/`、`python_api_reference/`）以及发布说明、容器部署页；
- 只提取正文，丢弃导航；已镜像页面之间的链接改成相对 `.md`，图片下载到 `assets/`，其余保持官网地址；
- 每页写入来源 URL、抓取日期和许可说明。

**内容版权归原作者所有（Fast DDS 文档为 Apache-2.0）**，快照仅供离线阅读，以官网为准；不镜像版权受限的 OMG 规范原文。

依赖：Python 3 + `beautifulsoup4`，以及可用的 `curl`。

当前 CMake 目标可以直接使用根目录的构建命令运行。ROS 2 脚本在安装 ROS 2 Humble 后按阶段补充。
