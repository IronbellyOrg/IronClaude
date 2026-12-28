# Task

Add CitationCheckError and the opt-in hard_fail switch to check_finding_citations

Covers: REQ-1041003

Edit only `src/superclaude/cli/review/findings.py`. Add `class CitationCheckError(ValueError)` with attribute `failures`, a list of `(number, citation, flag, reason)` tuples in citation order. `str(err)` is a first line `<k> citation(s) failed the strict check` followed by one line per failure, `citation <n>: <flag> (<reason>)`, and for number 0 `citation list: malformed-citation (<reason>)`; it is built from number, flag and reason only and never indexes into a citation, which may be `None` or not a dict.

Change `check_finding_citations(finding, snapshot, root, cache)` (lines 201-214) to `check_finding_citations(finding, snapshot, root, cache, *, hard_fail=False)`. With the default or `hard_fail=False` the function behaves exactly as today. With `hard_fail=True`: first test `finding.get("citations") is None` (not truthiness); absent or `None` returns `[]`. A present value that is not a list, or a list with fewer than 1 or more than 8 entries (including `[]`, `0`, `""`, `False`, `{}`, `"abc"`, `5`), is one failure row `(0, None, "malformed-citation", <message of _citation_list_error>)` with nothing read. For a list of 1 to 8 entries every member is walked: a malformed member (shape error from `check_citation_shape`) becomes a row `(n, member, "malformed-citation", <shape message>)` and is never read; a well-formed member gets its row from `check_citation_file` unchanged. Compute all rows first so the shared `cache` is filled exactly as a default call fills it, then raise one `CitationCheckError` carrying every row whose flag is not `None`; when none is flagged return the same list a default call returns. Do not call `check_anchor_or_citations` in the strict branch, because it returns only the first member error. Add to the docstring: what raises and what it carries, that the cache is keyed by path only so a strict retry after a fix needs a new dict, that `root` must be an absolute resolved path (a relative root reports every citation as `missing-file` with reason `outside-root`), and that an empty `snapshot` flags every citation. Do not edit `check_citation_file`.

Constraints:
- Never edited: `src/superclaude/cli/review/verify_cmd.py`, `src/superclaude/cli/review/cluster.py`, `src/superclaude/cli/review/manifest.py`, the body of `check_citation_file` in `findings.py`, anything under `src/superclaude/cli/review/decide/`, anything under `.claude/` or `.dev/reflect/`, and no new module or fixture file is created.
- Advisory stays the default. `review verify-citations` gets no new option.

Acceptance criteria:
- The switch is opt-in: a call without the keyword, and a call with `hard_fail=False`, return the same rows and fill the cache exactly as before; `verify_cmd.py` line 103 (four positional arguments) is unedited and `review verify-citations` still exits 0 with bad citations.
- The shared check fails hard when asked for every non-`None` flag (`missing-file` with its three reasons, `out-of-range`, `quote-not-found`) and for malformed citations and lists, and flags only by default.
- `git diff` shows `check_citation_file` unchanged; `uv run ruff check src/superclaude/cli/review/findings.py` is clean.
