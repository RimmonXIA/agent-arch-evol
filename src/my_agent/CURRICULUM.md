# my_agent 可执行课表

> 当前 Step 见 [README.md](./README.md)。原则 [PRINCIPLES.md](./PRINCIPLES.md)。毕业 [GRADUATION.md](../../docs/GRADUATION.md)。Agent [AGENT.md](./AGENT.md)。

## 如何使用

1. 读 README `Current step`
2. **Do** → **Verify** → 更新 README
3. 卡住 ≥30min → `docs/reflect/` 或问 Agent

Fixtures：[scenarios/gaps.yaml](../../scenarios/gaps.yaml) · Pass signals：[MATRIX](../../docs/evolution/MATRIX.md)

## 进度总览

| Phase | Steps | Capability / 内容 |
|-------|-------|-------------------|
| Bootstrap | 001–008 | llm、single_shot |
| M0 Core | 009–015 | runtime、pytest、registry |
| M2–M5 | 016–036 | reflection → planning |
| 高级 | 037–091 | [Capability 索引表](#capability-索引表-037091) |
| 综合 | 092–094 | LESSONS、topology、决策树 |

---

## Phase 0 — Bootstrap（001–008）

### Step 001 — 写学习目标 ✅

- **Write:** `README.md`
- **Verify:** `test -f src/my_agent/README.md && echo PASS`
- **Unlock:** Step 002

### Step 002 — 读六个问题 + MATRIX ✅

- **Read:** DEMO L35–44；[MATRIX](../../docs/evolution/MATRIX.md) single_shot → reflection
- **Verify:** 能口述 single_shot vs reflection 的 state 差
- **Unlock:** Step 003

### Step 003 — 画 topology + state ✅

- **Write:** `notes/state.md`（single_shot `{final}`；reflection `{draft,critique,refined}`）
- **Verify:** `test -f src/my_agent/notes/state.md && echo PASS`
- **Unlock:** Step 004

### Step 004 — core/llm.py ✅

- **Write:** `core/llm.py`
- **Verify:** `uv run python src/my_agent/core/llm.py`
- **Unlock:** Step 005

### Step 005 — agents/single_shot.py ⬅ CURRENT

- **Do:** `run(message)` 只调用 `chat()` 一次，返回 trace dict
- **Write:** `agents/single_shot.py`（**不要**写 `core/run.py`）
<!-- learner-only: tutor must not quote assertion keys in chat -->
- **Verify:**
  ```bash
  uv run python -c "
  from my_agent.agents.single_shot import run
  r = run('say ok')
  assert r['has_critique'] is False
  assert r['steps_executed'] == 1
  print('PASS', r)
  "
  ```
- **Done when:** trace 满足 Step 005 Verify（见上命令）
- **Unlock:** Step 006

### Step 006 — design single_shot

- **Write:** `docs/design/single_shot.md`（六个问题，Bootstrap 特例）
- **Unlock:** Step 007

### Step 007 — reflect single_shot

- **Write:** `docs/reflect/single_shot.md`
- **Unlock:** Step 008

### Step 008 — 巩固 single_shot

- **Do:** 重跑 Step 005 Verify；在 reflect 补一条：若用 `reflection_quality` fixture，single_shot 应 fail、reflection 应 pass 的原因
- **Verify:** Step 005 命令仍 PASS
- **Unlock:** Step 009

---

## Phase M0 — Core（009–015）

### Step 009 — core 包结构

- **Write:** `core/__init__.py`, `core/messages.py`
- **Verify:** `uv run python -c "from my_agent.core import messages; print('PASS')"`
- **Unlock:** Step 010

### Step 010 — message helpers

- **Write:** `user_msg()` / `system_msg()` in `messages.py`
- **Unlock:** Step 011

### Step 011 — trace dataclass

- **Write:** `core/trace.py`
- **Unlock:** Step 012

### Step 012 — llm 接受 messages 列表

- **Write:** refactor `core/llm.py`
- **Unlock:** Step 013

### Step 013 — mock tool schema

- **Write:** `core/tools.py`
- **Unlock:** Step 014

### Step 014 — tests/my_agent

- **Do:** 扩展 `tests/my_agent/conftest.py` 的 `AGENT_MODULES`；手写 `test_llm_live.py`
- **Read:** 现有 conftest 模板 + [pass_signals.py](../../tests/support/pass_signals.py)
<!-- learner-only: tutor must not quote assertion keys in chat -->
- **Verify:** `DEEPSEEK_API_KEY=... uv run pytest tests/my_agent/test_llm_live.py -m live -v`
- **Unlock:** Step 015

### Step 015 — registry

- **Write:** `registry.py`（`AGENTS` 含 `single_shot`）；conftest 可改调 registry
- **Verify:** `uv run python -c "from my_agent.registry import run_agent; print('import ok')"`
- **Unlock:** Step 016

---

## Phase M2 — reflection（016–020）

### Step 016 — Read | DEMO L119–222；MATRIX single_shot→reflection；fixture `reflection_quality`
### Step 017 — Design | `docs/design/reflection.md`
### Step 018 — Implement | `agents/reflection/` 包
### Step 019 — Verify | `DEEPSEEK_API_KEY=... uv run pytest tests/my_agent/test_reflection.py -m live -v`
### Step 020 — Reflect | `docs/reflect/reflection.md`（至少一次失败）→ Step 021

---

## Phase M3 — tool_use（021–025）

### Step 021 — Read | DEMO L224–285, MATRIX reflection→tool_use, `tool_use_live_price`
### Step 022 — Design | `docs/design/tool_use.md`
### Step 023 — Implement | `agents/tool_use.py`
### Step 024 — Verify | `tests/my_agent/test_tool_use.py`
### Step 025 — Reflect | `docs/reflect/tool_use.md` → Step 026

---

## Phase M4 — react（026–030）

### Step 026 — Read | DEMO L286–348, MATRIX tool_use→react, `react_multi_hop`
### Step 027 — Design | `docs/design/react.md`
### Step 028 — Implement | `agents/react.py` + `core/loop.py`
### Step 029 — Verify | `tests/my_agent/test_react.py`
### Step 030 — Reflect | `docs/reflect/react.md` → Step 031

---

## Phase M5 — planning（031–036）

### Step 031 — Read | DEMO L349–448, MATRIX react→planning, `planning_ordered_steps`
### Step 032 — Design | `docs/design/planning.md`
### Step 033 — Implement | `agents/planning/` 包
### Step 034 — Verify | `tests/my_agent/test_planning.py`
### Step 035 — Reflect | `docs/reflect/planning.md`
### Step 036 — 巩固 | 重跑 planning pytest；reflect 写「何时需要 workflow 框架」→ Step 037

---

## Capability 索引表（037–091）

五步法见 PRINCIPLES §Capability 循环。Pass signal 见 [MATRIX](../../docs/evolution/MATRIX.md)。

| Steps | Capability | DEMO | Gap fixture | Test |
|-------|------------|------|-------------|------|
| 037–041 | planning_agno | L48–94 | `planning_ordered_steps` | 与手写 planning 行为一致 |
| 042–046 | pev | L449–578 | `pev_flaky_search` | `test_pev.py` |
| 047–051 | blackboard | L665–761 | `blackboard_dynamic_memo` | `test_blackboard.py` |
| 052–056 | meta_controller | L762–828 | `meta_controller_coding_route` | `test_meta_controller.py` |
| 057–061 | ensemble | L829–891 | `ensemble_invest` | `test_ensemble.py` |
| 062–066 | memory | L892–971 | `memory_allergy` | `test_memory.py` |
| 067–071 | graph_memory | L972–1044 | `graph_memory_path` | `test_graph_memory.py` |
| 072–076 | tot | L1045–1101 | `tot_river_puzzle` | `test_tot.py` |
| 077–081 | dry_run | L1159+ | `dry_run_publish` | `test_dry_run.py` |
| 082–086 | self_improve | L1275+ | `self_improve_email` | `test_self_improve.py` |
| 087–091 | metacognitive | L1214+ | `metacognitive_medical_risk` | `test_metacognitive.py` |

---

## Phase M15 — 综合（092–094）

### Step 092 — LESSONS.md

- **Write:** `LESSONS.md` — 手写 agent vs 只读 DEMO（≥3 条）
- **Unlock:** Step 093

### Step 093 — TOPOLOGY.md

- **Write:** capability 演进图
- **Unlock:** Step 094

### Step 094 — DECISION_TREE.md

- **Write:** 何时升级 control-flow 决策树

---

## 毕业标准

见 [GRADUATION.md](../../docs/GRADUATION.md)。

---

## 附录：Capability ↔ Gap fixtures

| Capability | 代码路径 | Gap fixture | Test |
|------------|---------|-------------|------|
| `single_shot` | `agents/single_shot.py` | — | Step 005 inline |
| `reflection` | `agents/reflection/` | `reflection_quality` | `test_reflection.py` |
| `tool_use` | `agents/tool_use.py` | `tool_use_live_price` | `test_tool_use.py` |
| `react` | `agents/react.py` | `react_multi_hop` | `test_react.py` |
| `planning` | `agents/planning/` | `planning_ordered_steps` | `test_planning.py` |
| `pev` | `agents/pev/` | `pev_flaky_search` | `test_pev.py` |
| `blackboard` | `agents/blackboard/` | `blackboard_dynamic_memo` | `test_blackboard.py` |
| `meta_controller` | `agents/meta_controller/` | `meta_controller_coding_route` | `test_meta_controller.py` |
| `ensemble` | `agents/ensemble/` | `ensemble_invest` | `test_ensemble.py` |
| `memory` | `agents/memory/` | `memory_allergy` | `test_memory.py` |
| `graph_memory` | `agents/graph_memory/` | `graph_memory_path` | `test_graph_memory.py` |
| `tot` | `agents/tot/` | `tot_river_puzzle` | `test_tot.py` |
| `dry_run` | `agents/dry_run/` | `dry_run_publish` | `test_dry_run.py` |
| `self_improve` | `agents/self_improve/` | `self_improve_email` | `test_self_improve.py` |
| `metacognitive` | `agents/metacognitive/` | `metacognitive_medical_risk` | `test_metacognitive.py` |
