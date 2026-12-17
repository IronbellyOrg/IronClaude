# Reviewer 1 brief (persona: analyzer; model class: sonnet)

## T1 card excerpt

Cross-checks done by the orchestrator (grounded):

- Task 4 call count: first try = `same_sets 1` makes 1 diff-tree call (files_held uses `git diff`); identity for 3 commits = 3 pairs x 2 = 6; `same_sets 3` = 1; total 8, matching the plan (branch-landed.sh:150-198 read at plan time; the existing test asserts `1 + 3` at tests/skills/test_closeout_protocol.py:876).
- Task 2 test 5 (`commits=100`): today `same_sets 100` fails in `files_held` (`merge~100...head` does not resolve), returns 2 and gives unchecked, so the test passes today as the plan says.
- Task 6: exactly two occurrences of the shorter text exist in settle.sh (lines 360 and 387); the plan names the longer line-387 text and forbids touching line 360 (verified in the tie-rule run).
- A literal `>=` in `[[ ]]` is a syntax error (observed in the troubleshoot run); the plan carries the valid form.

Candidate risks (confirm or refute each):

- R1: `%at` equality between `merge~i` and `head~i` assumes GitHub's rebase merge keeps the author time and subject of each commit (only implied by GitHub docs, not observed). Failure direction is `differs` (escalate, no write).
- R2: In the test fixtures, commits created within one second can share an author time; the plan relies on distinct subjects and an explicit GIT_AUTHOR_DATE for the colliding-subject test.
- R3: Task 1 restores a dropped file with `git checkout HEAD -- path`, which fails when the path is absent from HEAD; the Task 2 setups put old.txt in the base first.

## Grounding hunks

codegraph run state: index_state=unknown checked_at=2026-12-03T08:25:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1120 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1120 (codegraph lookup tools not listed; use Read, Grep and Glob only)

### src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:149-172

```bash
# files_held <K>: the three-dot diff against the base as it was just before the merge.
files_held() {
    git diff --no-renames --name-only "${merge}~$1...${head}" </dev/null 2>/dev/null
}

# files_merged <K>: what the merge changed, one commit at a time, each anchored on
# the merge commit; the union of the K newest commits against their first parents.
files_merged() {
    local i=0
    while [ "$i" -lt "$1" ]; do
        git diff-tree -r --no-renames --name-only "${merge}~${i}^1" "${merge}~${i}" </dev/null 2>/dev/null || return 1
        i=$((i + 1))
    done
}

# same_sets <K>: 0 when equal, 1 when different, 2 when a step failed.
same_sets() {
    local held merged
    held=$(files_held "$1") || return 2
    merged=$(files_merged "$1") || return 2
    held=$(printf '%s\n' "$held" | sort -u)
    merged=$(printf '%s\n' "$merged" | sort -u)
    [ "$held" = "$merged" ]
}
```

### src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:174-200

```bash
match="unchecked"
fetch_ok=0
if is_sha "$merge" && is_sha "$head" && [ -n "$base" ]; then
    case "$base" in
        -* | *[!A-Za-z0-9._/-]*) ;;
        *) fetch_ok=1 ;;
    esac
fi
if [ "$fetch_ok" -eq 1 ] && git fetch --quiet origin "$base" "refs/pull/$PR/head" </dev/null >/dev/null 2>&1; then
    same_sets 1
    rc=$?
    if [ "$rc" -eq 0 ]; then
        match="same"
    elif [ "$rc" -eq 1 ]; then
        match="differs"
        # A rebase merge leaves one commit per pull request commit: try that many.
        if [ "$ncommits" -gt 1 ]; then
            same_sets "$ncommits"
            rc=$?
            if [ "$rc" -eq 0 ]; then
                match="same"
            elif [ "$rc" -eq 2 ]; then
                match="unchecked"
            fi
        fi
    fi
fi
```

### src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:376-392

```bash
reopen_guard() {
    # Reads every page of the timeline, kept to the closed and reopened events.
    local tl line ev at reopened=0 re
    re=$'^(closed|reopened)\t[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'
    tl=$(gh api --paginate "repos/$GH_REPO/issues/$ISSUE_N/timeline?per_page=100" --jq '.[] | select(.event=="closed" or .event=="reopened") | [.event, .created_at] | @tsv' </dev/null 2>/dev/null) ||
        issue_out escalated why=issue_lookup_failed already_there
    while IFS= read -r line; do
        [ -n "$line" ] || continue
        [[ "$line" =~ $re ]] || issue_out escalated why=issue_lookup_failed already_there
        ev=${line%%"$TAB"*}
        at=${line#*"$TAB"}
        if [ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" ]]; then reopened=1; fi
    done <<<"$tl"
    if [ "$reopened" -eq 1 ]; then
        issue_out escalated why=reopened already_there
    fi
}
```

### tests/skills/test_closeout_protocol.py:862-878

```python
def test_truth_rebase_merge_needs_the_second_try(scratch: Scratch) -> None:
    head = scratch.pr_branch(
        43, [{"a.txt": "a\n"}, {"b.txt": "b\n"}, {"keep.txt": "k3\n"}]
    )
    # The base moves on, so the rebased commits get new ids and the first try differs.
    scratch.commit_files(scratch.seed, {"base2.txt": "moved\n"}, "base moves on")
    scratch.git(scratch.seed, "push", "-q", "origin", "main")
    merge = scratch.rebase_merge(43)
    _merged_state(scratch, 43, merge, head, commits=3)
    scratch.clear_calls()
    out = scratch.run(BRANCH_LANDED, "43")
    _expect_line(out, "MERGED", 0, match="same", merge=merge)
    calls = scratch.git_calls()
    trees = [c for c in calls if c[0] == "diff-tree"]
    assert len(trees) == 1 + 3, "one diff-tree for the first try, three for the second"
    assert ["diff", "--no-renames", "--name-only", f"{merge}~3...{head}"] in calls
    _check_git_calls(calls)
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 files_merged becomes one net call | Task 5 | covered (0.9231) | source.md:11 |
| INF-002 identity helper proves the K newest base commits are the pull request's own | Task 2 | covered (0.7273), also described in Task 5 | source.md:12 |
| INF-003 failed call returns 2 / empty or unequal pair returns 1 | Task 5 | covered (0.6000) | source.md:12 |
| INF-004 settle.sh line 387 tie rule | Task 6 | covered (0.9091) | source.md:13 |
| INF-005 line 360 must not change | Constraint 4 | covered (1.0000) | source.md:13 |
| INF-006 literal >= is a syntax error | Constraint 4 | covered (1.0000) | source.md:13 |
| INF-007 forbidden words in the script text | Constraint 2 | covered (1.0000) | source.md:17 |
| INF-011 third regression (rebase add then delete) | Task 2 | covered (1.0000) | source.md:26 |
| INF-014 diff-tree count becomes 8 | Task 4 | covered (1.0000) | source.md:28 |
| INF-015 equal-second squash stays differs | Task 2 | covered (0.6667) | source.md:29 |
| INF-016 identity call fails gives unchecked | Task 2 | covered (0.8667) | source.md:30 |
