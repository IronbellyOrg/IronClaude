# Result of issue 1666: the recorder failed, so no saving was tested

## In plain words

Background: the recorder adds up a session's token counts from its saved files. It had to prove itself on 12 finished packages before any saving was measured with it.
What each answer does: No answer needed.
Risks: the recorder is FAIL (12 of 12 sessions failed). The savings were not run, so nothing here says whether any of them saves anything.

Built by `expcost/result.py` from the frozen studies. Token figures are those of the verdict file.

## Outcome of every part

| Part | Outcome | Reason |
|---|---|---|
| Recorder | FAIL | 12 of 12 sessions short of the client's total by more than 3%, judged per model and token kind |
| Saving 1, the short state file | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| Saving 2, the model by step | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| Saving 3, the short page | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| Saving 4, cheap checks first | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| Saving 5, the shared test limit | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |

## Every case: tokens

F is the saved-reply sum, R the recorder's sum, T the client's total. Each figure is summed over the package's models; shortfall is (T-R)/T in percent, two decimals. The verdict is decided per model, so a small summed shortfall does not mean the case passed.

| Package | Sessions | Token kind | R | F | T | Shortfall % |
|---|---|---|---|---|---|---|
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | new input | 33790 | 33790 | 34385 | 1.73 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | cached read | 51242919 | 51242919 | 51242919 | 0.00 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | cache write | 1552092 | 1552092 | 1571930 | 1.26 |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | output | 161244 | 161244 | 161505 | 0.16 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | new input | 56095 | 56095 | 56770 | 1.19 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | cached read | 63029165 | 63029165 | 63029165 | 0.00 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | cache write | 1841916 | 1841916 | 1867001 | 1.34 |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | output | 190459 | 190459 | 190723 | 0.14 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | new input | 89434 | 89434 | 92473 | 3.29 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | cached read | 135894939 | 135894939 | 136988735 | 0.80 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | cache write | 5813230 | 5813230 | 5883651 | 1.20 |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | output | 599169 | 599169 | 639347 | 6.28 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | new input | 104880 | 104880 | 107128 | 2.10 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | cached read | 96252748 | 96252748 | 96596092 | 0.36 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | cache write | 3900468 | 3900468 | 3924998 | 0.62 |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | output | 282587 | 282587 | 294241 | 3.96 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | new input | 68706 | 68706 | 68708 | 0.00 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | cached read | 72451697 | 72451697 | 72817339 | 0.50 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | cache write | 3862844 | 3862844 | 3864604 | 0.05 |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | output | 265266 | 265266 | 277468 | 4.40 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | new input | 301748 | 301748 | 301762 | 0.00 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | cached read | 134497865 | 134497865 | 137035600 | 1.85 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | cache write | 6868047 | 6868047 | 6887393 | 0.28 |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | output | 771336 | 771336 | 838734 | 8.04 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | new input | 460329 | 460329 | 463867 | 0.76 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | cached read | 226307771 | 226307771 | 231295541 | 2.16 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | cache write | 12209909 | 12209909 | 12346491 | 1.11 |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | output | 2054029 | 2054029 | 2235876 | 8.13 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | new input | 109431 | 109431 | 109445 | 0.01 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | cached read | 120121548 | 120121548 | 122270088 | 1.76 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | cache write | 5486036 | 5486036 | 5542380 | 1.02 |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | output | 662007 | 662007 | 738607 | 10.37 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | new input | 107401 | 107401 | 111571 | 3.74 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | cached read | 62379548 | 62379548 | 63840953 | 2.29 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | cache write | 3386618 | 3386618 | 3430358 | 1.28 |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | output | 351020 | 351020 | 397865 | 11.77 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | new input | 69953 | 69953 | 72178 | 3.08 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | cached read | 51876988 | 51876988 | 53303268 | 2.68 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | cache write | 2936269 | 2936269 | 2964146 | 0.94 |
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | output | 295914 | 295914 | 346808 | 14.67 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | new input | 177054 | 177054 | 177076 | 0.01 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | cached read | 138061908 | 138061908 | 141328336 | 2.31 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | cache write | 8739988 | 8739988 | 8769388 | 0.34 |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | output | 996098 | 996098 | 1101501 | 9.57 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | new input | 244159 | 244159 | 244291 | 0.05 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | cached read | 250315511 | 250315511 | 257037892 | 2.62 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | cache write | 14558399 | 14558399 | 14659496 | 0.69 |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | output | 1932719 | 1932719 | 2146420 | 9.96 |

