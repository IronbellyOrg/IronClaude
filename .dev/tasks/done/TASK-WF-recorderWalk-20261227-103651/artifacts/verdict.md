# Recorder verdict (issue 1666, part 02)

**Verdict: FAIL**

PASS needs 12 packages in which every session passes the frozen rule. A PASS does not show that nothing is missing: a reply absent from the saved files is caught only above 3%.

Frozen hashes after scoring: all still match.

## Every package and session

F is the saved-reply sum, R the recorder's sum, T the client's running total.

| Package | Session | Result | Model | Sum | New input | Cached read | Cache write | Output |
|---|---|---|---|---|---|---|---|---|
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-gw-tier1a[1m] | F | 10 | 230736 | 80783 | 6204 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-gw-tier1a[1m] | R | 10 | 230736 | 80783 | 6204 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-gw-tier1a[1m] | T | 14 | 230736 | 82952 | 6237 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-gw-tier1b | F | 42 | 857450 | 238062 | 21049 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-gw-tier1b | R | 42 | 857450 | 238062 | 21049 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-gw-tier1b | T | 50 | 857450 | 243015 | 21125 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-gw-tier2[1m] | F | 33374 | 92068 | 0 | 1429 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-gw-tier2[1m] | R | 33374 | 92068 | 0 | 1429 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-gw-tier2[1m] | T | 33937 | 92068 | 0 | 1442 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-sonnet-5-6 | F | 364 | 50062665 | 1233247 | 132562 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-sonnet-5-6 | R | 364 | 50062665 | 1233247 | 132562 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | fail | claude-sonnet-5-6 | T | 384 | 50062665 | 1245963 | 132701 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-gw-tier1a[1m] | F | 18 | 246392 | 150724 | 5466 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-gw-tier1a[1m] | R | 18 | 246392 | 150724 | 5466 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-gw-tier1a[1m] | T | 18 | 246392 | 150724 | 5466 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-gw-tier1b | F | 92 | 2254877 | 554235 | 51410 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-gw-tier1b | R | 92 | 2254877 | 554235 | 51410 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-gw-tier1b | T | 110 | 2254877 | 565315 | 51525 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-gw-tier2[1m] | F | 55653 | 189379 | 0 | 1929 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-gw-tier2[1m] | R | 55653 | 189379 | 0 | 1929 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-gw-tier2[1m] | T | 56288 | 189379 | 0 | 1939 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-sonnet-5-6 | F | 332 | 60338517 | 1136957 | 131654 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-sonnet-5-6 | R | 332 | 60338517 | 1136957 | 131654 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | fail | claude-sonnet-5-6 | T | 354 | 60338517 | 1150962 | 131793 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-fable-5-2 | F | 336 | 40521689 | 1614141 | 195175 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-fable-5-2 | R | 336 | 40521689 | 1614141 | 195175 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-fable-5-2 | T | 344 | 41615485 | 1621307 | 234589 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier1a[1m] | F | 14 | 253174 | 156350 | 5354 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier1a[1m] | R | 14 | 253174 | 156350 | 5354 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier1a[1m] | T | 14 | 253174 | 156350 | 5354 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier1b | F | 52 | 1391541 | 429082 | 63006 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier1b | R | 52 | 1391541 | 429082 | 63006 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier1b | T | 70 | 1391541 | 440659 | 63143 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier1b[1m] | F | 98 | 4321102 | 966793 | 101504 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier1b[1m] | R | 98 | 4321102 | 966793 | 101504 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier1b[1m] | T | 130 | 4321102 | 987662 | 101732 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier2[1m] | F | 88370 | 332769 | 0 | 6911 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier2[1m] | R | 88370 | 332769 | 0 | 6911 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-gw-tier2[1m] | T | 91297 | 332769 | 0 | 6950 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-sonnet-5-6 | F | 564 | 89074664 | 2646864 | 227219 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-sonnet-5-6 | R | 564 | 89074664 | 2646864 | 227219 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | fail | claude-sonnet-5-6 | T | 618 | 89074664 | 2677673 | 227579 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-fable-5-2 | F | 78 | 8909807 | 577033 | 64117 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-fable-5-2 | R | 78 | 8909807 | 577033 | 64117 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-fable-5-2 | T | 80 | 9253151 | 578910 | 75494 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-gw-tier1a[1m] | F | 16 | 180299 | 147353 | 2669 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-gw-tier1a[1m] | R | 16 | 180299 | 147353 | 2669 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-gw-tier1a[1m] | T | 16 | 180299 | 147353 | 2669 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-gw-tier1b[1m] | F | 28 | 1073729 | 218626 | 24664 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-gw-tier1b[1m] | R | 28 | 1073729 | 218626 | 24664 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-gw-tier1b[1m] | T | 36 | 1073729 | 223661 | 24726 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-gw-tier2[1m] | F | 104302 | 468304 | 0 | 6423 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-gw-tier2[1m] | R | 104302 | 468304 | 0 | 6423 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-gw-tier2[1m] | T | 106514 | 468304 | 0 | 6462 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-sonnet-5-6 | F | 456 | 85620609 | 2957456 | 184714 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-sonnet-5-6 | R | 456 | 85620609 | 2957456 | 184714 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | fail | claude-sonnet-5-6 | T | 482 | 85620609 | 2975074 | 184890 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-fable-5-2 | F | 236 | 24933092 | 1415618 | 128012 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-fable-5-2 | R | 236 | 24933092 | 1415618 | 128012 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-fable-5-2 | T | 238 | 25298734 | 1417378 | 140214 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier1a[1m] | F | 14 | 233748 | 177756 | 4319 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier1a[1m] | R | 14 | 233748 | 177756 | 4319 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier1a[1m] | T | 14 | 233748 | 177756 | 4319 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier1b | F | 8 | 155221 | 68320 | 5918 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier1b | R | 8 | 155221 | 68320 | 5918 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier1b | T | 8 | 155221 | 68320 | 5918 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier1b[1m] | F | 50 | 2984328 | 292016 | 46437 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier1b[1m] | R | 50 | 2984328 | 292016 | 46437 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier1b[1m] | T | 50 | 2984328 | 292016 | 46437 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier2[1m] | F | 68168 | 473434 | 0 | 3187 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier2[1m] | R | 68168 | 473434 | 0 | 3187 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-gw-tier2[1m] | T | 68168 | 473434 | 0 | 3187 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-sonnet-5-6 | F | 230 | 43671874 | 1909134 | 77393 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-sonnet-5-6 | R | 230 | 43671874 | 1909134 | 77393 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | fail | claude-sonnet-5-6 | T | 230 | 43671874 | 1909134 | 77393 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-fable-5-2 | F | 1050 | 115176227 | 4514874 | 478121 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-fable-5-2 | R | 1050 | 115176227 | 4514874 | 478121 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-fable-5-2 | T | 1064 | 117713962 | 4534220 | 545519 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier1a[1m] | F | 58 | 1951203 | 658606 | 43022 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier1a[1m] | R | 58 | 1951203 | 658606 | 43022 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier1a[1m] | T | 58 | 1951203 | 658606 | 43022 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier1b | F | 76 | 2563017 | 514906 | 61205 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier1b | R | 76 | 2563017 | 514906 | 61205 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier1b | T | 76 | 2563017 | 514906 | 61205 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier1b[1m] | F | 222 | 13481508 | 1179661 | 176723 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier1b[1m] | R | 222 | 13481508 | 1179661 | 176723 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier1b[1m] | T | 222 | 13481508 | 1179661 | 176723 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier2[1m] | F | 300342 | 1325910 | 0 | 12265 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier2[1m] | R | 300342 | 1325910 | 0 | 12265 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | fail | claude-gw-tier2[1m] | T | 300342 | 1325910 | 0 | 12265 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-fable-5-2 | F | 1606 | 196181167 | 7445043 | 1160293 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-fable-5-2 | R | 1606 | 196181167 | 7445043 | 1160293 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-fable-5-2 | T | 1702 | 201168937 | 7518473 | 1341281 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier1a[1m] | F | 56 | 964950 | 714212 | 52589 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier1a[1m] | R | 56 | 964950 | 714212 | 52589 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier1a[1m] | T | 68 | 964950 | 721687 | 52685 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier1b | F | 180 | 5670396 | 1630738 | 334080 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier1b | R | 180 | 5670396 | 1630738 | 334080 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier1b | T | 230 | 5670396 | 1664028 | 334568 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier1b[1m] | F | 322 | 21606039 | 2419916 | 483095 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier1b[1m] | R | 322 | 21606039 | 2419916 | 483095 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier1b[1m] | T | 354 | 21606039 | 2442303 | 483331 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier2[1m] | F | 458165 | 1885219 | 0 | 23972 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier2[1m] | R | 458165 | 1885219 | 0 | 23972 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | fail | claude-gw-tier2[1m] | T | 461513 | 1885219 | 0 | 24011 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-fable-5-2 | F | 846 | 103737439 | 3557129 | 437469 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-fable-5-2 | R | 846 | 103737439 | 3557129 | 437469 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-fable-5-2 | T | 860 | 105885979 | 3613473 | 510760 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier1a[1m] | F | 16 | 305767 | 176603 | 4425 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier1a[1m] | R | 16 | 305767 | 176603 | 4425 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier1a[1m] | T | 16 | 305767 | 176603 | 4425 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier1b | F | 90 | 4280283 | 551534 | 82856 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier1b | R | 90 | 4280283 | 551534 | 82856 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier1b | T | 90 | 4280283 | 551534 | 86165 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier1b[1m] | F | 170 | 11349322 | 1200770 | 130403 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier1b[1m] | R | 170 | 11349322 | 1200770 | 130403 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier1b[1m] | T | 170 | 11349322 | 1200770 | 130403 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier2[1m] | F | 108309 | 448737 | 0 | 6854 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier2[1m] | R | 108309 | 448737 | 0 | 6854 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | fail | claude-gw-tier2[1m] | T | 108309 | 448737 | 0 | 6854 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-fable-5-2 | F | 428 | 52925531 | 1830456 | 195022 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-fable-5-2 | R | 428 | 52925531 | 1830456 | 195022 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-fable-5-2 | T | 444 | 54386936 | 1848817 | 241529 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-gw-tier1a[1m] | F | 12 | 106990 | 121044 | 1877 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-gw-tier1a[1m] | R | 12 | 106990 | 121044 | 1877 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-gw-tier1a[1m] | T | 12 | 106990 | 121044 | 1877 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-gw-tier1b[1m] | F | 194 | 8637997 | 1435118 | 146473 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-gw-tier1b[1m] | R | 194 | 8637997 | 1435118 | 146473 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-gw-tier1b[1m] | T | 234 | 8637997 | 1460497 | 146756 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-gw-tier2[1m] | F | 106767 | 709030 | 0 | 7648 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-gw-tier2[1m] | R | 106767 | 709030 | 0 | 7648 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | fail | claude-gw-tier2[1m] | T | 110881 | 709030 | 0 | 7703 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-fable-5-2 | F | 378 | 46588450 | 1818834 | 176611 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-fable-5-2 | R | 378 | 46588450 | 1818834 | 176611 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-fable-5-2 | T | 388 | 48014730 | 1829017 | 227263 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier1a[1m] | F | 12 | 106199 | 117689 | 2010 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier1a[1m] | R | 12 | 106199 | 117689 | 2010 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier1a[1m] | T | 12 | 106199 | 117689 | 2010 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier1b | F | 26 | 455476 | 175836 | 22973 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier1b | R | 26 | 455476 | 175836 | 22973 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier1b | T | 32 | 455476 | 179609 | 23014 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier1b[1m] | F | 108 | 4375159 | 823910 | 90149 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier1b[1m] | R | 108 | 4375159 | 823910 | 90149 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier1b[1m] | T | 130 | 4375159 | 837831 | 90307 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier2[1m] | F | 69429 | 351704 | 0 | 4171 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier2[1m] | R | 69429 | 351704 | 0 | 4171 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | fail | claude-gw-tier2[1m] | T | 71616 | 351704 | 0 | 4214 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-fable-5-2 | F | 814 | 99545380 | 3203370 | 413647 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-fable-5-2 | R | 814 | 99545380 | 3203370 | 413647 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-fable-5-2 | T | 834 | 102672963 | 3222936 | 515200 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier1a[1m] | F | 54 | 1848253 | 765363 | 32884 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier1a[1m] | R | 54 | 1848253 | 765363 | 32884 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier1a[1m] | T | 54 | 1848253 | 765363 | 32884 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier1b | F | 46 | 1696089 | 411290 | 42234 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier1b | R | 46 | 1696089 | 411290 | 42234 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier1b | T | 46 | 1696089 | 411290 | 42234 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier1b[1m] | F | 518 | 33874517 | 4359965 | 497393 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier1b[1m] | R | 518 | 33874517 | 4359965 | 497393 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier1b[1m] | T | 520 | 34013362 | 4369799 | 501243 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier2[1m] | F | 175622 | 1097669 | 0 | 9940 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier2[1m] | R | 175622 | 1097669 | 0 | 9940 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | fail | claude-gw-tier2[1m] | T | 175622 | 1097669 | 0 | 9940 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-fable-5-2 | F | 2024 | 223671048 | 10603168 | 1398514 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-fable-5-2 | R | 2024 | 223671048 | 10603168 | 1398514 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-fable-5-2 | T | 2126 | 230393429 | 10683320 | 1612005 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier1a[1m] | F | 42 | 2097406 | 641494 | 45204 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier1a[1m] | R | 42 | 2097406 | 641494 | 45204 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier1a[1m] | T | 42 | 2097406 | 641494 | 45204 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier1b | F | 260 | 9539437 | 1897155 | 267717 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier1b | R | 260 | 9539437 | 1897155 | 267717 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier1b | T | 290 | 9539437 | 1918100 | 267927 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier1b[1m] | F | 196 | 13535560 | 1416582 | 211141 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier1b[1m] | R | 196 | 13535560 | 1416582 | 211141 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier1b[1m] | T | 196 | 13535560 | 1416582 | 211141 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier2[1m] | F | 241637 | 1472060 | 0 | 10143 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier2[1m] | R | 241637 | 1472060 | 0 | 10143 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | fail | claude-gw-tier2[1m] | T | 241637 | 1472060 | 0 | 10143 |

