# Evidence Validation Report (reflect, UC-1)
Source: evidence-validator agent, persisted by the parent on receipt. Report under validation: REPORT.md.draft. Structural A-rules not evaluated (no assertions file supplied).

Total citations 32 uses (31 distinct locators); verified 31; dropped 1; passed through 0. Suggested status: partial.

Header counts the validator found: citations_total 32 (the draft said 14), citations_revalidated 32, citations_dropped 1, citations_inferred 1 (one [INFERRED] tag, on the uv dev-extra install command).

Dropped: `source.md:17` as used in F-7 ("source.md:9 and source.md:17 have no matrix row"): snippet-mismatch; coverage-matrix.md row INF-004 already cites source.md:17; the qa-3 point is that the sentences "unknown, never not frozen" are unmatched, and plan:92 covers only the line-9 property. Action: reword F-7 to name sentences, not whole lines.

Notes: qa.md:121 reads "AC not observable from the diff and no check/log/test added" and the draft left out the second condition (Task 3 does add a test), so the F-1 argument rests on task order and qa.md:350; the classify.py:728-739 wording omits the kept-copy route (717-719) and the fallback return (741-742), neither changes the D2 conclusion; F-6 overstated: test_classify.py:454 (blocked, E-QA-FAIL, no command, frozen) already pins the other_codes path, what is unpinned is a blocked record with only an exempt code and no implement command; the "covered in content" wording for INF-009 misleads (F-2 says its type half has no plan step); not checked: that a test function walks the tuple around test_worker_contract.py:7525.

All other citations verified (plan:19,20,45,62,64,68,69,92,96-98; source.md:9,11,13,15,28-32; qa.md:350; probe_before.txt:1-6 and :12; Makefile:48-50; pyproject.toml:55 and :210; WORKER-CONTRACT.md:362; tests/skills/test_worker_contract.py:7525; tests/sweep/test_classify.py:154-159; classify.py:109, 533-539, 728-739; coverage-matrix.md row INF-009). Matrix and run figures match (parsed 2, union 9 of 11, 0.8182, 0.1818, parsed-sparse, Tier 2, convergence 1.0, counts 2/3/2).
