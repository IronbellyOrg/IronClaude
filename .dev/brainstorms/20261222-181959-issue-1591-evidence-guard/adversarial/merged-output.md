<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant A (opus:architect) -->
<!-- Merge date: 2026-12-22T19:45:00Z -->

# Requirements: spool raw evidence, commit summaries, guard `.dev/` (issue 1591), merged proposal

<!-- Source: Base (original, modified) - status line rewritten for the merged document -->
**Status: proposal merged from three variants, not an approved plan.** It is a requirements specification for a later design and planning step, not code. Base: the architect variant; content merged from the analyzer and backend variants per the 18 changes of `adversarial/refactor-plan.md`. Verification key: **V** = line read by a variant, the debate or the merge (the merge re-read `qa.md:372-379`, `vcs_plan.py:1302-1313`, `commit-step.md:123,133,145,152,162`, `retry.md:69,73`, `worktree_cleanup.py:75-82,2974-2982,4312-4325`, `test_serial_guard.py:30-34,54-64`, `Makefile:25`, `ci_selection.py:1139-1140`, `sc-pr-submit-protocol/SKILL.md:360`, `finish-merge.sh:300`, `.pre-commit-config.yaml:9-15,165`, `sc-implement-protocol/SKILL.md:140-157`, `test_selection_trials.py:210-217`); **PS** = taken from `enrichment/producer-search.md`, not re-read; **UNVERIFIED** = not checked. Skill paths are under `src/superclaude/skills/` unless given in full. Debate ids in `Closes:` notes: INV-nnn (`invariant-probe.md`), X-nnn, C-nnn and S-nnn (debate diff points), R1 to R23 (closing list of `rounds/r3-C.md`).

<!-- Source: Base (original, modified) - rows 1 to 5 rewritten per Changes #1, #2, #3, #6, #8, #11 and #13 -->
## 1. Decision summary

Chosen design: **capture and summarize at the producer through one shared evidence kernel; keep raw bytes in an ignored, self-ignoring spool inside the worktree that the existing archive backs up; enforce one pure policy beside the git commit helper at every point where a file becomes cited evidence or enters a commit.**

| Issue point | Decision |
|---|---|
| 1. Where full evidence goes | An ignored spool `.dev/evidence/<owner-id>/` inside the worktree holds every raw log, prompt and transcript, as a sanitized copy. The existing `/sc:worktrees archive` saves ignored `.dev/` files to the evidence repo and checks them; it is the backup, run at retire by a person or the coordinator, never by a worker. The spool is one never-droppable save unit per owner folder. The committed summary names the spool path, SHA-256, bytes, lines and redaction count. Closes: X-001, X-002, X-006. |
| 2. Summary contract | A plain-text `.md` summary: a fixed header (LC lines kept first, `exit code:`, `result:`, `complete:`, `summary:`, `raw:`) plus a body chosen by kind. Kept lines are copied byte for byte under `@@ raw <a>-<b> sha256=<excerpt hash>` markers. Caps are set per kind by S0 and sit below the guard limit. New citations point into the summary. Closes: C-001, C-002, C-003. |
| 3. Producers | Rows P1 to P14 of section 6 change; rows P15 onward are an inspection inventory closed in the plan step. Each changed producer writes through `superclaude evidence capture`. Closes: C-009. |
| 4. Guard | One pure policy module (rule table plus kind registry, standard library only) beside `vcs_plan.py`. It runs as a new check inside `vcs stage-plan` (every `/sc:implement` and `/sc:git` commit), at executor check points before any citation is written, as a pre-commit hook, in the `/sc:pr-submit` pre-PR range check and as an offline CI range job. `check-added-large-files` stays as a backstop. The `.log` re-allow stays. The launch-level pre-push hook is unchanged. Closes: C-005, C-006, X-003, INV-016. |
| 5. pytest `-v` | Removed from `addopts`, in the same commit as the two collection callers that need it (`-qq` becomes `-q`). CI is unaffected because it passes `-v` itself (`.github/workflows/test.yml:55,104,183`, V). Closes: INV-020. |
| 6. Always-staged rule | Unchanged. Raw files never land in `.dev/tasks/`. Only summaries do, and they are staged as before. |

<!-- Source: Variant B (opus:analyzer), Section 1 - merged per Change #14 -->
## 1a. Root cause

The worked example is `.dev/tasks/done/TASK-WF-remediationSourc-20261222-034024/artifacts/t6-make-test-first-run.log` (5,158,081 bytes, 44,403 `PASSED` lines, commit `f203627ea`). It reached a commit through the links below; every FR in section 10 names the link it cuts (`Cuts: C<n>`). Closes: S-001.

| ID | Cause (mechanism) | Evidence |
|---|---|---|
| C1 | pytest prints one line per test by default, so a full run is about 44,000 lines | `pyproject.toml:107-111` `addopts = ["-v", "--strict-markers", "--tb=short"]`; `Makefile:14-16` runs bare `uv run pytest` (V) |
| C2 | Plan wording tells authors to save task evidence as whole log files in the package, and the LC shape requires "the output" | `sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20,29` (V) |
| C3 | Citations are line numbers inside those files, so the whole file must stay for a citation to resolve | `sc-implement-protocol/refs/managed-workspace.md:33`; `refs/ledger.md:248,259`; a package review cites `t6-make-test.log:44628-44629` (V) |
| C4 | The retry ladder multiplies files: raw `Q6 EXTRAS` output per attempt, an exact copy of each reviewer prompt with filled slots, and cited artifacts moved (never deleted) per failed attempt | `refs/retry.md:58-61,441`; `refs/qa.md:324-330,367` (V) |
| C5 | Everything in a package is staged, and the ignore rules re-allow logs there on purpose | `CLAUDE.md:37`; `managed-workspace.md:36`; `.gitignore:86,90-92` (V) |
| C6 | No mechanical check runs on the commit or PR path: the 1000 KB check is configured, but nothing installs pre-commit | `.pre-commit-config.yaml:30-31,165`; no `pre-commit` in `Makefile` or `.github/` (V); whether `f203627ea` skipped the hook is UNVERIFIED |
| C7 | The launch-level pre-push guard checks only ignored paths and only governed sessions, so re-allowed logs pass by design | `launch-level-pre-push.sh:7-8,642-647,661-677` (V) |
| C8 | The commit helper every protocol commit uses has refusal rules, none on size or kind | `sc-git-protocol/scripts/vcs_plan.py:1017` `REFUSING_WHYS`; refusal at `:1305-1310`; used by `/sc:implement` (`commit-step.md:133`) and `/sc:git` (V) |

Why a per-file 1000 KB cap cannot fix the volume: it is per file. The mean committed gate log is about 960 lines (531,166 lines in 555 files, `producer-search.md:103`, PS) and the mean retry prompt copy about 280 lines (98,702 in 355 files, issue body); both pass 1000 KB. C6 explains the 5 MB outlier; C1 to C4 make the volume. Pull requests land as merge commits ("Merge pull request #1619", V), so every branch commit enters `integration` history and a later delete leaves the lines there. Scope correction to the analyzer variant's stage-plan requirement (it also checked "the package paths commit step 5 stages"): `extra_paths` exist only in ledger mode (`vcs_plan.py:1639-1685`, V), and the commit holds exactly `commit_paths` (`vcs_plan.py:1311-1312`, V), so the guard checks `commit_paths` and nothing else.

<!-- Source: Base (original, modified) - layer placement and verbs replaced per Change #2; seam per Change #1 -->
## 2. Architecture

Three layers, each with one job:

```
producers (skills, scripts)  ──►  evidence kernel (src/superclaude/evidence/, PROPOSED)
   superclaude evidence capture (run mode | --from move mode)   spool I/O: self-ignore check, exclusive write, rename import, SHA-256, redaction
                                                                summarize: kind registry → summary text
guards  ──►  pure policy module beside sc-git-protocol/scripts/vcs_plan.py (PROPOSED, stdlib only): rule table + kind registry
             called by: vcs stage-plan (new check) · superclaude evidence check --staged | --range A...B · executor check points
backup  ──►  scripts/worktree_cleanup.py archive (existing; saves ignored .dev/ files)
```

