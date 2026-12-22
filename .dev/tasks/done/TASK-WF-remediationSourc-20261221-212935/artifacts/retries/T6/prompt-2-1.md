fa07588ca34f5391ce4510dc023bf04b737528d4
Review one task for spec compliance.

Task brief: 
## Task 6: Make rule 4 count only the branch or folder name issue and the issues the pull request closes

Edit scripts/worktree_cleanup.py. Add COUNTED_SOURCES = ("closing reference", "branch name", "folder name"). Change IssueFacts.open_issues (line 1853) to keep an issue only when one of its sources (the tuple on Issue, line 1840) is in COUNTED_SOURCES; issues from the other sources (title or body, Orca card comment, Orca reference, Orca linked issue) stay in IssueFacts.issues and in the table cell (table_row, line 2293 area) and never count. Add a notes field to IssueFacts as its last, defaulted member; in collect_issues (line 1894) a failed lookup (lines 1963 and 1973) of a key with no counted source becomes a note, not a failure, and an uncounted issue whose lookup failed is shown with state UNKNOWN; a counted source still fails closed. The unreadable Orca references failure at lines 1927 to 1929 stays a failure. Record the open points in the pull request body: the name pattern at line 1862 matches only two to four digits, so a one-digit issue number is not found in a branch or folder name; and Orca-linked issues are excluded on a literal reading of the owner's words.

Acceptance criteria:
- Rewritten tests assert: a closing reference, a branch number or a folder number that is OPEN keeps the worktree with issue #N is open; an OPEN issue named only in the title, body, Orca card comment or Orca reference gives a removable worktree whose table cell still shows it; the same issue as a body mention and in the branch name keeps the worktree; a text that names #917 and #924 with branch issue-926 and 926 closed is removable; a failed lookup of a mention gives failures empty and one note, and table_row still prints that issue as "#N UNKNOWN" (R2:F5); a failed lookup of a closing reference, branch or folder number still fails closed.
- The listed existing assertions are updated: tests/worktree_cleanup/test_rules.py lines 113, 822 to 823, 838 to 840, 853 to 856 and 1016 (source "x" is not counted), tests/worktree_cleanup/test_facts.py lines 1143, 1154, 1158 and 1206, tests/worktree_cleanup/test_verbs.py lines 900 to 906; IssueFacts((), ()) calls stay valid because the new field is defaulted.
- Before opening the change for review, one real merged pull request into integration was checked: closingIssuesReferences held its issue (pull request 1571 closes issue 1348), so the counted source works for this repository.

AC ids (in source order):
T6.AC1: Rewritten tests assert: a closing reference, a branch number or a folder number that is OPEN keeps the worktree with issue #N is open; an OPEN issue named only in the title, body, Orca card comment or Orca reference gives a removable worktree whose table cell still shows it; the same issue as a body mention and in the branch name keeps the worktree; a text that names #917 and #924 with branch issue-926 and 926 closed is removable; a failed lookup of a mention gives failures empty and one note, and table_row still prints that issue as "#N UNKNOWN" (R2:F5); a failed lookup of a closing reference, branch or folder number still fails closed.
T6.AC2: The listed existing assertions are updated: tests/worktree_cleanup/test_rules.py lines 113, 822 to 823, 838 to 840, 853 to 856 and 1016 (source "x" is not counted), tests/worktree_cleanup/test_facts.py lines 1143, 1154, 1158 and 1206, tests/worktree_cleanup/test_verbs.py lines 900 to 906; IssueFacts((), ()) calls stay valid because the new field is defaulted.
T6.AC3: Before opening the change for review, one real merged pull request into integration was checked: closingIssuesReferences held its issue (pull request 1571 closes issue 1348), so the counted source works for this repository.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: fa07588ca34f5391ce4510dc023bf04b737528d4
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 752b7545a..c6383c8b6 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -2052,14 +2052,23 @@ class Issue:
     sources: tuple[str, ...]
 
 