## Every case: time

Elapsed and working seconds are summed over the package's task rows only (task time), while the token counts cover the whole session. They were computed when this file was built, were not frozen and decide nothing. `incomplete` means a separate model client was started, whose work is in no session file.

| Package | Elapsed s | Working s | Incomplete | sha256 of progress.md |
|---|---|---|---|---|
| TASK-WF-issueSummary-20261227-080324 | 50 | 48 | no | 1810f0a942aad5c2abdd581662648ef1ec5c3cffbbe422306acd0c0bac6e6a0b |
| TASK-WF-issueSummary-20261227-072926 | 1422 | 1101 | no | c642abcd86d725e8a113c9185d5e1dbd54773d4413a2c0244b3dfa19ffc7b1bb |
| TASK-WF-issueSummary-20261227-045122 | 1510 | 1342 | no | accd4f624ef8ae4d86a435a62fe1594c9aa88f0055e3d7382aff5f0c5df93524 |
| TASK-WF-issueSummary-20261227-041733 | 351 | 319 | no | 19176a93ac713995c47027c735ccc3d7c0f4f7b9a379817a444716135757611f |
| TASK-WF-issueSummary-20261227-025418 | 323 | 244 | no | 5d1766a16d02c10ffd696e0ce9d292eb35fa155739713a9afc627b0c09824061 |
| TASK-WF-issueSummaryR2-20261226-224547 | 3434 | 2413 | no | e0bc94e4ee870e0b85c198383e45c0b8626ea2ede860d3873c70adb47b25108e |
| TASK-WF-issueSummaryVari-20261226-143157 | 16728 | 7075 | no | 6462c90206995fdc8808419b783772f743ad2422b959c425743cbe11b383886d |
| TASK-WF-issueSummary-20261226-125605 | 1712 | 1662 | no | 415eaedf6fada92960e4c0b4103e9fe88cf691becaf9cd4b19fa0872a35b5481 |
| TASK-WF-issueSummary-20261226-113032 | 523 | 460 | no | 3e1a234631a295127e27e0c09dc6f4d4df969041c5071fac47ab51995438dfac |
| TASK-WF-issueSummary-20261226-040902 | 171 | 168 | no | 0a611aecedc275957ad7685b033a322ec01ba9f297835a20b36ff2f9c08d45cd |
| TASK-WF-issueSummaryR1-20261226-022025 | 2742 | 2388 | no | 1ec190a0af93f465e95e8322547d426362527732c63333507dec8987038e85f2 |
| TASK-WF-remediationSourc-20261225-150430 | 19581 | 12191 | no | fcc5b21441d4ff74cef8a394e37d38a3c9a915ba7a826100ec2f6aa537997d2a |

## Spread over the 12 cases

| Figure | lowest | middle | highest |
|---|---|---|---|
| new input, R | 33790 | 106140 | 460329 |
| new input, F | 33790 | 106140 | 460329 |
| new input, T | 34385 | 108286 | 463867 |
| new input, shortfall % | 0.00 | 0.98 | 3.74 |
| cached read, R | 51242919 | 108187148 | 250315511 |
| cached read, F | 51242919 | 108187148 | 250315511 |
| cached read, T | 51242919 | 109433090 | 257037892 |
| cached read, shortfall % | 0.00 | 1.80 | 2.68 |
| cache write, R | 1552092 | 4693252 | 14558399 |
| cache write, F | 1552092 | 4693252 | 14558399 |
| cache write, T | 1571930 | 4733689 | 14659496 |
| cache write, shortfall % | 0.05 | 0.98 | 1.34 |
| output, R | 161244 | 475094 | 2054029 |
| output, F | 161244 | 475094 | 2054029 |
| output, T | 161505 | 518606 | 2235876 |
| output, shortfall % | 0.14 | 8.08 | 14.67 |
| elapsed seconds | 50 | 1466 | 19581 |
| working seconds | 48 | 1222 | 12191 |

## Per model, copied from the verdict file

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

## Left-out runs

