# Contributing

[English directory](README.md) · [中文目录](README.zh-CN.md) · [中文投稿](#中文投稿)

Know a better way to move a workflow? Open a project suggestion or correction in Issues. A user report in either language is welcome. Please remove private data and credentials from examples.

## What qualifies

- Identify a specific task a Claude user can perform without an Anthropic account. Tools that optionally support Claude are eligible.
- Link to an official project and a primary source supporting the proposed use. Describe one meaningful prerequisite or difference.
- Disclose whether you maintain, work for, or receive compensation from the project. Self-submissions use the same criteria. No paid placement, referral links or minimum star count.
- Keep comparisons reproducible. Label documentation checks, scripted tests and live runs separately. Disclose versions, dates, inputs and settings for live claims.

## Send a pull request

1. Edit [catalog.json](catalog.json). Use one existing category and one entry per project. Copy a neighboring record. The two strings under each language describe a task and a check. Record the actual source review date as `YYYY-MM-DD`.
2. With Python 3.10+ run the commands below from the repository root. Only the standard library is needed.
3. Commit the catalog and both README changes together. Edit prose outside the catalog markers directly. Link evidence and disclose your connection in the PR.

```sh
python scripts/catalog.py
python scripts/catalog.py --check
git diff --stat
```

## 中文投稿

可以用中文或英文提交 Issue，无需先写代码。请删去密钥和个人数据。

- 指明项目能接替 Claude 的哪项任务，给出一条无需 Anthropic 账号的使用路径。可选支持 Claude 的工具也可以收录。
- 提供项目官网或仓库、功能的一手资料和一个具体的迁移条件。请说明自己与项目有无维护、雇佣或商业关系。欢迎自荐，统一审核，无最低 Star 限制，不接受付费排名和返利链接。
- 区分查阅文档、脚本测试和真实模型调用。性能结论需附版本、日期、输入和测试设置。

提交 PR 时，在 [catalog.json](catalog.json) 对应分类复制一个条目。每个语言字段依次填写用途和切换前的检查项，日期填写实际核验日。用 Python 3.10+ 在仓库根目录运行上面的命令，将数据和两份首页的变化一起提交。自动生成区以外的说明文字可以直接编辑。

## Copyright / 版权

Read the [copyright notice](COPYRIGHT.md) before submitting. Share only material you have permission to publish here. You can suggest a correction by linking to an official source without copying its text.

投稿前请阅读[版权说明](COPYRIGHT.md#中文)，只提交有权在此发布的内容。纠错时可以直接提供原始链接，无需复制原文。
