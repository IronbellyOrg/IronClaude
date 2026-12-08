# T5 reference check for docs/reference/review-panel-callers.md

Checked 2026-12-02 against HEAD = origin/integration = 1148b90fab69851192de71e8073d09910b3e5d26 (the commit named in the document, line 3).
Method: every cited path tested with `[ -e ]`, every cited line read with `sed -n`, and each claimed call read as an instruction or registration (not a test, comment or working note).

| Reference | Result |
|---|---|
| `src/superclaude/cli/review/__init__.py` lines 14, 24, 25, 33 (group, `lint_cmd`, `estimate_cmd`, import loader) | OK |
| `lint_cmd.py`, `estimate_cmd.py` in `src/superclaude/cli/review/` | ABSENT, as the document says |
| `panel_cmd.py`, `panel.py`, `merge_cmd.py`, `ledger_cmd.py`, `ledger.py`, `telemetry.py`, `telemetry_cmd.py`, `cluster_cmd.py`, `verify_cmd.py`, `manifest_cmd.py`, `safety_cmd.py`, `fixcheck_cmd.py` | OK, all exist |
| `ledger.py` line 17 (`SCHEMA = "review-ledger/1"`), 19 (`STATUSES`), 93-96 (`_decision`) | OK |
| `telemetry.py` line 17 (`SCHEMA_VERSION = "review-telemetry/1"`) | OK |
| `spec-panel.md` line 266 heading "Review-loop prompts (hard gate)", 268 instruction | OK (instruction in the command) |
| `document_review_loop_prompts.md` line 68 heading "Review panel", text line 70 (resolve, merge, ledger revise) | OK (instruction text) |
| `sc-reflect-protocol/SKILL.md` lines 309, 311, 313, 317, 338, 340, 345 | OK (each is protocol instruction text) |
| `sc-workflow-protocol/SKILL.md` lines 87, 91, 95 | OK (Wave 4 instruction; call with defaults, quick adds `--depth quick`) |
| `sc-cli-eval-protocol/SKILL.md` lines 81, 83-84, 85, 86 | OK (command call at 83-84) |
| `sc-implement-protocol/SKILL.md` lines 197 and 204; `refs/managed-workspace.md` lines 46 and 65; `rf-qa.md` line 399; `rf-qa-qualitative.md` line 806 (found by the T5 review; a search of `src/superclaude/**/*.md` for `superclaude review ` lists exactly six files, all now cited) | OK |
| `sc-spec-panel-stoprule-protocol/SKILL.md` lines 3, 36; `commands/spec-panel-stoprule.md`; `scripts/stoprule.py` | OK, all tracked (`git ls-files`) |
| `install_retired_data.py` lines 16, 22, 25, 27, 49, 52, 63, 72 | OK |
| Commits `956f49642` (#629), `af5fb69eb` (#632), `ccd724c6b` (#633), `f0dc30801` (#1048), `5d5040099` (#1035) | OK, subjects match |
| `p17/ledger.json` lines 4-18; `ledgerv1.py` docstring lines 1-59; `runtime-surface.md` lines 106-108; reflect `SKILL.md` line 539; `refs/ledger.md` | OK (read by the T3 review and again here) |

Pull requests 951 and 953 (checked with `gh pr view <n> --repo IronbellyOrg/IronClaude --json state`): both OPEN. The document does not mention them, so it needs no change.

Result: no reference is marked wrong. One wording fix made during this check: the sentence "This page's issue neither implements nor removes them" became "This page documents them; it neither implements nor removes them."
