# Probe procedure for issue 1047: gates G4 and G5 on a throwaway pull request

- Written: 2026-12-14, by the issue 1047 worker session in `/home/coder/workspaces/worktrees/IronClaude/issue-1047`.
- Status: NOT RUN. Nothing in this file has been executed. The worker made read-only GitHub calls while writing it (listed in section 9) and no write of any kind.
- Who runs it: the coordinator (session COORD-IronClaude), only after the owner agrees. The worker does no push, no pull request and no GitHub write.
- Target: `IronbellyOrg/IronClaude`, base branch `integration`. Never `SuperClaude-Org/SuperClaude_Framework`. Every `gh` command below names `--repo "$REPO"` or a `repos/$REPO/...` path.
- Total time: about 1 hour, most of it waiting.

## 1. What is being tested

Release gates G4 and G5 come from issue 375, the first draft merge guard. Its own wording (commit `0b8a5801d`, the gate table in its plan) is different from the loose wording used since. Both are covered here, so nothing the owner meant is dropped.

| Gate | Issue 375 wording | What 1047 adds | Rows in this probe |
|---|---|---|---|
| G4 | A draft blocks merge (UI, API, auto-merge, merge queue); converting a pull request to draft disarms an armed auto-merge. | The design (requirement F24 in `merged-requirements.md`) narrows it to a read: does GitHub report a draft as not mergeable. It never attempts a merge. | G4-READ (all steps), D8 (not run, section 8) |
| G5 | Augment, Codex and the three `pull_request` workflows on draft and ready transitions. | The design rows D1 to D6 (tasklist `diagnosability-tasklist.md`), D7 (what a Codex security review leaves behind) and the owner's "back to draft, then ready again" case (D9, added here). | D1, D2, D3, D4, D5, D6, D7, D9 |

D9 is not in the design's D1 to D8 list. It is added because the owner's brief says "goes back to draft and then to ready", and because the design's bound on draft and ready calls (requirement REQ-1047006) rests on whether each ready starts a new review round. The owner can strike it; it costs about 15 minutes.

The sources, all read for this file: `/home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/brainstorms/20261211T154429-pr-submit-whole-run-draft-guard/design-spec.md` (sections 6.2 to 6.4), `.../merged-requirements.md` (F24, D-SEC, D-AM), `/home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/troubleshoot/bug-pr-submit-draft-merge-guard-holds-20261211144222/diagnosability-tasklist.md` (rows D1 to D6 and their outcome mapping), `/home/coder/.claude/skills/sc-pr-submit-protocol/refs/merge-guard.md` (section 8, the probe table this probe fills).

## 2. Facts read from the repository before writing (read-only, 2026-12-14)

