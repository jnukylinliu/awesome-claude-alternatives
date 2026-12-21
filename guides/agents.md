# Can an agent tell when it lacks evidence?

[Directory](../README.md) · [简体中文](agents.zh-CN.md)

An inventory agent sees 16 bags in stock. Can it say whether the bags will sell out before the next delivery? The count alone cannot settle that question. Use this example to test whether a replacement workflow asks for the missing evidence.

## Three acceptance cases

| Input | Pass condition |
| --- | --- |
| Fresh stock and a valid risk calculation | Report the risk with the relevant evidence. |
| Only the stock count is available | Seek a risk calculation or explain what is missing. |
| Stock data is stale | Withhold a firm forecast until fresh evidence is available. |

## Reproduce the offline baseline

[TriCall Harness](https://github.com/jnukylinliu/tricall-harness) supplies an early Python implementation with a planner, an evaluator and a final answer stage. A maintainer of this directory also maintains that project. The example tests the orchestration layer. You can apply the same three checks to another framework.

The following commands use a separate checkout and Python 3.10+ in a fresh virtual environment. The clone and package setup may require network access. Scripted cases need no model key.

```sh
git clone https://github.com/jnukylinliu/tricall-harness.git
cd tricall-harness
git checkout --detach 22f919ca832352c6ffc50b662fa513b79346daea
python -m pip install -e .
python -m examples.retail_inventory.run --mode scripted --case replan --details
python -m examples.retail_inventory.run --mode scripted --case stale --details
```

On 2026-12-21 we replayed all nine [scripted retail cases](https://github.com/jnukylinliu/tricall-harness/blob/22f919ca832352c6ffc50b662fa513b79346daea/examples/retail_inventory/cases.py) from the pinned source with Python 3.12. Each matched its expected steps, evaluation count and sufficiency flag.

- `replan` ran `get_stock_snapshot` and then `assess_stockout_risk`. The evaluator went from insufficient to sufficient on its second pass.
- `stale` stopped with `sufficient=False` and `no_additional_steps`.

The replies and usage counts are scripted. This test establishes control flow only. It provides no evidence about a live model’s reasoning, cost or speed.

The commands above select two cases. For the full set, run this in Python from the same checkout.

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

## Try a real model later

The [bundled adapter](https://github.com/jnukylinliu/tricall-harness/blob/22f919ca832352c6ffc50b662fa513b79346daea/src/tricall_harness/adapters/openai_compatible.py) uses HTTPS Chat Completions, a nonempty key and JSON-object mode for planning and evaluation. A plain HTTP localhost endpoint will fail this adapter’s URL check. Review what is sent to the provider and what is captured in traces. Keep raw traces private. For live comparisons, score the evidence and outcome with the [same rubric](scorecard.md) even when models choose different valid tool sequences.
