"""CLI: uv run arch-run <id> [--message ...] [--scenario default]"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml
from dotenv import load_dotenv

from agent_arch_evol.architectures.registry import get_architecture, list_architectures
from agent_arch_evol.eval.harness import run_arch

ROOT = Path(__file__).resolve().parents[2]
SCENARIOS_PATH = ROOT / "scenarios" / "default.yaml"


def _load_scenario(arch_id: str, scenario_name: str) -> str | None:
    if not SCENARIOS_PATH.exists():
        return None
    data = yaml.safe_load(SCENARIOS_PATH.read_text()) or {}
    scenarios = data.get("scenarios", {})
    arch_key = arch_id.zfill(2) if arch_id.isdigit() else arch_id
    entry = scenarios.get(arch_key) or scenarios.get(arch_id)
    if entry is None:
        return None
    if isinstance(entry, dict):
        return entry.get(scenario_name) or entry.get("default")
    return str(entry)


def cmd_list(_: argparse.Namespace) -> int:
    for entry in list_architectures():
        primitives = ", ".join(entry.primitives)
        print(f"{entry.id}  {entry.folder:<25}  {entry.title:<30}  [{primitives}]")
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    entry = get_architecture(args.arch)
    message = args.message
    if not message and args.scenario:
        message = _load_scenario(entry.id, args.scenario)
    if not message:
        print("Error: provide --message or --scenario with a defined prompt.", file=sys.stderr)
        return 1

    result = run_arch(entry.id, message)
    if result.error:
        print(f"[{entry.id} {entry.slug}] not ready: {result.error}", file=sys.stderr)
        return 2
    print(result.output)
    return 0


def main(argv: list[str] | None = None) -> int:
    load_dotenv(ROOT / ".env")
    parser = argparse.ArgumentParser(prog="arch-run", description="Run agent architectures")
    sub = parser.add_subparsers(dest="command", required=True)

    list_p = sub.add_parser("list", help="List all architectures")
    list_p.set_defaults(func=cmd_list)

    run_p = sub.add_parser("run", help="Run an architecture by id or slug")
    run_p.add_argument("arch", help="Architecture id (01) or slug (reflection)")
    run_p.add_argument("--message", "-m", help="User message / task prompt")
    run_p.add_argument("--scenario", "-s", default="default", help="Scenario key from scenarios/default.yaml")
    run_p.set_defaults(func=cmd_run)

    # Allow `arch-run 01` as shorthand for `arch-run run 01`
    if argv is None:
        argv = sys.argv[1:]
    if argv and argv[0] not in ("list", "run", "-h", "--help") and not argv[0].startswith("-"):
        argv = ["run", *argv]

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
