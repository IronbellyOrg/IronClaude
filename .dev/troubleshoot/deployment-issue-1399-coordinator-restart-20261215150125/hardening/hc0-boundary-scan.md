# HC0 Applicability, boundary scan and mechanism (Pipeline Hardening Closure)

Decision: `pipeline_hardening_applicable = true` (set once, here).

## Mechanism statement (feature-agnostic)
The escape class here is a decision made at a process boundary (a scheduler-run script calling another tool and starting a session) whose proof can be substituted by an adjacent one: a test with a fake of the other tool, or a log count, passes while the real restart sequence (saved state replayed by a runtime the script does not control, at times it does not control) still produces a duplicate or an unresumed session. The invariant must be proven at the real boundary (restart, then the scheduler tick, then the script, then the tool), not at the helper.

## Boundary-scan rows

| boundary_type | producer / transformers / consumer | evidence_source | risk | decision | rationale |
|---|---|---|---|---|---|
| CLI/subprocess | Orca terminal and worktree lists (JSON) / `jq` filter and the new verb / `orca agent launch` in the script | /usr/local/bin/coordinator-ensure:53-59, :65, :155; tier1-observation O4, O10 | a fake Orca in a test (the Coder test described in doc-context.md) cannot reproduce Orca's late replay of saved tabs, so a green test can coexist with the 2026-12-14 pile | applicable | the fix adds a new subprocess boundary (script to verb) on top of the existing one (script to Orca) |
| file-stdin-prompt | `PROMPT_TEMPLATE` (script :38-42) / `--prompt` argument / `ccsession-orca` | src/superclaude/skills/ccsession-tag/ccsession-orca:164-190 | any positional argument sets `plain=0` and disables the reopen, so prompt delivery itself decides resume versus fresh start | applicable | the delivery channel changes the behaviour the owner asks for |
| persisted-state | ccsession tab records, the new standing record and launch marker / the verb / the script | ccsession:728-791, observation-addendum O14 (207 records name the Coordinator folder) | records are history, so "a record exists" is not "a coordinator exists"; a stale record or marker blocks creation | applicable | resume and the one-creation limit depend on persisted state |
| duplicate-evaluator | three evaluators of "is this the coordinator": script title test :71-74, `relay._names_project`, the new verb's check | coordinator-ensure:71-74; src/superclaude/cli/asks/relay.py:231-241; coord_watch/target.py:66 | they use different rules (`contains` case-sensitive vs prefix with boundary); the live title is `COORD-Ironclaude-2` | applicable | see contract-ledger.md |
| sibling-pipeline | the script's per-project loop (5 projects on this host) / ask-net automation / coord_watch | coordinator-ensure:159-163; asks/net.py:44; tier1-observation O6 | a rule fixed for IronClaude must hold for Coder, IronOrca, Ironeye and Ironbrain, and the early return at :113 skips a project whose Coordinator branch Orca renamed | applicable | one script, several projects, several launchers |
| gate-status-enum | the verb's answers (`keep`, `wait`, `extras`, `create`, `ambiguous`, `unknown`) / script `case` / launch | refactor-plan.md CH-02, CH-05 | an unlisted answer must not fall through to a launch | applicable | fail-closed handling of the enum is required |
| generated-artifact-parser | Orca JSON replies parsed with `jq` and by the verb | coordinator-ensure:53-59, :147-150 | a changed or partial reply read as "no session" would launch | applicable | covered by the same row as CLI/subprocess; fixture in tasklist |
| review-selector | none | the proposed change has no review, audit or reflect gate that chooses its input by an indirect selector | n/a | not_applicable | the owner's restart check reads the real system directly; the later `/sc:reflect --mode post` is run by a person on the whole diff |
| prior-escape-unmask | none of E1 to E5 | n/a | n/a | not_applicable | no earlier escape of that family is part of this issue; the family searched is in HC3 |

## Candidate known_escapes_caught
None earned. No passing wave or card exists that would catch E1 to E5; `known_escapes_caught` stays `[]` (anti-inflation rule).