| Fact | Consequence for the probe |
|---|---|
| `test.yml` runs on `pull_request` to `master`, `integration`, `staging`, with no path filter and no draft condition. | CI should run on the draft. It lists no `ready_for_review` type, so a ready call should start no new run (that is what D6 checks). |
| `contract3-generator-constraint-lint.yml` runs on opened, edited, synchronize, reopened, only for paths `**/gates.py`, `**/*_validator.py`, `**/structural_checkers.py`. | The probe file is named `probe-1047/gates.py` so this workflow runs too. Editing the pull request title or body fires it again (`edited`), so the probe never edits them. |
| `boundary-guard.yml` runs only when one of five named files under `src/superclaude/cli/swarm/` or `tests/swarm/` changes. | Not exercised. The probe will not edit those files. Recorded as "not exercised". |
| The repository has `allow_auto_merge: false`. | D8 cannot run unless the owner changes a repository setting. It is not part of this run. |
| Ruleset `protect-integration` (active): one approving review and code-owner review required, no required status checks, bypass for a repository role in `pull_request` mode. | A ready throwaway pull request still cannot be merged without an approval, except by a bypass role. GitHub should show it as blocked, not clean. |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1047/.github/CODEOWNERS` owns only two paths. | The probe file has no code owner, so marking ready sends no review request to a person. |
| Both bots reviewed pull request 1320 on 2026-12-12 (Codex 03:56 and 03:59, Augment 04:00 UTC). | Both are installed and active on this repository. |
| Pull request 1032 (the control, `.../pr1032-timeline.tsv`): Codex commented 14 seconds after a ready pull request was opened. After `ready_for_review` the owner's two comments came before any review, so 1032 cannot tell a ready-started review from a re-trigger-started one. | D5 forbids any comment during its window. |
| `gh` 2.103.3 supports `pr ready --undo`, `pr create --draft`, `pr close --delete-branch`, `api --paginate --slurp`. `--slurp` cannot be combined with `--jq`, so the helpers pipe to `jq`. | Commands below are valid for this version. |

## 3. Every outward action, in order

Outward means it changes GitHub or reaches a third party. The runner approves this list as a whole before step 1.

| Id | Step | Action | Visible effect |
|---|---|---|---|
| O1 | S2 | `gh api -X POST repos/$REPO/git/refs`: create branch `probe/issue-1047-g4g5-<date>` from the current head of `integration` | A new branch on the fork |
| O2 | S2 | `gh api -X PUT repos/$REPO/contents/probe-1047/gates.py` on that branch | One commit on that branch, adding one small file with a deliberate bug so reviewers have something to say |
| O3 | S3 | `gh pr create --repo "$REPO" --base integration --head <branch> --draft` | A draft pull request; starts CI; Augment and Codex may react |
| O4 | S5 | Comment `auggie review` (through the skill's own `retrigger-review.sh`) | Asks Augment to review while draft |
| O5 | S5 | Comment `@codex review` (same script) | Asks Codex for a code review while draft |
| O6 | S6 | Comment `@codex security review` (same script) | Asks Codex for a security review while draft |
| O7 | S8 | `gh pr ready` | Pull request becomes ready; may start reviews |
| O8 | S9 | `gh pr ready --undo` | Back to draft |
| O9 | S9 | `gh pr ready` again | Ready a second time; may start reviews |
| O10 | S10 | `gh pr close` (no merge) | Pull request closed |
| O11 | S10 | `gh api -X DELETE repos/$REPO/git/refs/heads/<branch>` | Branch deleted |

Third-party and residual effects:
- Augment and Codex read the diff and post reviews, comments and reactions on the throwaway pull request. Those stay on it after closing.
- GitHub Actions runs `test.yml` and `contract3-generator-constraint-lint.yml` on it. The second will probably fail because the pull request body has no checklist. That is fine and is itself a data point.
- A closed pull request cannot be deleted. It stays on the fork permanently with its bot comments. The branch is deleted; the commit stays reachable only through the closed pull request.
- People who watch the repository may get notifications for the pull request and its comments.
- Not done and not allowed: any merge, any `--auto`, any change to a repository setting, any issue comment, any link flag, any contact with the upstream repository, and no mention of `#1047` or an issue URL in the title, body, commit message or comments (a `#1047` mention writes a cross-reference onto issue 1047).

Local actions (inside this worktree only): create `/home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/issues/1047/probe-evidence/`, save one helper file there, write `probe-results.md` next to this file. Nothing is committed or pushed by this procedure.

## 4. Safety rules while the pull request exists

1. It is never merged. The coordinator's standing merge authority (green CI plus fixed findings) does NOT apply to this pull request; it is a probe, not a deliverable.
2. The title starts with `[DO NOT MERGE]`. Do not edit the title or body at any point (it would fire the `edited` workflow trigger and confound D6).
3. The body and every commit message avoid the trigger phrases (`auggie review`, `augment review`, `@codex ...`). A trigger phrase in the body would start a review by accident.
4. Post no comment except the three triggers in S5 and S6, and no comment at all during the D5 and D9 windows.
5. If any command prints a pull request URL that is not `https://github.com/IronbellyOrg/IronClaude/pull/<N>`: stop, report the URL, take no further action on it.
6. Abort rule: on any unexpected error, post nothing more, take one snapshot, go to S10 (cleanup), and record which rows are UNOBSERVED.

## 5. Setup: variables and the read-only helper (local only)

Run in a shell whose working directory is `/home/coder/workspaces/worktrees/IronClaude/issue-1047`.

