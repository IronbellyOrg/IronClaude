# Pre-execution review of TASK-WF-part8Source-20261228-194053

Verdict: FAIL (reflect-reviewer). finding_counts: blocking 2, label_high 0, medium 1, note 3.

The reviser repairs F1 and F2 only, in the plan. Where the plan text and source.md "Required behaviour" item 2
differ after the repair, the plan must say that the plan governs.

## F1 Blocking (Safety)

git's `icase` pathspec folds only ASCII letter case. A default macOS disk also treats some other characters as
the same letter (the Kelvin sign U+212A as `k`, the long s U+017F as `s`), so a tracked name written with them is
opened under the normal name and git reports nothing tracked. Correction: run `git -C <root> ls-files -z` with no
name filter, decode with `os.fsdecode`, and compare in Python after `unicodedata.normalize("NFD", name).casefold()`
on both sides: a tracked entry equal to the candidate's path under the root, or lying under it (starting with that
path plus `/`; every entry when the candidate is the root), gives false. Add a test where the tracked file name
holds U+212A and the helper returns false.

## F2 Blocking (Decision)

A linked folder is itself a candidate, and as written it is also asked about as a root, which lists every tracked
file of the repository it leads to, so a person's own untracked link to another repository's top folder is refused.
Correction: a candidate is itself a root only when it is a real folder, not a symbolic link; a link's roots are its
parents only (the resolved path already covers the target). Add a test: `.dev` links to a repository top folder
that tracks another file, and the settings file is still used.

## F3 Medium

Three fallback tests in `tests/pr_submit/test_detection_contract.py` (near lines 123-149 and 179-187: placeholder,
blank identity, broken YAML) and `test_post_lock_for_arming_returns_locked_contract` would keep passing without
testing their subject.

## Notes

N1 a broken `.git` folder is outside the guarantee. N2 `-c core.fsmonitor=false` is used elsewhere. N3 wording.
