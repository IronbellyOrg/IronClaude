argv: sh -c 'cd .dev/eval-workspaces/exp-cost-recording && PYTHONDONTWRITEBYTECODE=1 uv run --no-project python -m expcost.survey "$HOME/.claude/projects" --limit 100'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=14 of=14 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-134114/t2-survey-20261226T151921Z-56cad169.log sha256=56cad169bac5a32d4455a12848ba551e90967b9afc98d1762ba59a81a45a5d69 bytes=1147 lines=14 redactions=0
@@ raw 1-14 sha256=56cad169bac5a32d4455a12848ba551e90967b9afc98d1762ba59a81a45a5d69
files: 4514
session_files: 100
bad_json_lines: 0
by_type: {"agent-name": 40343, "api-request": 84601, "api-request-blob": 121637, "api-request-route": 56301, "api-request-shape": 5209, "assistant": 230450, "atis-latch": 48294, "attachment": 624798, "call-started": 44507, "cost-state": 156, "custom-title": 48294, "file-history-delta": 7088, "file-history-snapshot": 3928, "fork-context-ref": 10, "last-prompt": 48338, "mode": 48294, "permission-mode": 48294, "pr-link": 26652, "queue-operation": 6785, "system": 7422, "tools-used": 878, "user": 178674}
unknown_types: {"fork-context-ref": 10}
unknown_types_with_usage: {}
assistant: {"cwd": 230450, "message.id": 230450, "non_synthetic": 230400, "non_synthetic_complete": 230400, "records": 230450, "requestedModel": 230400, "synthetic": 50, "timestamp": 230450, "usage_all_four": 230450}
user_tool_result: 164065
user_tool_result_error: 6739
user_with_agentId: 4444
helper_ids: 4444
helper_ids_with_file: 4414
cost_state_with_modelUsage: 156
progress_writes: {"Bash": {"error": 72, "none": 0, "ok": 1035}, "Edit": {"error": 15, "none": 0, "ok": 110}, "Write": {"error": 0, "none": 0, "ok": 36}}
