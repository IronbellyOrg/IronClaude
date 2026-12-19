# Reviewer brief 2 (persona: qa; UC-1 pre-execution review of a plan)

## T1 card excerpt

Verbatim from `.dev/reflect/pre-ownerDecisionC-20261130204644/t1-card.md`: the coverage matrix, the best-practice grade and the gap registry. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

#### 2 and 3. Pass 2 rows, containment match and judgement

Every quote was checked as a verbatim substring of `source.md` at the cited line. Fixed stopword list, tokens `[a-z0-9_]+`, case-folded.

| Row | Quote (shortened to its key words) | Cite | Best task, ratio, method | Really covered? |
|---|---|---|---|---|
| INF-001 | "The owner chose to turn Claude Code's prompt suggestions OFF for worker sessions (option C): a worker-only settings file written by this repository's claim and start steps…" | source.md:4 | T2 0.550, none | yes. The Goal line (plan:15) and Tasks 1 and 2 deliver it. |
| INF-002 | "Write `.claude/settings.local.json` into a worker worktree with `promptSuggestionEnabled` set to `false` and an `env` entry…" | source.md:7 | T1 1.000, containment | yes. Task 1. |
| INF-003 | "Merge into an existing file; never overwrite other keys; keep the file valid JSON; write it with a temp file and an atomic rename." | source.md:7 | T5 0.769, containment | yes, but the real owner is Task 1 (merge and `atomic_write_text`). Task 5 only tests it. |
| INF-004 | "The file must stay untracked (`.claude/` is gitignored except `.claude/settings.json`; check `.gitignore` and never stage it)." | source.md:7 | T3 0.667, containment (T6 ties, T3 wins on order) | yes. Task 1 refuses a tracked file, Task 6 adds the `check-ignore` test, and Task 3 forbids staging `.claude/`. |
| INF-005 | "Where: the worktree step of `src/…/orca_worktree.py` (…), so it covers both the claim launch and the coordinator start path…" | source.md:8 | T7 0.720, containment | yes, but the mechanical match is the wrong task. Tasks 1 and 2 (`finish()`) are the real cover. |
| INF-006 | "Also decide whether `/home/coder/.claude/WORKER-CONTRACT.md` needs one line saying a coordinator…must prepare it the same way…" | source.md:8 | T7 0.591, none | yes. Task 4 adds the bullet, and the decision not to require coordinator preparation is recorded at plan:26. The mechanical miss is a near-threshold miss. |
| INF-007 | "Do NOT edit `~/.claude/settings.json` (…) and do NOT edit the `ccsession-orca` wrapper (…)." | source.md:9 | T2 0.467, none | partly. It is in Constraints (plan:20) and Task 2's acceptance line (plan:70). Task 2 cannot check `~/.claude` with `git diff` (defect D5). |
| INF-008 | "Keep the contract rule "send nothing when unsure" for person sessions; this change does not remove it." | source.md:10 | T7 0.600, containment (exactly at the floor) | yes. The real cover is Constraints (plan:22) and Task 4's acceptance (plan:96), not Task 7. The mechanical match is incidental. |
| INF-009 | "Tests: unit tests for the writer (new file, merge, …file stays untracked); a test on the worktree step that the file exists before the agent starts." | source.md:11 | T5 0.621, containment | yes. Tasks 5 and 6. |
| INF-010 | "Live check to put in the plan: start a fresh disposable session in a prepared worktree and read its screen with `orca terminal read…`…" | source.md:11 | T7 0.923, containment | yes. Task 7. |
| INF-011 | "Also a session after a multi-step turn should show no suggestion text." | source.md:11 | T7 1.000, containment | yes. Task 7. |
| INF-012 | "Name the overlap in the plan and state the order: this change goes after 949's pull request, or in a separate function that does not touch the same lines." | source.md:21 | T1 0.467, none | yes. Constraints (plan:23) and Task 1's start condition (plan:34). The 949 line ranges are UNVERIFIED in the plan itself. |
| INF-013 | "Workers already running (468, 942, 949, 950) keep suggestions until restarted; say so in the plan." | source.md:22 | T7 0.846, containment | yes. Constraints (plan:24) and Task 7's acceptance (plan:155). |
| INF-014 | "No commit, push or pull request. Stop at the plan approval step." | source.md:24 | T1 0.250, none | partly. It is a Constraints-only line (plan:19) and no task enforces it. |
| INF-015 | "our sessions show them anyway, so do not rely on the default." | source.md:17 | T7 0.167, none | yes. Task 1 writes explicit values, and Constraints (plan:25) lists the default as NOT verified. |

