# my_agent 可执行课表

> 当前 Step 见 [README.md](./README.md)。原则 [PRINCIPLES.md](./PRINCIPLES.md)。代码怎么长 [PRINCIPLES#growth](./PRINCIPLES.md#growth)。Agent [AGENT.md](./AGENT.md)。

## 如何使用

1. 读 README `Current step`
2. **Do** → **Verify** → 更新 README
3. 卡住 ≥30min → `docs/reflect/` 或问 Agent

**禁止：** 一步两文件；用 `sNN_*` / `stages/` 路径（见 [PRINCIPLES#growth](./PRINCIPLES.md#growth)）。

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

### Step 002 — 读六个问题 + MATRIX 00→01 ✅

- **Read:** DEMO L35–44；[MATRIX](../../docs/evolution/MATRIX.md) 00→01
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
  cd /home/ray/Storage/codes/agent-arch-evol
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

### Step 008 — 对照 arch-run 00

- **Verify:** `DEEPSEEK_API_KEY=... uv run arch-run 00 --scenario default`
- **Done when:** reflect 含与 arch-run 差异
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

- **Do:** 手写 `tests/my_agent/conftest.py`（test harness）+ `test_llm_live.py`
- **Write:** `tests/my_agent/conftest.py` — 骨架（须自己补全逻辑）:

```python
# ROOT = repo root (parents[2] from this file)
# load_dotenv(ROOT / ".env")

# AGENT_MODULES: capability str -> import path (Step 015+ 可迁 registry)
#   "single_shot" -> "my_agent.agents.single_shot"
#   随 capability 毕业逐个追加

# @pytest.fixture(scope="session") llm_api_key — skip if no DEEPSEEK_API_KEY

# @pytest.fixture evolution_prompts — load scenarios/evolution.yaml fixtures

# @pytest.fixture run_agent(capability, fixture_id) -> mod.run(message)
#   importlib.import_module; message from fixture id
```

- **断言：** mirror evolution pass signal，不 mirror 实现
<!-- learner-only: tutor must not quote assertion keys in chat -->
- **Verify:** `DEEPSEEK_API_KEY=... uv run pytest tests/my_agent/test_llm_live.py -m live -v`
- **Unlock:** Step 015

### Step 015 — registry + pyproject

- **Write:** `registry.py`（`AGENTS` 含 `single_shot`）+ `pyproject.toml`；conftest 改调 `registry.run_agent`
- **Verify:** `uv run python -c "from my_agent.registry import run_agent; print('import ok')"`
- **Unlock:** Step 016

---

## Phase M2 — reflection（016–020）

按 [PRINCIPLES §Capability 循环](./PRINCIPLES.md#capability-循环)；Step 018 起用 **包** `agents/reflection/`（见 [PRINCIPLES#growth](./PRINCIPLES.md#growth)）。

### Step 016 — Read

- **Read:** DEMO L119–222；MATRIX 00→01；`code_quality_00_01`
- **Unlock:** Step 017

### Step 017 — Design

- **Write:** `docs/design/reflection.md`
- **Unlock:** Step 018

### Step 018 — Implement

- **Write:** `agents/reflection/__init__.py`, `agents/reflection/run.py`（三步 pipeline）
- **Unlock:** Step 019

### Step 019 — Verify

- **Write:** `tests/my_agent/test_reflection.py`
- **Verify:** `DEEPSEEK_API_KEY=... uv run pytest tests/my_agent/test_reflection.py -m live -v`
- **Unlock:** Step 020

### Step 020 — Reflect

- **Write:** `docs/reflect/reflection.md`；至少一次失败；然后可看 `architectures/01_*`
- **Unlock:** Step 021

---

## Phase M3 — tool_use（021–025）

### Step 021 — Read | DEMO L224–285, MATRIX 01→02, `realtime_price_01_02`
### Step 022 — Design | `docs/design/tool_use.md`
### Step 023 — Implement | `agents/tool_use.py`
### Step 024 — Verify | `tests/my_agent/test_tool_use.py`
### Step 025 — Reflect | `docs/reflect/tool_use.md` → Step 026

---

## Phase M4 — react（026–030）

### Step 026 — Read | DEMO L286–348, MATRIX 02→03, `multi_hop_research_02_03`
### Step 027 — Design | `docs/design/react.md`
### Step 028 — Implement | `agents/react.py` + `core/loop.py`（先写错误版再修）
### Step 029 — Verify | `tests/my_agent/test_react.py`
### Step 030 — Reflect | `docs/reflect/react.md` → Step 031

---

## Phase M5 — planning（031–036）

### Step 031 — Read | DEMO L349–448, MATRIX 03→04, `ordered_revenue_03_04`
### Step 032 — Design | `docs/design/planning.md`
### Step 033 — Implement | `agents/planning/` 包（planner + executor）
### Step 034 — Verify | `tests/my_agent/test_planning.py`
### Step 035 — Reflect | `docs/reflect/planning.md` — 含 Agno 切换前结构反思
### Step 036 — arch-run 04 | `uv run arch-run 04 --scenario default` → Step 037

---

## Capability 索引表（037–091）

展开为 [PRINCIPLES §Capability 循环](./PRINCIPLES.md#capability-循环) 五步法。Pass signal 见 [附录](#附录capability--evolution) + [MATRIX](../../docs/evolution/MATRIX.md)。

| Steps | Capability | DEMO | Fixture / Test |
|-------|------------|------|----------------|
| 037–041 | planning_agno | L48–94 | 同 planning fixture |
| 042–046 | pev | L449–578 | `flaky_employee_04_06` |
| 047–051 | blackboard | L665–761 | `dynamic_memo_05_07` |
| 052–056 | meta_controller | L762–828 | `coding_route_07_11` |
| 057–061 | ensemble | L829–891 | `invest_ensemble_13` |
| 062–066 | memory | L892–971 | `allergy_memory_08` |
| 067–071 | graph_memory | L972–1044 | `graph_path_08_12` |
| 072–076 | tot | L1045–1101 | `river_puzzle_09` |
| 077–081 | dry_run | L1159+ | `publish_gate_14` |
| 082–086 | self_improve | L1275+ | `email_loop_01_15` |
| 087–091 | metacognitive | L1214+ | `medical_risk_17` |

---

## Phase M15 — 综合（092–094）

### Step 092 — LESSONS.md

- **Write:** `LESSONS.md` — Minimal vs Agno（≥3 条）
- **Unlock:** Step 093

### Step 093 — TOPOLOGY.md

- **Write:** capability 演进图（非 NN 编号文件夹）
- **Unlock:** Step 094

### Step 094 — DECISION_TREE.md

- **Write:** 何时升级 architecture 决策树

---

## 毕业标准

- 每 capability：`docs/design` + agent 代码 + `docs/reflect` + pytest
- 至少一次 fixture 失败后再 pass
- answer key 仅在 reflect 后

---

## 附录：Capability ↔ Evolution

**只用于** 毕业评测与 `arch-run` 对照。代码目录用 **capability 名**，不用 `sNN_*`。

| Capability | 代码路径（生长阶段） | arch-run | MATRIX edge | my_agent 测试（示例） |
|------------|---------------------|----------|-------------|----------------------|
| `single_shot` | `agents/single_shot.py` | 00 | (baseline) | inline Step 005 |
| `reflection` | `agents/reflection/` | 01 | 00→01 | `test_reflection.py` |
| `tool_use` | `agents/tool_use.py` | 02 | 01→02 | `test_tool_use.py` |
| `react` | `agents/react.py` | 03 | 02→03 | `test_react.py` |
| `planning` | `agents/planning/` | 04 | 03→04 | `test_planning.py` |
| `planning_agno` | `agents/planning_agno/` | 04 | — | 与手写 planning 行为对比 |
| `pev` | `agents/pev/` | 06 | 04→06 | `test_pev.py` |
| `blackboard` | `agents/blackboard/` | 07 | 05→07 | `test_blackboard.py` |
| `meta_controller` | `agents/meta_controller/` | 11 | 07→11 | `test_meta_controller.py` |
| `ensemble` | `agents/ensemble/` | 13 | *→13 | `test_ensemble.py` |
| `memory` | `agents/memory/` | 08 | 08 | `test_memory.py` |
| `graph_memory` | `agents/graph_memory/` | 12 | 08→12 | `test_graph_memory.py` |
| `tot` | `agents/tot/` | 09 | 04→09 | `test_tot.py` |
| `dry_run` | `agents/dry_run/` | 14 | *→14 | `test_dry_run.py` |
| `self_improve` | `agents/self_improve/` | 15 | 01→15 | `test_self_improve.py` |
| `metacognitive` | `agents/metacognitive/` | 17 | *→17 | `test_metacognitive.py` |

Pass signal 详见 [`docs/evolution/MATRIX.md`](../../docs/evolution/MATRIX.md)。
