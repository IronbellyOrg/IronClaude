12453914dc63a507526b871124df7dee0175011b

family: timing-method-wording
defect form: a sentence says every tool-table time is a median of five runs, but the search-every-member times and the 0.0002 s figure come from one run.
command: grep -n -e 'median' -e 'one run' -- docs/developer-guide/dev-archive-format.md .dev/tasks/to-do/TASK-WF-issueSummary-20261225-051429/artifacts/t2-tool-access.md
before:
docs/developer-guide/dev-archive-format.md:103:- One machine, one run per row for the benchmark script, and a median of five runs for the tool table.
.dev/tasks/to-do/TASK-WF-issueSummary-20261225-051429/artifacts/t2-tool-access.md:8:Nothing was unpacked to disk for any row below. The timed runs (median of 5) are in `./t2-zip-access.log`.
coupled sites: t2-tool-access.md line 8 states the same method for the artifact table; page line 45 (the 0.0002 s figure) and page line 54 (search every member) are the two values that come from one run.
after: docs/developer-guide/dev-archive-format.md:103:- One machine. Each benchmark row is one run. In the tool table, the list, read-one and search-one times are medians of five runs; the search-every-member times and the 0.0002 s figure are from one run.
after: .dev/tasks/to-do/TASK-WF-issueSummary-20261225-051429/artifacts/t2-tool-access.md:8:Nothing was unpacked to disk for any row below. The list, read-one and search-one times are medians of five runs, recorded in `./t2-zip-access.log`; the search-every-member times and the 0.0002 s figure are from the one run shown under the table.
