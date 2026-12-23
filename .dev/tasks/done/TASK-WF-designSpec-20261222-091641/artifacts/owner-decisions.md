# Owner decisions for issue 1583

Decisions 1 and 2 are recorded by Task 6 and Task 8, each as the first step of that task. This file is written by Task 1 with decision 3 only.

## Decision 3: the issue 1572 entry gate

- Question: does the skill creator of issue 1572 (assigned to clayphi) load, copy or name `src/superclaude/templates/documents/skill_template.md`?
- Answer: yes, delete it now, without waiting on issue 1572.
- Owner's words, quoted: "3) yes delete it"
- Channel: chat, relayed by the Orca coordinator of this run in a message to this session.
- Date: 2026-12-22.
- Scope: the relay says to delete `skill_template.md` without waiting on 1572 and to continue the plan from Task 1. It names no skill creator source and does not say that the skill creator is independent of the starter. So this is an owner ruling to proceed, not a finding about dependence.
- What was checked directly (read only, issue 1572 work was not touched): issue 1572 is open, assigned to clayphi, label enhancement; its body proposes a new skill under `src/superclaude/skills/`; no pull request is linked, origin has no branch for it, and this checkout holds no skill creator source. Source of the skill creator was therefore not read. The brainstorm found no source caller of the starter (`./source.md` section 1).
- Open risk, kept honest: if clayphi's unpushed work loads, copies or names the starter, it breaks after this change merges. The remedy is on that issue, not in this plan.

## Decision 1: edit the two live tables (recorded by Task 6)

- Question: may the two live tables `.dev/review-severity-rule/cap-edits.yaml` and `.dev/review-severity-rule/sweep-edits.yaml` be edited?
- Answer: yes, update both.
- Owner's words, quoted: "3 ii) update those two internal lists"
- Channel: chat, relayed by the Orca coordinator of this run in a message to this session.
- Date: 2026-12-22.
- Scope: delete the same two row blocks (`C-022` and `S-097`) from the two live tables as from the two fixtures, keeping every other byte, so the byte-equality test keeps its meaning.

## Decision 2: a changelog removal note (recorded by Task 8)

- Question: may a `CHANGELOG.md` `[Unreleased]` removal note be added?
- Answer: no.
- Owner's words, quoted: "3 iii) no it's not important enough"
- Channel: chat, relayed by the Orca coordinator of this run in a message to this session.
- Date: 2026-12-22.
- Scope: write no note anywhere (`docs/releases/v6.1.0.md` included), add no `CHANGELOG.md` key to the scan, and record the installed copy left without a changelog note as a residual risk in `./artifacts/retirement-evidence.md`.

## Note for the coordinator (not a decision)

"Issue 552 is closed and its stage 4 was on hold. Two stage 4 plans and one stage 4 request in `.dev/tasks/to-do/` still check text inside `skill_template.md`, and their check for the review cap already fails today. Issue 1583 leaves them as they are. If you want stage 4 revived, say so and it gets its own issue; otherwise no answer is needed."

Marked as a note for the coordinator to deliver; no answer is needed.