- **Pure core, thin I/O.** The policy follows the "only DECIDES, no I/O" pattern of `src/superclaude/pr_submit/merge_guard.py:10` (V). Every site calls the same function, so the sites can never disagree.
- **Location of the policy.** `vcs_plan.py` and `worktree_cleanup.py` run under `uv run --no-project` and import only the standard library and a sibling (`vcs_plan.py:73-88`, `worktree_cleanup.py:38`, V), so the pure policy cannot live in `src/superclaude/evidence/`. It lives beside `vcs_plan.py` in the git skill's scripts; the kernel and the CLI load the same file. Closes: C-005.
- **Extension points:** (a) a new run kind is one summarizer function, one registry row and one fixture test, with no change to the CLI or the guard; (b) a new guard rule or a reviewed exception is one row in the rule table. There are no env-var bypasses.
- **CLI surface.** The group `superclaude evidence` has two verbs: `capture` (run mode and `--from` move mode) and `check`. The base's `run` and `summarize` verbs became `capture`. Installed primitives reach the kernel only through the `superclaude` CLI, registered like the other groups (`src/superclaude/cli/main.py:570-627`, V), so no skill names a `src/superclaude/` path (CLAUDE.md rule). Closes: C-005.
- The kernel is new code under `src/superclaude/evidence/` (PROPOSED path; no such package exists today; `.dev/evidence` does not exist either, V).

<!-- Source: Base (original) -->
## 3. Rejected alternatives

| Alternative | Why rejected |
|---|---|
| A1. Producer pushes each raw log to the evidence repo at write time | Every gate run would need network access and `GH_TOKEN`. A dispatched worker never runs the archive (`src/superclaude/commands/worktrees.md:19`, V), and a failed push in the middle of a run would stop or lose evidence. The spool plus the existing end-of-worktree archive gives the same backup with no new run-time dependency. |
| A2. Ignore package logs (drop the `.gitignore:90-92` re-allow, or ignore `.dev/tasks/**/artifacts/*.log`) | Breaks the owner rule "Never gitignore it" (`CLAUDE.md:37`, V), hides the summaries that must be committed, and is refused for governed sessions: the pre-push hook refuses any removed `.gitignore` line (`launch-level-pre-push.sh:448`, V). |
| A3. Size-only guard (tighten `check-added-large-files`) | One per-file number for the whole repo would hit test fixtures. It runs only at commit, never across a PR range, and does nothing about producers or citations. A 400 KB prompt copy passes any cap that a fixture can live with. |
| A4. Git LFS for logs | The research finds that logs belong in an artifact store, not LFS. LFS also adds quota and a clone-time dependency (`enrichment/research-deep.md:14`, V). |
| A5. Add size rules to the launch-level pre-push hook | It is governed-only (`launch-level-pre-push.sh:7-10`, V), so a person's commit would get through. It is a 789-line bash security script that should not grow. It runs after the commit already exists. |

<!-- Source: Base (original, modified) - spool rules extended per Change #6 (Variant C, Section "Non-functional requirements and operations"; rounds/r3-A.md, r3-C.md), redaction per Change #7, backup per Change #8 -->
## 4. Point 1: where full evidence goes, backup, pointer

