# Reviewer brief 2 (persona: qa; UC-1 pre-execution review of a plan)

## T1 card excerpt

Verbatim from `.dev/reflect/pre-ownerDecisionC-20261130211708/t1-card.md` (sections 2 to 5 and 8: the Pass 2 requirement rows with the judged coverage, the metrics, which findings of the first review the new plan fixes, and the gaps), headings lowered one level. The analyst did not write the plan. Your job is to attack these and find what they missed. The plan is the REGENERATED version of an earlier plan that failed its review (2 blocking, 11 medium findings).

### 2 and 3. Pass 2 rows, containment match and judgement

Every quote is a verbatim substring of the one cited line. Long lines are quoted from the start of the sentence, which is still a substring. Tokens are `[a-z0-9_]+`, case-folded, with a fixed stopword list. The ratio is the share of the row's content words found in the task text. Each task's text runs from its `## Task N:` heading to the next heading, so Constraints is not task text. The threshold is 0.6. The ratio columns run T1..T7.

| Row | Quote (verbatim, shortened) | Cite | Best task, ratio, mechanical | Really covered? |
|---|---|---|---|---|
| INF-001 | "The owner chose to turn Claude Code's prompt suggestions OFF for worker sessions (option C): a worker-only settings file written by this repository's claim and start steps into each worker worktree." | source.md:4 | T7 0.619, match (wrong task) | yes. Goal (plan:15) and Tasks 1 and 2. |
| INF-002 | "Write `.claude/settings.local.json` into a worker worktree with `promptSuggestionEnabled` set to `false` and an `env` entry `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `false`." | source.md:7 | T1 1.000, match | yes. plan:39-42, 47-56. |
| INF-003 | "Merge into an existing file; never overwrite other keys; keep the file valid JSON; write it with a temp file and an atomic rename." | source.md:7 | T5 0.846, match | yes. The owner is Task 1 (plan:42, 44); Task 5 tests it (plan:114, 122). |
| INF-004 | "The file must stay untracked (`.claude/` is gitignored except `.claude/settings.json`; check `.gitignore` and never stage it)." | source.md:7 | T3 0.667, match | yes. plan:21-22, the tracked-file refusal (plan:41), the `check-ignore` test (plan:138) and Task 3 (plan:85, 89). |
| INF-005 | "so it covers both the claim launch and the coordinator start path (`worktree` step, then `worker-start --worktree path:`)." | source.md:8 | T7 0.778, match (wrong task) | yes. Task 2 (plan:65, 70). |
| INF-006 | "Also decide whether `/home/coder/.claude/WORKER-CONTRACT.md` needs one line saying a coordinator that starts a worker in a worktree it did not prepare must prepare it the same way…" | source.md:8 | T7 0.682, match (wrong task) | yes. The decision is recorded at plan:27; Task 4 adds the bullet (plan:96). |
| INF-007 | "Do NOT edit `~/.claude/settings.json` (the owner's own sessions keep suggestions) and do NOT edit the `ccsession-orca` wrapper (it belongs to the Coder image)." | source.md:9 | T2 0.500, miss | yes (the first card said partly). Checksums at plan:67 and 73, and `git diff --name-only` for the wrapper at plan:73. Remaining weakness is D5. |
| INF-008 | "Keep the contract rule "send nothing when unsure" for person sessions; this change does not remove it." | source.md:10 | T7 0.700, match (wrong task) | yes. plan:23 and Task 4 acceptance (plan:101). |
| INF-009 | "Tests: unit tests for the writer (new file, merge, existing keys kept, invalid existing JSON handled safely without data loss, idempotent re-run, atomic write, file stays untracked)…" | source.md:11 | T5 0.633, match | yes. Tasks 5 and 6. A deeply nested JSON case is missing (G2). |
| INF-010 | "Live check to put in the plan: start a fresh disposable session in a prepared worktree and read its screen with `orca terminal read --terminal <handle> --screen --json`" | source.md:11 | T7 0.938, match | partly. Task 7 now reads before any prompt, but D6 and G3 remain. |
| INF-011 | "Also a session after a multi-step turn should show no suggestion text." | source.md:11 | T7 1.000, match | partly. The second read has no control (G3). |
| INF-012 | "Name the overlap in the plan and state the order: this change goes after 949's pull request, or in a separate function that does not touch the same lines." | source.md:21 | T1 0.562, miss | yes. plan:24 and the start condition (plan:35). The start condition names a ref that does not exist (D1). |
| INF-013 | "Workers already running (468, 942, 949, 950) keep suggestions until restarted; say so in the plan." | source.md:22 | T7 0.846, match | yes. plan:25 and plan:166. |
| INF-014 | "No commit, push or pull request. Stop at the plan approval step." | source.md:24 | T1 0.250, miss | partly. Only in Constraints (plan:19); no task acceptance line carries it (G1). |
| INF-015 | "our sessions show them anyway, so do not rely on the default." | source.md:17 | T1 0.143, miss | yes. Explicit values are written (plan:42) and the default is marked NOT verified (plan:26). |
| INF-016 | "NOT verified: whether one switch removes both; the live check above settles it." | source.md:16 | T4 0.556, miss | yes. plan:26 and the fail rule at plan:159. |
| INF-017 | MF-01 fix: "the live check must read the screen of a fresh session BEFORE any prompt is sent (an unprepared session also reads a bare `❯` after one finished turn…" | source.md:29 | T7 0.889, match | partly. First read, control and second read are all in Task 7 (plan:156-158). D6 (the startup read can land on the wrapper's name question) and G3 are open. |
| INF-018 | "Whether `orca agent launch` can start without `--prompt` is UNVERIFIED." | source.md:29 | T7 1.000, match | yes. plan:156 names the fallback. Resolvable now (D7). |
| INF-019 | MF-02 fix: "the check that nothing outside the repository was edited must be observable: a checksum of `~/.claude/settings.json` and of the installed `~/.claude/WORKER-CONTRACT.md` before and after…" | source.md:30 | T2 0.727, match | partly. The procedure is observable (D5), but the baseline is taken too late and the check can false-fail. |
| INF-020 | "the rewrite of an existing settings file forced mode 0644 (keep the old mode)" | source.md:32 | T5 0.778, match | partly. plan:44 restores the mode after the write, which leaves a 0644 window and a wrong failure statement (D2). |
| INF-021 | "\"never raises\" named only OSError (a non-UTF-8 file, ValueError and RecursionError must also be refused)" | source.md:32 | T1 0.909, match | yes for the code (plan:40). No RecursionError test (G2). |
| INF-022 | "the untracked guarantee relies on this repository's ignore rule (state it as a decision)" | source.md:32 | T6 0.444, miss | yes. plan:22 and plan:138. |
| INF-023 | "a bad `worktree.json` could aim the writer at the main checkout (refuse it)" | source.md:32 | T1 0.889, match | yes. plan:41 and the test at plan:121. |
| INF-024 | "the both-warnings test path was unnamed" | source.md:32 | T6 0.750, match | yes. plan:136. The path is producible (section 6). |
| INF-025 | "the call's indent level in `finish()` was unstated" | source.md:32 | T1 0.500, miss | yes. plan:65 (function level, outside the copy block) and the test at plan:123. |
| INF-026 | "the contract bullet stated an unverified result and narrowed the input veto" | source.md:32 | T4 0.500, miss | partly. "intended to" is fixed. The bullet now states a definition of "empty prompt" (D3). |
| INF-027 | "the atomic-write test could not tell a rename from a copy" | source.md:32 | T5 0.714, match | yes. The inode check is at plan:122. |
| INF-028 | "the test run list omitted consumer tests" | source.md:32 | T6 0.833, match | yes. plan:143 lists 8 files. The baseline comparison is vague (D8). |
| INF-029 | "the \"continue before 949 merges\" premise had no evidence" | source.md:32 | T1 0.667, match | partly. The start condition names a missing ref (D1). |
| INF-030 | "the new `claim.md` paragraph would have separated a colon from its table" | source.md:32 | T3 0.857, match | yes. plan:83 and plan:90. |
| INF-031 | heading: "What to plan (a plan only; no code edit)" | source.md:6 | T2 1.000, match | yes. plan:19. |

Ratio vectors for the misses and near-misses:
- INF-007: .375 .5 .312 .5 .312 .25 .5
- INF-012: .562 .375 .188 .25 .25 .312 .375
- INF-014: .25 .25 .125 .125 .25 .25 .25
- INF-016: .222 .333 .111 .556 .111 .222 .556
- INF-022: .111 .111 .111 .111 .111 .444 .333
- INF-025: .5 .5 0 .333 .333 .167 .167
- INF-026: .125 .125 0 .5 0 .125 .5

### 4. Metrics

- `parsed_count = 0`, `inferred_count = 31`, `coverage_pct = null` (parsed_total is 0).
- Mechanical matches: 23 of 31. The misses are INF-007, 012, 014, 015, 016, 022, 025 and 026.
- `coverage_pct_union = 23/31 = 0.7419`.
- `unmapped_requirements_union = [INF-007, INF-012, INF-014, INF-015, INF-016, INF-022, INF-025, INF-026]`.
- `S_dev_density = 8/31 = 0.2581`.
- `coverage_degraded: parsed-sparse` (inferred 31 > parsed 0).
- Judged: 20 yes and 11 partly (INF-010, 011, 014, 017, 019, 020, 026, 029 plus INF-009, 021 and 028, which are yes with a named residual; in the table the "partly" label is on 010, 011, 014, 017, 019, 020, 026 and 029, so 8 partly). Of the 8 mechanical misses, 6 are real coverage under the 0.6 floor (007, 012, 015, 016, 022, 025). INF-014 is a real gap. INF-026 is partly covered.
- `S_scope = 7` tasks.
- `S_domains = 3`: code (`orca_worktree.py`), tests (two test files) and docs (`SKILL.md`, `refs/claim.md`, `WORKER-CONTRACT.md`). Config counts 0, because the plan writes no repository config file. The settings file is written at run time.
- `best_practice_grade = 4/5`. Tasks stand alone and carry `Depends on`. There is no verification-only task and no numbered or checkbox line. The pass-1 and Constraints facts are explicit. It loses a point because delivery paths are still package-relative (D4), Task 1's start condition cannot run as written (D1), and Task 4 has a scope contradiction (D3).

### 5. Fixes of MF-01 to MF-13

| MF | Verdict | Evidence |
|---|---|---|
| 01 | Mostly fixed | plan:156-158 read before any prompt, with an unprepared control. Residuals D6, G3 and D7. |
| 02 | Fixed in form | plan:67, 73 and 167 use `sha256sum` before and after. The sha256sum command is observable: both `~/.claude/settings.json` and `~/.claude/WORKER-CONTRACT.md` exist (the first was modified on Nov 30 16:25). Residual D5. |
| 03 | Partly | plan:44 restores the mode with `os.chmod`. D2. |
| 04 | Fixed in code | plan:40 catches `OSError`, `ValueError` and `RecursionError`. G2: no test for the third. |
| 05 | Fixed | plan:22. `git check-ignore -v .claude/settings.local.json` printed `.gitignore:127:.claude/*`. |
| 06 | Fixed | plan:41, with the test at plan:121. `guarded_record_path` (`orca_worktree.py:372-381`) only checks the common dir, so a record at the main checkout passes (reproduced by reading the code). |
| 07 | Fixed | The "not copied as is" note path (`orca_worktree.py:569-570`) does not return before the writer. |
| 08 | Fixed | plan:65. |
| 09 | Partly | D3. |
| 10 | Fixed | plan:122. A new inode is guaranteed because `mkstemp` creates the temp file before `os.replace`. |
| 11 | Mostly | All 8 files exist. D8. |
| 12 | Not fixed | D1. |
| 13 | Fixed | `claim.md:109` ends with a colon. The table is at lines 111-120 and is followed by a blank line and `## Wave 8`. The paragraph goes after line 120. |

### 8. Gaps G

- G1, INF-014 (no commit, push or PR): only in Constraints (plan:19), as before. `source.md:24`.
- G2, INF-021 (RecursionError): plan:40 lists it, but the refusal list in Task 5 (plan:118) has no deeply nested JSON case.
- G3, INF-011 and MF-01: the second read after a multi-step turn has no unprepared control (plan:158-159). The pass rule needs a control that shows a suggestion after the same turn, otherwise a bare `❯` proves nothing. Capture D2 (`SUMMARY.md:10`) shows an unprepared session also reads bare after one turn.
- G4, INF-007: the wrapper is covered by `git diff --name-only` only for the repository copy `src/superclaude/skills/ccsession-tag/ccsession-orca`, which exists. The installed Coder-image copy is not checked.


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-30T20:39:52Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-942 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-942

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:77-91

````markdown
## Task 3: Document the settings write and the new warning code in the issue skill

Depends on: Task 2

Edit two skill files, both under `src/superclaude/skills/sc-issue-protocol/`:
- `SKILL.md`: in the "Wave 7, worktree" step (the numbered step beginning "Wave 7, worktree", around line 91) add one sentence saying the step also writes `.claude/settings.local.json` in the worktree with Claude Code prompt suggestions switched off, as a warning-only step; and add `W-WORKER-SETTINGS-FAILED` to the list of worktree warning codes in the "Error handling" row that begins "Worktree step fails or needs attention" (around line 161).
- `refs/claim.md`: in the Wave 7 section, add one paragraph directly after the remedy table (the line `Remedy lines of the worktree warning codes (printed in the final output below):` at line 109 ends with a colon that introduces that table, so the new paragraph must not be placed between that line and the table at line 111). The paragraph states what the file holds (the two keys), that an existing file is merged and never overwritten, that an invalid or unsafe existing file is left as it is and reported, that the file is untracked because `.claude/*` is gitignored, and that a worker already running keeps its suggestions until restarted. Also add one table row `| `W-WORKER-SETTINGS-FAILED` | fix or remove the file named in the detail by hand, then restart that worker |` to the remedy table, between the `W-WORKTREE-COPY-FAILED` row and the `W-FIRST-TAB-LEFT` row.

Then run `make sync-dev` and `make verify-sync` from the worktree root so the development copies match; do not stage anything under `.claude/`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -v` passes, including `test_every_worktree_warning_code_is_listed_with_a_remedy_line` (line 449), which requires every code in `WARNING_ORDER` to appear in backticks in the "Error handling" part of `SKILL.md` and as a `| `CODE` |` row in the Wave 7 table of `refs/claim.md`, and the Wave 7 assertions at lines 262-276; no existing assertion in that file is edited.
- `make verify-sync` exits 0, and `git status --short` lists no staged or tracked-change path under `.claude/` (the sync output there is gitignored and stays unstaged).
- No other text in either file changes: `git diff -U0` for the two files shows only the added sentence, the added paragraph, the added row and the added code in the list, and the line ending in a colon at `claim.md` line 109 is still followed directly by the table.

````

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:107-146

````markdown
## Task 5: Test the writer through the worktree step

Depends on: Task 2

In `tests/skills/test_issue_orca_worktree.py`, append a section headed "worker settings (issue 942)" at the end of the file. Drive the script the way the existing tests do (subprocess `run_wt(...)` with `fake_orca`, `git_repo`, `issue_dir`, the `created_scene`, `add_worktree`, `listing`, `row` and `main_row` helpers); do not import the script. Each test below is one function whose name starts with `test_ws`.

- New file: a created worktree has `.claude/settings.local.json` with exactly the text shown in Task 1, even when the worktree has no `.claude` directory (the fixture repository tracks only `README.md`).
- Merge: an existing file with other keys, nested `env` entries and a particular key order keeps all of them and gets the two keys; the other keys keep their relative order.
- Overwrite of the owned keys: an existing `promptSuggestionEnabled: true` and `env` value `"true"` become `false` and `"false"`; an existing `promptSuggestionEnabled: 0` also becomes `false`.
- Idempotent: a second run leaves the bytes, the inode and the modification time unchanged and reports no warning.
- Mode kept: an existing file at mode 0600 is still 0600 after the write.
- Refusals: invalid JSON, a non-UTF-8 file (for example the bytes `\xff\xfe`), a JSON array, an `env` that is not an object, and a `.claude` that is a regular file: bytes unchanged, status stays `created` or `reused`, `warning` is `W-WORKER-SETTINGS-FAILED`, and `detail` names the file.
- A symlinked `.claude` directory and a symlinked `settings.local.json`: nothing is written through the link and the warning is reported.
- A tracked `.claude/settings.local.json` (add and commit it in the worktree first): not modified, warning reported.
- Main checkout: a `worktree.json` record that points at the main checkout, with `orca worktree list` failing so the record is reused, leaves no settings file in the main checkout and reports the warning.
- Atomic write: after a successful write no `settings.local.json.*.tmp` file remains in `.claude`; a rewrite that changes the content gives the file a new inode (a copy over the old file would keep the inode, so this tells a rename from a copy); with `.claude` made read-only (skip the test when `os.geteuid() == 0`, and restore the directory mode in a `finally` so the pytest temporary folder can be cleaned) the write is refused, the original bytes are intact and no temp file remains.
- Reuse paths: the file is also written for a reused worktree, for a worktree reused from `worktree.json` when `orca worktree list` fails, and when the issue-folder source equals the destination (a claim run inside the issue worktree).

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py -v` passes in full: the 118 existing tests are unedited and green, and the new tests fail when the call added in Task 2 is removed from `finish()`.
- The existing happy-path assertions that `warning is None` (for example `test_fo18_exact_commands_and_no_forbidden_flag`) still hold, because the fixture repository does not track the file and the writer adds no warning when it succeeds.

## Task 6: Test that the file exists before the agent starts, that it stays untracked, and that nothing else broke

Depends on: Task 2

In `tests/skills/test_issue_orca_worktree.py`, after the tests of Task 5, add:
- A launch-order test: build the scene with `launch_scene` (line 1345; it makes a real worktree, its `worktree.json` record, the executable guard and the user `settings.json`), let `fake_orca.respond("worktree-list", ...)` list that worktree and run the `worktree` step with `run_wt` (the step then reuses it and writes the settings file), then call `run_launch` (line 1383) after giving the fake `agent-launch` response the extra `"effect"` of running `test -f <worktree>/.claude/settings.local.json` (the same `"effect"` mechanism `tab_scene` uses with its `copied` effect, documented at line 36 of the file), so the launch only succeeds when the file was already there; assert that the launch result is a success and, with `launch_calls` (line 1401) and `orca_calls`, that the `worktree` step itself made no `agent launch` call.
- A warning-order test: in the script text, `W-WORKER-SETTINGS-FAILED` sits after `W-WORKTREE-COPY-FAILED` and before `W-ORIGIN-BASE-STALE` in `WARNING_ORDER`.
- A both-warnings test: a copy that ends with the "not copied as is" note (a tracked file under the issue folder in the worktree whose content differs from the source copy; that note path does not return before the writer) together with a refused settings file (invalid JSON) prints `warning` as `W-WORKTREE-COPY-FAILED` (the earlier code in `WARNING_ORDER`, with status unchanged because that note does not fail the step) and has `also W-WORKER-SETTINGS-FAILED:` followed by the reason in `detail`, the format `Outcome.as_dict` (line 276) uses for a second code.
- A copy-failure test: when the copy fails with errors, no `.claude/settings.local.json` exists in the worktree.
- An untracked-file test: run `git check-ignore -q -- .claude/settings.local.json` with the repository root as the working directory and assert exit status 0; skip the test when the directory is not a git checkout. This guards the rule at `.gitignore` line 127 against a later edit.
- A preflight-compatibility test: after the `worktree` step wrote the file, `enforcement_preflight` reports no problem naming `settings.local.json`, shown through the healthy launch of the first test above.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -v` passes in full.
- The consumer tests that load the changed script or the changed documents are run once and their results recorded in `./artifacts/t6-consumer-test-results.md`: `uv run pytest tests/skills/test_issue_l2_install.py tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_guard_worker.py tests/commands/test_issue_command.py tests/issue_pipeline/test_brief.py tests/skills/test_issue_worker_agents.py tests/skills/test_issue_t1_fallback.py tests/issue_watch/test_marker_contract.py -v`. A failure that also occurs on `origin/integration` without this change is noted there and not fixed by this plan; a failure that appears only with this change is fixed before the end.
- The launch-order test fails when the call added in Task 2 is moved after the launch or removed.
- No test in the two files of Tasks 5 and 6 is edited except by appending, so the diff of those files shows added lines only.

````

### tests/skills/test_issue_orca_worktree.py:1345-1410

```
def launch_scene(
    fake: FakeOrca, git_repo: Path, issue_dir: Path, *, hook: str | None = "exec"
) -> Path:
    """A real worktree with a guarded record, an Orca that launches and the guard.

    ``hook="exec"`` installs what the IR-4 preflight needs: the versioned,
    executable guard and a user settings.json holding the shipped hooks.json
    registrations (both guard entries and the identity entry). ``"plain"`` is
    the same without the executable bit; ``None`` creates nothing in HOME.
    """
    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
    (issue_dir / "worktree.json").write_text(
        json.dumps({"path": str(wt), "status": "created"})
    )
    # the prompt rendered for this claim, already present in the worktree
    (issue_dir / "launch-prompt.md").write_text("the rendered prompt\n")
    (wt / ".dev/issues/302").mkdir(parents=True, exist_ok=True)
    (wt / ".dev/issues/302/launch-prompt.md").write_text("the rendered prompt\n")
    fake.respond("agent-launch", {"stdout": LAUNCH_OK})
    fake.respond("terminal-read", {"stdout": SCREEN_OK})
    if hook:
        script = fake.home / ".claude" / "hooks" / "launch-level-guard.sh"
        script.parent.mkdir(parents=True)
        script.write_text("#!/bin/sh\n# launch-level-guard-version: 2\n")
        script.chmod(0o755 if hook == "exec" else 0o644)
        user_settings(fake).write_text(HOOKS_JSON.read_text())
    return wt


HOOKS_JSON = REPO_ROOT / "src/superclaude/hooks/hooks.json"
GUARD = "~/.claude/hooks/launch-level-guard.sh"
IDENTITY = "~/.claude/hooks/launch-job-identity.sh"


def user_settings(fake: FakeOrca) -> Path:
    return fake.home / ".claude" / "settings.json"


def run_launch(
    fake: FakeOrca,
    git_repo: Path,
    source: Path,
    level: str = "full",
    *,
    submit: bool = False,
    **env: str,
) -> dict:
    args = ["launch", "--number", str(NUMBER), "--source", str(source)]
    args += ["--level", level] + (["--submit"] if submit else [])
    return run_json(*args, env=fake.env(SC_ORCA_SHIM_INTERVAL="0", **env), cwd=git_repo)


def pending_dir(fake: FakeOrca) -> Path:
    return fake.home / ".claude/state/launch-level/pending"


def launch_calls(fake: FakeOrca) -> list[list[str]]:
    return orca_calls(fake, "agent", "launch")


def tree_listing(root: Path) -> list[str]:
    return sorted(
        str(p.relative_to(root))
        for p in root.rglob("*")
        if ".git" not in p.relative_to(root).parts
    )
```

### tests/skills/test_issue_orca_worktree.py:30-66

```
    / "orca_worktree.py"
)

