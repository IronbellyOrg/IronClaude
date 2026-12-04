55e9e9dbc82c330558943c9e1bc6c2694860680d
Review one task for spec compliance.

Task brief: ## Task 4: Write the retirement record for Ledger, Ponytail and Armb

Covers the written record the source revision asks for.

Write `./artifacts/retirements.md` (package-relative, so it is part of the staged change set). Sources: the findings summary table at `.dev/research/spec-panel-variants-877/findings.md` lines 12 to 15, the Ledger, Ponytail and Armb decision records of that file, its "Promotion manifests" section (heading line 562; line 564 says a retire record has no manifest and no row is copied, the archive under `.dev/` being the record) and its Approval record (outcome approved 2026-11-29). For each variant write one section with: the outcome `retire`; the reason from the findings table in plain words; the sentence that no file is promoted and no manifest row exists; and the archive location under `.dev/` that remains the record. Copy no archive file.

Acceptance criteria:
- [T4.AC1] `./artifacts/retirements.md` has exactly three variant sections (Ledger, Ponytail, Armb), each with the outcome `retire`, a reason that matches its row of the findings table (lines 12 to 15), and the sentence that no file is promoted.
- [T4.AC2] `grep -c 'retire' ./artifacts/retirements.md` is at least 3, and the file cites `findings.md` line 564 (not line 560).
Global constraints: - Files that may change: the two command files above, one new test file `tests/skills/test_spec_panel_diffgate_fold.py`, and expectation lines in existing tests only where one fails because of the new wording (the wording below keeps every phrase those tests pin, so no such edit is expected). The files of this package (its `artifacts/` folder and progress ledger) change as well.
- Edit only Review Loop bullets 5 and 6 in each command copy. Bullets 1 to 4 and 7, the `## Review-loop prompts (hard gate)` section and the `## Unattended mode` section stay byte-identical. No new section, flag, ledger or helper program. Nothing from the Diffgate archive is copied.
- The plugin copy is already out of step with the source copy (it has no `## Unattended mode` section and `--unattended` appears on 1 line there against 4 in the source copy). Record that difference in the test; do not bring the rest of the plugin copy in step.
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` and its `fixmap-v1` block are not edited.
- Five cases exist only for the archived Diffgate program and are not written, in the plan and in the test docstring: stale baseline, duplicated finding id, out-of-order review, edit spanning a section boundary, incorrect fix mapping. A prose fold has nothing to run them against.
- The tests are static text checks of both command copies. They do not claim that a model obeys the prose.
- Never stage anything under `.claude/` (the output of `make sync-dev`). The pull request goes to `IronbellyOrg/IronClaude`, base `integration`. Pull request 1035 is merged and is not touched.
- The base commit is named only as the output of `git merge-base HEAD origin/integration` (today `ca3435a9b`), never by the moving ref alone. Every shell call starts a fresh shell, so no variable survives from one call to the next: each block that needs the base locates the package with `PKG=$(ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932 | head -n 1)`, reads `MB=$(cat "$PKG/artifacts/base-sha.txt")` and stops unless `: "${MB:?}"` and `git cat-file -e "$MB^{commit}"` both succeed.
- Never use the git stash or `git worktree add`. A temporary directory is made with `T=$(mktemp -d)` and removed only with `rm -rf -- "${T:?}"`, and only after the thing it protects has been verified.
- A check that fails also on the base commit is reported as pre-existing, not marked invalid. A failure only on this branch is fixed inside the allowed files or written to `.dev/issues/877/blocker.md`.
Start sha: 55e9e9dbc82c330558943c9e1bc6c2694860680d
Diff against the start snapshot: 
--- new file since the start snapshot: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/retirements.md ---
# Retirement record: Ledger, Ponytail and Armb (issue 877)

This is the written record of three spec-panel variants that issue 877 retires. The owner approved every outcome on 2026-11-29 with no amendment (`.dev/research/spec-panel-variants-877/findings.md`, Approval record, line 690). The findings table that gives each outcome and reason is at `findings.md` lines 12 to 15 (row 12 Ledger, row 14 Ponytail, row 15 Armb). A retire record has no manifest and no row is copied, because the archive under `.dev/` is the record (`findings.md:564`, under the heading at line 562).

Nothing here copies an archive file. The Diffgate variant is not retired: it is folded into the spec-panel Review Loop by the same change set, and its record is the change to Review Loop bullets 5 and 6 of the two command files.

## Ledger

- Outcome: `retire`.
- Reason, in plain words: the ledger's sealed record of findings and its owner counting rule are already carried by the stoprule mechanism, which is kept. Keeping the ledger's own 2,668-line script would add a second kind of ledger that does not map onto the shared finding model. Source: `findings.md` row 12, decision record Ledger (field 8).
- No file is promoted and no manifest row exists for this variant.
- The archive that remains the record: `.dev/experiments/346-validation/phase5/final-bundle/builds/ledger/source/spec-panel-ledger.md` (475 lines, sha256 `4624c31f3375581698f5abdb4b3c7b345563c7ea319c95aaa04bea5766512f14`, per `findings.md` Ledger field 1). It also has a mirror copy under `.dev/research/346-review-loop-experiments/exp346/` with the same hash.

## Ponytail

- Outcome: `retire`.
- Reason, in plain words: its fix audit edits the specification itself and needs a skill from an outside plugin; its other contracts (the owner counting rule and the held-count line) are carried by the stoprule mechanism and by the Diffgate fold. Source: `findings.md` row 14, decision record Ponytail (field 8).
- No file is promoted and no manifest row exists for this variant.
- The archive that remains the record: `.dev/experiments/346-validation/phase5/final-bundle/builds/ponytail/source/spec-panel-ponytail.md` (483 lines, sha256 `6f5612782eb8b50f86929ade75a096f3b3c9cee53abb4430558eaf3dba6d2137`, per `findings.md` Ponytail field 1), with a mirror copy of the same hash under `.dev/research/346-review-loop-experiments/exp346/`.

## Armb

- Outcome: `retire`.
- Reason, in plain words: it is the older base text of today's spec-panel command under another name, so there is nothing to promote; the findings table records that it differs from today's command in eight hunks, all of them differences between that older base and today. Source: `findings.md` row 15, decision record Armb (field 8).
- No file is promoted and no manifest row exists for this variant.
- The archive that remains the record: `.dev/experiments/346-validation/phase5/final-bundle/measurements/diffgate/reviews/instruments/commands/sc/spec-panel-armb.md` (472 lines, sha256 `00cab10e9ffd1a3e908895508cfb0620486c07f25e0222ac5890bee63068dff4`, per `findings.md` Armb field 1). Armb has no build and no mirror copy; its base text also survives as the stoprule fixture `spec-panel-armb-base.md`.

--- end of .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/retirements.md ---
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
