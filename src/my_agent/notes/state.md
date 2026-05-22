# State
**State** is the other half of the diagram — the **named data slots** your pipeline reads and writes as it runs.

## State vs topology

| | **Topology** | **State** |
|---|-------------|-----------|
| **What** | Order of steps (boxes + arrows) | Named fields holding data between steps |
| **single_shot** | `user → LLM → answer` | `{ final }` only |
| **reflection** | `draft → critique → refine` | `{ draft, critique, refined }` |

Topology = **when** things run.  
State = **what exists** after each step that later steps need.

---

## WHY

**single_shot:** One LLM call → one answer. Nothing intermediate to pass on. State is just the final output.

**reflection:** Step 3 (refine) needs **both** the original draft **and** the critique. Those are two different artifacts from two different steps.

You *could* cram everything into one growing chat history and never name fields. That still “works,” but then:

- You can’t tell “critique” apart from “final answer” in your trace
- A router/verifier later can’t say “if `critique.has_errors` → go back to draft”
- The evolution test checks for explicit `draft` / `critique` / `refined` in `session_state`, not “somewhere in the messages”

State = **making intermediate results first-class**, not buried in context.

---

## HOW (concrete)

A plain dict (or Pydantic model) that lives for the whole `run()`:

```python
state = {"draft": None, "critique": None, "refined": None}

# step 1
state["draft"] = llm_call(...)

# step 2 — reads draft, writes critique
state["critique"] = llm_call(f"Review: {state['draft']}")

# step 3 — reads both, writes refined
state["refined"] = llm_call(f"Draft: ... Critique: ...")
return state["refined"]
```

Each step: **read state → LLM → write state**.  
Your topology diagram stays the same; add the field names on the arrows or beside each box.
