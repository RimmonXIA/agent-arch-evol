# my_agent 学习原则

> 逐步执行见 [CURRICULUM.md](./CURRICULUM.md) · 当前 Step 见 [README.md](./README.md)

## 核心原则

> **目标不是「Agent 帮你搭好一个能跑的系统」，而是「你通过手写经历必要的认知摩擦，真正掌握 how to design and build an Agent System from scratch」。**

| | 你（学习者） | Dev Agent |
|---|-------------|-----------|
| **负责** | 所有设计决策、所有代码、所有测试、六个问题 | 导航、概念澄清、Socratic 提问、评审、hint（见 [AGENT.md](./AGENT.md)） |
| **禁止 Agent 做** | — | 批量生成 stage、替写 core/、替跑 milestone |
| **毕业** | 能讲清楚「为什么这样设计控制流」 | 确认 trace 满足 MATRIX，而非替你满足 |

**认知摩擦是 feature，不是 bug。**

## 学习契约

1. **先设计，后代码：** 每 stage 先填六个问题（[`DEMO_ConceptsToLearn.md`](../../DEMO_ConceptsToLearn.md) L35–44）。
2. **先失败，后看答案：** 至少一次 fixture **失败**后，才允许打开 [`architectures/NN_*`](../agent_arch_evol/architectures/)。
3. **Hint：** L0 查文档 → L1 概念题 → L2 review ≤20 行 → L3「卡了 X 分钟」伪代码。细则见 [AGENT.md](./AGENT.md)。
4. **Agent 默认 Ask/Plan** — 除非你说「review 这段」或「hint 不要代码」。

## 能力栈（6 摩擦点）

```mermaid
flowchart LR
  F1[Message] --> F2[Tool回context]
  F2 --> F3[State]
  F3 --> F4[Loop停]
  F4 --> F5[Router]
  F5 --> F6[失败截断]
```

最终能脱离 Agno，画出任意 architecture 的 State、Topology、Router、Failure modes。

## 技术路线

| 阶段 | 栈 | 摩擦 |
|------|-----|------|
| M0–M4 | openai + pydantic + 纯 Python | message/tool/loop 不能藏框架后 |
| M5+ | agno.workflow | 须先手写 s04，再对比 Agno |

**切 Agno 前：** 能说明「不用 Agno 时 Loop + Router 要哪些 Python 结构」。

## 目录结构（目标）

```
src/my_agent/
  README.md          # 进度（唯一 Current step）
  PRINCIPLES.md      # 本文件
  CURRICULUM.md      # 逐步 Do/Verify
  STAGE_TEMPLATE.md  # Stage 五循环 + test harness
  AGENT.md           # Agent 约束
  core/  stages/  notes/
tests/my_agent/      # Step 014 起
```

## Stage 循环

```mermaid
flowchart LR
  Read --> Design --> Implement --> Fail --> Reflect --> Retry --> Pass
  Pass --> AnswerKey[才看 architectures/NN]
```

**DoD：** DESIGN（6 问）+ `run()` trace 满足 MATRIX + REFLECT.md

**REFLECT 模板（`stages/sNN/REFLECT.md`）：**

```markdown
## 我新增了什么 state？为什么上一代不够？
## 拓扑图画（ascii 即可）
## 我卡住最久的点是什么？
## 如果重来，我会怎么改设计？
## Agno/框架 帮了我什么 / 掩盖了什么？（M5+ 填）
```

Stage 016+ 的 Read/Design/Implement/Verify/Reflect 字段见 [STAGE_TEMPLATE.md](./STAGE_TEMPLATE.md)。

## Milestone 索引

| Milestone | Stage | 能力 | CURRICULUM Steps |
|-----------|-------|------|------------------|
| Bootstrap | s00 | 单次 LLM | 001–008 |
| M0 Core | — | messages/trace/tools | 009–015 |
| M2 | s01 Reflection | draft/critique/refined | 016–020 |
| M3 | s02 Tool Use | tool + result role | 021–025 |
| M4 | s03 ReAct | loop 终止 | 026–030 |
| M5 | s04 Planning | 显式 plan | 031–036 |
| M6+ | s06–s17 | 见 CURRICULUM Stage 索引表 | 037–091 |
| M12 | 综合 | LESSONS + 决策树 | 092–094 |

Pass signal 见 [`docs/evolution/MATRIX.md`](../../docs/evolution/MATRIX.md)。

## 资源（防作弊）

| 资源 | 允许 | 禁止 |
|------|------|------|
| DEMO / MATRIX / evolution.yaml | 随时读（yaml 仅 prompt） | 抄断言进实现 |
| architectures/NN_* | **毕业后** answer key | 实现前打开 |
| Agent | hint / review / 概念 | 代写、scaffold |

## 与 Agent 协作

**好的请求：**
- 「我 s03 loop 只跑 1 次 tool 就停了，这是 trace，哪里错了？」
- 「PEV verifier 应在 topology 哪？不要代码。」
- `next` → 只给当前 Step 的 Do + Verify

**避免：**
- 「帮我实现 M0–M4」「scaffold my_agent」「让测试通过」

Workflow 模板：`.cursor/workflows/my-agent.md`
