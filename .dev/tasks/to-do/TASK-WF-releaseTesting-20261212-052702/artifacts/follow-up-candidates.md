# Follow-up candidates (Medium findings and open decisions, not fixed in the three pull requests)

Pull requests: A https://github.com/IronbellyOrg/IronClaude/pull/1328, B https://github.com/IronbellyOrg/IronClaude/pull/1329, C https://github.com/IronbellyOrg/IronClaude/pull/1331.
Per-task detail is in `artifacts/retries/T<n>/notes.md` and the review reports beside it. No issue has been filed: the owner decides.

## Owner decisions still open

1. `CLAUDE.md` line for `promote.sh` (Task 28): two guard tests (issue 769) refuse it without the issue 769 owner's yes. Patch: `artifacts/t28-claudemd-promote.patch` (section pin `eed22a62...`, size 18637 bytes against a ceiling of 18563). Task 28 is recorded `blocked` in the ledger for that one line.
2. A sandbox for step-file commands (pull request B, `refs/run.md`): the trust model is now stated, no sandbox exists; two threads on pull request 1329 stay open.
3. The Task 21 departure from the retry ladder (see `retries/T21/notes.md`).
4. Retarget B and C to the development branch after A merges; no CI runs on B or C before that (the workflows run only for pull requests into master, integration or staging).

## Open on pull request C when the cap of 4 fix rounds was reached

- XC-cross-cutting.md A5 (line ~272): the judge-read proof is partial (a `none` ruling passes `validate_related_issues.py` with no quote); the live claim half has no shim cases for `gh repo view`, `gh issue view`, `gh api user`.
- G07 `estimate collect` (line ~73): `collect exit=${PIPESTATUS[0]}` runs after a subshell and prints the wrong status; `tail -1` drops a traceback.
- G04 Step 5 (line ~57): still reuses G02's `/tmp/d06` fixture; give it its own folder.
- Low: `tests/skills/test_release_testing_baselines.py` line ~193: a header value with spaces makes the `gh api user` rule reject a valid line.
- Low (pull request A, Augment): `issue_prepare.py` line ~795: `read_field_values(ctx) or {}` treats a failed read as no values, so the helper can write a value that is already set.

## Medium findings by task (details in the notes files)

- T14 and T15 (record.sh): see `retries/T14/notes.md`, `T15/notes.md`.
- T19 (e2e-install.sh): 10 of 24 mutants survive its tests (env -i removed, root refusal, cleanup guard, A1 and A2 and hooks checks, A3 read-only check).
- T20 (G01 to G06): G01 reuses D05 Step 4 (fixed in round 1 of C); G03 drops D12 Step 19 (the live post-mode reflect run) without a reason; README line 97 and G06 line 5 say nothing is written outside a scratch repository, but a `[PERSON]` step pushes a sandbox branch.
- T21 (G07 to G12): the agent probes printed no model line (fixed in C round 1); G09 Step 16 is the only step that can reach a real proxy and relies on an `env -u` line of the old guide; Steps 4 and 11 rely on the stub being the default (`--transport stub` not passed); G12 has no `[NOT RUN]` entry for the RB5 token measurement; design D5.2 says D15 Step 8 (`eval run --no-pty`) still runs while the plan and D5.3 say no suite is run; G11's four command entries replace the usage smoke with real scratch runs; G08 line 5 still says the coordinator command is given an argument.
- T22 (G13 to G18): G18 counts check is an equality test that fails on a lived-in HOME; G17 `[PERSON]` step uses a fixture that cannot be used as written; a second `superclaude update` adds a new `settings.json.bak.<time>`, which may trip U3 "second run changes nothing".
- T23 (baselines): a false positive in the A6 baseline (`changelog_maintenance.md:138`, `--repo` on the next line); the baseline is keyed by line number.
- T25 (coverage test): the G01 `cmd: release-testing` entry says "no skill is loaded" although the core rule to load a command's skill first may load it; two failure messages lack the exact phrase; the headless check keeps the last `####` heading across later `###` headings; the row-count equality half recomputes the same sum.
- T26 (classification): two rows (promote.sh lines 538 and 541) say "it runs nothing" for lines that run `rmdir` on the script's own empty folder.
- T27 (routing row): the waiver wording says any test can be waived with the owner's words; safety rows are never waived.

## Product observations outside this build

- `superclaude estimate table <missing folder>` raises an uncaught `PolicyMismatch` traceback (exit 1).
- The spec-panel-stoprule command names its skill `sc:spec-panel-stoprule-protocol` (colon, pinned by tests) while the skill's `name:` is `sc-spec-panel-stoprule-protocol` (hyphen); the only protocol skill whose name lacks the `sc:` form.
- The design contradicts itself in two places (D7 against D3.4 on whether `merge` verifies a tree for a fix pull request; D4.6 against the order of `check` and `propose`); the build followed D3.4.
- `/home/coder/.claude/hooks/freshness-pre-edit.sh` refuses a write of a new file with a stale read record (hook bug, not touched).
- `/home/coder/.local/bin/superclaude` has no `route-floor`, `estimate` command; the checkout's own copy (`uv run superclaude`) has them: a stale pipx install.

## Housekeeping the owner may want

- Scratch folders left under /tmp by reviewers and implementers (their rules allowed `rm` only inside their own temp folder): `/tmp/d09`, `/tmp/rt-g17.sUc4itZ8`, `/tmp/rt-g12b.*` (about 2 GB), `/tmp/rt-t25.*`, `/tmp/rt-t25rev.*`, `/tmp/rt-review-c2.*`, `/tmp/a5-verify.*`, `/tmp/rt-c4rev.*`, `/tmp/rt-f2.*`, `/tmp/rt-f3.*`, `/tmp/rt-f7.*`, and my own `/tmp/rt-*` helpers.
