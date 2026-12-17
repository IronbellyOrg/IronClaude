observation-kind: string
producer-count: 11 (grep of the status words `settled|already_final|none_found|clear|flagged|EVIDENCE ok` in settle.sh printers; rows = hits grouped by step)

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
| P1 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:813 | `issue_out already_final how=already_closed` (issue step, closed issue) | exit 0 in issue_out (:229) | after load_pr (:801) | yes | stdout line | yes |
| P2 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:823 | `do_close already_there` (marker found: close issue) | do_close :689-706 | after load_pr (:801) | yes | stdout + gh issue close | yes |
| P3 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:832 | `write_done` / `write_not_done` (note post + close) | :717-753 | after load_pr (:801) | yes | gh issue comment | yes |
| P4 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:883 | `issue_out clear how=not_closing` (audit) | issue_out :229 | after load_pr (:875) | yes | stdout line | yes |
| P5 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:890 | `issue_out clear how=done` (audit) | issue_out :229 | after load_pr (:875) | yes | stdout line | yes |
| P6 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:891 | `issue_out flagged how=remaining` (audit) | issue_out :229 | after load_pr (:875) | yes | stdout line | yes |
| P7 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1076 | `EVIDENCE ok ...` (evidence) | exit 0 :1077 | after mktemp EV_DIR (:947) | yes | stdout line + dir | yes |
| P8 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1108 | `ENTRY already_final how=issue_open` | exit 0 :1109 | no PR read at all | yes | stdout line | yes |
| P9 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1116 | `superclaude orchestrator report-entry --key --closed` then `ENTRY settled/already_final/none_found` (:1122-1130) | exit 0 | no PR read at all | yes | stdout line + report write | yes |
| P10 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1245 | `TASK already_final` | task_out :1144-1154 | no PR read at all | yes | stdout line | yes |
| P11 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1247 | `orca orchestration task-update ... --result "merged $GH_REPO#$PR"` then `TASK settled` (:1252) | task_out | no PR read at all | yes | orca task state | yes |

## Mechanism rows

(none)
