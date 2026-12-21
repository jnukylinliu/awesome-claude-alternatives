# 把 Claude 的只读工具迁移到 Chat Completions

[返回目录](../README.zh-CN.md) · [English](api.md)

换了模型服务商，应用还能查对库存吗？这里以 Anthropic Messages 迁移到 DeepSeek Chat Completions 为例，使用客户端工具、非流式请求和 DeepSeek 非思考模式。下文使用虚构数据，未调用在线模型。

## 转换请求

为新服务商单独配置密钥，保留原适配器以便回退。发送历史记录前，先确认哪些数据可以交给新服务商。

| 字段 | [Anthropic Messages](https://platform.claude.com/docs/en/api/messages/create) | [DeepSeek Chat Completions](https://api-docs.deepseek.com/api/create-chat-completion/) |
| --- | --- | --- |
| 指令 | 顶层 `system` | 第一条消息设为 `role: "system"` |
| 客户端工具 | `tools[].name` 和 `input_schema` | 设置 `tools[].type = "function"`，填写 `function.name` 和 `function.parameters` |
| 工具请求 | `tool_use` 块中的 `input` 对象 | `choices[0].message.tool_calls[]`，其中 `function.arguments` 是 JSON 字符串 |
| 工具结果 | 用户消息中的 `tool_result` 块，带 `tool_use_id` | `tool` 角色消息，带匹配的 `tool_call_id` |

## 回放一次库存查询

本例中，`get_stock` 只接受字符串形式的 SKU `A1`，本地模拟工具固定返回 16 件。需要在线实测时，将以下请求体发给目标服务的 `POST /chat/completions` 接口，可能产生费用。

```json
{
  "model": "deepseek-v4-pro",
  "thinking": {"type": "disabled"},
  "messages": [
    {"role": "system", "content": "Use get_stock. Never guess inventory."},
    {"role": "user", "content": "How many A1 units are available?"}
  ],
  "tools": [{"type": "function", "function": {
    "name": "get_stock",
    "parameters": {"type": "object", "properties": {"sku": {"type": "string", "enum": ["A1"]}}, "required": ["sku"]}
  }}]
}
```

收到工具调用请求后，先将模型返回的完整 assistant 消息追加到 `messages`。解析参数，核验工具名、权限、参数名与参数值，再为每个调用 ID 返回一条结果。一次成功调用会新增以下两条消息。

```json
[
  {"role": "assistant", "content": null, "tool_calls": [
    {"id": "call_1", "type": "function", "function": {"name": "get_stock", "arguments": "{\"sku\":\"A1\"}"}}
  ]},
  {"role": "tool", "tool_call_id": "call_1", "content": "{\"sku\":\"A1\",\"available\":16}"}
]
```

带上新增消息再次发出请求。每轮使用模型实际返回的 ID，限制工具调用轮数，遇到未知调用就停止。

## 判断能否切换

- 将 `stop_reason` 对应到 `choices[0].finish_reason`。遇到 `tool_use` → `tool_calls` 时处理工具请求，`max_tokens` → `length` 表示输出不完整，`end_turn` → `stop` 时仍需验证答案。命中停止序列也可能返回 `stop`。
- 如果需要 [JSON 输出](https://api-docs.deepseek.com/guides/json_mode/)，在最终回答轮将 `response_format` 设为 `{"type":"json_object"}`，并在提示词中明确要求返回 JSON。拒绝空白、截断和无法解析的内容。检查字段结构，并与工具结果逐项核对。
- 用两套适配器回放相同用例。查询 A1 必须得到 16 件，超时不得编造库存，未授权的工具执行次数必须为零。记录模型 ID、日期、延迟和成本，任一必要检查失败就回退。
