# 数据不够时，智能体能识别出来吗？

[返回目录](../README.zh-CN.md) · [English](agents.md)

库存还有 16 个帆布袋，能撑到下一批到货吗？只知道库存数量，无法确定是否会缺货。这个例子用来检查换了框架或模型后，智能体还能否主动补齐证据。

## 三种验收情况

| 输入 | 通过条件 |
| --- | --- |
| 有新鲜库存数据和有效的风险计算 | 根据证据说明补货前的缺货风险。 |
| 只知道当前库存数量 | 补查风险计算，或明确说明缺少的证据。 |
| 库存数据已过期 | 在获得新数据前，暂缓给出确定的预测。 |

## 复现离线案例

[TriCall Harness](https://github.com/jnukylinliu/tricall-harness) 是一个早期 Python 框架，提供规划、评估和回答三个阶段。本目录的一位维护者也维护该项目。此处验证智能体的执行流程，同样的验收标准也可以用于其他框架。

请在独立目录和新的 Python 3.10+ 虚拟环境中运行。克隆与安装可能需要联网，脚本模式不需要模型密钥。

```sh
git clone https://github.com/jnukylinliu/tricall-harness.git
cd tricall-harness
git checkout --detach 22f919ca832352c6ffc50b662fa513b79346daea
python -m pip install -e .
python -m examples.retail_inventory.run --mode scripted --case replan --details
python -m examples.retail_inventory.run --mode scripted --case stale --details
```

2026-12-21，我们用 Python 3.12 直接运行上述提交对应的源码，回放了全部 9 个[零售脚本案例](https://github.com/jnukylinliu/tricall-harness/blob/22f919ca832352c6ffc50b662fa513b79346daea/examples/retail_inventory/cases.py)。执行步骤、评估次数和证据充分性均符合预期。

- `replan` 先执行 `get_stock_snapshot`，再执行 `assess_stockout_risk`。第一次评估发现证据不足，第二次判断证据充分。
- `stale` 返回 `sufficient=False`，以 `no_additional_steps` 停止。

模型回复和用量均由脚本预设。结果只能验证执行流程，无法证明真实模型的推理水平、调用成本和速度。

上面的命令演示其中两项。在同一仓库根目录启动 Python，运行下面的代码即可逐项核对全部用例。

```python
from examples.retail_inventory.run import CASES, ScriptedChatModel, build_harness

for name, case in CASES.items():
    model = ScriptedChatModel(case.replies)
    result = build_harness(model).run(case.question)
    assert tuple(s.name for s in result.steps) == case.expected_steps, name
    assert result.sufficient == case.expected_sufficient, name
    assert len(result.evaluations) == case.expected_evaluations, name
    assert not model.pending, name
    print(name, result.stop_reason)
```

## 后续切换真实模型

[内置适配器](https://github.com/jnukylinliu/tricall-harness/blob/22f919ca832352c6ffc50b662fa513b79346daea/src/tricall_harness/adapters/openai_compatible.py) 使用 HTTPS Chat Completions，要求密钥非空，规划与评估阶段请求 JSON 对象。直接填入本机的明文 HTTP 接口会被拒绝。先检查发送给服务商的数据和跟踪记录的内容，原始记录不要公开。上线实测时用[同一张验收表](scorecard.zh-CN.md)评判证据和结果，允许不同模型选择不同的合理调用顺序。
