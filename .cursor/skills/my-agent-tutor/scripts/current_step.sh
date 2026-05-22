#!/usr/bin/env bash
# Parse Current step from src/my_agent/README.md. Prints 3-digit step or "000".
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../../../.." && pwd)"
README="${ROOT}/src/my_agent/README.md"

if [[ ! -f "$README" ]]; then
  echo "000"
  exit 0
fi

step="$(grep -E 'Current step:' "$README" | head -1 | grep -oE '[0-9]+' | head -1 || true)"
if [[ -z "$step" ]]; then
  echo "000"
else
  printf '%03d' "$step"
fi