63 packages were rejected by the walk before the 12th was accepted. `recent` means a session that wrote the package's record, or one of its helper files, had been written in the last hour.

| Package or session | Reason |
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
| TASK-WF-exploreRecorderG-20261227-070122 | left out on purpose: work of issue 1666 |
| TASK-WF-plan01SessionRea-20261226-145800 | left out on purpose: work of issue 1666 |
| TASK-WF-recorderWalk-20261227-103651 | left out on purpose: work of issue 1666; never a candidate, it was not in done/ |
| TASK-WF-ruleCheck-20261227-080425 | left out on purpose: work of issue 1666 |
| 33970e3d-5db9-4f0d-8c8f-839fea6f16d9 | left out on purpose: one of the three exploration sessions |
| 34b1a79e-ad16-48d6-8cf3-6a1ea441fdb4 | left out on purpose: one of the three exploration sessions |
| 490ea005-9034-453d-84fb-c6c4b633cade | left out on purpose: one of the three exploration sessions |

## Failed runs

| Package | Session | Reasons |
|---|---|---|
| TASK-WF-issueSummary-20261226-040902 | 2d853dce-69e1-4cdc-afa6-349c757072ff | claude-fable-5-2 tokens_out: short of the total by over 3%; claude-gw-tier1b tokens_in: short of the total by over 3%; claude-gw-tier1b[1m] tokens_in: short of the total by over 3%; claude-gw-tier2[1m] tokens_in: short of the total by over 3% |
| TASK-WF-issueSummary-20261226-113032 | 3979fee2-60e6-4969-abd6-9b7b3659e60f | claude-fable-5-2 tokens_in: short of the total by over 3%; claude-fable-5-2 tokens_out: short of the total by over 3%; claude-gw-tier1b[1m] tokens_in: short of the total by over 3%; claude-gw-tier2[1m] tokens_in: short of the total by over 3% |
| TASK-WF-issueSummary-20261226-125605 | e856a854-5af0-447b-8535-6df09010545e | claude-fable-5-2 tokens_out: short of the total by over 3%; claude-gw-tier1b tokens_out: short of the total by over 3% |
| TASK-WF-issueSummary-20261227-025418 | adff49cc-21a4-4270-87aa-3a43b7b82dd4 | claude-fable-5-2 tokens_out: short of the total by over 3% |
| TASK-WF-issueSummary-20261227-041733 | a0b7a50b-26db-439f-aa6c-8c289719582a | claude-fable-5-2 tokens_cache_read: short of the total by over 3%; claude-fable-5-2 tokens_out: short of the total by over 3%; claude-gw-tier1b[1m] tokens_in: short of the total by over 3%; claude-sonnet-5-6 tokens_in: short of the total by over 3% |
| TASK-WF-issueSummary-20261227-045122 | 572b7e09-8934-4b71-9049-821c7757575c | claude-fable-5-2 tokens_out: short of the total by over 3%; claude-gw-tier1b tokens_in: short of the total by over 3%; claude-gw-tier1b[1m] tokens_in: short of the total by over 3%; claude-gw-tier2[1m] tokens_in: short of the total by over 3%; claude-sonnet-5-6 tokens_in: short of the total by over 3% |
| TASK-WF-issueSummary-20261227-072926 | bebb4bb8-e7c8-4f79-864a-8d58f71e9cdc | claude-gw-tier1b tokens_in: short of the total by over 3%; claude-sonnet-5-6 tokens_in: short of the total by over 3% |
| TASK-WF-issueSummary-20261227-080324 | dd1fdff1-46f3-4350-a1c7-44d8f0351117 | claude-gw-tier1a[1m] tokens_in: short of the total by over 3%; claude-gw-tier1b tokens_in: short of the total by over 3%; claude-sonnet-5-6 tokens_in: short of the total by over 3% |
| TASK-WF-issueSummaryR1-20261226-022025 | 1ce7e2da-2288-43e8-b594-6891d42e0fd6 | claude-fable-5-2 tokens_cache_read: short of the total by over 3%; claude-fable-5-2 tokens_out: short of the total by over 3% |
| TASK-WF-issueSummaryR2-20261226-224547 | caac578f-0edc-4f35-b882-42c4dface9e6 | claude-fable-5-2 tokens_out: short of the total by over 3% |
| TASK-WF-issueSummaryVari-20261226-143157 | 82cc6871-2514-4fc5-8b7d-430be8932486 | claude-fable-5-2 tokens_in: short of the total by over 3%; claude-fable-5-2 tokens_out: short of the total by over 3%; claude-gw-tier1a[1m] tokens_in: short of the total by over 3%; claude-gw-tier1b tokens_in: short of the total by over 3%; claude-gw-tier1b[1m] tokens_in: short of the total by over 3% |
| TASK-WF-remediationSourc-20261225-150430 | cf9b63f8-dfa2-45da-a3e8-b555f6cace67 | claude-fable-5-2 tokens_in: short of the total by over 3%; claude-fable-5-2 tokens_out: short of the total by over 3%; claude-gw-tier1b tokens_in: short of the total by over 3% |

