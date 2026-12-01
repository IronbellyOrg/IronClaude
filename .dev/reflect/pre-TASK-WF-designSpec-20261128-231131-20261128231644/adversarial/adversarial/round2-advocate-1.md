# Round 2 rebuttal: advocate 1

Citation keys: P = `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md`; S = `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md`; R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. Repository root = `/home/coder/workspaces/worktrees/IronClaude/issue-721`.

| point | your final grade | changed from Round 1 (yes/no) | confidence | evidence path:line |
|---|---|---|---|---|
| C-014 | not a defect | no | 95% | P:67 captures “userContentEdits”; P:80 parses current comment; R:159 says re-claimed hours belong “to its last edit” |
| C-015 | Medium | yes | 90% | .pre-commit-config.yaml:17 “end-of-file-fixer”, :19-25 no estimation exclusion, :31 “--maxkb=1000”; P:70 “hash ... stored JSON” |
| C-016 | Blocking (Missing) | no | 95% | R:537 “dataset header holds the gap rule and every idle threshold”; P:91 “policy SHA-256”; P:33 freezes policy separately; P:119 records thresholds but no header rule |
| C-017 | Blocking (Decision) | yes | 94% | P:22 “every gh call” with two allowed forms; P:56 “gh repo list IronbellyOrg”; P:67 “gh api graphql”; /home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:311 “Constraints item is violated” |
| C-018 | Note | no | 90% | /home/coder/.claude/skills/sc-reflect-protocol/SKILL.md:582 “Write docs/memory/reflect/...”; P:20 “Every file this plan creates”; P:189 excludes “docs/” |
| C-019 | not a defect | yes | 96% | P:19 “deferred on purpose, not dropped”; S:27 later execution waits for approval; fuller matrix commentary changes no P0 deliverable |
| A-001 | not a defect; QUALIFY | yes | 98% | S:6 “input” names R; S:14 “turns the merged requirements” into design and “decides” open points; P:184 directly consumes owner decisions |
| C-001 | Blocking (Decision), agreed | no | 99% | P:189 “git diff --name-only”; existing acceptance check misses newly untracked files |
| C-003 | Blocking (Missing), narrowed, agreed | no | 97% | P:19 already says “approval recorded”; P:190 asks approval; S:203 “pull request and the story file”; R:615 “proposal version” |
| X-001 | Blocking (Missing) | no | 96% | S:65 “subsystems (from the registry...)”; R:542 requires a failing dataset-wide test; P:151 gives unit cases; P:154 reruns “table.py” only |

**Reasoning (under 300 words).**

C-014: An unused captured source is not necessarily a defect. No wrong estimate, forbidden fetch, or required consumer remains established. Removing it is an optional simplification.

C-015: I concede an unhandled operational weakness. A hook that changes captured bytes leaves the old hash stale. Thus P:70 can pass before staging and fail after the commit workflow, unless hashes are recomputed or captured bytes already satisfy the hooks. The size cap can prevent the commit outright. Actual rewriting and page sizes remain unverified; Medium, not proven corruption or data loss.

C-016: What is absent is the dataset's own copy of its gap rule and complete threshold list, not computation policy. P:33 and P:115-119 supply computation and per-record results. R:537 nevertheless explicitly requires self-describing header content, incorporated by S:201's FR-3..FR-12 tests. That required-content check is unmet: a hash cannot disclose its inputs. Missing does not require proving a wrong number. No separate numerical decision is claimed to depend on duplicated policy text.

C-017: I concede the quoted constraint's literal forms conflict with required calls, affecting the managed final acceptance gate. That is Decision, not merely safer wording.

C-018: This is a surrounding review's write, not a plan-created deliverable. No task invokes reflect. A pre-existing review change can trouble the broad diff check, but that belongs to scope-baselining, not a separate substantive product omission. Retain Note.

C-019: I withdraw the Note: fuller versus shorter coverage commentary is not itself a defect.

A-001: QUALIFY expresses my existing precedence caveat more accurately: incorporated requirements bind, explicit design refinements prevail, and untracked status alone is irrelevant.

X-001: Pick Missing for the absent record-refresh handoff and required dataset-wide test; possible conflicting classifiers are not an observed wrong Decision.
