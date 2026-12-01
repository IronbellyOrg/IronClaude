b8dc7d9a467da66c22a42186b313bb34548b6034
family thin-class-display
defect form: a sentence of the ref states what a thin class shows that contradicts FR-23 and the ref's own basis forms (n only at n of 1 or 2; n and observed min and max at n of 3 or more; no records at n=0).
command: grep -nE 'n only|observed|no records for class' src/superclaude/skills/sc-issue-protocol/refs/estimate.md
before-output:
49:- `thin evidence (class <key>, n=<n>[, observed <min>-<max> h], snapshot <date> <short sha>)`
50:- `no records for class <key>`
57:A class with fewer records than the floor is thin and shows n only; with the floor `null` every class is thin. When an owner value that the lookup needs is `null`, the basis names it, and it states the allowance state.
coupled sites: the basis form list at estimate.md:49-50 (states the correct forms); tests/skills/test_issue_estimate_constants.py key-sentence checks for the Phases and Shadow records sections (do not cover this sentence); later tasks 10 (apply) reads these forms.
after:
49:- `thin evidence (class <key>, n=<n>[, observed <min>-<max> h], snapshot <date> <short sha>)`
50:- `no records for class <key>`
57:A class with fewer records than the floor is thin and shows no median and no quantile: the basis shows n alone at n of 1 or 2, n with the observed minimum and maximum at n of 3 or more, and `no records for class <key>` at n of 0; with the floor `null` every class is thin. When an owner value that the lookup needs is `null`, the basis names it, and it states the allowance state.
