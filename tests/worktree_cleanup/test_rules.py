"""Task 6: the nine rules, their reasons, and the table. All facts are built by hand;
``decide`` is pure, so no process, folder or network is touched here."""

from __future__ import annotations

import dataclasses
import json

import pytest

NOW = 2_000_000_000.0
DAY = 86400.0


@pytest.fixture
def good(wc):
    """Facts for a worktree that passes every rule."""
    wt = wc.GitWorktree(
        "/w/wts/topic", "/w/main", "a" * 40, "topic", False, False, False, False, False
    )
    facts = wc.WorktreeFacts(
        worktree=wt,
        head="a" * 40,
        origin=wc.OriginInfo("IronbellyOrg", "IronClaude"),
        state=wc.LocalState(),
        last_commit_ts=NOW - 20 * DAY,
        git_file_mtime=NOW - 20 * DAY,
        created_ts=NOW - 30 * DAY,
        size_bytes=3 * 1024 * 1024,
        git_dir="/w/main/.git/worktrees/topic",
    )
    pr = wc.PullRequest(
        9, "MERGED", "a" * 40, "x", "2026-11-01T00:00:00Z", "t", "", (), "topic"
    )
    return wc.RuleInputs(
        facts=facts,
        now=NOW,
        pr_lookup=wc.PrLookup(True, pr),
        landed=wc.Landed("MERGED", "installed copy"),
        after=wc.AfterPr("same", 0),
        issues=wc.IssueFacts((), ()),
        procs=wc.ProcScan(True, ()),
    )


def with_facts(wc, inp, **change):
    return dataclasses.replace(inp, facts=dataclasses.replace(inp.facts, **change))


def with_wt(wc, inp, **change):
    wt = dataclasses.replace(inp.facts.worktree, **change)
    return with_facts(wc, inp, worktree=wt)


def orca(wc, **change):
    base = dict(
        worktree_id="w", selector="id:w", path="/w/wts/topic", branch="b", repo="r",
        last_activity_ms=None, is_pinned=False, live_terminal_count=0, linked_pr_hint=None, comment="",
    )  # fmt: skip
    base.update(change)
    return wc.OrcaWorktree(**base)


def state(wc, **change):
    return dataclasses.replace(wc.LocalState(), **change)


def test_a_worktree_that_passes_everything_is_removable(wc, good):
    d = wc.decide(good)
    assert (d.decision, d.rule, d.reason, d.note) == ("removable", None, "", "")
    assert d.saved_copy == "none needed"


def test_decide_is_pure_and_repeatable(wc, good, never_run_runner):
    assert wc.decide(good) == wc.decide(good)
    assert wc.decide(dataclasses.replace(good, own_folder=True)) == wc.decide(
        dataclasses.replace(good, own_folder=True)
    )
    assert never_run_runner.commands == []


def case(wc, good, name):
    """One worktree that fails only one rule: (inputs, rule number, reason)."""
    s = lambda **c: with_facts(wc, good, state=state(wc, **c))  # noqa: E731
    pr = lambda **c: dataclasses.replace(  # noqa: E731
        good, pr_lookup=wc.PrLookup(True, dataclasses.replace(good.pr_lookup.pr, **c))
    )
    cases = {
        "main": (with_wt(wc, good, is_main=True), 1, "main checkout"),
        "origin-not-ours": (with_facts(wc, good, origin=wc.OriginInfo("Other", "x")), 1, "not our repo"),
        "origin-unknown": (with_facts(wc, good, origin=None), 1, "not our repo"),
        "origin-unread": (
            with_facts(wc, good, origin=None, origin_unread="git remote get-url origin exited with 128"),
            1, "origin lookup failed: git remote get-url origin exited with 128",
        ),
        "own-folder": (dataclasses.replace(good, own_folder=True), 1, "this is where the script runs"),
        "locked": (with_wt(wc, good, locked=True), 1, "locked"),
        "missing": (with_facts(wc, good, present=False), 1, "folder missing (reported only)"),
        "guard": (with_wt(wc, good, path="/w/wts/orca-port-x"), 1, "on the name guard (infrastructure folder)"),
        "detached": (with_wt(wc, good, detached=True, branch=None), 1, "detached HEAD"),
        "no-pr": (dataclasses.replace(good, pr_lookup=wc.PrLookup(True, None)), 2, "no pull request"),
        "pr-lookup": (dataclasses.replace(good, pr_lookup=wc.PrLookup(False, None, "boom")), 2, "pull request lookup failed: boom"),
        "pr-open": (pr(state="OPEN"), 2, "pull request #9 is open"),
        "pr-closed": (pr(state="CLOSED"), 2, "pull request #9 closed, not merged"),
        "landed-unknown": (dataclasses.replace(good, landed=wc.Landed("UNKNOWN", "x")), 2, "landed check said UNKNOWN"),
        "landed-missing": (dataclasses.replace(good, landed=None), 2, "landed check said UNKNOWN"),
        "landed-open": (dataclasses.replace(good, landed=wc.Landed("OPEN", "x")), 2, "pull request #9 is open"),
        "after-3": (dataclasses.replace(good, after=wc.AfterPr("ahead", 3)), 3, "3 commits after the pull request"),
        "after-1": (dataclasses.replace(good, after=wc.AfterPr("ahead", 1)), 3, "1 commit after the pull request"),
        "after-unknown": (dataclasses.replace(good, after=wc.AfterPr("unknown", None)), 3, "HEAD is not the pull request's head"),
        "after-missing": (dataclasses.replace(good, after=None), 3, "HEAD is not the pull request's head"),
        "issue-open": (
            dataclasses.replace(good, issues=wc.IssueFacts((wc.Issue("o/r", 21, "OPEN", ("closing reference",)),), ())),
            4, "issue #21 is open",
        ),
        "issue-failed": (
            dataclasses.replace(good, issues=wc.IssueFacts((), ("issue lookup failed: o/r#4",))),
            4, "issue lookup failed: o/r#4",
        ),
        "issue-missing": (dataclasses.replace(good, issues=None), 4, "issue lookup failed"),
        "changed": (
            s(changed_tracked=["a", "b"]),
            5,
            "2 changed tracked files; --as <label> saves them as a patch",
        ),
        "untracked": (s(untracked_outside_dev=["a"]), 5, "1 untracked file outside .dev"),
        "ignored-local": (s(ignored_unknown=[".env", "x.key"]), 5, "ignored local state: .env, x.key"),
        "state-unread": (with_facts(wc, good, state=None), 5, "ignored local state: git status could not be read"),
        "save-failed": (
            dataclasses.replace(with_facts(wc, good, state=state(wc, untracked_dev=[".dev/a"])), save_state="failed: push refused"),
            5, "saved copy failed: push refused",
        ),
        "save-unset": (with_facts(wc, good, state=state(wc, ignored_dev=[".dev/a"])), 5, "saved copy failed: no save state for the .dev files"),
        "process": (
            dataclasses.replace(good, procs=wc.ProcScan(True, ((412, "/w/wts/topic/sub", "node"),))),
            6, "in use: process 412 (node)",
        ),
        "scan-failed": (dataclasses.replace(good, procs=wc.ProcScan(False, failure="pid 5: boom")), 6, None),
        "no-scan": (dataclasses.replace(good, procs=None), 6, None),
        "nested": (with_facts(wc, good, nested_checkouts=["inner/.git"]), 6, "holds another checkout"),
        "operation": (with_facts(wc, good, operations=["MERGE_HEAD"]), 6, "git operation in progress"),
        "unread-folder": (with_facts(wc, good, failures=["3 folder entries could not be read"]), 6, "in use: the folder or its git folder could not be read in full"),
        "git-dir-unread": (with_facts(wc, good, git_dir=None), 6, "in use: the folder or its git folder could not be read in full"),
        "missing-real": (with_facts(wc, good, present=False, origin=None, head=None, state=None, git_dir=None), 1, "folder missing (reported only)"),
        "created-unknown": (with_facts(wc, good, created_ts=None), 7, "created time unknown (needs 7)"),
        "idle": (with_facts(wc, good, git_file_mtime=NOW - 2 * DAY, last_commit_ts=NOW - 3 * DAY), 7, "idle 2 days (needs 7)"),
        "idle-unknown": (with_facts(wc, good, git_file_mtime=None, last_commit_ts=None), 7, "idle time unknown (needs 7)"),
        "young": (with_facts(wc, good, created_ts=NOW - 3 * DAY), 7, "created 3 days ago (needs 7)"),
        "pinned": (dataclasses.replace(good, orca=orca(wc, is_pinned=True)), 8, "pinned in Orca"),
        "keep-file": (with_facts(wc, good, keep_file=True), 8, "keep file present"),
    }  # fmt: skip
    return cases[name]