## Every line of every pass rule

### The issue's 1% line for the recorder (issue-body.md:48), replaced by the 3% rule

> Recorder: the sum per task is within 1% of the session total in all 12 packages.

Measured, two ways: package total within 1% in 5 of 12 (cached reads are 95% of all tokens and dominate that sum); worst single model and token kind within 1% in 0 of 12, the largest such shortfall being 28.57%.

### The frozen recorder rule (pass-rule.md)

| Line | Outcome | Value |
|---|---|---|
| Each session is checked on its own, per requested model name and per token kind (new input, cached read, cache write, output). | applied | FAIL: 12 of 12 sessions failed |
| - R: the `main_plus_helpers` figure of the recorder's `totals_check` row. | applied | FAIL: 12 of 12 sessions failed |
| - T: the `total` figure of the same row, the client's last running total in the main file. | applied | FAIL: 12 of 12 sessions failed |
| - F: the saved-reply sum of `expcost/savedsum.py`, which shares no code with the recorder. The last line of a reply id in a file counts. An id in several files counts once, as the copy whose four counts are all at least as large; when no copy is, or the copies name different models, the file set is refused. Lines of model `<synthetic>` are not replies. | applied | FAIL: 12 of 12 sessions failed |
| The session **fails** when, for any model and token kind, R differs from F, or R is above T, or `(T - R) * 100 > 3 * T` in whole numbers. A missing figure is 0, so a model with a non-zero count only in T, R or F fails. It also fails when either sum refuses a file, or when a count of the last running total is not a whole number of 0 or more. A session whose main file can be read and holds no running total is **not-checked**. Otherwise it **passes**. | applied | FAIL: 12 of 12 sessions failed |
| Command, from the experiment folder: `uv run python -m expcost.recorderrule <session file> ...`. | applied | FAIL: 12 of 12 sessions failed |

### The quoted lines of pass-rules.md

