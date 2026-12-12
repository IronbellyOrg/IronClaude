2a348a3817f1d9d095abc9206efd56084076d289
A1 r1-1 F1.1 note src/superclaude/hooks/scripts/iterplan-worker-guard.sh:28 ac=scope n,y,n,n the header says nothing under EXCLUDED_DIRS is allowed, but those names are used only in the Grep folder scan; a Read of <skill>/data/.git/x would pass (the folders are driver-owned)
A1 r1-1 F1.2 note tests/hooks/test_iterplan_guard_lists.py:467 ac=T10.AC2 n,n,n,n the removal probe entries .kube and .git first match a comment and .git-credentials, so they never remove a real SECRET_DIRS or EXCLUDED_DIRS entry (the whole-block comparison still catches it)
A1 r1-1 F1.3 note src/superclaude/hooks/scripts/iterplan-worker-guard.sh:317 ac=scope n,n,n,n the estimator's depth-3 scan of links to folders is not copied