## Reasons for every fail

- TASK-WF-issueSummary-20261227-080324 dd1fdff1-46f3-4350-a1c7-44d8f0351117: claude-gw-tier1a[1m] tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261227-080324 dd1fdff1-46f3-4350-a1c7-44d8f0351117: claude-gw-tier1b tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261227-080324 dd1fdff1-46f3-4350-a1c7-44d8f0351117: claude-sonnet-5-6 tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261227-072926 bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc: claude-gw-tier1b tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261227-072926 bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc: claude-sonnet-5-6 tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261227-045122 572b7e09-8934-4b71-9049-821c7757575c: claude-fable-5-2 tokens_out: short of the total by over 3%
- TASK-WF-issueSummary-20261227-045122 572b7e09-8934-4b71-9049-821c7757575c: claude-gw-tier1b tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261227-045122 572b7e09-8934-4b71-9049-821c7757575c: claude-gw-tier1b[1m] tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261227-045122 572b7e09-8934-4b71-9049-821c7757575c: claude-gw-tier2[1m] tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261227-045122 572b7e09-8934-4b71-9049-821c7757575c: claude-sonnet-5-6 tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261227-041733 a0b7a50b-26db-439f-aa6c-8c289719582a: claude-fable-5-2 tokens_cache_read: short of the total by over 3%
- TASK-WF-issueSummary-20261227-041733 a0b7a50b-26db-439f-aa6c-8c289719582a: claude-fable-5-2 tokens_out: short of the total by over 3%
- TASK-WF-issueSummary-20261227-041733 a0b7a50b-26db-439f-aa6c-8c289719582a: claude-gw-tier1b[1m] tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261227-041733 a0b7a50b-26db-439f-aa6c-8c289719582a: claude-sonnet-5-6 tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261227-025418 adff49cc-21a4-4270-87aa-3a43b7b82dd4: claude-fable-5-2 tokens_out: short of the total by over 3%
- TASK-WF-issueSummaryR2-20261226-224547 caac578f-0edc-4f35-b882-42c4dface9e6: claude-fable-5-2 tokens_out: short of the total by over 3%
- TASK-WF-issueSummaryVari-20261226-143157 82cc6871-2514-4fc5-8b7d-430be8932486: claude-fable-5-2 tokens_in: short of the total by over 3%
- TASK-WF-issueSummaryVari-20261226-143157 82cc6871-2514-4fc5-8b7d-430be8932486: claude-fable-5-2 tokens_out: short of the total by over 3%
- TASK-WF-issueSummaryVari-20261226-143157 82cc6871-2514-4fc5-8b7d-430be8932486: claude-gw-tier1a[1m] tokens_in: short of the total by over 3%
- TASK-WF-issueSummaryVari-20261226-143157 82cc6871-2514-4fc5-8b7d-430be8932486: claude-gw-tier1b tokens_in: short of the total by over 3%
- TASK-WF-issueSummaryVari-20261226-143157 82cc6871-2514-4fc5-8b7d-430be8932486: claude-gw-tier1b[1m] tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261226-125605 e856a854-5af0-447b-8535-6df09010545e: claude-fable-5-2 tokens_out: short of the total by over 3%
- TASK-WF-issueSummary-20261226-125605 e856a854-5af0-447b-8535-6df09010545e: claude-gw-tier1b tokens_out: short of the total by over 3%
- TASK-WF-issueSummary-20261226-113032 3979fee2-60e6-4969-abd6-9b7b3659e60f: claude-fable-5-2 tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261226-113032 3979fee2-60e6-4969-abd6-9b7b3659e60f: claude-fable-5-2 tokens_out: short of the total by over 3%
- TASK-WF-issueSummary-20261226-113032 3979fee2-60e6-4969-abd6-9b7b3659e60f: claude-gw-tier1b[1m] tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261226-113032 3979fee2-60e6-4969-abd6-9b7b3659e60f: claude-gw-tier2[1m] tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261226-040902 2d853dce-69e1-4cdc-afa6-349c757072ff: claude-fable-5-2 tokens_out: short of the total by over 3%
- TASK-WF-issueSummary-20261226-040902 2d853dce-69e1-4cdc-afa6-349c757072ff: claude-gw-tier1b tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261226-040902 2d853dce-69e1-4cdc-afa6-349c757072ff: claude-gw-tier1b[1m] tokens_in: short of the total by over 3%
- TASK-WF-issueSummary-20261226-040902 2d853dce-69e1-4cdc-afa6-349c757072ff: claude-gw-tier2[1m] tokens_in: short of the total by over 3%
- TASK-WF-issueSummaryR1-20261226-022025 1ce7e2da-2288-43e8-b594-6891d42e0fd6: claude-fable-5-2 tokens_cache_read: short of the total by over 3%
- TASK-WF-issueSummaryR1-20261226-022025 1ce7e2da-2288-43e8-b594-6891d42e0fd6: claude-fable-5-2 tokens_out: short of the total by over 3%
- TASK-WF-remediationSourc-20261225-150430 cf9b63f8-dfa2-45da-a3e8-b555f6cace67: claude-fable-5-2 tokens_in: short of the total by over 3%
- TASK-WF-remediationSourc-20261225-150430 cf9b63f8-dfa2-45da-a3e8-b555f6cace67: claude-fable-5-2 tokens_out: short of the total by over 3%
- TASK-WF-remediationSourc-20261225-150430 cf9b63f8-dfa2-45da-a3e8-b555f6cace67: claude-gw-tier1b tokens_in: short of the total by over 3%

