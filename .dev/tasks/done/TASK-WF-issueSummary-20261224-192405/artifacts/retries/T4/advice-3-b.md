model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Not missed: the review marks it met (PKG/artifacts/retries/T4/review-2.md:2). The one blocker is against the task's comparison instruction, not this criterion (PKG/artifacts/retries/T4/review-2.md:8). | Reapply the two read instructions exactly as in PKG/artifacts/retries/T4/attempt-2.diff:29 and PKG/artifacts/retries/T4/attempt-2.diff:38, after the comparison file is finished. |
| T4.AC2 | Not missed: met (PKG/artifacts/retries/T4/review-2.md:3). | Repeat the deletion at PKG/artifacts/retries/T4/attempt-2.diff:46-75. |
| T4.AC3 | Not missed: met (PKG/artifacts/retries/T4/review-2.md:4). | Reapply the three guide rows at PKG/artifacts/retries/T4/attempt-2.diff:10, PKG/artifacts/retries/T4/attempt-2.diff:15 and PKG/artifacts/retries/T4/attempt-2.diff:16. |
| T4.AC4 | Not missed: met, 315 tests passed (PKG/artifacts/retries/T4/extras-2.log:1). | Rerun the same tests after the edits. |
| T4.AC5 | Not missed: met (PKG/artifacts/retries/T4/review-2.md:6). | Leave the command file alone. |

differs-by: The comparison file is built from a line-by-line record that gives every line of both reference files a verdict, and it lists every statement that would lead a reader to act differently from `SKILL.md`, including stricter rules. Earlier attempts listed only differences found by searching.

steps:

1. Write `PKG/artifacts/t4-ref-compare.md` first, before editing `SKILL.md`.
   - Replace the old five-item list. Do not append to it.
   - State the listing rule at the top: "A statement is listed if following it literally gives a different action, output or message from following `SKILL.md`. Stricter rules count."
   - Every `SKILL.md` line number below is at or before line 2230. The task's edits stay on their own lines and the deletion starts later, so these numbers hold before and after.
   - Open both sides of each item before writing it.

2. Put this full list in the file under "Statements in a reference that contradict SKILL.md".

   **`refs/debate-protocol.md` (D) against `SKILL.md` (S)**
   1. D:67 limits opposing claims to "within the same variant". S:772 covers both cross-variant and intra-variant claims.
   2. D:75 categorizes cross-variant contradictions separately. S:767-772 and S:789-791 use one category and one X-NNN table for both.
   3. D:92 organizes `diff-analysis.md` into four categories. S:121, S:898 and S:920-928 add a fifth, shared assumptions.
   4. D:150 says `quick` is one round. S:1415-1425 still runs a forced round at `quick` when a taxonomy level has no coverage.
   5. D:150 says `quick` has "No convergence check". S:1482-1485 still applies the diff-point and taxonomy gates. (This is F2.1.)
   6. D:151 gives `standard` two rounds and one check after Round 2, and D:152 gives `deep` "Up to 3".
      - S:1112-1117 adds Round 2.5 at both depths.
      - S:1104 can add a forced round.
      - S:1461 applies another gate after Round 2.5.
   7. D:152 checks after each round and stops if the threshold is met.
      - S:188 and S:1085 run Round 2 at `deep` without a threshold condition.
      - S:1364-1367 makes only Round 3 depend on the threshold.
      - S:1439-1447 stops early on unanimity, or on a majority held for 2 consecutive rounds, and both need full taxonomy coverage.
      - The old item 3 mentioned only the majority rule, so replace it.
   8. D:163 needs only "Agreement >= threshold" for CONVERGED. S:1418 and S:1497 also need all taxonomy levels covered and no unaddressed HIGH invariant.
   9. D:162-164 has two statuses. S:1496-1500 has four, adding BLOCKED_BY_TAXONOMY and BLOCKED_BY_INVARIANTS. (S:1583 prints only two in the transcript.)
   10. D:181 says "domain agents participate as advocates". S:127, S:487 and S:957 use advocates created dynamically from `--agents`.
   11. D:211-217 takes strengths from the debate and does not list `base-selection.md` as input. S:1846 and S:1850 take them from `base-selection.md`.
   12. D:224-236 requires an anchors entry and a threshold list for each change, and sends a plan with gaps back to Step 4. S:284-289 and S:1851-1857 have no such fields, and S:1874 continues immediately. (Stricter.)
   13. D:240-248 keeps the more concrete version unless a higher-confidence finding contradicts it. S:298-300 and S:1866-1871 keep the base approach wherever debate found it superior, with no concreteness test. (Stricter.)
   14. D:259-265 lists every omitted anchor with five fields. S:1868-1871 lists rejected changes per diff point with three fields. (Stricter.)
   15. D:293-300 calls section-level provenance INSUFFICIENT for requirement-bearing content. S:321 and S:1989 ask for a tag per section or significant block. (Stricter. This is F1.1 part b.)
   16. D:305-309 tells the executor to halt a change that drops an anchor, then re-plan it or return it to Step 4. S:1953 applies each planned change in order, and S:482 says the executor does not make strategic decisions or override the plan.
   17. D:312-319 requires a five-field log entry per changed anchor and calls a missing one a "merge-execution failure".
       - S:2051-2055 has no such entry.
       - S:2028-2030 returns `partial` for a failed check, while S:1965-1967 returns `failed` for an executor failure.
   18. D:324-334 adds two post-merge gates, threshold preservation and the dropped-anchor audit. S:322 and S:2001-2025 have three checks and neither of these. (Stricter.)
   19. D:342-343 shows a variant tag with no change number, and one worded "merged per refactor-plan Change #3". S:1986 and S:1993 require a change reference, worded "merged per Change #{N}".
   20. D:347-359 requires tags with source ID, target ID, change number, disposition and, for modified anchors, decision basis. S:1983-1993 defines three section tags without target, disposition or decision basis, and marks modified base text as "Base (original, modified)" with a reason.
   21. D:377 logs "substantially identical" and selects either variant. S:409, S:949 and S:2144 log "variants substantially identical", and S:2146 picks the first in input order.

   **`refs/agent-specs.md` (A) against `SKILL.md` (S)**

   22. A:40 gives `frontend` the focus "User experience, accessibility, performance". S:1020 has only user experience and accessibility.
   23. A:44 defines a `scribe` debate focus. S:1016-1023 has no `scribe` entry.
   24. A:46 says an agent with no persona uses the model's default behavior. S:2191 tells a generating agent to act as "a general-purpose analyst".
   25. A:50 says the instruction shapes behavior "within the debate". S:2189-2193 also puts it in the variant generation prompt.
   26. A:58 and A:134 put the instruction in the agent's system prompt. S:972-977 and S:1028 put it in the Task prompt.
   27. A:68 says the persona "must match". S:586 says it "should match", with a warning if unknown. (A:72 also only warns.)
   28. A:72 puts quotes around the persona name in the warning. S:591 does not.
   29. A:124-125 accepts "absence of evidence" and labelled speculative claims. S:982 requires cited evidence for every claim, and S:1066 requires citations for weaknesses.
   30. A:141-146 has five advocate rules. S:985-998 adds a mandatory sixth: answer every shared assumption with ACCEPT, REJECT or QUALIFY. Move this up from the old "Left out" section, because the new line sends readers to this prompt.
   31. A:153-155 and A:227 give an advocate the transcripts of previous rounds. S:1087 also shows each advocate the earlier rebuttals of the same round. (The input list at S:1091-1093 omits this too.)
   32. A:165 heads a statement "Advocate: [Variant Name]". S:1561 uses "Variant N Advocate" in the transcript.
   33. A:197 says the generating agent becomes the advocate. S:1040 and S:1057 start a Task agent per advocate that inherits the agent spec.
   34. A:213-214 words both count errors with "variants" and no count.
       - S:568-569 says "files, got <N>" and S:593-594 says "agents, got <N>".
       - S:1045-1046 matches the reference exactly, so `SKILL.md` also disagrees with itself. The old item 5 missed this.