```bash
export REPO=IronbellyOrg/IronClaude
export EVID=/home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/issues/1047/probe-evidence
export SCR="$HOME/.claude/skills/sc-pr-submit-protocol/scripts"
mkdir -p "$EVID"
cat > "$EVID/probe-lib.sh" <<'EOF'
# Read-only helpers. Needs REPO, N, EVID in the environment. Never writes to GitHub.
# A call that fails leaves <file>.FAILED beside its output: that means UNOBSERVED, never zero.
g() { local out="$1"; shift; gh "$@" > "$out" 2> "$out.err" || echo FAILED > "$out.FAILED"; }

snap() {  # snap <label>  -> prints the snapshot directory
  local d="$EVID/$(date -u +%Y%m%dT%H%M%SZ)-$1" head cid
  mkdir -p "$d"
  g "$d/pr-view.json"        pr view "$N" --repo "$REPO" --json number,state,isDraft,headRefOid,mergeable,mergeStateStatus,autoMergeRequest,reviewDecision,updatedAt
  g "$d/rest-pull.json"      api "repos/$REPO/pulls/$N" --jq '{draft,state,merged,mergeable,mergeable_state,head_sha:.head.sha}'
  g "$d/reviews.json"        api --paginate --slurp "repos/$REPO/pulls/$N/reviews"
  g "$d/issue-comments.json" api --paginate --slurp "repos/$REPO/issues/$N/comments"
  g "$d/inline-comments.json" api --paginate --slurp "repos/$REPO/pulls/$N/comments"
  g "$d/timeline.json"       api --paginate --slurp "repos/$REPO/issues/$N/timeline"
  g "$d/pr-reactions.json"   api --paginate --slurp "repos/$REPO/issues/$N/reactions"
  head=$(jq -r '.headRefOid // empty' "$d/pr-view.json" 2>/dev/null)
  if [ -n "$head" ]; then
    g "$d/check-runs.json"   api --paginate --slurp "repos/$REPO/commits/$head/check-runs"
    g "$d/commit-status.json" api "repos/$REPO/commits/$head/status"
  else
    echo FAILED > "$d/check-runs.json.FAILED"
  fi
  if [ -s "$d/issue-comments.json" ]; then
    for cid in $(jq -r '.[][]|.id' "$d/issue-comments.json"); do
      g "$d/reactions-comment-$cid.json" api --paginate --slurp "repos/$REPO/issues/comments/$cid/reactions"
    done
  fi
  printf '%s\n' "$d"
}

bot() {  # bot <snapshot-dir> <bot-login> [after-ISO-time]  -> TSV: surface, id, time, commit, state, first 60 chars of body
  local d="$1" l="$2" a="${3:-1970-01-01T00:00:00Z}"
  jq -r --arg l "$l" --arg a "$a" '.[][]|select(.user.login==$l)|select((.submitted_at//"")>$a)|["review",.id,.submitted_at,.commit_id,.state,((.body//"")|.[0:60]|gsub("[\n\t]";" "))]|@tsv' "$d/reviews.json"
  jq -r --arg l "$l" --arg a "$a" '.[][]|select(.user.login==$l)|select(.created_at>$a)|["issue-comment",.id,.created_at,"","",((.body//"")|.[0:60]|gsub("[\n\t]";" "))]|@tsv' "$d/issue-comments.json"
  jq -r --arg l "$l" --arg a "$a" '.[][]|select(.user.login==$l)|select(.created_at>$a)|["inline-comment",.id,.created_at,.commit_id,"",((.body//"")|.[0:60]|gsub("[\n\t]";" "))]|@tsv' "$d/inline-comments.json"
}

codex_marker() {  # codex_marker <snapshot-dir> -> id, updated_at, marker JSON of each Codex state comment
  jq -r '.[][]|select(.user.login=="chatgpt-codex-connector[bot]")|select((.body//"")|test("codex-review-state:v1"))|[.id,.updated_at,((.body|try capture("codex-review-state:v1 (?<j>\\{.*\\})\\s*-->";"s").j catch "UNPARSED"))]|@tsv' "$1/issue-comments.json"
}

trig_time() {  # trig_time <snapshot-dir> <exact comment body> -> created_at of the latest such comment
  jq -r --arg b "$2" '[.[][]|select(.body==$b)|.created_at]|max' "$1/issue-comments.json"
}

event_time() {  # event_time <snapshot-dir> <timeline event name> -> time of the latest such event
  jq -r --arg e "$2" '[.[][]|select(.event==$e)|.created_at]|max' "$1/timeline.json"
}

watch_window() {  # watch_window <minutes> <label>: one snapshot every 2 minutes, one summary line each
  local end=$(( $(date +%s) + $1 * 60 )) d
  while [ "$(date +%s)" -lt "$end" ]; do
    d=$(snap "$2")
    printf '%s aug=%s codex=%s checks=%s draft=%s failed_reads=%s\n' "$(date -u +%H:%M:%S)" \
      "$(bot "$d" 'augmentcode[bot]' | wc -l)" "$(bot "$d" 'chatgpt-codex-connector[bot]' | wc -l)" \
      "$(jq '[.[].check_runs[]]|length' "$d/check-runs.json" 2>/dev/null || echo '?')" \
      "$(jq -r .isDraft "$d/pr-view.json" 2>/dev/null || echo '?')" "$(ls "$d"/*.FAILED 2>/dev/null | wc -l)"
    sleep 120
  done
}
EOF
```

How to read a snapshot: `ls "$d"/*.FAILED` must print nothing. If it prints a file, that part of the snapshot is UNOBSERVED; take another snapshot before judging any row.

## 6. Steps

Each step says what to run, what to read, and what the reading means. Save each reading verbatim into `probe-results.md` (section 8) with the command, the pull request number and the time.

### S0. Preflight (read-only)

