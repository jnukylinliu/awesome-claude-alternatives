# Move a read-only Claude tool to Chat Completions

[Directory](../README.md) · [简体中文](api.zh-CN.md)

Can your app still look up stock after a provider switch? This example maps Anthropic Messages to DeepSeek Chat Completions. It uses client-side tools, non-streaming calls and DeepSeek's non-thinking mode. All data is synthetic. No live model was queried.

## Translate the request

Use a separate key for the target provider. Keep the original adapter available for rollback. Check which data may leave your environment before sending any history.

| Field | [Anthropic Messages](https://platform.claude.com/docs/en/api/messages/create) | [DeepSeek Chat Completions](https://api-docs.deepseek.com/api/create-chat-completion/) |
| --- | --- | --- |
| Instructions | Top-level `system` | First message with `role: "system"` |
| Client tool | `tools[].name` and `input_schema` | `tools[].type = "function"` with `function.name` and `function.parameters` |
| Tool request | `tool_use` block with an `input` object | `choices[0].message.tool_calls[]` with a JSON string in `function.arguments` |
| Tool result | User's `tool_result` block with `tool_use_id` | A `tool` message with the matching `tool_call_id` |

## Replay one lookup

For this test, `get_stock` accepts only the string SKU `A1`. A local fixture returns 16 units. Send the following body to the target's `POST /chat/completions` endpoint if you want to run a paid live test.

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

For a tool call, append the original assistant message to `messages`. Parse the arguments, check the tool name, permissions and exact argument keys and values, then return one result per call ID. Here are the two messages a successful round would add.

```json
[
  {"role": "assistant", "content": null, "tool_calls": [
    {"id": "call_1", "type": "function", "function": {"name": "get_stock", "arguments": "{\"sku\":\"A1\"}"}}
  ]},
  {"role": "tool", "tool_call_id": "call_1", "content": "{\"sku\":\"A1\",\"available\":16}"}
]
```

Resend the extended request. Use the actual IDs from each response. Limit tool rounds and stop on unknown calls.

## Decide when to switch

- Compare `stop_reason` with `choices[0].finish_reason`. Handle `tool_use` → `tool_calls` as a request for action, `max_tokens` → `length` as incomplete, and `end_turn` → `stop` as a candidate answer. A stop sequence can also produce `stop`.
- If you need [JSON output](https://api-docs.deepseek.com/guides/json_mode/), set `response_format` to `{"type":"json_object"}` and explicitly ask for JSON on the final turn. Reject empty, truncated or malformed replies. Validate the schema and check values against the tool result.
- Replay the same cases on both adapters. Require 16 for A1, no invented count on timeout and zero executions for unauthorized tools. Record model IDs, date, latency and cost. Switch back if a required check fails.
