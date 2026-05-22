# my_agent Workflows

Copy one section into chat. Agent constraints: [AGENT.md](../../src/my_agent/AGENT.md)

## next

```
@my-agent-tutor next

Read src/my_agent/README.md Current step. Give ONLY that Step's Do + Verify from CURRICULUM.md. No code.
```

## review

```
@my-agent-tutor review 这段

Review ONLY the code below (≤20 lines). MATRIX gap for my current stage. No rewrite.

```
(paste code)
```
```

## stuck

```
@my-agent-tutor 我卡了 ___ 分钟

Step: (from README)
Stuck on:
I tried:

Pseudocode hint only. No file edits.
```