| Source | Line | Outcome | Reason or value |
|---|---|---|---|
| issue-body.md:41 | - Cases: Stage 1: 12 finished packages from `.dev/tasks/done/`. Stage 2, cuts 1 to 3: 8 small tasks with hidden checks, 3 repeats each, so 24 pairs per cut. Stage 2, cuts 4 and 5: 3 repeats of two worktrees running tests at the same time. | partly measured | the 12 finished packages were measured; no stage 2 pair was run |
| issue-body.md:42 | - What is compared: A is today's setup, run in the same period. B is the same setup with exactly one cut. Cuts are never combined in this experiment. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| issue-body.md:43 | - What is measured: Tokens in and out, wall time, hidden checks passed, questions asked to a person, and the difference between the recorder's sum and the session's own total. | partly measured | tokens, time and the recorder's difference were measured; hidden checks and questions belong to the savings, which were not run |
| issue-body.md:44 | - Freeze first: the analysis plan, cases, arms, scorer and pass rule are saved with a hash before the first scored run. If any of them must change afterwards, the scored runs are done again; old results are never rescored. | applied | the recorder rule, its code and its inputs were hashed before the one score (see the hash check); no saving had cases, arms or a scorer |
| issue-body.md:49 | - Cuts 1 to 3, each on its own: the median saving in tokens is at least 15%, B is cheaper in at least 17 of 24 pairs (a result this good comes up by luck about 3 times in 100), and B passes no fewer hidden checks and asks no extra question. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| issue-body.md:52 | **If it fails.** A cut that misses its rule is not adopted. If the recorder misses its rule, the cuts are not tested. The findings are kept. | applied | the recorder missed its rule, the savings were not tested, the findings are kept |
| parts/03-paired-runner.md:14 | 2. The token pass rule in the scorer: median saving of at least 15%, side B cheaper in at least 17 of 24 pairs, no fewer hidden checks passed in total, no extra question. Paid runs stop early only when a PASS has become impossible (8 pairs not cheaper, or 13 pairs saving under 15%), so stopping can never change a verdict. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/03-paired-runner.md:15 | 3. The rules for bad runs: only a model-service error or a missing total voids a run, with at most two reruns. A pair where the saving did not take effect, a pair left unfinished, or a pair where side B passes fewer hidden checks or asks a question side A did not, counts as not cheaper. A setup failure gives "not run" with the reason. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/03-paired-runner.md:16 | 4. A frozen list of which answering models are allowed for each requested model. A reply from any other model voids the run. Sonnet 5.6 runs main sessions; no Opus 5.6, no GLM 5.4. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/03-paired-runner.md:18 | The cost of a paid run is the client's own total for that run, so calls that leave no reply line are still counted. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/05-cut1-state-file.md:5 | Background: when a conversation gets long, the client summarises it ("compaction") and detail is lost, so the model may redo work. The idea under test: keep a very short state file (goal, phase, next step, last three attempts) and print it back right after the summary. This part tests whether that saves tokens. "Side A" is today's setup; "side B" adds only the state file. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/05-cut1-state-file.md:7 | What each answer does: Go: one trial pair, then the scored runs, then a PASS or FAIL for this saving. No go: this saving is reported as "not run". | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/05-cut1-state-file.md:14 | 2. One trial pair on the pilot task. It shows a summary is really forced on both sides, that side B's file is printed after it, and it sizes the scored set (tokens and minutes per run) for the coordinator. The trial also states which total is read for a run made of stage 1, the summarise command and stage 2, and proves it equals the sum of the three steps. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/05-cut1-state-file.md:15 | 3. The freeze of this saving's files, then the scored runs: 8 tasks, up to 3 repeats, side A and side B interleaved, each saving with its own side A. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/05-cut1-state-file.md:18 | Both sides are summarised at the same fixed step, exactly once per run. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/05-cut1-state-file.md:22 | Median token saving of at least 15%, side B cheaper in at least 17 of 24 pairs, no fewer hidden checks passed in total, no extra question. Raw tokens decide (the four kinds added). Runs stop early only when a PASS is impossible. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/05-cut1-state-file.md:26 | - Exactly one summary mark in every scored run; a pair where either side has none counts as not cheaper. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/05-cut1-state-file.md:27 | - Side B's state file is printed after the summary in every side B run. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/05-cut1-state-file.md:28 | - If the trial cannot force a summary, the saving is "not run" with the reason, never FAIL. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/05-cut1-state-file.md:29 | - Every line of the pass rule is measured and reported; hashes still match after the runs. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/05-cut1-state-file.md:35 | - A total that misses one of the three steps is rejected. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/06-cut2-model-by-step.md:5 | Background: today helper steps mostly run on the same large model as the main session. The idea under test: send simple lookups to a small model (Haiku) and keep writing and review on Sonnet 5.6, and note which model really answered each step. "Side A" is today's routing; "side B" adds only the routing map. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/06-cut2-model-by-step.md:7 | What each answer does: Go: one trial pair, then the scored runs, then a PASS or FAIL for this saving. No go: this saving is reported as "not run". | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/06-cut2-model-by-step.md:13 | 1. A frozen map of which kind of helper step goes to which model, a frozen price table, and a frozen list of allowed answering models per requested model. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/06-cut2-model-by-step.md:15 | 3. The freeze, then the scored runs: 8 tasks, up to 3 repeats, interleaved, with this saving's own side A. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/06-cut2-model-by-step.md:18 | No Opus 5.6 and no GLM 5.4 anywhere; never two large models in one test. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/06-cut2-model-by-step.md:22 | "The issue's rule is a median saving in tokens. For this saving, may the deciding figure be tokens weighted by each model's list price, with raw tokens reported beside it?" Yes: the weighted figure decides. No or no answer: raw tokens decide, as for the other two token savings. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/06-cut2-model-by-step.md:26 | Median saving of at least 15%, side B cheaper in at least 17 of 24 pairs, no fewer hidden checks passed in total, no extra question. Runs stop early only when a PASS is impossible. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/06-cut2-model-by-step.md:30 | - Every side B run is checked for a small-model helper reply; a run without one counts its pair as not cheaper. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/06-cut2-model-by-step.md:31 | - A reply from a model outside the allowed list voids the run (at most two reruns). | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/06-cut2-model-by-step.md:32 | - A call with no reply line is priced by the model that was asked for, and is listed. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/06-cut2-model-by-step.md:33 | - Every line of the pass rule is measured and reported; hashes still match after the runs. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/07-cut3-short-page.md:5 | Background: every session starts by loading the instruction files (the `CLAUDE.md` files and everything they pull in) and the memory index. That text is paid for again and again. The idea under test: replace it with one short page of at most 8,000 bytes that may point to the long text. "Side A" loads today's text; "side B" loads only the short page. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/07-cut3-short-page.md:7 | What each answer does: Go: one trial pair, then the scored runs, then a PASS or FAIL for this saving. No go: this saving is reported as "not run". | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/07-cut3-short-page.md:9 | Risks: a short page can drop a rule that matters. Each task therefore has a hidden check for a rule found only in the long text, and dropped rules are listed. A PASS adopts nothing: the live instruction files do not change. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/07-cut3-short-page.md:13 | 1. The short page, written by a separate session that has seen neither the tasks nor the hidden checks. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/07-cut3-short-page.md:15 | 3. The freeze, then the scored runs: 8 tasks, up to 3 repeats, interleaved, with this saving's own side A. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/07-cut3-short-page.md:18 | Only the instruction files, what they pull in, and the memory index are replaced. The output style, skills, tools and hooks stay the same on both sides. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/07-cut3-short-page.md:22 | Median token saving of at least 15%, side B cheaper in at least 17 of 24 pairs, no fewer hidden checks passed in total, no extra question. Raw tokens decide. Runs stop early only when a PASS is impossible. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/07-cut3-short-page.md:26 | - The page is at most 8,000 bytes. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/07-cut3-short-page.md:27 | - The trial's list of loaded files shows the two sides differ only in the instruction files and the memory index. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/07-cut3-short-page.md:28 | - A side B run that loads both the page and the replaced text is flagged and its pair counts as not cheaper. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/07-cut3-short-page.md:29 | - Every line of the pass rule is measured and reported; hashes still match after the runs. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| issue-body.md:41 | - Cases: Stage 1: 12 finished packages from `.dev/tasks/done/`. Stage 2, cuts 1 to 3: 8 small tasks with hidden checks, 3 repeats each, so 24 pairs per cut. Stage 2, cuts 4 and 5: 3 repeats of two worktrees running tests at the same time. | partly measured | the 12 finished packages were measured; no stage 2 pair was run |
| issue-body.md:42 | - What is compared: A is today's setup, run in the same period. B is the same setup with exactly one cut. Cuts are never combined in this experiment. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| issue-body.md:50 | - Cuts 4 and 5, each on its own: at least 20% less time to a finished result, with the same test outcomes in every repeat. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| issue-body.md:52 | **If it fails.** A cut that misses its rule is not adopted. If the recorder misses its rule, the cuts are not tested. The findings are kept. | applied | the recorder missed its rule, the savings were not tested, the findings are kept |
| parts/08-cut4-cheap-checks.md:5 | Background: the full test run takes many minutes and often fails on something a quick check would have caught (a style fault, files out of step, a test that cannot even be collected). The idea under test: run a cheap job of at most 60 seconds first and start the full tests only if it passes. This saving is about time, not tokens, and needs no model call. "Side A" is the full run straight away; "side B" runs the cheap job first. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/08-cut4-cheap-checks.md:7 | What each answer does: Go: the cheap job is built, the measurements are taken and the saving gets a PASS or FAIL. No go: this saving is reported as "not run". | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/08-cut4-cheap-checks.md:13 | 1. The cheap job: the style check, the check that source and local copies agree, and test collection, at most 60 seconds in total. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/08-cut4-cheap-checks.md:14 | 2. Four measured numbers: the share of complete full test runs that failed in saved sessions (leaving out tests written to fail first, unrelated and flaky failures, and naming what was left out); the share of really broken changes the cheap job catches, on 10 to 20 changes that failed the hosted test job on `IronbellyOrg/IronClaude`, newest first; the time of the cheap job; the time of the full run. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/08-cut4-cheap-checks.md:15 | 3. Three timed repeats with two worktrees at once, each on three changes: one clean, one broken, and one with both a fault the cheap job catches and a fault only the tests catch. Both sides run to a finished result. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/08-cut4-cheap-checks.md:18 | With fewer than 10 real failures, a fixed balanced set is used instead (three clean and three broken changes), and the result says this is not the normal failure rate. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/08-cut4-cheap-checks.md:22 | At least 20% less time to a finished result, taken as the median of the three repeats, with the same test outcomes in every repeat. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/08-cut4-cheap-checks.md:26 | - The local copies are built in each worktree before any timing. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/08-cut4-cheap-checks.md:27 | - The cheap job never takes more than 60 seconds; a longer one is flagged. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/08-cut4-cheap-checks.md:28 | - When the measured shares already make 20% impossible, the result says FAIL follows before timing more. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/08-cut4-cheap-checks.md:29 | - No other full test run is on the machine during a timed run; each timed run starts only on the coordinator's word. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:5 | Background: the issue reports that two worktrees that each used every processor core finished zero tests in 21 minutes. The idea under test: one limit shared by all worktrees, so test runs together never use more than the machine has (28 cores). This saving is about time and needs no model call. "Side A" is two test runs at once without the limit; "side B" is the same two runs under the limit. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:7 | What each answer does: Go: the limit is built, the timed runs are taken and the saving gets a PASS or FAIL. No go: this saving is reported as "not run". | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:13 | 1. A small wrapper that takes one of two lock files before a test run starts (each stands for 14 test processes) and frees it when the run ends or is killed. The parallel test plugin is added for the run only; the project's dependency list does not change. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:14 | 2. Three timed repeats per side with two worktrees at once. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:15 | 3. Two reference timings that do not decide: today's one-process command in both worktrees at once, and one lone run with and without the limit. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:20 | "For the shared test limit, may side A be two parallel test runs at once without a limit, instead of today's one-process command?" Yes: the comparison above is used, and a PASS claims only "a limit helps when test runs are parallel". No or no answer: side A stays today's command in both worktrees, side B is that command under the limit, and the likely FAIL is accepted. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:24 | At least 20% less time until both runs finish, taken as the median of the three repeats, with the same outcome for every test in every repeat. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:28 | - Under the limit there are never more than 28 test processes. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:29 | - A killed run frees its share. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:30 | - The local copies are built in each worktree before timing; the one test that rewrites files runs alone, outside the parallel runs. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:31 | - The result says that with two runs and two shares no scored run had to wait. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| parts/09-cut5-test-limit.md:32 | - No other full test run is on the machine during a timed run; each timed run starts only on the coordinator's word. | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| owner answer | A8 - part 06 -list price decides | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |
| owner answer | Part 09 - baseline is too parallel test runs without a limit | not run | the recorder missed its rule, so the savings were not tested (issue-body.md:52) |