- **Location:** `.dev/evidence/<owner-id>/<stem>-<UTC yyyymmddThhmmssZ>-<sha8>.<ext>`, inside the worktree and ignored. `capture` takes a required `--owner`: the package folder name inside a managed package (stable from `to-do/` to `done/`), else the basename of the producer's run folder (`.dev/implement/<slug>`, `.dev/issues/<n>` as `issue-<n>`, a troubleshoot or reflect run folder), else `adhoc`. Closes: X-001, INV-003.
- **Self-ignoring folder:** the root `.gitignore` gains `.dev/evidence/` (a plain added line, not a negation, so the governed pre-push hook accepts it: it refuses only removed lines and added `!` lines, `launch-level-pre-push.sh:448-449`, V). In addition, when `capture` creates `.dev/evidence/` it writes `.dev/evidence/.gitignore` holding `*`, then runs `git check-ignore` on the target path and refuses `spool-not-ignored` before writing the first raw byte. The folder then ignores itself on older branches and in other projects. Closes: INV-002.
- **Safe names and files:** `<owner-id>` and `<stem>` each match `^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$`, are not `.` or `..`, and the joined path must resolve under `.dev/evidence/`; anything else refuses `bad-spool-name`. Only regular files are imported; a symlink at the input leaf, its parent path, the summary destination or any spool directory refuses, checked before even the ignore marker is created, as the planner's `_through_symlink` does (`vcs_plan.py:1139-1150`, V). Closes: INV-008, INV-009.
- **Import by move:** `--from` renames the input into private ignored staging (never copy-then-delete), refuses a cross-filesystem move without deleting the source, sanitizes in staging, then publishes the spool record create-exclusive; it never renames over a completed capture. Closes: INV-018.
- **Identity and repeats:** capture identity = owner, task start, attempt, kind and logical output (not a timestamp). One writer per identity. The same identity with the same bytes and execution facts reuses the first completed summary and its raw pointer unchanged, even if a retry proposed another spool name; the same identity with different bytes is a conflict; a genuinely new execution needs a new identity. Closes: X-001.
- **Crash ordering:** the sanitized spool copy is made durable before the summary is published atomically; the complete summary is the publication marker. A spool without a summary is recovered as an incomplete, interrupted diagnostic with no invented exit code and no rerun under that identity; a summary with missing or mismatched raw bytes keeps its committed proof and reports raw detail `unavailable`; conflicting orphans stop rather than picking the newest. A capture or publication failure returns an error even when the child exited zero. Closes: INV-018, INV-014.
- **Redaction:** the spool copy and the summary are redacted and labelled `redactions=<n>`; counts are made once over the full spool, never again when copying excerpts; unknown prior sanitation is `redactions=unknown`, never zero; the SHA-256 is over the redacted bytes; a redacted copy is never presented or resent as the exact original input. Reason: one token-shaped value in any saved file fails the whole archive (`worktree_cleanup.py:4389-4406`, V). Closes: X-004, INV-019.
- **Who writes it:** the producer, at the moment the output exists, through the kernel. No post-step is needed, so no window exists in which the raw file sits in `.dev/tasks/`.
- **Backup:** `scripts/worktree_cleanup.py` already saves "Untracked and ignored files under `.dev/`" to the evidence repo, checks them against GitHub and fails closed (lines 13-15, V); the default repo is `IronbellyOrg/run-evidence` (line 69, V). Ignored files travel only inside `ignored.tar.gz`, split into 85 MiB parts (`:75`, `:4546-4553`, V), and their paths are listed in `saved-paths.txt` (`:2609-2610`, `:4570`, V). **Required changes** (Closes: X-006, C-011, INV-011): in `archive_worktree`, every status-listed path under `.dev/evidence/<owner-id>/` joins one `SaveUnit` per owner folder with `files=1`, placed in the fixed (never-droppable) list of `split_for_limit` (`:2976-2979`, V; today `.dev` is a droppable top and each path is its own unit, `:4317`, V); an explicit `--skip` or a disposable-name exclusion may not discard a protected member (today skips leave before classification, `:4313-4320`, V); the comment at `:77-79` and the overflow message at `:4321-4324` are reworded to name the spool (V); `capture` has no file-count cap (disk growth is a disclosed risk; a full disk is an error, never a successful capture); the archive log reports spool files and bytes per owner.
- **Backup ownership:** the worker reports local-only backup status and its owner in its final handoff; the coordinator records it, surfaces a failed or pending archive to the person with the retained-worktree location and reason, and clears it only after archive verification. A pending or failed backup blocks retire, never a valid summary commit. No new archive permission is granted to a worker or the coordinator (`src/superclaude/commands/worktrees.md:19-23`, V). Closes: C-010, C-011, X-002.
- **Pointer:** summary header line `raw: .dev/evidence/<owner-id>/<file> sha256=<64 hex> bytes=<n> lines=<n> redactions=<n|unknown>`. A reader finds the file by its path in `saved-paths.txt` of the PR's archive folder and confirms it by SHA-256. Whether `saved-paths.txt` lists each member of `ignored.tar.gz` is UNVERIFIED; slice S6 confirms it in a test.
- **During the run** the spool is on local disk, so the FINAL reviewer (the managed run's final whole-list review, `qa.md:311`), the retry adviser and any later task can read it with no network access. A reader that needs raw bytes that are gone returns `unavailable`, never `pass`; FINAL does not return `issues` when the summary itself holds the cited lines. Closes: C-010.

<!-- Source: Base (original, modified) - header and citation rule replaced per Change #3 (Variant B FR-010 to FR-018; Variant C "Summary and archive contracts"); caps per Change #4; prompt row per Change #5 -->
## 5. Point 2: summary contract per run type

**Format.** Every summary is a plain-text `.md` file with no JSON block. `.md` always, because `trailing-whitespace` excludes `\.md$` (`.pre-commit-config.yaml:9-15`, V), so copied text is not stripped, and the name tells a summary from a raw file. Closes: C-001, C-003, INV-017.

**Header, every kind.** The kernel writes these lines in this order, after any lines the caller keeps first with `--keep-first`. For a workflow LC evidence file (`00_mdtm_template_simple_task.md:20`, V), lines 1 and 2 stay `LC-<n> result: ...` (its words stay `works|not run|not applicable`) and `argv: ...`; the typed `result:` line below is a separate line and never replaces LC line 1. Closes: C-001, INV-014.

```
argv: <exact command>
exit code: <n>            (exit code: none when no command ran; never invented)
result: pass|fail|error|interrupted|not-run
complete: yes|no
summary: kind=<kind> kept=<n> of=<n> truncated=<yes|no>
raw: .dev/evidence/<owner-id>/<file> sha256=<hex> bytes=<n> lines=<n> redactions=<n|unknown>
```

**Header consistency** (checked by capture and by the shared policy): `complete: no` never pairs with `result: pass`; a process exit of zero cannot turn a failing outcome, an unknown interpretation or an incomplete capture into `pass`; bounded honest failure or interruption diagnostics are allowed but are kept out of a launch-success file, leaving that launch claim unmet; FINAL never takes incomplete, interrupted or unknown output as proof that required execution succeeded. Closes: C-001, INV-022 (R19).

**Lines and ranges.** Each kept block opens `@@ raw <a>-<b> sha256=<excerpt hash>`. Ranges are one-based and inclusive, split on LF only; a final line without LF counts as a line; redaction replaces bytes inside a line and never adds or removes an LF. Lines are copied byte for byte, except that a CR before LF is dropped and any other lone CR is written as the two characters `\r`; the file ends with exactly one LF; the excerpt hash covers the summary bytes as written, separate from the whole-spool hash. Every limit refuses only when the count is greater than the limit. Closes: INV-010, INV-017.

**Body by kind.**

| Kind | Body keeps | Why the citations still resolve |
|---|---|---|
| `pytest` (test run) | session header (up to `collected N items`), the FAILURES and ERRORS sections (`--tb=short` already, `pyproject.toml:110`, V), the `short test summary info` section, the final `=== ... ===` result line. Exit 5 (no tests collected) is `result: not-run` with `exit code: 5` | The qa.md "copied log value" rule needs the quoted text to be a substring of an anchor line (`qa.md:75`, V). The result line is kept word for word. The FINAL "outcome line" check (`qa.md:311`, V) reads the same line. Closes: INV-014. |
| `lint` (ruff, `make lint`) | every diagnostic line `path:line:col code msg` up to 200, the count line, the result line | Diagnostics are the evidence. |
| `command` (generic: `make verify-sync`, scripts) | the first 20 lines, every line matching an error or fail pattern (up to 100, with 2 lines of context), the last 40 lines | Bounded and always holds the end state. |
| `diff` (retry `attempt-<k>.md`) | the whole diff when it is within the kind cap; otherwise the `git diff --stat` block and each hunk header | Adviser citations point into the committed summary the adviser read; the raw diff stays readable in the spool. |
| `prompt` (saved reviewer prompt) | line 1 (start sha) and the template text verbatim; each non-empty slot body becomes one line `<<slot elided: name=<slot> sha256=<hex> lines=<n> raw=<spool path>>>` | FINAL compares only the lines outside the slots with the template (`qa.md:297`, V); qa.md gains one sentence that an elision line is slot content. No self-declared marker line. Closes: C-004. |
| `review` | the review report (verdict, findings with `path:line`) whole within the cap; raw tool output goes through `--from` | The report is the decision record. Closes: C-002. |
| `transcript` | first and last 30 lines, every line matching `error|fail|refused` (any case), the result line | Bounded, holds the end state. Closes: C-002. |
| review, approach, notes, ledger files written by hand | unchanged: they are small and carry decisions (registry kinds, section 7) | n/a |

**Caps.** S0 sets a summary cap per kind (lines and bytes), and each cap sits below the guard's summary limit for that kind, so a capture-made summary is never refused. When a summary would pass its cap, capture keeps, in this order: the header, the outcome line, one line per failing id; traceback blocks are dropped first (`@@ cut <n> lines; see raw` takes their place, `truncated=yes`), then failing-id lines past the cap become one `failures-elided: <n> raw: <a>-<b>` line. An empty raw output is `result: error` unless the kind registry allows empty output with exit 0 for that kind. If even the header and the outcome line cannot fit, capture emits a bounded error summary, never a shortened success. Closes: C-002, INV-013, INV-014.

**Citation rule.** New `evidence=` tokens cite summary lines (`./artifacts/<stem>.md:<n>`). Old files are never rewritten, so citations made before this change into old full logs stay valid; no citation map is kept. Closes: C-003.

<!-- Source: Base (original, modified) - rows P1 to P8 edited per Changes #3, #5 and #10; rows P15 onward appended per Change #13 (Variant C, Section "Producer coverage") -->
## 6. Point 3: producers to change

Found by the producer search (44 rows) and re-read where marked V. Every protocol edit lands in `src/superclaude/`, then `make sync-dev`. The `plugins/superclaude/` mirror stays byte-identical (`tests/skills/test_implement_saved_prompt_rule.py:85-92`, PS). Names: the code-font labels `Q1 EXEC`, `Q2 DIFF`, `Q3 REVIEW`, `Q6 EXTRAS`, `Q7 GATE` and `Q8a` are steps of the `/sc:implement` per-task loop (`sc-implement-protocol/SKILL.md:140-157`, V; `Q7 GATE` writes the ledger line; `Q8a` is the commit boundary, `commit-step.md:123`, V). They are not the open questions Q1 to Q10 of section 17.

| # | Producer (file:line) | Today | Change |
|---|---|---|---|
| P1 | `sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20,29` (V) | Plans prescribe `./artifacts/t2-test.log` holding "the output" | The evidence file is the `.md` summary that `superclaude evidence capture --kind <k> --out ./artifacts/<name>.md` writes (the LC name already allows `.(log|md)`, line 20); raw output never goes under `./artifacts/`. Closes: C-003. |
| P2 | `sc-implement-protocol/refs/managed-workspace.md:33-34` (V) | Task evidence and delegate output trees live in `<pkg>/artifacts/` | Evidence files in `artifacts/` are summaries. Delegate raw output goes to `.dev/evidence/<owner-id>/`, and only each delegate's report or return contract stays in `artifacts/<name>/`. Closes: INV-003. |
| P3 | `refs/retry.md:23,26,58-61,69,73` (V) | `extras-<k>.log` = "the raw `Q6` output"; `attempt-<k>.diff` cut at 256 KiB; line 26 says "`.dev/` is not git-ignored" | New retry output is written through capture as `attempt-<k>.md` (kind `diff`) and `extras-<k>.md` (kind `pytest` or `command`); the `raw:` line names the spool copy the adviser may Read, which replaces the 256 KiB cut. Writers, adviser instructions (`retry.md:73`), citation checks and resume readers change together; the legacy names stay readable. Line 26 gains "except `.dev/evidence/`"; the revert domain already leaves unnamed `.dev/` paths alone (`retry.md:211`, V). Closes: INV-016 (R14), INV-001. |
| P4 | `refs/qa.md:367` (V) | The exact prompt is saved as `prompt-<k>-<j>.md` | The committed copy uses the `prompt` kind (slots elided). The full prompt goes to the spool. Closes: C-004. |
| P5 | `refs/qa.md:297` (V), FINAL derived test | Compares the text outside the slots | Add one sentence: an elision line is slot content. The pinned wording test and plugin mirror change together (`test_implement_saved_prompt_rule.py`, PS). Closes: C-004. |
| P6 | `refs/qa.md:374-379` + `managed-workspace.md:37` (V) | Superseded prompts moved whole to `superseded-prompts/T<id>-prompt-<k>-<j>.md`; an unfinished re-review resends the saved prompt as is (`qa.md:374`) | Superseded copies are already elided, so the move stays as it is. An unfinished re-review resends the spool copy only when its hash matches and it has `redactions=0` with verified original provenance; otherwise a new template-exact prompt is built (`qa.md:374-375`) and saved as the next unused `j`. Closes: INV-019, INV-012. |
| P7 | `refs/retry.md:441` (V) | Revert moves cited `./artifacts/*` into `artifacts-<k>/` | No change to the move. The moved files are now summaries, and `capture --from` never converts a cited file (FR-023), so a moved file keeps every citation. Closes: INV-016. |
| P8 | `refs/commit-step.md:145,151-152` (V) | Saves 40 lines of a refusal to `commit-refused-<n>.log`; a refused stage-plan is an owner STOP | The 40-line log passes the policy (rule 3). Add the repairable `bulky-evidence` reconcile rule of FR-024. Closes: INV-021. |
| P9 | `sc-reflect-protocol/SKILL.md:581-583` (V) | Up to 50 KB of stdout/stderr per call under `<output>/verify-logs/` | `stdout_path` and `stderr_path` point to `.dev/evidence/<run folder basename>/`. `invocations.yaml` stays in the output folder. |
| P10 | `sc-troubleshoot-protocol/SKILL.md:210` (V); hypothesis cards (`refs/hypothesis-card-template.md:24,124`, PS) | Job log goes to `<output-dir>/job-<id>.log` (already ignored by `*.log`); cards embed the raw output of reproducers | The job log goes to the spool through `capture --from --kind command`. A card embeds the summary and the `raw:` pointer. |
| P11 | `sc-auggie-review-protocol/SKILL.md:180` (V) | `auggie-raw-<chunk>.json` and `auggie-stderr.log` in a tracked output folder | The raw JSON and stderr go to `.dev/evidence/<run folder basename>/`. |
| P12 | `sc-post-release-protocol/SKILL.md:253` (V), `templates/post-release-report.md:56` (PS) | "capture the transcript"; the report holds the full e2e transcript | The transcript goes to the spool. The report holds a `transcript` summary and its pointer. |
| P13 | `sc-workflow-protocol/scripts/remediate.py:61-64` (V) | `old-plan.md` and `plan.diff` per revision | `prior-findings.md` and `revision-log.md` stay (read by later gates, remediate.py:1471,2100, PS). `old-plan.md`, `prior-findings.md` and `plan.diff` are registry kinds under their own S0 limits (section 7). Closes: INV-022. |
| P14 | `scripts/worktree_cleanup.py:2894-2895,2976-2979,4313-4324` (V) | Spool files could be dropped or skipped under the save limit | One never-droppable unit per owner folder, skip-protected (section 4). Closes: INV-011. |

**Inspection inventory (status `CONFIRM FIRST`).** A row below becomes a requirement only after its bulk and its readers are confirmed. The plan step closes each row as changed, already safe or excluded, with evidence. Citations are those the backend variant read in live source; the merge did not re-read them. Closes: C-009.

| # | Producer or reader | Status |
|---|---|---|
| P15 | Adversarial debate transcripts, `sc-adversarial-protocol/SKILL.md:201-211` | CONFIRM FIRST |
| P16 | Brainstorm comparison outputs, `sc-brainstorm-protocol/SKILL.md:301-315` | CONFIRM FIRST |
| P17 | Eval design transcripts, `sc-cli-eval-protocol/SKILL.md:88-96` | CONFIRM FIRST |
| P18 | Swarm event writer, `src/superclaude/cli/swarm/logging_.py:145-158`, `cli/swarm/config.py:43-47` | CONFIRM FIRST |
| P19 | Issue-folder copy, `sc-issue-protocol/scripts/orca_worktree.py:481-527` | CONFIRM FIRST |
| P20 | Restart handoff, `src/superclaude/core/WORKER-CONTRACT.md:471` | CONFIRM FIRST |
| P21 | PR-submit conflict evidence, `sc-pr-submit-protocol/refs/conflict-intent.md:18-25` | CONFIRM FIRST |
| P22 | Eval run layout, `src/superclaude/cli/eval/artifact_layout.py:76-82` | CONFIRM FIRST |
| P23 | This debate's own `.dev/brainstorms/*/adversarial/` transcripts | CONFIRM FIRST |

Checked and left out: `sc-pr-submit-protocol` writes to `.dev/pr-monitor/`, which is already ignored (`.gitignore:257`, V), and nothing tells the agent to paste logs into a PR body (PS). `.dev/eval-runs/`, `.dev/sweeps/` and `.dev/run-contracts/` are ignored (`.gitignore:246,263,265`, V); ignored is not the same as backed up, which matters only when such a file supports a committed claim. `sc-issue-protocol/refs/chains.md:65` saves a small file (PS). `Makefile:547-571` eval-workspaces and `.dev/swarm-state/` (ignore status UNVERIFIED) are open question Q5. The hand-made `.tgz` and `.jsonl` files have no producer (PS); only guard E3 stops new ones.

<!-- Source: Base (original, modified) - rule table E1 and E2 replaced per Change #9 (Variant B FR-030; rounds/r3-B.md); candidates per Change #15 (Variant C, Section "Mechanical enforcement and staging"); sites per Changes #1 and #10; coverage table per Change #12 -->
## 7. Point 4: the mechanical guard

**Rule table** (the pure policy module, one row each; every limit is set per kind by S0, section 13; first match wins):

| Rule | Matches | Refuses when |
|---|---|---|
| E1 SHAPE | every file a commit adds or changes under `<pkg>/artifacts/` (with `retries/` and `superseded-prompts/`) or `.dev/implement/<slug>/retries/`, whatever its extension | it is none of: (1) a capture summary with a valid, consistent header (section 5) under the summary limit of its kind; (2) a registry kind matched by exact basename, not glob: `^review-\d+(-\d+)?\.md$`, `^repair-\d+-\d+\.md$`, `notes.md`, `^T[0-9A-Za-z.-]+_brief-[345]\.md$`, `README.md`, saved prompts (E2), and the workflow kinds `old-plan.md`, `prior-findings.md`, `plan.diff`, each under its own S0 limit; (3) a small unknown file under the generic decision-file limit. `attempt-<k>.diff`, `extras-<k>.log` and their new `.md` names must be capture summaries (rule 1). Closes: C-007, INV-022, INV-024. |
| E2 PROMPT-COPY | `<pkg>/artifacts/retries/**/prompt-*-*.md`, `.dev/implement/*/retries/**/prompt-*-*.md`, `**/superseded-prompts/T*-prompt-*-*.md` | longer than the template's line count plus one line per slot plus a calibrated margin; no label is trusted. Closes: C-004, INV-012. |
| E3 BULK | any file under `.dev/` | over a calibrated size (S0). |
| E4 SPOOL | `.dev/evidence/**` | always (covers a force-add; only an explicit row catches it, since a tracked path is never reported ignored, `vcs_plan.py:1105-1106`, V). Closes: INV-006. |
| E5 RANGE | range mode only (G3, G4): distinct blobs introduced under `.dev/` across the range | over a calibrated range budget. Never runs in stage-plan or at the G0 check points. Closes: X-005, INV-015, INV-016. |
| X1 exception | `.dev/releases/**/artifacts/**/fixture-*.log` (mirrors `.gitignore:89`, V) | E1 does not apply |

Examples the rules must get right (measured by the analyzer in `rounds/r3-B.md`): `old-plan.md` up to 418 lines and `prior-findings.md` up to 688 lines are legitimate; `.dev/tasks/done/TASK-WF-designSpec-20261211-130756/artifacts/regression-gate.md` (70,810 lines, almost all pytest `PASSED` lines under a prose heading) is raw and only size catches it; `review-input-T3-A2.md` (5,241 lines) is a saved prompt that a `review-*.md` glob would wrongly treat as a review. A small raw file is allowed: the rule refuses bulky raw files whatever their name, not every raw file. Closes: INV-022.

**What counts as a candidate:** every blob a commit adds or modifies, including binary content. Exempt: a path the commit deletes, and a blob moved unchanged as part of a whole-package move (the archive helper's `to-do/` to `done/` move). Checked: an old blob copied or renamed to a new evidence path. Range mode reads every introduced commit, not the final tree, including an empty range and ranges of 500 commits (`fetch-depth: 0`). The repo merges with merge commits ("Merge pull request #1619", V), so a log added and then deleted inside a PR still lands in `integration` history. Closes: X-005, INV-015.

**Byte source:** in path and ledger modes stage-plan commits with `commit --only` and the pathspec file, which takes work-tree content (`vcs_plan.py:1347-1354,1466-1467`, V), so the check reads work-tree bytes; the pathless commit commits the index (`vcs_plan.py:1289-1293,1357`, V), so the check reads index blob sizes. The check runs again over the candidate tree's blobs (stage-plan step 4). Closes: INV-005.

**Where it runs:**

| Site | Mode | Catches | Notes |
|---|---|---|---|
| G0 executor check points | per-file rules on every file the task or its retry attempt wrote | uncited bulky files before any citation names them | After `Q1 EXEC` before `Q2 DIFF`; after `Q6 EXTRAS` before `Q7 GATE` (`SKILL.md:145,155,157`, V); at retry procedure step 2 after `attempt-<k>` and `extras-<k>` are written and before the adviser runs (`retry.md:69`, V); before a re-review `complete` line (`qa.md:374`, V). A refusal is repaired at once with `capture --from`, then the check runs again (FR-022). Closes: INV-016. |
| G1 pre-commit local hook `dev-evidence-guard` | `check --staged` | commits where pre-commit is installed | Same shape as `block-claude-generated-mirrors` (`.pre-commit-config.yaml:140-147`, V): `language: script`, `pass_filenames: false`, `files: '^\.dev/'`. Nothing installs pre-commit today (`default_stages: [commit]`, `.pre-commit-config.yaml:165`, V). |
| G2 the check inside `vcs stage-plan` | new check over the assembled `commit_paths` after `vcs_plan.py:1312`, in path, ledger and pathless modes | every protocol commit: step 1 of every `/sc:implement` and `/sc:git` commit (`commit-step.md:133`, V) | Not a new `REFUSING_WHYS` entry, which tests only skipped paths (`vcs_plan.py:1305`, V). Returns `refused`, reason `bulky-evidence`, detail `<path>: <rule> <measure> > <limit>; run: superclaude evidence capture --from <path> --out <summary>`. It fires before any commit exists, and the commit may not be amended (`commit-step.md:162`, V). Closes: C-006, X-003, INV-005, INV-006. |
| G3 CI job `evidence-guard` in `.github/workflows/test.yml` | `check --range <base>...<head>`, `fetch-depth: 0`, offline, no archive credentials | every PR into master, integration or staging (`test.yml:6-7`, V), whoever wrote it, including `--no-verify` commits | Counts only when the owner makes it a required check (Q2). Without that it only advises, as `boundary-guard.yml:19-20` (V) says of itself. Closes: C-008. |
| G4 `/sc:pr-submit` pre-PR range check | `check --range origin/integration...HEAD` | every branch that `/sc:pr-submit` opens | A refusal STOPs `E-EVIDENCE-GUARD` with the refusal lines (FR-017). |

**Coverage by adapter** (stated as conditions, not a blanket claim). Closes: INV-023, INV-007.

| Adapter | Protects |
|---|---|
| G2 stage-plan | every protocol commit made through it |
| G1 pre-commit hook | commits where the hook is installed |
| G4 pr-submit range check | each invocation of `/sc:pr-submit` |
| G3 CI range job | every PR, once the owner makes it required |

Direct protocol commits outside stage-plan, `/sc:pr-submit` Wave 6 (`git commit --only`, `sc-pr-submit-protocol/SKILL.md:360`, V) and conflict merges (`sc-pr-submit-protocol/scripts/finish-merge.sh:300`, V), are covered only by the hook and the CI job. So a bulky file is refused before or at the pull request only where the hook is installed or the CI job is required.

**Relationship to existing guards:**

- `check-added-large-files --maxkb=1000` (`.pre-commit-config.yaml:30-31`, V) stays as the backstop for the whole repo, unchanged. The new rules are stricter for `.dev/` only.
- The `.gitignore:90-92` re-allow (V) stays. E1 replaces the protection that the ignore rules gave up there, by content instead of by ignore. A staged bulky file is refused loudly; an ignored one would vanish silently (`vcs_plan.py:1178-1181`, V).
- The launch-level pre-push hook is unchanged. Bonus: `.dev/evidence/` is ignored, so the hook's P5/P6 stages (`launch-level-pre-push.sh:623-625,642,661`, V) already refuse a governed push that force-added a spool file. Closes: X-003.
- **Scope: every actor.** Unlike the governed-only #1610 hook, G1, G3 and G4 apply to a person's commits too, because the hand-made 18-46 MB files had no agent producer (PS).

**Refusal output:** one line per hit, `EVIDENCE-<RULE>: <path> <measure> > <limit>; write raw output with 'superclaude evidence capture' and commit the summary`. No line prints file content or a matched secret. Exit codes: 0 allow, 1 refuse, 2 cannot decide (a git error, an unknown base, a shallow missing object or an unreadable blob). Exit 2 fails closed at every site.

<!-- Source: Base (original, modified) - collection callers added per Change #11 (invariant-probe.md INV-020; rounds/r3-B.md verification ii) -->
## 8. Point 5: pytest `-v`

**Decision: remove `"-v"` from `addopts` (`pyproject.toml:108`, V).** Keep `--strict-markers` and `--tb=short`.

- A quiet run still names every failed and errored test, because the default `-r` is `fE`. `-v` adds one line per test plus fuller assertion diffs (`research-deep.md:8-10`, V).
- CI is unaffected: every pytest call in `test.yml` passes `-v` itself (lines 55, 104, 183, V).
- A developer who wants per-test lines passes `-v`.
- **Collection callers move in the same commit** (Closes: INV-020): two callers read node ids from `--collect-only -qq` and get them only because `-v` in `addopts` cancels one `-q`. `scripts/ci_selection.py:1140` and its docstring at `:1139` (V), and `tests/ci_support/test_serial_guard.py:32` (V), change from `-qq` to `-q`; the example in the `Makefile:25` comment (V) says `--collect-only -q`. Pinned by `test_the_real_collection_returns_one_id_per_line` (`tests/ci_support/test_selection_trials.py:210-217`, V) and `test_collection_succeeds_without_the_worker_variable_and_lists_every_test` (`tests/ci_support/test_serial_guard.py:54-64`, V). `tests/ci_support/test_selection_check.py:661` reads `record.json` and needs no change (that `--ci-record` ignores verbosity is UNVERIFIED).
- Rejected: keep `-v` and override it only in the gate command. That leaves every run outside the helper (a person's `make test > x.log`, a delegate) at about 43,000 lines, and the spool and archive grow by the same amount.
- Remaining risk: other tests that run pytest inside pytest and match `PASSED` text. A grep in `scripts/`, `tests/`, `Makefile` and `.github/` found no consumer of per-test lines (debate, V); slice S3 runs the full suite to confirm.

<!-- Source: Base (original, modified) - guard site list updated to G0 to G4 per Changes #1 and #10 -->
## 9. Point 6: the always-staged rule

The rule (`CLAUDE.md:35-37`, V; `managed-workspace.md:36`, V) is unchanged in wording and in effect. `.dev/tasks/` is never ignored, and `git add .dev/tasks` still stages every package, ledger and `artifacts/` file. What changes is what producers put there: only summaries, reports and decision files. The raw files go to `.dev/evidence/`, which is outside `.dev/tasks/` and is ignored. Staging is not committing. The guard runs on the commit (G1, G2), before citations (G0) and on the PR range (G3, G4), never on staging, so it cannot conflict with the rule. If an agent breaks the producer rule, the staged raw file is refused at commit with a fix line; it is never hidden by an ignore rule.

<!-- Source: Base (original, modified) - regrouped by layer with Cuts tags and outcome sentences per Change #14 (Variant B Section 3; Variant C outcome statements); FR-003, FR-004, FR-012, FR-013, FR-016 replaced per Changes #1 and #2; FR-021 to FR-027 added per Changes #5, #6, #8 and #10 -->
## 10. Functional requirements

Each group opens with its outcome. `Cuts:` names the cause of section 1a that the requirement removes. Closes: S-002.

**Kernel.** Outcome: every raw byte lands in the ignored spool, and only a bounded, truthful summary lands in the package.

- **FR-001** `.gitignore` gains one added line `.dev/evidence/` with a comment line above it; lines 85-92 are not edited. `capture` also writes `.dev/evidence/.gitignore` holding `*` and refuses `spool-not-ignored` when `git check-ignore` does not match the target before the first raw byte. Cuts: C5. Closes: INV-002.
- **FR-002** The spool writer creates `.dev/evidence/<owner-id>/<stem>-<UTC>-<sha8>.<ext>` create-exclusive and never overwrites. `--owner` is required, with the fallbacks of section 4. `<owner-id>` and `<stem>` match `^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$`, hold no dot component and resolve under `.dev/evidence/` (else `bad-spool-name`); only regular files, and no symlink in the source, spool or summary path. Cuts: C3, C4. Closes: X-001, INV-003, INV-008, INV-009.
- **FR-003** `superclaude evidence capture --kind <k> --out <summary.md> --owner <id> [--keep-first <n>] -- <argv...>` runs argv, streams stdout and stderr together to the spool, writes the summary to `--out`, and exits with argv's exit code (or nonzero on a capture failure, even when argv exited zero). `--keep-first` copies the existing first lines of `--out` (the LC shape) before the header. Cuts: C2, C3. Closes: C-005.
- **FR-004** `superclaude evidence capture --kind <k> --from <file> --out <summary.md> --owner <id>` moves existing output into the spool by rename through private staging, refuses a cross-filesystem move without deleting the source, and summarizes it. It never deletes the only copy. Cuts: C3, C4. Closes: C-005, INV-018.
- **FR-005** Before publishing, the spool copy and the summary pass through one secret-pattern set, a copy in the kernel of `scripts/worktree_cleanup.py:2617-2635` (V), kept equal by a parity test, because that script runs with `uv run --no-project` (line 38, V) and cannot import the package. Each match becomes `[redacted:<pattern-id>]`; `redactions=<n>` is counted once over the full spool; unknown prior sanitation is `redactions=unknown`; SHA-256 is over the redacted bytes; a redacted copy is never presented as the exact original. Closes: X-004, INV-019.
- **FR-006** Every summary is `.md` and carries the header of section 5, in that order, and passes the header consistency check. Cuts: C3. Closes: C-001, C-003, INV-014, INV-017.
- **FR-007** Summarizers exist for the kinds `pytest`, `lint`, `command`, `diff`, `prompt`, `review` and `transcript`, with the bodies of section 5. pytest exit 5 is `not-run`; empty output is `error` unless the kind allows it. An unknown kind exits 2. Cuts: C1, C4. Closes: C-002, INV-014.
- **FR-008** Each kind has an S0 cap below its guard limit. Over the cap, capture keeps the header, the outcome line and one line per failing id, drops traceback blocks first, then writes `failures-elided: <n> raw: <a>-<b>`, and sets `truncated=yes`; when the header and outcome cannot fit it writes a bounded error summary. Cuts: C1, C3. Closes: C-002, INV-013.
- **FR-009** Every kept block opens with `@@ raw <a>-<b> sha256=<excerpt hash>`, with the line, range, CR and final-LF rules of section 5. Closes: INV-010, INV-017.
- **FR-010** Kinds sit in one registry (name → summarizer, plus the guard's per-kind limits). Adding a kind changes no other module.
- **FR-011** If the spool write fails, capture exits nonzero and writes no summary; it never writes a summary without raw evidence, and never writes raw output into `--out`. The sanitized spool copy is durable before the summary is published atomically. A spool without a summary is recovered as `result: interrupted`, `complete: no`, with no invented exit code; conflicting orphans stop. Closes: INV-018, INV-014.
- **FR-021** Capture identity is owner, task start, attempt, kind and logical output. Same identity and bytes reuse the first completed summary and raw pointer unchanged; same identity with different bytes or execution facts is a conflict; a new execution needs a new identity. Closes: X-001.

**Guard.** Outcome: no bulky raw file is cited or committed without a refusal that names the fix.

- **FR-012** The pure policy module beside `vcs_plan.py` (stdlib only) exposes `decide(path, size, lines, header facts, kind, moved-unchanged, deleted) -> Allow | Refuse(rule, measure, limit)`, driven by the rule table and kind registry of section 7. Cuts: C8. Closes: C-005, C-007, INV-022, INV-024.
- **FR-013** `superclaude evidence check --staged` checks the index against `HEAD`. `--range <a>...<b>` checks every introduced commit's added or modified blobs, without rename detection, applies the candidate exemptions of section 7, and applies E5 (the range budget) in range mode only. Exit codes are 0, 1 and 2 as in section 7. Cuts: C6. Closes: X-005, INV-015.
- **FR-014** `.pre-commit-config.yaml` gains the local hook `dev-evidence-guard` (G1). Cuts: C6.
- **FR-015** `test.yml` gains the offline job `evidence-guard` on `pull_request` with `fetch-depth: 0` and no archive credentials (G3). Cuts: C6, C7. Closes: C-008.
- **FR-016** `vcs stage-plan` runs the per-file rules (E1 to E4) as a new check over the assembled `commit_paths` after `vcs_plan.py:1312`, in path, ledger and pathless modes, on the byte source of each mode, and again over the candidate tree; a hit returns `refused`, reason `bulky-evidence` (G2). Cuts: C8. Closes: C-006, X-003, INV-005, INV-006.
- **FR-017** `/sc:pr-submit`'s pre-PR checks run `check --range origin/integration...HEAD` before the first push and STOP `E-EVIDENCE-GUARD` on a refusal (G4). Cuts: C6.
- **FR-022** The executor runs the per-file rules over every file the task or its retry attempt wrote, at the G0 check points of section 7, and repairs a refusal at once with `capture --from`, so no `evidence=` or `notes@` token or brief citation ever names a refused file. Cuts: C3, C4. Closes: INV-016.
- **FR-023** `capture --from` refuses `cited-evidence` for a path named by a ledger `evidence=` or `notes@` token or by a `<file>:<line>` citation in any brief, saved review, advice or notes of the same owner. Closes: INV-016.
- **FR-024** At commit, a `bulky-evidence` refusal of an uncited path is repairable: after `capture --from`, reconcile names `retry` with no product re-review and no same-run loop (the `hook-rewrite-evidence` model, `commit-step.md:152`, V). A refusal of a cited path STOPs `E-COMMIT-REFUSED reason=bulky-evidence-cited` with the owner choices (`commit-step.md:145`, V) and is never repaired automatically. Closes: INV-016, INV-021.

**Producers.** Outcome: every producer that wrote bulk now writes through capture, and its readers change with it.

- **FR-018** Producers P1 to P13 of section 6 are changed as stated; pinning tests and plugin mirrors change in the same commit. Rows P15 to P23 are closed in the plan step as changed, already safe or excluded, with evidence. Cuts: C2, C4. Closes: C-009.
- **FR-020** `pyproject.toml` `addopts` loses `"-v"`, and in the same commit the two collection callers change from `-qq` to `-q` (section 8). Cuts: C1. Closes: INV-020.
- **FR-025** Saved prompts use the `prompt` kind and the E2 globs; qa.md gains the elision sentence; an unfinished re-review resends the spool copy only when its hash matches, it has `redactions=0` and verified original provenance, else builds a new template-exact prompt as the next unused `j`. Cuts: C4. Closes: C-004, INV-012, INV-019.
- **FR-026** New retry output is `attempt-<k>.md` and `extras-<k>.md`, written through capture; writers, adviser instructions, citation checks and resume readers change together, and the legacy `.diff` and `.log` names stay readable. Cuts: C4. Closes: INV-016, INV-017.

**Backup.** Outcome: no spool byte is dropped or skipped silently before the archive verifies it.

- **FR-019** In `archive_worktree`, spool paths join one `SaveUnit` per owner folder with `files=1` in the fixed list of `split_for_limit`; `--skip` and disposable-name exclusions may not drop a protected member; the comment at `:77-79` and the overflow message name the spool; the archive log reports spool files and bytes per owner; `capture` has no file-count cap. Closes: X-006, C-011, INV-011.
- **FR-027** The worker reports local-only backup status and owner in its final handoff; the coordinator records it, surfaces a failed or pending archive to the person and clears it only after archive verification; a pending or failed backup blocks retire, never a valid summary commit; a reader whose raw bytes are gone returns `unavailable`, never `pass`. No new archive permission. Closes: C-010, C-011, X-002.

<!-- Source: Base (original) -->
## 11. Non-functional requirements

- **NFR-001 Speed:** `check --staged` finishes in under 2 s on a 200-file index, and `--range` in under 15 s on 50 commits. Pre-commit hooks slower than that tend to be bypassed (research, V).
- **NFR-002 Memory:** summarizers stream the input, using at most 64 MiB on a 50 MB raw log.
- **NFR-003 Determinism:** the same raw bytes and kind always give the same summary bytes, so a re-run is idempotent.
- **NFR-004 No network:** the kernel and the guard make no network call. Backup stays in the existing archive.
- **NFR-005 Fail closed:** every "cannot decide" path refuses, and no path drops the only copy of raw evidence.
- **NFR-006 Portability:** installed primitives name only `superclaude evidence ...` and `~/.claude/...` paths.
- **NFR-007 Maintainability:** the policy module and the summarizers have no I/O and full unit coverage. A new rule or kind is one row plus one test.
- **NFR-008 Privacy:** no secret value appears in a summary, in the spool or in any refusal line.

<!-- Source: Base (original, modified) - AC-01 to AC-07 updated per Changes #1, #3, #8 and #15; AC-09 to AC-12 added from the pinned tests of Changes #9, #10, #11 and #16 (rounds/r3-B.md pins) -->
## 12. Acceptance criteria

- **AC-01** A full `make test` gate run through `capture --kind pytest` commits a `.md` summary within the pytest cap, holding the session header, every failure id, the short summary and the result line. The raw file is in `.dev/evidence/<owner-id>/` and its SHA-256 matches the header. Closes: C-001.
- **AC-02** In a temporary repo, a staged 400 KiB raw task log and a full retry prompt (both below 1000 KB) make the real `vcs stage-plan` return `refused`, reason `bulky-evidence`; a compliant summary and an elided prompt return `ok`. The same test returns `ok` (and so fails) on the base commit. Closes: C-006, C-013.
- **AC-03** `check --range` refuses a log added in commit 1 and deleted in commit 2, allows a whole-package move of unchanged bytes from `to-do/` to `done/`, and checks an old blob copied to a new evidence path. Closes: X-005.
- **AC-04** A `progress.md` `evidence=./artifacts/<summary>.md:<n>` citation resolves to a line equal to the raw line in its `@@ raw` range. The qa.md:75 substring test passes for the result line. Closes: C-003.
- **AC-05** A saved prompt with an elided `{diff}` passes the FINAL template comparison. Closes: C-004.
- **AC-06** `git check-ignore` matches `.dev/evidence/x/y.log` and does not match `.dev/tasks/to-do/p/artifacts/t1.log`; with the root `.gitignore` line absent, the spool's own `.gitignore` still ignores it. Closes: INV-002.
- **AC-07** `split_for_limit` never puts a `.dev/evidence/` unit in `dropped`; a 250-file spool counts as one unit; `--skip` cannot discard a protected member. Closes: INV-011.
- **AC-08** `make test`, `make lint` and `make verify-sync` pass, and the plugin mirrors are byte-identical.
- **AC-09** A managed-run fixture whose `Q6 EXTRAS` writes a 5,000-line pytest log and whose retry step 2 produces a 20,000-line attempt diff: the ledger `complete` line and the brief cite only summary paths, `capture --from` on each cited summary refuses `cited-evidence`, and `vcs stage-plan` over the package returns `ok`. Closes: INV-016.
- **AC-10** The policy refuses a `t3-lc1.md` with a `#` heading and 2,000 `tests/x.py::t PASSED` lines and a 5,241-line `review-input-T3-A2.md`, and accepts a 418-line `old-plan.md`, a 688-line `prior-findings.md` and a 40-line `commit-refused-1.log`. Closes: INV-022.
- **AC-11** With `-v` gone from `addopts`, both pinned collection tests of section 8 pass. Closes: INV-020.
- **AC-12** The policy refuses a summary whose header pairs `complete: no` with `result: pass`; a pytest run with exit 5 gives `result: not-run`. Closes: INV-014.

<!-- Source: Base (original, modified) - slices edited per Change #17 (rounds/r2-A.md N1); S0 text per Change #9 -->
## 13. Rollout slices (dependency order)

Each slice is its own commit and passes `make test`, `make lint` and `make verify-sync` on its own. Closes: C-012.

1. **S0 Calibrate per kind (read-only).** Measure each registry kind separately from verified non-raw examples only, excluding `*.log`, `gate-*`, `t*-lc*` and any file with pytest result lines (`::` followed by PASSED, FAILED, ERROR or SKIPPED); include the workflow kinds `old-plan.md`, `prior-findings.md`, `plan.diff`. Set each summary cap, each kind limit, the generic decision-file limit, E2's margin, E3 and the E5 range budget, and record the numbers in the plan. Stop and report when a derived limit would refuse a verified legitimate file, would not refuse the raw fixtures, or is not below the median of the excluded raw files where that population exists; report insufficient samples rather than inventing a threshold. Closes: INV-024, C-007.
2. **S1 Kernel and policy.** Add `src/superclaude/evidence/` and the `superclaude evidence` CLI group (`capture`, `check`), the pure policy module beside the git helper, FR-001 to FR-013, FR-021 and their unit tests. The behavioural red test (AC-02) is written first and its failure on the base commit is recorded. Closes: C-013.
3. **S2 Archive safety (FR-019, FR-027).** Never-drop, weight 1 per owner folder, skip protection, reworded messages, and the backup-ownership handoff. This must land before any producer writes to the spool. Closes: X-006, INV-011.
4. **S3 pytest `-v` (FR-020)** together with both collection callers and the `Makefile:25` example. Run the full suite. Closes: INV-020.
5. **S4 `/sc:implement` and `/sc:workflow` producers** (P1 to P8, P13, FR-022 to FR-026) with their wording, pinning tests (section 14) and plugin mirrors. This is the bulk of the measured lines.
6. **S5 Guard wiring.** The stage-plan check (FR-016, AC-02 turns green), the pre-commit hook (FR-014) and the `/sc:pr-submit` range check (FR-017); then the CI job (FR-015), advisory for one week, after which the owner makes it required (Q2). It comes after S4 so that in-flight runs get the helper before they get the refusal.
7. **S6 Other producers (P9 to P12)** with their tests, the closing of inventory rows P15 to P23, plus a test confirming that `saved-paths.txt` lists spool members.

<!-- Source: Base (original, modified) - first bullet replaced and list extended per Change #16 (Variant C, Section "Acceptance criteria and test plan"; rounds/r3-C.md R23; rounds/r3-B.md pins) -->
## 14. Test plan

New tests (PROPOSED names). Every git fixture is created in a pytest temporary directory. Closes: C-013.

- `tests/vcs/test_stage_plan_bulky_evidence.py` (**red first**), built like the existing `tests/vcs/test_stage_plan.py` (V): builds a temporary repo, stages a 400 KiB raw task log and a full retry prompt (both below 1000 KB) and runs the real `vcs stage-plan`. On the base commit it returns `ok`, so the assertion fails; after the change it returns `refused`, reason `bulky-evidence`. A missing CLI or import is not an adequate red test. Same file: index-versus-work-tree (a file changed after staging, pathless and `--only` modes) and candidate-tree cases.
- `tests/evidence/test_guard_range.py`: add-then-delete in a range is refused; a whole-package move of unchanged bytes is allowed; an old blob copied to a new evidence path is checked; a deletion is allowed; a force-added `.dev/evidence/` file is refused (E4); an empty range and a 500-commit range are read; a git failure gives exit 2.
- `tests/evidence/test_policy_table.py`: every rule and the X1 exception, table-driven, unique rule ids; boundary cases at the limit and one above it; a no-final-LF file. Plus the parametrized shape-rule test of AC-10 and the header-consistency case of AC-12.
- `tests/evidence/test_summarize_<kind>.py` for each kind: fixtures generated at test time (for example a 10,000-line `-v`-style log with 2 failures); assert the cap order, verbatim `@@ raw` ranges, CR handling, the result line, header SHA-256 equal to the spool bytes, determinism, exit 5 as `not-run`, empty output as `error`.
- `tests/evidence/test_capture.py`: exit code passed through and a nonzero exit on capture failure (FR-003, FR-011); repeat identity reuses the first summary, different bytes conflict (FR-021); a crash orphan recovers as `interrupted`; cross-filesystem and disk-full imports fail without losing the source; symlinked or bad names refuse; `spool-not-ignored` refuses.
- `tests/evidence/test_redaction.py`: builds a token-shaped string from parts at run time, so no literal secret sits in the repo, and asserts it is absent from the spool and the summary; double sanitation does not re-count; the secret-pattern parity test against `worktree_cleanup.py:2617-2635`.
- `tests/evidence/test_gitignore_evidence.py`: AC-06. It is also the first test to pin `.gitignore:90-92`, so a later removal of the re-allow is caught.
- Extend `tests/worktree_cleanup/test_save_limit.py` (V): a 250-file spool is one unit, never dropped, not skippable; an overflow fails closed and names the spool.
- The managed-run fixture of AC-09 (one behavioural test for the G0 check points), and a spool survival test: a spool file created before the retry revert and the `Q0` snapshot survives both unchanged.

Pinning tests changed in the same commit as their protocol text (PS unless marked): `test_implement_saved_prompt_rule.py`, `test_task_workspace_lifecycle.py:205,234,565`, `test_implement_commit_rules.py:356`, `test_workflow_command.py:193`, `test_workflow_launch_context.py:58-100`, `test_workflow_remediation.py:1961`, `test_workflow_archive.py`, `test_implement_retry_revert.py`; and with S3, `tests/ci_support/test_selection_trials.py:210-217` and `tests/ci_support/test_serial_guard.py:54-64` (V). Regression gate: `make test`, `make lint`, `make verify-sync`.

<!-- Source: Base (original, modified) - rows added per Changes #10, #12 and #18; spool, revert and -v rows updated per Changes #8, #11 and rounds/r2-A.md N2 -->
## 15. Risks and rollback

| Risk | Mitigation |
|---|---|
| A worktree is removed by hand, or the machine is lost, before the archive runs, and the spool is lost | The retire path archives first and fails closed (`worktree_cleanup.py:13-15`, V). The committed summary still holds every cited line, so no citation breaks. Only uncited raw lines are lost; a reader returns `unavailable`, never `pass`. Accepted risk. |
| The save limit drops or a `--skip` discards spool files | S2 lands before any producer writes to the spool: one never-drop unit per owner folder, skip-protected (FR-019). |
| The spool grows without bound and fills the disk | Accepted risk: no capture-time file-count cap; a full disk is an error, never a successful capture; the archive log reports spool files and bytes per owner. |
| A crash leaves private, unsanitized staging bytes | Accepted risk: recovery sanitizes them before any use; they never become a success or a verified-backup claim; the archive's own secret refusal still applies. |
| The limits block a legitimate file | S0 calibration per kind stops rollout first, plus reviewed exception rows. The refusal line names the rule and the fix. |
| The G0 check points stall a managed run (High) | The single pinned behavioural test (AC-09). Rollback: disable the pre-citation checks; the commit guard (G2) remains. Closes: INV-016. |
| A refusal at commit becomes an owner stop that blocks the managed archive | An uncited path is repairable through the later-run `retry` (FR-024); only a changed cited path stops. Closes: INV-021. |
| Coverage is conditional: direct protocol commits and person commits rely on an installed hook or a required CI job | Stated by adapter in section 7; Q2 and Q7. Until the CI job is required, G1, G2 and G4 still apply. Closes: INV-023. |
| `-v` removal breaks collection | Both collection callers change in the same commit (FR-020) and their tests pin it. |
| Redaction hides a real value an agent needed | The count is recorded, the copy is labelled sanitized, and the pattern set is the one already used by the archive. |
| An agent bypasses the helper (`> ./artifacts/x.log`) | G0 and G2 refuse it before citation or commit, G1 at commit where installed, and G3 and G4 in the PR. |
| The retry revert or the `Q0` snapshot sweeps spool files | The revert domain excludes unnamed `.dev/` paths (`retry.md:211`, V) and `Q0` adds no ignored data (`commit-step.md:169`, debate V); S4 pins survival with a test. Closes: INV-001. |
| An elided prompt changes FINAL's behaviour | AC-05, plus a wording test on the new qa.md sentence. |

**Rollback.** Revert by slice in reverse order. Spool files stay on disk and in the evidence repo, so no evidence is lost. The `.gitignore` line is reverted last and only after the spool is archived; the spool's own `.gitignore` keeps it ignored meanwhile. Committed summaries stay valid files with resolving citations, so no history change is needed.

<!-- Source: Base (original) -->
## 16. Non-goals

- No rewrite of git history and no trimming of old logs (PR 1586's clean-up is separate).
- No new storage service, LFS or per-run network push. The existing evidence repo and archive are reused.
- No change to the always-staged rule (`CLAUDE.md:35-37`), to the `.gitignore:85-92` lines, to `check-added-large-files`, or to the launch-level pre-push hook.
- No packing or search of older `.dev` data (#1442), and no wider tracked-vs-ignored policy for decision artifacts (#1224).
- No `evidence locate` lookup tool. A reader greps `saved-paths.txt` in the evidence repo, and the tool can be added later as one CLI command.

<!-- Source: Base (original, modified) - merged with Variant B Section 10 (OQ-1 to OQ-6) and Variant C "Open questions and recommended answers" per Change #18; Q10 added per Change #12 -->
## 17. Open questions (with recommended answers)

Nothing about live access or repository settings was verified in the debate.

- **Q1 Final limits per kind, and are they workable?** Recommended: S0 sets them. Starting values for review: summary caps 300 lines and 48 KiB with a guard summary limit of 400 lines and 64 KiB (cap below limit); E3 512 KiB; E2 template lines plus one per slot plus a margin; E5 a budget of distinct introduced blobs (the backend variant proposed 2 MiB and 10,000 lines). S0 stops rollout if any limit refuses a verified legitimate file.
- **Q2 Should the CI job be a required check, and should a GitHub push ruleset be added?** Recommended: yes to the required check (the owner changes the setting after one advisory week). Defer the push ruleset: whether it is available to this repo is UNVERIFIED and it is an owner setting (`research-deep.md:16`, V).
- **Q3 Should the coordinator also archive at PR open, not only at retire?** Recommended: no. The retire archive plus committed summaries cover the citations, and archive folders are never overwritten, so an extra run would only duplicate.
- **Q4 Should brainstorm, adversarial, reflect and eval transcripts move to the spool?** Recommended: close inventory rows P15 to P23 in the plan step; raw command output moves; debate transcripts carry decisions and stay unless their bulk and readers are confirmed, capped by E3.
- **Q5 Is `.dev/swarm-state/` ignored, and should the eval-workspaces grader output (`Makefile:547-571`) use the spool?** Recommended: check in S0. If it is tracked and bulky, route it in S6.
- **Q6 Who made the hand-made `.dev/tasks/done-archive/*.tgz` and the large `.dev/issues/757/**/*.jsonl` files?** UNVERIFIED. Recommended: ask the owner. E3 blocks new ones either way.
- **Q7 Is pre-commit installed in worker worktrees, and did commit `f203627ea` skip it?** UNVERIFIED. Recommended: do not depend on it; that is why G2 and G3 exist. The owner can list the shared hooks folder to close it.
- **Q8 Does the coordinator have writer access, and do reviewers have reader access, to the evidence repo?** UNVERIFIED: no live access probe was run. Recommended: confirm the existing `/sc:worktrees archive` access with one authorized write and read-back trial before S4; grant no new permission and never place credentials in a package.
- **Q9 How long is spool evidence retained?** Recommended: indefinitely; no automated deletion in this change. A retention policy is a separate decision.
- **Q10 Is conditional coverage acceptable for direct protocol commits outside stage-plan** (`sc-pr-submit-protocol/SKILL.md:360`, `finish-merge.sh:300`, V)? Recommended: yes for this issue; making the CI job required (Q2) closes the gap at merge.

**Accepted risks** (from the debate's closing disposition): machine loss before the archive loses uncited raw lines; the spool grows without bound; private unsanitized staging bytes may exist after a crash until they are sanitized. None may become a success or a verified-backup claim.
