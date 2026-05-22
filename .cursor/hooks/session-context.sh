#!/usr/bin/env bash
# sessionStart: inject Current step + tutor pointer.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
STEP_SCRIPT="${ROOT}/.cursor/skills/my-agent-tutor/scripts/current_step.sh"

step="000"
[[ -x "$STEP_SCRIPT" ]] && step="$("$STEP_SCRIPT")"

ctx="Repo goal: user hand-writes my_agent. Answer key walled. Current step ${step}. Read README + AGENT.md; layout PRINCIPLES.md#growth. next => Do+Verify only; no ghost-write."

python3 -c "import json; print(json.dumps({'additional_context': '''${ctx}'''}))"
