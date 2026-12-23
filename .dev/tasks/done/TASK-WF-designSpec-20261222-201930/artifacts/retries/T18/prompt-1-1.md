b22b83b4fedad634564d8942f13517d3ce4c5ca8
Review one task for spec compliance.

Task brief: ## Task 18: Extend `tests/skills/test_skill_creator_script.py`, part 3: publication, pull request and end-to-end tests

Depends on: Task 17

Serves: REQ-19, REQ-20, REQ-37, REQ-38, REQ-40, REQ-42, REQ-43 (design step 6, third part).

Add the third block of group G14 of section 6: the publication tests (`test_unrelated_package_stays_staged_and_out_of_the_commit`, `test_own_package_is_in_the_commit`, `test_index_after_the_commit_keeps_unrelated_staged_work`, `test_rerun_after_the_commit_adopts_it_and_never_commits_twice`, `test_gate_refusal_stops_before_the_push`, `test_push_failed_once_then_retried_safely`, `test_push_landed_but_not_recorded_is_not_pushed_again`, `test_push_retry_refuses_when_the_branch_moved_or_the_commit_is_gone[<case>]`), the pull request tests (`test_no_pull_request_creates_once_and_a_rerun_resumes`, `test_pull_request_created_but_not_recorded_then_rerun_attaches`, `test_two_matching_pull_requests_stop`, `test_gh_read_error_stops`, `test_mismatched_or_closed_pull_request_stops[<case>]`, `test_attach_is_refused_when_a_log_of_the_pull_request_exists`), the wave 7 tests (`test_wave7_result_per_pr_submit_status[<status>]`, `test_log_without_terminal_event_is_not_complete_and_resumes`, `test_the_last_terminal_event_decides`, `test_terminal_failure_rerun_stops_without_a_new_review`, the person-run review tests including `test_person_run_review_with_a_clean_log_completes_wave7[run-folder|default-folder]`, `test_clean_log_that_does_not_match_is_not_accepted[...]`, `test_two_later_person_run_logs_stop`, `test_later_non_clean_person_run_stops_with_its_own_reason`, `test_unreadable_person_run_log_stops`, `test_human_decision_halt_keeps_its_reason`, `test_round_limit_halt_keeps_its_reason_and_the_limit`), `test_interruptions_after_the_commit_and_after_the_push_submit_once[after-commit|after-push]`, `test_both_starting_points_end_to_end[idea|repeated]` (the whole mechanical chain with an interruption and a rerun of the same line at every wave boundary, from an idea line and from a `--capture --from notes.md` line) and `test_run_folder_survives_and_lists_what_was_left_out`. The four git lines are read from the fenced block of `refs/submit.md` and run with the case values against the local bare `origin`; the pull request base comes from the copied roles file. Because both test files exist from this task on, also add to `tests/skills/test_skill_creator_protocol.py` the tenth G1 case, `test_self_check[check_tests]`, which runs `check_tests` with the two real test paths.

Acceptance criteria:
- `uv run pytest tests/skills/test_skill_creator_protocol.py -q` passes with all ten G1 cases, including `test_self_check[check_tests]`.
- Every named test exists and passes offline, and each asserts the outcome its row of section 6 states; the fake `gh` log of the end-to-end test holds only read calls from the script plus exactly one stand-in `pr create`, one commit exists on the feature branch, only the feature branch is written on `origin`, and every pr-submit call form carries `--monitor 3` or `--resume`.
- A stand-in log ending in a halt, a failure, a timeout, the round cap or no reviewer answer, or ending with no terminal event, never ends the run as complete, and after a recorded failure no pr-submit call, no `--pr` call and no new `pr-submit-<k>` folder appears on any rerun.
- `test_index_after_the_commit_keeps_unrelated_staged_work` shows that the person's staged file and an unrelated staged package are staged with the same blobs after the `--only` commit and are not in the commit, and `test_push_failed_once_then_retried_safely` shows one commit, the recorded tip on the feature branch, and the other branches of `origin` unchanged.
- The whole test file passes with `uv run pytest tests/skills/test_skill_creator_script.py -q` and `scripts/ruff.sh check` and `scripts/ruff.sh format --check` on it exit 0.

AC ids: T18.AC1, T18.AC2, T18.AC3, T18.AC4, T18.AC5
Global constraints: ## Constraints

