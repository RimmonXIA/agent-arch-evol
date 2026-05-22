# my_agent 学习原则

> [CURRICULUM.md](./CURRICULUM.md) · [README.md](./README.md) · 代码结构 [#growth](#growth)

## Repo 唯一 goal

在 Cursor Agent 引导下，**你手写** [`DEMO_ConceptsToLearn.md`](../../DEMO_ConceptsToLearn.md) 对应的 Agent 控制流，真正理解 state、topology、loop、router — 而非抄 answer key 或让 Agent 代写。

**词汇 MECE：** capability 名（`single_shot`）→ 你的 `src/my_agent/` 代码；arch-run ID（`00`）→ 毕业后对照，**不进目录名**。

## 核心原则

> 手写经历认知摩擦，掌握 **how to design and build an Agent System** — 产出的目录名应是 capability（`single_shot`, `react`），不是评测编号（`s00_baseline`）。

| | 你 | Dev Agent |
|---|-----|-----------|
| **负责** | 设计、代码、测试、docs/design | 导航、hint（[AGENT.md](./AGENT.md)） |
| **毕业** | 能讲控制流 | trace 满足 MATRIX |

## 学习契约

1. **先设计，后代码** — `docs/design/{capability}.md` 六个问题（**Bootstrap 特例**见下）
2. **先失败，后看答案** — 打开 `architectures/NN_*` 前须：`docs/reflect/{capability}.md` 已写 + 对应 fixture **至少失败一次**
3. **Hint** — 见 AGENT.md L0–L3；`next` 不得泄漏 Verify 断言字段名
4. **代码命名** — 遵循 [#growth](#growth)，禁止 `stages/sNN_*`
5. **进度** — 仅你更新 README `Current step`（Agent 不得代改）

### Bootstrap 特例（Step 005–007）

最小可运行 agent 优先：先写 `agents/single_shot.py`（005），再补 `docs/design/single_shot.md`（006）与 `docs/reflect/single_shot.md`（007）。之后 capability 恢复「先 Design 后 Implement」。

## 能力栈

```mermaid
flowchart LR
  F1[Message] --> F2[Tool] --> F3[State] --> F4[Loop] --> F5[Router] --> F6[失败截断]
```

## 技术路线

| 阶段 | 栈 |
|------|-----|
| M0–M4 | openai + pydantic + 纯 Python |
| M5+ | agno.workflow（须先手写 planning） |

## 代码生长 {#growth}

> **课表 Step 决定何时长什么；本节决定长在哪。** 评测编号（00/01/…）不进 src 树，详细对照见 [CURRICULUM 附录](./CURRICULUM.md#附录capability--evolution)。

- **`core/`** = runtime（LLM、messages、tools、loop、trace）— 永不放 business agent
- **`agents/`** = 可插拔 agent 实现 — 按 capability 命名
- **复杂度上去再拆包** — 单文件够用就单文件；pipeline 变长再变 package

| Step | 你新增的结构 | Best practice 理由 |
|------|-------------|-------------------|
| 005 | `agents/single_shot.py` | 最小 agent = 一模块一入口；**不要**在 `core/` 放 `run` |
| 009–013 | `core/messages.py`, `trace.py`, `tools.py` | transport 与 agent 分离 |
| 014 | `tests/my_agent/conftest.py` | 测试经 fixture/registry，不绑评测编号路径 |
| 015 | `registry.py` + pyproject | 多 agent dispatch 层 |
| 018 | `agents/reflection/` 包 + `docs/design/reflection.md` | 多 step pipeline 拆模块；设计文档与代码分离 |
| 023 | `agents/tool_use.py` | 中等复杂度仍可用单文件 |
| 028 | `core/loop.py` | ReAct 循环属 runtime |
| 033 | `agents/planning/` 包 | planner / executor 分文件 |
| 037+ | 按需 packages | PEV、blackboard 等再拆 |

**Step 005 边界（当前）** — 只建 `agents/single_shot.py`（`run(message: str) -> dict`）。不建 `registry.py`（Step 015）、`agents/reflection/`（Step 018）、`core/run.py`（误路径）。

```
src/my_agent/
  core/           # llm, messages, trace, tools, loop
  agents/         # single_shot.py → reflection/ → …
  registry.py     # Step 015
  docs/design/    # 六个问题
  docs/reflect/   # 反思
  notes/          # scratch
```

## Capability 循环

Capability **016+**（及 Step 037+）均按此模板。每步仍遵守 CURRICULUM：**一步一文件**。

| 步 | 动作 | 产出 |
|----|------|------|
| Read | DEMO + MATRIX + evolution.yaml fixture | 笔记：gap + pass signal |
| Design | 六个问题 | `docs/design/{capability}.md` |
| Implement | agent 代码 + 必要 core 增量 | `agents/{capability}.py` 或 `agents/{capability}/` |
| Verify | pytest mirror evolution | `tests/my_agent/test_{capability}.py` |
| Reflect | 至少一次失败后 pass | `docs/reflect/{capability}.md` |

六个问题：[`DEMO_ConceptsToLearn.md`](../../DEMO_ConceptsToLearn.md) L35–44。

**Reflect 模板** — `docs/reflect/{capability}.md`：state / 拓扑 / 卡住点 / 重来 / Agno（M5+）

## Milestone

| Phase | Capability | Steps |
|-------|------------|-------|
| Bootstrap | single_shot | 001–008 |
| M0 | runtime + registry | 009–015 |
| M2 | reflection | 016–020 |
| M3 | tool_use | 021–025 |
| M4 | react | 026–030 |
| M5 | planning | 031–036 |
| M6+ | 见 CURRICULUM 附录 | 037–091 |
| 综合 | LESSONS | 092–094 |

详细 arch-run / fixture 对照：[CURRICULUM 附录](./CURRICULUM.md#附录capability--evolution) · [MATRIX](../../docs/evolution/MATRIX.md)

## 资源

| 资源 | 允许 | 禁止 |
|------|------|------|
| DEMO / MATRIX / evolution.yaml | 读 | 抄断言进 agent |
| architectures/ | Reflect + fixture 失败后 | 实现前 |
| Agent | hint | 代写 agents/core / 改 README step |

## 与 Agent 协作

- 好：「react loop 只跑 1 次 tool，这是 trace…」、`next`
- 避免：「实现 M0–M4」「scaffold my_agent」
