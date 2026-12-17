Status: complete

# Result: design of the iteration-planning skill (`/sc:iteration-plan`)

Written 10 December 2026, 12:50 PM Central. Design only: nothing was built, installed, committed, pushed or written to GitHub. Everything is in `.dev/brainstorms/20261209-iteration-planning-skill/` in the worktree `iteration-planning-skill` (branch `clayphi/iteration-planning-skill`), all untracked.

| Status | Result |
|---|---|
| DONE | The brainstorm finished (three drafts debated, scored, merged, re-read) and the design is written: `design-spec.md`, 19 sections. |
| DONE | Three independent reviews ran. The first two failed and were fixed; the third failed too. |
| NEXT | **Your decision:** one blocking finding is still open and the review cap (3 reviews, 2 fix cycles) is used up. Section 6 says what it is and what I recommend. |

## 1. Where it stands

**The review verdict is FAIL, not PASS.** One blocking finding is open (B3-1, section 6). The rules for the review loop forbid a fourth review and forbid calling the design passed while a blocking finding is open, so I stopped here and changed nothing after the third review. The design is complete and checked in every other respect: every name in it (15 waves, 31 script verbs, 25 templates, 14 gates, 35 error codes, 29 config fields) equals the merged requirements, checked by a script (`design-checks/check_design_vs_requirements.py`, result PASS).

**What happened after the workspace restart.** Of the three drafts, the haiku one was whole; the opus draft (cut off after section 3) and the sonnet draft (cut off after section 7) were completed in place from where they stopped, not redone. Then the pipeline ran from the diff analysis to the merge.

## 2. The skill in plain English

`/sc:iteration-plan` plans one iteration (a sprint) for whatever team a single config file describes, in the way Iterations 3 and 4 were planned, but in a fixed order that can stop and continue. It reads every open issue in every repository the team names. Agents write one structured card per issue. Scripts group issues into themes, find duplicates and hidden dependencies, and decide with written rules which issues are in and which are out, with a reason for each. Whole themes go to people by who owns an area, who has access to which repository and who can do which kind of work; a newer person gets a lighter load and a person who is leaving gets none. The order of work comes from a fixed sort and a topological order of dependencies. Then scripts build the files each owner reads: one epic file per owner, one feature file per theme, one story file per issue, plus an overview per owner and a message per owner.

A second agent that did not write the plan reviews it against live GitHub. The owner then approves one exact line, tied to a fingerprint of the reviewed plan, and only then does the skill write to the Project board (add the issue, set the Iteration, add or remove assignees), reading every value back and listing what the writer account could not write. A person publishes the handoff files with `/sc:pr-submit --monitor 3`; the skill itself commits, pushes and merges nothing.

It is run by a person, or by a coordinator on the person's recorded authorization, never by a worker. It asks a person only four things: the approval, the review cap, an unresolved branch role, and who publishes. Everything lives in a run folder outside every checkout, every wave records what it read, and `--resume` continues at the first unfinished or stale wave, so a restart like last night's costs nothing.

It never: writes to GitHub before approval, touches priority, milestones or ClickUp, files issues, uses a time or capacity estimate as a reason, supervises story agents, or names a person, organization, repository or branch in its own text.

## 3. Decisions taken

The full table is section 2 of `design-spec.md` (21 decisions, D1 to D21). The ones that shape everything:

- **Name and shape:** `/sc:iteration-plan` (the command) plus `sc-iteration-plan-protocol` (`SKILL.md` with the file table and the error table, one reference file per wave; no line limit, DV14), Python scripts in the skill folder run with `uv run --no-project python`. Modeled on `sc-coordinator-protocol` (structure) and `sc-closeout-protocol` (scripts decide, the model judges, scripts write after reading). It follows the IronClaude skill rules R1 to R24, row by row in section 13.
- **No weights.** Rules, tiers and sort keys with a reason for every row. Both runs failed review because of stale facts and inconsistent people, never because of a wrong ranking.
- **Capability and access are data** in the config (access per repository, capability tags, owned areas, light-load profile, status leaving or left). There is no capacity field; the no-time-estimate rule stands.
- **Cross-issue analysis is a mandatory wave**; the decisions step stays dropped; owner holds, permission, spend and removal are gates no agent may decide.
- **Branch names are never in the skill.** They come from each repository's identity file; a config map is a stopgap that is refused once an identity file exists; the live default branch never counts.
- **Review cap:** 3 reviews of one finding, no fourth, only decision-grade findings can be accepted at the cap.
- **Build in three increments** (section 15): read-only planning to the approval brief (writes nothing to GitHub); the board write with read-back; handoffs, publication, refresh and moves.