- `./source.md` is the design spec and is the only source. A "section" or "Appendix" named in a task is a part of `./source.md`. Where the design gives exact text (strings, tables, template files, test names), the file holds that text, except for the base adaptations listed below. The background files `.dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md` (sections R3 and R4) and `.dev/brainstorms/20261221-issue-1572-skill-creator/design-input.md` may be read for the refs of Phase 4; the spec wins where they differ. Neither file is edited or committed.
- Scope is the fifteen new files of section 1 and the nine existing files of section 9. No edit of the developer guide, of `src/superclaude/templates/documents/skill_template.md`, of `src/superclaude/core/CLAUDE.md`, of `UNATTENDED_EXPECT`, or of any worker permission. No plugin copy of the new skill. No `## Unattended mode` section. No flag `--resume`, `--depth`, `--unattended`, `--name`, `--output`, `--brainstorm` or `--implement`.
- Worker eligibility (REQ-41, owner ruling 14): workers may invoke the command. There is no new worker flag, mode, permission or creator-specific ban. Before each action the session applies the existing worker contract (`src/superclaude/core/WORKER-CONTRACT.md`) including the effect of a nested call; before an action the worker may not perform, the saved run files go to the authorized coordinator, which continues the same run without a new intake; if that is impossible the run stops at that step with `E-SKC-STEP-FAILED`. Invocation, nesting and a passing review grant no rights.
- Safe start and continuation (REQ-39, REQ-42, REQ-44, owner ruling 15): a new run needs a dedicated, clean checkout on a feature branch with no unrelated commits; the creator makes no worktree; exclusive use through completion or resume is a condition of invocation, not a detected lock; a resume uses the saved baseline and records, never a fresh clean-start test; uncertain ownership stops before anything is published; no text may claim that isolation detects concurrent edits.
- Starters are not ceilings (REQ-45, owner rulings 16 and 17): the six templates are substantive starting points. Only mandatory repository checks and owner instructions bind a generated skill. Every accepted addition that no starter covers carries one stable requirement reference, its originating need, rationale, component or output, expected behaviour and functional test through the handoffs, Workflow tasks and acceptance criteria, Workflow's Reflect comparison, Implement's evidence and the final functional verification. A reasoned "Added: none" is valid; no addition is invented; no new routine pause.
- Base adaptation 1, branch roles: branch names are not typed in installed text. `tests/identity/test_no_typed_names.py` fails on a branch name in backticks, after `origin/` or `refs/heads/`, or after `--base`, anywhere under `src/superclaude/{commands,skills,agents,core,hooks,templates}`. The development, staging and release branches are read from `.github/branch-roles.conf` (`git config -f .github/branch-roles.conf --get roles.<role>`; model: function `read_role` in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`). Wherever `./source.md` types a branch name in text that lands under those roots (the spec lines that name the three protected names, `origin/<name>` and `--base <name>`), write a role phrase or a placeholder instead: "a branch named by a role of the roles file or by the shared protected-branch list" for the protected-branch refusal (F1: that list is the `protected` object of the `preflight` verb of the git protocol helper `vcs.py`, which reads `PROTECTED_BRANCHES` of `vcs_rules.py`; `scripts/creator.sh` runs it with `uv run --no-project`, installed copy `~/.claude/skills/sc-git-protocol/scripts/vcs.py` first, project copy `.claude/skills/sc-git-protocol/scripts/vcs.py` second, as Task 7 does for `remediate.py`, and names no `src/superclaude/` path; the roles file gains no key, because `tests/identity/test_roles_file.py` requires exactly development, staging and release; a list that cannot be read is a stop `E-SKC-NOT-IRONCLAUDE`; refusing the staging branch and refusing the `origin-head-target` branch of that result are deliberate), `origin/<development-branch>` for the base, and `--base <development-branch>` in the pr-submit call, where the value is read from `roles.development`. `scripts/creator.sh` reads the roles itself, so `pr-lookup` and `gate` take no base argument. A roles file that is missing or lacks one of the three roles is a stop `E-SKC-NOT-IRONCLAUDE`. The spec positions that type a protected-branch or base name in text that lands under the installed roots are `./source.md` lines 157, 197, 217, 218, 227, 281, 293, 485, 491, 536, 567, 580, 757 and 1098; each is rewritten as above (the spec's own test text at lines 828, 835, 858 and 861 describes fixtures in a temporary repository and may keep literal names there, but the fixture repository still reads the roles from its copy of the roles file). Where a test of group G5 or G13 pins a spec string that this adaptation changes (the protected-branch phrase, the base value in the pr-submit call, the roles-file clause of the first error row), the test pins the adapted text, never the spec's literal branch names. Test files under `tests/` may name branches of their own temporary repository, and the rehearsal repository carries a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1), so a refusal of a listed branch still comes from that list.
- Base adaptation 2, current tooling: the design predates 165 commits. Linting and formatting go through `scripts/ruff.sh` (`scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`), not `uv run ruff`. `make lint` runs `lint-architecture` then `scripts/ruff.sh check .`. `make ci-check` (the CI test selection of issue 1420) joins the gate list. Anchors the design gives as line numbers (the routing table, section 3.13 of the guide, the user guide, the catalogue, the G02 step file, `_POST_REFRESH_ADDITIONS`, the write-verb classification, the Makefile) have moved: locate each by its content. The grounded drift table is in `./artifacts/codegraph-grounding.md`.
- Shipped text carries no pointers into other files by line: the design cites many `file:line` positions (for example of the pr-submit skill, the worker contract and the test files) as evidence for the design only. Do not copy a line number, a change code or a requirement id into `SKILL.md`, a ref, the command, a template or the script; name the file and the rule in words (the text rules table of section 7, row "No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file", and the repository's own cross-file pointer test).
- Mirror order: run `make sync-dev` before any check that compares the `src/superclaude` folders with their mirror copies (`make verify-sync`, the parity tests), because those copies are generated and not committed.
- Local only: no test, rehearsal or task makes a live branch, a push to GitHub, a pull request or an account change. Rehearsals use a local bare `origin`, a fake `gh` that records attempted writes, a fake `uv` and stand-in proof files. The first real creation run is not part of this plan.
- Repository rules for new text: only the five classified write-verb lines of section 9 (R10) may match `WRITE_VERB_RE` (the git and gh write verbs, for example `git add`, `git commit`, `git push`, `gh pr`, as defined in `tests/skills/test_worker_contract.py`), so where an exact design sentence in `SKILL.md`, a ref other than the four git lines of `refs/submit.md`, the command or a template names such a command (for example the commit command in a Will Do item), reword it to name the action (stage, commit, push, look up the pull request) without the command text; every `gh` line names its repository; the one pause line `DECISION NEEDED:` is on exactly one line of `refs/capture.md`, and the command, `SKILL.md`, `refs/handoff.md`, `refs/submit.md` and the script hold none (the only other holders are the sentence of `templates/scaffold/ref.md` and the comment of `templates/run/intake.md`, carried byte for byte from Appendix A.3 and A.5); no double-brace placeholder outside `templates/`; no `src/superclaude/` path that tells an agent to read another primitive; every installed skill path under the home `.claude` folder has its project-folder twin named on the same line (the dual-surface rule that `_home_only_skill_lines` checks). The mirror copies that `make sync-dev` writes are not part of the change.
Start sha: b22b83b4fedad634564d8942f13517d3ce4c5ca8
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
index fd8dacb37..1c2250c34 100755
--- a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+++ b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
@@ -2498,7 +2498,7 @@ w7_ident() {
                 W7_PERSON=${passed[0]}
                 ;;
             "") w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "person_run_unfinished ${passed[0]}" ;;
-            *) w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "person_run $JS_TERM reason=${JS_TERM_REASON:-none}" ;;
+            *) w7_refuse E-SKC-STEP-FAILED "$JS_TERM" "${JS_TERM_REASON:-none}" "person_run ${passed[0]}" ;;
         esac
     fi
 }
diff --git a/tests/skills/test_skill_creator_protocol.py b/tests/skills/test_skill_creator_protocol.py
index 0917abdf4..60ff7187b 100644
--- a/tests/skills/test_skill_creator_protocol.py
+++ b/tests/skills/test_skill_creator_protocol.py
@@ -80,6 +80,11 @@ WRITTEN_IN_FULL = {
     ),
 }
 SCAFFOLD_FILES = ("command.md", "skill-body.md", "ref.md", "test_skill.py")
+# The creator's own two test files (this one and the rehearsals of its script).
+CREATOR_TESTS = (
+    Path("tests/skills/test_skill_creator_protocol.py"),
+    Path("tests/skills/test_skill_creator_script.py"),
+)
 
 # Representative generic content of each stored starter: the parts the creator writes
 # in full, so a hollowed-out starter fails. Not a wording or layout for generated skills.
@@ -207,7 +212,8 @@ def copy_creator(base: Path) -> Tree:
 
 
 def creator_checks(tree: Tree) -> dict[str, Callable[[], None]]:
-    """The nine checks with the creator's arguments (``check_tests`` is added later)."""
+    """The nine checks that read the creator's folder and command (``check_tests`` takes the
+    repository root and the two test paths, so ``test_self_check`` calls it directly)."""
     skill, command = tree.skill, tree.command
     return {
         "check_frontmatter": lambda: check_frontmatter(skill, CREATOR_NAME),
@@ -254,10 +260,12 @@ def sample(tmp_path: Path) -> Tree:
 # -- G1: the creator passes the shared checks ------------------------------------------
 
 
-@pytest.mark.parametrize(
-    "check", [name for name in skill_checks.__all__ if name != "check_tests"]
-)
+@pytest.mark.parametrize("check", skill_checks.__all__)
 def test_self_check(check: str) -> None:
+    if check == "check_tests":
+        # the creator's two test files, as the checkout holds them
+        check_tests(REPO_ROOT, CREATOR_DIR, test_paths=CREATOR_TESTS)
+        return
     creator_checks(Tree(REPO_ROOT, CREATOR_DIR, CREATOR_COMMAND))[check]()
 
 
diff --git a/tests/skills/test_skill_creator_script.py b/tests/skills/test_skill_creator_script.py
index 159e47f68..1d66a1c4d 100644
--- a/tests/skills/test_skill_creator_script.py
+++ b/tests/skills/test_skill_creator_script.py
@@ -415,6 +415,9 @@ class Rehearsal:
         self.verbs: list[str] = []
         self.results: list[tuple[str, Result]] = []
         self.standin_gh: list[list[str]] = []
+        self.submit_calls: list[
+            str
+        ] = []  # every pr-submit call form the stand-in received
         self.run = ""
         self.pkg = PKG_ID
         self.name = NAME
@@ -843,15 +846,23 @@ class Rehearsal:
         number: int = PR_NUMBER,
         run_id: str = "run-a",
         start: str = "2026-12-22T10:00:00Z",
+        repo: str = REPO_SLUG,
+        head: str = FEATURE,
+        sha: str | None = None,
+        stamped: bool = True,
+        then: tuple[tuple[str, str | None], ...] = (),
     ) -> Path:
-        """A pr-submit run log fixture: events, and the terminal event unless ``None``."""
-        commit = self.git("rev-parse", "HEAD")
+        """A pr-submit run log fixture: events, and the terminal event unless ``None``.
+        ``repo``, ``head`` and ``sha`` (the revision of the push event) let a person-run
+        fixture differ in one way; ``stamped=False`` writes null timestamps; ``then`` are
+        events (type, reason) that follow the terminal event."""
+        commit = sha or self.git("rev-parse", "HEAD")
         pr = {
-            "repo": REPO_SLUG,
+            "repo": repo,
             "number": number,
-            "url": f"https://github.com/{REPO_SLUG}/pull/{number}",
+            "url": f"https://github.com/{repo}/pull/{number}",
             "base": self.dev,
-            "head": FEATURE,
+            "head": head,
         }
         events = [
             ("run_started", start, {}, {}),
@@ -860,6 +871,15 @@ class Rehearsal:
         if terminal:
             extra = {"reason": reason} if reason else {}
             events.append((terminal, "2026-12-22T10:05:00Z", {}, extra))
+        for k, (etype, why) in enumerate(then):
+            events.append(
+                (
+                    etype,
+                    f"2026-12-22T10:0{6 + k}:00Z",
+                    {},
+                    {"reason": why} if why else {},
+                )
+            )
         lines = []
         for i, (etype, ts, payload, top) in enumerate(events, 1):
             lines.append(
@@ -867,7 +887,7 @@ class Rehearsal:
                     {
                         "event_id": f"e{i}",
                         "event_type": etype,
-                        "timestamp": ts,
+                        "timestamp": ts if stamped else None,
                         "run_id": run_id,
                         "pr": pr,
                         "payload": payload,
@@ -879,11 +899,73 @@ class Rehearsal:
         put(log, "\n".join(lines) + "\n")
         return log
 
+    def submit_form(self, kind: str, **values: object) -> str:
+        """One of the three pr-submit call forms of the text block of ``refs/submit.md``
+        (``create``, ``attach``, ``resume``), with the values written out; recorded."""
+        text = self.read(
+            "src/superclaude/skills/sc-skill-creator-protocol/refs/submit.md"
+        )
+        block = text.split("```text", 1)[1].split("```", 1)[0]
+        forms = [
+            ln.strip()
+            for ln in block.splitlines()
+            if ln.strip().startswith("Skill sc:pr-submit")
+        ]
+        assert len(forms) == 3, forms
+        form = forms["create attach resume".split().index(kind)]
+        for key, value in {
+            "<development-branch>": self.dev,
+            "<branch>": FEATURE,
+            "<title>": "t",
+            "<body>": "b",
+            "<F>": values.get("folder", ""),
+            "<N>": values.get("number", ""),
+            "<log>": values.get("log", ""),
+        }.items():
+            form = form.replace(key, str(value))
+        form = form.replace('"t"', "t").replace('"b"', "b")
+        self.submit_calls.append(form)
+        return form
+
+    def pr_attach(
+        self, folder: str, terminal: str | None = "terminal_clean", **kw: object
+    ) -> Path:
+        """The pr-submit stand-in on the attach form: the pull request exists, so there is
+        no ``gh pr create``; it writes the log of its run."""
+        self.called("pr-submit")
+        self.submit_form("attach", folder=folder, number=PR_NUMBER)
+        return self.pr_log(folder, terminal, **kw)  # type: ignore[arg-type]
+
+    def pr_resume(
+        self,
+        log: str,
+        terminal: str | None = "terminal_clean",
+        reason: str | None = None,
+    ) -> None:
+        """The pr-submit stand-in on the resume form: it appends the run's terminal event."""
+        self.called("pr-submit")
+        self.submit_form("resume", log=log)
+        path = self.path(log)
+        rows = [json.loads(ln) for ln in path.read_text("utf-8").splitlines() if ln]
+        if terminal:
+            event = {
+                **rows[-1],
+                "event_id": f"e{len(rows) + 1}",
+                "event_type": terminal,
+                "timestamp": "2026-12-22T10:05:00Z",
+                "payload": {},
+            }
+            if reason:
+                event["reason"] = reason
+            rows.append(event)
+        path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
+
     def pr_submit(
         self, folder: str, terminal: str | None = "terminal_clean", **kw: object
     ) -> Path:
         """The pr-submit stand-in on a create form: one fake ``gh pr create``, then the log."""
         self.called("pr-submit")
+        self.submit_form("create", folder=folder)
         call = [
             "pr", "create", "--repo", REPO_SLUG, "--base", self.dev, "--head", FEATURE,
             "--title", "t", "--body", "b",
@@ -1083,6 +1165,10 @@ class Rehearsal:
         words = res.line.split()
         if words[1] == "create":
             self.pr_submit(words[2], **kw)  # type: ignore[arg-type]
+        elif words[1] == "attach":
+            self.pr_attach(words[3], **kw)  # type: ignore[arg-type]
+        elif words[1] == "resume":
+            self.pr_resume(words[2], **kw)  # type: ignore[arg-type]
         elif words[1] == "done":
             return None
         res = self.say("wave-check", "--wave", "7")
@@ -3452,3 +3538,838 @@ def test_justified_variation_and_none(make, tmp_path):
     )
     with pytest.raises(AssertionError, match=r"allowed-tools is missing"):
         sample_checks(broken)["check_frontmatter"]()
+
+
+# ---------------------------------------------------------------------------
+# Publication, pull request and end-to-end (group G14, part 3)
+# ---------------------------------------------------------------------------
+
+THIRD_PACKAGE = ".dev/tasks/to-do/TASK-WF-third-20261102-000000/notes.md"
+SECOND_PACKAGE = ".dev/tasks/to-do/TASK-WF-second-20261103-000000/notes.md"
+SUBMIT_REF = CREATOR_DIR / "refs" / "submit.md"
+
+
+def key_of(rep: Rehearsal) -> str:
+    return rep.run.rsplit("/", 1)[1]
+
+
+def pushes(rep: Rehearsal) -> list[list[str]]:
+    return [c for c in rep.git_calls() if c[:1] == ["push"]]
+
+
+def commit_calls(rep: Rehearsal) -> list[list[str]]:
+    return [c for c in rep.git_calls() if c[:1] == ["commit"]]
+
+
+def lines_of(rep: Rehearsal, label: str) -> list[str]:
+    """Every line the verb ``label`` printed so far, oldest first."""
+    return [r.line for lab, r in rep.results if lab == label]
+
+
+def stage_step(rep: Rehearsal) -> bool:
+    """``stage-plan`` and ``stage-guard --at commit``; true when the plan says ``adopt``."""
+    res = rep.say("stage-plan", "--plan-id", rep.pkg, "--key", key_of(rep))
+    assert res.code == 0, res.stdout
+    adopt = res.line.startswith("stage-plan: adopt")
+    res = rep.say("stage-guard", "--at", "commit")
+    assert res.code == 0, res.stdout
+    return adopt
+
+
+def git_lines_one_to_three(rep: Rehearsal, adopt: bool = False) -> None:
+    if not adopt:
+        for argv in rep.git_lines()[:3]:
+            rep.wgit(*argv)
+
+
+def commit_step(rep: Rehearsal) -> None:
+    """Wave 6 up to ``record-commit``, as the session plays it."""
+    adopt = stage_step(rep)
+    git_lines_one_to_three(rep, adopt)
+    res = rep.say(
+        "record-commit", "--key", key_of(rep), *(["--adopt"] if adopt else [])
+    )
+    assert res.code == 0, res.stdout
+
+
+def gate_step(rep: Rehearsal) -> None:
+    res = rep.say("gate")
+    assert res.code == 0, res.stdout
+
+
+def push_check_needed(rep: Rehearsal) -> None:
+    res = rep.say("push-check")
+    assert res.line == f"push-check: needed {FEATURE}", res.stdout
+
+
+# -- the commit ----------------------------------------------------------------------
+
+
+def test_unrelated_package_stays_staged_and_out_of_the_commit(make):
+    rep = make(wave=5)
+    # a third package, already staged in full before the build
+    rep.put(THIRD_PACKAGE, "the third package\n")
+    rep.git("add", "--", THIRD_PACKAGE)
+    assert rep.do_wave(5) is None
+    # a second package that is still untracked when wave 6 starts
+    rep.put(SECOND_PACKAGE, "the second package\n")
+    assert rep.status().count(f"?? {SECOND_PACKAGE}") == 1
+    assert rep.do_wave(6) is None
+    staged = rep.git("diff", "--cached", "--name-only").splitlines()
+    assert SECOND_PACKAGE in staged and THIRD_PACKAGE in staged
+    assert SECOND_PACKAGE not in committed(rep)
+    assert THIRD_PACKAGE not in committed(rep)
+    record = rep.read(f"{rep.run}/commit.md")
+    for path in (SECOND_PACKAGE, THIRD_PACKAGE):
+        assert f"- {path} (other package: staged, not committed)" in record
+
+
+def test_own_package_is_in_the_commit(make):
+    for archive in ("done", "failed"):
+        rep = make(wave=5)
+        assert rep.do_wave(5, archive=archive) is None
+        if archive == "failed":  # the package stays in to-do/ and the proof warns
+            assert lines_of(rep, "wave-check")[-1].startswith(
+                "wave-check: warn 5 W-SKC-ARCHIVE-BLOCKED"
+            )
+        where = "done" if archive == "done" else "to-do"
+        assert rep.pkg_dir() == f".dev/tasks/{where}/{PKG_ID}"
+        assert rep.do_wave(6) is None  # the commit line does not fail
+        mine = package_files(rep)
+        assert mine and set(mine) <= set(committed(rep)), archive
+        (call,) = commit_calls(rep)
+        if archive == "done":
+            # the entries the archive move left as added-then-deleted are never listed
+            assert not [p for p in committed(rep) if f"/to-do/{PKG_ID}/" in p]
+            assert not [a for a in call if f"/to-do/{PKG_ID}/" in a]
+        assert set(mine) <= set(call)
+
+
+def test_index_after_the_commit_keeps_unrelated_staged_work(make):
+    rep = make(wave=5)
+    rep.put("notes.txt", "the person's staged note\n")
+    rep.git("add", "--", "notes.txt")
+    rep.put(SECOND_PACKAGE, "an unrelated package\n")
+    assert (
+        rep.do_wave(5) is None
+    )  # the stand-in build stages .dev/tasks, as implement does
+    adopt = stage_step(rep)
+    assert not adopt
+    first, second, commit_line, _ = rep.git_lines()
+    rep.wgit(*first)
+    rep.wgit(*second)
+    unrelated = ["notes.txt", SECOND_PACKAGE]
+    before = rep.git("ls-files", "-s", "--", *unrelated)
+    staged_before = set(rep.git("diff", "--cached", "--name-only").splitlines())
+    assert set(unrelated) <= staged_before and set(rep.stage_list()) <= staged_before
+    rep.wgit(*commit_line)
+    # the same staged blobs after the --only commit, and no path of the commit is staged
+    assert rep.git("ls-files", "-s", "--", *unrelated) == before
+    staged_after = set(rep.git("diff", "--cached", "--name-only").splitlines())
+    assert set(unrelated) <= staged_after
+    assert not staged_after & set(rep.stage_list())
+    # HEAD's tree holds the stage list and nothing else new
+    assert committed(rep) == sorted(rep.stage_list())
+    assert not set(unrelated) & set(committed(rep))
+
+
+def test_rerun_after_the_commit_adopts_it_and_never_commits_twice(make):
+    rep = make(wave=6)
+    stage_step(rep)
+    git_lines_one_to_three(rep)  # the session is cut off before record-commit
+    head = rep.git("rev-parse", "HEAD")
+    assert not rep.path(f"{rep.run}/commit.md").exists()
+    nxt, stop = rep.rerun()
+    assert isinstance(nxt, Next) and nxt.wave == 6 and stop is None, stop
+    assert lines_of(rep, "stage-plan")[-1] == f"stage-plan: adopt {head}"
+    assert f"commit: {head}" in rep.read(f"{rep.run}/commit.md")
+    assert len(commit_calls(rep)) == 1
+    assert rep.git("rev-list", "--count", f"origin/{rep.dev}..HEAD") == "1"
+
+
+def test_gate_refusal_stops_before_the_push(make):
+    rep = make(wave=6)
+    rep.set_uv(gate=GATE_REFUSED)
+    res = rep.do_wave(6)
+    assert isinstance(res, Result) and res.code == 1
+    assert res.line == "gate: refused E-SKC-PLAN-GATE"
+    assert "plan gate: refused" in rep.read(f"{rep.run}/commit.md")
+    assert "E-PLAN-GATE" in rep.read(
+        f"{rep.run}/gate.json"
+    )  # the refused package's code
+    refusal(rep.say("push-check"), "push-check", "E-SKC-PLAN-GATE plan_gate_refused")
+    assert pushes(rep) == [] and FEATURE not in origin_heads(rep)
+    # the proof of wave 6 names the missing gate, never the push
+    res = rep.say("wave-check", "--wave", "6")
+    assert res.line.startswith("wave-check: refused 6 E-SKC-PLAN-GATE")
+
+
+# -- the push ------------------------------------------------------------------------
+
+
+def test_push_failed_once_then_retried_safely(make):
+    rep = make(wave=6)
+    heads = origin_heads(rep)
+    commit_step(rep)
+    gate_step(rep)
+    push_check_needed(rep)
+    failed = rep.wgit(
+        *rep.git_lines()[3], check=False, env={"FAKE_GIT_FAIL_SUBCOMMAND": "push"}
+    )
+    assert failed.code != 0
+    assert "pushed: no" in rep.read(f"{rep.run}/commit.md")
+    assert FEATURE not in origin_heads(rep) and origin_heads(rep) == heads
+    refusal(rep.say("record-push"), "record-push", "E-SKC-PUSH not_on_origin")
+    # the rerun pushes the recorded commit
+    nxt, stop = rep.rerun()
+    assert isinstance(nxt, Next) and nxt.wave == 6 and stop is None, stop
+    assert lines_of(rep, "push-check")[-1] == f"push-check: needed {FEATURE}"
+    assert lines_of(rep, "record-push")[-1] == "record-push: ok"
+    commit = rep.git("rev-parse", "HEAD")
+    assert f"commit: {commit}" in rep.read(f"{rep.run}/commit.md")
+    heads_after = origin_heads(rep)
+    assert heads_after[FEATURE] == commit
+    assert {k: v for k, v in heads_after.items() if k != FEATURE} == heads
+    assert len(commit_calls(rep)) == 1
+    assert rep.git("rev-list", "--count", f"origin/{rep.dev}..HEAD") == "1"
+    # two push lines were made, the same one twice: the first failed and the second landed
+    assert len(pushes(rep)) == 2 and pushes(rep)[0] == pushes(rep)[1]
+
+
+def test_push_landed_but_not_recorded_is_not_pushed_again(make):
+    rep = make(wave=6)
+    commit_step(rep)
+    gate_step(rep)
+    push_check_needed(rep)
+    rep.wgit(
+        *rep.git_lines()[3]
+    )  # the push succeeded, the session stopped before record-push
+    assert "pushed: no" in rep.read(f"{rep.run}/commit.md")
+    nxt, stop = rep.rerun()
+    assert isinstance(nxt, Next) and nxt.wave == 6 and stop is None, stop
+    assert lines_of(rep, "push-check")[-1] == "push-check: done"
+    assert lines_of(rep, "record-push")[-1] == "record-push: ok"
+    assert len(pushes(rep)) == 1
+
+
+def _branch_moved(rep: Rehearsal) -> None:
+    rep.git("checkout", "-q", "-b", "feature/other")
+
+
+def _head_moved(rep: Rehearsal) -> None:
+    rep.git("commit", "--allow-empty", "-q", "-m", "a later commit")
+
+
+def _commit_gone(rep: Rehearsal) -> None:
+    path = rep.path(f"{rep.run}/commit.md")
+    text = path.read_text(encoding="utf-8")
+    old = next(ln for ln in text.splitlines() if ln.startswith("commit: "))
+    path.write_text(text.replace(old, "commit: " + "1" * 40, 1), encoding="utf-8")
+
+
+PUSH_RETRY = {
+    "branch_moved": _branch_moved,
+    "head_moved": _head_moved,
+    "commit_gone": _commit_gone,
+}
+
+
+@pytest.mark.parametrize("case", sorted(PUSH_RETRY))
+def test_push_retry_refuses_when_the_branch_moved_or_the_commit_is_gone(make, case):
+    rep = make(wave=6)
+    heads = origin_heads(rep)
+    commit_step(rep)
+    gate_step(rep)
+    PUSH_RETRY[case](rep)
+    refusal(rep.say("push-check"), "push-check", f"E-SKC-PUSH {case}")
+    assert pushes(rep) == [] and origin_heads(rep) == heads
+
+
+# -- the pull request ----------------------------------------------------------------
+
+
+def submit_forms_ok(rep: Rehearsal) -> None:
+    """Every pr-submit call form arms the monitor at level 3 or resumes a log."""
+    for form in rep.submit_calls:
+        assert form.startswith("Skill sc:pr-submit-protocol "), form
+        assert "--monitor 3" in form or " --resume " in form, form
+        assert "--max-rounds" not in form and "retry" not in form, form
+
+
+def only_reads_and_the_stand_in_create(rep: Rehearsal, creates: int = 1) -> None:
+    """The fake gh holds read calls of the script and the stand-in's ``pr create`` only."""
+    calls = rep.gh.calls()
+    assert [c for c in calls if c[:2] != ["pr", "list"]] == rep.standin_gh
+    assert len([c for c in calls if c[:2] == ["pr", "create"]]) == creates
+
+
+def pr_folders(rep: Rehearsal) -> list[str]:
+    return sorted(p.name for p in rep.path(rep.run).glob("pr-submit*"))
+
+
+def log_rel(rep: Rehearsal, folder: str = "pr-submit", number: int = PR_NUMBER) -> str:
+    return f"{rep.run}/{folder}/monitor-run-{number}.jsonl"
+
+
+def test_no_pull_request_creates_once_and_a_rerun_resumes(make):
+    rep = make(wave=7)
+    folder = f"{rep.run}/pr-submit"
+    # (the script prints the folder without a trailing slash)
+    assert rep.say("pr-lookup").line == f"pr: create {folder}"
+    rep.pr_submit(folder, terminal=None)  # events, and no terminal event
+    # the first rerun resumes the cut-off log
+    nxt, stop = rep.rerun(terminal=None)
+    assert isinstance(nxt, Next) and nxt.wave == 7
+    assert lines_of(rep, "pr-lookup")[-1] == f"pr: resume {log_rel(rep)}"
+    assert stop is not None and stop.line.startswith(
+        "wave-check: refused 7 E-SKC-STEP-FAILED no_terminal_event"
+    )
+    # the log then gets terminal_clean; another rerun finishes wave 7 and creates nothing
+    rep.pr_resume(log_rel(rep))
+    nxt, stop = rep.rerun()
+    assert nxt == Next(8, "-") and stop is None
+    url = f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}"
+    assert rep.say("pr-lookup").line == f"pr: done {PR_NUMBER} {url}"
+    only_reads_and_the_stand_in_create(rep)
+    base = f"Skill sc:pr-submit-protocol --monitor 3 --base {rep.dev} --head {FEATURE} "
+    assert rep.submit_calls[0].startswith(base)
+    assert (
+        rep.submit_calls[1:]
+        == [f"Skill sc:pr-submit-protocol --resume {log_rel(rep)}"] * 2
+    )
+    submit_forms_ok(rep)
+
+
+def test_pull_request_created_but_not_recorded_then_rerun_attaches(make):
+    rep = make(wave=7)
+    folder = f"{rep.run}/pr-submit"
+    assert rep.say("pr-lookup").line == f"pr: create {folder}"
+    # the stand-in creates the pull request and stops before any log exists (its folder does)
+    rep.pr_submit(folder).unlink()
+    assert rep.path(folder).is_dir() and not list(rep.path(folder).iterdir())
+    nxt, stop = rep.rerun()
+    assert isinstance(nxt, Next) and nxt.wave == 7 and stop is None, stop
+    assert f"pr: attach {PR_NUMBER} {folder}-2" in lines_of(rep, "pr-lookup")
+    only_reads_and_the_stand_in_create(rep)  # still exactly one pr create
+    assert rep.submit_calls[-1] == (
+        f"Skill sc:pr-submit-protocol --monitor 3 --pr {PR_NUMBER} --output-dir {folder}-2"
+    )
+    # a pull request attached after a lost create: the proof the script prints is a plain ok
+    assert lines_of(rep, "wave-check")[-1] == "wave-check: ok 7"
+    submit_forms_ok(rep)
+
+
+def second_row(rep: Rehearsal) -> str:
+    url = f"https://github.com/{REPO_SLUG}/pull/8"
+    return f"8\tOPEN\t{url}\t{FEATURE}\t{rep.dev}\tfalse\n"
+
+
+def test_two_matching_pull_requests_stop(make):
+    rep = make(wave=7)
+    rep.gh.on(r"^pr list ", stdout=rep.pr_row() + second_row(rep))
+    res = rep.say("pr-lookup")
+    refusal(res, "pr", "E-SKC-PR-LOOKUP ambiguous")
+    assert (
+        "7,8" in res.line
+    )  # names what was found, and no create or attach line follows
+    assert rep.stand_in_calls == {} and rep.gh.calls()[-1][:2] == ["pr", "list"]
+
+
+@pytest.mark.parametrize("how", ["exit", "no-parse"])
+def test_gh_read_error_stops(make, how):
+    rep = make(wave=7)
+    if how == "exit":
+        rep.gh.on(r"^pr list ", stderr="HTTP 502", code=1)
+    else:
+        rep.gh.on(r"^pr list ", stdout="not a row of six fields\n")
+    refusal(rep.say("pr-lookup"), "pr", "E-SKC-PR-LOOKUP read_failed")
+    assert rep.stand_in_calls == {}
+
+
+def _row(rep: Rehearsal, **change: str) -> str:
+    fields = {
+        "state": "OPEN",
+        "url": f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}",
+        "head": FEATURE,
+        "base": rep.dev,
+        "cross": "false",
+    }
+    fields.update(change)
+    return (
+        f"{PR_NUMBER}\t{fields['state']}\t{fields['url']}\t{fields['head']}\t"
+        f"{fields['base']}\t{fields['cross']}\n"
+    )
+
+
+MISMATCH_CASES = {
+    "other_repository": (
+        lambda rep: _row(rep, url="https://github.com/other-org/widgets/pull/7"),
+        "mismatch",
+    ),
+    "other_head": (lambda rep: _row(rep, head="feature/other"), "mismatch"),
+    "other_base": (lambda rep: _row(rep, base=rep.stg), "mismatch"),
+    "cross_repository": (lambda rep: _row(rep, cross="true"), "mismatch"),
+    "closed": (lambda rep: _row(rep, state="CLOSED"), "closed CLOSED"),
+    "merged": (lambda rep: _row(rep, state="MERGED"), "closed MERGED"),
+}
+
+
+@pytest.mark.parametrize("case", sorted(MISMATCH_CASES))
+def test_mismatched_or_closed_pull_request_stops(make, case):
+    rep = make(wave=7)
+    row, expect = MISMATCH_CASES[case]
+    rep.gh.on(r"^pr list ", stdout=row(rep))
+    refusal(rep.say("pr-lookup"), "pr", f"E-SKC-PR-LOOKUP {expect}")
+    assert rep.stand_in_calls == {} and rep.submit_calls == []
+
+
+def test_attach_is_refused_when_a_log_of_the_pull_request_exists(make):
+    rep = make(wave=7)
+    rep.gh.on(
+        r"^pr list ", stdout=rep.pr_row()
+    )  # one OPEN row, the run folder holds no log
+    default = f".dev/pr-monitor/pr-{PR_NUMBER}-20261222T100000Z"
+    rep.pr_log(default, "terminal_halted", reason="needs_human_decision")
+    res = rep.say("pr-lookup")
+    refusal(
+        res,
+        "pr",
+        "E-SKC-STEP-FAILED terminal_halted reason=needs_human_decision unmatched",
+    )
+    assert "pr: attach" not in res.stdout
+    # with that folder absent, the lost-create attach still works
+    shutil.rmtree(rep.path(default))
+    assert rep.say("pr-lookup").line == f"pr: attach {PR_NUMBER} {rep.run}/pr-submit"
+    assert rep.stand_in_calls == {}
+
+
+# -- wave 7: the result per pr-submit status -----------------------------------------
+
+WAVE7_CASES = [
+    ("terminal_clean", "all_findings_closed"),
+    ("terminal_max_rounds", "round_cap_reached"),
+    ("terminal_max_rounds", None),
+    ("terminal_halted", "needs_human_decision"),
+    ("terminal_timeout", "post_ready_window_timeout"),
+    ("terminal_augment_no_response", "no_reviewer_answered"),
+    ("terminal_failed", "misrouted_pr"),
+]
+
+
+def stop_tail(status: str, reason: str | None, detail: str = "unmatched") -> str:
+    # the script prints no reason as ``reason=none``; the session's stop line words it
+    # ``reason: none recorded`` (the spec's own wording for that case)
+    return f"E-SKC-STEP-FAILED {status} reason={reason or 'none'} {detail}"
+
+
+@pytest.mark.parametrize(
+    ("status", "reason"),
+    WAVE7_CASES,
+    ids=[f"{s}-{'reason' if r else 'no-reason'}" for s, r in WAVE7_CASES],
+)
+def test_wave7_result_per_pr_submit_status(make, status, reason):
+    skill = (CREATOR_DIR / "SKILL.md").read_text(encoding="utf-8")
+    submit = SUBMIT_REF.read_text(encoding="utf-8")
+    for held in (
+        "status: complete | stopped",
+        "pr_submit_status:",
+        "pr_submit_reason:",
+    ):
+        assert held in skill
+    rep = make(wave=7)
+    res = rep.do_wave(7, terminal=status, reason=reason)
+    if status == "terminal_clean":
+        assert res is None and lines_of(rep, "wave-check")[-1] == "wave-check: ok 7"
+        assert rep.say("next").line == "next: 8 -"
+        assert rep.say("pr-lookup").line.startswith(f"pr: done {PR_NUMBER} ")
+        return
+    # a recorded failure ends the run as stopped, never as complete
+    assert isinstance(res, Result) and res.code == 1
+    assert res.line.startswith(f"wave-check: refused 7 {stop_tail(status, reason)}")
+    assert rep.say("next").line == "next: 7 -"
+    assert f"| `{status}`" in submit  # the stop's Recovery: line is in the table
+    # the line is run again: the same stop, and nothing is called
+    folders = pr_folders(rep)
+    for _ in range(2):
+        nxt, stop = rep.rerun()
+        assert isinstance(nxt, Next) and nxt.wave == 7
+        assert stop is not None and stop.code == 1
+        assert stop.line == f"pr: refused {stop_tail(status, reason)} none_found"
+    assert rep.stand_in_calls["pr-submit"] == 1 and len(rep.submit_calls) == 1
+    only_reads_and_the_stand_in_create(rep)
+    assert not [f for f in rep.submit_calls if "--pr" in f]
+    assert pr_folders(rep) == folders == ["pr-submit"]
+
+
+def test_log_without_terminal_event_is_not_complete_and_resumes(make):
+    rep = make(wave=7)
+    folder = f"{rep.run}/pr-submit"
+    res = rep.do_wave(7, terminal=None)
+    assert isinstance(res, Result) and res.line.startswith(
+        "wave-check: refused 7 E-SKC-STEP-FAILED no_terminal_event"
+    )
+    assert rep.say("next").line == f"next: 7 {folder}"
+    nxt, stop = rep.rerun(terminal=None)  # the resumed review is cut off again
+    assert lines_of(rep, "pr-lookup")[-1] == f"pr: resume {log_rel(rep)}"
+    assert stop is not None and "no_terminal_event" in stop.line
+    assert not any(ln.startswith("pr: done") for ln in lines_of(rep, "pr-lookup"))
+    # a folder with no log at all: not complete, and the lookup runs again on the rerun
+    rep = make(wave=7)
+    rep.path(f"{rep.run}/pr-submit").mkdir()
+    res = rep.say("wave-check", "--wave", "7")
+    assert res.code == 1 and res.line.startswith(
+        "wave-check: refused 7 E-SKC-STEP-FAILED no_run_log"
+    )
+    assert rep.say("next").line == f"next: 7 {folder}-2"
+    assert rep.say("pr-lookup").line == f"pr: create {folder}-2"
+    assert not any(ln.startswith("pr: done") for ln in lines_of(rep, "pr-lookup"))
+
+
+def stop_of(rep: Rehearsal) -> str:
+    return rep.say("pr-lookup").line
+
+
+def test_the_last_terminal_event_decides(make):
+    # a round cap, and a later halt with its own reason: the halt decides
+    rep = make(wave=7)
+    res = rep.do_wave(
+        7,
+        terminal="terminal_max_rounds",
+        reason="round_cap_reached",
+        then=(("terminal_halted", "needs_human_decision"),),
+    )
+    assert isinstance(res, Result)
+    assert res.line.startswith(
+        f"wave-check: refused 7 {stop_tail('terminal_halted', 'needs_human_decision')}"
+    )
+    # a round cap with no later terminal event although the window was clean: it stays
+    other = make(wave=7)
+    res = other.do_wave(
+        7,
+        terminal="terminal_max_rounds",
+        reason="round_cap_reached",
+        then=(("poll_result", None),),
+    )
+    assert isinstance(res, Result)
+    assert res.line.startswith(
+        f"wave-check: refused 7 {stop_tail('terminal_max_rounds', 'round_cap_reached')}"
+    )
+    for r in (rep, other):  # neither rerun makes a call
+        _, stop = r.rerun()
+        assert stop is not None and stop.line.startswith(
+            "pr: refused E-SKC-STEP-FAILED"
+        )
+        assert len(r.submit_calls) == 1 and r.stand_in_calls["pr-submit"] == 1
+        only_reads_and_the_stand_in_create(r)
+    assert "terminal_halted reason=needs_human_decision" in stop_of(rep)
+    assert "terminal_max_rounds reason=round_cap_reached" in stop_of(other)
+
+
+def test_terminal_failure_rerun_stops_without_a_new_review(make):
+    rep = make(wave=7)
+    res = rep.do_wave(
+        7, terminal="terminal_timeout", reason="post_ready_window_timeout"
+    )
+    assert isinstance(res, Result)
+    recovery = SUBMIT_REF.read_text(encoding="utf-8")
+    assert "Review starts but never completes" in recovery
+    expect = f"pr: refused {stop_tail('terminal_timeout', 'post_ready_window_timeout')}"
+    for _ in range(2):  # the fake gh answers one OPEN row with that number
+        assert rep.say("pr-lookup").line.startswith(expect)
+    # a CLOSED row with the failed log in the newest run folder: the design's row says
+    # "closed CLOSED", but step 1 of its own lookup lets a recorded failure in that folder
+    # win. The script follows the second, so the stop names the recorded failure.
+    rep.gh.on(r"^pr list ", stdout=rep.pr_row("CLOSED"))
+    assert rep.say("pr-lookup").line.startswith(expect)
+    assert len(rep.submit_calls) == 1 and rep.stand_in_calls["pr-submit"] == 1
+    assert not [f for f in rep.submit_calls if "--pr" in f]
+    only_reads_and_the_stand_in_create(rep)
+    assert pr_folders(rep) == ["pr-submit"]
+    # the closed row alone (no log of the run): the lookup refuses it as closed
+    other = make(wave=7)
+    other.gh.on(r"^pr list ", stdout=other.pr_row("CLOSED"))
+    refusal(other.say("pr-lookup"), "pr", "E-SKC-PR-LOOKUP closed CLOSED")
+
+
+# -- wave 7: a later review the person ran ------------------------------------------
+
+
+def person_log(
+    rep: Rehearsal,
+    where: str = "default-folder",
+    *,
+    terminal: str | None = "terminal_clean",
+    stamp: str = "110000",
+    **kw: object,
+) -> str:
+    """A log ``L`` of the person's own pr-submit run, after the recorded failure ``F``: the
+    run's next folder or pr-submit's default folder; the path relative to the checkout."""
+    folder = (
+        f"{rep.run}/pr-submit-2"
+        if where == "run-folder"
+        else f".dev/pr-monitor/pr-{PR_NUMBER}-20261222T{stamp}Z"
+    )
+    number = kw.pop("number", PR_NUMBER)
+    kw = {"run_id": "run-b", "start": "2026-12-22T11:00:00Z", **kw}
+    path = rep.pr_log(
+        folder, terminal, number=number, reason=kw.pop("reason", None), **kw
+    )  # type: ignore[arg-type]
+    return str(path.relative_to(rep.work))
+
+
+def after_halt(rep: Rehearsal, reason: str = "needs_human_decision") -> str:
+    """Wave 7 played to a recorded ``terminal_halted`` failure; returns the first stop line."""
+    res = rep.do_wave(7, terminal="terminal_halted", reason=reason)
+    assert isinstance(res, Result) and res.code == 1
+    return res.line
+
+
+def halt_tail(reason: str = "needs_human_decision") -> str:
+    return f"pr: refused E-SKC-STEP-FAILED terminal_halted reason={reason} "
+
+
+@pytest.mark.parametrize("where", ["run-folder", "default-folder"])
+def test_person_run_review_with_a_clean_log_completes_wave7(make, where):
+    rep = make(wave=7)
+    after_halt(rep)
+    later = person_log(rep, where)
+    url = f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}"
+    assert rep.say("pr-lookup").line == f"pr: done {PR_NUMBER} {url} person-run={later}"
+    res = rep.say("wave-check", "--wave", "7")
+    assert res.line == f"wave-check: warn 7 W-SKC-PR-ATTACHED person-run={later}"
+    assert res.code == 0 and rep.say("next").line == "next: 8 -"
+    # no call by the creator after the recorded failure
+    assert len(rep.submit_calls) == 1 and rep.stand_in_calls["pr-submit"] == 1
+    only_reads_and_the_stand_in_create(rep)
+
+
+UNMATCHED = {
+    "revision": (lambda rep: {"sha": "a" * 40}, "same_revision"),
+    "repository": (lambda rep: {"repo": "other-org/widgets"}, "same_repository"),
+    "branch": (lambda rep: {"head": "feature/other"}, "same_head_branch"),
+    "other_pr": (lambda rep: {"number": PR_NUMBER + 1}, None),
+    "earlier": (lambda rep: {"start": "2026-12-22T09:00:00Z"}, "written_after"),
+    "no_timestamp": (lambda rep: {"stamped": False}, "written_after"),
+}
+
+
+@pytest.mark.parametrize("case", list(UNMATCHED))
+def test_clean_log_that_does_not_match_is_not_accepted(make, case):
+    rep = make(wave=7)
+    after_halt(rep)
+    change, failed = UNMATCHED[case]
+    later = person_log(rep, **change(rep))
+    res = rep.say("pr-lookup")
+    assert res.code == 1 and res.line.startswith(halt_tail() + "unmatched"), res.stdout
+    if failed:  # the line names the log and the check it failed
+        assert f"{later}:{failed}" in res.line
+    else:  # a log of another pull request is not read at all
+        assert later not in res.line and res.line.endswith("none_found")
+    assert "pr: done" not in res.stdout and len(rep.submit_calls) == 1
+    assert rep.say("wave-check", "--wave", "7").code == 1
+    only_reads_and_the_stand_in_create(rep)
+
+
+def test_two_later_person_run_logs_stop(make):
+    rep = make(wave=7)
+    after_halt(rep)
+    first = person_log(rep, stamp="110000")
+    second = person_log(
+        rep, stamp="120000", run_id="run-c", start="2026-12-22T12:00:00Z"
+    )
+    res = rep.say("pr-lookup")
+    assert res.code == 1 and res.line.startswith(halt_tail() + "ambiguous_person_runs")
+    assert first in res.line and second in res.line and "pr: done" not in res.stdout
+    assert len(rep.submit_calls) == 1
+
+
+def test_later_non_clean_person_run_stops_with_its_own_reason(make):
+    # the design: the stop carries the later log's own status and reason, and names the log
+    rep = make(wave=7)
+    after_halt(rep)
+    later = person_log(rep, terminal="terminal_halted", reason="conflict_tier3")
+    res = rep.say("pr-lookup")
+    assert res.code == 1 and len(res.lines) == 1
+    assert res.line == (
+        f"pr: refused E-SKC-STEP-FAILED terminal_halted reason=conflict_tier3 person_run {later}"
+    )
+    assert "needs_human_decision" not in res.line  # not the first failure's reason
+    # a later log with no terminal event is unfinished: it is never resumed by the creator
+    other = make(wave=7)
+    after_halt(other)
+    unfinished = person_log(other, terminal=None)
+    res = other.say("pr-lookup")
+    assert res.code == 1
+    assert res.line == halt_tail() + f"person_run_unfinished {unfinished}"
+    for r in (rep, other):
+        assert len(r.submit_calls) == 1 and not [
+            f for f in r.submit_calls if "--resume" in f
+        ]
+        only_reads_and_the_stand_in_create(r)
+
+
+def test_unreadable_person_run_log_stops(make):
+    rep = make(wave=7)
+    after_halt(rep)
+    folder = f".dev/pr-monitor/pr-{PR_NUMBER}-20261222T110000Z"
+    put(rep.path(f"{folder}/monitor-run-{PR_NUMBER}.jsonl"), "this is not json\n")
+    res = rep.say("pr-lookup")
+    assert res.code == 1 and res.line.startswith(halt_tail())
+    assert res.line.endswith(f"unreadable_log {folder}/monitor-run-{PR_NUMBER}.jsonl")
+    assert len(rep.submit_calls) == 1  # nothing is skipped and nothing is called
+
+
+def test_human_decision_halt_keeps_its_reason(make):
+    rep = make(wave=7)
+    first = after_halt(rep, "needs_human_decision")
+    assert "terminal_halted reason=needs_human_decision" in first
+    assert 'the "needs_human_decision finding" row' in SUBMIT_REF.read_text(
+        encoding="utf-8"
+    )
+    for _ in range(2):  # every rerun stops the same way
+        nxt, stop = rep.rerun()
+        assert stop is not None and stop.line.startswith(halt_tail() + "unmatched")
+    assert len(rep.submit_calls) == 1 and rep.stand_in_calls["pr-submit"] == 1
+
+
+def test_round_limit_halt_keeps_its_reason_and_the_limit(make):
+    rep = make(wave=7)
+    res = rep.do_wave(7, terminal="terminal_max_rounds")  # no reason recorded
+    assert isinstance(res, Result)
+    expect = "pr: refused E-SKC-STEP-FAILED terminal_max_rounds reason=none unmatched"
+    for _ in range(2):
+        _, stop = rep.rerun()
+        assert stop is not None and stop.line.startswith(expect)
+    submit = SUBMIT_REF.read_text(encoding="utf-8")
+    assert "the round limit (the default is 4, the hard cap 6)" in submit
+    assert "the creator does not raise the limit" in submit
+    # no round option anywhere in what was called
+    everything = rep.gh.calls() + rep.git_calls() + rep.uv_calls()
+    assert not [c for c in everything if any("max-rounds" in a for a in c)]
+    assert not [f for f in rep.submit_calls if "max-rounds" in f or "--round" in f]
+    assert len(rep.submit_calls) == 1
+
+
+# -- interruptions after the commit and after the push, and the whole chain ----------
+
+
+@pytest.mark.parametrize("point", ["after-commit", "after-push"])
+def test_interruptions_after_the_commit_and_after_the_push_submit_once(make, point):
+    for how in ("stop", "cutoff"):
+        rep = make(wave=5)
+        heads = origin_heads(rep)
+        interrupt(rep, how)
+        nxt, stop = rep.rerun(tasks=3)
+        assert isinstance(nxt, Next) and nxt.wave == 5 and stop is None
+        if point == "after-commit":  # cut off between the commit line and record-commit
+            stage_step(rep)
+            git_lines_one_to_three(rep)
+        else:  # cut off between the push and record-push
+            commit_step(rep)
+            gate_step(rep)
+            push_check_needed(rep)
+            rep.wgit(*rep.git_lines()[3])
+        head = rep.git("rev-parse", "HEAD")
+        nxt = rep.wave0()  # the same line, run again; nobody edited anything
+        assert isinstance(nxt, Next) and nxt.wave == 6
+        assert rep.do_wave(6, rerun=True) is None
+        if point == "after-commit":
+            assert lines_of(rep, "stage-plan")[-1] == f"stage-plan: adopt {head}"
+        else:
+            assert lines_of(rep, "push-check")[-1] == "push-check: done"
+        assert rep.do_wave(7) is None
+        one_run_completed(rep, heads)
+        assert len(commit_calls(rep)) == 1 and len(pushes(rep)) == 1
+        only_reads_and_the_stand_in_create(rep)
+        submit_forms_ok(rep)
+        assert not rep.path(f"{rep.run}/conflict.md").exists()
+
+
+START_LINES = {"idea": {}, "repeated": {"capture": "yes", "froms": ("notes.md",)}}
+
+
+@pytest.mark.parametrize("start", sorted(START_LINES))
+def test_both_starting_points_end_to_end(make, start):
+    """The whole mechanical chain from wave 0 to wave 8 with stand-ins, from an idea line and
+    from a ``--capture --from notes.md`` line, with an interruption and a rerun of the same
+    line at every wave boundary."""
+    rep = make()
+    heads = origin_heads(rep)
+    line = START_LINES[start]
+    first = rep.wave0(**line)
+    assert first == Next(1, "-"), first
+    assert lines_of(rep, "open-run")[-1].endswith(" first")
+    for wave in range(1, 8):
+        again = rep.wave0(
+            **line
+        )  # the session was interrupted: the same line is run again
+        assert again.wave == wave, (wave, again)  # type: ignore[union-attr]
+        assert lines_of(rep, "open-run")[-1].endswith(" rerun")
+        assert rep.do_wave(wave, rerun=True) is None, wave
+    final = rep.wave0(**line)
+    assert final == Next(8, "-"), final
+    # one run, one commit, one push of the feature branch only, one stand-in pull request
+    one_run_completed(rep, heads)
+    only_reads_and_the_stand_in_create(rep)
+    assert len(commit_calls(rep)) == 1 and len(pushes(rep)) == 1
+    assert len(rep.submit_calls) == 1
+    submit_forms_ok(rep)
+    record = rep.read(f"{rep.run}/commit.md")
+    assert "plan gate: ok" in record and "pushed: yes" in record
+    assert f"branch: {FEATURE}" in record
+    assert lines_of(rep, "pr-lookup")[-1].startswith(f"pr: done {PR_NUMBER} ")
+    assert lines_of(rep, "wave-check")[-1] == "wave-check: ok 7"
+
+
+def run_snapshot(rep: Rehearsal) -> dict[str, bytes]:
+    base = rep.path(rep.run)
+    return {
+        str(p.relative_to(base)): p.read_bytes() for p in base.rglob("*") if p.is_file()
+    }
+
+
+def untouched(rep: Rehearsal, before: dict[str, bytes], *rewritten: str) -> None:
+    """Every run file written before the stop is as it was (but those the stop rewrote)."""
+    after = run_snapshot(rep)
+    for name, data in before.items():
+        if name not in rewritten:
+            assert after[name] == data, name
+
+
+def test_run_folder_survives_and_lists_what_was_left_out(make):
+    note = "notes.txt"
+    left = f"- {note} (during the run)"
+    # a conflict stop of wave 6: the files are kept and stage.txt lists the left-out path
+    rep = make(wave=6)
+    rep.put(note, "the person's note\n")
+    rep.put(COMMAND, rep.read(COMMAND) + "an edit after the build\n")
+    before = run_snapshot(rep)
+    res = rep.say("stage-plan", "--plan-id", rep.pkg, "--key", key_of(rep))
+    owned(res, "stage-plan", "after_build", COMMAND)
+    untouched(rep, before)
+    assert left in rep.read(f"{rep.run}/stage.txt").split("left out:")[1]
+    assert (
+        rep.path(f"{rep.run}/conflict.md").exists()
+        and not rep.path(f"{rep.run}/commit.md").exists()
+    )
+    # a moved branch before the push: commit.md is kept and lists the left-out path
+    rep = make(wave=6)
+    rep.put(note, "the person's note\n")
+    commit_step(rep)
+    gate_step(rep)
+    before = run_snapshot(rep)
+    _branch_moved(rep)
+    refusal(rep.say("push-check"), "push-check", "E-SKC-PUSH branch_moved")
+    untouched(rep, before)
+    assert run_snapshot(rep) == before
+    assert left in rep.read(f"{rep.run}/commit.md").split("left out:")[1]
+    # a refused lookup: nothing the run wrote before it changes either
+    rep = make(wave=6)
+    rep.put(note, "the person's note\n")
+    assert rep.do_wave(6) is None
+    rep.gh.on(r"^pr list ", stdout=rep.pr_row() + second_row(rep))
+    before = run_snapshot(rep)
+    refusal(rep.say("pr-lookup"), "pr", "E-SKC-PR-LOOKUP ambiguous")
+    assert run_snapshot(rep) == before
+    assert left in rep.read(f"{rep.run}/commit.md").split("left out:")[1]
+    assert rep.read(note) == "the person's note\n" and note not in committed(rep)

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
