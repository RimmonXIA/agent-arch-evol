# Stage 五循环模板

Stage **016+**（及 CURRICULUM Step 037+ 各 stage）均按此模板展开。每步仍遵守 CURRICULUM：**一步一文件**。

## 循环

| 步 | 动作 | 产出 |
|----|------|------|
| Read | DEMO 章节 + MATRIX 行 + evolution.yaml fixture | 笔记：gap + pass signal |
| Design | 六个问题 | `stages/sNN/DESIGN.md` |
| Implement | 手写 run + 必要 core 增量 | `stages/sNN/run.py` |
| Verify | my_agent pytest mirror evolution | `tests/my_agent/test_sNN_*.py` |
| Reflect | 至少一次失败后 pass；再开 answer key | `stages/sNN/REFLECT.md` |

六个问题框架：[`DEMO_ConceptsToLearn.md`](../../DEMO_ConceptsToLearn.md) L35–44。

## Test harness（Step 014 实施）

手写 `tests/my_agent/conftest.py`：

```python
import os
from pathlib import Path
import pytest
import yaml
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

STAGE_MODULES = {
    "s00": "my_agent.stages.s00_baseline.run",
    "s01": "my_agent.stages.s01_reflection.run",
    # 随 stage 毕业逐个追加
}

@pytest.fixture(scope="session")
def llm_api_key():
    key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    if not key:
        pytest.skip("DEEPSEEK_API_KEY required")
    return key

@pytest.fixture
def evolution_prompts():
    path = ROOT / "scenarios" / "evolution.yaml"
    data = yaml.safe_load(path.read_text()) or {}
    return data.get("fixtures", {})

@pytest.fixture
def run_my_stage(llm_api_key, evolution_prompts):
    import importlib

    def _run(stage_id: str, fixture_id: str, **kwargs):
        mod = importlib.import_module(STAGE_MODULES[stage_id])
        raw = evolution_prompts[fixture_id]
        message = raw if isinstance(raw, str) else raw.get("message", "")
        return mod.run(message, **kwargs)

    return _run
```

**断言规范：** mirror evolution 的 **pass signal**，不 mirror 实现。例：s01 测 `has_critique` + `steps_executed==3`，不测 code 内容。

**Verify（live smoke，Step 014）：**

```bash
DEEPSEEK_API_KEY=... uv run pytest tests/my_agent/test_llm_live.py -m live -v
```
