# Round 2: advocate for Variant B (persona qa), rebuttal to Advocate A

Path aliases (all absolute, all Read in this session):
- PLAN = `/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md`
- SRC = `/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md`
- REQ = `/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md`
- IMPL = `/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/SKILL.md`
- CSTEP = `/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md` (installed copy `/home/coder/.claude/skills/sc-implement-protocol/refs/commit-step.md` holds the same text at lines 117, 123 and 137, checked by Grep)
- WTC = `/home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/worktree_cleanup.py`
- VB = `/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/adversarial/adversarial/variant-2-original.md`
- A2 = `/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/adversarial/adversarial/rounds/r2-advocate-A.md`

## Response to criticisms

1. **The optional limits file (C-010, X-003): I concede Blocking(Missing).** My Round 1 case was that nothing named rests on the option. That answers the Decision test, not the Missing test, and the rubric makes Missing a separate route: "a required deliverable/behaviour named by the spec ... is absent". The spec's interface section names it, SRC:65 "superclaude evidence check   --staged | --range <a>...<b> [--limits <file>]", and the plan's Task 6 names only PLAN:105 "`check --staged` and `check --range <a>...<b>` call the pure policy". My own best counter-quote turns against me on a second reading: SRC:39 says "defaults live in one table in K1". A table of *defaults* implies something can override it, and the only override the spec names is `--limits`. SRC:36 also passes limits in as an argument, "decide(fact, limits) -> Verdict", so the policy is built to take a table from outside. The requirements do not mention the option (Grep of REQ for `--limits` found nothing), so the plan reviser must define the file format and precedence itself, as A says. That makes the fix small, not optional.

2. **Per-slice checks and commits (C-007): I concede the label Missing and A's per-slice map over my per-task fix, with one correction to A's fix.** A is right that the fix does not have to change PLAN:19 ("Run `make sync-dev` and `make verify-sync` before a task is complete"); it adds checks at slice ends, so it supplies an absent required behaviour (REQ:306 "Each slice is its own commit and passes `make test`, `make lint` and `make verify-sync` on its own"). My per-task fix (VB:67 "add \"and `make test` and `make lint` pass\" to the rule that applies to every task") covers the checks but not "its own commit". But A's map, "a separate commit at each slice boundary" (A2:23), cannot be produced by the executor as written, see New evidence 2: the executor commits only under a person-typed flag and at most three tasks per commit, while S1 spans five plan tasks. So the grade is Blocking(Missing), and the fix must also say who makes each slice commit.

3. **Saved-path listing test (C-006): I agree Blocking(Missing), and I withdraw my card's "nothing shows" framing.** The test is named, REQ:314 "plus a test confirming that `saved-paths.txt` lists spool members", and the plan's nearest line tests something else, PLAN:126 "with the archive written and its members verified". I Read the archive code further than in Round 1: spool files are ignored, ignored files go into the archive (WTC:4547 "_write_archive(partial, worktree, todo_ignored)"), and the listing is built from archive members (WTC:4571 "saved = sorted(todo_untracked + [by_stored[n] for n in in_archive])"). So the listing is very likely right today. The test is still a named deliverable, and the spec itself leaves the fact open, SRC:141 "whether `saved-paths.txt` lists each member of `ignored.tar.gz`".

4. **Task 9's skip rule and detail cap (R2-11): I accept Blocking(Missing).** I graded it Medium (VB:94). By the same literal Missing test I now apply to `--limits`, two spec-named behaviours of the check are absent: SRC:49 "A path in `commit_paths` that is absent or a directory is skipped by this check (other rules own it)" and SRC:50 "`detail` holding one refusal line per hit, at most `LIST_CAP`". PLAN:148 has only "with one refusal line per hit". One narrowing for honesty: the deleted-path half is partly reached by the policy, PLAN:47 "A blob moved unchanged in a whole-package move and a deleted path are exempt", but Task 9 never says how the planner builds a fact for a path with no work-tree file when "size and line count come from the work-tree file" (PLAN:148). The directory skip and the `LIST_CAP` cap are fully absent. Grading an optional flag Blocking and these two Medium would be inconsistent.

5. **Policy lookup order and missing-policy stop (R2-12, X-002): Medium for the missing tests, Note for the order itself. I agree with A.** The order is the spec's, SRC:68 "in this order: `~/.claude/skills/sc-git-protocol/scripts/vcs_evidence.py`, then ...", so the plan copying it is not a defect. What is missing is a test: PLAN:110-112 test capture, ranges, "a git failure gives exit 2" and `--help`, nothing on the order or the stop. My card's second clause, that the stage planner imports its sibling (PLAN:148 "import the policy beside `vcs_rules`") while the command loads the installed copy first, is also a design fact from SRC:68, not a plan defect. A's refinement is right: an empty home folder alone proves the stop, not the precedence; sentinel copies are needed for that.

