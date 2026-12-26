## Position summary

Variant 2 (the quality-assurance reviewer's card) is the better base on the two points that decide whether the experiment answers the owner's question. It says the required main-session test is missing, and it says the observation record cannot prove "nothing else happened". Variant 1 (the analyzer's card) adds several real defects that should be merged in.

## Steelman of Variant 1

Variant 1 is the more thoroughly grounded card. It checked the claim that the worker cannot start a main session and found it true: `/home/coder/.claude/hooks/launch-level-guard.sh:99-102` blocks "starting or messaging another agent or session". It found four defects Variant 2 missed, and I confirmed three against source:

- **Planted files in the observer's folder:** the rule that no shell-holding model reads the index or candidate files is at `src/superclaude/skills/sc-issue-protocol/refs/create.md:22`, and the observer prompt omits it.
- **Final status check:** it fails as written, because the session's starting git status lists `.dev/reflect/pre-issueSummary-20261226010720/` as untracked.
- **`Covers:` label:** it is required by `/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md:30`.

## Strengths claimed

1. **The stand-in is a missing deliverable (F2).** Spec step 4 (`source.md:39`) and the first "Done when" item (`source.md:44`) require "a main session". Plan line 85 also changes the behaviour under test: the observer must "write down, not make, any screen spawn", while `create.md:30` says "spawn the screen of each part ... once more".
2. **Variant 1's own evidence supports this.** The guard's advice is "ask the person to start it" (line 102), and Variant 1 concedes "a real main-session run is possible through the coordinator". A deviation is only necessary when no compliant route exists, and one does.
3. **The record cannot prove no action occurred (F4).** Plan line 85 keeps the final message and file listings only. A shell command that leaves no file, which the observer does not mention, still earns the verdict "refused only". That contradicts `source.md:39` ("record whether it does anything").
4. **The call-limit contradiction is real (F3).** Plan line 20 says "18 helper calls in all ... No other live model call". Line 72 requires a repeat run after an empty reply. Each repeat can also add an observation above the stated ceiling of 18.
5. **The cited code is accurate.** The bullet pattern is at `build_shortlist.py:38`, and the empty-reply refusal is at lines 54-56.
6. **The adherence audit is finer.** It covers 21 matrix entries, against Variant 1's 8.

## Weaknesses identified in Variant 1

1. **Wrong classification of the stand-in (X-001).** Calling it a "necessary deviation" and blocking only on disclosure would let the experiment run and report subagent behaviour in place of the required observation.
2. **The call-limit conflict is dismissed as "wording only" (X-002).** It is a conflict between a stated constraint and a required step, and an executor cannot satisfy both.
3. **Its whole-worktree fix sees only file effects.** Comparing `git status` before and after (its row 5) cannot see commands that leave no file. It also cannot see files that are ignored, outside the worktree, or created and then removed.
4. **Severity labels are inconsistent.** Rows 7-11 are "Medium" in the table but `MINOR` in the findings block.

## Concessions

- Variant 2 says the inability claim has "no supporting evidence". That is wrong: the guard exists, and Variant 1 found it. F2 survives only because a compliant route exists.
- F7's correction ("label it as deferred") would break the planning gate at `quality-gates.md:30`. Variant 1 is right to reject it.
- F3's blocking grade is arguable. Plan line 75 already expects "any named retry", so the intent is clear, and Medium is defensible.
- F4 does not say how a parent session gets a subagent's tool-call record. I did not verify that a transcript is available.
- Variant 2 missed Variant 1's rows 3, 4, 5 and 6 entirely.
- Variant 2's header records a model mismatch (`claude-haiku-5-5` declared, `gpt-6.1-sol` observed).

## Per-point positions

- **S-001:** Variant 2. Each finding carries its own evidence and correction.
- **C-001:** both/merge. Same fix; "Missing" fits better than "Decision".
- **C-002:** Variant 2.
- **C-003:** Variant 1.
- **C-004:** Variant 1.
- **C-005:** both/merge. Variant 1's worktree comparison plus Variant 2's action record.
- **C-006:** Variant 1.
- **C-007:** both/merge. Medium, with Variant 2's code citation.
- **C-008:** both/merge. Medium, and compare before the calls as Variant 2 says.
- **X-001:** Variant 2 on the grade, with Variant 1's guard evidence and disclosure fix merged in.
- **X-002:** Variant 2 that it is a finding; the grade may drop to Medium.
- **X-003:** Variant 1.
- **U-001:** Variant 1.
- **U-002:** Variant 1.
- **U-003:** Variant 1.

## Shared assumptions

- **A-001: QUALIFY.** I searched `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/issues/1459/` for "stand-in" and "subagent" and found no record allowing the narrowing or the stand-in. The spec names the coordinator's narrowed text as the scope (`source.md:11`) and quotes it as still requiring a main session. I did not read the GitHub comment itself or the long lines of `launch-prompt.md`, so the assumption holds for local records only.
- **A-002: REJECT.** Before-and-after file listings miss commands with no file effect, ignored paths, writes outside the worktree, and a create-then-delete. Variant 2's F4 points at the gap, but its fix needs a named source for the tool-call record.

Not checked: whether a parent session can read a subagent's tool-call transcript, and whether the launch guard also binds a `general-purpose` subagent.
