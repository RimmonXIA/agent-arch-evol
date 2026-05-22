#!/usr/bin/env bash
# preToolUse / beforeReadFile / subagentStart — unified tutor guards.
set -uo pipefail

input="$(cat || true)"

if echo "$input" | grep -qiE 'override tutor|Agent 代写'; then
  echo '{"permission": "allow"}'
  exit 0
fi

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
STEP_SCRIPT="${ROOT}/.cursor/skills/my-agent-tutor/scripts/current_step.sh"
if [[ -x "$STEP_SCRIPT" ]]; then
  "$STEP_SCRIPT" >/dev/null 2>&1 || true
fi

if echo "$input" | grep -qiE '"subagentType"|subagent_type|subagentStart'; then
  if echo "$input" | grep -qiE 'scaffold.*my_agent|my_agent.*scaffold|implement.*M0.*M4'; then
    echo '{"permission":"deny","user_message":"Blocked bulk scaffold. Use CURRICULUM one step (say next)."}'
    exit 0
  fi
fi

path=""
cmd=""
if command -v jq >/dev/null 2>&1; then
  path="$(echo "$input" | jq -r '.file_path // .path // .tool_input.path // .tool_input.file_path // empty' 2>/dev/null || true)"
  cmd="$(echo "$input" | jq -r '.tool_input.command // .input.command // .command // empty' 2>/dev/null || true)"
else
  path="$(echo "$input" | grep -oE 'src/my_agent/[^"]+' | head -1 || true)"
  cmd="$(echo "$input" | grep -oE '"command"[[:space:]]*:[[:space:]]*"[^"]*"' | head -1 | sed 's/.*"\([^"]*\)"$/\1/' || true)"
fi

is_learner_path() {
  echo "$1" | grep -qE 'src/my_agent/(core|agents)|src/my_agent/registry\.py|tests/my_agent/' || false
}

is_learner_shell() {
  echo "$1" | grep -qiE '(>>|tee|cat[[:space:]]*>|sed[[:space:]]*-i|cp[[:space:]]|mv[[:space:]]|install[[:space:]]|touch[[:space:]]).*(src/my_agent/(core|agents)|src/my_agent/registry\.py|tests/my_agent/)' || false
}

if echo "$input" | grep -qiE 'Write|StrReplace|Edit'; then
  if echo "$path" | grep -qE 'src/my_agent/README\.md'; then
    echo '{"permission":"deny","user_message":"Learner updates Current step in README themselves.","agent_message":"See src/my_agent/AGENT.md"}'
    exit 0
  fi
  if is_learner_path "$path"; then
    echo "{\"permission\":\"deny\",\"user_message\":\"Ghost-write blocked. Say override tutor to bypass.\",\"agent_message\":\"See src/my_agent/AGENT.md — hint only for ${path}.\"}"
    exit 0
  fi
fi

if echo "$input" | grep -qiE 'Shell'; then
  if is_learner_shell "$cmd"; then
    echo "{\"permission\":\"deny\",\"user_message\":\"Shell ghost-write blocked on learner paths.\",\"agent_message\":\"Blocked command.\"}"
    exit 0
  fi
fi

echo '{"permission": "allow"}'
exit 0