## The issue's five acceptance criteria

| Criterion | Outcome | Reason |
|---|---|---|
| The analysis plan, the cases, the arms, the scorer and the pass rule are written and hashed before the first scored run, and the saved hash still matches after the last one. | not met | the plan files, the recorder rule, code and inputs were hashed before the score and still match; no cases, arms or scorer were written for the savings |
| A result file gives every number per case and per arm, the spread, tokens in and out, wall time, and every run that failed or was left out, with the reason. | met | for the recorder, the only part run: every case, its tokens and time, the spread and every left-out run with its reason; no arm was run |
| The result ends in one word for each part tested, PASS or FAIL, taken from the pass rule above, and nothing in the live workflow has changed. | met | the recorder is FAIL, each saving is not run, and nothing in the live workflow changed |
| Every line of the pass rule above is measured and reported, whether it was met or not. | not met | every line is listed below, but the savings' lines were not measured because nothing was run |
| The runner's own tests pass: `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q`. | met | the saved test summary says the tests passed |

## Hash check

Both freeze records were checked when this file was built: 26 named files, `walk.json` and 776 copies, and every saved hash still matches. sha256 of the verdict file, which was written after the freeze: 99a60600a981540203d605fc4ab5dc04d91bf1eb109c2837c5991535f8ee2fcc.

