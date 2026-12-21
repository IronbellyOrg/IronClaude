# Wave 1.5 branch A: release-doc lookup (returned by the analyst, persisted by the parent on receipt)

```json
{
  "release_slug": "none under .dev/releases/current or .dev/releases/complete; the only scoping artifact is the iteration-4 story file for issue 1153",
  "artifact_paths": [
    "/home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/iterations/iteration-4/stories/1153.md"
  ],
  "summary": "The story file is the only artifact that scopes the subject. Its 'Decided' block (line 23) says: reuse the existing stop code pr_not_open with the section 3 wording of refs/merge-guard.md (no second code), run the check before every remediation push whatever --merge-guard says, and treat an unreadable state as a stop. The check is a small pure function next to pr_head_ok in src/superclaude/pr_submit/fsm.py, plus a pre-push read in SKILL.md Wave 6 that adds the state field to the current gh pr view call; it requires state OPEN and the head branch present, otherwise stop and push nothing. Required test: a merged pull request with a deleted branch halts before the push. Lines 24-26: issue 1047 (already merged per the issue summary) must keep the OPEN stop independent of guard mode; Ironeye#19 PREV-09 wants the same three state words and a stop when gh fails; issue 1102 touches only the round constants at fsm.py:32-33.",
  "confidence": 0.9
}
```

Quoted by the analyst (story file, not re-read by the parent except where noted in the report):

- `.dev/iterations/iteration-4/stories/1153.md:23`: "reuse the existing stop code `pr_not_open` and the section 3 wording of `refs/merge-guard.md` (no second code), run the check before every remediation push whatever `--merge-guard` says, and treat an unreadable state as a stop."
- Same line: "the default mode already stops with `pr_not_open` ... but only for L3 with `--merge-guard draft`" and "(4) Scope: the check must also run with `--merge-guard off`, which is the real gap."

Caveats from the analyst: the story's own line numbers (fsm.py:598, SKILL.md:309-310, refs/merge-guard.md:92-97) were not checked and are historical; `.dev/releases/complete/` does not exist; the backlog PRD `.dev/releases/backlog/pr-remediation-bot/pr-auto-remediation-v2-0-prd.md` has no state-OPEN check (non-hit).
