2792446e11c777426e0263c0a2ab9536d7b91c66
Review one task for spec compliance.

Task brief: ## Task 8: Extend the runbook check and its damage tests for all five additions

Depends on: Task 6, Task 7

In `tests/skills/test_release_testing_step_files.py` extend `rehearsal_problems` (line 613) and the damage list of `test_the_rehearsal_check_names_each_damage` (line 697):

- Add the new required strings of Task 6 and Task 7 to the checks, one problem line per missing string, so each removed sentence fails.
- Leave `REPO_NAMED` (line 593) unchanged. Add an anchored `re.match` allowance for the `gh project item-add ... --url https://github.com/<scratch-owner>/<scratch-repo>/issues/` line beside the existing anchored match at lines 638 to 640 (that line names its repository in the `--url` value and takes `--owner`, not `--repo`), so any other `gh` line without a repository is still rejected. Add a damage case that removes the URL from that line and expects `does not name its repository`, and one that adds another `gh` line carrying only that URL and expects the same problem.
- Add tests that tie the new sentences to the code: `worktree_same_repo` is defined in `src/superclaude/pr_submit/fsm.py`; `W-ORCA-LIST-FAILED` is in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`; the catalogue ids of `templates/catalogue.md` are exactly the group rows `G01` to `G18` plus `C1`, `B1`, `U1`, `U2`, `U3`, `A1` to `A6`, `P1`, `R1`, and the runbook's proven list is `C1` and `R1` only, so a new or removed catalogue row fails the test until the runbook is updated.
- Add one damage case per addition (package step, Orca registration, Project step, rows the seed cannot prove, paginated probe) that removes or reverts the added text in a copy and expects its problem line, and a case that restores the unpaginated `--jq 'length'` probe and expects the pagination problem.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_step_files.py -v` passes, and each of the five new damage cases fails the check on the damaged copy and passes on the real runbook.
- The existing damage cases and the existing checks (writing rules, repository names, same-block variables) still pass without being loosened, except for the one anchored `gh project item-add` allowance.
- A reader who deletes any one of the five added runbook sentences gets a failing test that names it.
- `make lint`, `uv run pytest -q`, `make sync-dev` and `make verify-sync` each pass; if the full suite fails for a reason the change cannot cause, the same failures are shown on a clean `origin/integration` checkout.

AC ids (in source order):
T8.AC1: `uv run pytest tests/skills/test_release_testing_step_files.py -v` passes, and each of the five new damage cases fails the check on the damaged copy and passes on the real runbook.
T8.AC2: The existing damage cases and the existing checks (writing rules, repository names, same-block variables) still pass without being loosened, except for the one anchored `gh project item-add` allowance.
T8.AC3: A reader who deletes any one of the five added runbook sentences gets a failing test that names it.
T8.AC4: `make lint`, `uv run pytest -q`, `make sync-dev` and `make verify-sync` each pass; if the full suite fails for a reason the change cannot cause, the same failures are shown on a clean `origin/integration` checkout.
Global constraints: ## Constraints