CASE_NAMES = [
    "main", "origin-not-ours", "origin-unknown", "origin-unread", "own-folder", "locked", "missing", "guard", "detached",
    "no-pr", "pr-lookup", "pr-open", "pr-closed", "landed-unknown", "landed-missing", "landed-open",
    "after-3", "after-1", "after-unknown", "after-missing", "issue-open", "issue-failed", "issue-missing",
    "changed", "untracked", "ignored-local", "state-unread", "save-failed", "save-unset",
    "process", "scan-failed", "no-scan", "nested", "operation", "unread-folder", "git-dir-unread",
    "missing-real", "created-unknown",
    "idle", "idle-unknown", "young", "pinned", "keep-file",
]  # fmt: skip


def test_rule_5_ignores_the_uv_cache_and_generated_superclaude_gitignore(wc, good):
    raw = "\0".join(["!! .superclaude/.gitignore", "!! relative-home/.cache/uv/x", ""])
    clean = with_facts(wc, good, state=wc.classify_status(raw))
    assert wc._rule5(clean) is None
    other = with_facts(wc, good, state=wc.classify_status(raw + "!! .env\0"))
    assert wc._rule5(other) == "ignored local state: .env"


@pytest.mark.parametrize("name", CASE_NAMES)
def test_failing_only_one_rule_keeps_the_worktree_with_that_reason(wc, good, name):
    inp, rule, reason = case(wc, good, name)
    d = wc.decide(inp)
    assert d.decision == "kept" and d.rule == rule
    if reason is not None:
        assert d.reason == reason
    else:
        assert d.reason.startswith("in use: the process scan failed")


def test_a_missing_origin_is_a_verdict_but_an_unread_origin_is_not(wc, good):
    gone = wc.decide(with_facts(wc, good, origin=None))
    assert (gone.reason, gone.unread) == ("not our repo", False)
    unread = wc.decide(with_facts(wc, good, origin=None, origin_unread="exit 128"))
    assert unread.reason.startswith("origin lookup failed") and unread.unread is True


def test_an_unreadable_orca_list_keeps_the_worktree_and_is_a_lookup_failure(wc, good):
    d = wc.decide(dataclasses.replace(good, orca_known=False))
    assert (d.decision, d.rule, d.unread) == ("kept", 8, True)
    assert d.reason == "Orca unavailable, so whether it is pinned is unknown"
    # a worktree that Orca simply does not list, with a readable list, is still fine
    assert (
        wc.decide(dataclasses.replace(good, orca=None, orca_known=True)).decision
        == "removable"
    )


@pytest.mark.parametrize(
    "name",
    [
        "origin-unread", "pr-lookup", "landed-unknown", "landed-missing", "after-unknown", "after-missing",
        "issue-failed", "issue-missing", "state-unread", "scan-failed", "no-scan",
        "unread-folder", "git-dir-unread", "idle-unknown", "created-unknown",
    ],
)  # fmt: skip
def test_a_reason_caused_by_an_unreadable_fact_is_flagged_unread(wc, good, name):
    inp, _rule, _reason = case(wc, good, name)
    d = wc.decide(inp)
    assert d.decision == "kept" and d.unread is True, d.reason


@pytest.mark.parametrize(
    "name",
    [
        "main", "origin-not-ours", "own-folder", "locked", "no-pr", "pr-open", "pr-closed",
        "after-3", "issue-open", "changed", "untracked", "ignored-local", "process", "nested",
        "operation", "idle", "young", "pinned", "keep-file",
    ],
)  # fmt: skip
def test_a_plain_verdict_is_not_flagged_unread(wc, good, name):
    inp, _rule, _reason = case(wc, good, name)
    d = wc.decide(inp)
    assert d.decision == "kept" and d.unread is False, d.reason


def test_the_first_failed_rule_is_the_one_shown(wc, good):
    inp = dataclasses.replace(
        with_facts(wc, good, keep_file=True, state=state(wc, changed_tracked=["a"])),
        pr_lookup=wc.PrLookup(True, None),
        own_folder=True,
    )
    d = wc.decide(inp)
    assert (d.rule, d.reason) == (1, "this is where the script runs")
    inp = dataclasses.replace(inp, own_folder=False)
    assert wc.decide(inp).rule == 2
    inp = dataclasses.replace(inp, pr_lookup=good.pr_lookup)
    assert wc.decide(inp).rule == 5


def test_reasons_are_the_strings_of_the_spec(wc):
    """Every reason the spec table names for rules 1 to 9 appears in the rule code."""
    import inspect

    text = (
        inspect.getsource(wc._rule1)
        + inspect.getsource(wc._rule2)
        + inspect.getsource(wc._rule3)
    )
    for words in ("main checkout", "not our repo", "this is where the script runs", "locked",
                  "folder missing (reported only)", "detached HEAD", "no pull request", "is open",
                  "closed, not merged", "landed check said UNKNOWN", "after the pull request",
                  "HEAD is not the pull request's head"):  # fmt: skip
        assert words in text, words
    text = (
        inspect.getsource(wc._rule4)
        + inspect.getsource(wc._rule5)
        + inspect.getsource(wc._rule6)
        + inspect.getsource(wc._rule7)
        + inspect.getsource(wc._rule8)
    )
    assert wc.SHADOW_UNPUSHED == "shadow results not on GitHub"
    for words in ("is open", "issue lookup failed", "changed tracked file", "untracked file", "outside .dev",
                  "ignored local state:", "saved copy failed:", "in use: process", "holds another checkout",
                  "git operation in progress", "(needs", "pinned in Orca", "keep file present"):  # fmt: skip
        assert words in text, words


# -- rule 6: terminals, the save state, the dry run -------------------------------------------------