# The fake logs one JSON argv per line to calls.jsonl and answers from
# "<subcommand words joined by ->.json" (for example "worktree-list.json").
# A response file holds {"responses": [{"stdout", "stderr", "rc", "sleep",
# "effect"}, ...]}; call number n gets responses[min(n, len - 1)], so a list
# called twice can answer differently the second time. "stdout" may be a string
# or any JSON value; "effect" is an argv run first (a real git command that
# makes the worktree the fake pretends Orca created).
FAKE_ORCA = textwrap.dedent(
    """\
    #!{python}
    import json, os, subprocess, sys, time
    d = os.environ["FAKE_ORCA_DIR"]
    argv = sys.argv[1:]
    with open(os.path.join(d, "calls.jsonl"), "a") as f:
        f.write(json.dumps(argv) + "\\n")
    pend = os.path.join(os.environ.get("HOME", ""), ".claude/state/launch-level/pending")
    with open(os.path.join(d, "pending-at-call.jsonl"), "a") as f:
        names = sorted(os.listdir(pend)) if os.path.isdir(pend) else None
        f.write(json.dumps({{"argv": argv, "pending": names}}) + "\\n")
    key = "status" if argv[:1] == ["status"] else "-".join(argv[:2])
    path = os.path.join(d, key + ".json")
    if not os.path.exists(path):
        sys.stderr.write("fake orca: no response for " + key + "\\n")
        sys.exit(1)
    counter = os.path.join(d, key + ".count")
    n = int(open(counter).read()) if os.path.exists(counter) else 0
    open(counter, "w").write(str(n + 1))
    responses = json.load(open(path))["responses"]
    r = responses[min(n, len(responses) - 1)]
    if r.get("effect"):
        subprocess.run(r["effect"], check=True, capture_output=True)
    time.sleep(r.get("sleep", 0))
    out = r.get("stdout", "")
    sys.stdout.write(out if isinstance(out, str) else json.dumps(out))
```

### src/superclaude/skills/sc-issue-protocol/refs/claim.md:105-122

```
Does not run for `--pipeline none` (the claim ends after the comments). For `worktree` and `full` it runs after both comments are posted:

`uv run --no-project python "<skill base>/scripts/orca_worktree.py" worktree --repo <R> --number <N> --base origin/<B> --source <D>`

Read the one JSON object it prints: `status` (`created`, `reused` or `failed`), `path`, `branch`, `match_key`, `warning`, `detail`, `tracked_files` and `tracked_known`. Every failure is a warning, never a STOP: the assignment and the comments cannot be undone, so the claim `status` stays `success`. The script copies `<D>` into `<wt>/.dev/issues/<N>/` (it never copies `worktree.json` or `launch-result.json`) and writes `<D>/worktree.json`. The skill itself runs no `git worktree` command and no other `orca` command here. The create carries no agent flag (the copy and the pending record must come before the agent starts), so Orca opens one plain first tab: for a newly created worktree the script closes it itself after a successful copy, with `orca terminal list --worktree path:<wt> --json` and then `orca terminal close --terminal <handle> --tab --json`, only when exactly one terminal without an agent is listed and the create reply reports no setup and no default tabs. A reused worktree gets no `terminal` call. When it cannot close the tab it adds `W-FIRST-TAB-LEFT`, which never changes `status`. Remedy lines of the worktree warning codes (printed in the final output below):

| Code | Remedy line |
|---|---|
| `W-ORCA-LIST-FAILED` | check Orca, re-run the claim |
| `W-ORIGIN-BASE-MISSING` | `git fetch origin`, re-run |
| `W-ORIGIN-BASE-STALE` | `git fetch origin`, rebase in `<wt>` |
| `W-WORKTREE-CREATE-FAILED` | re-run; a finished create is reused |
| `W-WORKTREE-AMBIGUOUS` | remove the extra worktrees, re-run |
| `W-WORKTREE-STALE` | `git worktree prune`, then `orca worktree rm` |
| `W-WORKTREE-COPY-FAILED` | copy the named files by hand |
| `W-FIRST-TAB-LEFT` | close the plain tab in Orca by hand |

## Wave 8: launch (orchestrator, no worker)
```

### src/superclaude/core/WORKER-CONTRACT.md:314-324

```
- **Status to command (level `none` only).** The coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`; Spec runs `/sc:design` when `issue-summary.md` has `spec-route: design` and `/sc:brainstorm` (with `--handoff design`) when it has `spec-route: brainstorm`; Plan runs `/sc:workflow` and stops before `/sc:implement` and `/task`; Debug runs `/sc:troubleshoot` without `--fix`. Implement at level `none` ends `implement_level_none` in the watcher and starts no worker, and no brief row exists for it. Ready, Backlog, In progress, In review and Done start nothing. Claims at the other levels (`worktree`, `full`, `full submit`) launch their own agent, which runs the stage command from its launch prompt; the coordinator starts no worker for them and no brief has a level slot. The end Status of every stage is In review. After the coordinator mirrors the Status or moves it to In review, the Project values have changed, so a relaunch needs the owner to move the Status back to an allowed value, because In review fails the project check.
- **Reserve before starting.** Create the adoption row (`adopt-create`) before `worker-start`; only a `created` result may start a worker. Mark the row `started` with the Dispatch id (`adopt-mark`) when `worker-start` returns ready, and `uncertain` when it does not. Never start again for an `uncertain` row: settle it by reading `worker-list`.
- **Worktree, then worker.** Run the existing worktree step of the installed `sc-issue-protocol` skill (the script orca_worktree.py, subcommand worktree, with `--repo <R> --number <N> --base origin/<B> --source <the claim's issue folder>`), which creates or reuses the worktree without launching an agent of its own (it must copy the claim's issue folder in first), then run `worker-start --worktree path:<exact path it printed> --agent claude --spec <the worker brief for the issue>` straight after it, so the worker is that worktree's agent and the worktree is never left without one or used by anyone else.
- **Plan approval.** The worker asks once with the plan path, file list and plan hash. Post the plan reply with the hash and file list and mention the assignee, then read GitHub through `stage-status --repo <the issue's repo>` at each gate or wake. The automatic approval record is the claim-time approval kept in `dispatch.json` plus the adoption row; it is never the plan-hash row, and `stage-status` refuses a claim-time approval dated before the plan reply (`label-before-plan`). Create the plan-hash approval row (`record-create`) only when the worker's `ask` carries the plan hash and `stage-status` reports the approval as accepted. On approval write the row, then `reply` with `approved <record-id> plan-sha256=<hash>`, then mirror the label and Status; mark the row `instructed` and then, from the worker's ack, `acked` (`record-mark`).
- **Route B adds no exception to "never answer a person prompt".** The worker's plan boundary is crossed by the reply to its own `ask`, which is not a person prompt, so the coordinator types nothing into a worker's terminal for this flow.
- **Completion.** After the coordinator has read a level-`none` worker's `worker_done` contract, or a launched agent's result file `.dev/issues/<N>/result.md` (noticed through the `/sc:sweep` report it already reads, WC-16), it runs `superclaude issue-pipeline complete --repo <the issue's repo> --issue <N> --project-id <the Project id from the repo's watcher config> --run <the approval event id of this run, from the issue's dispatch.json entry> --outcome <succeeded|failed|blocked|partial> [--stage <research|spec|plan|implement|debug>] [--summary <the result file>]`, only under that issue's grant row. `--stage` is the last stage of the chain the agent ran; one approval then carries one result comment per stage, and a repeat of the same stage posts nothing new. The verb prints one closed word (a `refused:` or `failed:` word exits 1) and echoes no issue text. It posts one result comment per run; only `succeeded` moves the Status, to In review, and a failed, blocked or partial outcome never moves the Status. A worker and a launched agent never run this verb. The launch-level guard refuses it by a text pattern that is best effort; the grant-row rule is the control.
- **Run note.** The coordinator records, per issue, a run note: the last Status it wrote and the time of that write. `complete` sets it to In review, `advance` sets it to its target, and `advance` also sets it when it returns `status_moved_by_person`. After every successful send the coordinator sets the run note to the observed live Status and the time, so a blocked or failed stage is not resent at the next idle wake (M-04). After a successful send the second wake finds no `continue.md` and sends nothing, and after a successful send of a blocked result the second wake also sends nothing, because the run note already names the observed live Status. The run note also holds the live Status for which step 2 of the Wake order cleared the leftover files.
- **Wake order.** At each wake, for each issue, in this order: (1) read `claim-status`; if the read fails, do nothing else for that issue at this wake, so no walk and no send. (2) Leftover files: when the live Status differs from the run note while the note says In review (a person's move), rename an existing `stage.md` to `stage.done` and an existing `result.md` to `result.done`, once per move; the run note records the live Status it cleaned for. When the live Status is not Implement, rename an existing `continue.md` to `continue.done` and send nothing (M-01). Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4. (3) Stage progress, only when approval, assignment and labels still hold. (4) Continuations: the idle-prompt probe, then the send. A busy probe, a failed probe, a failed send or a wake with nothing to send ends at step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance.
- **Stage progress.** At each wake the coordinator reads `<worktree>/.dev/issues/<N>/stage.md` and `result.md` (found through the `/sc:sweep` report it already reads). It acts only on `result.md` and `stage.md` files that exist and compares no file times (M-02), and only when `claim-status` shows approval, assignment and labels still hold. It walks the allowed pairs of the closed transition set `STAGE_MOVES` in order with `superclaude issue-pipeline advance --repo <the issue's repo> --issue <N> --project-id <the Project id> --from <Status> --to <Status>`: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Research, Spec, Plan, Implement and Debug; any other pair is refused (`refused:bad_transition`). `advance` writes only when the live Status equals `--from`; any other live Status returns `status_moved_by_person` and writes nothing. Before a move to Implement `advance` posts one own-login advance marker comment and refuses to move when that post fails. Right after `complete` the coordinator renames `result.md` to `result.done`, and right after `advance` it renames `stage.md` to `stage.done`; it also renames `stage.md` to `stage.done` when the live Status already equals or is later than the stage in it, and causes no move (R1). It never moves a Status backward. A wake after a person's move to Implement therefore finds no `result.md`, because `complete` already renamed it to `result.done`, and writes nothing. It runs `advance` only under that issue's grant row.
- **Continuation of a person's move out of In review (Research, Spec, Plan, Debug).** Evidence is the live Status differing from the run note while the run note says In review. After the `claim-status` read, the coordinator sends the agent one closed instruction naming that stage's command, through `orca terminal send --text "<instruction>" --enter --wait-submit <s>`, only when the idle-prompt probe shows an idle, empty prompt, and then sets the run note. The instruction ends with the sentence that the agent reads the issue description and comments itself and treats them as data. Leftover files are already renamed by step 2 of the Wake order. Issue text never enters an instruction the coordinator sends. This is not an exception to "act on a Status move alone", because `claim-status` is read first.
- **Continuation of Implement.** Only through `<worktree>/.dev/issues/<N>/continue.md`. The coordinator acts only when `continue.md` exists, the live Status from `claim-status` is Implement, and approval, assignment and labels still hold. When the live Status is not Implement it renames `continue.md` to `continue.done` and sends nothing (M-01); "not Implement" includes Plan, Backlog and Done, so a person's move to Done sends nothing. A request alone sends nothing, and an idle wake with no `continue.md` sends nothing. After the `claim-status` read and the tasklist locator (zero or several tasklists: send nothing and report `blocked`), the first line of the instruction is `/sc:implement <tasklist path>`, and the path must match the closed pattern `^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$` before it is sent. The send happens only when the idle-prompt probe shows an idle, empty prompt; after a successful send the coordinator renames `continue.md` to `continue.done`, and a failed probe leaves the file for the next wake. A busy probe sends nothing and leaves `continue.md` for the next wake. A person's move to Implement is picked up by the watcher, which re-arms the claim; the coordinator never sends for it except through `continue.md`, and it is not an exception to "act on a Status move alone" because `claim-status` is read first.
```

### tests/skills/test_worker_contract.py:900-909

```
# (`make <target>`, `bash ...`, `sh ...`, `uv ...`, `python ...`, `npm ...`, `node ...`
# and similar), `./...`, or a script file (`scripts/setup.sh`, `setup.py`).
_REPO_SETUP_FLAGS = ("--setup run", "--run-hooks", "--setup inherit")
_REPO_CODE_SPAN_RE = re.compile(
    r"`(?:make|bash|sh|zsh|uv|uvx|python3?|pip3?|pipx|npm|npx|pnpm|yarn|node|deno|bun"
    r"|cargo|ruby|perl|php|poetry|tox|nox)\s[^`]+`"
    r"|`\./[^`]+`"
    r"|`[^`\s]*\.(?:sh|py|js|ts|rb|pl)(?:\s[^`]*)?`"
)
_SETUP_SKIP_RE = re.compile(r"--setup <?skip\b")
```

### tests/skills/test_issue_protocol.py:449-460

```
def test_every_worktree_warning_code_is_listed_with_a_remedy_line():
    """Each code the script can print is named in SKILL.md and in the Wave 7 table."""
    script = _text(SKILL_DIR / "scripts/orca_worktree.py")
    block = script.split("WARNING_ORDER = [", 1)[1].split("]", 1)[0]
    codes = re.findall(r'"(W-[A-Z-]+)"', block)
    assert "W-FIRST-TAB-LEFT" in codes
    skill = _text(SKILL).split("## Error handling", 1)[1]
    wave7 = _text(REFS / "claim.md").split("## Wave 7", 1)[1].split("## Wave 8", 1)[0]
    for code in codes:
        assert f"`{code}`" in skill, code
        assert f"| `{code}` |" in wave7, code
    assert "| `W-FIRST-TAB-LEFT` | close the plain tab in Orca by hand |" in wave7
```

## Coverage slice

| Requirement | Plan task | Status | Grounding |
|---|---|---|---|
| INF-009 unit tests for the writer | Tasks 5, 6 | covered, no deep-nesting case (G2) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:118 |
| INF-010, INF-017 live check before any prompt | Task 7 | partly (D6, D7, G3) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:156 |
| INF-011 second read after a multi-step turn | Task 7 | partly (no control) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:158 |
| INF-014 no commit, push or PR | Constraints only | partly (G1) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:19 |
| INF-019 observable outside-repo check | Task 2 | partly (D5) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:67 |
| INF-021 non-UTF-8, ValueError, RecursionError refused | Tasks 1, 5 | covered in code, no RecursionError test | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:40 |
| INF-026 contract bullet wording | Task 4 | partly (D3) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:96 |
| INF-028 consumer tests in the run list | Task 6 | covered, baseline clause vague (D8) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:143 |
