# Awesome Claude Alternatives

**[简体中文](README.zh-CN.md)** · [Suggest a project](CONTRIBUTING.md) · [Review dates](catalog.json)

Find a replacement for the part of Claude you use. Each entry pairs a task with a migration check and links to the original documentation.

## Where to start

| My workflow | Compare | Try first |
| --- | --- | --- |
| I work with project files in Claude. | [Chat](#chat) | Give two tools the same sample PDF. Ask for the total and the page that supports it. |
| I use Claude Code in a repository. | [Coding agents](#coding-agents) | [Move your project instructions](guides/code.md) and review one small diff. |
| My app calls Anthropic Messages. | [Model APIs](#model-apis) | [Port a read-only tool](guides/api.md) and verify the returned call ID. |
| My agent calls several tools. | [Agent frameworks](#agent-frameworks) | [Replay an inventory task](guides/agents.md) with missing or stale evidence. |
| My data must stay on my machine. | [Local inference](#local-inference) | Check that requests, logs and embeddings stay local with the network disconnected. |
| I need evidence before switching. | [Evaluation](#evaluation) | [Record a comparison](guides/scorecard.md) using the same inputs and pass criteria. |

<!-- catalog:start -->

**21 projects** across 6 categories

## Chat

| Project | Use it for | Check before switching | Source |
| --- | --- | --- | --- |
| [ChatGPT](https://chatgpt.com/) | Keep chats, files and instructions together in a ChatGPT Project. | Check your plan’s file limit before moving project materials. | [Ref](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) |
| [Gemini](https://gemini.google.com/) | Ask Gemini to compare documents from Google Drive. | Drive attachments require history and a Google Workspace connection. | [Ref](https://support.google.com/gemini/answer/14903178) |
| [Mistral Vibe](https://chat.mistral.ai/) | Use Mistral’s Vibe Chat for back-and-forth conversations. | Le Chat is now Vibe. Select Chat for dialogue or Work for multi-step tasks. | [Ref](https://help.mistral.ai/en/articles/682992-le-chat-is-now-vibe) |
| [Open WebUI](https://github.com/open-webui/open-webui) | Host a browser chat interface for local models served by Ollama. | Run the model server and connect it to your WebUI instance. | [Ref](https://docs.openwebui.com/) |

## Coding agents

| Project | Use it for | Check before switching | Source |
| --- | --- | --- | --- |
| [Aider](https://github.com/Aider-AI/aider) | Edit a Git repository from the terminal with a DeepSeek model. | Aider commits edits by default. Use `--no-auto-commits` to review changes before committing. | [Ref](https://aider.chat/docs/git.html) |
| [Cline](https://github.com/cline/cline) | Use a local coding model in VS Code with Cline. | Install Ollama or LM Studio and pick a model that fits your hardware. | [Ref](https://docs.cline.bot/running-models-locally/overview) |
| [Codex CLI](https://github.com/openai/codex) | Review diffs, edit files and run tests with OpenAI models in the terminal. | Move repository instructions into `AGENTS.md` and review command permissions with `/permissions`. | [Ref](https://learn.chatgpt.com/docs/codex/cli) |
| [OpenCode](https://github.com/anomalyco/opencode) | Use a terminal coding agent with an Ollama model. | Start Ollama, pull a generation model and select it in `/models`. | [Ref](https://opencode.ai/docs/providers/) |

## Model APIs

| Project | Use it for | Check before switching | Source |
| --- | --- | --- | --- |
| [DeepSeek API](https://api-docs.deepseek.com/api/create-chat-completion/) | Keep a Messages client or move to Chat Completions. | Use the endpoint for the right protocol. Retest tool calls and reasoning settings. | [Ref](https://api-docs.deepseek.com/) |
| [Gemini API](https://ai.google.dev/gemini-api/docs) | Reuse a Chat Completions client with Gemini. | Check the supported parameters before moving tools or multimodal inputs. | [Ref](https://ai.google.dev/gemini-api/docs/openai) |
| [OpenAI API](https://platform.openai.com/) | Port client-side tools to Chat Completions. | Translate tool calls and results. Preserve each call ID across turns. | [Ref](https://platform.openai.com/docs/api-reference/chat/create) |

## Agent frameworks

| Project | Use it for | Check before switching | Source |
| --- | --- | --- | --- |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Model a multi-step workflow as a graph with checkpoints. | Choose a model integration and a store for state that must survive restarts. | [Ref](https://docs.langchain.com/oss/python/langgraph/overview) |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | Build Python agents around typed tools and validated results. | Check the selected provider’s support for the requested output schema. | [Ref](https://pydantic.dev/docs/ai/models/overview/) |
| [smolagents](https://github.com/huggingface/smolagents) | Run tool-using agents with a local Transformers model. | Isolate generated code before giving a code agent access to real files. | [Ref](https://huggingface.co/docs/smolagents/en/reference/models) |
| [TriCall Harness](https://github.com/jnukylinliu/tricall-harness) | Separate planning, evidence checks and answers in Python. | Early alpha. The bundled Chat Completions adapter requires HTTPS and requests JSON for planning and evaluation. | [Ref](https://github.com/jnukylinliu/tricall-harness/blob/main/src/tricall_harness/adapters/openai_compatible.py) |

## Local inference

| Project | Use it for | Check before switching | Source |
| --- | --- | --- | --- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Run a GGUF model on a workstation and serve it locally. | Match the model size and context length to available memory. | [Ref](https://github.com/ggml-org/llama.cpp/tree/master/tools/server) |
| [Ollama](https://github.com/ollama/ollama) | Expose a local model through a REST API. | Pick a downloaded local model and check which endpoint your client uses. | [Ref](https://docs.ollama.com/api/introduction) |
| [vLLM](https://github.com/vllm-project/vllm) | Serve a shared model for concurrent requests. | Check accelerator support, chat template and tool parser for your chosen model. | [Ref](https://docs.vllm.ai/en/latest/serving/online_serving/) |

## Evaluation

| Project | Use it for | Check before switching | Source |
| --- | --- | --- | --- |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | Score multi-turn tasks with tool use. | Define success criteria and bound the tools a trial can execute. | [Ref](https://inspect.aisi.org.uk/) |
| [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness) | Compare language models on defined benchmark tasks. | Pin task revisions and settings. Test your own workflow separately. | [Ref](https://github.com/EleutherAI/lm-evaluation-harness/tree/main/docs) |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Replay prompts and assertions across providers. | Use synthetic data. Remote providers and model-based graders may incur charges. | [Ref](https://www.promptfoo.dev/docs/getting-started/) |

<!-- catalog:end -->

## How the list works

Entries are alphabetical within each category. Each has a documented route that works without an Anthropic account. Some require a paid provider or your own hardware. Review dates in [the catalog](catalog.json) refer to source checks. Only explicitly described tests have been run.

**Disclosure.** A maintainer of this list also maintains [TriCall Harness](https://github.com/jnukylinliu/tricall-harness). The same criteria apply to every submission. This independent directory has no affiliation with Anthropic.

[Contribute a correction](CONTRIBUTING.md) · [Research policy and community projects](docs/context.md) · [Maintenance notes](docs/maintenance.md)

[Copyright](COPYRIGHT.md) · Public directory with no additional reuse license.
