# my_agent 可执行课表

> 当前 Step 见 [README.md](./README.md)（唯一进度指针）。原则见 [PRINCIPLES.md](./PRINCIPLES.md)。Agent 见 [AGENT.md](./AGENT.md)。

## 如何使用

1. 读 README `Current step`
2. 完成 **Do** → 跑 **Verify** → 更新 README Log 与 step 号
3. 卡住 ≥30min → REFLECT → 问 Agent L1/L2

**每 Step 字段：** Do / Write / Verify / Done when / Unlock  
**禁止：** 一步写两文件；读 DEMO 与写代码合并。

## 进度总览

| Phase | Steps | 内容 |
|-------|-------|------|
| Bootstrap | 001–008 | llm、s00 |
| M0 Core | 009–015 | messages、trace、tools、pytest、pyproject |
| s01–s04 | 016–036 | reflection → planning |
| 高级 Stage | 037–091 | 见 [Stage 索引表](#stage-索引表-037091) + [STAGE_TEMPLATE.md](./STAGE_TEMPLATE.md) |
| 综合 | 092–094 | LESSONS、topology、决策树 |

---

## Phase 0 — Bootstrap（001–008）

### Step 001 — 写学习目标 ✅

- **Do:** 创建 `README.md`，写学习目标
- **Write:** `src/my_agent/README.md`
- **Verify:** `test -f src/my_agent/README.md && echo PASS`
- **Done when:** 文件存在且含 Goal
- **Unlock:** Step 002

### Step 002 — 读六个问题 + MATRIX 00→01 ✅

- **Do:** 读六个问题框架与 00→01 gap
- **Read:** [`DEMO_ConceptsToLearn.md`](../../DEMO_ConceptsToLearn.md) L35–44；[`MATRIX.md`](../../docs/evolution/MATRIX.md) 00→01 行
- **Verify:** 能口述 baseline 缺什么、reflection 新增什么 state
- **Unlock:** Step 003

### Step 003 — 画 s00/s01 topology + state ✅

- **Do:** 画 s00、s01 的 topology 与 state
- **Write:** `src/my_agent/notes/state.md`
- **Verify:** `test -f src/my_agent/notes/state.md && echo PASS`
- **Done when:** s00 `{final}`；s01 `{draft, critique, refined}`
- **Unlock:** Step 004

### Step 004 — 手写 core/llm.py ✅

- **Do:** `chat(message: str) -> str`，一次 live API
- **Write:** `src/my_agent/core/llm.py`
- **Verify:** `uv run python src/my_agent/core/llm.py`
- **Unlock:** Step 005

### Step 005 — 手写 s00/run.py ⬅ CURRENT

- **Do:** `run(message)` 只调用 `chat()` **一次**，返回 trace dict
- **Write:** `src/my_agent/stages/s00_baseline/run.py`
- **Verify:**
  ```bash
  cd /home/ray/Storage/codes/agent-arch-evol
  PYTHONPATH=src uv run python -c "
  from my_agent.stages.s00_baseline.run import run
  r = run('say ok')
  assert r['has_critique'] is False
  assert r['steps_executed'] == 1
  print('PASS', r)
  "
  ```
- **Done when:** `text`, `has_critique=False`, `steps_executed=1`
- **Unlock:** Step 006

### Step 006 — s00 DESIGN.md

- **Do:** retroactive 填六个问题（Bootstrap 特例）
- **Write:** `src/my_agent/stages/s00_baseline/DESIGN.md`
- **Read:** DEMO L35–44
- **Unlock:** Step 007

### Step 007 — s00 REFLECT.md

- **Write:** `src/my_agent/stages/s00_baseline/REFLECT.md`（四段模板见 PRINCIPLES）
- **Unlock:** Step 008

### Step 008 — 对照 arch-run 00

- **Verify:** `DEEPSEEK_API_KEY=... uv run arch-run 00 --scenario default`
- **Done when:** REFLECT 含与 arch-run 00 差异
- **Unlock:** Step 009

---

## Phase M0 — Core（009–015）

### Step 009 — core 包结构

- **Write:** `core/__init__.py`, `core/messages.py`
- **Verify:** `PYTHONPATH=src uv run python -c "from my_agent.core import messages; print('PASS')"`
- **Unlock:** Step 010

### Step 010 — message helpers

- **Write:** `user_msg()` / `system_msg()` in `messages.py`
- **Unlock:** Step 011

### Step 011 — trace dataclass

- **Write:** `core/trace.py` with `to_dict()`
- **Unlock:** Step 012

### Step 012 — llm 接受 messages 列表

- **Write:** refactor `core/llm.py`
- **Verify:** `uv run python src/my_agent/core/llm.py`
- **Unlock:** Step 013

### Step 013 — mock tool schema

- **Write:** `core/tools.py`（如 `get_stock_price`）
- **Unlock:** Step 014

### Step 014 — tests/my_agent live smoke

- **Do:** 创建 conftest + test_llm_live（规范见 [STAGE_TEMPLATE.md § Test harness](./STAGE_TEMPLATE.md#test-harnessstep-014-实施)）
- **Write:** `tests/my_agent/conftest.py`, `tests/my_agent/test_llm_live.py`
- **Verify:** `DEEPSEEK_API_KEY=... uv run pytest tests/my_agent/test_llm_live.py -m live -v`
- **Unlock:** Step 015

### Step 015 — 注册 my_agent 包

- **Write:** `pyproject.toml`
- **Verify:** `uv run python -c "from my_agent.core.llm import chat; print('import ok')"`
- **Unlock:** Step 016

---

## Phase M2 — s01 Reflection（016–020）

Stage 016–020 按 [STAGE_TEMPLATE.md](./STAGE_TEMPLATE.md) 五循环；字段如下。

### Step 016 — Read s01

- **Read:** DEMO L119–222；MATRIX 00→01；fixture `code_quality_00_01`
- **Done when:** pass = `draft`+`critique`+`refined`, `steps_executed==3`
- **Unlock:** Step 017

### Step 017 — Design s01

- **Write:** `stages/s01_reflection/DESIGN.md`
- **Unlock:** Step 018

### Step 018 — Implement s01/run.py

- **Write:** `stages/s01_reflection/run.py`（三步 pipeline，session_state dict）
- **Unlock:** Step 019

### Step 019 — Verify s01

- **Write:** `tests/my_agent/test_s01_vs_s00_code_quality.py`
- **Verify:** `DEEPSEEK_API_KEY=... uv run pytest tests/my_agent/test_s01_vs_s00_code_quality.py -m live -v`
- **Unlock:** Step 020

### Step 020 — Reflect s01

- **Write:** `stages/s01_reflection/REFLECT.md`；至少一次失败再 pass；然后可看 `architectures/01_*`
- **Unlock:** Step 021

---

## Phase M3 — s02 Tool Use（021–025）

### Step 021 — Read | **Read:** DEMO L224–285, MATRIX 01→02, `realtime_price_01_02` | pass: `used_stock_tool`
### Step 022 — Design | **Write:** `stages/s02_tool_use/DESIGN.md`
### Step 023 — Implement | **Write:** `stages/s02_tool_use/run.py`
### Step 024 — Verify | **Write:** `tests/my_agent/test_s02_tool_use.py` · mirror `test_01_vs_02_realtime_data.py`
### Step 025 — Reflect | **Write:** `stages/s02_tool_use/REFLECT.md` → Step 026

---

## Phase M4 — s03 ReAct（026–030）

### Step 026 — Read | DEMO L286–348, MATRIX 02→03, `multi_hop_research_02_03`
### Step 027 — Design | `stages/s03_react/DESIGN.md` — while 终止 + max_iterations
### Step 028 — Implement | 先写「只执行第一个 tool_call」错误版，再修 · `run.py`, `core/loop.py`
### Step 029 — Verify | `tests/my_agent/test_s03_react.py` · mirror `test_02_vs_03_multi_hop.py`
### Step 030 — Reflect | `stages/s03_react/REFLECT.md` → Step 031

---

## Phase M5 — s04 Planning（031–036）

### Step 031 — Read | DEMO L349–448, MATRIX 03→04, `ordered_revenue_03_04` | pass: plan 按序消费
### Step 032 — Design | `stages/s04_planning/DESIGN.md`
### Step 033 — Implement | `stages/s04_planning/run.py`
### Step 034 — Verify | `tests/my_agent/test_s04_planning.py` · `had_plan_steps is True`
### Step 035 — Reflect | REFLECT 含「若加 verifier loop 还要哪些 Python 结构」
### Step 036 — 对照 arch-run 04 | `uv run arch-run 04 --scenario default` → Step 037

---

## Stage 索引表（037–091）

到达某 stage 时，在 CURRICULUM 展开为 5 步（Read/Design/Implement/Verify/Reflect），模板见 [STAGE_TEMPLATE.md](./STAGE_TEMPLATE.md)。Step 编号 = 表中范围。

| Steps | Stage | DEMO 章节 | Fixture / Test | Pass signal |
|-------|-------|-----------|----------------|-------------|
| 037–041 | Agno s04 bridge | L48–94 | 与手写 s04 同 fixture | plan 消费顺序一致；`notes/agno_bridge.md` |
| 042–046 | s06 PEV | L449–578 | `flaky_employee_04_06` / `test_04_vs_06_flaky_tool.py` | verifier fail + replan |
| 047–051 | s07 Blackboard | L665–761 | `dynamic_memo_05_07` / `test_05_vs_07_dynamic_reorder.py` | controller 先 `news` |
| 052–056 | s11 Meta-Controller | L762–828 | `coding_route_07_11` / `test_07_vs_11_single_shot_routing.py` | single route |
| 057–061 | s13 Ensemble | L829–891 | `invest_ensemble_13` / `test_single_vs_13_conflict_preserved.py` | parallel `views` |
| 062–066 | s08 Memory | L892–971 | `allergy_memory_08` / `test_08_memory.py` | turn 2  recall |
| 067–071 | s12 Graph | L972–1044 | `graph_path_08_12` / `test_08_vs_12_graph.py` | graph path |
| 072–076 | s09 ToT | L1045–1101 | `river_puzzle_09` / `test_04_vs_09_river.py` | BFS goal（建议 Minimal） |
| 077–081 | s14 Dry-Run | L1159+ | `publish_gate_14` / `test_14_dry_run.py` | `[DRY RUN]` until approved |
| 082–086 | s15 Self-Improve | L1275+ | `email_loop_01_15` | loop until critic OK |
| 087–091 | s17 Metacognitive | L1214+ | `medical_risk_17` / `test_17_metacognitive.py` | `strategy=escalate` |

---

## Phase M15 — 综合（092–094）

### Step 092 — LESSONS.md

- **Write:** `src/my_agent/LESSONS.md` — Minimal vs Agno 边界（≥3 条）
- **Unlock:** Step 093

### Step 093 — TOPOLOGY.md

- **Write:** 00→17 每条边的 state/router 增量
- **Unlock:** Step 094

### Step 094 — DECISION_TREE.md

- **Write:** 「何时升级 architecture」决策树
- **Done when:** 含 single-shot → PEV → Meta-Controller 分支

---

## 毕业标准

- 每 stage：DESIGN + run + REFLECT + pytest mirror
- 每 stage：**至少一次** fixture 失败后再 pass
- answer key 仅在 REFLECT 后
- 可选对照：`DEEPSEEK_API_KEY=... uv run pytest tests/evolution -m evolution -v`