6. **Range check over this branch's history (R2-9, X-001): Medium, conditional. I agree with A.** I re-checked today: `git log --oneline origin/integration..HEAD` printed no commits, `git status --porcelain` shows the brainstorm folder as `?? .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/` (untracked), and `debate-transcript.md` in it is 149,366 bytes. So the refusal is possible, not measured. The plan has no stop rule for it: PLAN:240 "The CI job passes on the current branch history" with PLAN:23 "No git history rewrite".

7. **Retry-diff test (R2-10, C-009): Blocking(Missing), as I conceded in Round 1.** REQ:298 names "whose retry step 2 produces a 20,000-line attempt diff: the ledger `complete` line and the brief cite only summary paths"; PLAN:194 keeps only "Q6 writes a 5,000-line pytest log". My card's Medium (VB:86) was wrong.

8. **No way to check unstaged files (R1-1): I agree Blocking(Decision), and A's reading of the implement protocol is right.** Details in New evidence 1. None of Tasks 6, 12 or 13 gives an invocation: PLAN:105 offers two modes only, PLAN:188 says only "runs `superclaude evidence check` over every file the task wrote after Q1 and before the diff step", and PLAN:202 says only "the executor checks the files before the adviser runs and before a re-review complete line".

9. **Carriage return (C-008): here I do not follow A's downgrade all the way.** I agree the Task 3 phrase is a wording defect worth Medium. But the byte rule itself is absent from every task, and A's own literal-Missing reasoning for `--limits` applies to it more strongly. See Remaining disagreements.

## Updated assessment

After two rounds the two advocates use the same rule: Missing applies whenever the spec or requirements name a deliverable or behaviour that the plan lacks in substance, whether or not a caller rests on it; Medium is left for real defects where the named thing is present but untested or worded wrongly. Under that rule my card under-graded three points (C-009 retry test, C-010 `--limits`, R2-11 skip and cap) and was right to keep Medium for three (X-001 history risk, X-002 policy tests, the Task 3 CR wording). Variant B's lasting contributions are R2-11, R2-12, R2-9 and the `unavailable` reader rule in C-005 (REQ:273 "a reader whose raw bytes are gone returns `unavailable`, never `pass`"), which A now keeps (A2:6). Variant A's lasting contributions are R1-1, the per-slice commit framing of C-007, and the valid renumbering fix for C-002.

Grades I now support on the points the brief asked me to settle:

| Point | Grade | Basis |
|---|---|---|
| C-010 / X-003 `--limits` | Blocking(Missing) | SRC:65 names it; SRC:39 "defaults" implies an override; PLAN:105 omits it |
| C-007 slice gate | Blocking(Missing); fix = A's per-slice map plus a stated commit owner | REQ:306; CSTEP:117, :124 (New evidence 2) |
| C-006 saved-paths test | Blocking(Missing) | REQ:314 names the test; PLAN:126 tests something else |
| R2-11 skip and cap | Blocking(Missing) | SRC:49-50 vs PLAN:148 |
| R2-12 / X-002 | Medium (tests); Note (order) | SRC:68 prescribes the order; PLAN:110-112 omit the tests |
| R2-9 / X-001 | Medium, conditional | branch has no commits yet; folder untracked; 149,366-byte file present |
| R2-10 / C-009 | Blocking(Missing) | REQ:298 vs PLAN:194 |
| R1-1 | Blocking(Decision) | PLAN:105 vs PLAN:188, PLAN:202; IMPL:147 |
| C-008 | Blocking(Missing) for the absent byte rule; Medium for the Task 3 phrase | REQ:107 vs PLAN:62, PLAN:97 |

## New evidence

### 1. R1-1: the implement protocol gives no staging step before the check points

I Read the steps A cites. Q1 defines the written set: IMPL:140 "Touched files = paths this task created or modified via Write, Edit, or Bash (product paths, not the ledger)." The diff step forbids staging for its snapshot: IMPL:147 "Do not `git add` to the user index for this snapshot (that is not the `.dev/tasks/` rule: `.dev/tasks/` is always staged, `git add .dev/tasks`)." The only add in the commit procedure is late and flagged: CSTEP:117 "Nothing in this part runs without `--commit-tasks`", CSTEP:123 "**Q8a** after Q7 flushed `complete`", and CSTEP:137 step 5 "then `git add -- .dev/tasks` when it exists and is not ignored". The installed copy carries the same three lines (Grep of `/home/coder/.claude/skills/sc-implement-protocol/refs/commit-step.md` matched lines 117, 123 and 137 with the same text).

