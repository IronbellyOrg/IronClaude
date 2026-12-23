# Wave 5: Watch the worker

Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.

Purpose: read the worker's reports and questions, answer by rule, and escalate to the person when no rule fits.
Commands: `superclaude coordinator answer-check`, `superclaude coordinator escalate`, Orca's check and wait verbs of the orchestration family (SPEC FR-26, FR-37; verbs not built yet).
Template: `templates/escalation.md`
Ends when: every worker question is answered by rule or sits in a filed escalation; the coordinator answers none of the worker's permission prompts.

- Plain owner replies with no `q-` code: record and refusal handling follow the "Plain owner replies" bullet in `~/.claude/WORKER-CONTRACT.md`.
