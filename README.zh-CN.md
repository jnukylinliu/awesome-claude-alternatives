# Awesome Claude Alternatives

**[English](README.md)** · [推荐项目](CONTRIBUTING.md#中文投稿) · [查看核验日期](catalog.json)

从你正在用的 Claude 功能出发，找到可以替换的工具。每个条目都说明适用场景、切换前要检查的条件，并附原始资料。

## 从哪里开始

| 我正在做的事 | 对比选项 | 先试一次 |
| --- | --- | --- |
| 用 Claude 整理项目文件 | [对话与文档](#对话与文档) | 给两个工具同一份样例 PDF，要求给出总额和证据所在页码。 |
| 用 Claude Code 改代码 | [编程助手](#编程助手) | [迁移项目指令](guides/code.zh-CN.md)，再检查一次小改动的差异。 |
| 应用已接入 Anthropic Messages | [模型接口](#模型接口) | [迁移一个只读工具](guides/api.zh-CN.md)，核对返回的调用 ID。 |
| 自己开发的智能体要调用多个工具 | [智能体框架](#智能体框架) | [回放库存案例](guides/agents.zh-CN.md)，看数据缺失或过期时怎么处理。 |
| 数据需要留在本机 | [本地推理](#本地推理) | 断网后验证推理能否运行，再检查日志和向量化请求的去向。 |
| 想先验证再切换 | [评测工具](#评测工具) | 用相同输入和通过标准填写[对比记录表](guides/scorecard.zh-CN.md)。 |

<!-- catalog:start -->

**21 个项目**，共 6 类

## 对话与文档

| 项目 | 适用场景 | 切换前检查 | 来源 |
| --- | --- | --- | --- |
| [ChatGPT](https://chatgpt.com/) | 在项目中集中管理对话、文件和自定义指令。 | 迁移前先确认当前套餐的单项目文件数上限。 | [资料](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) |
| [Gemini](https://gemini.google.com/) | 用 Gemini 对比 Google 云端硬盘中的文档。 | 从云端硬盘附加文件需开启历史记录并连接 Workspace。 | [资料](https://support.google.com/gemini/answer/14903178) |
| [Mistral Vibe](https://chat.mistral.ai/) | 用 Mistral 的 Vibe Chat 进行多轮对话。 | 原 Le Chat 已更名。对话选 Chat，多步任务选 Work。 | [资料](https://help.mistral.ai/en/articles/682992-le-chat-is-now-vibe) |
| [Open WebUI](https://github.com/open-webui/open-webui) | 自建网页聊天界面，使用 Ollama 提供的本地模型。 | 需运行模型服务，并把网页端连接到该服务。 | [资料](https://docs.openwebui.com/) |

## 编程助手

| 项目 | 适用场景 | 切换前检查 | 来源 |
| --- | --- | --- | --- |
| [Aider](https://github.com/Aider-AI/aider) | 在终端用 DeepSeek 模型修改 Git 仓库。 | 用 `--no-auto-commits` 关闭默认自动提交。 | [资料](https://aider.chat/docs/git.html) |
| [Cline](https://github.com/cline/cline) | 在 VS Code 里使用本地编程模型。 | 需安装 Ollama 或 LM Studio，并按硬件选模型。 | [资料](https://docs.cline.bot/running-models-locally/overview) |
| [Codex CLI](https://github.com/openai/codex) | 在终端用 OpenAI 模型审查改动、编辑文件和运行测试。 | 迁移项目指令到 `AGENTS.md`，检查命令执行权限。 | [资料](https://learn.chatgpt.com/docs/codex/cli) |
| [OpenCode](https://github.com/anomalyco/opencode) | 用 Ollama 模型驱动终端编程助手。 | 启动 Ollama、下载生成模型，再从 `/models` 中选择。 | [资料](https://opencode.ai/docs/providers/) |

## 模型接口

| 项目 | 适用场景 | 切换前检查 | 来源 |
| --- | --- | --- | --- |
| [DeepSeek API](https://api-docs.deepseek.com/api/create-chat-completion/) | 保留 Messages 客户端，或改用 Chat Completions。 | 按协议选对应地址，复测工具调用和思考模式。 | [资料](https://api-docs.deepseek.com/) |
| [Gemini API](https://ai.google.dev/gemini-api/docs) | 用已有的 Chat Completions 客户端调用 Gemini。 | 迁移工具或多模态输入前先核对它支持的参数。 | [资料](https://ai.google.dev/gemini-api/docs/openai) |
| [OpenAI API](https://platform.openai.com/) | 把应用侧工具迁移到 Chat Completions。 | 转换工具调用与返回格式，跨轮次保留每个调用 ID。 | [资料](https://platform.openai.com/docs/api-reference/chat/create) |

## 智能体框架

| 项目 | 适用场景 | 切换前检查 | 来源 |
| --- | --- | --- | --- |
| [LangGraph](https://github.com/langchain-ai/langgraph) | 把多步任务组织成可设检查点的状态图。 | 需选模型接口，并为重启后要恢复的状态配置持久化存储。 | [资料](https://docs.langchain.com/oss/python/langgraph/overview) |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | 用 Python 定义带类型的工具并校验输出。 | 确认目标服务商支持所需的结构化输出格式。 | [资料](https://pydantic.dev/docs/ai/models/overview/) |
| [smolagents](https://github.com/huggingface/smolagents) | 用本地 Transformers 模型驱动工具型智能体。 | 使用代码智能体时先隔离执行环境，再开放文件权限。 | [资料](https://huggingface.co/docs/smolagents/en/reference/models) |
| [TriCall Harness](https://github.com/jnukylinliu/tricall-harness) | 用 Python 分离规划、证据评估和回答三个阶段。 | 早期 Alpha。自带适配器要求 HTTPS，规划与评估请求 JSON。 | [资料](https://github.com/jnukylinliu/tricall-harness/blob/main/src/tricall_harness/adapters/openai_compatible.py) |

## 本地推理

| 项目 | 适用场景 | 切换前检查 | 来源 |
| --- | --- | --- | --- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | 在工作站上运行 GGUF 模型并提供本地接口。 | 按可用内存选择模型大小和上下文长度。 | [资料](https://github.com/ggml-org/llama.cpp/tree/master/tools/server) |
| [Ollama](https://github.com/ollama/ollama) | 用 REST API 访问本机模型。 | 选择已下载的本地模型，并核对客户端实际请求的地址。 | [资料](https://docs.ollama.com/api/introduction) |
| [vLLM](https://github.com/vllm-project/vllm) | 部署支持并发请求的共享推理服务。 | 按所选模型核查硬件支持、对话模板和工具解析器。 | [资料](https://docs.vllm.ai/en/latest/serving/online_serving/) |

## 评测工具

| 项目 | 适用场景 | 切换前检查 | 来源 |
| --- | --- | --- | --- |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | 评估涉及工具调用的多轮任务。 | 写清通过标准，限制测试期间可执行的工具。 | [资料](https://inspect.aisi.org.uk/) |
| [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness) | 在固定基准任务上对比语言模型。 | 固定任务版本与参数，另行验证自己的业务流程。 | [资料](https://github.com/EleutherAI/lm-evaluation-harness/tree/main/docs) |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | 跨服务商重放同一套提示词和断言。 | 使用模拟数据，远程模型和模型评分器可能产生费用。 | [资料](https://www.promptfoo.dev/docs/getting-started/) |

<!-- catalog:end -->

## 收录说明

每类按项目英文名排序。每个项目都提供无需 Anthropic 账号的使用路径，部分需要另行付费或自备硬件。[目录数据](catalog.json)中的核验日期指查阅资料的日期。实际运行过的测试会单独注明。

**维护关系披露**　本目录的一位维护者也维护 [TriCall Harness](https://github.com/jnukylinliu/tricall-harness)。所有项目适用相同的收录标准。本目录独立维护，与 Anthropic 无隶属关系。

[投稿或纠错](CONTRIBUTING.md#中文投稿) · [研究政策与社区项目](docs/context.md#中文) · [日常维护](docs/maintenance.md#中文)

[版权说明](COPYRIGHT.md#中文) · 目录公开可读，暂未另行授予许可。