## Rejected packages

| Package | Reason |
|---|---|
| TASK-WF-issueSummary-20261227-080645 | recent |
| TASK-WF-part03Request-20261227-065650 | recent |
| TASK-WF-narrowStandingOr-20261227-065011 | recent |
| TASK-WF-issueSummary-20261227-064403 | no-session |
| TASK-WF-part05Source-20261227-062808 | recent |
| TASK-WF-issue1667Judge-20261227-061128 | no-session |
| TASK-WF-part11PlanSource-20261227-053922 | recent |
| TASK-WF-mergedRequiremen-20261227-044158 | recent |
| TASK-WF-issue1673Part03C-20261227-042706 | recent |
| TASK-WF-issue1937HttpsGi-20261227-021937 | recent |
| TASK-WF-part02Request-20261227-013734 | recent |
| TASK-WF-part3Of8OfIssue-20261227-011934 | recent |
| TASK-WF-part13Source-20261227-005919 | recent |
| TASK-WF-part09Source-20261227-005639 | recent |
| TASK-WF-issueSummary-20261226-234254 | unmatched-record |
| TASK-WF-canaryProbeOfCan-20261226-234156 | recent |
| TASK-WF-part01RemainderS-20261226-231404 | recent |
| TASK-WF-amendTheFrozenPl-20261226-223033 | recent |
| TASK-WF-plan06ScanGitHar-20261226-220906 | unmatched-record |
| TASK-WF-issue1947-20261226-214918 | recent |
| TASK-WF-part10Source-20261226-214448 | recent |
| TASK-WF-issue1944OfIronb-20261226-213827 | recent |
| TASK-WF-plan02StopGuardN-20261226-202000 | recent |
| TASK-WF-planSource0506-20261226-194909 | recent |
| TASK-WF-part12Source-20261226-180703 | recent |
| TASK-WF-plan01RunnerRege-20261226-151411 | recent |
| TASK-WF-plan03GuardTextG-20261226-120816 | recent |
| TASK-WF-buildPart04OfThe-20261226-120737 | recent |
| TASK-WF-part05Source-20261226-113658 | recent |
| TASK-WF-issue1674Parts03-20261226-113222 | recent |
| TASK-WF-part06Source-20261226-093534 | no-session |
| TASK-WF-plan06CommandTes-20261226-091404 | unmatched-record |
| TASK-WF-plan1873CRequest-20261226-071349 | recent |
| TASK-WF-plan07SmallGuard-20261226-063300 | recent |
| TASK-WF-plan05GatewayHel-20261226-051104 | unmatched-record |
| TASK-WF-buildPart03OfThe-20261226-044505 | recent |
| TASK-WF-issue1765Part05S-20261226-042249 | unmatched-record |
| TASK-WF-plan05FailureRea-20261226-030233 | unmatched-record |
| TASK-WF-issueSummaryR2-20261226-024103 | unmatched-record |
| TASK-WF-issueSummary-20261226-020517 | unmatched-record |
| TASK-WF-issueSummary-20261226-015542 | unmatched-record |
| TASK-WF-issue1793Deliver-20261226-010113 | unmatched-record |
| TASK-WF-plan08JobIdentit-20261226-005536 | recent |
| TASK-WF-plan1873BRequest-20261226-004357 | recent |
| TASK-WF-plan06UpdateList-20261226-003848 | recent |
| TASK-WF-issue1673Part02O-20261226-003555 | recent |
| TASK-WF-remediationSourc-20261225-233905 | unmatched-record |
| TASK-WF-plan04CrashRecov-20261225-213615 | unmatched-record |
| TASK-WF-buildSubIssue188-20261225-213306 | recent |
| TASK-WF-plan01NoFalsePas-20261225-213209 | unmatched-record |
| TASK-WF-subIssue1864Part-20261225-211307 | recent |
| TASK-WF-subIssue1813OfIs-20261225-211119 | unmatched-record |
| TASK-WF-plan07SmallScrip-20261225-201527 | recent |
| TASK-WF-plan03PinnedPlug-20261225-195735 | no-session |
| TASK-WF-deliverable2OfIs-20261225-194420 | unmatched-record |
| TASK-WF-plan07SpeedBudge-20261225-192537 | unmatched-record |
| TASK-WF-plan1873ARequest-20261225-181509 | recent |
| TASK-WF-plan03InstallerS-20261225-163140 | unmatched-record |
| TASK-WF-buildSubIssue188-20261225-162822 | recent |
| TASK-WF-subIssue1863Part-20261225-160535 | recent |
| TASK-WF-subIssue1855Part-20261225-155530 | recent |
| TASK-WF-plan04UniqueIdsJ-20261225-155325 | unmatched-record |
| TASK-WF-plan02SafeSettin-20261225-151201 | recent |