def test_a_process_inside_with_orca_terminals_open_passes_rule_6_with_the_note(
    wc, good
):
    inside = wc.ProcScan(True, ((7, "/w/wts/topic", "claude"),))
    inp = dataclasses.replace(good, procs=inside, orca=orca(wc, live_terminal_count=2))
    d = wc.decide(inp)
    assert (
        d.decision == "removable"
        and d.note == "its Orca terminals will be closed first"
    )
    # the same process without an Orca terminal fails rule 6
    d = wc.decide(
        dataclasses.replace(good, procs=inside, orca=orca(wc, live_terminal_count=0))
    )
    assert (d.decision, d.rule, d.reason) == ("kept", 6, "in use: process 7 (claude)")
    d = wc.decide(dataclasses.replace(good, procs=inside, orca=None))
    assert (d.rule, d.reason) == (6, "in use: process 7 (claude)")
    # terminals but no process: still the note
    d = wc.decide(dataclasses.replace(good, orca=orca(wc, live_terminal_count=1)))
    assert d.decision == "removable" and d.note == wc.TERMINALS_NOTE
    # terminals do not excuse another checkout or an operation, or a failed scan
    busy = with_facts(wc, good, operations=["index.lock"])
    assert (
        wc.decide(
            dataclasses.replace(
                busy, procs=inside, orca=orca(wc, live_terminal_count=2)
            )
        ).rule
        == 6
    )
    failed = wc.ProcScan(False, failure="x")
    assert (
        wc.decide(
            dataclasses.replace(
                good, procs=failed, orca=orca(wc, live_terminal_count=2)
            )
        ).rule
        == 6
    )


def test_a_process_in_a_sibling_folder_is_not_inside(wc, good):
    near = wc.ProcScan(True, ((7, "/w/wts/topic-2", "x"),))
    assert wc.decide(dataclasses.replace(good, procs=near)).decision == "removable"


@pytest.mark.parametrize(
    "files,save,decision,cell",
    [
        ({}, "not needed", "removable", "none needed"),
        ({"untracked_dev": [".dev/a"]}, "needed", "removable", "needed"),
        ({"ignored_dev": [".dev/a"]}, "verified", "removable", "saved and checked"),
        ({"untracked_dev": [".dev/a"]}, "failed: copy differs", "kept", "failed"),
    ],
)
def test_dev_files_need_a_verified_save_and_the_dry_run_shows_needed(
    wc, good, files, save, decision, cell
):
    inp = dataclasses.replace(
        with_facts(wc, good, state=state(wc, **files)), save_state=save
    )
    d = wc.decide(inp)
    assert (d.decision, d.saved_copy) == (decision, cell)


def test_a_failed_rule_before_the_save_still_shows_the_saved_copy_cell(wc, good):
    inp = dataclasses.replace(
        with_facts(wc, good, state=state(wc, untracked_dev=[".dev/a"])),
        pr_lookup=wc.PrLookup(True, None),
        save_state="needed",
    )
    d = wc.decide(inp)
    assert d.rule == 2 and d.saved_copy == "needed"


# -- the table -----------------------------------------------------------------------------------------


def make_rows(wc, good):
    inp_a = dataclasses.replace(good, orca=orca(wc, live_terminal_count=1))
    inp_b = dataclasses.replace(good, own_folder=True)
    rows = [wc.table_row(i, wc.decide(i), "IronClaude") for i in (inp_a, inp_b)]
    return rows


def test_the_markdown_table_has_the_eleven_columns_and_the_json_the_same_rows(wc, good):
    rows = make_rows(wc, good)
    assert len(wc.TABLE_COLUMNS) == 11
    md = wc.render_markdown(rows).splitlines()
    assert (
        md[0]
        == "| repo | folder | branch | in orca | pull request | issues | idle days | size | saved copy | decision | reason |"
    )
    assert md[1] == "|" + "|".join(["---"] * 11) + "|"
    assert len(md) == 2 + len(rows)
    for line, row in zip(md[2:], rows):
        assert line.count(" | ") == 10
        assert row["decision"] in line and row["folder"] in line
    doc = json.loads(wc.render_json(rows))
    assert doc["columns"] == list(wc.TABLE_COLUMNS)
    assert doc["rows"] == rows
    assert all(set(r) == set(wc.TABLE_COLUMNS) for r in doc["rows"])


def test_row_cells_for_a_removable_and_a_kept_worktree(wc, good):
    a, b = make_rows(wc, good)
    assert a == {
        "repo": "IronClaude", "folder": "topic", "branch": "topic", "in_orca": "yes",
        "pull_request": "#9 MERGED", "issues": "none found", "idle_days": "20.0", "size": "3.0 MB",
        "saved_copy": "none needed", "decision": "removable", "reason": "its Orca terminals will be closed first",
    }  # fmt: skip
    assert (
        b["decision"] == "kept"
        and b["reason"] == "this is where the script runs"
        and b["in_orca"] == "no"
    )


def test_row_cells_for_failed_lookups_and_unknowns(wc, good):
    inp = dataclasses.replace(
        with_facts(
            wc,
            good,
            size_bytes=None,
            git_file_mtime=None,
            last_commit_ts=None,
            worktree=dataclasses.replace(
                good.facts.worktree, detached=True, branch=None
            ),
        ),
        pr_lookup=wc.PrLookup(False, None, "x"),
        issues=wc.IssueFacts(
            (wc.Issue("o/r", 4, "CLOSED", ()),), ("issue lookup failed: o/r#5",)
        ),
    )
    row = wc.table_row(inp, wc.decide(inp))
    assert (
        row["pull_request"],
        row["issues"],
        row["idle_days"],
        row["size"],
        row["branch"],
    ) == (
        "lookup failed",
        "#4 CLOSED, lookup failed",
        "?",
        "?",
        "(detached)",
    )
    assert row["repo"] == "main"
    none = dataclasses.replace(inp, pr_lookup=wc.PrLookup(True, None), issues=None)
    assert wc.table_row(none, wc.decide(none))["issues"] == "lookup failed"
    assert wc.table_row(none, wc.decide(none))["pull_request"] == "none"


def test_markdown_cells_never_break_the_table(wc, good):
    row = dict(make_rows(wc, good)[0], reason="a | b\nc")
    line = wc.render_markdown([row]).splitlines()[2]
    assert line.count("|") == 12 and "\n" not in line.strip()
    assert wc.render_markdown([]).count("\n") == 2


@pytest.mark.parametrize(
    "size,text",
    [
        (None, "?"),
        (0, "0 B"),
        (1023, "1023 B"),
        (1536, "1.5 KB"),
        (5 * 1024**3, "5.0 GB"),
        (3000 * 1024**3, "3000.0 GB"),
    ],
)
def test_size_text(wc, size, text):
    assert wc._size_text(size) == text


# --- Task 8: the removal and keep cases, on real throwaway facts ---------------------------------
#
# Each case below builds the facts from a real throwaway worktree (or from fake gh replies for
# the issue places) and changes one thing; the reason text is asserted, not only the decision.

from .conftest import git_in  # noqa: E402
from .test_facts import facts_for, gh_fake, issue_reply, write  # noqa: E402

SLUG = "IronbellyOrg/IronClaude"
NOT_FOUND = (
    1,
    "",
    "GraphQL: Could not resolve to an issue or pull request with the number",
)
OLD = {
    "git_file_mtime": NOW - 20 * DAY,
    "last_commit_ts": NOW - 20 * DAY,
    "created_ts": NOW - 30 * DAY,
}


