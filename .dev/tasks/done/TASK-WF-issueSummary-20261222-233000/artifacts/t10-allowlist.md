# Task 10: why each allowlist entry is not a creation instruction

The allowlist in `tests/skills/test_issue_worker_agents.py` (`REFUSED_NAME_ALLOWLIST`) holds 18 entries, keyed by file and the SHA-256 digest of the exact line. A changed line gets a new digest, so an edit that adds a write instruction is flagged again; `test_every_allowlist_entry_still_matches_a_real_line` fails on a stale entry.

- `sc-crash-recovery/SKILL.md` line 120, `sc-troubleshoot-protocol/SKILL.md` lines 325 and 674 (one entry, same text), `diagnosability-audit.md` line 347: they name `refs/report-template.md`, the report template the skill reads. The helper does not create it.
- `sc-troubleshoot-protocol/SKILL.md` lines 232, 299, 566, 591 and `diagnosability-audit.md` line 199: they describe what goes into the report or read the published report as the source of another file (for example `remediation-source.md`). The report itself is written only as `REPORT.md.draft` (Wave 5 goal and the publication barrier).
- `sc-workflow-protocol/refs/remediation.md` lines 59 and 73 and its plugin copy: `--review <REPORT.md>` names a review report passed in as input.
- `commands/troubleshoot.md` lines 56, 62 and 118: they say where the published report lives or give a usage example comment; the Write list of that command names `REPORT.md.draft`.
- `commands/cli-eval.md` line 83: `summary.md` is written by the Python run reporter and the agent only reads it.
- `rules/core/ib_agent_core.md` lines 402 and 422: `report_templating.md` is an existing rules file the agent reads.

No real write instruction was found outside the allowed files.
