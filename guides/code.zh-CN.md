# 把一个 Claude Code 任务迁移到另一款编程助手

[返回目录](../README.zh-CN.md) · [English](code.md)

从五分钟内能检查完的小改动开始。使用干净分支或可丢弃的副本，并确认项目内容允许交给所选服务商。

## 迁移项目规则

1. 查看适用于当前目录的 [Claude Code 指令](https://code.claude.com/docs/en/memory)，保留测试命令、目录约定与代码规范。个人信息、密钥和本机专属配置应留在版本库之外。
2. 把通用规则合并到 [OpenCode](https://opencode.ai/docs/instructions/) 或 [Codex CLI](https://developers.openai.com/codex/guides/agents-md/) 读取的 `AGENTS.md`。先读已有内容，再检查子目录中是否有冲突规则。
3. 明确选择一个非 Anthropic 模型。使用 OpenCode 时可核对[服务商配置](https://opencode.ai/docs/providers/)。在新客户端重新检查命令权限、联网设置、钩子和工具服务。指令文件本身无法强制隔离权限。

## 用本目录试一次

在新分支打开本仓库，向目标编程助手提出一个具体要求。

> 在 Aider 的中文条目中说明，关闭自动提交后可以先审查修改。请改目录数据，重新生成两份表格并运行离线检查。不要安装软件、提交或推送。

自己检查结果。

```sh
python scripts/catalog.py --check
git status --short
git diff --stat
git diff -- catalog.json README.zh-CN.md
```

预期只有目录数据里的一个中文单元格和中文首页对应行发生变化，英文表格保持原样。若助手改了权限、安装了依赖或动了无关文件，先解决这些问题，再迁移复杂任务。试跑通过前保留原有工具和配置。
