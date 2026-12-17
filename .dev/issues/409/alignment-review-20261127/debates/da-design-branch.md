# Decision DA: what happens to branch `docs/409-orca-dashboard-designs`

## Verified facts (read-only, 2026-11-27)
- Branch head is 495eb96d1 (2026-11-06). It is 368 commits behind `origin/integration` and 1 ahead. No pull request exists (`gh pr list --head ... --state all` returned `[]`). Not protected.
- The branch is a stale whole-repo snapshot (14,019 files, about 294 MB). Its one unique commit touches only 406 files under `.dev/design/orca-observer-20261106/` and 34 under `.dev/issues/409/`.
- All 440 of those files are byte-identical on `origin/integration` (blob comparison: 406 design files identical, 34 of 34 issue files present and equal). The 14,438,526-byte ZIP (`.dev/issues/409/orca-observer-design-package.zip`) has the same blob id on both. So "not merged" is true by history only. The content is already on integration.
- Licence notes: PLAN.md line 18 says otel-tui and bashtop are Apache-2.0, Dolphie is GPLv3, and no implementation or assets are copied. README.md line 48 says no TUIBBS-scp code or third-party screenshot is copied. No font files found on the branch (only the repo LICENSE and NOTICE). Public-repo risk from the package is therefore low (not audited file by file: UNVERIFIED for the 20 study images).
- Links to the branch: the issue 409 body (lines 5, 25, 125 of the saved copy) points at the branch URL for PREVIEWS.md and the ZIP. About 10 analysis notes on integration also name the branch or commit 495eb96d1 as "unmerged".

## Positions
- **A, merge by PR (advocate Ana):** one clean story. Weakness: there is nothing to merge. A PR from this branch would show a 45,000-file diff against integration (it is 368 commits behind), and it would run all review bots on a deletion storm.
- **B, keep as permanent reference plus tag (Ben):** safest for old links. Weakness: it preserves a duplicate of 294 MB that already lives on integration, and leaves a misleading "unmerged" signal in a public repo.
- **C, merge only small parts (Cy):** moot, the parts are already there. Moving the ZIP to a release asset would only help repo size, and it is not asked for.
- **D, tag then delete (Dee):** a tag of 495eb96d1 still pins the whole 294 MB snapshot, so it saves nothing and keeps the confusion.
- **E, leave until release 1.6 (Eli):** costs nothing today, but the issue links stay pointed at a branch whose only value is a copy.
- **F (new), repoint then delete (Fay):** change the links to integration paths, then delete the redundant branch.

## Round 1 and 2 (short)
- Ana vs all: a PR is impossible in practice (see above). Ana concedes.
- Ben vs Fay: "deleting breaks the 3 issue links". Fay: that is why the repoint comes first; the 10 analysis notes also give the commit id, and the same files exist on integration, so nothing is lost.
- Dee vs Ben: a tag keeps the history. Fay: the history is only needed to see the old snapshot, and integration already holds the same bytes; the old commit stays reachable by id for a while anyway, and no one needs it.
- Eli vs Fay: waiting is harmless. Fay: the link fix is a one-line edit to the issue body, and every day of delay lets new notes repeat the false "unmerged" claim.

## Verdict
**F: repoint the issue links to the integration paths, then (with the owner's go) delete the branch. Confidence 85%.**
Why it wins: the premise of the question (the package is unmerged) is wrong for the content. Merging, tagging and archiving all solve a problem that does not exist. Runner-up B got right that old links must not break. Flip evidence: a file on the branch that differs from integration (none found), or an owner wish to keep a named snapshot, which would make B (branch plus tag) correct.

## What it means
(a) **Issue 409 text:** replace the three branch links with `https://github.com/IronbellyOrg/IronClaude/blob/integration/.dev/design/orca-observer-20261106/PREVIEWS.md` and the same for the ZIP. Replace the open item "decide whether the branch gets a PR" with "resolved: the package is already on integration; branch removed". No acceptance criterion changes.
(b) **Other issues:** #727 (review 2 to 4 more screens for release 1.6) reads the designs from `.dev/design/orca-observer-20261106/` on integration, unchanged. #706, #726, #604, #339, #534, #423, #716, #717, #718 and Coder#477 are not touched.
(c) **Wider context:** about 10 analysis notes under `.dev/analysis` and `.dev/brainstorms` on integration call the package unmerged. They are history and need no edit. Also, the owner's main checkout sits on this branch; deleting the remote branch does not touch that checkout, but it should be moved off first.
(d) **Next action:** an agent edits the issue body (only after the owner says yes to the edit). Then the owner says yes or no to deleting the remote branch. Yes: the branch is deleted and the 440 files stay on integration. No: the branch stays as a harmless duplicate. Nothing is deleted without that answer.
