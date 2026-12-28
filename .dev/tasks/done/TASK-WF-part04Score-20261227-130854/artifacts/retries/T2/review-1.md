8d1f6c2cec5201ea18a595357c5cd06615d20ca5 9b53c245def3b387964409800b291ca26225bdce
| T2.AC1 (each value is read from the text) | met | `tests/test_result.py:49`, `:65`, `:75`, `:82`, `:86`, `:92` |
| T2.AC2 (a catch labelled "no" counts by place only) | met | `tests/test_result.py:98` |
| T2.AC3 (one failed run and one left-out case) | met | `tests/test_result.py:107`, `ftd/result.py:44` |
| T2.AC4 (the three scores differ where they should) | met | `tests/test_result.py:75`, `:82`, `:86` |
| T2.AC5 (a left-out case shows its cost, totals exclude it) | met | `tests/test_result.py:124`, `ftd/result.py:95` |
| T2.AC6 (failing and passing runs are saved) | met | `T2.AC6@artifacts/t2-red.md:2`, `T2.AC6@artifacts/t2-green.md:8` |

F1.1 sev=blocking trigger=B4 ac=scope at=ftd/result.py:102 anchor="No count is computed in two places." chk=n,n,n,y family=duplicate-count fix=derive the stand-in column from numbers already held (the method's total minus its known tokens in and out), or have `ftd/robustness.py` return the per-method stand-in sum and read it here covers="No count is computed in two places." first=A1 origin=new: the per-method stand-in token sum is written again here, and the same expression already builds the token totals at `ftd/robustness.py:226`. Both give the same number today.
F1.2 sev=note trigger=none ac=T2.AC1 at=tests/test_result.py:49 anchor=tests/test_result.py:51 chk=n,n,n,n family=test-layout fix=none needed first=A1 origin=new: the header is asserted inside the per-run test, although the criterion says "one test per item".
F1.3 sev=note trigger=none ac=scope at=ftd/result.py:96 anchor=ftd/robustness.py:36 chk=n,n,n,n family=integrity-form fix=handle the failed-check case when Task 3 adds that form first=A1 origin=new: after a failed check record, `render` cannot build its totals.
