e982a1d32745e07809424255aa605be1b9395bf4
reviewed-tree=887b2c9f3dabf201c6c27379adf05cd62a22c073
attempt=A1 review=r1-1 (the supplied diff showed scripts/release_prep.py as deleted because an untracked file is not in the index; the reviewer read the live file; the diff helper is fixed before the A2 review)

AC marks (reviewer, abbreviated to the marks and citations):
T2.AC1 met @scripts/release_prep.py:143-160,246-293,311-373,411-431
T2.AC2 met @scripts/release_prep.py:263-282,433-436
T2.AC3 met @scripts/release_prep.py:318-324,433-435
T2.AC4 unmet @scripts/release_prep.py:305 (F1.1)
T2.AC5 met @scripts/release_prep.py:376-398,454-455

F1.1 sev=blocking trigger=B1 ac=T2.AC4 at=scripts/release_prep.py:305 anchor="a tracked change to a file outside the five prep paths does" chk=y,n,n,n family=dirty-scope fix=drop the .dev/tasks clause from the exemption in _dirty first=start origin=new: _dirty skips every .dev/tasks path, tracked or not; status "A  .dev/tasks/x/y.md" gave PROPOSED instead of REFUSED dirty.
F1.2 sev=blocking trigger=B4 ac=scope at=scripts/release_prep.py:411-431 anchor="Every word carries `version=` and `base=<development branch name read at run time>`" chk=n,n,n,y family=base-field fix=pass base in the tag_list_failed, not_above, tag_exists, origin and bad_version refusals first=start origin=new: those refusals print no base= although the base is known.
F1.3 sev=note trigger=none ac=T2.AC5 at=scripts/release_prep.py:455 anchor=none chk=n,n,n,n family=proposal-text fix=none first=start origin=new: the last line names three concrete commands, not the literal X.Y.Z.
F1.4 sev=minor trigger=none ac=scope at=scripts/release_prep.py:301 anchor=none chk=n,n,n,n family=dirty-scope fix=check both paths of a rename first=start origin=new: only the new path of a rename is checked; the two-merged-PR refusal reuses open_prep_pr.
