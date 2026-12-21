# Move one Claude Code task to another coding agent

[Directory](../README.md) · [简体中文](code.zh-CN.md)

Pick one project and one change you can inspect in five minutes. Use a clean branch or a disposable copy. Start with a small repository you may share with the selected provider.

## Carry the project rules over

1. Read the applicable [Claude Code instructions](https://code.claude.com/docs/en/memory). Keep test commands, paths and conventions. Leave personal information, tokens and machine-specific setup out of version control.
2. Put the common instructions in `AGENTS.md` for [OpenCode](https://opencode.ai/docs/instructions/) or [Codex CLI](https://developers.openai.com/codex/guides/agents-md/). Merge with existing rules. Check for conflicting instructions in child directories.
3. Select a non-Anthropic model explicitly. If using OpenCode, verify the model in [provider settings](https://opencode.ai/docs/providers/). Recheck shell permissions, network access, hooks and tool servers in the new client. Text instructions alone cannot enforce a permission boundary.

## Rehearse on this directory

Use a new branch with this repository as the workspace. In the target client, ask for the following change.

> In the Chinese Aider entry, explain that disabling automatic commits allows review first. Change the catalog, regenerate both tables and run the offline check. Do not install software, commit or push anything.

Review the result yourself.

```sh
python scripts/catalog.py --check
git status --short
git diff --stat
git diff -- catalog.json README.zh-CN.md
```

Expect a change to one Chinese cell in the catalog and its matching row in the Chinese README. The English table should stay unchanged. If the agent changed permissions, installed dependencies or edited unrelated files, resolve that before trying a larger task. Keep the original setup available until the rehearsal passes.
