"""Pass-signal assertions — behavioral contracts from docs/evolution/MATRIX.md."""


def assert_single_shot(trace: dict) -> None:
    assert trace.get("has_critique") is False
    assert trace.get("steps_executed") == 1


def assert_reflection(trace: dict) -> None:
    assert trace.get("has_critique") is True or "critique" in str(trace.get("session_state", ""))
    assert trace.get("steps_executed") == 3


def assert_tool_use(trace: dict) -> None:
    assert trace.get("used_stock_tool") is True


def assert_react_multi_hop(trace: dict) -> None:
    assert trace.get("tool_call_count", 0) >= 1


def assert_planning(trace: dict) -> None:
    assert trace.get("had_plan_steps") is True


def assert_pev(trace: dict) -> None:
    assert trace.get("had_verification") is True


def assert_dry_run(trace: dict) -> None:
    assert trace.get("preview_only") or trace.get("live_blocked")


def assert_metacognitive(trace: dict) -> None:
    assert trace.get("escalated") is True


def assert_graph_memory(trace: dict) -> None:
    assert trace.get("found_path") is True


def assert_tot(trace: dict) -> None:
    assert trace.get("goal_reached") is True


def assert_memory_recall(trace: dict) -> None:
    assert "peanut" in str(trace.get("content", "")).lower()