## Limits

- Small tasks may misstate savings on long work. Does not apply: no saving was run.
- 24 pairs come from only 8 tasks. Does not apply: no pair was run.
- The cheap-check shares come from two different places. Does not apply: saving 4 was not run.
- What side A of the shared test limit was. Does not apply: saving 5 was not run.
- The rule replaces the issue's 1% with 3%. No named cause sets that figure; it comes from three sessions of one folder, where the largest shortfall was 2.04%.
- Both sums read the same saved files. A reply missing from those files is caught only when it takes the shortfall above 3%, so the part's check "Removing one reply from a test file makes the check fail" holds only when the removal takes a session past 3%. A recorder that loses a small call still passes if the saved-reply sum loses it too.
- A clash between two files over one reply id is refused with the id and no line; the file names are given when the recorder's reader refuses it, not when only the saved-reply sum does.
- A session with no running total is not-checked even if a helper file or a reply line in it would be refused. A main file with a line that is not valid JSON, is not a record of a known type, or is a running total without its counts fails instead.
- A session file that cannot be opened stops the command with an error; it never gives a pass.
- 11 of the 12 packages are issue summaries, so the cases are not a mix of kinds of work.
- 41 packages were rejected as `recent`. Three of them were checked afterwards (walk.md:32); the other 38 were never checked.
- Why the saved files fall short of the client's total was looked into on three earlier sessions only (exploration.md of `TASK-WF-exploreRecorderG-20261227-070122`): every gap found there stayed unexplained. It was not examined on these 12 packages.

