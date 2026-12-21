# Maintaining the directory

[Directory](../README.md) · [中文](#中文)

## A weekly review

1. Check corrections and proposed additions. Start with broken paths or claims that affect data handling, costs or permissions.
2. Run `python scripts/catalog.py --check --oldest 3`. Open the three sources it lists. Confirm a non-Anthropic route, the task and the caveat. Set `checked` only after reviewing the source. Flag inaccessible pages for a retry.
3. Update both languages in [catalog.json](../catalog.json). Regenerate and verify with the commands below. Read the diff on both pages.
4. Submit a small PR with a source and date. Remove a discontinued service when no working path remains. Record the reason and replacement in the PR. A week with no changes needs no commit.

```sh
python scripts/catalog.py
python scripts/catalog.py --check
python -m unittest discover -s tests -v
git diff --check
git diff -- README.md README.zh-CN.md
```

Checks run offline on pushes and pull requests. They validate catalog structure, duplicate entries, table drift, JSON examples and local links. A maintainer still reviews external sources. Never run a contributor’s code with publishing credentials.

## 中文

[返回中文目录](../README.zh-CN.md)

建议每周抽一次时间检查，和 TriCall 的开发更新分开提交。

1. 优先处理报错、失效链接，以及影响数据、费用和权限的描述。
2. 在仓库根目录运行 `python scripts/catalog.py --check --oldest 3`，打开列出的三条一手资料，核实无需 Anthropic 的用法、适用场景和限制。核对后再改日期，暂时打不开的资料留待复查。
3. 更新 [catalog.json](../catalog.json) 的双语字段，运行上面的生成、验证和测试命令，检查两份首页的差异。
4. 建一个小 PR，附资料和日期。产品停止服务且无可用路径时，在 PR 中说明移除原因和替代项。当周没有实际变动就不必提交。

推送和 PR 会触发离线检查，覆盖字段、重复项、双语表格同步、JSON 示例和站内链接。外部资料仍需人工复核。不要在带有发布凭据的环境里运行投稿者的代码。
