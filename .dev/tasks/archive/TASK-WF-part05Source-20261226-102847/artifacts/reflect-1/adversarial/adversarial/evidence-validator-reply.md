CITATIONS: checked=45 kept=43 corrected=2 dropped=0
INFERRED_ROWS: checked=85 kept=85 corrected=0 dropped=0

CORRECT
- **M4**, `src/superclaude/cli/install_mcp.py`, old 1188-1193, new 1224-1229. The claim "today's dry run already names the variable" rests on 1224-1229. Lines 1188-1193 are the older-entry path, which does not name it. Use 1188-1229 to keep both points.
- **N4**, plan file, old 89, new 89-94. Line 89 rewrites the comment at installer lines 1145-1149, not the branch's own comment at 1153-1155. Line 94 is what covers that one.

DROP: none.

REPAIR TEXT MISMATCHES

Every "Plan line N" points at the right line, and every quoted old text is on that line. M2 and M3 both edit plan line 31, and both can be applied.

1. **Possible clash between M1 and M4.** M1's new test says "No key: as the first case, but the old entry has no `NAME`". That can be read as keeping the first case's check for "exported wherever Claude Code starts". The case would then fail on today's code, but M4's new plan line 164 lists it as one that passes. Suggested wording: "No key: same setup as the first case, but the old entry has no `NAME`; the result is `True` and the output does not hold 'stored key was replaced'."

WRONG, TOO BROAD OR UNSUPPORTED STATEMENTS

All paths below are relative to the work folder. "draft" is the draft report, "plan" is the plan file, and `reflect-1/` is the review's record folder.

1. **M3 (draft:55):** "This session's launch guard refuses that command." This is wrong. The guard refuses commands that name `tests/cli/test_install_hooks.py`. The plan says the folder form is not used to get around that refusal, not that the guard refuses it (plan:28).

2. **N3 (draft:229):** "INV-013 agrees that the wording of plan line 177 covers it." This is wrong. Plan:177 names only the import of `os`. INV-013 (the fault-finder's item on the unused import) was judging the proposed wording, "os and pytest", and added "only if that note is actually applied" (`reflect-1/adversarial/adversarial/invariant-probe.md:21`). N3 is listed as not repaired, so if the proof fails, `import pytest` stays unused. The merged verdict file gives the same wrong reason.

3. **N4 (draft:72, 119, 265):** "can no longer be reached", "dead code", "changes no behaviour", "the executor may remove the branch". All wrong.
   - The second lookup returns nothing when `claude mcp get` times out or fails (`src/superclaude/cli/install_mcp.py:581-593`), even if the first one succeeded. The branch then runs.
   - Removing only the branch would pass an empty result into the parser, which crashes at `install_mcp.py:607` (or `:626` for a web-address server).
   - The first-pass card itself says the branch runs "when two calls in a row disagree" (`reflect-1/reflection-card.yaml:39`).

4. **N4 (draft:72, 265):** "the plan has its comment rewritten". Plan:89 rewrites the comment above the check, not the comment inside the branch. See the N4 correction above.

5. **Coverage (draft:33):** "found each one in a task or in the plan's Constraints section, except the folder-wide acceptance run". This is wrong.
   - The folder-wide run is row INF-047, which the matcher did map (draft:179). It is not one of the 19 unmapped rows.
   - INF-080 is the rule about ordering with deliverable 4 (source.md:181), and plan:32 carries it.
   - The first-pass card mistook INF-080 for the folder-wide run (`reflect-1/reflection-card.yaml:22` and `:32`).

6. **M3 findings line (draft:256):** `"refs": ["INF-080"]` is wrong for the same reason. It should be `INF-047`.

7. **B3 (draft:45, 253):** "the proof would not see it" and "would still end `proof: succeeded`". Too broad. That happens only if Claude Code fills in the variable at add time and also fills in references when it starts a server. If it did only the first, `proof-a` would not receive the value and the proof would fail. The advocate's text has both conditions (`reflect-1/adversarial/adversarial/round3-variant-1.md:14`). "it can say succeeded" at draft:24 is fine.

8. **M1 (draft:50):** "The plan prints it for any replaced entry." Too broad. Plan:152 makes an exception when the user's old entry already held the reference. The findings line says this correctly.

9. **M8 (draft:64):** "outside the source, which covers keys the installer itself puts into commands". Too narrow as a fact. source.md:200 also bans key values in any "log line", and plan:24 repeats it. Both advocates read that as a rule for this work's own commands and records (`round3-variant-2.md:109`). The report should say it is a reading.

10. **Header (draft:5, 9-13):** `citations_revalidated: 0` sits beside "every citation was re-read". Fill in this run's result: 45 finding citations and 85 rows checked, 2 corrected, 0 dropped.

11. **Grounding notes (draft:228):** "the judge used the stricter one". The record says "the stricter or the later corrected one" (`reflect-1/adversarial/adversarial/return-contract.yaml:17`).

12. **Grounding notes (draft:221), incomplete:** it reports reviewer 2's self-named model as a mismatch. It leaves out that reviewer 1 also named a model other than sonnet (`reflect-1/reviewer-cards/reviewer-1-card.yaml:60`).

NOT CHECKED
- Nothing was run. All pass and fail predictions are from reading the code.
- Session records (which model each helper really ran), the launch guard's real behaviour, and the statement that reviewer 1's calibrator ran on haiku and was not blind.
- The word-match ratios in the "Match result" column were not recomputed.
- I did not read the Round 1 advocate files, the debate transcript past its first 80 lines, the raw fault-finder text, the scoring files or the installation guide. I only searched the registry tests.

| Status | Result |
|---|---|
| DONE | Checked the 45 citations, the 85 rows, the repair texts and the report's wording. |
| NEXT | Fix statements 1-6 first; they are plainly wrong. |