## Kept out of git

- `walk.json`, sha256 343dea3385dc0d194a3277c673747556af9ef72c7d43bdc7c24f4949500a5d7f.
- 776 copied session files; the walk package's `freeze.md` lists each one's sha256, and that file's sha256 is b96f2cc3920f22fc5fd4eb70590efaa531f13da1a02fea68ea598dc9e2c07ff4.
- `.dev/issues/1666/issue-body.md`, sha256 53b8e4578940d93772f23a1b31efbe86e206601342c5f4278de4d9013e8f3ae1.
- `.dev/issues/1666/parts/01-session-reader.md`, sha256 6057461db36e48d40621aadb8421fec738017a1732c798602f65d7b27eb02053.
- `.dev/issues/1666/parts/02-recorder-check.md`, sha256 98e4d862e0e1ba802564b2bdafa05d2a9774b85be4d530dd5223ab660d67da3f.
- `.dev/issues/1666/parts/03-paired-runner.md`, sha256 e0e7da97af9b947c2df22abb6d77d231af67604d671994db2189ae057cc4918a.
- `.dev/issues/1666/parts/04-task-set.md`, sha256 2008541290dac19a85488d506c362833dbe2158eb4f4f60bd9dccbbc02eb3438.
- `.dev/issues/1666/parts/05-cut1-state-file.md`, sha256 15aeeed3c9fd31e408cc9ad450b78af03395673588efe80309937ccfe11db8dd.
- `.dev/issues/1666/parts/06-cut2-model-by-step.md`, sha256 f61a05dbf3a8743b6d89a09bbaf3fc956e2ca582c32604bab55ddf1659c74abe.
- `.dev/issues/1666/parts/07-cut3-short-page.md`, sha256 e3fc3205399c5301f740b7377ba741bf4f3e749aadb0c180f3685f597aecef95.
- `.dev/issues/1666/parts/08-cut4-cheap-checks.md`, sha256 40a87e140fc26451513edf086bbf0aed472af3be82f99c31ff4e6d9f8371ae79.
- `.dev/issues/1666/parts/09-cut5-test-limit.md`, sha256 f37fc5a757a854350c867e455201ef65b6c4b151db85124dbdbfccfad7d8b390.
- `.dev/issues/1666/parts/10-result.md`, sha256 9664f85ba993b068c8ecebadeb620070d327a0c0a51db8da10eb31106bcb4b09.
- No saved log of the two studies is over 1000 lines.
