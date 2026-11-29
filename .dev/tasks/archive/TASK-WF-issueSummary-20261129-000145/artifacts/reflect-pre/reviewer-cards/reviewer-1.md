# Reflect Reviewer — Deviation Findings

**Reviewer persona:** UC1 analyzer
**Model class requested:** sonnet
**Grounding root:** /home/coder/workspaces/worktrees/IronClaude/issue-915
**Diff scope:** plan, source and governing story
**Timestamp:** 2026-11-29
**Verdict:** FAIL
**Total deviations:** 6

## Deviations

| ID | Category | Location | What diverged and consequence | Evidence | Label and grade |
|---|---|---|---|---|---|
| F1 | Drift | plan:29,60 | Scratch project definitions must be discoverable under .claude/agents, but verify-sync rejects definitions absent from src; sync-dev copies without pruning. Plan preserves scratch files without explicit artifact copy and removal from active folder before sync. Task3 check fails if scratch remains. | Makefile:218-226,109-130,351-352; plan29,55,60; project CLAUDE never-stage rule | HIGH; Blocking (Decision) |
| F2 | Drift | plan:19,29-34 | No explicit PR-ready route paragraph handed off. Story10 independently carries Decided, so not missing publication task. #916/#917 consume route from PR. | source16,20; story23,59 | MEDIUM; minor Medium |
| F3 | Drift | plan:17-23,55 | No repeated shared-file gate before later Task3 edit. Original [] is valid start-only evidence; story imposes start-only gate. | source21; story15 | MEDIUM; minor Medium |
| F4 | Drift | plan:42 | Maintained-ID data union/order unspecified. picker.show lacks Terra; one_million_context has it; Ember in review data only. Choosing picker.show alone rejects pilot Terra. | ccsession-models.json129-161; review-tiers5-13; models361-378 | MEDIUM; minor Medium |
| F5 | Drift | plan:42 | Reserved shipped eval-slots path is new assumption; framework spec has campaign slots/<env>.yaml, not src. Harmless reserve but must not require path existence; record assumption in PR. | story41; .dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md194,342,363; policy246-249 | MEDIUM; minor Medium |
| F6 | Drift | plan:29 | Existing issue workers have Write/Bash jobs; harmless probe prompt unspecified. tests/skills/test_implement_launch_alias.py27-35 says ALIASES lacks fable, comment will become stale. | issue-worker-t2.md21-30; test_implement_launch_alias.py27-35 | LOW; minor Note |

## Adherence summary

Seven assigned INF rows audited; four adherent, three mapped to nonblocking concerns. F1 is broken check independent of INF row. Reviewer header said three Medium but table has four; retain table classifications rather than incorrect header count. No raw-ID/headless safety defect. Golden hash consumer/fixture match Task3 instruction.

## Notes

B001 and B002 retained as Medium, not blockers, due governing story start/shipping steps. Dynamic discovery and actual Agent schema not live-verified by reviewer. One Grep accidentally matched sibling worktrees; none used as evidence. No source mutation.