def real_inputs(wc, runner_cls, repo, name, good, mutate=None, **change):
    """Inputs whose local facts come from a real throwaway worktree made old enough to pass rule 7."""
    path = repo.add_worktree(name)
    if mutate:
        mutate(path)
    _, facts = facts_for(wc, runner_cls, repo, path)
    facts = dataclasses.replace(
        facts, origin=wc.OriginInfo("IronbellyOrg", "IronClaude"), **OLD
    )
    facts = dataclasses.replace(facts, **change)
    return dataclasses.replace(good, facts=facts, after=wc.AfterPr("same", 0))


def test_removable_case_merged_clean_idle_8_days_no_process_no_terminal_issue_closed(
    wc, runner_cls, throwaway_repo, good
):
    inp = real_inputs(
        wc,
        runner_cls,
        throwaway_repo,
        "removable",
        good,
        git_file_mtime=NOW - 8 * DAY,
        last_commit_ts=NOW - 8 * DAY,
    )
    inp = dataclasses.replace(
        inp,
        issues=wc.IssueFacts(
            (wc.Issue("o/r", 5, "CLOSED", ("closing reference",)),), ()
        ),
    )
    d = wc.decide(inp)
    assert (d.decision, d.reason, d.note) == ("removable", "", "")
    row = wc.table_row(inp, d, "IronClaude")
    assert row["issues"] == "#5 CLOSED" and row["idle_days"] == "8.0"


@pytest.mark.parametrize(
    "name",
    ["orca-port-evidence", "orca-recipe-x", "orca-pristine-y", "orca-old-patched"],
)
def test_the_name_guard_keeps_infrastructure_folders(
    wc, runner_cls, throwaway_repo, good, name
):
    d = wc.decide(real_inputs(wc, runner_cls, throwaway_repo, name, good))
    assert (d.decision, d.rule, d.reason) == (
        "kept",
        1,
        "on the name guard (infrastructure folder)",
    )


def test_coder_orca_port_is_not_caught_by_the_name_guard(
    wc, runner_cls, throwaway_repo, good
):
    assert (
        wc.decide(
            real_inputs(wc, runner_cls, throwaway_repo, "coder-orca-port", good)
        ).decision
        == "removable"
    )


def test_a_real_main_checkout_is_kept(wc, runner_cls, throwaway_repo, good):
    _, facts = facts_for(wc, runner_cls, throwaway_repo, throwaway_repo.main)
    facts = dataclasses.replace(facts, origin=wc.OriginInfo("IronbellyOrg", "x"), **OLD)
    d = wc.decide(dataclasses.replace(good, facts=facts))
    assert (d.rule, d.reason) == (1, "main checkout")


def test_a_real_detached_head_and_a_real_locked_worktree_are_kept(
    wc, runner_cls, throwaway_repo, good
):
    wts = throwaway_repo.add_standard_worktrees()
    for name, reason in (("detached", "detached HEAD"), ("locked", "locked")):
        _, facts = facts_for(wc, runner_cls, throwaway_repo, wts[name])
        facts = dataclasses.replace(
            facts, origin=wc.OriginInfo("IronbellyOrg", "x"), **OLD
        )
        d = wc.decide(dataclasses.replace(good, facts=facts))
        assert (d.rule, d.reason) == (1, reason), name


def test_a_folder_that_is_gone_is_reported_and_never_pruned(
    wc, runner_cls, throwaway_repo, good
):
    import shutil

    path = throwaway_repo.add_worktree("vanished")
    shutil.rmtree(path)
    _, facts = facts_for(wc, runner_cls, throwaway_repo, path)
    d = wc.decide(dataclasses.replace(good, facts=facts))
    assert (d.decision, d.rule, d.reason) == (
        "kept",
        1,
        "folder missing (reported only)",
    )


def test_idle_six_days_and_created_three_days_ago(wc, runner_cls, throwaway_repo, good):
    six = real_inputs(
        wc,
        runner_cls,
        throwaway_repo,
        "six",
        good,
        git_file_mtime=NOW - 6 * DAY,
        last_commit_ts=NOW - 6 * DAY,
    )
    assert (wc.decide(six).rule, wc.decide(six).reason) == (7, "idle 6 days (needs 7)")
    young = real_inputs(
        wc, runner_cls, throwaway_repo, "young", good, created_ts=NOW - 3 * DAY
    )
    assert (wc.decide(young).rule, wc.decide(young).reason) == (
        7,
        "created 3 days ago (needs 7)",
    )
    custom = dataclasses.replace(six, idle_floor_days=5)
    assert wc.decide(custom).decision == "removable"


# -- rule 5, on real local state ------------------------------------------------------------------


@pytest.mark.parametrize(
    "mutate,reason",
    [
        (
            lambda p: write(p / "README.md", "edited\n"),
            "1 changed tracked file; --as <label> saves them as a patch",
        ),
        (lambda p: write(p / "loose.txt"), "1 untracked file outside .dev"),
        (
            lambda p: write(p / ".env", "NAME=placeholder\n"),
            "ignored local state: .env",
        ),
    ],
    ids=["tracked-edit", "untracked-outside-dev", "ignored-env-file"],
)
def test_unsaved_local_state_keeps_the_worktree_with_its_reason(
    wc, runner_cls, throwaway_repo, good, mutate, reason
):
    inp = real_inputs(wc, runner_cls, throwaway_repo, "dirty", good, mutate=mutate)
    d = wc.decide(inp)
    assert (d.decision, d.rule, d.reason) == ("kept", 5, reason)


def test_an_unknown_ignored_name_is_local_state(wc, runner_cls, throwaway_repo, good):
    def mutate(path):
        write(path / ".venv" / "lib" / "x.py")  # build output, allowed
        write(path / ".env", "NAME=placeholder\n")  # unknown, keeps it

    d = wc.decide(
        real_inputs(wc, runner_cls, throwaway_repo, "unknown", good, mutate=mutate)
    )
    assert d.reason == "ignored local state: .env"


def test_ignored_build_output_and_generated_copies_are_not_a_reason_to_keep(
    wc, runner_cls, throwaway_repo, good
):
    names = [
        "pkg/__pycache__/m.pyc", ".venv/lib/x.py", ".codegraph/db", ".ruff_cache/c", ".pytest_cache/c",
        ".mypy_cache/c", "node_modules/p/i.js", "dist/a.whl", "build/b.o", "uv.lock",
        ".serena/cache/c.json", ".claude/agents/a.md", ".claude/commands/c.md",
        ".claude/hooks/h.sh", ".claude/skills/s.md", ".claude/templates/t.md",
    ]  # fmt: skip

    def mutate(path):
        exclude = path.parent.parent / "main" / ".git" / "info" / "exclude"
        with exclude.open("a", encoding="utf-8") as handle:
            handle.write(
                ".codegraph/\n.ruff_cache/\n.pytest_cache/\n.mypy_cache/\nbuild/\nuv.lock\n"
            )
            handle.write(
                ".claude/commands/\n.claude/hooks/\n.claude/skills/\n.claude/templates/\n"
            )
        for rel in names:
            write(path / rel)

    inp = real_inputs(wc, runner_cls, throwaway_repo, "buildout", good, mutate=mutate)
    assert inp.facts.state.ignored_unknown == [], inp.facts.state.ignored_unknown
    assert len(inp.facts.state.ignored_build) + len(
        inp.facts.state.ignored_generated
    ) == len(names)
    assert wc.decide(inp).decision == "removable"