Full ratio vectors, T1 to T7, for the close or ambiguous rows: INF-004: 0.417, 0.417, 0.667, 0.25, 0.333, 0.667, 0.417. INF-006: 0.227, 0.318, 0.409, 0.5, 0.409, 0.318, 0.591. INF-008: 0.2, 0.2, 0.2, 0.5, 0.2, 0.1, 0.6.

#### 4. Metrics

- `parsed_count = 0`, `inferred_count = 15`, `coverage_pct = null` (parsed_total is 0).
- Matched rows (mechanical): INF-002, 003, 004, 005, 008, 009, 010, 011, 013 = 9. `coverage_pct_union = 9/15 = 0.6000`.
- `unmapped_requirements_union = [INF-001, INF-006, INF-007, INF-012, INF-014, INF-015]` (6 rows).
- `S_dev_density = 6/15 = 0.4000` (unmapped-ratio part only; no missing-implementations term).
- `coverage_degraded: parsed-sparse` applies (inferred 15 > parsed 0).
- Advisory judgement column: only INF-007 and INF-014 are "partly"; the other 13 are "yes". Four of the six mechanical misses are real coverage that the 0.6 floor misses (text sits in Constraints or acceptance lines). Two of the nine mechanical hits (INF-005, INF-008) match the wrong task.


### (i) best_practice_grade: 4 / 5

- Tasks stand alone: pass with caveats; Task 4 should depend on Task 2 because its bullet describes behaviour Task 2 creates (no `Depends on` line today). [INFERRED]
- No verification-only tasks: pass.
- No numbered or checkbox lines: pass (grep of `^\s*(\d+[.)]\s|- \[[ xX]\])` found nothing).
- Delivery files repo-relative: minor fail. Task 7 writes `./artifacts/t7-live-check-procedure.md` (plan:144), package-relative; the repo-relative path is `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/artifacts/t7-live-check-procedure.md`.
- Every source requirement covered: substantially; INF-007 and INF-014 rest on Constraints text and a few acceptance lines are weak (D5).
- Citations: most accurate (section 6).

### (ii) Gap registry

- G1, INF-014 (no commit, push or PR): only in Constraints (plan:19); no task acceptance line carries it. Grounded: `source.md:24`.
- G2, INF-007 (`~/.claude/settings.json` untouched): Task 2's acceptance (plan:70) uses `git diff --name-only`, which cannot see files outside the repository. Grounded: `plan:70`.
- G3, unverified claim written into the contract: Task 4's bullet says the input box "normally shows no grey suggestion", but Task 7 settles that and a person runs it later. Grounded: `plan:91` against `plan:25` and `plan:28`.
- G4, existing-file cases missing from Task 5: a non-UTF-8 file raises `UnicodeDecodeError`, a `ValueError`, not an `OSError`. Task 1 says "never raises" but names only `OSError` for the write (plan:43). `read_settings` catches `(OSError, ValueError)` (`orca_worktree.py:966`). [INFERRED]


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-30T20:39:52Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-942 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-942

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/source.md:1-24

````markdown
# Issue 942: owner decision of 2026-11-30 (input for /sc:workflow)

## Decision
The owner chose to turn Claude Code's prompt suggestions OFF for worker sessions (option C): a worker-only settings file written by this repository's claim and start steps into each worker worktree. Owner's words: "Turn suggestions off for worker sessions (promptSuggestionEnabled: false or CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false)" and, choosing the place, "C".