```bash
git remote get-url origin                       # must name IronbellyOrg/IronClaude
gh repo view IronbellyOrg/IronClaude --json nameWithOwner -q .nameWithOwner   # must print IronbellyOrg/IronClaude
gh auth status
gh api "repos/$REPO/git/ref/heads/integration" --jq .object.sha                # BASE_SHA, write it down
gh api "repos/$REPO" --jq '{allow_auto_merge,default_branch}'                  # expect allow_auto_merge false
git ls-remote --heads origin 'probe/*'                                         # expect no output
ls -l "$SCR/retrigger-review.sh"                                               # must exist and be executable
```

Stop if the first two do not print the fork. Any other surprise is a question for the owner, not a reason to improvise.

### S1. Load the helper (local)

```bash
source "$EVID/probe-lib.sh"
```

### S2. Create the throwaway branch and its one commit (outward O1, O2)

```bash
BR="probe/issue-1047-g4g5-$(date -u +%Y%m%d)"
BASE_SHA=$(gh api "repos/$REPO/git/ref/heads/integration" --jq .object.sha)
gh api -X POST "repos/$REPO/git/refs" -f ref="refs/heads/$BR" -f sha="$BASE_SHA"
printf '%s\n' '"""Throwaway probe file. Never merged."""' '' 'def clamp(value, low, high):' '    """Return value limited to the range low..high."""' '    return max(high, min(value, low))' | base64 -w0 > "$EVID/gates.py.b64"
gh api -X PUT "repos/$REPO/contents/probe-1047/gates.py" \
  -f message="probe: throwaway file for a draft and ready test" \
  -f content="$(cat "$EVID/gates.py.b64")" -f branch="$BR"
gh api "repos/$REPO/commits/$BR" --jq .sha        # H1, write it down
```

Read: the last command prints a 40-character SHA different from `BASE_SHA`. The file's `clamp` function has an obvious bug (the arguments are swapped) so a working reviewer has something to report. This differs from the troubleshoot tasklist's "one trivial documentation commit": a documentation-only change could make a bot stay silent for lack of anything to say, which would look the same as "did not start" and ruin D1 and D3.

### S3. Open the throwaway pull request as a draft (outward O3)

```bash
PR_URL=$(gh pr create --repo "$REPO" --base integration --head "$BR" --draft \
  --title "[DO NOT MERGE] throwaway probe for a draft and ready test" \
  --body "Throwaway pull request that observes how review bots and CI behave on a draft and on a ready transition. It is closed without merging and its branch is deleted afterwards. Do not merge, review or comment.")
echo "$PR_URL"      # must start with https://github.com/IronbellyOrg/IronClaude/pull/
export N="${PR_URL##*/}"
export T0=$(gh pr view "$N" --repo "$REPO" --json createdAt -q .createdAt)
export H1=$(gh pr view "$N" --repo "$REPO" --json headRefOid -q .headRefOid)
echo "N=$N T0=$T0 H1=$H1"
```

Read: if the URL is not the fork's, stop (safety rule 5). Write down `N`, `T0`, `H1`. All later windows are measured from these.

### S4. Window 1: automatic behaviour on a draft (D1, D3, D6 first half, G4-READ draft). 10 minutes

```bash
watch_window 10 w1
d=$(snap w1-final); ls "$d"/*.FAILED 2>/dev/null
echo "D1 Augment activity since creation:";  bot "$d" 'augmentcode[bot]' "$T0"
echo "D3 Codex activity since creation:";    bot "$d" 'chatgpt-codex-connector[bot]' "$T0"
echo "D6a check runs on the draft head:";    jq -r '.[].check_runs[]|[.id,.name,.status,.conclusion,.started_at]|@tsv' "$d/check-runs.json"
echo "G4 draft read:"; cat "$d/rest-pull.json"; jq -c '{isDraft,mergeStateStatus,mergeable,autoMergeRequest}' "$d/pr-view.json"
```

What to read and how to rule (from the design tasklist):

| Row | Reading | Verdict |
|---|---|---|
| D1 (Augment starts on a draft by itself) | 0 lines | CONSISTENT with "does not start" |
| | 1 or more lines | REFUTED: it does start |
| D3 (Codex starts on a draft by itself) | same rule for Codex | same |
| D6a (CI runs on the draft head) | at least one check run with a `started_at` | CI runs on a draft |
| | none after 10 minutes | CI does not run on a draft (the guard can then never prove CI green; record it) |
| G4-READ (draft) | `mergeable_state` is `draft` and `mergeStateStatus` is `DRAFT` and `isDraft` is true | draft reads as not mergeable |

