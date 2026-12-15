ab1f9545b3a6f75a4ac374f810d844e64b68e109
Review one task for spec compliance.

Task brief: ## Task 14: Write the skill comparison and the findings ledger

Depends on: Task 11, Task 13

Create `.dev/issues/1386/skill-comparison.md`: a source-backed comparison of the repaired unit with the real practice of the eight top skills (`sc-issue-protocol`, `sc-brainstorm-protocol`, `sc-workflow-protocol`, `sc-implement-protocol`, `sc-pr-submit-protocol`, `sc-post-release-protocol`, `sc-troubleshoot-protocol`, `sc-reflect-protocol`) and the developer guide checklist: for each part (frontmatter, file table, wave exit criteria, helper scripts and the helper rule, refs loaded per wave, stub files, error table, result contract, worker stance, a `DECISION NEEDED:` line, tests), what the skill does with the file and line, and whether `sc-post-release-protocol` now matches, differs on purpose (with the reason), or does not apply. Create `.dev/issues/1386/findings-ledger.md`: a table with one row for each of B1, M1 to M9 and N1 to N7 (N7 split into N7a, the install-script sentence, FIXED, and N7b, the owner's re-read of the stale design decisions Q4 and Q6, OWNER-GATED because the design file is not in this checkout), each with grade, status (FIXED with the file and the test that fails without the fix, OWNER-GATED, or NO-CHANGE with evidence) and evidence. M6 is NO-CHANGE: the release page Step 6 already says "report and manifest" and points at the WARN bullet of Wave 0 (pull request 1375), and `tests/docs/test_release_procedure.py` pins both. Add a row for the live-only checks that stay owner-gated: a real worker dispatch refused by the brief guard, a real run on a throwaway repository, and a real `/sc:pr-submit` of a docs pull request. Run `make sync-dev`, `make verify-sync`, `make lint` and `uv run pytest -q` and record the results.

Acceptance criteria:
- The ledger has a row for every finding ID of the review table (B1, M1 to M9, N1 to N7) and no row left without a status; every FIXED row names a file and a test that fails without the fix; every OWNER-GATED row names exactly what a person must do and why code cannot.
- The comparison names at least the file and line of one concrete practice per part for each of the eight skills it compared.
- `make verify-sync`, `make lint` and the full test run print no failure that this change introduced.

AC ids: T14.AC1, T14.AC2, T14.AC3
T14.AC1 = The ledger has a row for every finding ID of the review table (B1, M1 to M9, N1 to N7) and no row left without a status; every FIXED row names a file and a test that fails without the fix; every OWNER-GATED row names exactly what a person must do and why code cannot.
T14.AC2 = The comparison names at least the file and line of one concrete practice per part for each of the eight skills it compared.
T14.AC3 = `make verify-sync`, `make lint` and the full test run print no failure that this change introduced.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: ab1f9545b3a6f75a4ac374f810d844e64b68e109
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-post-release-protocol/SKILL.md b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
index 5d9817483..9ac0c490d 100644
--- a/src/superclaude/skills/sc-post-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
@@ -1,7 +1,7 @@
 ---
 name: sc:post-release-protocol
 description: "Post-release follow-through protocol backing the /sc:post-release command. Synchronizes and creates a shipped version's entire EXTERNAL SURFACE — user docs, technical docs and install/deploy scripts (validated by real end-to-end runs) — so a freshly tagged release is fully documented and installable by a brand-new user. Invoked ONLY by /sc:post-release (e.g. /sc:post-release v1.4.1)."
-allowed-tools: Read, Glob, Grep, Edit, Write, Bash, Task, TodoWrite, Skill
+allowed-tools: Read, Glob, Grep, Edit, Write, Bash, Task, Skill
 argument-hint: "<version> — an existing release tag (e.g. v1.4.1). Optional: --output <dir>"
 ---
 
@@ -69,9 +69,9 @@ Paths are relative to `<skill base>` (the folder that holds this `SKILL.md`; Wav
 | `scripts/resolve.py` | The helper: tag identity, lineage, the baseline manifest, and the stub and finish of the two output files. It is run, never read into context. | Called from Wave 0 on, as `uv run --no-project python "<skill base>/scripts/resolve.py" <subcommand>` |
 | `templates/post-release-report.md` | Report template; its first line is the run status | Copied by `stub` at the end of Wave 2, filled in Wave 5 |
 | `templates/post-release-manifest.json` | Manifest template (schema 2: `status`, `lineage`) | Copied by `stub` at the end of Wave 2, filled in Wave 5 |
-| `refs/golden-rule-evidence.md` | The honesty discipline that governs every workstream | Wave 0, once, up front |
+| `refs/golden-rule-evidence.md` | The honesty discipline that governs every workstream | Wave 0, once, up front; read again in Wave 5 for the honesty check |
 | `refs/fan-out-pattern.md` | The scanner, consolidator and writer team, and the read-only scanner rules | Wave 3, before the first scan |
-| `refs/workstream-playbook.md` | Per-workstream scan partitions, gap criteria and acceptance; `#workstream-c` for install classification | Waves 3 and 4, for each workstream you run |
+| `refs/workstream-playbook.md` | Per-workstream scan partitions, gap criteria and acceptance; `#workstream-c` for install classification | Waves 2, 3 and 4, for each workstream you run |
 | `refs/additive-diff.md` | The additive procedure, and which manifest is a baseline | In additive mode only (the Wave 1 `baseline` call said `FOUND`) |
 
 ---
@@ -253,7 +253,7 @@ When both files are filled, run `uv run --no-project python "<skill base>/script
 
 **Output:** `post-release-report.md` + `post-release-manifest.json` written; golden-rule honesty check passed; RUN/RESULT headers emitted at the right wave boundaries; 8 return-contract fields emitted (plus the convention-only `duration_sec` in the RESULT header).
 
-**Exit criteria:** report + manifest written, golden-rule honesty check passed (no fabricated coverage/results/e2e pass), RESULT header emitted as the final chat message + final audit.log line + first block of the report, and all 8 return-contract fields populated (the RESULT header additionally carries `duration_sec` as a convention-only field; see "Machine-readable headers").
+**Exit criteria:** report + manifest written, `finish` printed `DONE` (both files say `complete`), golden-rule honesty check passed (no fabricated coverage/results/e2e pass), RESULT header emitted as the final chat message + final audit.log line + first block of the report, and all 8 return-contract fields populated (the RESULT header additionally carries `duration_sec` as a convention-only field; see "Machine-readable headers").
 
 ---
 
@@ -345,6 +345,9 @@ On completion, report these fields (and emit the RESULT header above) for a call
 | The helper cannot run (`uv` is not installed, or `scripts/resolve.py` is missing, or it prints no `RESOLVE` line) | STOP and say which; tag identity, lineage, the baseline and the stub are never decided by hand | install `uv` or reinstall the skill, then run the command again |
 | `<version>` not tagged (`TAG_MISSING`) | STOP (no tag locally or on origin); run it after the release step | none |
 | Only longer names start with `<version>` (a partial match) | STOP, list the `similar` names, never pick one | run again with the exact tag |
+| The tag name is not a valid tag name (`TAG_BAD_NAME`) | STOP: `<version>` is not a valid tag name | run again with the exact tag |
+| The tag is local and origin did not answer (`TAG_LOCAL_UNVERIFIED`) | go on with the local tag; record the lineage as `unverified`, never as passed | run again when origin answers, for a verified result |
+| A `stub` is refused (`template-missing`, `template-invalid` or `existing-manifest-not-replaceable`) | STOP with its `reason`; nothing else is written | fix the named file or reinstall the skill, then run again |
 | Tag exists only locally (`TAG_LOCAL_ONLY`) | STOP with "tag exists only locally" | publish the tag, then run again |
 | Origin could not be reached and the tag is not local (`TAG_UNREACHABLE`) | STOP with "tag not found locally and origin could not be reached" | run again when origin answers |
 | The tag differs between local and origin (`TAG_DIFFERS`) | STOP before any scan or write, with a release-integrity finding that gives both commits; never retarget, move or delete the tag | the owner decides which commit is right |
@@ -398,6 +401,6 @@ On completion, report these fields (and emit the RESULT header above) for a call
 - **PR target** — open PRs against the repo's own `origin`, with `--base <default-branch>` (the Wave 1 value; a value that came from the offline fallback is never used as a PR base: ask the user) and its contribution conventions. Also name the target repository explicitly on every pull request command, set from the `origin` remote, because in a fork the default can be the parent; if the host repo names a PR command, use it. **Never retarget a PR at anything other than `origin`** (a fork's upstream, or any other repo) without explicit user authorization in the same session. A wrong PR target is a high-cost mistake — especially when a plausible sibling repo exists in the same org, which is exactly when a hardcoded owner/name would misfire. Resolve the target from `git remote -v` at runtime, never from memory.
 - **Never stage machine-generated / sync-output dirs** — respect whatever the host repo marks as generated or vendored (check its `.gitignore` and docs) and don't `git add` those paths. Note the convention varies: some repos gitignore such dirs, others commit them — follow the host repo's actual practice, don't assume.
 - **No secrets, ever** — deploy creds/tokens live only on the target host. Never write them into docs, scripts, transcripts, or the manifest. Scrub any that appear in an e2e transcript before saving it.
-- **Confirm outward-facing / hard-to-reverse actions** — provisioning a VM, running install scripts against a real target, committing, and opening a PR all get confirmed first unless the user pre-authorized them this session.
+- **Confirm outward-facing / hard-to-reverse actions** — provisioning a VM, running install scripts against a real target, committing, and opening a PR all get confirmed first unless the user pre-authorized them this session. A message that waits for the person (the output-directory question and each confirmation above) ends with one line that starts exactly `DECISION NEEDED:` followed by the question and, for a choice, the options.
 - **Additive path is first-class** — even on a ground-up run, write the manifest cleanly and completely so the next release's additive diff is trivial. A good manifest now is what makes future runs incremental instead of another full pass.
 - **Respect the host repo's own conventions** — a project may have its own contribution rules (PR targets, protected paths, generated dirs that must not be staged). Read them from the repo (`CONTRIBUTING`, its agent/AI guidance file, `.gitignore`) at runtime and follow them; never carry one project's rules into another's output.
diff --git a/tests/skills/test_post_release_contract.py b/tests/skills/test_post_release_contract.py
index 017c6a39a..f462c98bc 100644
--- a/tests/skills/test_post_release_contract.py
+++ b/tests/skills/test_post_release_contract.py
@@ -548,3 +548,79 @@ def test_skill_folder_is_named_with_the_protocol_suffix():
     assert _SKILL_DIR.name == "sc-post-release-protocol"
     assert (_SKILL_DIR / "SKILL.md").is_file()
     assert not (_SKILL_DIR.parent / "sc-post-release").exists()
+
+
+# --- gaps the comparison with the top skills found (.dev/issues/1386/skill-comparison.md) --------
+
+
+def test_allowed_tools_lists_only_tools_the_skill_uses():
+    # G1: the todo tool was listed and nothing in the skill uses it.
+    (line,) = [ln for ln in _skill().splitlines() if ln.startswith("allowed-tools:")]
+    assert "TodoWrite" not in line
+    assert "TodoWrite" not in _skill()
+
+
+@pytest.mark.parametrize("number", [0, 1, 2, 3, 4, 5])
+def test_every_wave_has_entry_and_exit_criteria(number):
+    # G6: each wave says what must be true to enter it and to leave it.
+    wave = _wave(number)
+    assert "**Entry criteria:**" in wave and "**Exit criteria:**" in wave
+
+
+def test_wave_five_does_not_exit_until_finish_has_printed_done():
+    # G2: the exit criteria name the one write that makes the run complete.
+    (line,) = [
+        ln for ln in _wave(5).splitlines() if ln.startswith("**Exit criteria:**")
+    ]
+    assert "`finish` printed `DONE`" in line
+
+
+def test_result_header_carries_every_field_of_the_return_contract_table():
+    # G6: the header and the table are two views of the same eight fields (plus duration_sec).
+    text = _skill()
+    block = text[text.index("<!-- SC:POST-RELEASE:RESULT") :]
+    block = block[: block.index("-->")]
+    header_keys = {ln.split(":")[0] for ln in block.splitlines()[1:] if ":" in ln}
+    table = [
+        ln for ln in _section("Return contract").splitlines() if ln.startswith("| `")
+    ]
+    table_keys = {ln.split("`")[1] for ln in table}
+    assert table_keys and table_keys <= header_keys
+    assert header_keys - table_keys == {"duration_sec"}
+
+
+def test_file_table_names_every_wave_that_uses_the_playbook_and_the_golden_rule():
+    # G3: the playbook is used from Wave 2 on, and the golden rule is read again in Wave 5.
+    rows = {
+        ln.split("`")[1]: ln
+        for ln in _section("Files of this skill").splitlines()
+        if ln.startswith("| `")
+    }
+    assert "Waves 2, 3 and 4" in rows["refs/workstream-playbook.md"]
+    golden = rows["refs/golden-rule-evidence.md"]
+    assert "Wave 0" in golden and "Wave 5" in golden
+
+
+@pytest.mark.parametrize(
+    "scenario",
+    [
+        "`TAG_BAD_NAME`",
+        "`TAG_LOCAL_UNVERIFIED`",
+        "A `stub` is refused",
+    ],
+)
+def test_error_table_has_a_row_for_the_remaining_helper_words(scenario):
+    # G4: every stop or go-on word of the helper has its row.
+    rows = [ln for ln in _section("Error handling").splitlines() if ln.startswith("| ")]
+    (row,) = [ln for ln in rows if scenario in ln.split("|")[1]]
+    behavior, fallback = row.split("|")[2:4]
+    assert behavior.strip() and fallback.strip()
+
+
+def test_a_message_that_waits_for_the_person_ends_with_the_decision_needed_line():
+    # G5: the one-line marker that release, brainstorm, implement and troubleshoot also use.
+    guardrails = _section("Guardrails")
+    assert "`DECISION NEEDED:`" in guardrails
+    assert "ends with one line that starts exactly" in guardrails
+    for waiting in ("output-directory question", "confirmation above"):
+        assert waiting in guardrails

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