# -- rule 6, on real git operations and a fake process table ---------------------------------------


@pytest.mark.parametrize(
    "marker",
    [
        "MERGE_HEAD",
        "CHERRY_PICK_HEAD",
        "REVERT_HEAD",
        "rebase-merge",
        "rebase-apply",
        "BISECT_LOG",
        "index.lock",
    ],
)
@pytest.mark.parametrize("repo_name", ["throwaway_repo", "dev_repo"])
def test_a_git_operation_in_progress_keeps_the_worktree(
    wc, runner_cls, request, good, repo_name, marker
):
    from pathlib import Path

    throwaway_repo = request.getfixturevalue(repo_name)
    path = throwaway_repo.add_worktree("busy")
    _, probe = facts_for(wc, runner_cls, throwaway_repo, path)
    git_dir = Path(probe.git_dir)
    if repo_name == "dev_repo":  # the marker sits in the .dev submodule's git folder
        git_dir = Path(probe.dev.module)
    target = git_dir / marker
    if marker.startswith("rebase"):
        target.mkdir()
    else:
        write(target, "0" * 40 + "\n")
    clean = real_inputs(
        wc, runner_cls, throwaway_repo, "busy-clean", good
    )  # a clean sibling passes
    assert wc.decide(clean).decision == "removable"
    _, facts = facts_for(wc, runner_cls, throwaway_repo, path)
    facts = dataclasses.replace(facts, origin=wc.OriginInfo("IronbellyOrg", "x"), **OLD)
    d = wc.decide(dataclasses.replace(good, facts=facts))
    assert (d.decision, d.rule, d.reason) == ("kept", 6, "git operation in progress")


def test_a_real_fake_proc_process_inside_and_a_failing_scan(
    wc, runner_cls, throwaway_repo, good, tmp_path
):
    from .conftest import make_fake_proc

    inp = real_inputs(wc, runner_cls, throwaway_repo, "watched", good)
    wt = inp.facts.worktree.path
    inside = wc.scan_processes(str(make_fake_proc(tmp_path / "p1", {77: wt})))
    d = wc.decide(dataclasses.replace(inp, procs=inside))
    assert (d.rule, d.reason) == (6, "in use: process 77 (proc77)")
    bad = wc.scan_processes(str(make_fake_proc(tmp_path / "p2", {78: "file"})))
    d = wc.decide(dataclasses.replace(inp, procs=bad))
    assert d.decision == "kept" and d.rule == 6 and "scan failed" in d.reason
    # every worktree is kept while the scan fails
    other = real_inputs(wc, runner_cls, throwaway_repo, "other", good)
    assert wc.decide(dataclasses.replace(other, procs=bad)).rule == 6


def test_an_unreadable_process_entry_keeps_rule6_unless_it_is_an_outside_helper(
    wc, runner_cls, throwaway_repo, good, tmp_path
):
    from .conftest import make_fake_proc

    inp = real_inputs(wc, runner_cls, throwaway_repo, "unreadable", good)
    wt = inp.facts.worktree.path

    def scan_for(name, comm, cmdline):
        proc = make_fake_proc(tmp_path / name, {88: wt})
        (proc / "88" / "comm").write_text(comm + "\n", encoding="utf-8")
        (proc / "88" / "cmdline").write_bytes(cmdline.encode())

        def denied(path):
            raise PermissionError(13, "Permission denied", path)

        return wc.scan_processes(
            str(proc), my_uid=7, readlink=denied, uid_of=lambda p: 7
        )

    d = wc.decide(
        dataclasses.replace(
            inp, procs=scan_for("p1", "chrome-sandbox", "chrome-sandbox\0--x")
        )
    )
    assert d.rule != 6
    d = wc.decide(
        dataclasses.replace(
            inp, procs=scan_for("p2", "chrome-sandbox", f"chrome-sandbox\0{wt}")
        )
    )
    assert (d.rule, d.reason) == (6, "in use: process 88 (chrome-sandbox)")
    d = wc.decide(dataclasses.replace(inp, procs=scan_for("p3", "bash", "bash")))
    assert (d.rule, d.reason) == (6, "in use: process 88 (bash)")


# -- rules 2 and 3: squash merge and a reused branch -----------------------------------------------------


def test_a_squash_merged_pull_request_is_judged_landed_from_its_state(
    wc, runner_cls, throwaway_repo, good
):
    path = throwaway_repo.add_worktree("squashed")
    write(path / "feature.txt")
    git_in(path, "add", "feature.txt")
    git_in(path, "commit", "-q", "-m", "feature")
    head = git_in(path, "rev-parse", "HEAD").strip()
    on_base = git_in(throwaway_repo.main, "branch", "--contains", head).split()
    assert "main" not in on_base  # the commits are not on the base
    pr = dataclasses.replace(good.pr_lookup.pr, head_oid=head)
    runner = runner_cls()
    after = wc.commits_after_pr(runner, str(path), head, head)
    facts = dataclasses.replace(
        facts_for(wc, runner_cls, throwaway_repo, path)[1],
        origin=wc.OriginInfo("IronbellyOrg", "x"),
        **OLD,
    )
    decided = wc.decide(
        dataclasses.replace(
            good, facts=facts, pr_lookup=wc.PrLookup(True, pr), after=after
        )
    )
    assert decided.decision == "removable"
    assert runner.commands == []  # same commit: no ancestry question was asked


def test_a_merged_pull_request_whose_branch_was_reused_keeps_the_worktree(
    wc, runner_cls, throwaway_repo, good
):
    path = throwaway_repo.add_worktree("reused")
    pr_head = git_in(path, "rev-parse", "HEAD").strip()
    write(path / "later.txt")
    git_in(path, "add", "later.txt")
    git_in(path, "commit", "-q", "-m", "new work on the old branch")
    head = git_in(path, "rev-parse", "HEAD").strip()
    after = wc.commits_after_pr(runner_cls(), str(path), head, pr_head)
    facts = dataclasses.replace(
        facts_for(wc, runner_cls, throwaway_repo, path)[1],
        origin=wc.OriginInfo("IronbellyOrg", "x"),
        **OLD,
    )
    d = wc.decide(dataclasses.replace(good, facts=facts, after=after))
    assert (d.decision, d.rule, d.reason) == (
        "kept",
        3,
        "1 commit after the pull request",
    )


# -- rule 4, an open issue through each of the four places -------------------------------------------------


def test_an_open_issue_keeps_the_worktree_through_each_of_the_four_places(
    wc, runner_cls, good
):
    def decided(pr, branch, orca_row, table):
        runner = runner_cls(replies={"gh": gh_fake(wc, table)})
        found = wc.collect_issues(runner, SLUG, pr, branch, "/w/wts/plain", orca_row)
        return wc.decide(dataclasses.replace(good, issues=found))

    base = good.pr_lookup.pr

    def open_issue(n):
        return {
            ("pr", "view", str(n), SLUG): NOT_FOUND,
            ("issue", "view", str(n), SLUG): issue_reply("OPEN"),
        }

    # 1. closing reference
    pr = dataclasses.replace(base, closing=(wc.IssueRef(None, 31),))
    d = decided(pr, "topic", None, {("issue", "view", "31", SLUG): issue_reply("OPEN")})
    assert (d.rule, d.reason) == (4, "issue #31 is open")
    # 2. a number in the branch name
    assert (
        decided(base, "docs-333-topic", None, open_issue(333)).reason
        == "issue #333 is open"
    )
    # 3. a number in the folder name
    runner = runner_cls(replies={"gh": gh_fake(wc, open_issue(335))})
    found = wc.collect_issues(runner, SLUG, base, "topic", "/w/wts/issue-335")
    d = wc.decide(dataclasses.replace(good, issues=found))
    assert (d.rule, d.reason) == (4, "issue #335 is open")
    # a closed issue in a counted place does not keep it
    closed = {
        ("pr", "view", "333", SLUG): NOT_FOUND,
        ("issue", "view", "333", SLUG): issue_reply("CLOSED"),
    }
    assert decided(base, "docs-333-topic", None, closed).decision == "removable"


