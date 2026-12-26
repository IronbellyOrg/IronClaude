## Advocate: Variant 1 (reviewer-1-card, sonnet)

### Position Summary

Variant 1 checked the plan against the code. It found defects that a match between the plan and the source cannot show: a check command that can give a false failure, a false claim about an existing test, and an incomplete list of stale documentation lines.

I withdraw the blocking grade on my own main finding (the grep check). Under the grading rule I now see no blocking finding in either card. My position is a pass with notes, with these Medium items to fix in the plan:

1. Add a test for a linked hook script whose saved copy fails (Variant 2 has the better version of this).
2. Add the source's ordering rule against deliverables 3, 10 and 11 (Variant 2 only).
3. Add `-I` or `--exclude-dir=__pycache__` to the grep check (Variant 1 only).
4. Correct the claim about `test_case_6_permission_denied` (Variant 1 only).
5. State the full ban on running `update` and `doctor` by hand on this machine (inside Variant 2's third finding).

Not checked: I ran no commands, tests or installer. All runtime statements below come from reading code and files.

### Steelman: Variant 2

The strongest case for Variant 2 is this.

- A plan is a handoff. Every restriction and every failure rule in the source must survive into it, because the person who executes may read only the plan.
- The source says: "A mistake here touches the user's settings, so the failure paths are tested" (source line 8). Neither card cited this line. It helps Variant 2.
- Source line 94 says a linked hook script that cannot be saved first is not written. No planned test makes that save fail. A later change could swallow the error, overwrite the user's own file, and every acceptance check would still pass. That path destroys user content.
- The fix adds a check to the acceptance list. Read literally, that "changes an acceptance check", which is the Decision ground for blocking.
- The source says of deliverables 3, 10 and 11: "It may not run in parallel with these, because they share files, and this work goes first" (source lines 198-202). The plan names issues 1773 and 1775 only (plan line 24). It refers to deliverable 1 (plan lines 27 and 30) and drops these three.
- A coverage table with 66 rows can look complete while it omits clauses. Checking outside the table is the right habit.

### Key Strengths Claimed

**1. The grep check has a real flaw (U-001).**
- Plan lines 88 and 169 require `grep -rn "_backup_path" src/ tests/` to print nothing.
- I checked again: `src/superclaude/cli/__pycache__/install_hooks.cpython-311.pyc` and `install_user_setup.cpython-311.pyc` each contain that text today.
- Real GNU grep reports a match in a binary file (inferred from grep's documented behaviour, not run).
- Variant 2 says it matched all three checks to tasks. Matching a check to a task does not test whether the check can pass.

**2. The claim about an existing test is false (U-002).**
- Plan line 84 says the read-only folder in `test_case_6_permission_denied` "now fails at the backup".
- The fixture creates only `home/.claude` (`tests/cli/test_install_hooks.py:143-148`). The test makes that folder read-only (`:469`).
- The hooks folder does not exist, so `hooks_dir.mkdir` fails first and returns "Could not create hooks dir" (`src/superclaude/cli/install_hooks.py:195-198`).
- The test passes, because the message contains "could not". It never reaches the changed code.

**3. The documentation list is incomplete (U-003).**
- I confirmed both places: `docs/getting-started/installation.md:746` and `docs/developer-guide/technical-architecture.md:114` say hook scripts get no copy.

### Weaknesses in Variant 2

**Variant 2's first finding, the ordering rule (blocking, Missing).** The omission is real. The blocking grade is not.
- The rule binds whoever schedules deliverables 3, 10 and 11. It changes nothing that the executor of this plan builds, tests or delivers.
- Running this plan now already satisfies "this work goes first" (inferred: I did not check whether deliverables 3, 10 or 11 have started).
- The plan names the source file beside it (plan line 14 and the `source:` header), so the rule is not lost.
- Grade: Medium. Add one sentence to the Constraints section.

**Variant 2's second finding, the failed save of a linked hook (blocking, Decision).** The gap is real. The blocking grade is not.
- The required behaviour is in the plan: "When it raises `OSError`, the existing `except` puts the script in the failed list and nothing is written" (plan line 158). Following the text gives safe code.
- The code shape supports this. The copy sits inside one `try` (`install_hooks.py:292-297`), and `backup_if_differs` raises before it returns (`install_keep.py:42-52`). A save placed first inside that `try` skips the overwrite by construction.
- The source's test table (source lines 154-171) has sixteen tests and none for this case. The plan follows that table exactly.
- Variant 2 labels this Drift (a departure from the source). The plan does not depart from the source here. It shares the source's gap.
- "Any added test changes an acceptance check" would make every missing test blocking. The rule needs a check "that the deliverable rests on".
- Grade: Medium.

**Variant 2's third finding, the coverage table (Medium).** This is a fault in the review's own input, `artifacts/reflect-1/artifacts/inferred-requirements.md`. It is not a fault in the plan. Variant 2 says so itself: the absence "is not itself evidence of missing implementation work". One item inside it is a real plan point, see Concessions.

### Concessions

**My blocking grade on the grep check is wrong for the usual executor.**
- In Claude Code's Bash tool, `grep` is replaced by a shell function that runs `ugrep` with `-I` (skip binary files) and `--ignore-files` (obey `.gitignore`). See `/home/coder/.claude/shell-snapshots/snapshot-bash-1792884625768-71gnht.sh:101-116`. `.gitignore:2-3` excludes `__pycache__/` and `*.pyc`.
- So an agent that runs this check there gets no output on a correct change.
- The false failure needs real GNU grep: a plain terminal or a script file. My card did not say this.
- Python also rewrites a stale `.pyc` on the next plain import, and the by-hand check imports both modules (inferred, not run).
- Grade: Medium, not blocking. The fix is still worth one word, `-I`. The source states the same command (source line 148), so the plan copied the flaw faithfully.

**My other concessions:**
- I graded the failed-save test MINOR. Under the grading rule it is Medium. Variant 2 gives a better test: target bytes unchanged, mode unchanged, link kept, script reported as failed, another script installed. Use that one.
- I missed the ordering rule.
- I missed a narrowing that Variant 2 lists inside its third finding. Source line 175 says `install`, `update` and `doctor` are never run by hand on this machine. Plan line 21 bans `superclaude install` on this machine, but bans `update` and `doctor --fix` only against the real home. No plan task runs either command, so this is Medium, not blocking. It deserves its own line.
- My documentation list is also incomplete. `README.md:68` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1667` state the same "no copy" rule.
- My card has no verdict line and no deviation class per finding. Variant 2 is clearer on both.

### Position per difference point

| Point | My position | One-line evidence |
|---|---|---|
| S-001 (verdict line) | Variant 2 is better on form. Its FAIL result is wrong. The form changes no grade. | My card has no verdict line. Both of Variant 2's blocking items are Medium under the rule. |
| S-002 (extra off-format text) | Note. Both cards have it. | My card's opening note and table, and Variant 2's table, change no finding. |
| C-001 (failed save of a linked hook) | Real gap. Medium. Use Variant 2's test. | Plan line 158 states the behaviour. No planned test makes the save fail. |
| C-002 (review method) | The methods complement each other. Code checking found defects that table matching cannot. Source matching found the ordering rule I missed. | Plan line 84 is disproved only by reading `install_hooks.py:195-198`. |
| C-003 (order of work) | Real omission. Medium. | Source lines 198-202 against plan line 24. |
| X-001 (is the missing test blocking) | Not blocking. Medium. | The source's test list (lines 154-171) has no such test, and the plan's text already gives safe code. |
| X-002 (are the checks sound) | Variant 1 is right that the grep check is fragile. It passes in Claude Code's shell and can fail under real GNU grep. Medium. | Both plain `.pyc` files contain `_backup_path`. The shell snapshot shows `grep` runs with `-I`. |
| A-001 (each source rule needs its own test) | Reject as a ground for blocking. Accept as a ground for Medium on a path that can overwrite a user file. | Source line 92 (a live link without `--force` is skipped) also has no test, and neither card asked for one. |
| U-001 (grep check) | Real. Medium (lowered from blocking). | See X-002. |
| U-002 (`test_case_6` claim) | Real. Medium: the statement is false, but nothing rests on it and the test still passes. | `test_install_hooks.py:143-148` and `:469`, then `install_hooks.py:195-198`. |
| U-003 (documentation list) | Real. Note: the pull request statement would be incomplete, and the stale lines err on the safe side. | `installation.md:746`, `technical-architecture.md:114`, also `README.md:68`. |
| U-004 (judgment on the earlier card) | Holds as a judgment. It is not a finding. A retention-script case for the dangling-link test would be optional. | Task 3 (plan line 96) deletes only "the file this call created". The occupied-name test (plan line 53) covers the hook and defaults steps only. I did not read the earlier card. |
| U-005 (ordering rule dropped) | Real. Medium, not blocking. | No plan task changes if the sentence is added. It binds the scheduling of other work. |
| U-006 (coverage table gaps) | Not a plan defect. At most a Note on the review's own table. One item inside it (the `update` and `doctor` ban) is a Medium plan point. | Variant 2's third finding cites `inferred-requirements.md`, which is not part of the deliverable. |