+# Only these sources keep a worktree (rule 4); the others are shown but never count.
+COUNTED_SOURCES = ("closing reference", "branch name", "folder name")
+
+
 @dataclass(frozen=True)
 class IssueFacts:
     issues: tuple[Issue, ...]
     failures: tuple[str, ...]
+    notes: tuple[str, ...] = ()
 
     @property
     def open_issues(self) -> list[Issue]:
-        return [i for i in self.issues if i.state != "CLOSED"]
+        return [
+            i
+            for i in self.issues
+            if i.state != "CLOSED" and any(s in COUNTED_SOURCES for s in i.sources)
+        ]
 
     @property
     def none_found(self) -> bool:
@@ -2162,13 +2171,23 @@ def collect_issues(
 
     issues: list[Issue] = []
     failures: list[str] = list(unread)
+    notes: list[str] = []
+
+    def lookup_failed(key: tuple[str, int], label: str, where: list[str]) -> None:
+        # a failed lookup of an issue that can never count is a note, shown as UNKNOWN
+        if any(s in COUNTED_SOURCES for s in where):
+            failures.append(f"issue lookup failed: {label}")
+        else:
+            notes.append(f"issue lookup failed: {label} (named only in {where[0]})")
+            issues.append(Issue(names[key], key[1], "UNKNOWN", tuple(where)))
+
     for key, where in sources.items():
         repo, number = names[key], key[1]
         label = f"{repo}#{number}"
         if not known[key]:
             is_pr = _is_pull_request(runner, repo, number)
             if is_pr is None:
-                failures.append(f"issue lookup failed: {label}")
+                lookup_failed(key, label, where)
                 continue
             if is_pr:
                 continue  # a pull request number is not an issue
@@ -2178,8 +2197,8 @@ def collect_issues(
         elif outcome == "missing" and not known[key]:
             continue  # a number in a name or text that is no issue of that repo
         else:
-            failures.append(f"issue lookup failed: {label}")
-    return IssueFacts(tuple(issues), tuple(failures))
+            lookup_failed(key, label, where)
+    return IssueFacts(tuple(issues), tuple(failures), tuple(notes))
 
 
 # --- the eight rules and the table ----------------------------------------------
@@ -5003,9 +5022,9 @@ def assess(
         )
         if reason and not lookup.ok:
             # the own pull request could not be read, so its issues are unknown
-            issues = IssueFacts(
-                issues.issues,
-                (*issues.failures, f"issue lookup failed: {lookup.reason}"),
+            issues = dataclasses.replace(
+                issues,
+                failures=(*issues.failures, f"issue lookup failed: {lookup.reason}"),
             )
         inp = dataclasses.replace(
             inp, pr_lookup=lookup, landed=landed, after=after, issues=issues
diff --git a/tests/worktree_cleanup/test_facts.py b/tests/worktree_cleanup/test_facts.py
index 034686b6f..743220f54 100644
--- a/tests/worktree_cleanup/test_facts.py
+++ b/tests/worktree_cleanup/test_facts.py
@@ -1167,7 +1167,7 @@ def test_issue_numbers_come_from_every_place_and_pull_request_numbers_are_droppe
         ("issue", "view", "999", SLUG): NOT_FOUND,
         # the branch name number 354, the folder name number 687
         ("pr", "view", "354", SLUG): NOT_FOUND,
-        ("issue", "view", "354", SLUG): issue_reply("CLOSED"),
+        ("issue", "view", "354", SLUG): issue_reply("OPEN"),
         ("pr", "view", "687", SLUG): NOT_FOUND,
         ("issue", "view", "687", SLUG): issue_reply("CLOSED"),
         # Orca card comment 669, linked issue 5
@@ -1195,7 +1195,11 @@ def test_issue_numbers_come_from_every_place_and_pull_request_numbers_are_droppe
     assert got[(SLUG, 669)][1] == ("Orca card comment",)
     assert got[(SLUG, 5)][1] == ("Orca linked issue",)
     assert (SLUG, 373) not in got  # the pull request number is dropped
-    assert [i.number for i in facts.open_issues] == [21, 373]
+    # 21 and 373 are open but named only in the text, so only the branch number counts
+    assert {(i.number, i.state) for i in facts.issues if i.number in (21, 373)} == {
+        (21, "OPEN"), (373, "OPEN"),
+    }  # fmt: skip
+    assert [i.number for i in facts.open_issues] == [354]
     assert_every_gh_call_names_its_repo(runner)
 
 
@@ -1205,12 +1209,18 @@ def test_a_failed_issue_lookup_is_recorded_and_none_found_passes(wc, runner_cls)
         ("pr", "view", "44", SLUG): NOT_FOUND
     }  # the issue view then fails (HTTP 502)
     runner = runner_cls(replies={"gh": gh_fake(wc, flaky)})
-    facts = wc.collect_issues(runner, SLUG, pr, "topic", "/w/plain")
+    facts = wc.collect_issues(runner, SLUG, pr, "topic-44", "/w/plain")
     assert facts.failures == (f"issue lookup failed: {SLUG}#44",)
     assert not facts.none_found
+    # named only in the text, the failed lookup is a note and the issue shows as UNKNOWN
+    facts = wc.collect_issues(runner, SLUG, pr, "topic", "/w/plain")
+    assert facts.failures == () and len(facts.notes) == 1
+    assert [(i.number, i.state) for i in facts.issues] == [(44, "UNKNOWN")]
+    assert facts.open_issues == [] and not facts.none_found
     # the pull request check itself fails
     runner = runner_cls(replies={"gh": gh_fake(wc, {})})
-    assert wc.collect_issues(runner, SLUG, pr, "topic", "/w/plain").failures
+    assert wc.collect_issues(runner, SLUG, pr, "topic-44", "/w/plain").failures
+    assert wc.collect_issues(runner, SLUG, pr, "topic", "/w/plain").notes
     # a known issue that cannot be found is a failure, not a pass
     pr2 = wc.PullRequest(
         9, "MERGED", "a" * 40, "x", "d", "t", "", (wc.IssueRef(None, 3),), "topic"
@@ -1258,8 +1268,17 @@ def test_a_reference_to_a_repo_that_is_not_ours_is_a_failed_lookup_and_never_run
     )
     runner = runner_cls(replies={"gh": gh_fake(wc, {})})
     facts = wc.collect_issues(runner, SLUG, pr, "topic", "/w/plain")
-    assert facts.failures and facts.issues == ()
+    # named only in the text: a note, shown as UNKNOWN, never counted
+    assert facts.failures == () and len(facts.notes) == 1
+    assert [i.state for i in facts.issues] == ["UNKNOWN"]
     assert runner.commands == []  # the runner refused it before any process
+    # a closing reference to that repo still fails closed
+    closing = dataclasses.replace(
+        pr, body="", closing=(wc.IssueRef("SuperClaude-Org/SuperClaude_Framework", 5),)
+    )
+    facts = wc.collect_issues(runner, SLUG, closing, "topic", "/w/plain")
+    assert facts.failures and facts.issues == ()
+    assert runner.commands == []
 
 
 def test_text_and_name_parsers(wc):
diff --git a/tests/worktree_cleanup/test_rules.py b/tests/worktree_cleanup/test_rules.py
index c144d5dab..cfec4b755 100644
--- a/tests/worktree_cleanup/test_rules.py
+++ b/tests/worktree_cleanup/test_rules.py
@@ -110,7 +110,7 @@ def case(wc, good, name):
         "after-unknown": (dataclasses.replace(good, after=wc.AfterPr("unknown", None)), 3, "HEAD is not the pull request's head"),
         "after-missing": (dataclasses.replace(good, after=None), 3, "HEAD is not the pull request's head"),
         "issue-open": (
-            dataclasses.replace(good, issues=wc.IssueFacts((wc.Issue("o/r", 21, "OPEN", ("x",)),), ())),
+            dataclasses.replace(good, issues=wc.IssueFacts((wc.Issue("o/r", 21, "OPEN", ("closing reference",)),), ())),
             4, "issue #21 is open",
         ),
         "issue-failed": (
@@ -818,15 +818,51 @@ def test_an_open_issue_keeps_the_worktree_through_each_of_the_four_places(
     pr = dataclasses.replace(base, closing=(wc.IssueRef(None, 31),))
     d = decided(pr, "topic", None, {("issue", "view", "31", SLUG): issue_reply("OPEN")})
     assert (d.rule, d.reason) == (4, "issue #31 is open")
-    # 2. a #N in the pull request body
-    pr = dataclasses.replace(base, body="Fixes #32.")
-    assert decided(pr, "topic", None, open_issue(32)).reason == "issue #32 is open"
-    # 3. a number in the branch name
+    # 2. a number in the branch name
     assert (
         decided(base, "docs-333-topic", None, open_issue(333)).reason
         == "issue #333 is open"
     )
-    # 4. Orca's card comment
+    # 3. a number in the folder name
+    runner = runner_cls(replies={"gh": gh_fake(wc, open_issue(335))})
+    found = wc.collect_issues(runner, SLUG, base, "topic", "/w/wts/issue-335")
+    d = wc.decide(dataclasses.replace(good, issues=found))
+    assert (d.rule, d.reason) == (4, "issue #335 is open")
+    # a closed issue in a counted place does not keep it
+    closed = {
+        ("pr", "view", "333", SLUG): NOT_FOUND,
+        ("issue", "view", "333", SLUG): issue_reply("CLOSED"),
+    }
+    assert decided(base, "docs-333-topic", None, closed).decision == "removable"
+
+
+def test_an_open_issue_named_only_by_a_mention_does_not_keep_the_worktree(
+    wc, runner_cls, good
+):
+    def inputs(pr, branch, orca_row, table):
+        runner = runner_cls(replies={"gh": gh_fake(wc, table)})
+        found = wc.collect_issues(runner, SLUG, pr, branch, "/w/wts/plain", orca_row)
+        return dataclasses.replace(good, issues=found)
+
+    def open_issue(n):
+        return {
+            ("pr", "view", str(n), SLUG): NOT_FOUND,
+            ("issue", "view", str(n), SLUG): issue_reply("OPEN"),
+        }
+
+    base = good.pr_lookup.pr
+    # a #N in the pull request body: removable, and the table still shows it
+    inp = inputs(
+        dataclasses.replace(base, body="Fixes #32."), "topic", None, open_issue(32)
+    )
+    assert wc.decide(inp).decision == "removable"
+    assert wc.table_row(inp, wc.decide(inp))["issues"] == "#32 OPEN"
+    # a number in the title
+    inp = inputs(
+        dataclasses.replace(base, title="Part of #36"), "topic", None, open_issue(36)
+    )
+    assert wc.decide(inp).decision == "removable"
+    # Orca's card comment
     card = dataclasses.replace(
         wc.parse_orca_worktrees(
             (
@@ -837,23 +873,97 @@ def test_an_open_issue_keeps_the_worktree_through_each_of_the_four_places(
         ).items[0],
         comment="sc:issue IronbellyOrg/IronClaude#34",
     )
-    assert decided(base, "topic", card, open_issue(34)).reason == "issue #34 is open"
-    # a closed issue in the same place does not keep it
-    closed = {
-        ("pr", "view", "34", SLUG): NOT_FOUND,
-        ("issue", "view", "34", SLUG): issue_reply("CLOSED"),
+    inp = inputs(base, "topic", card, open_issue(34))
+    assert wc.decide(inp).decision == "removable"
+    assert wc.table_row(inp, wc.decide(inp))["issues"] == "#34 OPEN"
+    # the Orca linked issue is not counted either
+    linked = dataclasses.replace(card, comment="", linked_issue=(None, 37))
+    assert (
+        wc.decide(inputs(base, "topic", linked, open_issue(37))).decision == "removable"
+    )
+    # the same issue as a body mention and in the branch name keeps the worktree
+    both = dataclasses.replace(base, body="Fixes #333.")
+    inp = inputs(both, "docs-333-topic", None, open_issue(333))
+    assert wc.decide(inp).reason == "issue #333 is open"
+    # a text that names #917 and #924, branch issue-926, 926 closed: removable
+    table = {
+        **open_issue(917),
+        **open_issue(924),
+        ("pr", "view", "926", SLUG): NOT_FOUND,
+        ("issue", "view", "926", SLUG): issue_reply("CLOSED"),
     }
-    assert decided(base, "topic", card, closed).decision == "removable"
+    text = dataclasses.replace(base, body="Follows #917 and #924.")
+    assert wc.decide(inputs(text, "issue-926", None, table)).decision == "removable"
+
+
+def test_an_open_issue_named_only_by_an_orca_reference_does_not_keep_the_worktree(
+    wc, runner_cls, good
+):
+    # issue 38 is in no branch name, folder name, closing reference or text: only Orca's reference list has it
+    reply = json.dumps(
+        {
+            "id": "00000000-0000-4000-8000-000000000003",
+            "ok": True,
+            "result": {
+                "references": [
+                    {
+                        "id": "ref-1",
+                        "kind": "issue",
+                        "number": 38,
+                        "title": "linked issue",
+                        "url": f"https://github.com/{SLUG}/issues/38",
+                    }
+                ]
+            },
+        }
+    )
+    table = {("issue", "view", "38", SLUG): issue_reply("OPEN")}
+    runner = runner_cls(replies={"gh": gh_fake(wc, table)})
+    found = wc.collect_issues(
+        runner,
+        SLUG,
+        good.pr_lookup.pr,
+        "topic",
+        "/w/wts/plain",
+        None,
+        wc.parse_orca_references(reply),
+    )
+    assert [(i.number, i.state, i.sources) for i in found.issues] == [
+        (38, "OPEN", ("Orca reference",))
+    ]
+    inp = dataclasses.replace(good, issues=found)
+    assert wc.decide(inp).decision == "removable"
+    assert wc.table_row(inp, wc.decide(inp))["issues"] == "#38 OPEN"
 
 
 def test_an_issue_lookup_that_fails_keeps_the_worktree(wc, runner_cls, good):
+    # a closing reference, a branch number and a folder number fail closed
+    no_pr = {("pr", "view", "44", SLUG): NOT_FOUND}
+    closing = dataclasses.replace(good.pr_lookup.pr, closing=(wc.IssueRef(None, 44),))
+    plain = good.pr_lookup.pr
+    for pr, branch, folder, table in (
+        (closing, "topic", "/w/wts/plain", {}),
+        (plain, "docs-44-x", "/w/wts/plain", no_pr),
+        (plain, "topic", "/w/wts/issue-44", no_pr),
+    ):
+        runner = runner_cls(replies={"gh": gh_fake(wc, table)})
+        found = wc.collect_issues(runner, SLUG, pr, branch, folder)
+        d = wc.decide(dataclasses.replace(good, issues=found))
+        assert (d.rule, d.reason) == (4, f"issue lookup failed: {SLUG}#44")
+
+
+def test_a_failed_lookup_of_a_mention_is_a_note_and_the_table_says_unknown(
+    wc, runner_cls, good
+):
     runner = runner_cls(
         replies={"gh": gh_fake(wc, {("pr", "view", "44", SLUG): NOT_FOUND})}
     )
     pr = dataclasses.replace(good.pr_lookup.pr, body="see #44")
     found = wc.collect_issues(runner, SLUG, pr, "topic", "/w/wts/plain")
-    d = wc.decide(dataclasses.replace(good, issues=found))
-    assert (d.rule, d.reason) == (4, f"issue lookup failed: {SLUG}#44")
+    assert found.failures == () and len(found.notes) == 1
+    inp = dataclasses.replace(good, issues=found)
+    assert wc.decide(inp).decision == "removable"
+    assert wc.table_row(inp, wc.decide(inp))["issues"] == "#44 UNKNOWN"
 
 
 def test_rule_4_none_found_passes_and_the_table_says_so(wc, runner_cls, good):
diff --git a/tests/worktree_cleanup/test_verbs.py b/tests/worktree_cleanup/test_verbs.py
index 67711fb33..610bdd9c0 100644
--- a/tests/worktree_cleanup/test_verbs.py
+++ b/tests/worktree_cleanup/test_verbs.py
@@ -866,9 +866,9 @@ def test_a_label_that_contradicts_the_pull_request_is_kept_with_exit_64(
     assert "contradicts label landed-pr5" in capsys.readouterr().err
 
 
-def two_prs(world, wc, body_of_closed):
+def two_prs(world, wc, body_of_closed, closing=()):
     """Branch ``old`` with an older closed pull request 5 and a newer merged pull request 9;
-    only pull request 5 can name an issue (#44, open) and only in its body."""
+    only pull request 5 can name an issue (#44, open), in its body or as a closing reference."""
     path = world.add("old", state="")
     head = world.head("old")
 
@@ -876,7 +876,7 @@ def two_prs(world, wc, body_of_closed):
         return {
             "number": number, "state": state, "headRefOid": head, "headRefName": "old",
             "author": {"login": "example-user"}, "mergedAt": merged, "title": "t",
-            "body": body, "closingIssuesReferences": [],
+            "body": body, "closingIssuesReferences": list(closing) if number == 5 else [],
         }  # fmt: skip
 
     older = row(5, "CLOSED", None, body_of_closed)
@@ -897,15 +897,20 @@ def two_prs(world, wc, body_of_closed):
     return path
 
 
-def test_an_issue_named_only_by_the_label_pull_request_keeps_the_worktree(
+def test_an_issue_closed_by_the_label_pull_request_keeps_the_worktree(
     wc, world, capsys
 ):
-    two_prs(world, wc, "see #44")
+    two_prs(world, wc, "", closing=[{"number": 44}])
     assert world.run("retire", "old", "--as", "closed-pr5") == 64
     assert "issue #44 is open" in capsys.readouterr().err
     assert world.removal_commands() == []
 
 
+def test_an_issue_only_mentioned_in_the_label_pull_request_does_not_keep_it(wc, world):
+    two_prs(world, wc, "see #44")
+    assert world.run("retire", "old", "--as", "closed-pr5") == 0
+
+
 def test_the_same_worktree_without_that_reference_is_still_removable(wc, world):
     two_prs(world, wc, "nothing to see")
     assert world.run("retire", "old", "--as", "closed-pr5") == 0

Codegraph context
index_state: fresh
checked_at: 2026-12-21T21:34:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1342
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1342
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the dependents of changed symbols were not listed beyond the diff.
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/tests/worktree_cleanup/test_rules.py b/tests/worktree_cleanup/test_rules.py
index 6ca2ba1cf..cfec4b755 100644
--- a/tests/worktree_cleanup/test_rules.py
+++ b/tests/worktree_cleanup/test_rules.py
@@ -852,11 +852,15 @@ def test_an_open_issue_named_only_by_a_mention_does_not_keep_the_worktree(
 
     base = good.pr_lookup.pr
     # a #N in the pull request body: removable, and the table still shows it
-    inp = inputs(dataclasses.replace(base, body="Fixes #32."), "topic", None, open_issue(32))
+    inp = inputs(
+        dataclasses.replace(base, body="Fixes #32."), "topic", None, open_issue(32)
+    )
     assert wc.decide(inp).decision == "removable"
     assert wc.table_row(inp, wc.decide(inp))["issues"] == "#32 OPEN"
     # a number in the title
-    inp = inputs(dataclasses.replace(base, title="Part of #36"), "topic", None, open_issue(36))
+    inp = inputs(
+        dataclasses.replace(base, title="Part of #36"), "topic", None, open_issue(36)
+    )
     assert wc.decide(inp).decision == "removable"
     # Orca's card comment
     card = dataclasses.replace(
@@ -874,7 +878,9 @@ def test_an_open_issue_named_only_by_a_mention_does_not_keep_the_worktree(
     assert wc.table_row(inp, wc.decide(inp))["issues"] == "#34 OPEN"
     # the Orca linked issue is not counted either
     linked = dataclasses.replace(card, comment="", linked_issue=(None, 37))
-    assert wc.decide(inputs(base, "topic", linked, open_issue(37))).decision == "removable"
+    assert (
+        wc.decide(inputs(base, "topic", linked, open_issue(37))).decision == "removable"
+    )
     # the same issue as a body mention and in the branch name keeps the worktree
     both = dataclasses.replace(base, body="Fixes #333.")
     inp = inputs(both, "docs-333-topic", None, open_issue(333))
@@ -890,6 +896,46 @@ def test_an_open_issue_named_only_by_a_mention_does_not_keep_the_worktree(
     assert wc.decide(inputs(text, "issue-926", None, table)).decision == "removable"
 
 
+def test_an_open_issue_named_only_by_an_orca_reference_does_not_keep_the_worktree(
+    wc, runner_cls, good
+):
+    # issue 38 is in no branch name, folder name, closing reference or text: only Orca's reference list has it
+    reply = json.dumps(
+        {
+            "id": "00000000-0000-4000-8000-000000000003",
+            "ok": True,
+            "result": {
+                "references": [
+                    {
+                        "id": "ref-1",
+                        "kind": "issue",
+                        "number": 38,
+                        "title": "linked issue",
+                        "url": f"https://github.com/{SLUG}/issues/38",
+                    }
+                ]
+            },
+        }
+    )
+    table = {("issue", "view", "38", SLUG): issue_reply("OPEN")}
+    runner = runner_cls(replies={"gh": gh_fake(wc, table)})
+    found = wc.collect_issues(
+        runner,
+        SLUG,
+        good.pr_lookup.pr,
+        "topic",
+        "/w/wts/plain",
+        None,
+        wc.parse_orca_references(reply),
+    )
+    assert [(i.number, i.state, i.sources) for i in found.issues] == [
+        (38, "OPEN", ("Orca reference",))
+    ]
+    inp = dataclasses.replace(good, issues=found)
+    assert wc.decide(inp).decision == "removable"
+    assert wc.table_row(inp, wc.decide(inp))["issues"] == "#38 OPEN"
+
+
 def test_an_issue_lookup_that_fails_keeps_the_worktree(wc, runner_cls, good):
     # a closing reference, a branch number and a folder number fail closed
     no_pr = {("pr", "view", "44", SLUG): NOT_FOUND}

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T6.AC1 at=tests/worktree_cleanup/test_rules.py:839-890 anchor="an OPEN issue named only in the title, body, Orca card comment or Orca reference gives a removable worktree whose table cell still shows it" chk=y,n,n,n family=orca-reference-only-test fix=add a case where the open issue comes only from an Orca reference (source "Orca reference"), pass the references to collect_issues, check decide gives removable and table_row shows "#N OPEN" first=A1 origin=new: no test names an Orca reference as the only source of an open issue; the inputs helper in test_rules.py does not pass references, and the one Orca reference in test_facts.py also appears in the folder name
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
