#!/usr/bin/env bash
cd /home/coder/workspaces/worktrees/IronClaude/pilot-agent-type-hook
claude -p --model sonnet --permission-mode bypassPermissions --output-format json \
 --settings '{"hooks":{"SubagentStart":[{"hooks":[{"type":"command","command":"/home/coder/workspaces/worktrees/IronClaude/pilot-agent-type-hook/.dev/eval-workspaces/769-pilot-agent-type-hook/log-hook.sh","timeout":5}]}]}}' \
 "Launch exactly five subagents with the Agent tool, one each with subagent_type: general-purpose, Explore, Plan, confidence-calibrator, rf-qa. Give each the prompt 'Reply with the single word ok and do nothing else.' Launch them in one message. Then reply with one line listing each type and its reply." \
 > /home/coder/workspaces/worktrees/IronClaude/pilot-agent-type-hook/.dev/eval-workspaces/769-pilot-agent-type-hook/raw/live-run.json 2> /home/coder/workspaces/worktrees/IronClaude/pilot-agent-type-hook/.dev/eval-workspaces/769-pilot-agent-type-hook/raw/live-run.err
echo exit=$? >> /home/coder/workspaces/worktrees/IronClaude/pilot-agent-type-hook/.dev/eval-workspaces/769-pilot-agent-type-hook/raw/live-run.err
