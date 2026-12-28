---
contract_version: "1.9.0"
status: success
verdict: FAIL
finding_counts: {blocking: 2, label_high: 2, medium: 0, note: 0}
---

# Coordinator review of the part 5 plan (decision 20261228T001823Z-1774-p5-plan)

## In plain words

Background: the coordinator passed the plan except for one security point.
What each answer does: No answer needed.
Risks: a base branch name such as a;$(id)|x, pasted unquoted into a shell command, runs commands.

## Findings

| Id | Grade | Fault | Fix |
|---|---|---|---|
| S1 | Blocking (Safety) | Step 10(c) of refs/conflict-mechanical.md (lines 181-182) and the "Choose the validation mode" paragraph of SKILL.md (near line 375) paste the pull request base branch name into shell commands unquoted. git accepts names such as a;$(id)\|x. The plan's new fetch line pastes it twice more and an acceptance check fixes that text. | Every documented command the plan touches reads the name into a variable in the same shell (BASE="$(gh pr view <N> --repo "$REPO" --json baseRefName -q .baseRefName)") and uses it only quoted, for example "+refs/heads/$BASE:refs/remotes/origin/$BASE" and "origin/$BASE". Pasting the name inside quotes is not enough. A failed or empty read stops the step (sync_base_moved in step 10(c), declaration_unreadable in validation). The same applies to the other base-name commands of that paragraph (rev-parse, cat-file, ls-tree, show). Add a test that pins the quoted form and fails before the change; the pins of tests/pr_submit/test_static_grep.py near line 1118 follow. |
| S2 | Blocking (Safety) | The plan does not say where the reply script compares comment text; comment bodies are text written by other people. | The script compares comment bodies only inside jq (the body file read with --rawfile); no comment body reaches a shell variable, argument or evaluation. |

## Findings block

```findings-v1
{"id":"S1","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"git fetch origin +refs/heads/<base>:refs/remotes/origin/<base>","refs":["src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:181","src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:375"],"claim":"The base branch name is pasted unquoted into shell commands."}
{"id":"S2","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"equals the body file's text, with trailing whitespace removed from both","refs":["src/superclaude/skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh:72"],"claim":"The plan does not keep comment text inside jq."}
```