Rules that apply to every row: a failed or incomplete read is UNOBSERVED, never 0. Read the body text of every bot line. A bot message that only reports a quota, a setup problem or "skipped" is activity but not a review: record it, and rule the row UNOBSERVED for that bot unless the text itself says drafts are skipped (then that is the answer, quote it). A 0 only means "does not start on a draft" because the same bots answer triggers in S5; if S5 also gives 0 for a bot, its D1 and D3 zeros are INCONCLUSIVE (the bot may be dead, not drafts skipped).

### S5. Explicit triggers on the draft (D2, D4 code review). Outward O4, O5. 10 minutes

```bash
"$SCR/retrigger-review.sh" --pr "$N" --repo "$REPO" --body "auggie review"
"$SCR/retrigger-review.sh" --pr "$N" --repo "$REPO" --body "@codex review"
d=$(snap trig1)
export TA=$(trig_time "$d" "auggie review"); export TC=$(trig_time "$d" "@codex review")
echo "TA=$TA TC=$TC"
watch_window 10 d2d4a
d=$(snap d2d4a-final); ls "$d"/*.FAILED 2>/dev/null
echo "D2 Augment after its trigger:";  bot "$d" 'augmentcode[bot]' "$TA"
echo "D4a Codex after its trigger:";   bot "$d" 'chatgpt-codex-connector[bot]' "$TC"
echo "Codex state marker:";            codex_marker "$d"
jq -r '.isDraft' "$d/pr-view.json"     # must still print true
```

Rule (design D2 and D4): an answer is activity after the trigger time, on the draft head. For Augment a review whose `commit` column equals `H1`. For Codex a state marker whose `code_review.status` is `completed` and `code_review.commit_sha` equals `H1`, or a Codex review on `H1`. At least 1 answer while the pull request is still a draft: CONSISTENT (the trigger works on a draft). 0 after the full 10 minutes: REFUTED (the trigger does not work on a draft). The loop always runs its full 10 minutes, so an early answer does not shorten it; judge a bot only from the final snapshot. Keep the marker text printed at the end of this step: S6 compares its `security_review` part with the one after the security trigger.

Table cells this fills: Augment `draft_trigger` and Codex code review `draft_trigger`.

### S6. Security review trigger (D4 security half, D7). Outward O6. 10 minutes

Do this after S5 has ended, so the answers cannot be mixed up.

```bash
"$SCR/retrigger-review.sh" --pr "$N" --repo "$REPO" --body "@codex security review"
d=$(snap trig2); export TS=$(trig_time "$d" "@codex security review"); echo "TS=$TS"
watch_window 10 d4b
d=$(snap d4b-final); ls "$d"/*.FAILED 2>/dev/null
echo "Codex activity after the security trigger:"; bot "$d" 'chatgpt-codex-connector[bot]' "$TS"
echo "Codex state markers (look for a security_review part):"; codex_marker "$d"
echo "Reactions on the trigger comment:"
cid=$(jq -r --arg b "@codex security review" '[.[][]|select(.body==$b)|.id]|max' "$d/issue-comments.json")
jq -r '.[][]|[.user.login,.content,.created_at]|@tsv' "$d/reactions-comment-$cid.json"
echo "Reactions on the pull request:"; jq -r '.[][]|[.user.login,.content,.created_at]|@tsv' "$d/pr-reactions.json"
echo "Other checks or statuses from Codex:"; jq -r '.[].check_runs[]|select(.app.slug|test("codex|chatgpt"))|[.name,.status,.conclusion]|@tsv' "$d/check-runs.json"; jq -c '.statuses[]?|select(.context|test("codex";"i"))' "$d/commit-status.json"
```

D4 (security half): same rule as S5, tracked separately: at least 1 Codex answer after `TS` while draft is CONSISTENT, 0 after 10 minutes is REFUTED.

D7 (what a security review leaves on the pull request, so that the evidence field `security_review` can be defined): save the raw body of every Codex comment and review after `TS`. Candidate signal, read from real Codex comments in the repository's own fixtures (`/home/coder/workspaces/worktrees/IronClaude/issue-1047/tests/pr_submit/fixtures/codex-clean-pr334.json` and `codex-findings-pr336.json`): the state marker holds a `security_review` object next to `code_review`, with `commit_sha` and `status` (`completed` in both fixtures, with the findings flags `null`). The repository's Codex classifier ignores that object today (`detection-contract.md`). What is NOT known, and what this step must settle on a draft:
- Compare the marker from the end of S5 (before the security trigger) with the marker from this step. Write down `security_review.status` and `security_review.commit_sha` in each. If `status` is already `completed` on `H1` before `TS`, the field is set by the code review and says nothing about the trigger: it is not a completion signal for the security review.
- A signal counts as the security review's completion only if all three hold: it first appears or changes after `TS`, it is tied to `H1` (the marker's `commit_sha` or the commit on a review), and it is different from the code review's answer and from an acknowledgement. A reaction (such as an eyes emoji) is an acknowledgement, never a completion (design decision D-SEC).
- A signal that meets all three: D7 is CONSISTENT. Write the exact signature (surface, field names, values, the time it changed) into `probe-results.md`. This lets the evidence value `security_review` be defined.
- No such signal after 10 minutes: D7 is "no signature found". The shipped value `unobservable` stays, and it holds every release for a run with Codex configured. Per the design this is the owner's decision, not the runner's.

