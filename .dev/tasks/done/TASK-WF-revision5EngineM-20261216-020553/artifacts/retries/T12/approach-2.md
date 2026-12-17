Implementer claims (not evidence):
- Built: the G08 `cli: asks` step (keys engine_module, legacy_job, enabled, last_scan_at, lapsed, problem; exit rule; retire-net named as never run) and the `cli: engine` result (three modules); ran make sync-dev and make verify-sync.
- Why: the plan's Constraints give the net-status statement and Task 12 asks for those two edits plus the final checks.
- AC1 and AC2 believed met (searches 0 hits; verify-sync passes; 13722 tests pass, only the two known failures).
- AC3: ruff check, lint-architecture and the Python format check pass; `ruff format --check src tests` as a whole fails on six Markdown files this branch never touched (git diff against HEAD is empty for them).
- The only repair that would make that clause pass is to reformat those six installed Markdown files; ruff's Markdown formatter rewrites `{{SC_PLACEHOLDER:name}}` to `{{SC_PLACEHOLDER: name}}` in at least one of them (`src/superclaude/examples/release-spec-template.md:142`, as the format check's own diff shows), which would break the release-spec placeholders, and the files are outside the task's named files. I did not do it.
- The plan cannot be edited mid-run (E-PLAN-CHANGED), so the AC text cannot be corrected here.
