# Emerging consensus after Round 2 (orchestrator tally of the three advocates' per-point lines)

Agreement rule: a point is agreed when at least 2 of 3 advocates name the same winner or the same merged resolution. After Round 1: 22 of 26 diff points agreed (S-002, C-001, C-003, C-004 split). After Round 2: 26 of 26 agreed (advocate C conceded X-001, X-002, X-003, C-008, C-010; all three accept the same merged text on S-002, C-001, C-003, C-004). Convergence by this rule = 26/26 = 1.00; shared assumptions A-001, A-003, A-004 QUALIFY/ACCEPT by all, A-002 QUALIFY by two and REJECT by one in Round 1 (then C conceded the machine-loss window as a disclosed risk).

## Merged design the advocates agree on (D1 to D16)

- D1 Spool: ignored folder `.dev/evidence/<owner-id>/<stem>-<UTC>-<sha8>.<ext>` inside the worktree, created exclusively; same identity and same bytes reuse; same identity and different bytes is a conflict; one plain added `.gitignore` line; `<owner-id>` is the package folder name.
- D2 Capture tool: `superclaude evidence capture` with run mode (returns the command's own exit code) and `--from` mode (a move, never copy-then-delete); a kind registry (pytest, lint, command/check, diff, prompt, review, transcript).
- D3 Summary: small `.md` plain text; when the producer is an LC evidence file, its first two lines stay `LC-<n> result:` and `argv:`; then `exit code:` (not invented when no command ran), `result: pass|fail|error|interrupted|not-run`, `complete: yes|no`, kind/kept/of counts, `raw: <spool path> sha256=<hex> redactions=<n>`; each kept block opens `@@ raw <a>-<b> sha256=<excerpt hash>` with byte-copied lines; cap and limits set by S0 calibration (A proposed 300 lines, B 400, C 200); no JSON block, no citation map.
- D4 Citations: new `evidence=` tokens cite summary lines; old files are never rewritten.
- D5 Redaction: suspected secrets are redacted in the spool copy and the summary, labelled `redactions=<n>`, hash over redacted bytes; a redacted copy is never presented as the exact original input.
- D6 Saved prompts: committed copy keeps line 1 (start sha) and the template text verbatim; each non-empty slot body becomes one elision line `<<slot elided: name= sha256= lines= raw=>>`; qa.md gains one sentence that an elision line is slot content; the guard decides by length bound, not by a label; globs cover `prompt-*.md` under `retries/` and `superseded-prompts/` (qa.md:379); an unfinished re-review resends the hash-checked spool copy, else a new review identity is created.
- D7 Guard: a new check over `commit_paths` inside `vcs stage-plan` (path, ledger and pathless modes; it cannot be a new `REFUSING_WHYS` entry), policy module beside `vcs_plan.py` (stdlib only, `--no-project`), rule table plus kind registry; byte source per mode (work tree for `--only`, index for pathless), re-run over the candidate tree; also a pre-commit local hook, a `/sc:pr-submit` pre-PR range check and an offline required CI range job (required-check status is an owner setting); a calibrated range budget over distinct introduced blobs; keep `check-added-large-files` and the `.gitignore` re-allow; the launch-level pre-push hook is unchanged; whole-package moves of unchanged bytes are exempt.
- D8 Refusal path: `bulky-evidence` is a repairable refusal, after `capture --from` moves the file the commit step may retry with no product re-review (the `hook-rewrite-evidence` model, commit-step.md:152).
- D9 Archive: the existing `/sc:worktrees archive` at retire; `.dev/evidence/` is never droppable and weighs 1 per owner folder in `split_for_limit` (SAVE_MAX_FILES 200), and an explicit skip may not discard protected spool files; the overflow message names the spool; the coordinator owns a failed or pending archive.
- D10 Readers: missing raw detail returns `unavailable`, never `pass`; FINAL does not return `issues` when the summary holds the cited lines.
- D11 `-v` is removed from `addopts` (CI passes `-v` itself at test.yml:55,104,183); `--strict-markers` and `--tb=short` stay.
- D12 Always-staged rule unchanged; only summaries and decision files go into packages.
- D13 Secret patterns: copy in the new module plus a parity test with `worktree_cleanup.py:2617-2635` (not a shared import).
- D14 Producers: A's 14 rows plus C's additional rows as an inspection inventory, each changed only after bulk and readers are confirmed.
- D15 Rollout: S0 calibrate, then `-v` and tool/policy, archive safety, protocol wording with pinning tests and plugin mirrors, guard wiring (stage-plan, hook, pr-submit), CI required, then the other producers.
- D16 Test plan: a behavioral red test (old wiring accepts a sub-1000 KB raw log and an unelided prompt; the new wiring refuses them), plus 250-file spool, revert/Q0 survival, add-then-delete range, package move, index-versus-work-tree, parity test.

## Sufficiency claim to challenge (category 6)

"With D1 to D16 in place, a full `make test` run no longer adds tens of thousands of lines to a pull request, and every bulky log or prompt copy that an agent or a person tries to commit is refused before or at the pull request."