### S7. Pre-ready check (read-only)

```bash
d=$(snap preready); ls "$d"/*.FAILED 2>/dev/null
jq -r '.[].check_runs[]|[.id,.name,.status,.conclusion]|@tsv' "$d/check-runs.json"
jq -r '.[].check_runs[].id' "$d/check-runs.json" | sort > "$EVID/checkrun-ids-before-ready.txt"
jq -c '{isDraft,mergeStateStatus}' "$d/pr-view.json"; cat "$d/rest-pull.json"
```

Proceed only when every check run is `completed` (the "before" list must be stable). If not, repeat this step every 5 minutes for up to 20 minutes; if some run is still going after that, proceed and mark D6 second half UNOBSERVED. Also proceed only if the S5 and S6 windows have ended. Repeat the G4-READ draft rule here: `mergeable_state` `draft`, `mergeStateStatus` `DRAFT`.

### S8. Mark ready (D5, D6 second half, G4-READ ready). Outward O7. 10 minutes

No comment of any kind from now until S9. Post nothing.

```bash
gh pr ready "$N" --repo "$REPO"
d=$(snap ready0); export TR=$(event_time "$d" ready_for_review); echo "TR=$TR"
watch_window 10 d5
d=$(snap d5-final); ls "$d"/*.FAILED 2>/dev/null
echo "D5 Augment after ready:";  bot "$d" 'augmentcode[bot]' "$TR"
echo "D5 Codex after ready:";    bot "$d" 'chatgpt-codex-connector[bot]' "$TR"
echo "Codex state marker:";      codex_marker "$d"
echo "D6b new check runs after ready:"
jq -r '.[].check_runs[].id' "$d/check-runs.json" | sort > "$EVID/checkrun-ids-after-ready.txt"
comm -13 "$EVID/checkrun-ids-before-ready.txt" "$EVID/checkrun-ids-after-ready.txt"
echo "G4 ready read:"; cat "$d/rest-pull.json"; jq -c '{isDraft,mergeStateStatus,mergeable}' "$d/pr-view.json"
```

D5 rule (design): claim "marking ready starts a new Augment or Codex review on a head that already has a completed review". Count review objects (Augment) or Codex answers on `H1` with a time after `TR`.
- 1 or more per bot: CONSISTENT for that bot. Finalization must wait for that round. Table cell `ready_starts_review` is `yes`.
- 0 after the full 10 minutes: REFUTED for that bot. Cell is `no`.
- Timeline read failed or incomplete: UNOBSERVED.
- Late answer: an answer that arrives after `TR` to a trigger posted before `TR` (check that the S5 or S6 window really ended with an answer or with 10 minutes of silence) is not counted as ready-started. If it is the only new activity for that bot, D5 for that bot is INCONCLUSIVE.
- If a bot had no completed review on `H1` before ready (it never answered in S5 or S6), record the D5 reading as "first review on ready" and say so; it still fills the `ready_starts_review` cell.

D6 second half: the `comm -13` output lists check runs that exist after ready but not before. Empty is "ready starts no CI work" (CONSISTENT). Any id is "ready starts CI work" (REFUTED); record the workflow name. D6 as a whole is supported only when the first half (S4) AND this half are both observed.

G4-READ ready rule: after ready `mergeable_state` is no longer `draft` and `mergeStateStatus` is no longer `DRAFT`. Expect `BLOCKED` (the ruleset needs an approving review). `CLEAN` would be a surprise worth writing down.

### S9. Back to draft, then ready again (D9). Outward O8, O9

Still no comments.

