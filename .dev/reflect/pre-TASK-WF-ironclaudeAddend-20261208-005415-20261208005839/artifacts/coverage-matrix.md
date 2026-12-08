# Coverage matrix (UC-1, Pass 2 only; deterministic containment rule)

Pass 1 (ID_REGEX R-NNN, REQ-NNN, SPEC-NNN, T-NNN; the source uses R1..R9 without a hyphen, which the regex does not match): parsed_count 0. All rows are inferred. Items matched against: Constraints and Task 1..9.

| id | source | quote (verbatim) | citation | matched item | ratio |
|---|---|---|---|---|---|
| INF-001 | inferred | This addendum changes that rule to three channels, in a separate follow-up commit made after the merge commit. | source.md:3 | Constraints | 0.7273 |
| INF-002 | inferred | (c) relay: a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which counts only when it quotes the person's words and is specific to exactly what is being confirmed | source.md:10 | Constraints | 0.9375 |
| INF-003 | inferred | What never counts, after the change: another agent's message; a coordinator's own word, its own inference or summary, or a relay that is generic or not specific to the exact scope or does not quote the person's words; | source.md:11 | Constraints | 1.0 |
| INF-004 | inferred | Recording: the agent in the session that holds the confirmation records the Ruling line, grant row or pass record naming the exact scope, the person's quoted words (chat or relay), the relaying coordinator's name for a relay, the answer row id for the dashboard, and the date; the person is never asked to write a file. | source.md:11 | Task 1 | 0.8387 |
| INF-005 | inferred | and the sentence in the "A Ruling halt is never asked" bullet (line 59) that says a coordinator's reply is not acceptance: it must say that the coordinator's own reply is not acceptance but its specific relay of the person's confirmation under clause (c) is. | source.md:14 | Task 1 | 0.9091 |
| INF-006 | inferred | keep "the coordinator's own word is never the approval", keep the six own-ask steps and the standing-order O1 clause, and keep exactly one line starting "- **WC-17.". | source.md:15 | Task 2 | 0.9412 |
| INF-007 | inferred | the code follow-up sentence is extended to say that reading a dashboard response or a relay in this flow is a code follow-up (approval_record accepts only the label, comment and reply channels today). Make no code change. | source.md:16 | Task 2 | 0.7895 |
| INF-008 | inferred | state the three channels (chat, dashboard, relay), keep the dashboard release timing, keep the commit-boundary cost clause and the eligibility sentence, and keep the reference to what WC-3 lists as never counting. | source.md:17 | Task 3 | 0.7895 |
| INF-009 | inferred | name the third channel and the relay provenance; add one relay example Ruling line that matches the existing Ruling line regex. Source and plugin mirrors stay byte-identical. | source.md:18 | Task 4 | 0.8333 |
| INF-010 | inferred | names the relay channel too. Mirrors stay byte-identical. | source.md:19 | none | 0.5714 |
| INF-011 | inferred | update the three restatements to the three-channel rule, and while there make the cite of the WC-3 definition point at its real lines. | source.md:20 | Task 6 | 0.75 |
| INF-012 | inferred | add checks that the relay clause requires the person's quoted words and the exact scope, that a generic relay and the coordinator's own word still never count, and that clause (c) has no release gate | source.md:21 | Task 7 | 0.95 |
| INF-013 | inferred | the S14 rule that only the person's own answer settles a terminal ask (line 328 and the terminal ask rules), the standing orders O1 to O9 (lines 314 to 328), WC-13 and WC-20 stay unchanged and "No order changes WC-3" stays true; | source.md:22 | Task 9 | 0.8148 |
| INF-014 | inferred | Record in ./artifacts/merge-decisions.md-style notes (file ./artifacts/addendum-decisions.md) each place checked, what was changed and what was deliberately left, and how the S14 terminal-ask rule reads next to clause (c). | source.md:22 | Task 9 | 0.8421 |
| INF-015 | inferred | Do not amend, rebase or rewrite the merge commit; the change is one separate follow-up commit made by the top-level job, not by the executor. | source.md:25 | Constraints | 0.8462 |
| INF-016 | inferred | No push, PR, merge, tag, release, shared install or update, Orca call or Run binding by the executor. | source.md:26 | Task 9 | 0.6923 |
| INF-017 | inferred | Change only text that states the confirmation rule (and its pins). No speculative cleanup, no unrelated policy rewrite, no code change, no change to imported historical .dev evidence. | source.md:27 | Constraints | 0.6875 |
| INF-018 | inferred | Keep source/plugin pairs byte-identical. Run make sync-dev then make verify-sync. Never stage generated .claude content. Stage .dev/tasks. | source.md:28 | Constraints | 0.7692 |
| INF-019 | inferred | Validate: targeted tests/skills/test_confirmation_channels.py, test_worker_contract.py, test_implement_severity_static.py and test_task_workspace_lifecycle.py; then make lint; then the full make test (the checkout .venv now has the dev dependencies); save outputs and exit codes under ./artifacts/ and write ./artifacts/local-checks.md. | source.md:29 | none | 0.4091 |
| INF-020 | inferred | Independent per-task review and a final review by fresh read-only reviewers; the final review covers the merge commit 9f048cc63 and this follow-up together. | source.md:30 | none | 0.4615 |

parsed_count: 0
inferred_count: 20
coverage_pct: null (parsed_total 0)
coverage_pct_union: 0.85
unmapped_requirements_union: ['INF-010', 'INF-019', 'INF-020']
coverage_degraded: parsed-sparse (inferred_count > parsed_count; Tier-1 stop forbidden, Tier 2 forced)

S_dev_density = unmapped_union/total_union = 0.15 (no missing implementations apply).