**Where this design departs from the merged requirements** (checked against the code and contracts; the errata table in section 2 lists every requirement section affected, and where they disagree the design wins):

1. **Approval channels (DV1).** The requirements said approval counts only if the person types it in the session. The worker contract (`WORKER-CONTRACT.md`, WC-3, extended by the owner on 8 Dec 2026) also counts a coordinator's relay that quotes the person's own words, and the dashboard once released. The design follows the contract; the line must still be exact.
2. **Blocked-by writes default off (DV2).** The claim skill stops anyone claiming an issue with an open blocker, so a wrong link blocks someone who never saw the plan.
3. **Three build increments (DV3).**
4. **One new worker agent, `iterplan-worker` (DV4).** The requirements named `rf-analyst`, which IronClaude retired on 4 Dec (commit `04fd05b75`, issue 1188: removal of six unused agents) and the installer deletes; the other candidate, `rf-qa`, has a shell and bypassed permissions, which is wrong for an agent that reads other people's issue text.
5. **`branch_issue_pattern` config field (DV5)** so the "work already picked up" check does not hard-code IronClaude's `issue-<N>` branch naming.

## 4. Open questions, with my recommendation

Each is its own item with research, overview and recommendation in section 17 of the design.

| Question | Recommendation |
|---|---|
| Q1 name, one command, where run records live | `/sc:iteration-plan`; `--resume`, `--refresh`, `--status`, no `--wave`; run folders under a configured `run_root` outside every checkout |
| Q2 weights or rules | Rules and sort keys, no weight table |
| Q3 capability, capacity, no-estimate rule against Clay's later request for evidence-based estimates | Capability fields yes, capacity field no; ask Clay once whether his 28 Nov requests were about the separate estimator only |
| Q4 decisions step or questions answered in the work | Answered in the work, with the gate guard run B lacked |
| Q5 cross-issue wave mandatory or not | Mandatory (one slice and one worker for a small iteration) |
| Q6 worker kinds | One new agent `iterplan-worker` with only read and edit tools, five prompt kinds, `Edit` confined by a guard hook (see section 6) |
| Q7 what it writes | Four kinds on by default; blocked-by add and remove off by default; never Priority, milestone or ClickUp |
| Q8 branches | Roles from the identity file; no branch name in the skill |
| Q9 publication and hand edits | A person publishes; built files are fenced and hashed; text after the fence survives a rebuild |
| Q10 the 13 source contradictions | All settled in section 16 (for example: an umbrella issue is never selected unless a ruling says it is real work; large changes are left out; no timed nudge ladder) |
| Q11 model pin | Record the models, do not stop; this departs from Clay's 25 Nov ruling so it needs his yes |
| Q12 size | One skill, scripts in the skill folder, no CLI package |
| Q13 plugin copy | None in the first build; decide at registration |
| Q14 who may open the pull request | A maintainer Clay names (new team members file an issue instead) |
| Q15 approval channels | Chat and a quoted coordinator relay today; dashboard when released |
| Q16 blocked-by default | Off |

**Decisions that belong to you** (section 17 ends with them, one line per answer): the model pin, blocked-by writes for the first run, whether Clay's estimate requests were about the estimator only, who builds and opens the pull requests, who adds the agent file, guard or return-text model for the worker (below), the command name, the plugin copy, and whether an informational time projection is ever wanted.

## 5. How the review went

