# Debate round 2: advocate for V1 (opus, architect)

"T" is the moment of the past claim. A "hold" is an answer of "needs a look" or "unknown". Section numbers refer to the variant named beside them.

## Response to criticisms
**From V2**

1. **"Unknown" from lost history on a good start is free. Conceded, and my round 1 exception goes too.** V1 line 3 counts only stops and line 4 leaves these cases out, so neither line sees them. The clean fix is V2's: a lost file list gives "needs a look", because the file check can never give more than that. Every "unknown" that remains then counts as a refusal on a good start, with no exception.
2. **Files read from local git lose abandoned pull requests. Conceded.** V1 section 2.5 calls such files lost at once. GitHub should be the source.
3. **Two collection rounds mean two waits. Disputed.** V1's second round (deliverable 6) runs beside the decision function and the scorer, so its wait need not hold up the coding. If the early stop fires, the second round never happens. V3's advocate also prefers this order.
4. **The state record and check list are extra. Partly conceded.** A fixed input format is needed in any case: V2's D5 also fixes "the input and answer format" in the plan. The format version number can go.
5. **Three repeat runs of a function with no randomness. Conceded.** See C-015.

**From V3**

1. **Commit dates do not prove when a commit reached the branch. True, but the harm is limited.** In V1 a commit's files feed only the file check, which gives a hold and never a catch. A late upload therefore cannot help side B pass. It can cause a false hold on a good start, which the one-quarter limit counts. The result should state this limit. Requiring proof of each branch head would turn many cases into "unknown" to guard against an error that earns nothing.
2. **A branch name alone does not prove cover. Partly conceded.** V1 section 2.4 says that one issue can need several pull requests, but uses that only for merged ones. The two cases differ: after a merge the remaining work is free to take, while an open branch for the same issue means somebody is probably still on it. Asking for a dated mention as well would miss pull requests that never write the issue number. The result should list every good start refused on a branch name alone.
3. **The one-quarter limit is a judgement. True, and V1 says so.** V3's alternative is also a judgement: it applies the limit of one refusal to a mere request to look. V1 section 2.3 explains that two pieces of work can share a file and both be needed. The owner must approve the number before the freeze.
4. **Holds from lost history are left out of the limit. Still right, with a condition.** They come from the replay and not from the script. Their count must stand beside the verdict, as I said in round 1.
5. **Label question 1 can hide duplicated work behind a partial delivery. True and deliberate.** It can only take catches away from side B or add refusals, so it never flatters the script. The result should list good starts where another pull request covering the issue was open at T.

## Updated assessment of V2 and V3
**V2 is stronger than I judged in round 1.** Its advocate accepted V1's claim time, merged-cover rule, label order, limit on holds, cap of 30 wasted cases and treatment of edited text. That removes four of my five criticisms, in whole or in most part. What V2 then offers is a smaller shape for the same rules: three code files, numbers in the plan and the scorer, and GitHub as the source of files.

One criticism remains: V2 section 2.5 distrusts the whole file list of any pull request force-pushed after T, even when commits dated before T still exist. V1's narrower test (lost only when no such commit remains) keeps more evidence.

**V3 is less severe than I judged, but still too strict in two places.** Its advocate gave up treating an issue with no named file as "unknown", gave up credit for holds, and accepted small model readers. That weakens my claim that V3 is close to a guaranteed FAIL. Two problems stand:

- "Needs a look" still spends the single allowed refusal, and shared source files are not excluded. Two good issues that share a busy file with an open pull request are enough to fail.
- Its proof of the past branch head (decision 5) may often be missing: its own risk list says "Historical gaps can dominate the result".

V3 is right that V2's freeze list (section 5) leaves out the test files. Its scorer tests on the exact limits and its test on reordered input remain the best of the three.

## New evidence
These points come from rereading the variants and from reasoning. Nothing was run or measured.

1. **V1's own text fails its own path rule.** V1 section 2.3 names `refs/claim.md`, a shortened path. Section 2.2 says "shortened paths do not count". An issue written the same way would be treated as naming no file. V2's ending match would find it.
2. **V1's path rule misses new files.** It requires the file to exist on `integration` at T. If an issue asks for a new file and an open pull request is already adding it, V1 ignores the match, although that is a strong sign of duplicated work.
3. **V1 contradicts itself on the numbers file.** Section 2.8 promises "no settings file", yet `pass_rule.json` is close to one.
4. **Merge commits are a gap in V1 and V2.** Both take a pull request's files from its dated commits. If a branch merged `integration` into itself, the file list of that merge commit can include everything brought in, which would cause false holds. The collector should skip commits with more than one parent, with a made-up example as its test. How GitHub lists files for such commits is not verified here.

## Split points
| Point | Best approach now | Reason, and what the merged spec should say |
|---|---|---|
| C-002 (which issue paths count) | V2 | Moved from V1. It finds shortened paths and new files, and a wrong match costs only a hold. **Spec:** "A path counts when it contains a slash, and it matches a changed file that equals it or ends with a slash followed by it; a trailing line number is removed first, and absolute paths, `..`, wildcards and web addresses are ignored." |
| C-005 (a case whose past cannot be rebuilt) | V2 | Moved from V1. Once V2 drops its edited-text exclusion, as its advocate agreed, it keeps the hard cases like V1 but does not let a lost file list become a refusal. **Spec:** "A case leaves the set only when its issue or timeline could not be read; a pull request with no commit left from before the claim gives 'needs a look', any other lost fact gives 'unknown', neither earns a catch, and no case is swapped for an easier one." |
| C-012 (freeze stages) | V2 | Moved from V1. Its first mark comes before any data is collected, while V1 only requires it before labelling, and it commits the manifest's own hash, which does the job of V3's separate root hash. **Spec:** "The plan's hash is recorded before any collection; the full manifest, including every test file and the list of raw evidence hashes, is committed with its own hash before the scored run and checked before and after it." |
| C-015 (repeat runs) | V3 | Moved from V1. Repeating identical input to a pure function proves little; changing the row order can expose a real fault. **Spec:** "The scored run evaluates each case once, a test shows that reordering the input rows changes no answer, and spread is reported across the 60 cases." |
| C-016 (where the pass numbers live) | V2 | Moved from V1. A few fixed numbers do not need their own file, and tests on the exact limits catch any drift. **Spec:** "The pass numbers are written in `plan.md` and once as named constants in `score.py`, and V3's tests on the exact limits check them." |
| C-017 (early stop output) | V1 | Unchanged. It names the deliverables that close and holds back the scorer, which V2's advocate admits V2 does not. V3's FAIL for more than 60 wasted starts is not needed with the cap of 30. **Spec:** "With fewer than 6 wasted starts, the plan, labels and claim list are hashed, the result files give the counts, say whether waste was too rare or not measurable, state that the full replay never ran, mark the other lines 'not measured: stopped early' and end in FAIL, and the later deliverables are closed." |
| A-001 (files of pull requests closed without a merge) | V2 | Moved from V1. It reads dated commit file lists from GitHub and does not depend on local git holding unmerged commits. **Spec:** "Files come from each pull request's dated commits on GitHub; the collector is first tried on at least 3 pull requests closed without a merge, and a list that cannot be read is counted and gives 'needs a look', never an empty list." |

## Changed positions on other points
- **S-003 (code files): V2, was V1.** With the pass numbers in the plan and the scorer, the layout is V2's three files: `collect.py`, `preflight.py` and `score.py`.

X-001 ("unknown" on a good start) stays with V2, but I withdraw my round 1 exception for lost history. All my other picks are unchanged.