- Allowed files: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, `docs/testing/release/rehearsal.md`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_step_files.py`. No size limit is placed on the diff. A change that needs another file stops and asks first.
- Keep every refusal token and message of the scripts exactly as it is, including `REFUSE gh_failed: jq failed while matching the rows to their issues`, and keep every JSON shape the scripts build.
- Do not truncate data, shrink the catalogue or raise the argument limit as a substitute for moving the data off the command line.
- New tests read only tracked repository files, use temporary fixtures and the fake `gh` of `tests/skills/release_testing_fakes.py`, and need no live GitHub or Orca call. Delete nothing with `rm`.
- The runbook edits are instructions for a person. Nothing in this plan runs a GitHub or Orca write.
- The runbook keeps its writing rules: no em dash or en dash, times in US Central, no upstream repository name, every `gh` command names its repository, every shell variable is set in the block that uses it.
Start sha: 2792446e11c777426e0263c0a2ab9536d7b91c66
Diff against the start snapshot: diff --git a/tests/skills/test_release_testing_step_files.py b/tests/skills/test_release_testing_step_files.py
index 1e849152a..eb69c6cad 100644
--- a/tests/skills/test_release_testing_step_files.py
+++ b/tests/skills/test_release_testing_step_files.py
@@ -593,6 +593,44 @@ INHERITED_VARIABLES = {"HOME", "PATH", "TZ"}
 REPO_NAMED = re.compile(
     r"--repo\s|repos/IronbellyOrg/|repos/<scratch-owner>/|orgs/<scratch-owner>/"
 )
+# The one gh command of the runbook that names its repository in a --url value and takes
+# --owner, not --repo (the settings pass puts the parent issue into the Project by hand).
+PROJECT_ADD = (
+    "gh project item-add <project-number> --owner <scratch-owner> "
+    "--url https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>"
+)
+PROJECT_ADD_LINE = re.compile(
+    r"gh project item-add <project-number> --owner <scratch-owner> "
+    r"--url https://github\.com/<scratch-owner>/<scratch-repo>/issues/<P>$"
+)
+# What the first rehearsal showed the runbook lacked: each addition, with the text that must stay.
+RUNBOOK_ADDITIONS = {
+    "the package step": (
+        "pipx install --force <real-checkout>",
+        "pipx list --short",
+        "worktree_same_repo",
+    ),
+    "the Orca registration": (
+        "orca repo add --path <scratch-clone> --kind git",
+        "W-ORCA-LIST-FAILED",
+    ),
+    "the Project step": (PROJECT_ADD, "issue is not in the Project"),
+    "the rows the seed cannot prove": (
+        "can prove only two rows of the catalogue",
+        "It cannot prove any other row",
+        "`G01` to `G18`",
+        "`G01C` to `G15C` and `G17C`",
+        "`B1`",
+        "`U1` to `U3`",
+        "`A1` to `A6`",
+        "`P1`",
+    ),
+    "the paginated probe": (
+        "gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues "
+        "--jq '.[].number' | wc -l",
+        "returns 30 items per page",
+    ),
+}
 
 
 def design_section_17() -> str:
@@ -625,6 +663,8 @@ def rehearsal_problems(text: str) -> list[str]:
         )
     if "creates things on GitHub" not in text:
         problems.append("does not say plainly that it creates things on GitHub")
+    for what, needed in RUNBOOK_ADDITIONS.items():
+        problems += [f"does not have {what}: {s}" for s in needed if s not in text]
     if re.search(r"[–—]", text):
         problems.append("holds an em dash or an en dash")
     if "US Central" not in text or "TZ=America/Chicago" not in text:
@@ -638,8 +678,20 @@ def rehearsal_problems(text: str) -> list[str]:
             positional = re.match(
                 r"gh repo (create|view) <scratch-owner>/<scratch-repo>", line
             )
-            if line.startswith("gh ") and not (REPO_NAMED.search(line) or positional):
+            project_add = PROJECT_ADD_LINE.match(line)
+            if line.startswith("gh ") and not (
+                REPO_NAMED.search(line) or positional or project_add
+            ):
                 problems.append(f"a gh command does not name its repository: {line}")
+            if "/sub_issues" in line and line.startswith("gh "):
+                if (
+                    "--paginate" not in line
+                    or "wc -l" not in line
+                    or "'length'" in line
+                ):
+                    problems.append(
+                        f"the sub_issues probe does not count every page (needs --paginate and wc -l): {line}"
+                    )
         assigned = set(SHELL_ASSIGNMENT.findall(block)) | INHERITED_VARIABLES
         for var in sorted(set(SHELL_VARIABLE.findall(block)) - assigned):
             problems.append(
@@ -692,6 +744,58 @@ def test_rehearsal_runbook_exists_and_names_what_it_must(rehearsal):
             lambda t: t.replace("proven only against fakes", "proven"),
             "proven only against fakes",
         ),
+        # one case per addition of the first rehearsal's findings
+        (
+            lambda t: t.replace("pipx install --force <real-checkout>", "update it"),
+            "does not have the package step",
+        ),
+        (
+            lambda t: t.replace(
+                "orca repo add --path <scratch-clone> --kind git", "register it"
+            ),
+            "does not have the Orca registration",
+        ),
+        (
+            lambda t: t.replace("issue is not in the Project", "a Status error"),
+            "does not have the Project step",
+        ),
+        (
+            lambda t: t.replace(
+                "It cannot prove any other row", "It proves the other rows"
+            ),
+            "does not have the rows the seed cannot prove",
+        ),
+        (
+            lambda t: t.replace(
+                "gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues "
+                "--jq '.[].number' | wc -l",
+                "gh api repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues --jq 'length'",
+            ),
+            "does not have the paginated probe",
+        ),
+        (
+            lambda t: t.replace(
+                "gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues "
+                "--jq '.[].number' | wc -l",
+                "gh api repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues --jq 'length'",
+            ),
+            "does not count every page",
+        ),
+        # the one anchored allowance: any other gh line carrying only that URL is still refused
+        (
+            lambda t: t.replace(
+                " --url https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>",
+                "",
+            ),
+            "does not name its repository",
+        ),
+        (
+            lambda t: (
+                t
+                + "\n```bash\ngh issue view https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>\n```\n"
+            ),
+            "does not name its repository",
+        ),
     ],
 )
 def test_the_rehearsal_check_names_each_damage(rehearsal, damage, expect):
@@ -808,3 +912,119 @@ def test_the_rehearsal_tells_a_person_to_attach_the_record_to_issue_1267(rehears
     assert (
         "gh issue comment 1267 --repo IronbellyOrg/IronClaude --body-file" in rehearsal
     )
+
+
+# -- the runbook additions of the first rehearsal's findings are tied to the code --------------
+
+CATALOGUE_FILE = SK_DIR / "templates" / "catalogue.md"
+EXPECTED_CATALOGUE_IDS = [
+    *[f"G{n:02d}" for n in range(1, 19)],
+    "C1",
+    "B1",
+    "U1",
+    "U2",
+    "U3",
+    *[f"A{n}" for n in range(1, 7)],
+    "P1",
+    "R1",
+]
+
+
+def catalogue_ids() -> list[str]:
+    return re.findall(
+        r"^\| ([A-Z][0-9A-Za-z]*) \|",
+        CATALOGUE_FILE.read_text(encoding="utf-8"),
+        re.M,
+    )
+
+
+def tier_c_group_rows() -> list[str]:
+    """The ``GnnC`` rows the catalogue expands to: a group whose step file holds at least one
+    ``####`` entry under ``### Tier C``."""
+    rows = []
+    for gid in catalogue_ids():
+        if not re.fullmatch(r"G\d\d", gid):
+            continue
+        (step_file,) = STEP_DIR.glob(f"{gid}-*.md")
+        in_c = False
+        for line in step_file.read_text(encoding="utf-8").splitlines():
+            if line.startswith("### "):
+                in_c = line.startswith("### Tier C")
+            elif line.startswith("## "):
+                in_c = False
+            elif in_c and line.startswith("#### "):
+                rows.append(f"{gid}C")
+                break
+    return rows
+
+
+def seed_paragraph(text: str) -> tuple[str, str]:
+    """(the sentence naming the rows the seed proves, the sentence naming those it cannot)."""
+    match = re.search(
+        r"can prove only two rows of the catalogue \((.*?)\): (.*?)\. It cannot prove any "
+        r"other row: (.*?)\. The seed holds",
+        text,
+        re.S,
+    )
+    assert match, "the seed paragraph does not have the shape the test reads"
+    return match.group(2), match.group(3)
+
+
+def expand_ids(sentence: str) -> set[str]:
+    """The row ids a sentence names, each `X` to `Y` range expanded."""
+    ids = set(re.findall(r"`([A-Z]\d+C?)`", sentence))
+    for first, last in re.findall(r"`([A-Z]\d+C?)` to `([A-Z]\d+C?)`", sentence):
+        letter, low = first[0], int(re.sub(r"\D", "", first))
+        high, tier = int(re.sub(r"\D", "", last)), first.endswith("C")
+        ids |= {
+            f"{letter}{n:02d}{'C' if tier else ''}" if letter == "G" else f"{letter}{n}"
+            for n in range(low, high + 1)
+        }
+    return ids
+
+
+def test_the_fsm_and_the_orca_script_hold_the_names_the_runbook_gives(rehearsal):
+    fsm = (REPO_ROOT / "src" / "superclaude" / "pr_submit" / "fsm.py").read_text(
+        encoding="utf-8"
+    )
+    assert re.search(r"^def worktree_same_repo\(", fsm, re.M)
+    orca = (
+        REPO_ROOT
+        / "src"
+        / "superclaude"
+        / "skills"
+        / "sc-issue-protocol"
+        / "scripts"
+        / "orca_worktree.py"
+    ).read_text(encoding="utf-8")
+    assert '"W-ORCA-LIST-FAILED"' in orca
+    assert "worktree_same_repo" in rehearsal and "W-ORCA-LIST-FAILED" in rehearsal
+    assert "src/superclaude/pr_submit/fsm.py" in rehearsal
+    assert (
+        "src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py" in rehearsal
+    )
+
+
+def test_the_catalogue_rows_are_the_ones_the_seed_paragraph_accounts_for(rehearsal):
+    # A new or removed catalogue row fails here until the runbook is updated.
+    assert catalogue_ids() == EXPECTED_CATALOGUE_IDS
+    proven, unproven = seed_paragraph(rehearsal)
+    assert expand_ids(proven) == {"C1", "R1"}
+    named = expand_ids(unproven)
+    assert {i for i in named if not i.endswith("C") or i == "C1"} == set(
+        EXPECTED_CATALOGUE_IDS
+    ) - {"C1", "R1"}
+    assert {i for i in named if re.fullmatch(r"G\d\dC", i)} == set(tier_c_group_rows())
+
+
+def test_the_sub_issue_probe_counts_every_page(rehearsal):
+    probes = [
+        line
+        for block in fenced_blocks(rehearsal)
+        for line in block.splitlines()
+        if "/sub_issues" in line
+    ]
+    assert probes == [
+        "gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues "
+        "--jq '.[].number' | wc -l"
+    ]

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