def test_an_open_issue_named_only_by_a_mention_does_not_keep_the_worktree(
    wc, runner_cls, good
):
    def inputs(pr, branch, orca_row, table):
        runner = runner_cls(replies={"gh": gh_fake(wc, table)})
        found = wc.collect_issues(runner, SLUG, pr, branch, "/w/wts/plain", orca_row)
        return dataclasses.replace(good, issues=found)

    def open_issue(n):
        return {
            ("pr", "view", str(n), SLUG): NOT_FOUND,
            ("issue", "view", str(n), SLUG): issue_reply("OPEN"),
        }

    base = good.pr_lookup.pr
    # a #N in the pull request body: removable, and the table still shows it
    inp = inputs(
        dataclasses.replace(base, body="Fixes #32."), "topic", None, open_issue(32)
    )
    assert wc.decide(inp).decision == "removable"
    assert wc.table_row(inp, wc.decide(inp))["issues"] == "#32 OPEN"
    # a number in the title
    inp = inputs(
        dataclasses.replace(base, title="Part of #36"), "topic", None, open_issue(36)
    )
    assert wc.decide(inp).decision == "removable"
    # Orca's card comment
    card = dataclasses.replace(
        wc.parse_orca_worktrees(
            (
                __import__("pathlib").Path(__file__).parent
                / "fixtures"
                / "orca_worktree_ps.json"
            ).read_text()
        ).items[0],
        comment="sc:issue IronbellyOrg/IronClaude#34",
    )
    inp = inputs(base, "topic", card, open_issue(34))
    assert wc.decide(inp).decision == "removable"
    assert wc.table_row(inp, wc.decide(inp))["issues"] == "#34 OPEN"
    # the Orca linked issue is not counted either
    linked = dataclasses.replace(card, comment="", linked_issue=(None, 37))
    assert (
        wc.decide(inputs(base, "topic", linked, open_issue(37))).decision == "removable"
    )
    # the same issue as a body mention and in the branch name keeps the worktree
    both = dataclasses.replace(base, body="Fixes #333.")
    inp = inputs(both, "docs-333-topic", None, open_issue(333))
    assert wc.decide(inp).reason == "issue #333 is open"
    # a text that names #917 and #924, branch issue-926, 926 closed: removable
    table = {
        **open_issue(917),
        **open_issue(924),
        ("pr", "view", "926", SLUG): NOT_FOUND,
        ("issue", "view", "926", SLUG): issue_reply("CLOSED"),
    }
    text = dataclasses.replace(base, body="Follows #917 and #924.")
    assert wc.decide(inputs(text, "issue-926", None, table)).decision == "removable"


def test_an_open_issue_named_only_by_an_orca_reference_does_not_keep_the_worktree(
    wc, runner_cls, good
):
    # issue 38 is in no branch name, folder name, closing reference or text: only Orca's reference list has it
    reply = json.dumps(
        {
            "id": "00000000-0000-4000-8000-000000000003",
            "ok": True,
            "result": {
                "references": [
                    {
                        "id": "ref-1",
                        "kind": "issue",
                        "number": 38,
                        "title": "linked issue",
                        "url": f"https://github.com/{SLUG}/issues/38",
                    }
                ]
            },
        }
    )
    table = {("issue", "view", "38", SLUG): issue_reply("OPEN")}
    runner = runner_cls(replies={"gh": gh_fake(wc, table)})
    found = wc.collect_issues(
        runner,
        SLUG,
        good.pr_lookup.pr,
        "topic",
        "/w/wts/plain",
        None,
        wc.parse_orca_references(reply),
    )
    assert [(i.number, i.state, i.sources) for i in found.issues] == [
        (38, "OPEN", ("Orca reference",))
    ]
    inp = dataclasses.replace(good, issues=found)
    assert wc.decide(inp).decision == "removable"
    assert wc.table_row(inp, wc.decide(inp))["issues"] == "#38 OPEN"


def test_an_issue_lookup_that_fails_keeps_the_worktree(wc, runner_cls, good):
    # a closing reference, a branch number and a folder number fail closed
    no_pr = {("pr", "view", "44", SLUG): NOT_FOUND}
    closing = dataclasses.replace(good.pr_lookup.pr, closing=(wc.IssueRef(None, 44),))
    plain = good.pr_lookup.pr
    for pr, branch, folder, table in (
        (closing, "topic", "/w/wts/plain", {}),
        (plain, "docs-44-x", "/w/wts/plain", no_pr),
        (plain, "topic", "/w/wts/issue-44", no_pr),
    ):
        runner = runner_cls(replies={"gh": gh_fake(wc, table)})
        found = wc.collect_issues(runner, SLUG, pr, branch, folder)
        d = wc.decide(dataclasses.replace(good, issues=found))
        assert (d.rule, d.reason) == (4, f"issue lookup failed: {SLUG}#44")


def test_a_failed_lookup_of_a_mention_is_a_note_and_the_table_says_unknown(
    wc, runner_cls, good
):
    runner = runner_cls(
        replies={"gh": gh_fake(wc, {("pr", "view", "44", SLUG): NOT_FOUND})}
    )
    pr = dataclasses.replace(good.pr_lookup.pr, body="see #44")
    found = wc.collect_issues(runner, SLUG, pr, "topic", "/w/wts/plain")
    assert found.failures == () and len(found.notes) == 1
    inp = dataclasses.replace(good, issues=found)
    assert wc.decide(inp).decision == "removable"
    assert wc.table_row(inp, wc.decide(inp))["issues"] == "#44 UNKNOWN"


def test_rule_4_none_found_passes_and_the_table_says_so(wc, runner_cls, good):
    runner = runner_cls(replies={"gh": gh_fake(wc, {})})
    found = wc.collect_issues(runner, SLUG, None, "topic", "/w/wts/plain")
    inp = dataclasses.replace(good, issues=found)
    assert wc.decide(inp).decision == "removable"
    assert wc.table_row(inp, wc.decide(inp))["issues"] == "none found"


# -- --as: a stated reason takes the place of a merged pull request -------------------------------------


def reasoned(wc, good, label, **change):
    """The `good` worktree with a stated reason, no pull request on its branch and a read count."""
    base = {
        "reason": label, "pr_lookup": wc.PrLookup(True, None), "landed": None,
        "after": None, "local_commits": 0,
    }  # fmt: skip
    base.update(change)
    return dataclasses.replace(good, **base)


def pr_n(wc, state, branch="topic", number=7):
    return wc.PullRequest(number, state, "b" * 40, "", None, "", "", (), branch)


