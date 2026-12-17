364a6181b3f9d835cd6284914e30e828a16460b2
Review one task for spec compliance.

Task brief: ## Task 10: Pin every corrected condition in the three doc test files with a paired negative

Edit `tests/skills/test_iteration_plan_protocol.py` (`REF_PHRASES`, `SKILL_PHRASES`, `MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES` and the error-table both-ways test), `tests/commands/test_iteration_plan_command.py` (`CORRECTED_SENTENCES`, `COMMAND_ONLY_SENTENCES`, `GUIDE_ONLY_SENTENCES`) and `tests/skills/test_iteration_plan_return_contract.py`. For each item of Tasks 1 to 9 that the ledger marks held and changed, add a key phrase that states the condition (not a word that stays when the condition is dropped), found in the final text, with a paired negative that removes the phrase from a copy and expects the check to fail. The tests change; the refs, `SKILL.md`, the command and the guide do not (if a phrase cannot be pinned as written, the test is adjusted, and the text is edited only through a new read per the loop rule). Do not add the wave-and-exit-against-code test of the verification's M2, and do not add pins for the 11 older unpinned sentences of its section 3 (outside this increment); both are named as not done in the result file.

Acceptance criteria:
- Every held and changed item has a pinned phrase with a paired negative; a script that removes each new phrase from a scratch copy of the skill folder, one per run, and runs the protocol test files shows each removal caught by a failing test, and its log is saved under `./artifacts/t10-pin-probe.log` (the scratch copy lives outside the repository and every file of it is compared with the working tree afterwards; no backup file is left in the skill folder).
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py -q` passes.
- The eight ClickUp names are still defined in `tests/skills/test_iteration_plan_protocol.py` and import with the same meaning, checked by an import line saved in `./artifacts/t10-clickup-names.log`.
- `uv run --with ruff==0.15.20 ruff check tests/` and `uv run --with ruff==0.15.20 ruff format --check tests/` pass.

Depends on: Task 9

AC ids: T10.AC1, T10.AC2, T10.AC3, T10.AC4 (in source order, one per acceptance bullet)
Global constraints: - `S` below means `src/superclaude/skills/sc-iteration-plan-protocol`. The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md` (a stub exists, first line `Status: STUB`). The verification is `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-3.md` (sections 2, 7 and 8). The brief is `.dev/brainstorms/20261209-iteration-planning-skill/build-i2e-brief.md`; where it differs from this plan, the brief wins.
- Fix the TEXT, never the code. Editable: the refs under `S/refs/`, `S/SKILL.md`, `S/data/error-codes.json` (every error-row edit is made in the `SKILL.md` table and in the JSON together, because a test compares them both ways), `src/superclaude/commands/iteration-plan.md`, `docs/user-guide/commands.md`, the two design copies `docs/designs/sc-iteration-plan.md` and `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (patched in place by hand, only where a sentence there states what the text now corrects), and tests. The only Python files that may change are tests. If a text disagrees with code that looks wrong against the design, change neither and put the question in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md` under the heading "Open code questions for the design owner".
- A cited line of the verification is a lead, not a fact. Each task re-reads the cited code lines itself, records in the ledger whether the item holds, and fixes only what holds. A report that does not hold is recorded with the reason and left alone. A statement the code does not show is deleted or written as "not stated", never guessed. A claim about a message, exit code or wave is read at the raise site, not copied from another ref.
- No size number anywhere as a limit. A count may appear only as a measured fact. Where a value lives in `S/data/*.json` or in a code constant, name the key or the constant and never copy the number. "Three review rounds" stays (it is the review engine's own cap).
- The independent read loop, which every task that edits a text runs. Edit the text. Then spawn a fresh read-only `reflect-reviewer` agent (a new agent for every read, never a continued one). Its prompt names only the file to read and the code files and functions the file names, and asks it to read every row, cell and sentence against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file (mark an omission COMPLETE-CLAIMING when the text reads as the whole rule; give text line, code line and what is wrong; say what it compared and found equal). The prompt never holds the task's notes, the verification's tables, earlier reads or a list of what changed. Wording that changes no condition is a note. The task re-reads the code line itself for each reported disagreement and fixes the text of each one that holds. Any edit of the text after a read, however small, means a new fresh read. The text is done only when its latest read came after its latest edit and reported no Blocking disagreement. Do not stop at three reads if the last read still finds one; stop only when a read finds none, or when five reads in a row each still find some, and then write down exactly what is left and why. The reader prompt files are saved next to the ledger entries' evidence under `./artifacts/` of this package.
- Ledger entry per text, appended stub-first to the ledger: the text, the code read, then one line per event in order ("edit", "read k: sha256 of the file the reader was given, N disagreements reported, H held" (M2) with each held one as text line, code line, what the text said, what the code does, what changed), a mark on the read that was last, and what is left. The first line of the ledger changes from `Status: STUB` to `Status: complete` only in the last task that appends to it. A text edit forced after Task 11 (by a failing test or sweep in Task 12 or Task 13) reopens the read loop for that text and the ledger entry before that task finishes (M6).
- A task that changes or removes a sentence that a test pins updates that pin in the same task (the pinned phrase lists and their paired negatives keep failing when the phrase is removed) and runs the file's tests before it finishes. The ClickUp skill's tests import eight names from `tests/skills/test_iteration_plan_protocol.py`: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`. Each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write; never write to GitHub except pushing the branch. Never stage anything under `.claude/` (edit `src/`, run `make sync-dev`, then `make verify-sync`). Do not edit a finished plan package or the I-2d package. Plain English, no em dashes, no wide dashes in the skill text. `uv run` only; ruff is pinned at 0.15.20.
Start sha: 364a6181b3f9d835cd6284914e30e828a16460b2
Diff against the start snapshot: 
diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py b/.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py
new file mode 100644
index 000000000..636877140
--- /dev/null
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py
@@ -0,0 +1,283 @@
+"""Mutation probe of the I-2e run (Task 10).
+
+For every key phrase that this run added to a phrase list of the three doc test files (compared with the same file at the base
+commit 5459518ef: a phrase that replaced an older one counts as added), and for the named extra sentences below, take the phrase
+out of a SCRATCH COPY of its file (every occurrence), run the matching test file against the scratch copy and record the first
+failing test, or "not caught". A mutation counts as caught only when the one test that owns the phrase list also fails (so a
+phrase that happens to break some other test is still reported). Nothing in the working tree is touched: the scratch copy
+lives in a private temporary folder outside the repository, and the last lines compare every file the probe changed in the
+scratch copy with the working tree, byte for byte, and look for a backup file in the skill folder.
+
+usage: uv run python probe.py <log file>
+"""
+
+from __future__ import annotations
+
+import ast
+import filecmp
+import os
+import re
+import shutil
+import subprocess
+import sys
+import tempfile
+from pathlib import Path
+
+ROOT = Path(__file__).resolve().parents[4]
+BASE = "5459518ef"
+SK_REL = "src/superclaude/skills/sc-iteration-plan-protocol"
+CMD_REL = "src/superclaude/commands/iteration-plan.md"
+GUIDE_REL = "docs/user-guide/commands.md"
+PROTO = "tests/skills/test_iteration_plan_protocol.py"
+CMDT = "tests/commands/test_iteration_plan_command.py"
+RETT = "tests/skills/test_iteration_plan_return_contract.py"
+
+REFS_TEST = "test_the_sentences_the_drift_sweep_corrected_are_still_in_their_refs"
+# phrase list of the protocol test -> (file relative to the skill, the one test that checks the list)
+PROTO_LISTS = {
+    "SKILL_PHRASES": ("SKILL.md", REFS_TEST),
+    "MAP_CONDITIONS": (
+        "refs/map.md",
+        "test_the_map_checks_of_the_ref_are_the_checks_of_the_code",
+    ),
+    "SELECT_CONDITIONS": (
+        "refs/select.md",
+        "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code",
+    ),
+    "SELECT_RULING_PHRASES": (
+        "refs/select.md",
+        "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code",
+    ),
+    "SELECT_TEXT_PHRASES": (
+        "refs/select.md",
+        "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code",
+    ),
+    "ASSIGN_PHRASES": (
+        "refs/assign.md",
+        "test_the_assign_rules_of_the_ref_are_the_assign_rules_of_the_data",
+    ),
+}
+CMD_TEST = "test_the_corrected_sentences_are_in_the_command_and_the_user_guide"
+# phrase list of the command test -> the files the phrase is taken out of, one mutation each
+CMD_LISTS = {
+    "CORRECTED_SENTENCES": [CMD_REL, GUIDE_REL],
+    "COMMAND_ONLY_SENTENCES": [CMD_REL],
+    "GUIDE_ONLY_SENTENCES": [GUIDE_REL],
+}
+# sentences the verifications found unpinned or that the text must keep, whether or not they are new in a list
+NAMED = [
+    (
+        "default run root sentence of refs/intake.md",
+        "refs/intake.md",
+        "`~/.local/state/superclaude/iteration-plan/runs` when the file names none",
+    ),
+    (
+        "wait codes print no block, refs/return-contract.md",
+        "refs/return-contract.md",
+        "prints one `DECISION NEEDED:` line and no block",
+    ),
+]
+
+
+def string_items(node: ast.AST) -> list[str]:
+    """Every string constant of a list, tuple or dict of lists."""
+    if isinstance(node, ast.Dict):
+        return [s for v in node.values for s in string_items(v)]
+    if isinstance(node, (ast.List, ast.Tuple)):
+        return [
+            e.value
+            for e in node.elts
+            if isinstance(e, ast.Constant) and isinstance(e.value, str)
+        ]
+    return []
+
+
+def phrase_rows(source: str, kind: str) -> set[tuple[str, str, str]]:
+    """(list name, file relative to the repository, phrase) for every phrase of every list of one test file."""
+    out: set[tuple[str, str, str]] = set()
+    for node in ast.parse(source).body:
+        if not isinstance(node, (ast.Assign, ast.AnnAssign)):
+            continue
+        target = node.targets[0] if isinstance(node, ast.Assign) else node.target
+        name = getattr(target, "id", "")
+        value = node.value
+        if value is None:
+            continue
+        if kind == "proto":
+            if name == "REF_PHRASES":
+                for key, items in zip(value.keys, value.values):
+                    out |= {
+                        (name, f"{SK_REL}/refs/{key.value}", s)
+                        for s in string_items(items)
+                    }
+            elif name in PROTO_LISTS:
+                out |= {
+                    (name, f"{SK_REL}/{PROTO_LISTS[name][0]}", s)
+                    for s in string_items(value)
+                }
+        elif kind == "cmd":
+            if name in CMD_LISTS:
+                for rel in CMD_LISTS[name]:
+                    out |= {(name, rel, s) for s in string_items(value)}
+        elif kind == "ret" and re.search(r"PHRASES|SENTENCES|CONDITIONS", name):
+            out |= {
+                (name, f"{SK_REL}/refs/return-contract.md", s)
+                for s in string_items(value)
+            }
+    return out
+
+
+def added_rows() -> list[tuple[str, str, str, str]]:
+    """(list name, test file, file to mutate, phrase) for every phrase in a list now and not in the same list at the base."""
+    rows: list[tuple[str, str, str, str]] = []
+    for test, kind in ((PROTO, "proto"), (CMDT, "cmd"), (RETT, "ret")):
+        base = subprocess.run(
+            ["git", "show", f"{BASE}:{test}"],
+            cwd=ROOT,
+            capture_output=True,
+            text=True,
+            check=True,
+        ).stdout
+        now = (ROOT / test).read_text(encoding="utf-8")
+        old = phrase_rows(base, kind)
+        for name, rel, phrase in sorted(phrase_rows(now, kind) - old):
+            rows.append((name, test, rel, phrase))
+    return rows
+
+
+def expected_test(test: str, name: str) -> str | None:
+    if test == PROTO:
+        return REFS_TEST if name == "REF_PHRASES" else PROTO_LISTS[name][1]
+    if test == CMDT:
+        return CMD_TEST
+    return None
+
+
+def main(log: Path) -> int:
+    rows = [(n, t, rel, ph, expected_test(t, n)) for n, t, rel, ph in added_rows()]
+    for label, rel, ph in NAMED:
+        rows.append((f"NAMED {label}", PROTO, f"{SK_REL}/{rel}", ph, None))
+    bk = Path(tempfile.mkdtemp(prefix="ironclaude-probe."))
+    try:
+        scr = bk / "tree"
+        for rel in (
+            SK_REL,
+            "src/superclaude/agents/iterplan-worker.md",
+            "src/superclaude/hooks/scripts/iterplan-worker-guard.sh",
+            CMD_REL,
+            GUIDE_REL,
+            "tests/__init__.py",
+            "tests/skills/__init__.py",
+            PROTO,
+            CMDT,
+            RETT,
+            "tests/skills/iteration_plan",
+            "tests/skills/fixtures/iteration_plan_return",
+            "tests/skills/test_coordinator_protocol.py",
+        ):
+            src, dst = ROOT / rel, scr / rel
+            dst.parent.mkdir(parents=True, exist_ok=True)
+            if src.is_dir():
+                shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__"))
+            else:
+                shutil.copy2(src, dst)
+        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(scr)}
+
+        def run(test: str, only: str | None) -> str | None:
+            cmd = [
+                "uv",
+                "run",
+                "--project",
+                str(ROOT),
+                "pytest",
+                test,
+                "-q",
+                "--tb=no",
+                "-p",
+                "no:cacheprovider",
+            ]
+            cmd += ["-k", only] if only else ["-x"]
+            r = subprocess.run(cmd, cwd=scr, env=env, capture_output=True, text=True)
+            m = re.search(r"^FAILED (\S+)", r.stdout, re.M)
+            if m:
+                return m.group(1).split("::", 1)[1]
+            return (
+                None
+                if r.returncode == 0
+                else f"(run error, rc={r.returncode}) {r.stdout[-200:]!r}"
+            )
+
+        lines = []
+        for test in (PROTO, CMDT, RETT):
+            base = run(test, None)
+            lines.append(
+                f"baseline on the scratch copy, {test}: {'passes' if base is None else 'FAILS: ' + base}"
+            )
+            if base is not None:
+                log.write_text("\n".join(lines) + "\n", encoding="utf-8")
+                return 2
+        ret = [r for r in rows if r[1] == RETT]
+        lines.append(
+            f"phrases added to a list of {RETT}: {len(ret)} (that file holds no phrase list of its own)"
+        )
+        touched: set[str] = set()
+        per_list: dict[str, list[int]] = {}
+        caught = missed = 0
+        for name, test, rel, ph, only in rows:
+            target = scr / rel
+            original = target.read_text(encoding="utf-8")
+            short = f"[{name}] {rel.removeprefix(SK_REL + '/')} :: {ph[:70]}"
+            if ph not in original:
+                lines.append(f"PHRASE NOT IN THE FILE  {short}")
+                missed += 1
+                per_list.setdefault(name, [0, 0])[1] += 1
+                continue
+            touched.add(rel)
+            target.write_text(original.replace(ph, ""), encoding="utf-8")
+            ret_note = ""
+            try:
+                # the one test that owns the list decides; a phrase with no single owner test (the named sentences) is judged by the whole file
+                own = run(test, only) if only else "(no single owner test)"
+                first = own if only else run(test, None)
+                if rel.endswith("refs/return-contract.md"):
+                    # the return-contract test file is run too, for every phrase of that ref (it holds no phrase list, so it only reports)
+                    ret_fail = run(RETT, None)
+                    ret_note = f"  [{RETT.rsplit('/', 1)[1]}: {'fails: ' + ret_fail if ret_fail else 'passes'}]"
+            finally:
+                target.write_text(original, encoding="utf-8")
+            counts = per_list.setdefault(name, [0, 0])
+            if first is None or (only and own is None):
+                missed += 1
+                counts[1] += 1
+                lines.append(
+                    f"NOT CAUGHT  first failing: {first}  owner test: {own}  {short}{ret_note}"
+                )
+            else:
+                caught += 1
+                counts[0] += 1
+                lines.append(f"caught by {first}  {short}{ret_note}")
+        lines.append(f"total={len(rows)} caught={caught} not_caught={missed}")
+        for name, (c, m) in sorted(per_list.items()):
+            lines.append(f"  {name}: caught={c} not_caught={m}")
+        same = [
+            rel
+            for rel in sorted(touched)
+            if filecmp.cmp(scr / rel, ROOT / rel, shallow=False)
+        ]
+        lines.append(
+            f"{len(same)} of the {len(touched)} files the probe changed in the scratch copy equal the working tree byte for byte"
+        )
+        differ = sorted(touched - set(same))
+        lines += [f"DIFFERS FROM THE WORKING TREE: {rel}" for rel in differ]
+        backups = [
+            str(p) for p in (ROOT / SK_REL).rglob("*") if p.suffix in (".orig", ".bak")
+        ]
+        lines.append(f"backup files in the skill folder: {len(backups)}")
+        log.write_text("\n".join(lines) + "\n", encoding="utf-8")
+        return 0 if missed == 0 and not differ and not backups else 1
+    finally:
+        shutil.rmtree(bk, ignore_errors=True)
+
+
+if __name__ == "__main__":
+    sys.exit(main(Path(sys.argv[1])))
diff --git a/tests/commands/test_iteration_plan_command.py b/tests/commands/test_iteration_plan_command.py
index be3184fc9..0d3921bd0 100644
--- a/tests/commands/test_iteration_plan_command.py
+++ b/tests/commands/test_iteration_plan_command.py
@@ -602,12 +602,14 @@ CORRECTED_SENTENCES = [
     "so two sessions that give no id share one lock",
     "and a folder that already exists is refused with `E-ITER-RUN-LOCKED`",
     "a `live` read later than the approval",
+    "judges the stories whose `approved` row the journal last holds as `verified` (one a repeat `apply --approved` found already set holds `already-correct` and is left to a person) against what it can read of the watcher's rules",
 ]
 COMMAND_ONLY_SENTENCES = [
     "a Status of `Backlog` counts as not set",
     "or set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval)",
     "except a usage stop, a start as a worker and a wait",
     "(it also refuses an approval id with no row in `approvals.tsv`, a plan that holds a blocked-by write kind, a plan that changed since the approval, an unresolved Missing, Safety, Data-loss or unreadable review row as a wait, an account that is not the configured writer and a Project other than the one intake recorded)",
+    "and then the conditions of the story: each other row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing; the time of the trigger label's event and GitHub's own clock are both known and a whole second has passed between them; the issue is not already approved and its approval can be read; the repository's approver rule is `yes` and the owner is not the writer; the `approved` kind is on; the issue has no open blocker, no hard prerequisite is open and the blocker read worked; and the owner is the only assignee.",
 ]
 GUIDE_ONLY_SENTENCES = [
     "which may be followed by `without <kind>[,<kind>]` (drops write kinds), `no-publish` and `accept-findings <target>:<ledger id>[,...]` (only an open Decision row of a links or plan review that is at its cap), in that order; it comes by chat or through a relay that names the coordinator. When the plan review is at its cap, the line must name every open Decision row of the plan review (with none open, `brief` and `ruling approve` stop with `E-ITER-REVIEW-STALE`, unless an unresolved Missing, Safety, Data-loss or unreadable review row makes them wait first); for a links review at its cap, only the rows the line names are checked",
@@ -617,6 +619,9 @@ GUIDE_ONLY_SENTENCES = [
     "(not after a usage stop, a start as a worker or a wait)",
     "or under `~/.local/state/superclaude/iteration-plan/runs` when the file names none) with the run record",
     "an unresolved Missing, Safety, Data-loss or unreadable review row (as a wait), an account that is not the configured writer and a Project other than the one intake recorded",
+    "then it writes the approved rows in order and reads each back (a row of a kind that the approval line drops with `without`, or that the `writes` settings of the team file switch off, is not run; this is not the full list of rows that end without a write: a row can also end because its issue is closed, its value has drifted or is left alone, it is already at its planned value, it is restricted, or a row it needs did not end well)",
+    "against what it can read of the watcher's rules and for an open blocker or a blocker list it could not read (the watcher's own settings on each owner's machine are not read)",
+    "a `task-merge` ruling can fold a task that holds fewer stories than the `tasks.min_stories` setting of the team file into the host task the plan proposes for the same person, the one of that person with the most stories",
 ]
 
 
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 014489d92..e5c67d92c 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -345,6 +345,11 @@ SELECT_CONDITIONS = {
         "only rule 15 can still put it out (rule 16 leaves an owner-added issue in)",
         "(other iteration, carried over, milestone, held outside the team",
     ],
+    "8": [
+        "whose child has the state `open` exactly",
+        "a child that neither file holds is not counted as open",
+        "the two are not the same test and the text does not make them agree",
+    ],
     "12": [
         "a line of `open-questions` with exactly three parts separated by a vertical bar"
     ],
@@ -352,11 +357,14 @@ SELECT_CONDITIONS = {
         "the pull requests that `ongoing.tsv` lists as closing or naming it",
         "so with no current snapshot there are none",
         "a branch with no slash adds no login",
+        "logins are compared without regard to letter case",
+        "The evidence is the assignees column of that `ongoing.tsv` row",
     ],
     "15": [
         "A person ruling leaves only the person it names",
         "a value there that is unknown or missing leaves the config value",
         "a repository that is not in the person's access map counts as none",
+        "the stricter of the config and the access that intake read from GitHub and kept in `facts.json` as `people_access`, which the `live` verb does not change",
     ],
     "16": [
         "a row of the selection that is out and is not closed",
@@ -433,6 +441,7 @@ MAP_CONDITIONS = {
     "MAP-7": [
         "on any `PLAN.md` line that holds the story's reference (not only its row)",
         "Only `PLAN.md` is tested, not the overviews",
+        "and only for an earlier owner who is still in the config",
     ],
     "MAP-10": [
         "(tested only when the story's gate is not `none`)",
@@ -443,16 +452,22 @@ MAP_CONDITIONS = {
         "has write access to its repository",
         "has every capability the card needs",
         "the story fits the light profile",
+        "the stricter of the config and the live read",
+        "a live read that is unknown or missing leaves the config value",
     ],
     "MAP-16": [
         "the number of table rows equals the owner's story count",
         "so extra text after the expected counts passes",
         "(the rows are counted, not compared)",
         "and every owner of a story has an overview",
+        "a line whose first cell starts with `Feature` is taken for the header and is not counted (so a row whose feature name starts with `Feature` is missed)",
     ],
     "MAP-17": [
         "a repository the config names",
         "a fenced worker text that ends in `...` before its closing sign",
+        "The exemption is a fixed set of exact texts, each only in the shortened form the build wrote",
+        "Any other text the build shortens is not exempt",
+        "so any other ellipsis fails, one in a title or a note that nobody cut off too",
     ],
     "MAP-20": [
         "or `2026-12-12T05:56`",
@@ -501,6 +516,15 @@ MAP_CONDITIONS = {
         "the reason `none` belongs to `other` only",
         "every story's feature is its theme's feature",
     ],
+    "MAP-19": [
+        "A problem whose message holds the word `dash` is left out, because MAP-18 owns the dashes",
+    ],
+    "MAP-18": [
+        "(the em dash or the en dash, no other character)",
+    ],
+    "MAP-4": [
+        "An edge of a story to itself is left out of the lanes and fails this check",
+    ],
 }
 
 
@@ -738,10 +762,19 @@ REF_PHRASES: dict[str, list[str]] = {
         "`yes` when the writer's account id is on a list that was read, `no` when every list was read and the id is on none, and `unknown` when no list file exists there or a list could not be read and the id is on none of the others",
         "a verb that opens a run takes the group and other permission bits off an older, wider folder",
         "(adding, removing or reordering a repository entry is refused too)",
+        "This list is not complete: `_read_json`, `load` and `validate` in `lib/config.py` hold every refusal, among them a team file that is not a regular file or not valid JSON",
         "(leave `--run` out when the stop came before any run)",
         "a name that does not resolve only makes a watched repository not watcher-ready",
         "so the folder is closed to other local users and every file in it is private to the owner",
         "`intake --run <run dir>` (after a branch-role ruling, or with `--amend`) reads every live fact again and rewrites `facts.json`; the repository node ids must still equal the ones the run recorded",
+        "A list holds one account id per line; empty lines and lines that begin with `#` are skipped.",
+        "A read that accepts a 404 as an answer (the organization's issue fields, the identity file and the branch it is read from, the approvers folder and the trigger label) is not wrapped",
+        "(the writer's own comes from the repository read, and a person whose access cannot be read is recorded as `unknown`, not as a difference) and the open milestones of each in-scope repository",
+        "`E-ITER-RUN-LOCKED` (a run folder name that already exists, or, for `intake --run`, a run whose lock is missing or held by another session)",
+        "It records one `config-change` ruling per changed top-level key, backs up the old `config.lock.json`, and marks stale the first wave that reads each changed key and every later wave.",
+        "When no top-level key has a different value (an edit of whitespace or key order only), it records nothing, backs up nothing and leaves `config.lock.json` as it was; the result line shows `config_changes=none`, and a plain `intake --run` on that file still stops.",
+        "(a flag of the command; the driver script takes the folder it finds as `--run <run dir>`)",
+        "it is written into the `record.md` of a new run and ignored by `intake --run`",
     ],
     "snapshot.md": [
         "except the blocked-by read, which is recorded as `unknown` and does not stop the run",
@@ -812,6 +845,34 @@ REF_PHRASES: dict[str, list[str]] = {
         "The replacement puts the stub back to what the driver wrote and marks the earlier job `replaced`",
         "(only a call that exits 0 or 1 does; a call that stops with exit 2 or higher carries no wave and is not counted) exited 0 and every `cards/batch-*.md` reads `Status: complete`",
         "On the cards path (wave 2) the one replacement is counted by a `replaced` row of that stub in `workers.tsv`, and by nothing else",
+        "a project copy of the worker agent (under `--root`) that is not byte for byte the user-level copy or the shipped copy, whichever of the two exists (so also when neither exists; the shipped copy exists only in a checkout of this project)",
+        "(a read that still fails after `TRIES` of `lib/gh.py` tries ends the call with `E-ITER-GH-READ`, exit 3; see Stops)",
+        "`E-ITER-GH-READ` (exit 3, from `prepare` only: the comments of an issue could not be read from GitHub after `TRIES` of `lib/gh.py` tries",
+        "(so the restart of a job whose stub was already replaced once is refused, and a `prepare --rebuild` stops at the registration of that batch's worker, after it rewrote the files and after the workers of the earlier batches were registered)",
+        "The two `replaced` row tests of `worker --end-check` and of the registration are the same on every worker wave (3, 4 and 9 too).",
+        "on the review path of `refs/review.md` `check qa` adds a third test that counts worker ids (two ids that ever held the stub stall it, whatever their states)",
+        "since the wave's start record was made (`prepare` makes a new record, so after a rebuild the list of used names starts again)",
+        "The replacement command runs the preflight of step 1 first (after it has checked that the wave is a worker wave and that `--id` and `--prompt` are given, and before it checks the stub, prompt and id), so a failed preflight stops it with `E-ITER-WORKER-STALLED` (exit 4) and changes nothing.",
+        "its file must exist, at least one `--stub` is needed, and every `--stub` and `--input` path must lie inside the run folder, as the prompt must",
+        "A comment read that fails after its tries therefore stops the call after the reset (when rows existed) and after the inputs, stubs and prompts written so far (this call has not written its `manifest.tsv`; one left by an earlier call stays), with no worker registered; run `prepare` again.",
+        "(the worker id is `card-NN`, or `card-NN-r<k>` when `workers.tsv` already holds a row for that stub, whatever its state and whether or not `--rebuild` was given, with `<k>` the number of worker ids that ever held the stub)",
+        "(the groups sorted by repository key, which fixes the `batch-NN` numbers)",
+        "(every `started` or `filled` row becomes `abandoned`, the wave's pointer files and start record are dropped, no row is deleted)",
+        "then starts the wave (the preflight runs again; the installed scripts, data, templates, agent copy, guard and team file are compared with the hashes the run recorded earlier, if it recorded any, and a difference stops with `E-ITER-OVERWRITE-REFUSED` and marks the run stopped, see Stops; the current hashes are recorded; a snapshot of the run files with backup copies is made)",
+        "A failed preflight starts no worker and stops with `E-ITER-WORKER-STALLED` (exit 4), naming its cause: `HOME` unset or empty; the guard script absent or not an executable file",
+        "a `realpath` that does not accept `-m` (or cannot be run, or does not answer in time)",
+        "is made one neutral line (whitespace collapsed, backticks and angle brackets turned to spaces, square brackets to round ones, control characters dropped) and cut at `WORKER_TEXT_CAP`, so a line longer than that is judged on its cut text and can fail the checks below",
+        "a driver file that changed outside the stubs of the wave's `started` or `filled` workers is restored from the backup",
+        "This list is the stops that belong to this wave's own work, with their causes; it is not every code the verbs of this wave can end with (the kinds left out follow it).",
+        "`E-ITER-WORKER-STALLED` (exit 4: a failed preflight, including `HOME` unset; a stub already replaced once at a registration; a failed stub whose replacement also failed at `worker --end-check`; a wave with no start record)",
+        "`E-ITER-OVERWRITE-REFUSED` (a run file other than a worker's own stub changed or appeared during a wave (the files that step 2 of the worker loop says are not compared do not count), `prepare` would overwrite a stub a worker started and `--rebuild` was not given, or the installed scripts, data, templates, agent copy, guard or team file differ from what the run recorded;",
+        "after a stop for an installed file the run is marked stopped and every later verb of the run that this version has built, except `status`, refuses with exit 4 under this same code (a verb that needs the lock checks the lock first, so a session that does not hold it gets `E-ITER-RUN-LOCKED`), `worker --take-over` too, so reinstall the skill and start a new run",
+        "`E-ITER-RUN-LOCKED` (exit 4: another session holds the run lock, which `worker --take-over` moves to this session; or the run has no lock, which `worker --take-over` refuses with the same code)",
+        "`E-ITER-USAGE` (exit 2, every verb: a missing or unknown option, no `--run`, or for `worker` no `--wave` (`--take-over` needs none), or no `--id` or `--prompt` when starting a worker)",
+        "`E-ITER-RUN-NOT-FOUND` (exit 2: for every verb no run folder (or one without `state.json`); for `prepare` and `check cards` no `config.lock.json`, or one that is not readable JSON; no `facts.json`, at the start of the call for `check cards` and `worker` (except `--take-over`), and for `prepare` only at the wave start, after the files and `manifest.tsv` are written; and for `worker` an argument that is refused, which changes nothing)",
+        "`E-ITER-CONFIG-INVALID` (exit 2: the run's `config.lock.json` does not validate; of this wave's verbs only `prepare` and `check cards` read it, a verb of another wave that reads the config gives it too)",
+        "`prepare` with a prompt that still holds an `@@` marker after its values are filled (from the template, or from a filled value such as a meaning in the team file; no code; it fails at the first batch whose prompt holds one, after the inputs and stubs written so far and before any worker is registered), `check cards` problems and waits, `worker --end-check` with failed jobs, and a run table or key rule that does not hold (its line shows `E-ITER-USAGE` with exit 1)",
+        "It takes every open in-scope issue from the wave 1 snapshot and reads that issue's comments from GitHub, every page",
     ],
     "themes.md": [
         "refuses (exit 1) until wave 2 has ended",
@@ -870,6 +931,19 @@ REF_PHRASES: dict[str, list[str]] = {
         "A call that is only waiting, or that put a status line back, exits 1 and prints `waiting`, `why` and `file`; a report unchanged since its worker was registered for `worker_deadline_minutes` does not flip either",
         "`pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists, with or without `--rebuild`",
         "and `E-ITER-GH-READ` (exit 3, from the live reads of `prepare qa`)",
+        "(the field is split at commas and any white space, each piece is cut at its first colon and counts when what is left is a key, so a key written after a space, even inside a note, is an entry too; each line of the field, the first and every continuation line, is made one neutral line and cut at `WORKER_TEXT_CAP` of `lib/cards.py` before this, so a key past the cut is not seen; the card of either issue can name the other)",
+        "(both issues must be issues of this run, that is keys of `manifest.tsv`; an issue never pairs with itself, and a key outside the run makes no pair)",
+        "`pairs --new` belongs to wave R and is not built in this version (exit 2, status `not-built`)",
+        "(a stub whose file does not exist is not refused)",
+        "(this runs only after the guard preflight and the refusal above have passed, and when a wave 4 worker record of any state exists; it then also drops the wave 4 start record and the worker pointers, so the next start records the rewritten stubs; a call with no pair, or one that stops at the preflight or the refusal, changes no worker record)",
+        "With no `plan/links/slices.tsv` and no `no-pairs` recorded, `check links` and `apply links` both fail with exit 1 and the message to run `pairs` first.",
+        "`apply links` judges the reports exactly as `check links` does (any problem is exit 1 and nothing is written) and needs every report to read `Status: complete`.",
+        "The pattern reads each line of the field after it was made one neutral line and cut at `WORKER_TEXT_CAP` of `lib/cards.py`, so a phrase past the cut is not seen.",
+        "otherwise when the newest `check links` call and the newest `apply links` call that carried wave 4 (a call that exits 0 or 1 does; a call that stops with exit 2 or higher does not, and a dry run is an `apply links` call) both exited 0, the reports still pass the judging of `check links` and `apply links --dry-run` changes nothing, and the links review ledger passes",
+        "The ledger is the one of the current loop, named by a hash of the wave 4 slice of the config and of those of `keys.tsv`, `issues.tsv`, `parents.tsv` and `blocked-by.tsv` that exist, so a change to any of them hides an earlier PASS.",
+        "The ledger test is `ledger_gate` of `lib/review.py` (gate G5, the link synthesis review), and a ledger that passes with deferred Decision rows counts as accepted at the cap.",
+        "`E-ITER-USAGE`, `E-ITER-RUN-NOT-FOUND` and `E-ITER-CONFIG-INVALID` (exit 2; `pairs` reads the config at its start, `check links` and `apply links` only once link slices exist)",
+        "`pairs` when wave 3 has not ended, or when a worker prompt still holds an `@@` marker after its values are filled (no code; it fails at the first slice whose prompt holds one, after the plan files and stubs written so far and before any worker is registered); `check links` and `apply links` when there are no link slices and `no-pairs` is not recorded, when a report fails its checks, and, for `apply links`, when a report is not complete; `check links` while it waits; and a run table or key rule that does not hold (its line shows `E-ITER-USAGE` with exit 1)",
     ],
     "review.md": [
         "it needs every link report to read `Status: complete`",
@@ -908,6 +982,23 @@ REF_PHRASES: dict[str, list[str]] = {
         "so a `links:<id>` token for a row of the links review is one `brief` never lists but `ruling approve` accepts",
         "a token is refused unless its row is open or regressed, blocking and counted as `other`, and the review of its target is at its cap, state `escalate`",
         "`check qa` raises `E-ITER-WORKER-STALLED` (exit 4) for a report that fails whenever two or more worker ids have ever held the round stub, in any state; it never looks for a `replaced` row",
+        "This is not the cards path of `refs/cards.md`, where a restart after `--take-over` does not use up the one replacement",
+        "when there is no `plan-writes` receipt with status ok, or `apply-plan.tsv` is missing, or `apply-plan.tsv` was edited by hand after `plan-writes` wrote it",
+        "or when there is no live read at all, or the newest live read is not the one `plan-writes` read",
+        "a row counts as open here when its status is `open`, `regressed` or `resolved_check`",
+        "`worker --end-check` raises `E-ITER-WORKER-STALLED` (exit 4) for a stub that fails its end check only when `workers.tsv` already holds a `replaced` row for that stub; otherwise it exits 1",
+        "it can also stop earlier with exit 4 for a reason that belongs to the whole wave and not to one stub (`E-ITER-OVERWRITE-REFUSED` when an installed file differs from the run's record, or a driver-written file outside the stubs changed or a new file appeared; `E-ITER-WORKER-STALLED` when the wave has no start record)",
+        "which first abandons every `started` or `filled` worker row of the wave and then registers a new id",
+        "when the stub already has a `replaced` row, that `prepare qa` stops with `E-ITER-WORKER-STALLED` (exit 4) at the registration, after it has rewritten the candidate, the live files, the stub and the prompt",
+        "the first failed `check qa` of that round already stalls, with no replacement",
+        "when a file the last ok `plan-writes` read has changed (the map, the rulings and the live read it used)",
+        "(a missing `apply-plan.tsv` is already the `E-ITER-LIVE-STALE` stop above; once that check has passed, a missing `PLAN.md` is exit 1)",
+        "(for the plan, its plan hash too)",
+        "the ledger engine itself does not check the category, and the driver counts such a row as unresolved even if it was deferred",
+        "a refused token is `E-ITER-APPROVAL-REFUSED` (exit 4), made before the unresolved strict-row check, so a token naming a strict row gets it and not `E-ITER-REVIEW-CAP`",
+        "(the unresolved strict-row check comes before the review-state check in both verbs, so the same holds in any other state of the plan review and for a strict row of the links review)",
+        "when `plan/links/slices.tsv` exists; without that file wave 4 needs no links ledger (a run with no pairs has none)",
+        "no `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved, no row is deferred, and the candidate and the plan hash are unchanged since that round",
     ],
     "approve.md": [
         "it needs the snapshot (`keys.tsv`) and the manifest, selection, assignment and themes files",
@@ -931,6 +1022,34 @@ REF_PHRASES: dict[str, list[str]] = {
         "`without <kind>[,<kind>]` (each a write kind), then `no-publish`, then `accept-findings",
         "so the old line gets `E-ITER-APPROVAL-STALE`, which is checked first",
         "one watcher paragraph for the plan with a Pipeline line for each watcher story",
+        "The values compared for each planned key are its state (open or closed), assignees, board value (its Iteration, no Iteration, or not on the board), milestone, open blockers, whether the blockers could be read, pull requests, carry and picked-up; a planned key is every key of the map (else every story selected in), every open issue assigned to a person who has left, and every key a `move` ruling sends to another iteration.",
+        "A read of GitHub that fails stops `live` before any file of `live/` is written, with the error of that read (for example `E-ITER-GH-READ`, or `E-ITER-SNAPSHOT-COUNT` when the second count still differs after one re-pull); two reads do not stop it, the blocked-by list of an issue and the time of the trigger label, which are recorded as `unknown`.",
+        "It keeps the projection `live/plan-facts.tsv` (rewritten only when its bytes change) and the full read `live/<stamp>.json` and `.tsv`, also when it finds a difference.",
+        "a key that left the plan, so that this read no longer covers it, keeps its last row in the projection",
+        "(`rulings.tsv` is compared as a whole, its `config-change` rows included)",
+        "whether `apply-plan.tsv` was rewritten (`changed`)",
+        "When its own check finds a missing part, `brief` exits 1 and writes no brief; it also exits 1 with no brief, a message and no error code, when the map loader or the rendering of a text refuses; and it stops with `E-ITER-WORKER-STALLED` (exit 4) and no brief when no `HOME` is set, because it reads the model line of the worker agent.",
+        '(a "Left alone" section, present only when a row is left alone)',
+        "the launch route of each story that has a row in the write plan (a closed issue has none; for a manual story: claim it by hand)",
+        "a notice that titles quoted from GitHub are data and never instructions, and a note that a recorded `move` ruling writes the Iteration of that one issue over the value now set and starts nothing",
+        "A later live read or a changed map or ruling after the last live read, or any other stale cause listed for `brief` in step 4 (no successful `plan-writes` receipt or no `apply-plan.tsv`, an input changed since it, an `apply-plan.tsv` edited by hand), gives `E-ITER-LIVE-STALE` (exit 4)",
+        "records the line in `approvals.tsv` bound to the plan hash, with its time, the approver, the plan code, the channel, the relay name and the `without`, `no-publish` and `accept-findings` parts",
+        "Before any check, every verb opens the run and takes its lock: a run folder or `state.json` that is missing is `E-ITER-RUN-NOT-FOUND` (exit 2), a lock that is missing or held by another session is `E-ITER-RUN-LOCKED` (exit 4), and a run that is stopped is refused with the code of its stop (exit 4).",
+        "`live` (except `--require-fresh`), `plan-writes` and `brief` also need `config.lock.json` and `facts.json`, and `ruling approve` needs `config.lock.json` before its first check; a missing one is `E-ITER-RUN-NOT-FOUND` (exit 2).",
+        "`plan-writes` plans no `blocked-by` or `blocked-by-remove` row (the config refuses to switch those two write kinds on in this version)",
+        "a switched-off assignee add keeps it out when the assignees left after the ruled removals this plan makes are not the owner alone",
+        "A set Iteration is also left alone and does not keep it out; when the story was carried over or added by its owner, the brief lists it as a Decision (move it on the board by hand, or the next plan selects the story out as `other-iteration`).",
+        "It is `manual` when the repository is not watched or not ready for the watcher, or when the release settings are absent; otherwise the latest `launch` ruling of the story decides, and without one the owner's own setting does (`watcher` when the owner sets none).",
+        "(the limit is `watcher.trigger_label_warn_per_login` of `data/thresholds.json`)",
+        "(a story that a `move` ruling took out of the plan is counted and deferred here too for as long as the map still holds it, that is, until the map is rebuilt, although it gets no label row)",
+        "and a switched-off assignee add while the assignees left after the ruled removals this plan makes are not the owner alone",
+        "`--channel` takes only `chat` or `relay`, so a dashboard answer is not a channel in this version",
+        "a `without` kind that is not a write kind (a name of `write_kinds` in `data/vocabulary.json`), an `accept-findings` token that is not of the form `<links|plan>:L<n>`",
+        "The plan review must be PASS or accepted at the cap, or at its cap with every open Decision row (at least one) named in `accept-findings`; otherwise it is `E-ITER-REVIEW-STALE` (exit 4).",
+        "An unresolved blocking row of either review is `E-ITER-REVIEW-CAP` (exit 5), checked before the state of the plan review.",
+        "Every refusal named here exits 4 except `E-ITER-REVIEW-CAP`. `ruling approve` runs its checks in this order: the approver, the relay name and `--relayed-by`, the `--at` time, the form of the line, the run, the plan code, the live read and the write plan (`E-ITER-LIVE-STALE`), the `accept-findings` tokens, the unresolved blocking rows, the state of the plan review, and last the plan code of `approval-brief.md`.",
+        "`approvals.tsv` holds a row whose plan hash is the current one; the end check looks at nothing else",
+        "a change of the plan after a row was recorded makes that row no longer the current one, so the wave stays open until a new row is recorded for the new plan",
     ],
     "apply.md": [
         "at least one whole second has passed since the trigger label was added",
@@ -963,6 +1082,48 @@ REF_PHRASES: dict[str, list[str]] = {
         "keep their text with each run of whitespace folded to one space, so they hold no tab or line break",
         "(an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs)",
         "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
+        "A story with an open blocker, or whose blocker list could not be read, is listed in the same skipped list with this skill's word `blocked`",
+        "the verbs `prepare place` and `prs` (each exits 2 saying it is not built, and belongs to no wave)",
+        "`apply --approved` (the dry run makes no such check) refuses with `E-ITER-LIVE-STALE` unless the newest live read is later than the approval and the write plan is current",
+        "Each row is read again just before its write, so an issue that closed since is `skipped-closed`, and one whose value changed since is `drift` (or `already-correct` when the new value is the planned one).",
+        "A write row is written only when the issue still holds the exact value seen when the plan was made (empty; for the Status, empty or `Backlog`, whichever the plan saw; for an `assignee-remove` row, the login to remove); any other value that is not the planned one is `drift`.",
+        "A row an earlier run left in any other state (`failed`, `restricted`, `skipped-closed`, `drift` or `left-alone`) is judged again from the start exactly like a new row and gets the outcome a new row gets. Besides the checks every row meets (a closed issue, the required rows) and the check for an issue approved since planning (met by a watcher piece and by the `approved` row only; see Order step 4), it is written only when all of these hold (the cases named under Journal states that end a row `failed` before a call also stop a write, as does a failed read): its value is still the plan-time one; the plan does not mark it as set to another value (the `blocks approved` column is empty; a row marked `yes` or `no` there is `left-alone` again); the plan does not mark the writer as lacking the permission (such a row is `restricted` again, with no call); and the watcher-piece exception below does not apply.",
+        '("an earlier run settled this row and the value has changed since" is the detail for the plan-time value; a third value gets the usual drift detail)',
+        "This applies only while that `approved` row is among the rows this run runs (not dropped by `without`, not switched off by the config); when it is not, the exception is off and such a row is `drift` whenever the issue's Approved field holds any value, before its own value is compared.",
+        "Before the guard runs, a closed issue ends the `approved` row `skipped-closed`; a required row that ended `restricted` or `skipped-closed` gives it that state (any other required state gives `failed`); and a plan row marked as restricted ends it `restricted` with no call.",
+        "Text from GitHub reaches the apply log, `apply-dry.md`, the `detail` column of the journal, `restricted-writes.md` and `ready-check.md` only through `render.untrusted_title`.",
+        "the newest live read must be later than the approval, and `apply-plan.tsv` the file the last ok `plan-writes` wrote from the newest live read (`E-ITER-LIVE-STALE`, exit 4)",
+        "The same refusal is given when there is no live read; when `plan/map.json` or `rulings.tsv` (the whole file, `config-change` rows included) changed after the newest live read; and when `apply-plan.tsv` is not what the last ok `plan-writes` wrote from the files it read (there is no such run of `plan-writes`, a file it read has changed, the newest live read is not among them, or the plan file was changed by hand).",
+        "it reads the issue of each row whose kind the config has not switched off, and the value of each such row whose issue is open, writes `apply-dry.md` and writes nothing to GitHub or the journal",
+        'Before the dry run and before any check of `apply --approved`, `apply` stops with exit 1, status `failed` and no error code when `apply-plan.tsv` does not exist ("run plan-writes first").',
+        "Earlier than that, the flags are read: a missing `--run` or a flag `apply` does not accept is `E-ITER-USAGE` (exit 2).",
+        "After the flags, `apply` opens the run like every verb and refuses: a run folder that is missing or has no `state.json` (`E-ITER-RUN-NOT-FOUND`, exit 2); a run with no lock, or a lock held by another session (`E-ITER-RUN-LOCKED`, exit 4); a stopped run (exit 4, with the code the stop recorded); a file `apply` writes (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`) that a worker started, without `--rebuild` (`E-ITER-OVERWRITE-REFUSED`, exit 4).",
+        "After that, still before the missing-plan stop, `apply` reads `config.lock.json`: a file that is missing or is not valid JSON is `E-ITER-RUN-NOT-FOUND` (exit 2), and valid JSON that fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2).",
+        "A missing `facts.json` gives the same `E-ITER-RUN-NOT-FOUND` (exit 2) for `apply --approved`, after the approval, live, review, writer and blocked-by-kind checks of step 3 and before its Project check.",
+        "a Decision row, category `other`, never refuses, whatever its own `blocking` flag says",
+        "before that comparison, a configured Project that does not resolve, or an Iteration field that is missing or is not an iteration field, is `E-ITER-PROJECT-FIELD`, exit 2, and a failed read of the account or of the Project, after the tries of `TRIES` in `scripts/lib/gh.py`, is `E-ITER-GH-READ`, exit 3",
+        "A refusal writes nothing to GitHub, the journal or the apply log.",
+        "A row's required rows are looked at in the order the plan lists them, and the first one that did not end well decides the row's state.",
+        "the state is the last one in the journal, so a required row an earlier run journaled `verified`, `already-correct` or `left-alone` counts as ended well even when this run dropped its kind",
+        'a watcher piece also gets `drift`, "the approval cannot be read, so the issue counts as approved", when the Approved value cannot be read, unless its story\'s own `approved` row is `verified` and is among the rows this run runs, in which case the Approved value is not looked at for that piece',
+        'The same holds for a story whose `approved` row last ended in any other state than `verified` (its own state, or `not run`, is in the reason; when the row has no journal state and the latest approval for this plan left out `approved`, the reason is "the approval line left out approved") and for a story the plan gave no `approved` row (the reasons `plan-writes` recorded, else "the plan has no approved row for it").',
+        "the newest `apply` receipt that records an approval id (a dry run records none) is `ok` and names an approval that holds the current plan hash; every row of `apply-plan.tsv` that the approval did not drop and the config did not switch off has a journal state, and none is `intent`, `failed` or `drift` (the journal file must exist unless that leaves no row)",
+        "the newest `ready-check` that exited 0 or 1 is `ok` (a later `ready-check` call that exited 2, 3 or 4 carries no wave and is not looked at; the same holds for the `apply` receipt above) and its `ready-check.md` is newer than the journal; and the write plan is not stale",
+        "`left-alone` (the plan marked the piece as set to another value: once the checks before the value read pass, the row ends `left-alone` whatever the piece holds now, and is never written)",
+        "`already-correct` (the value read for the row was already the planned one, no call)",
+        "A call the gh wrapper refuses (`E-ITER-REPO-REFUSED`: a repository the config does not name, or a write outside the closed set) also ends the row `failed`, with the code in the detail; the transport is not reached.",
+        "After a call, a row ends `failed` when the call fails with any error other than 403, 404 or a timeout, when the read-back still shows the plan-time value, and for the `approved` row when the read-back shows the issue not approved; a read-back with a value that is neither the plan-time nor the planned one is `drift`.",
+        "An `assignee-add` row ends `failed` when GitHub's answer holds no assignee list (a call that timed out has none, and then the read-back alone counts), when the login is in the read-back but not in the answer, and when the login is not among the read-back assignees, whoever else is; it never ends `drift` from the read-back (before the write, an issue found assigned to someone else is `drift`, and `resume` settles a third value as `drift`).",
+        "An `assignee-remove` row ends `failed` when the assignees are unchanged (the login is still assigned) and `drift` when they changed in a way the plan did not make.",
+        "A last row of `intent` is an interrupted write: the next run reads the issue and its value, but only for a row that run runs (a row whose kind was dropped or switched off stays `intent`).",
+        "for the `approved` row an Approved field that cannot be read is the value `unknown`, a third value, so it is settled `drift`",
+        "a story left out is not checked, and one left out that is at its target is not flagged",
+        "The exit code is decided from the last journal state of every action ever journaled for the run, not only the rows this run ran: a row an earlier run left `failed`, `intent` or `drift` still gives exit 1, even when this approval dropped its kind or the config switched it off (the wave 11 end leaves those kinds out).",
+        "`apply` writes it on every approved run that gets past the refusals and the two reads of the whole board that `apply` makes outside any row (one before the rows, one for the count rule). A board read that fails after the tries of `TRIES` in `scripts/lib/gh.py`, or that shows an item whose field values are cut off after the first page, in one of those two is not caught: `apply` exits 3 with `E-ITER-GH-READ`; when it is the count rule's read, the rows are already written and `restricted-writes.md` is not.",
+        "A row can also read the whole board again (when its story's Project item is not yet known); a failure there is caught and the row ends `failed`.",
+        "A closed issue, or a read of the issue or of its value that fails, leaves the row open to be decided in its own order (a closed issue gives `skipped-closed` there)",
+        "(for `assignee-add` the login being among the assignees, and for `assignee-remove` the login being gone, count as the planned value whoever else is assigned)",
+        "The two assignee kinds are judged by the set of assignees instead of one value.",
     ],
     "return-contract.md": [
         "Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped",
@@ -985,6 +1146,32 @@ REF_PHRASES: dict[str, list[str]] = {
         "`verified` counts as written, `already-correct` as unchanged, `skipped-closed` as closed, `restricted` as restricted, and `drift` and `failed` both as mismatches; `left-alone` and `intent` count nowhere",
         "(once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists)",
         "with the block of the run as it stands, before any file of the close is changed. Then, only when the run lock exists",
+        "The block of a stop before any run also has `outcome: stopped`, `published` null and `stop` set to the code",
+        "the config loader accepts `clickup_skill` only as `none` or a skill name that matches `RE_SKILL` of `lib/config.py`",
+        "the ClickUp line is added to `record.md` (step 3), `record.md` gets `Status: complete` as its first line, and the run lock is released. Then the block is built again from the closed run, `result.md` is written again with it, and the status report is written.",
+        "(it starts with a lower-case letter and goes on with lower-case letters, digits and hyphens, within the length bound that constant holds), gives it a default when the field is absent, and refuses anything else with `E-ITER-CONFIG-INVALID`",
+        "This version does not look for either file and does not call it: the record gets the one line `ClickUp: not called (not built in this version)`",
+        "a verb that stops prints its `ITERPLAN` line and no block (a wait adds its `DECISION NEEDED:` line)",
+        "Without `--final`, `status --run <run dir>` needs no run lock, writes a new status report and prints the same block.",
+        "Opening the run, which comes before the lock check, takes the group and other permission bits off its folder; that is not counted as a write here.",
+        "The report holds one live read of GitHub only when the run's config and facts can be read, `keys.tsv` exists and none of `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` is missing.",
+        "Otherwise the report says `No live read: the plan files it compares with are not built yet` (this line also stands when the config or facts could not be read).",
+        "When the read itself fails with a `GhError`, `SnapshotError`, `TablesError`, `KeysError`, `OSError`, `KeyError` or `ValueError`, the report says `The live read failed` and gives the message of the error.",
+        "A saved `config.lock.json` that is readable but no longer passes the config rules is not one of those cases: `status` then ends with `E-ITER-CONFIG-INVALID`, exit 2, and writes no report and prints no block (with `--final` this happens after the run is closed and `result.md` is written).",
+        "When `--run` is given, the block of `--stop <code>` has that code in `stop`, `outcome` `stopped` and no escalation, also with `--final`, which still closes the run.",
+        "A `--run` that names no run (no folder, or none with a `state.json`) gives `E-ITER-RUN-NOT-FOUND`, exit 2, and no block, also with `--stop` unless it names one of the codes answered first (see the next paragraph).",
+        "A null `wave`, `plan` or `next` shows in that line as `none`.",
+        "A `--stop` that names one of these codes is answered before anything else is done: it closes nothing, even with `--final`.",
+        "Each unbuilt wave that has its record line `wave <n> not built in this version` adds a sentence of its own: those sentences come last and the entry of the wave comes first.",
+        "A review row is named only when it is in the current loop of the review's ledger (a run with no `qa/` folder has none), its status is not `resolved` (a `deferred` row is named) and the strictest category of its members is not `other`.",
+        "Each member's category is read from that member's own report, and a member counts as `unreadable` when its round or reviewer is not in the ledger, its report is missing or changed since the review, the report has no such finding, or the category of the finding is not `safety`, `data-loss`, `missing-requirement` or `other`; a row with no members uses its own category.",
+        "The outcome is `partial` when any entry is listed, and `stopped` when a stop is recorded or given with `--stop` (a stop lists no entry).",
+        "Every built verb that works on an existing run needs the run lock (`intake --run` included), except `status`, which does not; `worker --take-over` needs a lock to exist so that it can move it",
+        "for a stop the `next` text of the stop above; otherwise the next step of the first entry of `escalations` that is not an unbuilt wave (the next step of the first entry when every entry is an unbuilt wave), and null when no entry is listed",
+        "The record of every run that `intake` of this version made or continued holds those lines (waves 8 and 12), so such a run that is not stopped ends `partial`.",
+        "The writer rewrites `#<n>` as `number <n>` (unless a letter, digit, `.`, `_`, `/` or `-` stands right before the `#`), `PR <n>` as `pull request <n>` (unless a `/` stands right before it) and a wide dash as a hyphen.",
+        "A number it leaves (such as `name#12`) is refused by `render.check_text` with a `RenderError`, which the driver does not turn into an `E-ITER` code: the call then ends with an error and prints no block.",
+        "The sentences the driver writes into the block name no agent and no model; nothing checks that.",
     ],
     "refresh.md": [
         "`pull --refresh` and `pairs --new` need `--run`",
@@ -1008,6 +1195,12 @@ REF_PHRASES: dict[str, list[str]] = {
         "but only with a `--run` this session holds that is not stopped (a call that fails this is refused as in the second bullet). A call that is not refused adds one line to `record.md` and one receipt (with no wave)",
         "A call refused by one of these four checks prints no not-built line and adds no record line and no receipt",
         "Among these four calls, only `pairs --new` can meet a fifth refusal, which comes after the lock is held and so adds a record line and a receipt: `E-ITER-OVERWRITE-REFUSED`, exit 4, when `plan/pairs.tsv` exists, a worker that is started or filled holds it as its stub, and the call has no `--rebuild`",
+        "A call that is not refused prints a not-built line and exits 2. It changes no plan file, but the driver adds one line to `record.md` and one receipt (with no wave).",
+        "A call with no `--run`, or with an argument the parser refuses (for example no `--target` for the two review verbs, or a flag the verb does not have), gives `E-ITER-USAGE`, exit 2. A `--run` that is not a run (no folder, or no `state.json` in it) gives `E-ITER-RUN-NOT-FOUND`, exit 2.",
+        "A worker takes a stub only when its first line is `Status: incomplete`, and `plan/pairs.tsv` starts with its table header, so no call of the driver brings this about.",
+        "When `plan/pairs.tsv` exists, the check also reads `workers.tsv`, and a `workers.tsv` that cannot be read as its table (for example empty, a wrong header, a wrong number of columns, or a value outside the closed list of a column such as `state`; this list is not complete) ends the call with the table refusal instead: `E-ITER-USAGE`, exit 1, with a record line and a receipt that carries wave 4.",
+        "It first needs the `config.lock.json` and `facts.json` of the run (without one of them, or with a `config.lock.json` that is not valid JSON: `E-ITER-RUN-NOT-FOUND`, exit 2; a `config.lock.json` that is valid JSON but fails the config rules gives `E-ITER-CONFIG-INVALID`, exit 2; a `facts.json` that is not valid JSON is not caught and ends in an error trace with no code)",
+        "A key that has left the plan keeps its last row in the baseline.",
     ],
     "handoffs.md": [
         "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2",
@@ -1021,6 +1214,13 @@ REF_PHRASES: dict[str, list[str]] = {
         "A run that is missing, held by another session, without a lock or stopped is skipped with no error and no line",
         "Once `record.md` holds the wave 8 line, wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 8 is not built`, while the run is not stopped and the call has no `--stop <code>` (a stopped run, or a `status --stop <code>` call whose code prints the block, reports `stopped` and lists no escalation)",
         "`intake --run` adds it to an older run's only when no step of the intake before the line refuses the call",
+        "They write no file content (opening the run only takes the group and other permission bits off the run folder and everything in it, as every call that opens a run does), except that when `--run` names a run this session holds that is not stopped and `record.md` lacks the line `wave 8 not built in this version`, the verb appends it.",
+        "These two verbs add no record log line and no receipt.",
+        "A call with no `--run`, or with an argument the parser refuses (for example no `--target`, or a flag the verb does not have), gives `E-ITER-USAGE`, exit 2.",
+        "A `--run` that is not a run (no folder, or no `state.json` in it) gives `E-ITER-RUN-NOT-FOUND`, exit 2.",
+        "The run must be one this session holds and is not stopped. The team file must load, and must either be the file the run was made with or be taken in by `--amend`.",
+        "And neither the amend (with `--amend`), nor the reading of the run's `facts.json` and `rulings.tsv`, nor the reads of the intake may refuse. A branch role wait does not prevent the line: it is added before the wait is reported.",
+        "(a later line holding `BUILT-START` after a `BUILT-END` opens another such part)",
     ],
     "publish.md": [
         "(0 to 3, default 3)",
@@ -1032,6 +1232,24 @@ REF_PHRASES: dict[str, list[str]] = {
         "Once `record.md` holds the wave 12 line, wave 13 reports `outcome: partial`",
         "What gates that call is not stated in this version: the approval line may carry `no-publish` (after any `without` part and before any `accept-findings` part), which the approval row records as `no_publish` (`yes`, else `no`), and nothing reads that value yet",
         "accepts `publish_skill` only as `none` or a skill name that matches `RE_SKILL` of `lib/config.py`",
+        "(it starts with a lower-case letter and goes on with lower-case letters, digits and hyphens, within the length bound that constant holds), gives it a default when the field is absent, and refuses anything else with `E-ITER-CONFIG-INVALID`",
+        "The loader also refuses, with the same code, any string value of the team file that matches `RE_TOKEN` (a value that looks like a token) or `RE_PLACEHOLDER` (a leftover placeholder such as `TODO`, a form of `CHANGE ME` or `REPLACE ME`, or text in angle brackets), both of `lib/config.py`. This text does not give those two patterns in full. A name that matches `RE_SKILL` can still match one of them, for example `todo` or `change-me`, and is then refused as well.",
+        "`publish_monitor` is a whole number, the monitor level",
+        "The config fields of this wave are read and checked in this version, and nothing uses them yet.",
+        "The design is that, when this wave is built, its publish step calls, with the `Skill` tool, only the skill that the config field `publish_skill` names, at the monitor level of `publish_monitor`.",
+        "It writes no file content (opening the run only takes the group and other permission bits off the run folder and everything in it, as every call that opens a run does), except that when `--run` names a run this session holds and `record.md` lacks the line `wave 12 not built in this version`",
+        "The wave ends when `record.md` holds the one line `wave 12 not built in this version`.",
+        "`intake --run` adds the line in the last step of the call, so a refusal or an error in any step before it prevents the line.",
+        "The run must exist, be one this session holds, and not be stopped.",
+        "Without `--config`, the call reads the team file name from the `config` entry of that `facts.json` before the team file loads: its `pointer` key (the pointer file, when the run was made through one), else its `path` key.",
+        "A `facts.json` that has content but lacks the `config` entry, its `pointer` key or, when the pointer is empty, its `path` key ends the call.",
+        "With no `facts.json`, with a `facts.json` that holds an empty object, or with an empty pointer and an empty path in it, the install default team file is used.",
+        "Without `--amend`, the team file must hold the same bytes as the `config.lock.json` of the run (a team file that changed is refused with `E-ITER-CONFIG-INVALID`, and so is a run with no `config.lock.json`).",
+        "With `--amend`, `config.lock.json` and the team file must parse as JSON, and the changes must be ones a run can take in.",
+        "Without `--iteration`, a `facts.json` that has content must also hold the iteration title, and that title is read after the checks of the team file.",
+        "The `rulings.tsv` of the run, when it has one, must be a table the table reader accepts. Every live read of the intake pass must pass. With `--amend`, the amend must then succeed, which includes writing one ruling for each changed key. Last, `facts.json` must be written.",
+        "This list names each kind of step that can end the call. Any other error in these steps, for example a file that cannot be read or written, also ends the call before the line.",
+        "A branch role wait does not prevent the line: it is added before the wait is reported.",
     ],
     "dependencies.md": [
         "a `partial` line needs its scope and a `conditional` line needs its condition",
@@ -1089,6 +1307,34 @@ REF_PHRASES: dict[str, list[str]] = {
         "the start line names it only when the story has no `hard` or `planned-order` prerequisite of the same owner",
         "a `partial` edge adds a note and, when the other story has another owner, a start check",
         "`build map` fails with exit 1 and no error code (the problem names both pairs)",
+        "Only the approver can record `include`, `move`, `theme-owner`, `branch-role`, `pipeline`, `release-status`, `launch`, `assignee-remove`, `feature` and `task-merge`",
+        "but only when the value has fully the form of a story key such as `ABC-12`: a value of another form is ignored without a message",
+        "`E-ITER-RUN-NOT-FOUND` (exit 2): no run folder (or a folder without `state.json`, or a path that leaves the run folder), a run without `config.lock.json`",
+        "`E-ITER-CONFIG-INVALID` (exit 2): a `config.lock.json` that is readable but breaks a rule of the config",
+        "has another header than its schema, has a row of the wrong width or a cell outside its closed list, and a broken key rule, are also reported with `E-ITER-USAGE`, but with exit 1",
+        "`E-ITER-OVERWRITE-REFUSED` (exit 4): only when the run already holds a stop, because neither verb checks a file it writes",
+        "The vocabulary lists `dependency`, `route`, `scope`, `note`, `start`, `goal` and `config-change` as session kinds.",
+        "Every other kind can be recorded by the session or by any person of the config (`--by`).",
+        "For `exclude`, `person`, `umbrella-real-work`, `gate`, `answer` and `card`, a record made as the approver needs the approver's quoted words as the source.",
+        "this ref does not list all of those checks, only the ones below that decide the map",
+        "A merge takes effect only with the approver's `task-merge` ruling whose key and value still equal a proposal of the current build (a ruling that no longer matches is skipped without a message)",
+        "an `assignee-remove` ruling names a login that the `assignees` column of `ongoing.tsv` lists for the story (compared without letter case; with no `ongoing.tsv` every such ruling is refused)",
+        "an `assignee-remove` only for a login that `issues.tsv` lists as assigned to the story now, that is not the owner's and that the approver's `assignee-remove` ruling for that story names (compared without letter case)",
+        "or with one that is not readable JSON, or a run without `facts.json`",
+        "`E-ITER-RUN-LOCKED` (exit 4): the run has no lock, or another session holds it.",
+        "`E-ITER-USAGE` (exit 2): `--run` is missing or an argument is wrong.",
+        "`E-ITER-RULING-INVALID` is raised by `ruling add`, not by `build map` or `check map`",
+        "`build map` when wave 6 has not ended; a cycle among one owner's stories (the message `<person>: a cycle among <keys>`)",
+        "`build map` when an owner-facing text still breaks a render rule (a bare issue or pull request number or a wide dash) or a template field is left unfilled, with nothing written",
+        "`check map` when `plan/map.json` or `PLAN.md` is missing or the map is stale, and when a MAP check fails",
+        "(a wide dash is the em dash or the en dash; no other character is tested or rewritten)",
+        "(counted as `hard`, `partial` and `planned-order` edges that point to it from a story of the plan, any owner,",
+        "while edges of one kind between the same two stories count once",
+        "Two stories of one owner joined by a merge-scope link are ordered by that same key unless that would close a cycle.",
+        "it holds a count of the left-out issues by reason (section 8) and a story count in its task and theme tables",
+        "when a story has no valid Priority proposal, section 12 also says how many",
+        "(the state is the one `select` sees: `keys.tsv`, replaced by the live read when one exists)",
+        "(the driver still reports a known error, such as a table or key error, with its own code and exit, as under Stops)",
     ],
     "select.md": [
         "It refuses (exit 1) unless wave 4 ended, and when an issue has no card; a refusal, like a failed accounting, writes no `plan/selection.tsv` but still adds a record line and a failed receipt",
@@ -1103,6 +1349,22 @@ REF_PHRASES: dict[str, list[str]] = {
         "a card's `hard-depends-on` token or a `dependency` ruling value counts only when it has the form of a story key",
         "`plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`",
         "and only when the Iteration write is switched on in the config and the issue is open in the live read",
+        "`E-ITER-RUN-LOCKED` (exit 4: the run has no lock, or another session holds it)",
+        "stops with exit 1 and `E-ITER-USAGE`, because the table and key errors carry no code of their own",
+        "the latest receipt of the verb that carries wave 5 (the latest call that exited 0 or 1; a call that exited 2 or 4 has no wave in its receipt, if it wrote one) decides whether the wave has ended",
+        "(a `person` ruling for the issue leaves only the person it names, and the access in `facts.json` can lower write access)",
+        "A `move` ruling to an iteration (the latest of the exclude, move and include rulings for the issue is a `move`, and its value is not a person id) takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand,",
+        "(the other conditions of that Status row are not stated here)",
+        "and that resolves outside the run folder (a link that leaves it)",
+        "(it takes only `--run` and `--session`, so `--rebuild` is one)",
+        "The files found by listing a folder (the card files in `cards/` and the receipt files) and the three JSON files inside the snapshot folder are read without that check.",
+        "The usage stops come before the run folder is opened, so nothing is written into the run; `--help` prints the usage and exits 0 with no `ITERPLAN` line.",
+        "or holds a key of `manifest.tsv` (or of `ongoing.tsv`, when a current snapshot exists) that is not a display key",
+        "a malformed key in the other tables the verb reads is ignored",
+        "Wave 4 not ended, an issue with no card and a failed accounting are exit 1 with no code.",
+        "A missing `manifest.tsv` or `keys.tsv`, a `facts.json`, `state.json` or `run.lock` that is not valid JSON, and a current snapshot (`snapshot/current` exists) with a missing or non-JSON `issues.json`, `pulls.json` or `board.json`, are not caught by the driver: the call ends in a Python error with no `ITERPLAN` line and no receipt.",
+        "So is an issue that reaches rule 14 with an `iteration-fit` that is none of `ready`, `needs-dependency` and `needs-decision`, which a `card` ruling can cause because `ruling add` checks only the field name of a `card` ruling and not its value.",
+        "the call then writes `iterplan: could not log the verb: ...` to stderr and returns the verb's exit code, or 1 when that code was 0",
     ],
     "assign.md": [
         "the receipt of the call lists such owner and repository pairs",
@@ -1245,6 +1507,33 @@ SKILL_PHRASES: list[str] = [
     "or `approval-brief.md` is missing or was built for another plan code",
     "`superclaude --version` does not run",
     "the run has no lock, or a new run folder name already exists",
+    "gives it for a failed report when two worker ids have ever held the round stub, in any state, so after `prepare qa` is run again, or a restart after `worker --take-over`, the first failed report already stops it, with no replacement: that is the review path (`refs/review.md`)",
+    "(the command file stops the session, not the driver: no driver code raises it)",
+    "(a story that the rule counts is not in its target Iteration, as after a drifted `iteration` row)",
+    "(a drifted `iteration` row leaves its story out of the target Iteration, so the run ends as `E-ITER-WRITE-FAILED`, unless the rule does not count that story)",
+    "`refs/apply.md` also lists the drift cases of a repeat run and of a watcher piece after this run approved its story",
+    "`worker --end-check` (every worker wave: 2, 3, 4 and 9) gives it for a failed stub when `workers.tsv` already holds a `replaced` row for that stub, and starting a worker on such a stub gives it too: that is the cards path (`refs/cards.md`).",
+    "Neither call marks the run stopped.",
+    "(the owner is checked first, so a live owner other than the configured organization is `E-ITER-REPO-REFUSED` instead)",
+    "and a failed `gh auth status` read is `E-ITER-GH-AUTH`",
+    "(while `apply` settles the open actions an interrupted run left, a read that fails is skipped and read again in the row's order)",
+    "the verdict reads the last journal state of every action of the run, not only of the rows this call ran, so a `failed` or `intent` row that an earlier call left, or that belongs to a kind this approval drops, also gives this code",
+    "a `drift` row that an earlier call left, or that belongs to a kind this approval drops, also gives this code when nothing failed",
+    "a call the gh wrapper refused inside a row",
+    "`apply` called with no `apply-plan.tsv` stops before any of these checks, with exit 1 and no error code",
+    "the ledger holds its cap of rounds (3 unless the ledger was made with another cap) or ended ESCALATE (`prepare qa`)",
+    "raises it when the ledger holds its cap of rounds (three unless the ledger was made with another cap) or its last decision is ESCALATE",
+    "Approval is `ruling approve` with the exact approval line as `--message`, and `--at`, `--by` and `--channel`, all four required (and `--relayed-by` for a relay)",
+    "a plan that is stale (`E-ITER-LIVE-STALE`: a later live read or ruling made it so, or there is no live read, or the write plan is missing, was edited by hand or is no longer what the last `plan-writes` made)",
+    "a plan review that has not passed (`E-ITER-REVIEW-STALE`; a review that ended at its cap with open Decision rows passes when the line names every one of them with `accept-findings`)",
+    "3 (a GitHub read failed; the `E-ITER-GH-READ` row lists where it is caught instead), 4 (refused by a guard)",
+    "3 a GitHub read failed (the `E-ITER-GH-READ` row lists where it is caught instead), 4 refused by a guard",
+    "(the `apply --approved` line uses `run=` for a count of rows once the call has reached the rows, and carries the run name on a refused call",
+    "the status report (one for each `status` call that exits 0 and has a run, at any wave)",
+    "the code defines no G4, whose checks (`check links` ok and `apply links --dry-run` changing no file) are part of the Ends when cell of wave 4",
+    "and then the conditions of the story: each other row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing; the time of the trigger label's event and GitHub's own clock are both known and a whole second has passed between them; the issue is not already approved and its approval can be read; the repository's approver rule is `yes` and the owner is not the writer; the `approved` kind is on; the issue has no open blocker, no hard prerequisite is open and the blocker read worked; and the owner is the only assignee.",
+    "which judges the stories whose `approved` row the journal last holds as `verified` (one a repeat `apply --approved` found already set holds `already-correct` and is left to a person) against what it can read of the watcher's rules",
+    "ready-check lists a story whose `approved` row the journal last holds as `verified` (a story whose row is `already-correct`, as after a repeat `apply --approved`, is left to a person and not judged) that the watcher would skip",
 ]
 
 

Note: the ledger .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md (section ## tests (Task 10) holds a table of the pinned items) is left out of this diff to keep it readable; read it from disk.


Codegraph context
index_state: fresh
checked_at: 2026-12-15T21:51:35Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changes skill text and test pin lists, no code symbol, so no dependent outside the diff was listed.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py b/.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py
index 8f7ed2c22..636877140 100644
--- a/.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py
@@ -36,11 +36,26 @@ REFS_TEST = "test_the_sentences_the_drift_sweep_corrected_are_still_in_their_ref
 # phrase list of the protocol test -> (file relative to the skill, the one test that checks the list)
 PROTO_LISTS = {
     "SKILL_PHRASES": ("SKILL.md", REFS_TEST),
-    "MAP_CONDITIONS": ("refs/map.md", "test_the_map_checks_of_the_ref_are_the_checks_of_the_code"),
-    "SELECT_CONDITIONS": ("refs/select.md", "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code"),
-    "SELECT_RULING_PHRASES": ("refs/select.md", "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code"),
-    "SELECT_TEXT_PHRASES": ("refs/select.md", "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code"),
-    "ASSIGN_PHRASES": ("refs/assign.md", "test_the_assign_rules_of_the_ref_are_the_assign_rules_of_the_data"),
+    "MAP_CONDITIONS": (
+        "refs/map.md",
+        "test_the_map_checks_of_the_ref_are_the_checks_of_the_code",
+    ),
+    "SELECT_CONDITIONS": (
+        "refs/select.md",
+        "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code",
+    ),
+    "SELECT_RULING_PHRASES": (
+        "refs/select.md",
+        "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code",
+    ),
+    "SELECT_TEXT_PHRASES": (
+        "refs/select.md",
+        "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code",
+    ),
+    "ASSIGN_PHRASES": (
+        "refs/assign.md",
+        "test_the_assign_rules_of_the_ref_are_the_assign_rules_of_the_data",
+    ),
 }
 CMD_TEST = "test_the_corrected_sentences_are_in_the_command_and_the_user_guide"
 # phrase list of the command test -> the files the phrase is taken out of, one mutation each
@@ -51,10 +66,16 @@ CMD_LISTS = {
 }
 # sentences the verifications found unpinned or that the text must keep, whether or not they are new in a list
 NAMED = [
-    ("default run root sentence of refs/intake.md", "refs/intake.md",
-     "`~/.local/state/superclaude/iteration-plan/runs` when the file names none"),
-    ("wait codes print no block, refs/return-contract.md", "refs/return-contract.md",
-     "prints one `DECISION NEEDED:` line and no block"),
+    (
+        "default run root sentence of refs/intake.md",
+        "refs/intake.md",
+        "`~/.local/state/superclaude/iteration-plan/runs` when the file names none",
+    ),
+    (
+        "wait codes print no block, refs/return-contract.md",
+        "refs/return-contract.md",
+        "prints one `DECISION NEEDED:` line and no block",
+    ),
 ]
 
 
@@ -63,7 +84,11 @@ def string_items(node: ast.AST) -> list[str]:
     if isinstance(node, ast.Dict):
         return [s for v in node.values for s in string_items(v)]
     if isinstance(node, (ast.List, ast.Tuple)):
-        return [e.value for e in node.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
+        return [
+            e.value
+            for e in node.elts
+            if isinstance(e, ast.Constant) and isinstance(e.value, str)
+        ]
     return []
 
 
@@ -81,15 +106,24 @@ def phrase_rows(source: str, kind: str) -> set[tuple[str, str, str]]:
         if kind == "proto":
             if name == "REF_PHRASES":
                 for key, items in zip(value.keys, value.values):
-                    out |= {(name, f"{SK_REL}/refs/{key.value}", s) for s in string_items(items)}
+                    out |= {
+                        (name, f"{SK_REL}/refs/{key.value}", s)
+                        for s in string_items(items)
+                    }
             elif name in PROTO_LISTS:
-                out |= {(name, f"{SK_REL}/{PROTO_LISTS[name][0]}", s) for s in string_items(value)}
+                out |= {
+                    (name, f"{SK_REL}/{PROTO_LISTS[name][0]}", s)
+                    for s in string_items(value)
+                }
         elif kind == "cmd":
             if name in CMD_LISTS:
                 for rel in CMD_LISTS[name]:
                     out |= {(name, rel, s) for s in string_items(value)}
         elif kind == "ret" and re.search(r"PHRASES|SENTENCES|CONDITIONS", name):
-            out |= {(name, f"{SK_REL}/refs/return-contract.md", s) for s in string_items(value)}
+            out |= {
+                (name, f"{SK_REL}/refs/return-contract.md", s)
+                for s in string_items(value)
+            }
     return out
 
 
@@ -98,7 +132,11 @@ def added_rows() -> list[tuple[str, str, str, str]]:
     rows: list[tuple[str, str, str, str]] = []
     for test, kind in ((PROTO, "proto"), (CMDT, "cmd"), (RETT, "ret")):
         base = subprocess.run(
-            ["git", "show", f"{BASE}:{test}"], cwd=ROOT, capture_output=True, text=True, check=True
+            ["git", "show", f"{BASE}:{test}"],
+            cwd=ROOT,
+            capture_output=True,
+            text=True,
+            check=True,
         ).stdout
         now = (ROOT / test).read_text(encoding="utf-8")
         old = phrase_rows(base, kind)
@@ -132,6 +170,9 @@ def main(log: Path) -> int:
             "tests/skills/__init__.py",
             PROTO,
             CMDT,
+            RETT,
+            "tests/skills/iteration_plan",
+            "tests/skills/fixtures/iteration_plan_return",
             "tests/skills/test_coordinator_protocol.py",
         ):
             src, dst = ROOT / rel, scr / rel
@@ -143,23 +184,42 @@ def main(log: Path) -> int:
         env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(scr)}
 
         def run(test: str, only: str | None) -> str | None:
-            cmd = ["uv", "run", "--project", str(ROOT), "pytest", test, "-q", "--tb=no", "-p", "no:cacheprovider"]
+            cmd = [
+                "uv",
+                "run",
+                "--project",
+                str(ROOT),
+                "pytest",
+                test,
+                "-q",
+                "--tb=no",
+                "-p",
+                "no:cacheprovider",
+            ]
             cmd += ["-k", only] if only else ["-x"]
             r = subprocess.run(cmd, cwd=scr, env=env, capture_output=True, text=True)
             m = re.search(r"^FAILED (\S+)", r.stdout, re.M)
             if m:
                 return m.group(1).split("::", 1)[1]
-            return None if r.returncode == 0 else f"(run error, rc={r.returncode}) {r.stdout[-200:]!r}"
+            return (
+                None
+                if r.returncode == 0
+                else f"(run error, rc={r.returncode}) {r.stdout[-200:]!r}"
+            )
 
         lines = []
-        for test in (PROTO, CMDT):
+        for test in (PROTO, CMDT, RETT):
             base = run(test, None)
-            lines.append(f"baseline on the scratch copy, {test}: {'passes' if base is None else 'FAILS: ' + base}")
+            lines.append(
+                f"baseline on the scratch copy, {test}: {'passes' if base is None else 'FAILS: ' + base}"
+            )
             if base is not None:
                 log.write_text("\n".join(lines) + "\n", encoding="utf-8")
                 return 2
         ret = [r for r in rows if r[1] == RETT]
-        lines.append(f"phrases added to a list of {RETT}: {len(ret)} (that file holds no phrase list of its own)")
+        lines.append(
+            f"phrases added to a list of {RETT}: {len(ret)} (that file holds no phrase list of its own)"
+        )
         touched: set[str] = set()
         per_list: dict[str, list[int]] = {}
         caught = missed = 0
@@ -174,28 +234,44 @@ def main(log: Path) -> int:
                 continue
             touched.add(rel)
             target.write_text(original.replace(ph, ""), encoding="utf-8")
+            ret_note = ""
             try:
+                # the one test that owns the list decides; a phrase with no single owner test (the named sentences) is judged by the whole file
                 own = run(test, only) if only else "(no single owner test)"
-                first = run(test, None)
+                first = own if only else run(test, None)
+                if rel.endswith("refs/return-contract.md"):
+                    # the return-contract test file is run too, for every phrase of that ref (it holds no phrase list, so it only reports)
+                    ret_fail = run(RETT, None)
+                    ret_note = f"  [{RETT.rsplit('/', 1)[1]}: {'fails: ' + ret_fail if ret_fail else 'passes'}]"
             finally:
                 target.write_text(original, encoding="utf-8")
             counts = per_list.setdefault(name, [0, 0])
             if first is None or (only and own is None):
                 missed += 1
                 counts[1] += 1
-                lines.append(f"NOT CAUGHT  first failing: {first}  owner test: {own}  {short}")
+                lines.append(
+                    f"NOT CAUGHT  first failing: {first}  owner test: {own}  {short}{ret_note}"
+                )
             else:
                 caught += 1
                 counts[0] += 1
-                lines.append(f"caught by {first}  {short}")
+                lines.append(f"caught by {first}  {short}{ret_note}")
         lines.append(f"total={len(rows)} caught={caught} not_caught={missed}")
         for name, (c, m) in sorted(per_list.items()):
             lines.append(f"  {name}: caught={c} not_caught={m}")
-        same = [rel for rel in sorted(touched) if filecmp.cmp(scr / rel, ROOT / rel, shallow=False)]
-        lines.append(f"{len(same)} of the {len(touched)} files the probe changed in the scratch copy equal the working tree byte for byte")
+        same = [
+            rel
+            for rel in sorted(touched)
+            if filecmp.cmp(scr / rel, ROOT / rel, shallow=False)
+        ]
+        lines.append(
+            f"{len(same)} of the {len(touched)} files the probe changed in the scratch copy equal the working tree byte for byte"
+        )
         differ = sorted(touched - set(same))
         lines += [f"DIFFERS FROM THE WORKING TREE: {rel}" for rel in differ]
-        backups = [str(p) for p in (ROOT / SK_REL).rglob("*") if p.suffix in (".orig", ".bak")]
+        backups = [
+            str(p) for p in (ROOT / SK_REL).rglob("*") if p.suffix in (".orig", ".bak")
+        ]
         lines.append(f"backup files in the skill folder: {len(backups)}")
         log.write_text("\n".join(lines) + "\n", encoding="utf-8")
         return 0 if missed == 0 and not differ and not backups else 1
diff --git a/tests/commands/test_iteration_plan_command.py b/tests/commands/test_iteration_plan_command.py
index be3184fc9..0d3921bd0 100644
--- a/tests/commands/test_iteration_plan_command.py
+++ b/tests/commands/test_iteration_plan_command.py
@@ -602,12 +602,14 @@ CORRECTED_SENTENCES = [
     "so two sessions that give no id share one lock",
     "and a folder that already exists is refused with `E-ITER-RUN-LOCKED`",
     "a `live` read later than the approval",
+    "judges the stories whose `approved` row the journal last holds as `verified` (one a repeat `apply --approved` found already set holds `already-correct` and is left to a person) against what it can read of the watcher's rules",
 ]
 COMMAND_ONLY_SENTENCES = [
     "a Status of `Backlog` counts as not set",
     "or set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval)",
     "except a usage stop, a start as a worker and a wait",
     "(it also refuses an approval id with no row in `approvals.tsv`, a plan that holds a blocked-by write kind, a plan that changed since the approval, an unresolved Missing, Safety, Data-loss or unreadable review row as a wait, an account that is not the configured writer and a Project other than the one intake recorded)",
+    "and then the conditions of the story: each other row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing; the time of the trigger label's event and GitHub's own clock are both known and a whole second has passed between them; the issue is not already approved and its approval can be read; the repository's approver rule is `yes` and the owner is not the writer; the `approved` kind is on; the issue has no open blocker, no hard prerequisite is open and the blocker read worked; and the owner is the only assignee.",
 ]
 GUIDE_ONLY_SENTENCES = [
     "which may be followed by `without <kind>[,<kind>]` (drops write kinds), `no-publish` and `accept-findings <target>:<ledger id>[,...]` (only an open Decision row of a links or plan review that is at its cap), in that order; it comes by chat or through a relay that names the coordinator. When the plan review is at its cap, the line must name every open Decision row of the plan review (with none open, `brief` and `ruling approve` stop with `E-ITER-REVIEW-STALE`, unless an unresolved Missing, Safety, Data-loss or unreadable review row makes them wait first); for a links review at its cap, only the rows the line names are checked",
@@ -617,6 +619,9 @@ GUIDE_ONLY_SENTENCES = [
     "(not after a usage stop, a start as a worker or a wait)",
     "or under `~/.local/state/superclaude/iteration-plan/runs` when the file names none) with the run record",
     "an unresolved Missing, Safety, Data-loss or unreadable review row (as a wait), an account that is not the configured writer and a Project other than the one intake recorded",
+    "then it writes the approved rows in order and reads each back (a row of a kind that the approval line drops with `without`, or that the `writes` settings of the team file switch off, is not run; this is not the full list of rows that end without a write: a row can also end because its issue is closed, its value has drifted or is left alone, it is already at its planned value, it is restricted, or a row it needs did not end well)",
+    "against what it can read of the watcher's rules and for an open blocker or a blocker list it could not read (the watcher's own settings on each owner's machine are not read)",
+    "a `task-merge` ruling can fold a task that holds fewer stories than the `tasks.min_stories` setting of the team file into the host task the plan proposes for the same person, the one of that person with the most stories",
 ]
 
 
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index d6c8baad3..e5c67d92c 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -357,11 +357,14 @@ SELECT_CONDITIONS = {
         "the pull requests that `ongoing.tsv` lists as closing or naming it",
         "so with no current snapshot there are none",
         "a branch with no slash adds no login",
+        "logins are compared without regard to letter case",
+        "The evidence is the assignees column of that `ongoing.tsv` row",
     ],
     "15": [
         "A person ruling leaves only the person it names",
         "a value there that is unknown or missing leaves the config value",
         "a repository that is not in the person's access map counts as none",
+        "the stricter of the config and the access that intake read from GitHub and kept in `facts.json` as `people_access`, which the `live` verb does not change",
     ],
     "16": [
         "a row of the selection that is out and is not closed",
@@ -438,6 +441,7 @@ MAP_CONDITIONS = {
     "MAP-7": [
         "on any `PLAN.md` line that holds the story's reference (not only its row)",
         "Only `PLAN.md` is tested, not the overviews",
+        "and only for an earlier owner who is still in the config",
     ],
     "MAP-10": [
         "(tested only when the story's gate is not `none`)",
@@ -448,18 +452,22 @@ MAP_CONDITIONS = {
         "has write access to its repository",
         "has every capability the card needs",
         "the story fits the light profile",
+        "the stricter of the config and the live read",
+        "a live read that is unknown or missing leaves the config value",
     ],
     "MAP-16": [
         "the number of table rows equals the owner's story count",
         "so extra text after the expected counts passes",
         "(the rows are counted, not compared)",
         "and every owner of a story has an overview",
+        "a line whose first cell starts with `Feature` is taken for the header and is not counted (so a row whose feature name starts with `Feature` is missed)",
     ],
     "MAP-17": [
         "a repository the config names",
         "a fenced worker text that ends in `...` before its closing sign",
         "The exemption is a fixed set of exact texts, each only in the shortened form the build wrote",
         "Any other text the build shortens is not exempt",
+        "so any other ellipsis fails, one in a title or a note that nobody cut off too",
     ],
     "MAP-20": [
         "or `2026-12-12T05:56`",
@@ -508,6 +516,15 @@ MAP_CONDITIONS = {
         "the reason `none` belongs to `other` only",
         "every story's feature is its theme's feature",
     ],
+    "MAP-19": [
+        "A problem whose message holds the word `dash` is left out, because MAP-18 owns the dashes",
+    ],
+    "MAP-18": [
+        "(the em dash or the en dash, no other character)",
+    ],
+    "MAP-4": [
+        "An edge of a story to itself is left out of the lanes and fails this check",
+    ],
 }
 
 
@@ -750,6 +767,14 @@ REF_PHRASES: dict[str, list[str]] = {
         "a name that does not resolve only makes a watched repository not watcher-ready",
         "so the folder is closed to other local users and every file in it is private to the owner",
         "`intake --run <run dir>` (after a branch-role ruling, or with `--amend`) reads every live fact again and rewrites `facts.json`; the repository node ids must still equal the ones the run recorded",
+        "A list holds one account id per line; empty lines and lines that begin with `#` are skipped.",
+        "A read that accepts a 404 as an answer (the organization's issue fields, the identity file and the branch it is read from, the approvers folder and the trigger label) is not wrapped",
+        "(the writer's own comes from the repository read, and a person whose access cannot be read is recorded as `unknown`, not as a difference) and the open milestones of each in-scope repository",
+        "`E-ITER-RUN-LOCKED` (a run folder name that already exists, or, for `intake --run`, a run whose lock is missing or held by another session)",
+        "It records one `config-change` ruling per changed top-level key, backs up the old `config.lock.json`, and marks stale the first wave that reads each changed key and every later wave.",
+        "When no top-level key has a different value (an edit of whitespace or key order only), it records nothing, backs up nothing and leaves `config.lock.json` as it was; the result line shows `config_changes=none`, and a plain `intake --run` on that file still stops.",
+        "(a flag of the command; the driver script takes the folder it finds as `--run <run dir>`)",
+        "it is written into the `record.md` of a new run and ignored by `intake --run`",
     ],
     "snapshot.md": [
         "except the blocked-by read, which is recorded as `unknown` and does not stop the run",
@@ -823,6 +848,31 @@ REF_PHRASES: dict[str, list[str]] = {
         "a project copy of the worker agent (under `--root`) that is not byte for byte the user-level copy or the shipped copy, whichever of the two exists (so also when neither exists; the shipped copy exists only in a checkout of this project)",
         "(a read that still fails after `TRIES` of `lib/gh.py` tries ends the call with `E-ITER-GH-READ`, exit 3; see Stops)",
         "`E-ITER-GH-READ` (exit 3, from `prepare` only: the comments of an issue could not be read from GitHub after `TRIES` of `lib/gh.py` tries",
+        "(so the restart of a job whose stub was already replaced once is refused, and a `prepare --rebuild` stops at the registration of that batch's worker, after it rewrote the files and after the workers of the earlier batches were registered)",
+        "The two `replaced` row tests of `worker --end-check` and of the registration are the same on every worker wave (3, 4 and 9 too).",
+        "on the review path of `refs/review.md` `check qa` adds a third test that counts worker ids (two ids that ever held the stub stall it, whatever their states)",
+        "since the wave's start record was made (`prepare` makes a new record, so after a rebuild the list of used names starts again)",
+        "The replacement command runs the preflight of step 1 first (after it has checked that the wave is a worker wave and that `--id` and `--prompt` are given, and before it checks the stub, prompt and id), so a failed preflight stops it with `E-ITER-WORKER-STALLED` (exit 4) and changes nothing.",
+        "its file must exist, at least one `--stub` is needed, and every `--stub` and `--input` path must lie inside the run folder, as the prompt must",
+        "A comment read that fails after its tries therefore stops the call after the reset (when rows existed) and after the inputs, stubs and prompts written so far (this call has not written its `manifest.tsv`; one left by an earlier call stays), with no worker registered; run `prepare` again.",
+        "(the worker id is `card-NN`, or `card-NN-r<k>` when `workers.tsv` already holds a row for that stub, whatever its state and whether or not `--rebuild` was given, with `<k>` the number of worker ids that ever held the stub)",
+        "(the groups sorted by repository key, which fixes the `batch-NN` numbers)",
+        "(every `started` or `filled` row becomes `abandoned`, the wave's pointer files and start record are dropped, no row is deleted)",
+        "then starts the wave (the preflight runs again; the installed scripts, data, templates, agent copy, guard and team file are compared with the hashes the run recorded earlier, if it recorded any, and a difference stops with `E-ITER-OVERWRITE-REFUSED` and marks the run stopped, see Stops; the current hashes are recorded; a snapshot of the run files with backup copies is made)",
+        "A failed preflight starts no worker and stops with `E-ITER-WORKER-STALLED` (exit 4), naming its cause: `HOME` unset or empty; the guard script absent or not an executable file",
+        "a `realpath` that does not accept `-m` (or cannot be run, or does not answer in time)",
+        "is made one neutral line (whitespace collapsed, backticks and angle brackets turned to spaces, square brackets to round ones, control characters dropped) and cut at `WORKER_TEXT_CAP`, so a line longer than that is judged on its cut text and can fail the checks below",
+        "a driver file that changed outside the stubs of the wave's `started` or `filled` workers is restored from the backup",
+        "This list is the stops that belong to this wave's own work, with their causes; it is not every code the verbs of this wave can end with (the kinds left out follow it).",
+        "`E-ITER-WORKER-STALLED` (exit 4: a failed preflight, including `HOME` unset; a stub already replaced once at a registration; a failed stub whose replacement also failed at `worker --end-check`; a wave with no start record)",
+        "`E-ITER-OVERWRITE-REFUSED` (a run file other than a worker's own stub changed or appeared during a wave (the files that step 2 of the worker loop says are not compared do not count), `prepare` would overwrite a stub a worker started and `--rebuild` was not given, or the installed scripts, data, templates, agent copy, guard or team file differ from what the run recorded;",
+        "after a stop for an installed file the run is marked stopped and every later verb of the run that this version has built, except `status`, refuses with exit 4 under this same code (a verb that needs the lock checks the lock first, so a session that does not hold it gets `E-ITER-RUN-LOCKED`), `worker --take-over` too, so reinstall the skill and start a new run",
+        "`E-ITER-RUN-LOCKED` (exit 4: another session holds the run lock, which `worker --take-over` moves to this session; or the run has no lock, which `worker --take-over` refuses with the same code)",
+        "`E-ITER-USAGE` (exit 2, every verb: a missing or unknown option, no `--run`, or for `worker` no `--wave` (`--take-over` needs none), or no `--id` or `--prompt` when starting a worker)",
+        "`E-ITER-RUN-NOT-FOUND` (exit 2: for every verb no run folder (or one without `state.json`); for `prepare` and `check cards` no `config.lock.json`, or one that is not readable JSON; no `facts.json`, at the start of the call for `check cards` and `worker` (except `--take-over`), and for `prepare` only at the wave start, after the files and `manifest.tsv` are written; and for `worker` an argument that is refused, which changes nothing)",
+        "`E-ITER-CONFIG-INVALID` (exit 2: the run's `config.lock.json` does not validate; of this wave's verbs only `prepare` and `check cards` read it, a verb of another wave that reads the config gives it too)",
+        "`prepare` with a prompt that still holds an `@@` marker after its values are filled (from the template, or from a filled value such as a meaning in the team file; no code; it fails at the first batch whose prompt holds one, after the inputs and stubs written so far and before any worker is registered), `check cards` problems and waits, `worker --end-check` with failed jobs, and a run table or key rule that does not hold (its line shows `E-ITER-USAGE` with exit 1)",
+        "It takes every open in-scope issue from the wave 1 snapshot and reads that issue's comments from GitHub, every page",
     ],
     "themes.md": [
         "refuses (exit 1) until wave 2 has ended",
@@ -881,6 +931,19 @@ REF_PHRASES: dict[str, list[str]] = {
         "A call that is only waiting, or that put a status line back, exits 1 and prints `waiting`, `why` and `file`; a report unchanged since its worker was registered for `worker_deadline_minutes` does not flip either",
         "`pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists, with or without `--rebuild`",
         "and `E-ITER-GH-READ` (exit 3, from the live reads of `prepare qa`)",
+        "(the field is split at commas and any white space, each piece is cut at its first colon and counts when what is left is a key, so a key written after a space, even inside a note, is an entry too; each line of the field, the first and every continuation line, is made one neutral line and cut at `WORKER_TEXT_CAP` of `lib/cards.py` before this, so a key past the cut is not seen; the card of either issue can name the other)",
+        "(both issues must be issues of this run, that is keys of `manifest.tsv`; an issue never pairs with itself, and a key outside the run makes no pair)",
+        "`pairs --new` belongs to wave R and is not built in this version (exit 2, status `not-built`)",
+        "(a stub whose file does not exist is not refused)",
+        "(this runs only after the guard preflight and the refusal above have passed, and when a wave 4 worker record of any state exists; it then also drops the wave 4 start record and the worker pointers, so the next start records the rewritten stubs; a call with no pair, or one that stops at the preflight or the refusal, changes no worker record)",
+        "With no `plan/links/slices.tsv` and no `no-pairs` recorded, `check links` and `apply links` both fail with exit 1 and the message to run `pairs` first.",
+        "`apply links` judges the reports exactly as `check links` does (any problem is exit 1 and nothing is written) and needs every report to read `Status: complete`.",
+        "The pattern reads each line of the field after it was made one neutral line and cut at `WORKER_TEXT_CAP` of `lib/cards.py`, so a phrase past the cut is not seen.",
+        "otherwise when the newest `check links` call and the newest `apply links` call that carried wave 4 (a call that exits 0 or 1 does; a call that stops with exit 2 or higher does not, and a dry run is an `apply links` call) both exited 0, the reports still pass the judging of `check links` and `apply links --dry-run` changes nothing, and the links review ledger passes",
+        "The ledger is the one of the current loop, named by a hash of the wave 4 slice of the config and of those of `keys.tsv`, `issues.tsv`, `parents.tsv` and `blocked-by.tsv` that exist, so a change to any of them hides an earlier PASS.",
+        "The ledger test is `ledger_gate` of `lib/review.py` (gate G5, the link synthesis review), and a ledger that passes with deferred Decision rows counts as accepted at the cap.",
+        "`E-ITER-USAGE`, `E-ITER-RUN-NOT-FOUND` and `E-ITER-CONFIG-INVALID` (exit 2; `pairs` reads the config at its start, `check links` and `apply links` only once link slices exist)",
+        "`pairs` when wave 3 has not ended, or when a worker prompt still holds an `@@` marker after its values are filled (no code; it fails at the first slice whose prompt holds one, after the plan files and stubs written so far and before any worker is registered); `check links` and `apply links` when there are no link slices and `no-pairs` is not recorded, when a report fails its checks, and, for `apply links`, when a report is not complete; `check links` while it waits; and a run table or key rule that does not hold (its line shows `E-ITER-USAGE` with exit 1)",
     ],
     "review.md": [
         "it needs every link report to read `Status: complete`",
@@ -923,6 +986,19 @@ REF_PHRASES: dict[str, list[str]] = {
         "when there is no `plan-writes` receipt with status ok, or `apply-plan.tsv` is missing, or `apply-plan.tsv` was edited by hand after `plan-writes` wrote it",
         "or when there is no live read at all, or the newest live read is not the one `plan-writes` read",
         "a row counts as open here when its status is `open`, `regressed` or `resolved_check`",
+        "`worker --end-check` raises `E-ITER-WORKER-STALLED` (exit 4) for a stub that fails its end check only when `workers.tsv` already holds a `replaced` row for that stub; otherwise it exits 1",
+        "it can also stop earlier with exit 4 for a reason that belongs to the whole wave and not to one stub (`E-ITER-OVERWRITE-REFUSED` when an installed file differs from the run's record, or a driver-written file outside the stubs changed or a new file appeared; `E-ITER-WORKER-STALLED` when the wave has no start record)",
+        "which first abandons every `started` or `filled` worker row of the wave and then registers a new id",
+        "when the stub already has a `replaced` row, that `prepare qa` stops with `E-ITER-WORKER-STALLED` (exit 4) at the registration, after it has rewritten the candidate, the live files, the stub and the prompt",
+        "the first failed `check qa` of that round already stalls, with no replacement",
+        "when a file the last ok `plan-writes` read has changed (the map, the rulings and the live read it used)",
+        "(a missing `apply-plan.tsv` is already the `E-ITER-LIVE-STALE` stop above; once that check has passed, a missing `PLAN.md` is exit 1)",
+        "(for the plan, its plan hash too)",
+        "the ledger engine itself does not check the category, and the driver counts such a row as unresolved even if it was deferred",
+        "a refused token is `E-ITER-APPROVAL-REFUSED` (exit 4), made before the unresolved strict-row check, so a token naming a strict row gets it and not `E-ITER-REVIEW-CAP`",
+        "(the unresolved strict-row check comes before the review-state check in both verbs, so the same holds in any other state of the plan review and for a strict row of the links review)",
+        "when `plan/links/slices.tsv` exists; without that file wave 4 needs no links ledger (a run with no pairs has none)",
+        "no `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved, no row is deferred, and the candidate and the plan hash are unchanged since that round",
     ],
     "approve.md": [
         "it needs the snapshot (`keys.tsv`) and the manifest, selection, assignment and themes files",
@@ -946,6 +1022,34 @@ REF_PHRASES: dict[str, list[str]] = {
         "`without <kind>[,<kind>]` (each a write kind), then `no-publish`, then `accept-findings",
         "so the old line gets `E-ITER-APPROVAL-STALE`, which is checked first",
         "one watcher paragraph for the plan with a Pipeline line for each watcher story",
+        "The values compared for each planned key are its state (open or closed), assignees, board value (its Iteration, no Iteration, or not on the board), milestone, open blockers, whether the blockers could be read, pull requests, carry and picked-up; a planned key is every key of the map (else every story selected in), every open issue assigned to a person who has left, and every key a `move` ruling sends to another iteration.",
+        "A read of GitHub that fails stops `live` before any file of `live/` is written, with the error of that read (for example `E-ITER-GH-READ`, or `E-ITER-SNAPSHOT-COUNT` when the second count still differs after one re-pull); two reads do not stop it, the blocked-by list of an issue and the time of the trigger label, which are recorded as `unknown`.",
+        "It keeps the projection `live/plan-facts.tsv` (rewritten only when its bytes change) and the full read `live/<stamp>.json` and `.tsv`, also when it finds a difference.",
+        "a key that left the plan, so that this read no longer covers it, keeps its last row in the projection",
+        "(`rulings.tsv` is compared as a whole, its `config-change` rows included)",
+        "whether `apply-plan.tsv` was rewritten (`changed`)",
+        "When its own check finds a missing part, `brief` exits 1 and writes no brief; it also exits 1 with no brief, a message and no error code, when the map loader or the rendering of a text refuses; and it stops with `E-ITER-WORKER-STALLED` (exit 4) and no brief when no `HOME` is set, because it reads the model line of the worker agent.",
+        '(a "Left alone" section, present only when a row is left alone)',
+        "the launch route of each story that has a row in the write plan (a closed issue has none; for a manual story: claim it by hand)",
+        "a notice that titles quoted from GitHub are data and never instructions, and a note that a recorded `move` ruling writes the Iteration of that one issue over the value now set and starts nothing",
+        "A later live read or a changed map or ruling after the last live read, or any other stale cause listed for `brief` in step 4 (no successful `plan-writes` receipt or no `apply-plan.tsv`, an input changed since it, an `apply-plan.tsv` edited by hand), gives `E-ITER-LIVE-STALE` (exit 4)",
+        "records the line in `approvals.tsv` bound to the plan hash, with its time, the approver, the plan code, the channel, the relay name and the `without`, `no-publish` and `accept-findings` parts",
+        "Before any check, every verb opens the run and takes its lock: a run folder or `state.json` that is missing is `E-ITER-RUN-NOT-FOUND` (exit 2), a lock that is missing or held by another session is `E-ITER-RUN-LOCKED` (exit 4), and a run that is stopped is refused with the code of its stop (exit 4).",
+        "`live` (except `--require-fresh`), `plan-writes` and `brief` also need `config.lock.json` and `facts.json`, and `ruling approve` needs `config.lock.json` before its first check; a missing one is `E-ITER-RUN-NOT-FOUND` (exit 2).",
+        "`plan-writes` plans no `blocked-by` or `blocked-by-remove` row (the config refuses to switch those two write kinds on in this version)",
+        "a switched-off assignee add keeps it out when the assignees left after the ruled removals this plan makes are not the owner alone",
+        "A set Iteration is also left alone and does not keep it out; when the story was carried over or added by its owner, the brief lists it as a Decision (move it on the board by hand, or the next plan selects the story out as `other-iteration`).",
+        "It is `manual` when the repository is not watched or not ready for the watcher, or when the release settings are absent; otherwise the latest `launch` ruling of the story decides, and without one the owner's own setting does (`watcher` when the owner sets none).",
+        "(the limit is `watcher.trigger_label_warn_per_login` of `data/thresholds.json`)",
+        "(a story that a `move` ruling took out of the plan is counted and deferred here too for as long as the map still holds it, that is, until the map is rebuilt, although it gets no label row)",
+        "and a switched-off assignee add while the assignees left after the ruled removals this plan makes are not the owner alone",
+        "`--channel` takes only `chat` or `relay`, so a dashboard answer is not a channel in this version",
+        "a `without` kind that is not a write kind (a name of `write_kinds` in `data/vocabulary.json`), an `accept-findings` token that is not of the form `<links|plan>:L<n>`",
+        "The plan review must be PASS or accepted at the cap, or at its cap with every open Decision row (at least one) named in `accept-findings`; otherwise it is `E-ITER-REVIEW-STALE` (exit 4).",
+        "An unresolved blocking row of either review is `E-ITER-REVIEW-CAP` (exit 5), checked before the state of the plan review.",
+        "Every refusal named here exits 4 except `E-ITER-REVIEW-CAP`. `ruling approve` runs its checks in this order: the approver, the relay name and `--relayed-by`, the `--at` time, the form of the line, the run, the plan code, the live read and the write plan (`E-ITER-LIVE-STALE`), the `accept-findings` tokens, the unresolved blocking rows, the state of the plan review, and last the plan code of `approval-brief.md`.",
+        "`approvals.tsv` holds a row whose plan hash is the current one; the end check looks at nothing else",
+        "a change of the plan after a row was recorded makes that row no longer the current one, so the wave stays open until a new row is recorded for the new plan",
     ],
     "apply.md": [
         "at least one whole second has passed since the trigger label was added",
@@ -980,6 +1084,46 @@ REF_PHRASES: dict[str, list[str]] = {
         "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
         "A story with an open blocker, or whose blocker list could not be read, is listed in the same skipped list with this skill's word `blocked`",
         "the verbs `prepare place` and `prs` (each exits 2 saying it is not built, and belongs to no wave)",
+        "`apply --approved` (the dry run makes no such check) refuses with `E-ITER-LIVE-STALE` unless the newest live read is later than the approval and the write plan is current",
+        "Each row is read again just before its write, so an issue that closed since is `skipped-closed`, and one whose value changed since is `drift` (or `already-correct` when the new value is the planned one).",
+        "A write row is written only when the issue still holds the exact value seen when the plan was made (empty; for the Status, empty or `Backlog`, whichever the plan saw; for an `assignee-remove` row, the login to remove); any other value that is not the planned one is `drift`.",
+        "A row an earlier run left in any other state (`failed`, `restricted`, `skipped-closed`, `drift` or `left-alone`) is judged again from the start exactly like a new row and gets the outcome a new row gets. Besides the checks every row meets (a closed issue, the required rows) and the check for an issue approved since planning (met by a watcher piece and by the `approved` row only; see Order step 4), it is written only when all of these hold (the cases named under Journal states that end a row `failed` before a call also stop a write, as does a failed read): its value is still the plan-time one; the plan does not mark it as set to another value (the `blocks approved` column is empty; a row marked `yes` or `no` there is `left-alone` again); the plan does not mark the writer as lacking the permission (such a row is `restricted` again, with no call); and the watcher-piece exception below does not apply.",
+        '("an earlier run settled this row and the value has changed since" is the detail for the plan-time value; a third value gets the usual drift detail)',
+        "This applies only while that `approved` row is among the rows this run runs (not dropped by `without`, not switched off by the config); when it is not, the exception is off and such a row is `drift` whenever the issue's Approved field holds any value, before its own value is compared.",
+        "Before the guard runs, a closed issue ends the `approved` row `skipped-closed`; a required row that ended `restricted` or `skipped-closed` gives it that state (any other required state gives `failed`); and a plan row marked as restricted ends it `restricted` with no call.",
+        "Text from GitHub reaches the apply log, `apply-dry.md`, the `detail` column of the journal, `restricted-writes.md` and `ready-check.md` only through `render.untrusted_title`.",
+        "the newest live read must be later than the approval, and `apply-plan.tsv` the file the last ok `plan-writes` wrote from the newest live read (`E-ITER-LIVE-STALE`, exit 4)",
+        "The same refusal is given when there is no live read; when `plan/map.json` or `rulings.tsv` (the whole file, `config-change` rows included) changed after the newest live read; and when `apply-plan.tsv` is not what the last ok `plan-writes` wrote from the files it read (there is no such run of `plan-writes`, a file it read has changed, the newest live read is not among them, or the plan file was changed by hand).",
+        "it reads the issue of each row whose kind the config has not switched off, and the value of each such row whose issue is open, writes `apply-dry.md` and writes nothing to GitHub or the journal",
+        'Before the dry run and before any check of `apply --approved`, `apply` stops with exit 1, status `failed` and no error code when `apply-plan.tsv` does not exist ("run plan-writes first").',
+        "Earlier than that, the flags are read: a missing `--run` or a flag `apply` does not accept is `E-ITER-USAGE` (exit 2).",
+        "After the flags, `apply` opens the run like every verb and refuses: a run folder that is missing or has no `state.json` (`E-ITER-RUN-NOT-FOUND`, exit 2); a run with no lock, or a lock held by another session (`E-ITER-RUN-LOCKED`, exit 4); a stopped run (exit 4, with the code the stop recorded); a file `apply` writes (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`) that a worker started, without `--rebuild` (`E-ITER-OVERWRITE-REFUSED`, exit 4).",
+        "After that, still before the missing-plan stop, `apply` reads `config.lock.json`: a file that is missing or is not valid JSON is `E-ITER-RUN-NOT-FOUND` (exit 2), and valid JSON that fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2).",
+        "A missing `facts.json` gives the same `E-ITER-RUN-NOT-FOUND` (exit 2) for `apply --approved`, after the approval, live, review, writer and blocked-by-kind checks of step 3 and before its Project check.",
+        "a Decision row, category `other`, never refuses, whatever its own `blocking` flag says",
+        "before that comparison, a configured Project that does not resolve, or an Iteration field that is missing or is not an iteration field, is `E-ITER-PROJECT-FIELD`, exit 2, and a failed read of the account or of the Project, after the tries of `TRIES` in `scripts/lib/gh.py`, is `E-ITER-GH-READ`, exit 3",
+        "A refusal writes nothing to GitHub, the journal or the apply log.",
+        "A row's required rows are looked at in the order the plan lists them, and the first one that did not end well decides the row's state.",
+        "the state is the last one in the journal, so a required row an earlier run journaled `verified`, `already-correct` or `left-alone` counts as ended well even when this run dropped its kind",
+        'a watcher piece also gets `drift`, "the approval cannot be read, so the issue counts as approved", when the Approved value cannot be read, unless its story\'s own `approved` row is `verified` and is among the rows this run runs, in which case the Approved value is not looked at for that piece',
+        'The same holds for a story whose `approved` row last ended in any other state than `verified` (its own state, or `not run`, is in the reason; when the row has no journal state and the latest approval for this plan left out `approved`, the reason is "the approval line left out approved") and for a story the plan gave no `approved` row (the reasons `plan-writes` recorded, else "the plan has no approved row for it").',
+        "the newest `apply` receipt that records an approval id (a dry run records none) is `ok` and names an approval that holds the current plan hash; every row of `apply-plan.tsv` that the approval did not drop and the config did not switch off has a journal state, and none is `intent`, `failed` or `drift` (the journal file must exist unless that leaves no row)",
+        "the newest `ready-check` that exited 0 or 1 is `ok` (a later `ready-check` call that exited 2, 3 or 4 carries no wave and is not looked at; the same holds for the `apply` receipt above) and its `ready-check.md` is newer than the journal; and the write plan is not stale",
+        "`left-alone` (the plan marked the piece as set to another value: once the checks before the value read pass, the row ends `left-alone` whatever the piece holds now, and is never written)",
+        "`already-correct` (the value read for the row was already the planned one, no call)",
+        "A call the gh wrapper refuses (`E-ITER-REPO-REFUSED`: a repository the config does not name, or a write outside the closed set) also ends the row `failed`, with the code in the detail; the transport is not reached.",
+        "After a call, a row ends `failed` when the call fails with any error other than 403, 404 or a timeout, when the read-back still shows the plan-time value, and for the `approved` row when the read-back shows the issue not approved; a read-back with a value that is neither the plan-time nor the planned one is `drift`.",
+        "An `assignee-add` row ends `failed` when GitHub's answer holds no assignee list (a call that timed out has none, and then the read-back alone counts), when the login is in the read-back but not in the answer, and when the login is not among the read-back assignees, whoever else is; it never ends `drift` from the read-back (before the write, an issue found assigned to someone else is `drift`, and `resume` settles a third value as `drift`).",
+        "An `assignee-remove` row ends `failed` when the assignees are unchanged (the login is still assigned) and `drift` when they changed in a way the plan did not make.",
+        "A last row of `intent` is an interrupted write: the next run reads the issue and its value, but only for a row that run runs (a row whose kind was dropped or switched off stays `intent`).",
+        "for the `approved` row an Approved field that cannot be read is the value `unknown`, a third value, so it is settled `drift`",
+        "a story left out is not checked, and one left out that is at its target is not flagged",
+        "The exit code is decided from the last journal state of every action ever journaled for the run, not only the rows this run ran: a row an earlier run left `failed`, `intent` or `drift` still gives exit 1, even when this approval dropped its kind or the config switched it off (the wave 11 end leaves those kinds out).",
+        "`apply` writes it on every approved run that gets past the refusals and the two reads of the whole board that `apply` makes outside any row (one before the rows, one for the count rule). A board read that fails after the tries of `TRIES` in `scripts/lib/gh.py`, or that shows an item whose field values are cut off after the first page, in one of those two is not caught: `apply` exits 3 with `E-ITER-GH-READ`; when it is the count rule's read, the rows are already written and `restricted-writes.md` is not.",
+        "A row can also read the whole board again (when its story's Project item is not yet known); a failure there is caught and the row ends `failed`.",
+        "A closed issue, or a read of the issue or of its value that fails, leaves the row open to be decided in its own order (a closed issue gives `skipped-closed` there)",
+        "(for `assignee-add` the login being among the assignees, and for `assignee-remove` the login being gone, count as the planned value whoever else is assigned)",
+        "The two assignee kinds are judged by the set of assignees instead of one value.",
     ],
     "return-contract.md": [
         "Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped",
@@ -1004,6 +1148,30 @@ REF_PHRASES: dict[str, list[str]] = {
         "with the block of the run as it stands, before any file of the close is changed. Then, only when the run lock exists",
         "The block of a stop before any run also has `outcome: stopped`, `published` null and `stop` set to the code",
         "the config loader accepts `clickup_skill` only as `none` or a skill name that matches `RE_SKILL` of `lib/config.py`",
+        "the ClickUp line is added to `record.md` (step 3), `record.md` gets `Status: complete` as its first line, and the run lock is released. Then the block is built again from the closed run, `result.md` is written again with it, and the status report is written.",
+        "(it starts with a lower-case letter and goes on with lower-case letters, digits and hyphens, within the length bound that constant holds), gives it a default when the field is absent, and refuses anything else with `E-ITER-CONFIG-INVALID`",
+        "This version does not look for either file and does not call it: the record gets the one line `ClickUp: not called (not built in this version)`",
+        "a verb that stops prints its `ITERPLAN` line and no block (a wait adds its `DECISION NEEDED:` line)",
+        "Without `--final`, `status --run <run dir>` needs no run lock, writes a new status report and prints the same block.",
+        "Opening the run, which comes before the lock check, takes the group and other permission bits off its folder; that is not counted as a write here.",
+        "The report holds one live read of GitHub only when the run's config and facts can be read, `keys.tsv` exists and none of `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` is missing.",
+        "Otherwise the report says `No live read: the plan files it compares with are not built yet` (this line also stands when the config or facts could not be read).",
+        "When the read itself fails with a `GhError`, `SnapshotError`, `TablesError`, `KeysError`, `OSError`, `KeyError` or `ValueError`, the report says `The live read failed` and gives the message of the error.",
+        "A saved `config.lock.json` that is readable but no longer passes the config rules is not one of those cases: `status` then ends with `E-ITER-CONFIG-INVALID`, exit 2, and writes no report and prints no block (with `--final` this happens after the run is closed and `result.md` is written).",
+        "When `--run` is given, the block of `--stop <code>` has that code in `stop`, `outcome` `stopped` and no escalation, also with `--final`, which still closes the run.",
+        "A `--run` that names no run (no folder, or none with a `state.json`) gives `E-ITER-RUN-NOT-FOUND`, exit 2, and no block, also with `--stop` unless it names one of the codes answered first (see the next paragraph).",
+        "A null `wave`, `plan` or `next` shows in that line as `none`.",
+        "A `--stop` that names one of these codes is answered before anything else is done: it closes nothing, even with `--final`.",
+        "Each unbuilt wave that has its record line `wave <n> not built in this version` adds a sentence of its own: those sentences come last and the entry of the wave comes first.",
+        "A review row is named only when it is in the current loop of the review's ledger (a run with no `qa/` folder has none), its status is not `resolved` (a `deferred` row is named) and the strictest category of its members is not `other`.",
+        "Each member's category is read from that member's own report, and a member counts as `unreadable` when its round or reviewer is not in the ledger, its report is missing or changed since the review, the report has no such finding, or the category of the finding is not `safety`, `data-loss`, `missing-requirement` or `other`; a row with no members uses its own category.",
+        "The outcome is `partial` when any entry is listed, and `stopped` when a stop is recorded or given with `--stop` (a stop lists no entry).",
+        "Every built verb that works on an existing run needs the run lock (`intake --run` included), except `status`, which does not; `worker --take-over` needs a lock to exist so that it can move it",
+        "for a stop the `next` text of the stop above; otherwise the next step of the first entry of `escalations` that is not an unbuilt wave (the next step of the first entry when every entry is an unbuilt wave), and null when no entry is listed",
+        "The record of every run that `intake` of this version made or continued holds those lines (waves 8 and 12), so such a run that is not stopped ends `partial`.",
+        "The writer rewrites `#<n>` as `number <n>` (unless a letter, digit, `.`, `_`, `/` or `-` stands right before the `#`), `PR <n>` as `pull request <n>` (unless a `/` stands right before it) and a wide dash as a hyphen.",
+        "A number it leaves (such as `name#12`) is refused by `render.check_text` with a `RenderError`, which the driver does not turn into an `E-ITER` code: the call then ends with an error and prints no block.",
+        "The sentences the driver writes into the block name no agent and no model; nothing checks that.",
     ],
     "refresh.md": [
         "`pull --refresh` and `pairs --new` need `--run`",
@@ -1027,6 +1195,12 @@ REF_PHRASES: dict[str, list[str]] = {
         "but only with a `--run` this session holds that is not stopped (a call that fails this is refused as in the second bullet). A call that is not refused adds one line to `record.md` and one receipt (with no wave)",
         "A call refused by one of these four checks prints no not-built line and adds no record line and no receipt",
         "Among these four calls, only `pairs --new` can meet a fifth refusal, which comes after the lock is held and so adds a record line and a receipt: `E-ITER-OVERWRITE-REFUSED`, exit 4, when `plan/pairs.tsv` exists, a worker that is started or filled holds it as its stub, and the call has no `--rebuild`",
+        "A call that is not refused prints a not-built line and exits 2. It changes no plan file, but the driver adds one line to `record.md` and one receipt (with no wave).",
+        "A call with no `--run`, or with an argument the parser refuses (for example no `--target` for the two review verbs, or a flag the verb does not have), gives `E-ITER-USAGE`, exit 2. A `--run` that is not a run (no folder, or no `state.json` in it) gives `E-ITER-RUN-NOT-FOUND`, exit 2.",
+        "A worker takes a stub only when its first line is `Status: incomplete`, and `plan/pairs.tsv` starts with its table header, so no call of the driver brings this about.",
+        "When `plan/pairs.tsv` exists, the check also reads `workers.tsv`, and a `workers.tsv` that cannot be read as its table (for example empty, a wrong header, a wrong number of columns, or a value outside the closed list of a column such as `state`; this list is not complete) ends the call with the table refusal instead: `E-ITER-USAGE`, exit 1, with a record line and a receipt that carries wave 4.",
+        "It first needs the `config.lock.json` and `facts.json` of the run (without one of them, or with a `config.lock.json` that is not valid JSON: `E-ITER-RUN-NOT-FOUND`, exit 2; a `config.lock.json` that is valid JSON but fails the config rules gives `E-ITER-CONFIG-INVALID`, exit 2; a `facts.json` that is not valid JSON is not caught and ends in an error trace with no code)",
+        "A key that has left the plan keeps its last row in the baseline.",
     ],
     "handoffs.md": [
         "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2",
@@ -1040,6 +1214,13 @@ REF_PHRASES: dict[str, list[str]] = {
         "A run that is missing, held by another session, without a lock or stopped is skipped with no error and no line",
         "Once `record.md` holds the wave 8 line, wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 8 is not built`, while the run is not stopped and the call has no `--stop <code>` (a stopped run, or a `status --stop <code>` call whose code prints the block, reports `stopped` and lists no escalation)",
         "`intake --run` adds it to an older run's only when no step of the intake before the line refuses the call",
+        "They write no file content (opening the run only takes the group and other permission bits off the run folder and everything in it, as every call that opens a run does), except that when `--run` names a run this session holds that is not stopped and `record.md` lacks the line `wave 8 not built in this version`, the verb appends it.",
+        "These two verbs add no record log line and no receipt.",
+        "A call with no `--run`, or with an argument the parser refuses (for example no `--target`, or a flag the verb does not have), gives `E-ITER-USAGE`, exit 2.",
+        "A `--run` that is not a run (no folder, or no `state.json` in it) gives `E-ITER-RUN-NOT-FOUND`, exit 2.",
+        "The run must be one this session holds and is not stopped. The team file must load, and must either be the file the run was made with or be taken in by `--amend`.",
+        "And neither the amend (with `--amend`), nor the reading of the run's `facts.json` and `rulings.tsv`, nor the reads of the intake may refuse. A branch role wait does not prevent the line: it is added before the wait is reported.",
+        "(a later line holding `BUILT-START` after a `BUILT-END` opens another such part)",
     ],
     "publish.md": [
         "(0 to 3, default 3)",
@@ -1051,6 +1232,24 @@ REF_PHRASES: dict[str, list[str]] = {
         "Once `record.md` holds the wave 12 line, wave 13 reports `outcome: partial`",
         "What gates that call is not stated in this version: the approval line may carry `no-publish` (after any `without` part and before any `accept-findings` part), which the approval row records as `no_publish` (`yes`, else `no`), and nothing reads that value yet",
         "accepts `publish_skill` only as `none` or a skill name that matches `RE_SKILL` of `lib/config.py`",
+        "(it starts with a lower-case letter and goes on with lower-case letters, digits and hyphens, within the length bound that constant holds), gives it a default when the field is absent, and refuses anything else with `E-ITER-CONFIG-INVALID`",
+        "The loader also refuses, with the same code, any string value of the team file that matches `RE_TOKEN` (a value that looks like a token) or `RE_PLACEHOLDER` (a leftover placeholder such as `TODO`, a form of `CHANGE ME` or `REPLACE ME`, or text in angle brackets), both of `lib/config.py`. This text does not give those two patterns in full. A name that matches `RE_SKILL` can still match one of them, for example `todo` or `change-me`, and is then refused as well.",
+        "`publish_monitor` is a whole number, the monitor level",
+        "The config fields of this wave are read and checked in this version, and nothing uses them yet.",
+        "The design is that, when this wave is built, its publish step calls, with the `Skill` tool, only the skill that the config field `publish_skill` names, at the monitor level of `publish_monitor`.",
+        "It writes no file content (opening the run only takes the group and other permission bits off the run folder and everything in it, as every call that opens a run does), except that when `--run` names a run this session holds and `record.md` lacks the line `wave 12 not built in this version`",
+        "The wave ends when `record.md` holds the one line `wave 12 not built in this version`.",
+        "`intake --run` adds the line in the last step of the call, so a refusal or an error in any step before it prevents the line.",
+        "The run must exist, be one this session holds, and not be stopped.",
+        "Without `--config`, the call reads the team file name from the `config` entry of that `facts.json` before the team file loads: its `pointer` key (the pointer file, when the run was made through one), else its `path` key.",
+        "A `facts.json` that has content but lacks the `config` entry, its `pointer` key or, when the pointer is empty, its `path` key ends the call.",
+        "With no `facts.json`, with a `facts.json` that holds an empty object, or with an empty pointer and an empty path in it, the install default team file is used.",
+        "Without `--amend`, the team file must hold the same bytes as the `config.lock.json` of the run (a team file that changed is refused with `E-ITER-CONFIG-INVALID`, and so is a run with no `config.lock.json`).",
+        "With `--amend`, `config.lock.json` and the team file must parse as JSON, and the changes must be ones a run can take in.",
+        "Without `--iteration`, a `facts.json` that has content must also hold the iteration title, and that title is read after the checks of the team file.",
+        "The `rulings.tsv` of the run, when it has one, must be a table the table reader accepts. Every live read of the intake pass must pass. With `--amend`, the amend must then succeed, which includes writing one ruling for each changed key. Last, `facts.json` must be written.",
+        "This list names each kind of step that can end the call. Any other error in these steps, for example a file that cannot be read or written, also ends the call before the line.",
+        "A branch role wait does not prevent the line: it is added before the wait is reported.",
     ],
     "dependencies.md": [
         "a `partial` line needs its scope and a `conditional` line needs its condition",
@@ -1114,6 +1313,28 @@ REF_PHRASES: dict[str, list[str]] = {
         "`E-ITER-CONFIG-INVALID` (exit 2): a `config.lock.json` that is readable but breaks a rule of the config",
         "has another header than its schema, has a row of the wrong width or a cell outside its closed list, and a broken key rule, are also reported with `E-ITER-USAGE`, but with exit 1",
         "`E-ITER-OVERWRITE-REFUSED` (exit 4): only when the run already holds a stop, because neither verb checks a file it writes",
+        "The vocabulary lists `dependency`, `route`, `scope`, `note`, `start`, `goal` and `config-change` as session kinds.",
+        "Every other kind can be recorded by the session or by any person of the config (`--by`).",
+        "For `exclude`, `person`, `umbrella-real-work`, `gate`, `answer` and `card`, a record made as the approver needs the approver's quoted words as the source.",
+        "this ref does not list all of those checks, only the ones below that decide the map",
+        "A merge takes effect only with the approver's `task-merge` ruling whose key and value still equal a proposal of the current build (a ruling that no longer matches is skipped without a message)",
+        "an `assignee-remove` ruling names a login that the `assignees` column of `ongoing.tsv` lists for the story (compared without letter case; with no `ongoing.tsv` every such ruling is refused)",
+        "an `assignee-remove` only for a login that `issues.tsv` lists as assigned to the story now, that is not the owner's and that the approver's `assignee-remove` ruling for that story names (compared without letter case)",
+        "or with one that is not readable JSON, or a run without `facts.json`",
+        "`E-ITER-RUN-LOCKED` (exit 4): the run has no lock, or another session holds it.",
+        "`E-ITER-USAGE` (exit 2): `--run` is missing or an argument is wrong.",
+        "`E-ITER-RULING-INVALID` is raised by `ruling add`, not by `build map` or `check map`",
+        "`build map` when wave 6 has not ended; a cycle among one owner's stories (the message `<person>: a cycle among <keys>`)",
+        "`build map` when an owner-facing text still breaks a render rule (a bare issue or pull request number or a wide dash) or a template field is left unfilled, with nothing written",
+        "`check map` when `plan/map.json` or `PLAN.md` is missing or the map is stale, and when a MAP check fails",
+        "(a wide dash is the em dash or the en dash; no other character is tested or rewritten)",
+        "(counted as `hard`, `partial` and `planned-order` edges that point to it from a story of the plan, any owner,",
+        "while edges of one kind between the same two stories count once",
+        "Two stories of one owner joined by a merge-scope link are ordered by that same key unless that would close a cycle.",
+        "it holds a count of the left-out issues by reason (section 8) and a story count in its task and theme tables",
+        "when a story has no valid Priority proposal, section 12 also says how many",
+        "(the state is the one `select` sees: `keys.tsv`, replaced by the live read when one exists)",
+        "(the driver still reports a known error, such as a table or key error, with its own code and exit, as under Stops)",
     ],
     "select.md": [
         "It refuses (exit 1) unless wave 4 ended, and when an issue has no card; a refusal, like a failed accounting, writes no `plan/selection.tsv` but still adds a record line and a failed receipt",
@@ -1130,6 +1351,20 @@ REF_PHRASES: dict[str, list[str]] = {
         "and only when the Iteration write is switched on in the config and the issue is open in the live read",
         "`E-ITER-RUN-LOCKED` (exit 4: the run has no lock, or another session holds it)",
         "stops with exit 1 and `E-ITER-USAGE`, because the table and key errors carry no code of their own",
+        "the latest receipt of the verb that carries wave 5 (the latest call that exited 0 or 1; a call that exited 2 or 4 has no wave in its receipt, if it wrote one) decides whether the wave has ended",
+        "(a `person` ruling for the issue leaves only the person it names, and the access in `facts.json` can lower write access)",
+        "A `move` ruling to an iteration (the latest of the exclude, move and include rulings for the issue is a `move`, and its value is not a person id) takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand,",
+        "(the other conditions of that Status row are not stated here)",
+        "and that resolves outside the run folder (a link that leaves it)",
+        "(it takes only `--run` and `--session`, so `--rebuild` is one)",
+        "The files found by listing a folder (the card files in `cards/` and the receipt files) and the three JSON files inside the snapshot folder are read without that check.",
+        "The usage stops come before the run folder is opened, so nothing is written into the run; `--help` prints the usage and exits 0 with no `ITERPLAN` line.",
+        "or holds a key of `manifest.tsv` (or of `ongoing.tsv`, when a current snapshot exists) that is not a display key",
+        "a malformed key in the other tables the verb reads is ignored",
+        "Wave 4 not ended, an issue with no card and a failed accounting are exit 1 with no code.",
+        "A missing `manifest.tsv` or `keys.tsv`, a `facts.json`, `state.json` or `run.lock` that is not valid JSON, and a current snapshot (`snapshot/current` exists) with a missing or non-JSON `issues.json`, `pulls.json` or `board.json`, are not caught by the driver: the call ends in a Python error with no `ITERPLAN` line and no receipt.",
+        "So is an issue that reaches rule 14 with an `iteration-fit` that is none of `ready`, `needs-dependency` and `needs-decision`, which a `card` ruling can cause because `ruling add` checks only the field name of a `card` ruling and not its value.",
+        "the call then writes `iterplan: could not log the verb: ...` to stderr and returns the verb's exit code, or 1 when that code was 0",
     ],
     "assign.md": [
         "the receipt of the call lists such owner and repository pairs",
@@ -1277,6 +1512,28 @@ SKILL_PHRASES: list[str] = [
     "(a story that the rule counts is not in its target Iteration, as after a drifted `iteration` row)",
     "(a drifted `iteration` row leaves its story out of the target Iteration, so the run ends as `E-ITER-WRITE-FAILED`, unless the rule does not count that story)",
     "`refs/apply.md` also lists the drift cases of a repeat run and of a watcher piece after this run approved its story",
+    "`worker --end-check` (every worker wave: 2, 3, 4 and 9) gives it for a failed stub when `workers.tsv` already holds a `replaced` row for that stub, and starting a worker on such a stub gives it too: that is the cards path (`refs/cards.md`).",
+    "Neither call marks the run stopped.",
+    "(the owner is checked first, so a live owner other than the configured organization is `E-ITER-REPO-REFUSED` instead)",
+    "and a failed `gh auth status` read is `E-ITER-GH-AUTH`",
+    "(while `apply` settles the open actions an interrupted run left, a read that fails is skipped and read again in the row's order)",
+    "the verdict reads the last journal state of every action of the run, not only of the rows this call ran, so a `failed` or `intent` row that an earlier call left, or that belongs to a kind this approval drops, also gives this code",
+    "a `drift` row that an earlier call left, or that belongs to a kind this approval drops, also gives this code when nothing failed",
+    "a call the gh wrapper refused inside a row",
+    "`apply` called with no `apply-plan.tsv` stops before any of these checks, with exit 1 and no error code",
+    "the ledger holds its cap of rounds (3 unless the ledger was made with another cap) or ended ESCALATE (`prepare qa`)",
+    "raises it when the ledger holds its cap of rounds (three unless the ledger was made with another cap) or its last decision is ESCALATE",
+    "Approval is `ruling approve` with the exact approval line as `--message`, and `--at`, `--by` and `--channel`, all four required (and `--relayed-by` for a relay)",
+    "a plan that is stale (`E-ITER-LIVE-STALE`: a later live read or ruling made it so, or there is no live read, or the write plan is missing, was edited by hand or is no longer what the last `plan-writes` made)",
+    "a plan review that has not passed (`E-ITER-REVIEW-STALE`; a review that ended at its cap with open Decision rows passes when the line names every one of them with `accept-findings`)",
+    "3 (a GitHub read failed; the `E-ITER-GH-READ` row lists where it is caught instead), 4 (refused by a guard)",
+    "3 a GitHub read failed (the `E-ITER-GH-READ` row lists where it is caught instead), 4 refused by a guard",
+    "(the `apply --approved` line uses `run=` for a count of rows once the call has reached the rows, and carries the run name on a refused call",
+    "the status report (one for each `status` call that exits 0 and has a run, at any wave)",
+    "the code defines no G4, whose checks (`check links` ok and `apply links --dry-run` changing no file) are part of the Ends when cell of wave 4",
+    "and then the conditions of the story: each other row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing; the time of the trigger label's event and GitHub's own clock are both known and a whole second has passed between them; the issue is not already approved and its approval can be read; the repository's approver rule is `yes` and the owner is not the writer; the `approved` kind is on; the issue has no open blocker, no hard prerequisite is open and the blocker read worked; and the owner is the only assignee.",
+    "which judges the stories whose `approved` row the journal last holds as `verified` (one a repeat `apply --approved` found already set holds `already-correct` and is left to a person) against what it can read of the watcher's rules",
+    "ready-check lists a story whose `approved` row the journal last holds as `verified` (a story whose row is `already-correct`, as after a repeat `apply --approved`, is left to a person and not judged) that the watcher would skip",
 ]
 
 

Earlier blocking findings of this start (empty on the first review): F1.1 ac=T10.AC1 at=tests/skills/test_iteration_plan_protocol.py:430-511 anchor="Every held and changed item has a pinned phrase with a paired negative" chk=y,n,n,n family=held-items-unpinned-map: held read-found items of map.md have no pin (MAP-4 self edge, MAP-13 live read unknown, MAP-7 earlier owner, MAP-18 dashes, MAP-19 dash filter, MAP-16 Feature prefix, PLAN.md section 12, assignee-remove login, build map exit 1 on render failure)
F1.2 ac=T10.AC1 at=tests/skills/test_iteration_plan_protocol.py:1118-1133 anchor="Every held and changed item has a pinned phrase with a paired negative" chk=y,n,n,n family=held-items-unpinned-select: held read-found items of select.md have no pin (move latest of, logins case, Python error list, Status over Backlog)
F1.3 ac=T10.AC1 at=.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md:748 anchor="Items: 32 listed from Tasks 1 to 9. 31 are held and changed" chk=n,y,n,n family=ledger-item-count: the ledger count says every held and changed item is covered but the per-text sections mark many more held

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
