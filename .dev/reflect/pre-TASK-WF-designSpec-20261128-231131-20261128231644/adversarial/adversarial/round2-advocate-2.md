# Round 2 rebuttal: advocate 2

Keys: P = `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md`; S = `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md`; R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. Lines re-read for this round.

| point | your final grade | changed from Round 1 (yes/no) | confidence | evidence path:line |
|---|---|---|---|---|
| C-014 | not a defect | yes (was Medium) | 75% | R:169 "Every connection is paginated in full: ... comments, edits and title events"; R:159 hours text "belongs to its last edit"; P:80 parses the claim comment's lines |
| C-016 | Blocking (Missing) | yes (was Medium) | 65% | R:537 "The dataset header holds the gap rule and every idle threshold"; S:201 "fixtures for FR-3..FR-12"; P:91 "The manifest lists the policy SHA-256"; P:119 per-record thresholds only |
| C-018 | Note | yes (was Medium) | 70% | P:20 "Every file this plan creates lands under `.dev/estimation/`"; P:189; `~/.claude/skills/sc-reflect-protocol/SKILL.md:582` |
| X-001 | Blocking (Missing) | yes (limb only; was Decision) | 75% | R:542 "a test fails when any path of a dataset pull request is neither mapped, ignored nor listed as unmapped"; P:151 unit cases only; S:65 "`subsystems` (from the registry ...)"; P:154 reruns `table.py` only |
| C-017 | Blocking (Decision), confirmed | no | 70% | P:22 "every `gh` call names its repository explicitly"; P:56 "`gh repo list IronbellyOrg`"; P:67 "`gh api graphql`"; `~/.claude/skills/sc-implement-protocol/refs/qa.md:311` "a plan `## Constraints` item is violated" |
| C-015 | Medium, confirmed | no | 65% | `.pre-commit-config.yaml:17` "end-of-file-fixer", `:19-25` no `.dev/estimation/` exclusion, `:31` "--maxkb=1000"; P:70 "the `.sha256` files match the stored JSON" |

**Reasoning.**

C-014: R:169 lists edits as a connection that acquisition must page through. So the fetch at P:67 is required acquisition, not waste. R:159 makes the last edit the right hours text, which P:80 already reads. No decision, check or deliverable rests on reading the history in P0. I withdraw the finding.

C-016: S:201 requires step-1 tests for FR-3 to FR-12, which includes FR-6. FR-6 has no acceptance line. P:119 covers only its second half (active hours at each threshold in every record). A hash cannot show the gap rule or the threshold list. Once Clay sets O-1 and `policy.json` changes, the approved snapshot no longer states which thresholds it used. I graded C-002 Blocking (Missing) for exactly this pattern (an FR test named in the build step but absent), so the same grade applies here.

C-018: No task runs reflect, and P:189 is the C-001 check. A baseline of pre-existing changes, which C-001's fix needs anyway, also covers this case. It is not a separate omission in substance.

X-001: Missing is visible on the page: the R:542 test is absent and nothing fills `subsystems`. The Decision limb rests on a disagreement that could happen but has not been shown.