@pytest.mark.parametrize("label", ["oneoff", "abandoned", "cancelled"])
def test_a_fixed_label_needs_no_pull_request_and_shows_in_the_reason_column(
    wc, good, label
):
    inp = reasoned(wc, good, label)
    d = wc.decide(inp)
    assert (d.decision, d.rule) == ("removable", None)
    assert d.note == f"as {label}"
    assert wc.table_row(inp, d)["reason"] == f"as {label}"
    # without the label the same worktree is kept for having no pull request
    plain = dataclasses.replace(inp, reason=None)
    assert wc.decide(plain).reason == "no pull request"


def test_a_kept_row_shows_the_label_after_its_reason(wc, good):
    inp = reasoned(wc, good, "abandoned", own_folder=True)
    row = wc.table_row(inp, wc.decide(inp))
    assert row["reason"] == "this is where the script runs (as abandoned)"


@pytest.mark.parametrize(
    "label,state,branch,reason",
    [
        ("closed-pr7", "CLOSED", "topic", None),
        ("landed-pr7", "CLOSED", "topic", "pull request #7 is closed, not merged, which contradicts label landed-pr7"),
        ("closed-pr7", "MERGED", "topic", "pull request #7 is merged, which contradicts label closed-pr7"),
        ("landed-pr7", "MERGED", "topic", None),
        ("closed-pr7", "OPEN", "topic", "pull request #7 is open"),
        ("closed-pr7", "CLOSED", "other", "pull request #7 is on branch other, not this worktree's branch (label closed-pr7)"),
    ],
    ids=["closed-ok", "landed-but-closed", "closed-but-merged", "landed-ok", "open", "other-branch"],
)  # fmt: skip
def test_rule_2_under_closed_pr_and_landed_pr_checks_the_label_against_the_pull_request(
    wc, good, label, state, branch, reason
):
    inp = reasoned(wc, good, label, reason_pr=pr_n(wc, state, branch))
    assert wc._rule2(inp) == reason
    d = wc.decide(inp)
    assert (d.decision == "kept") is (reason is not None)
    assert d.unread is False


def test_a_pull_request_that_cannot_be_read_is_unread_and_one_gh_does_not_know_is_a_verdict(
    wc, good
):
    failed = reasoned(
        wc, good, "closed-pr7", reason_pr_failure="gh pr view failed: HTTP 502"
    )
    d = wc.decide(failed)
    assert (d.rule, d.unread) == (2, True)
    assert d.reason == "pull request lookup failed: gh pr view failed: HTTP 502"
    unknown = wc.decide(reasoned(wc, good, "landed-pr7"))
    assert (unknown.rule, unknown.unread) == (2, False)
    assert unknown.reason == "pull request #7 not found (label landed-pr7)"


@pytest.mark.parametrize(
    "label", ["oneoff", "abandoned", "cancelled", "closed-pr7", "landed-pr7"]
)
def test_an_issue_lookup_failure_keeps_the_worktree_as_unread_under_every_reason(
    wc, good, label
):
    pr = pr_n(wc, "CLOSED" if label.startswith("closed") else "MERGED")
    inp = reasoned(
        wc, good, label, reason_pr=pr,
        issues=wc.IssueFacts((), ("issue lookup failed: gh pr list failed: HTTP 502",)),
    )  # fmt: skip
    d = wc.decide(inp)
    assert (d.decision, d.rule, d.unread) == ("kept", 4, True)
    assert d.reason == "issue lookup failed: gh pr list failed: HTTP 502"


def test_rule_1_stops_keeping_detached_head_only_for_the_detached_label(wc, good):
    detached = with_wt(wc, good, detached=True, branch=None)
    assert wc.decide(reasoned(wc, detached, "detached")).decision == "removable"
    d = wc.decide(reasoned(wc, detached, "abandoned"))
    assert (d.rule, d.reason) == (1, "detached HEAD")
    # no reason at all: unchanged
    assert wc.decide(dataclasses.replace(detached)).reason == "detached HEAD"


@pytest.mark.parametrize("count", [0, 1, 40])
def test_rule_3_under_a_reason_never_keeps_for_a_count_that_was_read(wc, good, count):
    inp = reasoned(
        wc, good, "abandoned", local_commits=count, after=wc.AfterPr("ahead", 3)
    )
    assert wc._rule3(inp) is None
    assert wc.decide(inp).decision == "removable"


@pytest.mark.parametrize("label", ["abandoned", "landed-pr7"])
def test_an_unread_local_count_is_an_unread_keep_even_when_after_is_known(
    wc, good, label
):
    inp = reasoned(
        wc, good, label, local_commits=None, local_failure="git fetch failed: no route",
        reason_pr=pr_n(wc, "MERGED"), landed=wc.Landed("MERGED", "x"),
        after=wc.AfterPr("same", 0),
    )  # fmt: skip
    d = wc.decide(inp)
    assert (d.decision, d.rule, d.unread) == ("kept", 3, True)
    assert d.reason == f"{wc.LOCAL_UNREAD}: git fetch failed: no route"
    assert wc.LOCAL_UNREAD in wc.UNREAD_PREFIXES


def test_without_a_reason_rule_3_ignores_the_local_count(wc, good):
    inp = dataclasses.replace(good, local_commits=None)
    assert wc.decide(inp).decision == "removable"


def test_changed_tracked_files_message_names_as(wc, good):
    inp = with_facts(wc, good, state=state(wc, changed_tracked=["a", "b"]))
    assert (
        wc._rule5(inp) == "2 changed tracked files; --as <label> saves them as a patch"
    )
    assert wc.decide(inp).unread is False
    # under a reason the edits are saved as patches, so there is no refusal to explain
    assert wc._rule5(reasoned(wc, inp, "abandoned")) is None


def test_rule_5_under_a_reason_accepts_tracked_edits_and_untracked_files_only(wc, good):
    edited = with_facts(wc, good, state=state(wc, changed_tracked=["a", "b"]))
    assert wc.decide(reasoned(wc, edited, "abandoned")).decision == "removable"
    assert (
        wc.decide(dataclasses.replace(edited)).reason
        == "2 changed tracked files; --as <label> saves them as a patch"
    )
    # untracked files outside .dev are saved under a reason; without one they still refuse
    loose = with_facts(wc, good, state=state(wc, untracked_outside_dev=["x"]))
    d = wc.decide(reasoned(wc, loose, "abandoned"))
    assert (d.decision, d.rule, d.note) == ("removable", None, "as abandoned")
    d = wc.decide(loose)
    assert (d.rule, d.reason) == (5, "1 untracked file outside .dev")
    for change, reason in (
        ({"ignored_unknown": [".env"]}, "ignored local state: .env"),
    ):
        inp = reasoned(wc, with_facts(wc, good, state=state(wc, **change)), "abandoned")
        d = wc.decide(inp)
        assert (d.rule, d.reason) == (5, reason)
    unread = reasoned(wc, with_facts(wc, good, state=None), "abandoned")
    assert wc.decide(unread).rule == 5
    failed = reasoned(
        wc, with_facts(wc, good, state=state(wc, untracked_dev=[".dev/a"])), "abandoned",
        save_state="failed: push refused",
    )  # fmt: skip
    assert wc.decide(failed).reason == "saved copy failed: push refused"


