# GitHub 端到端演示仓库

本仓库由 WorkBuddy 在本地创建并推送，用于演示完整的 GitHub 工作流：

本地初始化 → 编写代码 → 提交（commit）→ 创建远端仓库 → 推送（push）→ 在线查看。

## 项目内容

一个极简的命令行待办清单工具 `todo.py`，不依赖任何第三方库，Python 3 环境可直接运行。

```bash
python todo.py add "学习 GitHub 基本操作"
python todo.py list
python todo.py done 1
python todo.py list
```

数据保存在同目录的 `todos.json` 中。

## 命令说明

| 命令 | 作用 |
| --- | --- |
| `add <内容>` | 新增一条待办 |
| `list` | 列出全部待办及状态 |
| `done <编号>` | 将指定编号标记为已完成 |
| `rm <编号>` | 删除指定编号 |

## 提交记录

- 初始提交：项目骨架与待办工具主体
- 第二次提交：补充使用说明与忽略规则

---

此仓库仅用于流程演示。
