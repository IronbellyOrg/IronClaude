# Review of the owner-directed amendment (package TASK-WF-regenerateSource-20261203-145532)

Verdict: FAIL. One read-only reviewer (sonnet slot) compared the amended plan with the plan before the change. Counts: blocking 1, label_high 0, medium 3, note 3.

finding_counts: {"blocking": 1, "label_high": 0, "medium": 3, "note": 3}

## Blocking finding

- F1 (Task 7, Decision): the private temporary bundle folder is not removed on every path. Task 7 says it is removed "after phase 2 and on every refusal or failure of phase 1 or phase 2", but the work is split into `read_unshared_work` (phase 1, creates the folder and holds the bundle bytes in memory) and `write_unshared_work` (phase 2), and Task 8 calls them at different points. When Task 8's reuse decision returns early without phase 2, or any step between the phases fails (the nested scan, the partial-folder creation, the evidence clone sync, the secret check), the folder is left behind, against the owner's "delete on every path". The acceptance check only covers success, a phase 1 refusal and a failed verify. Fix: `read_unshared_work` owns the folder and removes it in its own finally block before it returns; phase 2 needs no temporary file; add an acceptance check for the early-end paths of Task 8.

## Not repaired (Medium and Note)

- F2 (Medium): the phase 1 text still says "writes nothing" and "all in memory"; reword to "writes nothing into the partial folder or the evidence folder; its only file is the private temporary bundle".
- F3 (Medium): the failed-verify test conflicts with the no-stub rule; say how a failed verify is built for that one test.
- F4 (Medium): the size cap is not stated for the file (check the size before reading) and the temporary folder containment is not stated as a realpath comparison.
- Notes: N1 the registry sentence still says "either registry"; N2 the Task 4 heading says "the two folder registries"; N3 the file read of the bundle is not said to be bytes.
