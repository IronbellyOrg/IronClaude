start=dd6ab5a05315536801eccd76fabbca078f5cec59 tree=b1fd8b97c90e8521c31d5f47b81b96644cff0e5a
T7.AC1 unmet docs/designs/sc-iteration-clickup.md:493 findings F1.1
T7.AC2 met docs/designs/sc-iteration-clickup.md:499
T7.AC3 met docs/designs/sc-iteration-clickup.md:176
T7.AC4 met docs/designs/sc-iteration-clickup.md:1062
T7.AC5 met tests/skills/test_iteration_clickup_protocol.py:342
F1.1 sev=blocking trigger=B1 ac=T7.AC1 at=docs/designs/sc-iteration-clickup.md:493 anchor="the text of the page at the rows 493, 817, 819, 821 and 864 to 866 no longer disagrees with itself on S9" chk=y,n,n,n family=s9-stop-contradiction fix=in the last cell of the S9 row (page 493, copy 495) replace the leading "none;" with the S9 stops and keep the finding and page-cap text, in both files covers="no longer disagrees with itself on S9" first=start origin=inherited: row 493 is in $start; the covers quote is byte-present in the AC, so the inherited cap does not apply. The contradiction came from this task's removal of "in S9 a note only" from rows 865 and 866.
F1.1 resolved