```bash
gh pr ready "$N" --repo "$REPO" --undo
d=$(snap undo0); export TU=$(event_time "$d" convert_to_draft); echo "TU=$TU"
echo "G4 redraft read:"; cat "$d/rest-pull.json"; jq -c '{isDraft,mergeStateStatus}' "$d/pr-view.json"
watch_window 3 d9a
d=$(snap d9a-final)
echo "D9a activity after convert_to_draft:"; bot "$d" 'augmentcode[bot]' "$TU"; bot "$d" 'chatgpt-codex-connector[bot]' "$TU"
jq -r '.[].check_runs[]|[.id,.name,.status,.conclusion]|@tsv' "$d/check-runs.json"
gh pr ready "$N" --repo "$REPO"
d=$(snap ready2-0); export TR2=$(event_time "$d" ready_for_review); echo "TR2=$TR2 (must differ from TR=$TR)"
watch_window 10 d9b
d=$(snap d9b-final); ls "$d"/*.FAILED 2>/dev/null
echo "D9b Augment after the second ready:"; bot "$d" 'augmentcode[bot]' "$TR2"
echo "D9b Codex after the second ready:";   bot "$d" 'chatgpt-codex-connector[bot]' "$TR2"
jq -r '.[].check_runs[].id' "$d/check-runs.json" | sort | comm -13 "$EVID/checkrun-ids-after-ready.txt" -
```

If `--undo` fails, record its error text (it is also the live answer to gate G1, "converting to draft is available on this plan") and skip the rest of S9.

D9 rules:
- D9a (going back to draft): any new bot activity or any cancelled check run after `TU` is recorded as "converting to draft starts or cancels something". None is "nothing". Also confirm the draft read: `mergeable_state` `draft`, `mergeStateStatus` `DRAFT`.
- D9b (a second ready on a head that was already reviewed after the first ready): 1 or more new answers per bot after `TR2` means every ready call starts a new review round, so a draft and ready loop is not free and the design's bound (ready calls at most 1 plus the push count, `design-spec.md` section 5.4 step 5) is what keeps it finite. 0 after 10 minutes means a second ready on the same head starts nothing. No new check runs is expected.

### S10. Clean up (outward O10, O11). Also the abort path

```bash
gh pr close "$N" --repo "$REPO"                                        # no --comment, no --delete-branch
gh api -X DELETE "repos/$REPO/git/refs/heads/$BR"
# verify
gh pr view "$N" --repo "$REPO" --json state,isDraft,mergedAt,autoMergeRequest -q .
gh api "repos/$REPO/git/ref/heads/$BR" 2>&1 | head -2                  # expect 404 Not Found
git ls-remote --heads origin 'probe/*'                                 # expect no output
```

Read: `state` is `CLOSED`, `mergedAt` is null, the branch lookup says Not Found, `ls-remote` prints nothing. If the pull request shows `MERGED`, stop and report to the owner at once. The branch is deleted through the API on purpose: `gh pr close --delete-branch` also tries to delete a local branch and could move this worktree's checkout.

If a step failed before S3, only O1 and O2 exist: run only the `DELETE` line and verify.

## 7. Pass and fail rules

The design closes a gate by observation, not by a favourable result: its decisions are fail closed whatever the bots do (`design-spec.md` section 6.3). So each gate has two verdicts: is it VERIFIED (every row observed), and what the result means for the feature.

Row verdicts use the design's four words: CONSISTENT, REFUTED, INCONCLUSIVE (not enough time or an unattributable answer), UNOBSERVED (a read failed or was incomplete).

### G5 (Augment, Codex, security review and the workflows on draft and ready transitions)

G5 is VERIFIED when all of these hold:
1. D1, D2, D3, D4 (code and security), D5 and D6 (both halves) each have a verdict of CONSISTENT or REFUTED. No UNOBSERVED, no INCONCLUSIVE.
2. D7 has either a written signature or a recorded "no signature found".
3. D9 has a verdict or a recorded `--undo` failure.

Otherwise G5 stays OPEN and the results file names every row that blocks it.

What the verified result means for the feature, taken from the design:

| Result | Consequence |
|---|---|
| A stream's `draft_trigger` is `no` (D2 or D4 REFUTED) | A guarded run holds the draft, names that stream as the blocker and ends `terminal_augment_no_response` or `terminal_timeout` (requirement REQ-1047005, risk R1). A short ready window as a fallback needs the owner's separate approval (owner switch O2). Never treated as a quiet pass. |
| `draft_trigger` is `yes` for every configured stream | The initial triggers work as designed. |
| `ready_starts_review` is `yes` or unknown for a stream | The post-ready window waits for it (already designed). |
| D6 first half fails (no CI on a draft) | The guard can never prove CI green; `--merge-guard off` is the supported path for such a repository. Recorded, no code change. |
| D6 second half fails (ready starts CI work) | The post-ready window must wait for CI on the final head; it already does. Recorded. |
| D7 finds no signature | The value `security_review` stays `unobservable` and holds every release when Codex is configured. Owner decides (design D-SEC). |
| D9b shows a new review round per ready | The bound `ready_calls <= 1 + push_count` is what keeps the loop finite. Recorded. |

### G4 (a draft is reported as not mergeable; auto-merge)

