# my_agent 学习原则

> [CURRICULUM.md](./CURRICULUM.md) · [README.md](./README.md) · 代码结构 [#growth](#growth) · 毕业 [GRADUATION.md](../../docs/GRADUATION.md)

## Repo 唯一 goal

在 Cursor Agent 引导下，**你手写** [`DEMO_ConceptsToLearn.md`](../../DEMO_ConceptsToLearn.md) 对应的 Agent 控制流。本 repo **没有**参考实现 — 掌握靠 trace 行为满足 [MATRIX](../../docs/evolution/MATRIX.md) pass signal。

**词汇：** 全程 capability 名（`single_shot`, `reflection`）— 无 NN 编号目录。

## 核心原则

> 手写经历认知摩擦，掌握 **how to design and build an Agent System**。

| | 你 | Dev Agent |
|---|-----|-----------|
| **负责** | 设计、代码、测试、docs/design | 导航、hint（[AGENT.md](./AGENT.md)） |
| **毕业** | 能讲控制流 | trace 满足 MATRIX + reflect |

## 学习契约

1. **先设计，后代码** — `docs/design/{capability}.md`（Bootstrap 特例见下）
2. **先失败，后 pass** — fixture 至少失败一次，写在 reflect
3. **Hint** — AGENT.md L0–L3；`next` 不得泄漏 Verify 断言
4. **代码命名** — capability 名；见 [#growth](#growth)
5. **进度** — 仅你更新 README `Current step`

### Bootstrap 特例（Step 005–007）

先 `agents/single_shot.py` → 再 design / reflect。

## 能力栈

```mermaid
flowchart LR
  F1[Message] --> F2[Tool] --> F3[State] --> F4[Loop] --> F5[Router] --> F6[失败截断]
```

## 技术路线

| 阶段 | 栈 |
|------|-----|
| M0–M4 | openai + pydantic + 纯 Python |
| M5+ | 可选 `uv sync --extra agno`（读 DEMO workflow 节；仍须先手写 planning） |

## 代码生长 {#growth}

| Step | 你新增的结构 |
|------|-------------|
| 005 | `agents/single_shot.py` |
| 009–013 | `core/messages.py`, `trace.py`, `tools.py` |
| 014 | 扩展 `tests/my_agent/conftest.py` `AGENT_MODULES` |
| 015 | `registry.py` |
| 018 | `agents/reflection/` 包 |
| 023 | `agents/tool_use.py` |
| 028 | `core/loop.py`, `agents/react.py` |
| 033 | `agents/planning/` 包 |
| 037+ | 按需 packages |

**Step 005 边界** — 只建 `agents/single_shot.py`。不建 `registry.py`（015）、`core/run.py`（误路径）。

## Capability 循环

| 步 | 产出 |
|----|------|
| Read | DEMO + MATRIX + `scenarios/gaps.yaml` |
| Design | `docs/design/{capability}.md` |
| Implement | `agents/...` |
| Verify | `pytest tests/my_agent/test_{capability}.py -m live` |
| Reflect | `docs/reflect/{capability}.md` |

六个问题：DEMO L35–44。

## Milestone

| Phase | Capability | Steps |
|-------|------------|-------|
| Bootstrap | single_shot | 001–008 |
| M0 | runtime + registry | 009–015 |
| M2–M5 | reflection → planning | 016–036 |
| M6+ | 见 CURRICULUM 索引 | 037–091 |
| 综合 | LESSONS | 092–094 |

Fixture 对照：[CURRICULUM 附录](./CURRICULUM.md#附录capability--gap-fixtures) · [MATRIX](../../docs/evolution/MATRIX.md)

## 资源

| 资源 | 允许 | 禁止 |
|------|------|------|
| DEMO / MATRIX / gaps.yaml | 读 | 抄实现 |
| Agent | hint | 代写 agents/core |

## 与 Agent 协作

- 好：概念 + trace 讨论、`next`
- 避免：「实现 M0–M4」「scaffold my_agent」
