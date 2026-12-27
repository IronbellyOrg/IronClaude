# Part 3 of issue 1782: release, post-release and closeout

Request (coordinator, 2026-12-27): "plan and build part 3 of your approved split. Part 2 merged as PR 2041." and "File no follow-up issues; fix medium and high review findings in the same pull request and leave the rest as known notes."

Scope: the release, post-release and closeout skills, the headers of five scripts, and their tests. One pull request against `integration` on `IronbellyOrg/IronClaude`.

## Audit statements

- C-0835: `release.sh wait` has no upper time bound and loops silently on an empty answer.
- C-0836: the merge-back step of `release.sh` does not check that the pull request comes from this repository.
- C-0864: installed skill scripts depend on files and names that exist only in this repository or on this site.
- C-0865: the same helper logic is written out in several scripts and can drift apart.
- C-0854: the same origin-remote parse is written twice in closeout and accepts only three plain URL forms.
- C-0788: a short pull request title makes every verdict and summary sentence be refused (`settle.sh`).
- C-0789: the merger's profile name goes into the posted note without the text checks other free text gets (`settle.sh`).
- C-0850: the usage line of `settle.sh` leaves out the precedent step, and the evidence step computes a value it never uses.
- C-0830: `resolve.py finish` rewrites a manifest that is already complete, against the "never overwritten" statement.

A statement that does not hold on the current code is recorded as `not a defect` with the line that shows it.