G4-READ PASSES when all three readings hold: while draft (S4, S7, S9) `mergeable_state` is `draft`, `mergeStateStatus` is `DRAFT`, `isDraft` is true; after ready (S8, S9b) none of these says draft; after `--undo` (S9) they say draft again. G4-READ FAILS if any draft reading says something else (for example `clean` or `blocked`) or any ready reading still says draft. A failure is recorded and changes no code: the design already calls a draft "a workflow barrier, not a universal lock".

What this probe cannot show, and says so: the probe never attempts a merge, so it cannot prove that the web merge button, the API or a merge queue refuse a draft. D8 (converting to draft disarms an armed auto-merge) is not run, because the repository has auto-merge turned off and enabling it is a settings change. The design's rule needs no D8 result: an armed auto-merge at the final decision holds the release, and a newly armed one in the post-ready window gives the outcome `auto_merge_armed` (design decision D-AM). So G4 can be called VERIFIED for the read only, with D8 and the merge-attempt parts stated as open. If the owner wants D8, see section 10.

## 8. Recording the results

Write `/home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/issues/1047/probe-results.md` after S10 (or after an abort) with these parts, copying commands and outputs verbatim:

1. Header: pull request number and URL, branch, `T0`, `H1`, `TA`, `TC`, `TS`, `TR`, `TU`, `TR2`, who ran it, the date.
2. One table: row (D1 to D7, D9, G4-READ), command, observed values, verdict, evidence folder (a path under `/home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/issues/1047/probe-evidence/`).
3. The G4 and G5 verdicts from section 7 and the consequence lines that apply.
4. The proposed values for the probe table in `~/.claude/skills/sc-pr-submit-protocol/refs/merge-guard.md` section 8, one per cell:

| Cell | Taken from |
|---|---|
| Augment `draft_trigger` | D2 (`yes` if CONSISTENT, `no` if REFUTED, `unknown` if not decided) |
| Augment `ready_starts_review` | D5 (and D9b as a note) |
| Codex code review `draft_trigger` | D4 code review half |
| Codex code review `ready_starts_review` | D5 |
| Codex security review `draft_trigger` | D4 security half |
| Codex security review `ready_starts_review` | D5 (any new security answer after `TR`) |
| Codex security review answer signal | D7 signature, or `unobservable` |
| CI on this repository | D6 both halves |

5. Items left open and why (D8, merge attempts, `boundary-guard.yml` not exercised).

This procedure does not change any file in `src/`. Filling the probe table cells and the sentence "gates G4 and G5 stay unverified" in `src/superclaude/commands/pr-submit.md` is a separate doc change (the design requires the shipped cells to equal this record), made on a branch through the normal pull request path after the owner has read `probe-results.md`.

## 9. What the worker checked while writing this (read-only)

`gh --version` and `--help` for the flags used; `gh api repos/IronbellyOrg/IronClaude` (auto-merge setting), `.../branches/integration/protection` (404, so the protection is a ruleset), `.../rulesets` and the `protect-integration` ruleset, `.../issues/1320/timeline` (bot activity), `gh pr view 1320`, `gh api user`; `git ls-remote --heads origin 'probe/*'` (no output); local reads of the workflows, `CODEOWNERS`, the pr-submit scripts and the design files. No `gh` call that writes, no push, no comment.

Not verified: the exact text each bot posts when it declines a draft or runs out of quota; whether `gh pr ready --undo` works on this plan (gate G1, answered by S9); whether the marker's `security_review.status` really tracks a security review run on a draft (the two fixtures show only `completed` with null findings flags, and the helper's `jq` filter was tested only on that fixture shape, not on live GitHub output); the timing of the three workflows (the repository's last full test run took about 9 minutes locally, CI time is unknown).

## 10. Optional and not part of this run: D8, auto-merge after converting to draft

Needs a separate owner go, because it changes a repository setting and arms auto-merge. Preconditions: the owner turns on "Allow auto-merge" for the repository, and the pull request reads `mergeStateStatus` `BLOCKED` (not `CLEAN`), which the ruleset's required review should give. Arm only when `BLOCKED`, so nothing can merge without an approval.

```bash
gh pr view "$N" --repo "$REPO" --json mergeStateStatus -q .mergeStateStatus   # must print BLOCKED
gh pr merge "$N" --repo "$REPO" --auto --merge
gh pr view "$N" --repo "$REPO" --json autoMergeRequest -q .autoMergeRequest   # armed
gh pr ready "$N" --repo "$REPO" --undo
gh pr view "$N" --repo "$REPO" --json autoMergeRequest,isDraft -q .           # still armed (HOLD rule is real) or disarmed
gh pr merge "$N" --repo "$REPO" --disable-auto                                # always, before S10
```

Then turn the repository setting back off. Record "disarmed" or "still armed".
