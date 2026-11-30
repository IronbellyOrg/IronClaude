# Codebase context (Wave 2A, quality_tier: primary)

Tools: `mcp__litellm__augment_code-augment_code_search` (two queries, branch `integration`) plus one read-only `ls`/`grep` to confirm what `src/` holds. Search sees pushed code only; the repo checkout at `44e877319` was used for the file checks.

## What the search found

- Archived variant commands, skills, scripts and designs under `.dev/experiments/346-validation/phase5/final-bundle/builds/{diffgate,ledger,ponytail,stoprule}/` and the mirror `.dev/research/346-review-loop-experiments/exp346/`. The armb control sits at `.../measurements/diffgate/reviews/instruments/commands/sc/spec-panel-armb.md` (and a copy under `measurements/ponytail/reviews/installed/`).
- `stoprule` archive says in its command: "This variant deliberately has no `## Unattended mode` section and does not accept `--unattended`; its base is the 472-line Arm B `spec-panel.md`." Its usage line adds nothing beyond the standard flags.
- `diffgate` design `docs/designs/spec-panel-diffgate.md` D1/D2: the variant command installs next to `/sc:spec-panel` and replaces nothing; the script lives in the skill `sc-diffgate` because the installer (`install_skills.py`, `_has_corresponding_command`) strips `sc-` and skips a skill whose name matches an existing command file.
- `ledger` design `docs/designs/spec-panel-ledger.md`: replaces `## Review Loop` with `## Review Ledger Loop` (setup, find, verify), in `review_ledger.py` (profile `spec-panel`: grades CRITICAL, MAJOR, MINOR; blocking = CRITICAL, rule FR-8 or FR-9, or MAJOR with a stated wrong outcome; `CAP_REVIEWS = 3`).
- The shared review code already in the repo: `src/superclaude/cli/review/` has `panel.py`, `panel_cmd.py`, `ledger.py`, `ledger_cmd.py`, `findings.py`, `findings_v2.py`, `fixcheck.py`, `cluster.py`, `merge_cmd.py`, `verify_cmd.py`, `safety_route.py`, `telemetry.py`. The unification handoff (`.dev/eval-workspaces/tasklist-review-panel/HANDOFF-review-panel-unification-run2.md`) names its contracts: `review-panel-resolution/1` (reviewers) and `review-ledger/1` (rounds[] and rows[] with fingerprint, blocking, severity_max, status, anchor, span). `src/superclaude/cli/reflect/panel_lint.py` lints a panel-run contract. `src/superclaude/pr_submit/models.py` holds a third `Finding` model.

## What the checkout confirms

- `src/superclaude/skills/` has no `sc-diffgate`, `sc-fix-audit`, `sc-review-ledger` or `sc-spec-panel-stoprule-protocol`; `src/superclaude/agents/` has no `finding-grader.md`; `src/`, `docs/` and `tests/` have no `spec-panel-*` variant. The only `stoprule` hit outside `.dev/` is a synthetic fixture, `tests/review/fixtures/reflect_cards/synthetic-stoprule.yaml`, used by `tests/review/test_review_card_convert.py`.
- So a repo ledger (`cli/review/ledger.py`, schema `review-ledger/1`) already exists next to the archived variant ledger (`review_ledger.py`, schema 1): two ledgers with different shapes. This is the "second review loop outside the shared finding model" risk that #520 names.

## Limits

- Search results are truncated excerpts; nothing was run. Whether `cli/review/ledger.py` and the variant ledger share rules (counting, sealing) was not compared here.
