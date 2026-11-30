# GitHub 上传说明

本仓库已连接到：

```text
https://github.com/yiqi-7/robotics-engineering-lab
```

本地分支：

```text
main
```

远端：

```text
origin  https://github.com/yiqi-7/robotics-engineering-lab.git
```

## 以后如何上传

### 1. 日常提交并推送

在仓库目录执行：

```powershell
git status
git add .
git commit -m "docs: update weekly learning log"
git push
```

如果当前分支还没有绑定远端，用：

```powershell
git push -u origin main
```

### 2. 推送前检查

建议先跑：

```powershell
python .\scripts\check_repo.py
.\scripts\run_smoke_tests.ps1
```

两项都通过再提交。

### 3. 查看状态

```powershell
git status
git log --oneline -5
git remote -v
```

### 4. 关于认证

不要把 GitHub Token 写进：

- 代码；
- Markdown 文档；
- `README.md`；
- Git remote URL；
- 提交信息；
- 任何会上传的文件。

如果本机已经登录 Git Credential Manager，正常执行 `git push` 即可。若需要临时使用 Personal Access Token，只在命令行临时输入，推送完成后把远端 URL 恢复成不含 Token 的形式。

本次推送使用的 token 曾直接出现在对话中，建议在 GitHub 设置中轮换或删除该 token，再生成新的 token 供本机凭据管理器使用。

## 仓库文件建议

- 大文件、rosbag、编译产物不要提交；
- `.gitignore` 已忽略 `build/`、日志、bag、数据库和常见编译文件；
- 实验结果优先保存小体积指标表、命令、版本和结论。