So A's reading is right on what matters: nothing in the protocol stages task-written files before the check point after Q1 or before the ledger line. IMPL:147 is scoped to "this snapshot", so it is not a blanket ban, and the always-staged rule leaves one route an executor could improvise: run `git add .dev/tasks`, then `check --staged`. That route still does not meet Task 12 as written, for two reasons I can cite. First, `--staged` is defined as REQ:254 "`superclaude evidence check --staged` checks the index against `HEAD`", which is the whole index, not "every file the task wrote" (PLAN:188). Second, after a `capture --from` repair the index keeps the refused bytes until the path is staged again, and no task says so. The plan states neither the route nor its limits. Blocking(Decision) stands, because the fix changes the interface Task 6 defines (PLAN:105) or adds a staging contract the existing snapshot rule must be reconciled with.

### 2. C-007: the executor cannot make "each slice its own commit" without a stated owner

The executor's commit step has three limits that A's per-slice map does not address:

- It only runs when the person types the flag: CSTEP:117 "Nothing in this part runs without `--commit-tasks`, typed by the person in the option prefix of this invocation".
- One commit covers at most three tasks: CSTEP:124 "A batch (up to 3 tasks, every `start` written before any member runs) is one boundary and one commit after every member is `complete`."
- It never squashes or amends: line 162 of the same file (Grep) "Each boundary adds at most one commit", and the same line bans "`--amend`".

Slice S1 is "K1, K2, K3 and the red test" (SRC:137), which the plan spreads over Phase 2 ("## Phase 2: Pure evidence policy", PLAN:41, Tasks 2 and 3) and Phase 3 ("## Phase 3: Evidence capture command", PLAN:72, Tasks 4 to 6): five tasks, more than one executor batch. So "Each slice is its own commit" (REQ:306) cannot come out of the executor's commit step for S1 under any grouping. The plan must say either that slice commits are made by the person (or a closing step) after the slice's three checks pass, or how S1 is split. The grade stays Blocking(Missing); this is a correction to the fix text, not to the grade.

### 3. C-008: the byte rule is in no task

REQ:107 states the rule: "Lines are copied byte for byte, except that a CR before LF is dropped and any other lone CR is written as the two characters `\r`". A Grep of the plan folder for `CR\b`, `\r` and `lone` matched only PLAN:62 ("the summary holds no tab-free CR") and PLAN:97 ("CR and final-line-feed handling"). SRC names only "the file ends with one LF" (SRC:88). So no line the executor reads states what the summarizer must do with a CR; Task 5's acceptance line names the topic and leaves the behaviour to be guessed.

### 4. Branch state re-check for X-001

Run this session: `git log --oneline origin/integration..HEAD` printed nothing (exit 0); `git status --porcelain -- .dev/brainstorms/20261222-181959-issue-1591-evidence-guard` printed `?? .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/`; `ls -l` of `debate-transcript.md` in its `adversarial/adversarial/` folder printed 149366 bytes. The risk is real but conditional, as A now states.

## Final positions

AGREE / DISAGREE / SPLIT compare with Advocate A's Round 2 final position (A2:51-74).

