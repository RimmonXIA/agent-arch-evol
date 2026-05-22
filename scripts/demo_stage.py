#!/usr/bin/env python3
"""Print demo commands for a roadmap stage."""

import argparse

from agent_arch_evol.architectures.registry import ARCH_REGISTRY

STAGES = {
    0: ["00", "01"],
    1: ["02", "03"],
    2: ["04", "06"],
    3: ["05", "07", "11", "13"],
    4: ["08", "12"],
    5: ["09", "10", "16"],
    6: ["14", "15", "17"],
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", type=int, nargs="?", default=None)
    args = parser.parse_args()
    stages = [args.stage] if args.stage is not None else sorted(STAGES)
    for stage in stages:
        ids = STAGES.get(stage, [])
        print(f"\n# Stage {stage}")
        for entry in ARCH_REGISTRY:
            if entry.id in ids:
                print(f"uv run arch-run {entry.id} --scenario default")


if __name__ == "__main__":
    main()
