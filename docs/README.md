# 文档导航

`docs/` 按**用途**分目录，不再把文件平铺在一级目录下。按你当前要做的事选择入口：

| 我想…… | 去这里 |
|---|---|
| 看整体学习路线、每周计划 | [`roadmap/`](roadmap) |
| 搭环境、判断在哪台机器上跑 | [`setup/SETUP.md`](setup/SETUP.md) |
| 按阶段学一门课 | [`tutorials/`](tutorials) |
| 找练习和交付物 | [`practice/EXERCISES.md`](practice/EXERCISES.md) |
| 找权威资料和深度任务 | [`practice/DEEP_READING.md`](practice/DEEP_READING.md) |
| 深入 Fast DDS | [`fastdds/`](fastdds) |
| 离线读官方文档 | [`official/fastdds/`](official/fastdds/README.md) |
| 查术语、查故障 | [`reference/`](reference) |
| 学记录方法、写作规范、推送流程 | [`guides/`](guides) |
| 看架构决策记录 | [`decisions/`](decisions) |

---

## 目录结构

```text
docs/
├── README.md                 ← 本文件，唯一入口
├── roadmap/                  路线与计划
│   ├── ROADMAP.md            A/B/C 分层路线、阶段目标
│   ├── WEEKLY_PLAN.md        18 周执行计划
│   └── OPTIONAL_TRACKS.md    MoveIt 2 / Apollo / Autoware 分流规则
├── setup/
│   └── SETUP.md              环境、构建、Windows 与 Linux 分工
├── tutorials/                一阶段一教程（12 章 + 附录）
│   ├── README.md             教程总索引（阅读顺序、优先级）
│   └── 01-fastdds.md … 12-moveit2-optional.md
├── practice/                 练习与深读
│   ├── EXERCISES.md          按阶段编号的练习与交付物
│   └── DEEP_READING.md       A 档的权威资料与深度任务
├── fastdds/                  Fast DDS 专题
│   ├── FASTDDS_LEARNING_MAP.md  每个 A/B/C 条目去哪读、怎么练
│   └── FASTDDS_DOC_LINKS.md     官方文档直达清单
├── official/                 官方文档离线快照
│   └── fastdds/              32 页正文（Apache-2.0，附来源与抓取日期）
├── reference/                速查
│   ├── GLOSSARY.md           术语表
│   └── TROUBLESHOOTING.md    跨模块排障
├── guides/                   方法与规范
│   ├── LEARNING_METHOD.md    工程师视角的学习法、深度分层
│   ├── TUTORIAL_TEMPLATE.md  教程写作骨架
│   └── GITHUB_PUSH.md        GitHub 地址与日常推送
└── decisions/                架构决策记录（ADR）
```

## 推荐阅读顺序

1. [`roadmap/ROADMAP.md`](roadmap/ROADMAP.md) —— 先知道整体要学什么、哪些必须深入；
2. [`setup/SETUP.md`](setup/SETUP.md) —— 确认在哪台机器上做题；
3. [`tutorials/README.md`](tutorials/README.md) —— 进入具体阶段；
4. 每阶段配合 [`practice/EXERCISES.md`](practice/EXERCISES.md) 和 [`practice/DEEP_READING.md`](practice/DEEP_READING.md)；
5. 卡住时查 [`reference/TROUBLESHOOTING.md`](reference/TROUBLESHOOTING.md)。