| point | AGREE/DISAGREE/SPLIT | grade I support | one-line reason |
|---|---|---|---|
| S-001 finding count | AGREE | Note | Count is not quality; A's R1-1 outweighs any one extra B finding. |
| S-002 grade mix | AGREE | Note | A distribution decides nothing; my card under-graded C-009, C-010 and R2-11, and A's card graded C-008 Decision and left X-001, X-002 at Note. |
| S-003 reviewer-notes section | AGREE | Note | VB:133 "I did not measure file sizes" is disclosure, not evidence. |
| S-004 identity record | AGREE | Note | Provenance only; every finding here is decided on Read sources. |
| C-001 calibration outputs | AGREE | Blocking(Missing) | REQ:308 "Set each summary cap, each kind limit, ... E2's margin, E3 and the E5 range budget"; keep both cards' fixes. |
| C-002 producers before guard | AGREE | Blocking(Decision) | REQ:313 "It comes after S4"; move and renumber (A's fix), not my "depend on Task 13". |
| C-003 missing plugin copy | AGREE | Blocking(Decision) | PLAN:239 "both skill copies are byte-identical" cannot be met; an unmeetable acceptance line counts as Decision. |
| C-004 git-skill sentence | AGREE | Blocking(Missing) | SRC:113 "one sentence naming the `bulky-evidence` reason"; no task edits those files. |
| C-005 backup handoff and reader | AGREE | Blocking(Missing) | REQ:273 handoff, follow-up and "returns `unavailable`, never `pass`" vs PLAN:129 "stated in the archive log text". |
| C-006 saved-paths test | AGREE | Blocking(Missing) | REQ:314 names the test; WTC:4571 suggests the listing works, which makes the test cheap, not optional. |
| C-007 slice gate | SPLIT | Blocking(Missing) | Agree on grade and per-slice map; the fix must also name who makes each slice commit, since CSTEP:124 caps a commit at 3 tasks and S1 spans 5. |
| C-008 carriage return | DISAGREE | Blocking(Missing) for the byte rule; Medium for the Task 3 phrase | REQ:107's rule is in no task; PLAN:97 "CR and final-line-feed handling" names the topic, not the behaviour. |
| C-009 retry-diff test | AGREE | Blocking(Missing) | REQ:298 "a 20,000-line attempt diff" vs PLAN:194 pytest half only. |
| C-010 `--limits` option | AGREE | Blocking(Missing) | SRC:65 names it; SRC:39 "defaults" implies an override; PLAN:105 omits it. |
| C-011 Tier 1 verdicts | SPLIT | As A, except F6 (CR): Blocking(Missing) for the rule | Same split as C-008; F7, F9 now Blocking(Missing); F11, F12 Medium; F4, F8 Note. |
| X-001 branch-history range | AGREE | Medium, conditional | No commits on the branch and the folder is untracked today; PLAN:240 with PLAN:23 has no stop rule. |
| X-002 policy order and stop | AGREE | Medium (tests); Note (order) | SRC:68 prescribes the order; PLAN:110-112 test neither order nor stop. |
| X-003 `--limits` grade | AGREE | Blocking(Missing) | Same defect as C-010. |
| X-004 my alternative order fix | AGREE | Blocking(Decision) finding; my alternative is invalid | Every `Depends on:` names a lower task; "depend on Task 13" breaks that. |
| A-001 requirements bind the plan | AGREE | Note: confirmed | SRC:9 "It keeps every decision of the requirements and changes none." |
| A-002 slice is not one task | AGREE | Note: qualified | Slices map to task groups; New evidence 2 adds that S1 exceeds one executor commit. |
| A-003 executor loads changed helper | AGREE | Note: unproved, not needed | The order finding stands on REQ:313 alone. |
| R1-1 (extra) check on unstaged files | AGREE | Blocking(Decision) | PLAN:105 two modes only; IMPL:147 no add for the snapshot; CSTEP:123, :137 add only after Q7 under the flag. |
| R2-11 (extra) skip and cap | AGREE | Blocking(Missing) | SRC:49-50 vs PLAN:148; must not be lost in the merge. |

## Remaining disagreements

Two points remain open. Every other point is agreed on grade.

1. **C-008 (and F6 in C-011): carriage-return byte rule.** A: Medium for both the Task 3 phrase and the rule. Me: Medium for the phrase, Blocking(Missing) for the rule. Strongest evidence: REQ:107 requires "a CR before LF is dropped and any other lone CR is written as the two characters `\r`", and a Grep of the plan folder for `CR\b`, `\r` and `lone` finds only PLAN:62 "the summary holds no tab-free CR" and PLAN:97 "CR and final-line-feed handling". A grades `--limits` Blocking(Missing) because the spec names it and the plan lacks it (A2:29); the CR rule is a required behaviour named by the requirements that the plan lacks in substance, so the same test gives the same grade. Task 5 naming the topic is not delivering the behaviour, and AC-04's citation check (REQ:293 "resolves to a line equal to the raw line") rests on it. If the judge reads "CR and final-line-feed handling" as the behaviour present in substance, Medium is right and I lose this point.

2. **C-007 fix text (grade agreed, Blocking(Missing)).** A's map ends with "a separate commit at each slice boundary" (A2:23). Strongest evidence against that text as a complete fix: CSTEP:124 "A batch (up to 3 tasks ...) is one boundary and one commit", with SRC:137 putting "K1, K2, K3 and the red test" in one slice that the plan spreads over Tasks 2 to 6. The executor cannot make that slice one commit, and CSTEP:117 says it commits only when the person types `--commit-tasks`. The merged fix should keep A's per-slice map and add who makes each slice commit, or split S1.

Verification boundary: this is a source review. I ran only read-only commands (`git log`, `git status`, `ls -l`) and Read and Grep; I did not run any plan task, test or the proposed command.