3. In the same file, add a section "Coverage of both reference files": one table per file with columns `lines | statement | SKILL.md lines | verdict`.
   - Walk each file from top to bottom. The ranges must cover `debate-protocol.md` 1-385 and `agent-specs.md` 1-238 with no gap.
   - The verdict is "same", "finer detail only", "heading or blank", or "listed as item N".
   - Any row that cannot honestly be called one of the first three becomes a new numbered item.
   - I found these ranges to be the same or finer detail only. Confirm each one:
     - `debate-protocol.md`: 1-66, 68-74, 77-88, 94-149, 154-161, 167-179, 185-207, 219-223, 250-258, 267-292, 335, 361-376, 378-385.
     - `agent-specs.md`: 1-39, 41-43, 48, 52-56, 60-67, 69-71, 73-123, 128-140, 148-151, 157-163, 167-196, 198-212, 215-226, 229-238.

4. Replace the old "Checked" and "Left out" sections with one section, "In SKILL.md but absent from the references". Include:
   - the provenance header (S:1977-1981)
   - the new-evidence output of Round 2 (S:1097)
   - the analytical agent's review of the plan (S:277)
   - the flag for user review on non-convergence (S:414)

5. Add one follow-up note to the file. Items 12 to 18 and 20 are the planning and merge rules the new line sends readers to, yet the same line says `SKILL.md` wins, so a reader could drop them. Someone needs to decide which rules hold. Do not change either reference file or the required wording in this task.

6. Make the `SKILL.md` and developer guide edits named in the table. Leave the guide's `debate-orchestrator.md` row alone, because Task 5 owns it.

7. Check the result.
   - Reopen every `SKILL.md` line cited in the comparison file and confirm the text matches.
   - Confirm that the coverage tables have no gap.
   - Search `SKILL.md` for the four forbidden strings.
   - Run `uv run pytest tests/adversarial/ tests/unit/test_cli_install.py tests/docs/test_post_release_docs.py` and save the output to `PKG/artifacts/t4-test.log`.
   - I compared by reading only and ran no tests. I did not compare `scoring-protocol.md` or `artifact-templates.md` with `SKILL.md`, because the finding covers only the two unread references.
   - Items 10, 11, 25, 27, 28, 31, 32 and 33 are the weakest. They are listed because leaving out a borderline difference is what failed twice.
