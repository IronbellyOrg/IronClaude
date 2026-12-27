9593930b07bba24d9d2ea57a7f6ecf07d78ac211
family=doc-claim-unchecked
form: a statement checked by a source text search, or not checked
command: grep -n '" in (F\|in source\|in proxy' .dev/tasks/to-do/TASK-WF-part05Request-20261227-150617/artifacts/t4-doc-checks.py
before:
242:check("P9 the scorer uses the same function", "freeze.marker_outcome(" in (F / "ftd/score.py").read_text())
249:check("P11 no check record is written", "ftd-check" not in source and "write_records" not in source)
283:check("limit: the scorer reads --freeze", "given.freeze" in (F / "ftd/score.py").read_text() and score is not None)
285:check("limit: the proxy model list can come from a cache", "cache" in proxy.lower())
coupled: .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md part 05 section

family=doc-claim-false
form: "a link names the link"
command: grep -rn 'names the link' .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md .dev/eval-workspaces/exp-find-then-disprove/README.md
before:
.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:152:- P5: verify takes the expected study name and root hash and returns them unchanged, with passed or failed and the first differing file. A link is a failure that names the link. The freeze file is named when it is missing, cannot be read, is for another study or root hash, or its `root_hash` does not follow from its `files`. The recorded files are compared first, in path order, then a new file of the set is looked for.
coupled: .dev/eval-workspaces/exp-find-then-disprove/ftd/freeze.py
after:
247:check("P11 no check record is written", "ftd-check" not in source and "write_records" not in source)
377:check("limit: the proxy loads its list through that function (source read)", "model_data.load()" in proxy)
152:- P5: verify takes the expected study name and root hash and returns them unchanged, with passed or failed and the first differing file. A link in another frozen path, or in `cases/scored/`, `prom
