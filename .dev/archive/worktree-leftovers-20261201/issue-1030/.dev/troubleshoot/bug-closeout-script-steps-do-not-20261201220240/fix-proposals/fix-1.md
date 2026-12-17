# Fix 1 (from Tier 1 root-cause-analyst and the Tier 2 root-cause-analyst): one shared `require_merged` function

## Problem statement
`settle.sh` (src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh) tests no merge state in any of its five PR steps (issue, audit, evidence, entry, task). `load_pr` (:759-769) requests `mergedAt` and tests only for a JSON object; `cmd_evidence` (:956) never refuses; `cmd_entry` (:1084-1137) has no PR argument; `cmd_task` (:1158-1253) never reads PR state. An open or closed-unmerged PR reaches printers and writes.

## Proposed change
Add one function `require_merged <pr-json-or-empty>` next to `load_pr`. Given JSON it tests `(.mergedAt // "") != ""`; given nothing it reads `gh pr view "$PR" --repo "$GH_REPO" --json mergedAt` itself. A failed read or non-object answer keeps the step's lookup token. An empty `mergedAt` prints `why=not_merged` through the step's own printer, exits 1, writes nothing.
- issue and audit: `require_merged "$PRJ"` right after `load_pr` (:801, :875), before `find_issue`; set `ISSUE_N=$OPT_ISSUE` first.
- evidence: after `resolve_repo` (:944), before `mktemp` (:947), an additional PR read.
- task: after `resolve_repo` (:1186), before the `not_reached` branch (:1194).
- entry: add required `--pr N` and `resolve_repo`; call after the `--match differs` check (:1103), before `--issue-open` (:1107).
New closed token `not_merged` in refs/settle.md (:25, :28, :32, :36, new row after :61), refs/result.md:27, templates/result.md:12, SKILL.md, docs/designs/sc-closeout.md, `AUDIT_WHY_TOKENS`. Plugin twin copied from src.

## Evidence
- settle.sh:763-765, :801, :875, :956, :1084-1137, :1160, :1247 (all read by four agents).
- Existing differs gates :792, :869, :940, :1103, :1183.

## Risks
- Required `entry --pr` breaks tests that call entry without it (`:2901`, `:2905`, `:3134`).
- A new read before `mktemp` in evidence inserts a gh call ahead of `calls[:5] == EXPECTED_EVIDENCE_CALLS` (tests/skills/test_closeout_protocol.py:2607).
- A gate before the `not_reached` branch changes `:3013-3019` (task with no PR in the world expects `not_reached`).
- A new top-level function is invisible to the source scan at `:4097-4109`, which reads only the bodies of `cmd_audit`, `load_pr`, `find_issue`, `read_issue`.

## Test plan
Open and closed-unmerged target PR for each of the five steps asserting `escalated why=not_merged`, exit 1, no writes; unreadable-PR cases; `--match differs` precedence; merged happy path unchanged.

## Documented constraints to honor

## Restrictions / decisions that constrain the fix

- `src/superclaude/skills/sc-closeout-protocol/SKILL.md:62` (wave 1 truth check) — "Only `MERGED` goes on. ... nothing is written"
- `src/superclaude/skills/sc-closeout-protocol/SKILL.md:63` (--match precedence) — "With `differs` each step prints `escalated why=merge_differs` and writes nothing, so the rule lives in the script."
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:36` (write set) — "# Writes  : gh issue comment and gh issue close for the issue, and the Orca task update."
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md:3` (closed why tokens) — "`scripts/settle.sh check` reads the escalation table below at run time, so keep the table format exact."
- `docs/designs/sc-closeout.md:59` (decision D3) — "The skill writes only after a verdict of `MERGED`."
- `tests/skills/test_closeout_protocol.py:3736` (source scan) — NEVER_IN_A_SCRIPT forbids worker-*, gh pr merge, git push/commit/add, gh issue reopen/edit, gh api -X in settle.sh and branch-landed.sh
- `tests/commands/test_closeout_command.py:135` (plugin parity) — the plugin mirror of the whole closeout skill must be a byte copy of src

## Re-frame signals

- The documented contract is that nothing is written unless the PR is MERGED, and that the "rule lives in the script" for match=differs; the symptom is a deviation from D3 at the script level, not documented behaviour. A code change is consistent with the docs.
- Fix must keep new reason tokens inside the closed sets that `check` reads from refs/settle.md, and must be mirrored byte-for-byte into plugins/superclaude/skills/sc-closeout-protocol/ (this checkout already differs, per the analysis).
