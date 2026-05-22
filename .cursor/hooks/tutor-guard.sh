#!/usr/bin/env bash
# preToolUse / beforeReadFile / subagentStart — unified tutor guards.
set -euo pipefail

input="$(cat)"

if echo "$input" | grep -qiE 'override tutor|Agent 代写'; then
  echo '{"permission": "allow"}'
  exit 0
fi

# --- subagentStart: block bulk scaffold ---
if echo "$input" | grep -qiE '"subagentType"|subagent_type|subagentStart'; then
  if echo "$input" | grep -qiE 'scaffold.*my_agent|my_agent.*scaffold|implement.*M0.*M4'; then
    echo '{"permission":"deny","user_message":"Blocked bulk scaffold. Use CURRICULUM one step (say next)."}'
    exit 0
  fi
fi

# --- beforeReadFile: answer key ---
path=""
if command -v jq >/dev/null 2>&1; then
  path="$(echo "$input" | jq -r '.file_path // .path // .tool_input.path // empty' 2>/dev/null || true)"
else
  path="$(echo "$input" | grep -oE '(src/agent_arch_evol/architectures/|src/my_agent/)[^"]+' | head -1 || true)"
fi

if echo "$path" | grep -q 'src/agent_arch_evol/architectures/'; then
  cat <<'EOF'
{"permission":"ask","user_message":"Answer key — open only after stage REFLECT + fixture pass. Continue?","agent_message":"See src/my_agent/AGENT.md"}
EOF
  exit 0
fi

# --- preToolUse: ghost-write (Write/Edit/StrReplace) ---
if echo "$input" | grep -qiE 'Write|StrReplace|Edit'; then
  if command -v jq >/dev/null 2>&1; then
    wpath="$(echo "$input" | jq -r '.tool_input.path // .input.path // .path // empty' 2>/dev/null || true)"
    [[ -z "$wpath" ]] && wpath="$(echo "$input" | jq -r '.tool_input.file_path // .input.file_path // empty' 2>/dev/null || true)"
    path="${wpath:-$path}"
  fi
  if echo "$path" | grep -qE 'src/my_agent/(core|stages|tests/my_agent)/'; then
    cat <<EOF
{"permission":"deny","user_message":"Ghost-write blocked. Say 'override tutor' to bypass.","agent_message":"See src/my_agent/AGENT.md — hint only for ${path}."}
EOF
    exit 0
  fi
fi

echo '{"permission": "allow"}'
exit 0