@pytest.mark.parametrize(
    "name,rule",
    [("issue-open", 4), ("ignored-local", 5), ("process", 6), ("nested", 6), ("idle", 7),
     ("young", 7), ("pinned", 8), ("keep-file", 8)],
)  # fmt: skip
def test_rules_4_5_6_7_and_8_still_keep_the_worktree_under_a_reason(
    wc, good, name, rule
):
    inp, _rule, _reason = case(wc, good, name)
    inp = dataclasses.replace(
        inp, reason="abandoned", pr_lookup=wc.PrLookup(True, None), local_commits=0
    )
    assert wc.decide(inp).rule == rule


def test_a_reason_makes_the_save_needed_even_with_no_dev_file(wc, good):
    inp = reasoned(wc, good, "abandoned", save_state=wc.SAVE_NEEDED)
    assert wc.decide(inp).saved_copy == "needed"
    assert (
        wc.decide(dataclasses.replace(inp, save_state="verified")).saved_copy
        == "saved and checked"
    )
    assert (
        wc.decide(
            dataclasses.replace(inp, reason=None, pr_lookup=good.pr_lookup)
        ).saved_copy
        == "none needed"
    )


# -- the .dev submodule states (issue 1442) ------------------------------------------------


def test_dev_work_that_cannot_be_read_or_saved_keeps_the_worktree(wc, good):
    for state in (wc.DEV_UNREADABLE, wc.DEV_UNSAVED):
        dev = wc.DevState(state, declared=True, blocked="why")
        d = wc.decide(
            with_facts(wc, good, dev=dev, state=wc.LocalState(changed_tracked=[".dev"]))
        )
        assert (d.decision, d.rule, d.reason) == ("kept", 5, f".dev: {state}: why")
        assert d.unread == (state == wc.DEV_UNREADABLE)


def test_the_fetched_dev_submodule_is_not_another_checkout(wc, good):
    dev = wc.DevState(wc.DEV_CLEAN, declared=True, fetched=True)
    own = with_facts(wc, good, dev=dev, nested_checkouts=[".dev/.git"])
    assert wc.decide(own).decision == "removable"
    more = with_facts(wc, good, dev=dev, nested_checkouts=[".dev/.git", "x/.git"])
    assert wc.decide(more).reason == "holds another checkout"


def test_unpushed_dev_commits_need_a_save(wc, good):
    dev = wc.DevState(wc.DEV_UNSAVED, declared=True, unpushed=("a" * 40,))
    kept = wc.decide(with_facts(wc, good, dev=dev))
    assert kept.reason.startswith(f".dev: {wc.DEV_UNSAVED}: saved copy failed")
    needed = dataclasses.replace(
        with_facts(wc, good, dev=dev), save_state=wc.SAVE_NEEDED
    )
    assert wc.decide(needed).saved_copy == "needed"


@pytest.mark.parametrize(
    "argv",
    [
        ["git", "submodule", "deinit", "-f", ".dev"],
        ["git", "submodule", "init", ".dev"],
        ["git", "--git-dir=/w/main/.git/worktrees/t/modules/.dev", "-c", "core.worktree=.",
         "fetch", "--prune", "origin"],
        ["git", "--git-dir=/w/reg", "-c", "core.worktree=.", "gc"],
        ["git", "--git-dir=/w/reg", "-c", "core.worktree=.", "update-ref", "refs/heads/x", "a" * 40],
        ["git", "--git-dir=/w/reg", "-c", "core.worktree=.", "update-ref", "-d", "refs/heads/x"],
        ["git", "--git-dir=/w/reg", "-c", "core.worktree=/", "rev-list", "--all", "--reflog",
         "HEAD", "--not", "--remotes=origin"],
        ["git", "--git-dir=/w/reg", "-c", "core.worktree=.", "bundle", "create", "/etc/x", "--all",
         "--reflog", "HEAD", "--not", "--remotes=origin"],
    ],
)  # fmt: skip
def test_dev_commands_outside_the_exact_shapes_are_refused(wc, never_run_runner, argv):
    never_run_runner.modules.add("/w/reg")
    cwd = argv[1].partition("=")[2] if argv[1].startswith("--git-dir=") else "/w/wts/t"
    with pytest.raises(wc.RefusedCommand):
        never_run_runner.check_allowed(argv, cwd=cwd)


def test_the_listing_shows_the_dev_state_of_a_worktree_kept_for_another_reason(
    wc, runner_cls, dev_repo, tmp_path, capsys
):
    path = dev_repo.add_worktree("topic")
    git_in(
        dev_repo.main, "remote", "set-url", "origin", "https://github.com/Other/x.git"
    )
    (path / ".dev/new.md").write_text("x\n", encoding="utf-8")
    repos = {"ok": True, "result": {"repos": []}}
    runner = runner_cls(
        replies={"orca": lambda argv, cwd: wc.Result(0, json.dumps(repos), "")}
    )
    wc.main(
        ["list", "--out", str(tmp_path / "out")], runner=runner, env={},
        cwd=str(dev_repo.main), proc_root=str(tmp_path),
    )  # fmt: skip
    out = capsys.readouterr().out
    assert "not our repo" in out
    assert f".dev: main/topic: {wc.DEV_UNSAVED}" in out


_M = ["git", "--git-dir=/w/reg", "-c", "core.worktree=."]
_LOG = ["git", "log", "--raw", "-z", "--no-abbrev", "--no-renames", "--no-show-signature",
        "--root", "--diff-merges=separate", "--full-history", "--format=", "--remotes", "--"]  # fmt: skip


@pytest.mark.parametrize(
    "argv,cwd",
    [
        # the diffs that leave .dev out: another exclusion is not the same shape
        # unstaging: only .dev, and only in a worktree whose .dev is being dropped
        (["git", "restore", "--staged", "--", ".dev"], "/w/wts/t"),
        (["git", "restore", "--staged", "--", "src"], "/w/wts/dropping"),
        (["git", "diff", "--name-only", "-z", "--no-renames", "HEAD", "--", ".",
          ":(exclude)src"], "/w/wts/t"),
        # every shape on modules/.dev, each one token away
        ([*_M, "log", "--all", "-p"], "/w/reg"),
        ([*_M, "diff-index", "--quiet", "HEAD"], "/w/reg"),
        ([*_M, "cat-file", "-p", "a" * 40], "/w/reg"),
        ([*_M, "bundle", "verify", "/etc/x"], "/w/reg"),
        ([*_M, "bundle", "list-heads", "/etc/x"], "/w/reg"),
        ([*_M, "bundle", "unbundle", "/etc/x"], "/w/reg"),
        # the results folder seen from inside .dev
        ([*_LOG, "tasks"], "/w/wts/t/.dev"),
        (["git", "hash-object", "--", "tasks/a.md"], "/w/wts/t/.dev"),
        (["git", "hash-object", "-w", "--", "decide/shadow/x"], "/w/wts/t/.dev"),
    ],
)  # fmt: skip
def test_near_misses_of_the_new_dev_shapes_are_refused(wc, never_run_runner, argv, cwd):
    never_run_runner.modules.add("/w/reg")
    never_run_runner.register_worktree("/w/wts/t")
    never_run_runner.register_worktree("/w/wts/dropping")
    never_run_runner.authorize_dev_drop("/w/wts/dropping", "/w/main")
    with pytest.raises(wc.RefusedCommand):
        never_run_runner.check_allowed(argv, cwd=cwd, stdin=b"a" * 40)