| Round | Verdict | Blocking findings | What was done |
|---|---|---|---|
| 1 | FAIL | 2: the worker agent `rf-analyst` no longer exists in IronClaude; agents reading issue text had a shell and the writer's GitHub login | I verified both against the code. Fix 1: one new agent with `Read, Grep, Glob, Edit` only, a reads-per-target rule, an errata table, 6 medium and 10 note fixes |
| 2 | FAIL | 1: that agent's `Edit` could change any file it can reach | Fix 2: a `PreToolUse` guard hook modeled on the `issue-estimator` agent, plus 4 medium and 8 note fixes |
| 3 | FAIL | 1 (B3-1, below) | No fix: the cap is reached. 5 medium findings and 6 notes recorded |

Reviews are in `review/review-1.md`, `review-2.md`, `review-3.md`; fix logs in `review/fix-log-1.md` and `fix-log-2.md`.

## 6. The open blocking finding, and my recommendation

**B3-1.** The guard hook that keeps the worker agent's `Edit` inside its own file only protects when the hook script can actually start. Claude Code treats a hook that cannot start (script missing, not executable, a project copy of the agent shadowing the installed one, or the hook switched off) as a non-blocking error, and the edit goes through. The design says "a missing guard fails closed", which is false for those cases, and it has no check before a worker starts. The agent that the guard is modeled on (`issue-estimator`) has exactly such a check (`preflight()` in `sc-issue-protocol/scripts/estimate_lookup.py`); the design copied the guard but not the check. An injected instruction in an issue could then edit one of the skill's own scripts, which the next step runs with the writer's GitHub login, before any approval.

The reviewer gave the exact fix (five edits to sections 8, 14, 15 and 18: a preflight that refuses to start workers unless the guard script, its tools, the agent copy and its frontmatter check out; install-folder hashes compared at the end of each wave; `onFailure: block` on the hook; a corrected risk row; a preflight test file). It is in `review/review-3.md`, finding B3-1.

**What I recommend:** accept that fix text, apply the five edits, and authorize one more bounded review round (the rules allow the person to authorize it; I may not on my own). Yes: I apply the edits and a fresh reviewer checks them once. No, take the other route: choose the "return-text" model for the worker (decision 6 in section 17): the worker has no `Edit`, returns its text, and a script saves and checks it, so no guard and no B3-1; it costs the in-place filling and the quiet-file rule that the templates and the resume rule rely on (round 3's medium finding M3-3 lists what changes). If you do neither, the design stays at FAIL and nothing should be built from it.

## 7. Follow-up candidates (recorded only; no issue was filed)

From round 3 (medium, do not fail the review): how pointer files and bindings are created and removed; the worker may read the whole run folder, which is wider than its job; decision 6's "No" branch understates what the return-text model changes; what the unbuilt waves report in increments I-1 and I-2; the guard's tests do not cover its new behaviour. Six notes (for example two folders both named `guard/`; the example config switches blocked-by on, which the first increment would refuse). From the merge: seven small notes not applied (`merge/fix-log.md`, R-019 to R-024 and R-026). Whether to open an issue for these is your call; I filed nothing.

## 8. What I could not verify

The identity-file format (not decided); whether the writer's token can write the Project; whether GitHub accepts a blocked-by link whose blocker is in another repository; whether the dashboard answer path is released; whether a frontmatter hook is honored under bypassed permissions; the real line counts of `SKILL.md` and each reference (estimates until files exist); the `model:` pin for the new agent. Each is marked UNVERIFIED where it matters (design sections 17 and 18). Nothing in this run was a live run against GitHub.

## 9. Files

- `design-spec.md` (the design, 839 lines), `merged-requirements.md` (the detailed requirements it points to, 1,142 lines), `procedure-review.md` (how Iterations 3 and 4 were planned), `seed-brief.md`, `STATUS.md` (one line per phase).
- `nested/adversarial-1/adversarial/`: the three drafts, `diff-analysis.md`, `debate/` (two rounds), `invariant-probe.md`, `scoring/`, `base-selection.md`, `refactor-plan.md`, `merge/` (workers, re-scan, fixes), `merge-log.md`, both return contracts.
- `review/`, `design-checks/`, `design-parts/` (the section drafts the design was assembled from; `design-spec.md` is the master).
