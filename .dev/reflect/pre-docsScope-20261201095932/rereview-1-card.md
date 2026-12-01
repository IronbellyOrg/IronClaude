# Re-review of the regenerated plan (reflect-reviewer, opus, read-only; counts routed once more)

Saved by the orchestrator from the reviewer's returned message (complete).

**Verdict: PASS.** The new plan fixes all nine findings from the first review. The rewrite adds one Medium finding and four Notes, and nothing blocks.

## Status of the earlier findings

| ID | Status | Plan line read | Basis |
|---|---|---|---|
| M1 | RESOLVED | plan:21, :73, :76 | Task 4 describes picker IDs in words, removes the `claude-gw-tier3` example and checks that `grep -c "claude-gw-"` prints 0. Line 414 holds the guide's only `claude-gw-` string, and the guide has no undated model id. |
| M2 | RESOLVED | plan:39-40 | The expected counts are exact (14 tier1b, 2 tier2, 2 tier2b, 2 opus, 32 inherit), and 14 is explained as 12 + 2. A separate `grep -l` checks the names, and the counts are recomputed after a rebase. All of this matches the live agent files: 52 lines, no trailing spaces, and the 14 tier1b files are the 12 moved agents plus `issue-worker-t1` and `issue-judge-t1`. |
| M3 | RESOLVED | plan:32-34, :38 | Task 1 splits the paragraph into what the test enforces and what is only true today. Its check covers "each rule the paragraph credits to the test". Each rule listed as enforced has a line in the test that enforces it: `test_model_alias_policy.py:29-44`, `:348`, `:152-161`, `:168-182` and `:186-198`. |
| M4 | RESOLVED | plan:25, :42, :65, :79 | All three test searches carry `--include='*.py'`. Live results: 25 test files for Task 1, 5 for Task 3, 2 for Task 4, and every one is a `test_*.py` file. |
| M5 | RESOLVED | plan:23 | The Constraints say the agent commits after the run, on `clayphi/issue-916-docs`, and pushes nothing. |
| M6 | RESOLVED | plan:42 | Task 1's test set now includes every `tests/skills/test_issue_*.py` file. The plan also warns against writing a source path into the paragraph, which `test_issue_protocol.py:992-1003` would reject. |
| M7 | RESOLVED | plan:85-90, :94 | The calibrator argument and the `/sc:workflow` claim are both marked UNVERIFIED, the `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` caveat is included, and "where a per-call model is passed" is worded conditionally. |
| M8 | RESOLVED | plan:24, :54 | The explicit format and lint checks use `uv run --with ruff==0.15.20`, which matches the pin at `pyproject.toml:54`. `make lint` still runs the unpinned ruff (see N4). |
| M9 | RESOLVED | plan:73 | Task 4 lists all four allowed kinds of value (an alias, `inherit`, a tier picker ID, any non-image gateway picker ID), says the allow-listed pins are exact, and writes no literal id. |
| M10 (Note, plugin search) | RESOLVED | plan:19, :32, :41 | Task 1 runs the search and records it before any edit. The result is empty, which is correct today (see N3 for the pattern's gap). |
| M11 (Note, first two sentences) | RESOLVED | plan:73 | `source.md:47` now allows rewriting both sentences, and the last two sentences must stay identical (plan:78). |
| M12 (Note, what the commit stages) | RESOLVED | plan:23 | It names `.dev/tasks`, the six edited files and `.dev/issues/916`, and nothing under `.claude/` except `settings.json`. |
| M13 (Note, which `/sc:implement` copy runs) | RESOLVED | plan:23 | It says the repository copy has `--commit-tasks` and the installed copy does not. Confirmed: `src/superclaude/skills/sc-implement-protocol/SKILL.md:18` has it, and `~/.claude/skills/sc-implement-protocol/` has 0 matches. |

## Findings

### N1: Medium, Task 4 asks for a "true today" fact that its own check says must be backed by the test

**Evidence:**
- plan:73 tells the executor to write "(the 12 agents named in `./source.md` name a tier picker ID)" into the guide paragraph.
- plan:77 checks that "each statement matches the test file as it is on disk" and wants each statement listed "next to the test function or line that supports it".
- `tests/skills/test_model_alias_policy.py:348` pins only `audit-scanner`. Lines `:152-161` only allow a tier picker ID; no test asserts that the other 11 agents use one.
- Task 1 avoids this by keeping enforced rules and today's facts apart, and its check covers only "each rule the paragraph credits to the test" (plan:34, :38). Task 4 has no such split.
- The spec asks for this clause ("the 12 agents above do", `source.md:14`), so the clause itself is correct.
- The number 12 in the guide will also go stale, unlike Task 1's paragraph, which avoids counts on purpose.

**What changes if corrected:** Either the Task 4 check allows the agent files' `model:` lines as evidence for that one statement, or the instruction marks the clause as today's fact rather than a test rule. This is graded Medium, not Blocking: the paragraph is true either way, and an executor can cite `:152-161` and `:348` as support, so the check will very probably pass.

**Confidence:** 0.5

### N2: Note, Task 4's phrase "an agent file may name an alias" could suggest `fable` is allowed

**Evidence:**
- plan:73 uses the phrase "may name an alias".
- Sentence 1 of the guide (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414`) lists `fable` as an alias.
- The test's `ALIASES` (`test_model_alias_policy.py:24`) is only `opus`, `sonnet`, `haiku` and `inherit`, and `:423` explicitly rejects `"fable"`.
- Task 4 already tells the executor to read `ALIASES`, and the check at plan:77 would catch the mistake.

**What changes if corrected:** The wording names the four values the test accepts.

**Confidence:** 0.6

### N3: Note, the plugin-copy search pattern misses most of the eight cleanup-audit lines

**Evidence:**
- The pattern at plan:32 is `Uses Sonnet agents`. It matches only `SKILL.md:114` and `cleanup-audit.md:56`.
- It does not match `templates/final-report.md:77-79` ("Sonnet agents" without "Uses"), `SKILL.md:68` and `:95`, or `cleanup-audit.md:46`.
- A file search of `plugins/superclaude` found no `tiers.md`, `final-report.md` or `cleanup-audit.md`, so the empty result at plan:41 is correct today.

**What changes if corrected:** The search pattern only; no outcome changes.

**Confidence:** 0.8

### N4: Note, "every ruff command is pinned" does not hold for `make lint`

**Evidence:**
- plan:24 says every ruff command of the plan is `uv run --with ruff==0.15.20 ruff ...`.
- plan:54 also requires `make lint`, and the `Makefile:50` recipe runs the unpinned `uv run ruff check .`.
- The spec names `make lint` as a gate (`source.md:23`), and `.dev/issues/916/result.md:1` says lint passed on this branch.
- The pinned `ruff check` on the changed file (plan:54) already covers the version concern.

**What changes if corrected:** Wording of the Constraint only.

**Confidence:** 0.7

### N5: Note, two descriptions in the plan do not match the files

**Evidence:**
- plan:85 says to read `remediation.md` "around the line that starts `reflect-reviewer`". The line, `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:71`, actually starts "- Agent type `reflect-reviewer`".
- plan:49 says to "keep the failure message naming the files". Today the test has no custom message: `test_model_alias_policy.py:353` is a bare `assert`, and pytest prints the list itself.

**What changes if corrected:** Wording only.

**Confidence:** 0.8

## What I checked against the live repo

- **Line numbers.** All the plan's line numbers match the live files: `tiers.md:68`, cleanup-audit `SKILL.md:68`, `:95` and `:114`, `final-report.md:77-79`, `cleanup-audit.md:46` and `:56`, guide `:414` and `:485`, and reflect `SKILL.md:631`, `:1219` and `:1227`.
- **Task 2's expected failure.** In the cleanup-audit skill folder, "Sonnet" appears only in `SKILL.md` (3 lines) and `templates/final-report.md` (3 lines). Together with `cleanup-audit.md`, that gives exactly the three files Task 2 expects.
- **Test names.** Every test function the plan names exists in `test_model_alias_policy.py`.
- **Tests that pin today's wording.** No test pins the current wording of the `tiers.md` paragraph, so the rewrite cannot break a test outside the edit list.
- **Task 4's test search.** It finds `test_retired_docs_absent.py` and `test_closeout_protocol.py`. The second reads only guide lines containing "never-as-worker list" (`:3588-3591`), which the edit does not touch.
- **The `.venv` copy.** It exists, as the Constraints say: `.venv/lib/python3.10/site-packages/superclaude/_src/superclaude/skills/sc-issue-protocol/refs/tiers.md`.
- **The empty `XDG_CONFIG_HOME` setting.** `~/.config/git/ignore` exists and `~/.config/uv` does not, so the setting avoids the global git ignore without changing uv's settings.

## Not checked

I have no shell, so I ran no pytest, ruff or `make`. I did not check whether `uv run --with ruff==0.15.20` can download ruff on this workstation.

finding_counts: blocking=0 medium=1 note=4

reviewer_model_self_report: claude-gw-tier1a (as stated in this agent's environment block); read-only review, no files written.