## What to plan (a plan only; no code edit)
1. Write `.claude/settings.local.json` into a worker worktree with `promptSuggestionEnabled` set to `false` and an `env` entry `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `false`. Merge into an existing file; never overwrite other keys; keep the file valid JSON; write it with a temp file and an atomic rename. The file must stay untracked (`.claude/` is gitignored except `.claude/settings.json`; check `.gitignore` and never stage it).
2. Where: the worktree step of `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (the step that creates or reuses `issue-<N>` and copies the claim folder in, before any agent starts), so it covers both the claim launch and the coordinator start path (`worktree` step, then `worker-start --worktree path:`). Also decide whether `/home/coder/.claude/WORKER-CONTRACT.md` needs one line saying a coordinator that starts a worker in a worktree it did not prepare must prepare it the same way (workers in worktrees not made by that step are not covered).
3. Do NOT edit `~/.claude/settings.json` (the owner's own sessions keep suggestions) and do NOT edit the `ccsession-orca` wrapper (it belongs to the Coder image).
4. Keep the contract rule "send nothing when unsure" for person sessions; this change does not remove it.
5. Tests: unit tests for the writer (new file, merge, existing keys kept, invalid existing JSON handled safely without data loss, idempotent re-run, atomic write, file stays untracked); a test on the worktree step that the file exists before the agent starts. Live check to put in the plan: start a fresh disposable session in a prepared worktree and read its screen with `orca terminal read --terminal <handle> --screen --json`; the earlier capture D1 shows a fresh unprepared session reads `❯ Try "refactor ccsession"`, so a prepared session should read a bare `❯`. Also a session after a multi-step turn should show no suggestion text.

## Facts from the official docs (code.claude.com, read 2026-11-30 by the coordinator)
- `promptSuggestionEnabled` is a documented settings key, allowed in any of user, project, local and managed settings files. It hides the grey prompt suggestions.
- `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION`: "Set to `false` to turn off prompt suggestions ... Takes precedence over the `promptSuggestionEnabled` setting". Off values: `0`, `false`, `no`, `off`, any casing.
- Two kinds of grey text: the startup example from git history, and next-prompt suggestions after a response. NOT verified: whether one switch removes both; the live check above settles it.
- Docs say suggestions are off by default in sessions that do not fetch feature flags (third-party provider or gateway); our sessions show them anyway, so do not rely on the default.
- Not verified: the setting's default value and complete allowed values (the docs page was truncated).

## Constraints and overlap
- Issue 949 (open, plan approved) also edits `orca_worktree.py` (its Tasks 10 to 12, the `enforce` subcommand and Wave 8). Name the overlap in the plan and state the order: this change goes after 949's pull request, or in a separate function that does not touch the same lines.
- Workers already running (468, 942, 949, 950) keep suggestions until restarted; say so in the plan.
- Evidence for the diagnosis: `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/SUMMARY.md`.
- No commit, push or pull request. Stop at the plan approval step.
````

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:74-88

````markdown
## Task 3: Document the settings write and the new warning code in the issue skill

Depends on: Task 2

Edit two skill files, both under `src/superclaude/skills/sc-issue-protocol/`:
- `SKILL.md`: in the "Wave 7, worktree" step (the numbered step beginning "Wave 7, worktree", around line 91) add one sentence saying the step also writes `.claude/settings.local.json` in the worktree with Claude Code prompt suggestions switched off, as a warning-only step; and add `W-WORKER-SETTINGS-FAILED` to the list of worktree warning codes in the "Error handling" row that begins "Worktree step fails or needs attention" (around line 161).
- `refs/claim.md`: in the Wave 7 section, after the paragraph that describes the copy and the first-tab close, add one paragraph that states what the file holds (the two keys), that an existing file is merged and never overwritten, that an invalid or unsafe existing file is left as it is and reported, that the file is untracked because `.claude/*` is gitignored, and that a worker already running keeps its suggestions until restarted; and add one table row `| `W-WORKER-SETTINGS-FAILED` | fix or remove the file named in the detail by hand, then restart that worker |` to the remedy table, between the `W-WORKTREE-COPY-FAILED` row and the `W-FIRST-TAB-LEFT` row.

Then run `make sync-dev` and `make verify-sync` from the worktree root so the development copies match; do not stage anything under `.claude/`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -v` passes, including `test_every_worktree_warning_code_is_listed_with_a_remedy_line` (line 449), which requires every code in `WARNING_ORDER` to appear in backticks in the "Error handling" part of `SKILL.md` and as a `| `CODE` |` row in the Wave 7 table of `refs/claim.md`, and the Wave 7 assertions at lines 262-276; no existing assertion in that file is edited.
- `make verify-sync` exits 0, and `git status --short` lists no staged or tracked-change path under `.claude/` (the sync output there is gitignored and stays unstaged).
- No other text in either file changes: `git diff -U0` for the two files shows only the added sentence, the added paragraph, the added row and the added code in the list.

````

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:102-121

````markdown
## Task 5: Test the writer through the worktree step

Depends on: Task 2

In `tests/skills/test_issue_orca_worktree.py`, append a section headed "worker settings (issue 942)" at the end of the file. Drive the script the way the existing tests do (subprocess `run_wt(...)` with `fake_orca`, `git_repo`, `issue_dir`, the `created_scene`, `add_worktree`, `listing`, `row` and `main_row` helpers); do not import the script. Each test below is one function whose name starts with `test_ws`.

- New file: a created worktree has `.claude/settings.local.json` with exactly the text shown in Task 1, even when the worktree has no `.claude` directory (the fixture repository tracks only `README.md`).
- Merge: an existing file with other keys, nested `env` entries and a particular key order keeps all of them and gets the two keys; the other keys keep their relative order.
- Overwrite of the owned keys: an existing `promptSuggestionEnabled: true` and `env` value `"true"` become `false` and `"false"`.
- Idempotent: a second run leaves the bytes, the inode and the modification time unchanged and reports no warning.
- Invalid JSON, a JSON array, and an `env` that is not an object: bytes unchanged, status stays `created` or `reused`, `warning` is `W-WORKER-SETTINGS-FAILED`, and `detail` names the file.
- A symlinked `.claude` directory and a symlinked `settings.local.json`: nothing is written through the link and the warning is reported.
- A tracked `.claude/settings.local.json` (add and commit it in the worktree first): not modified, warning reported.
- Atomic write: after a successful write no `settings.local.json.*.tmp` file remains in `.claude`; with `.claude` made read-only (skip the test when `os.geteuid() == 0`) the write is refused, the original bytes are intact and no temp file remains.
- Reuse paths: the file is also written for a reused worktree and for a worktree reused from `worktree.json` when `orca worktree list` fails.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py -v` passes in full: the 118 existing tests are unedited and green, and the new tests fail when the call added in Task 2 is removed from `finish()`.
- The existing happy-path assertions that `warning is None` (for example `test_fo18_exact_commands_and_no_forbidden_flag`) still hold, because the fixture repository does not track the file and the writer adds no warning when it succeeds.

````

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:122-137

````markdown
## Task 6: Test that the file exists before the agent starts, and that it stays untracked

Depends on: Task 2

In `tests/skills/test_issue_orca_worktree.py`, after the tests of Task 5, add:
- A launch-order test: build the scene with `launch_scene` (line 1345; it makes a real worktree, its `worktree.json` record, the executable guard and the user `settings.json`), let `fake_orca.respond("worktree-list", ...)` list that worktree and run the `worktree` step with `run_wt` (the step then reuses it and writes the settings file), then call `run_launch` (line 1383) after giving the fake `agent-launch` response the extra `"effect"` of running `test -f <worktree>/.claude/settings.local.json` (the same `"effect"` mechanism `tab_scene` uses with its `copied` effect, documented at line 36 of the file), so the launch only succeeds when the file was already there; assert with `launch_calls` (line 1401) and `orca_calls` that the `worktree` step itself made no `agent launch` call.
- A warning-order test: in the script text, `W-WORKER-SETTINGS-FAILED` sits after `W-WORKTREE-COPY-FAILED` and before `W-ORIGIN-BASE-STALE` in `WARNING_ORDER`, and when a copy failure and a settings refusal happen together the printed `warning` is `W-WORKTREE-COPY-FAILED` with `also W-WORKER-SETTINGS-FAILED` in `detail`.
- A copy-failure test: when the copy fails, no `.claude/settings.local.json` exists in the worktree.
- An untracked-file test: run `git check-ignore -q -- .claude/settings.local.json` with the repository root as the working directory and assert exit status 0; skip the test when the directory is not a git checkout. This guards the rule at `.gitignore` line 127 against a later edit.
- A preflight-compatibility test: after the `worktree` step wrote the file, `enforcement_preflight` reports no problem naming `settings.local.json`, shown through the healthy launch of the first test above.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_protocol.py -v` passes in full.
- The launch-order test fails when the call added in Task 2 is moved after the launch or removed.
- No test in either file is edited except by appending, so the diff of the two test files shows added lines only.

````

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:140-156

````markdown
## Task 7: Write the live-check procedure for a prepared session

Depends on: Task 2

Write `./artifacts/t7-live-check-procedure.md` in this package. It is for a person or an authorized coordinator, not for the executor, and it must state that. Contents, in plain bullets:
- Purpose and expected result: the capture `D1` in `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D1-idle-empty.raw.json` shows a fresh, unprepared session reading `❯ Try "refactor ccsession"`; a prepared session is expected to read a bare `❯`, and a prepared session after a multi-step turn is expected to show no suggestion text after `❯`.
- Setup: pick a throwaway issue number with no GitHub issue and a scratch source folder holding one file; run `uv run --no-project python src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py worktree --repo IronbellyOrg/IronClaude --number <throwaway> --base origin/integration --source <scratch folder>` from the repository root, read the printed `path`, `status` and `warning` (expect no `W-WORKER-SETTINGS-FAILED`), and print `<path>/.claude/settings.local.json` (expect the two keys).
- Session: start one disposable agent in that worktree with `orca agent launch --agent claude --worktree path:<path> --surface terminal --prompt "Reply with the single word: ready" --json` (the form used at `orca_worktree.py` lines 1826-1829), wait until it is idle, and save `orca terminal read --terminal <handle> --screen --json` as raw JSON with the run, handle, Claude Code version, Orca version, command and a `date -u` timestamp.
- Second read after a multi-step turn: send the session a prompt that makes it run two shell commands and then answer, wait until it is idle, and save a second read the same way.
- Pass and fail rules: pass when both reads show a bare `❯` on the input row and no text after it; fail when text follows `❯`, and then record which of the two switches (the setting or the environment entry) was present and whether the startup example or the next-prompt suggestion appeared, which settles the open facts in the Constraints.
- Clean-up: remove the throwaway worktree with `orca worktree rm --worktree name:issue-<throwaway>`; nothing from the check is committed.
- A results section left empty for the person to fill in, with the three saved file names to be listed there.

Acceptance criteria:
- The artifact exists at `./artifacts/t7-live-check-procedure.md`, names only commands that appear in this plan, in `orca_worktree.py` lines 1826-1829, in `src/superclaude/core/WORKER-CONTRACT.md` or in the project `CLAUDE.md`, and says in its first lines that the launch-level guard forbids an executor session from running it.
- It states that workers 468, 942, 949 and 950 keep suggestions until they are restarted, and that an unprepared worktree is not covered.
- It contains no numbered line and no checkbox, so the plan gate and `/sc:implement` do not read it as tasks.
````

### tests/skills/test_issue_protocol.py:449-460

```python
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

### tests/skills/test_issue_orca_worktree.py:1345-1371

```python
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
```

### tests/skills/test_issue_orca_worktree.py:1383-1394

```python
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
```

### tests/skills/test_issue_orca_worktree.py:853-886

```python
def test_fo18_exact_commands_and_no_forbidden_flag(
    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = created_scene(fake_orca, git_repo, reply=CREATE_OK)
    fake_orca.respond(
        "terminal-list", {"stdout": terminals(terminal_row("term_plain"))}
    )
    fake_orca.respond("terminal-close", {"stdout": TAB_CLOSED})
    data = run_wt(fake_orca, git_repo, issue_dir)
    assert data["status"] == "created" and data["warning"] is None
    main = os.path.realpath(git_repo)
    assert fake_orca.calls() == [
        ["worktree", "list", "--repo", f"path:{main}", "--limit", "500", "--json"],
        [
            "worktree",
            "create",
            "--repo",
            f"path:{main}",
            "--name",
            "issue-302",
            "--base-branch",
            "origin/master",
            "--no-parent",
            "--comment",
            MARKER,
            "--json",
        ],
        ["worktree", "list", "--repo", f"path:{main}", "--limit", "500", "--json"],
        ["terminal", "list", "--worktree", f"path:{wt}", "--json"],
        ["terminal", "close", "--terminal", "term_plain", "--tab", "--json"],
    ]
    for call in fake_orca.calls():
        for arg in call:
            assert not arg.startswith(FORBIDDEN_FLAGS), arg
```

## Coverage slice

| Row | Quote (shortened to its key words) | Cite | Best task, ratio, method | Really covered? |
|---|---|---|---|---|
| INF-001 | "The owner chose to turn Claude Code's prompt suggestions OFF for worker sessions (option C): a worker-only settings file written by this repository's claim and start steps…" | source.md:4 | T2 0.550, none | yes. The Goal line (plan:15) and Tasks 1 and 2 deliver it. |
| INF-002 | "Write `.claude/settings.local.json` into a worker worktree with `promptSuggestionEnabled` set to `false` and an `env` entry…" | source.md:7 | T1 1.000, containment | yes. Task 1. |
| INF-003 | "Merge into an existing file; never overwrite other keys; keep the file valid JSON; write it with a temp file and an atomic rename." | source.md:7 | T5 0.769, containment | yes, but the real owner is Task 1 (merge and `atomic_write_text`). Task 5 only tests it. |
| INF-004 | "The file must stay untracked (`.claude/` is gitignored except `.claude/settings.json`; check `.gitignore` and never stage it)." | source.md:7 | T3 0.667, containment (T6 ties, T3 wins on order) | yes. Task 1 refuses a tracked file, Task 6 adds the `check-ignore` test, and Task 3 forbids staging `.claude/`. |
| INF-005 | "Where: the worktree step of `src/…/orca_worktree.py` (…), so it covers both the claim launch and the coordinator start path…" | source.md:8 | T7 0.720, containment | yes, but the mechanical match is the wrong task. Tasks 1 and 2 (`finish()`) are the real cover. |
| INF-006 | "Also decide whether `/home/coder/.claude/WORKER-CONTRACT.md` needs one line saying a coordinator…must prepare it the same way…" | source.md:8 | T7 0.591, none | yes. Task 4 adds the bullet, and the decision not to require coordinator preparation is recorded at plan:26. The mechanical miss is a near-threshold miss. |
| INF-007 | "Do NOT edit `~/.claude/settings.json` (…) and do NOT edit the `ccsession-orca` wrapper (…)." | source.md:9 | T2 0.467, none | partly. It is in Constraints (plan:20) and Task 2's acceptance line (plan:70). Task 2 cannot check `~/.claude` with `git diff` (defect D5). |
| INF-008 | "Keep the contract rule "send nothing when unsure" for person sessions; this change does not remove it." | source.md:10 | T7 0.600, containment (exactly at the floor) | yes. The real cover is Constraints (plan:22) and Task 4's acceptance (plan:96), not Task 7. The mechanical match is incidental. |
| INF-009 | "Tests: unit tests for the writer (new file, merge, …file stays untracked); a test on the worktree step that the file exists before the agent starts." | source.md:11 | T5 0.621, containment | yes. Tasks 5 and 6. |
| INF-010 | "Live check to put in the plan: start a fresh disposable session in a prepared worktree and read its screen with `orca terminal read…`…" | source.md:11 | T7 0.923, containment | yes. Task 7. |
| INF-011 | "Also a session after a multi-step turn should show no suggestion text." | source.md:11 | T7 1.000, containment | yes. Task 7. |
| INF-012 | "Name the overlap in the plan and state the order: this change goes after 949's pull request, or in a separate function that does not touch the same lines." | source.md:21 | T1 0.467, none | yes. Constraints (plan:23) and Task 1's start condition (plan:34). The 949 line ranges are UNVERIFIED in the plan itself. |
| INF-013 | "Workers already running (468, 942, 949, 950) keep suggestions until restarted; say so in the plan." | source.md:22 | T7 0.846, containment | yes. Constraints (plan:24) and Task 7's acceptance (plan:155). |
| INF-014 | "No commit, push or pull request. Stop at the plan approval step." | source.md:24 | T1 0.250, none | partly. It is a Constraints-only line (plan:19) and no task enforces it. |
| INF-015 | "our sessions show them anyway, so do not rely on the default." | source.md:17 | T7 0.167, none | yes. Task 1 writes explicit values, and Constraints (plan:25) lists the default as NOT verified. |
