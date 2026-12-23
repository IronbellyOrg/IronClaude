# Summary: #<N> <issue title>

<!-- Optional: keep this line only when issue-worker-t2 handled a complex claim because tier1b is not available to this user; delete it otherwise. -->
Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.

- Issue: <issue url>
- Type: <feature | bug>
- Complexity: <simple | medium | complex> (rubric: `refs/claim.md`)
- Effort estimate: <hours> hours
- spec-route: <design | brainstorm> — <one-line reason> (design: Simple or Medium with a stated acceptance criterion; brainstorm: anything else, and always for Complex, which then hands off to `/sc:design`)
- Project status: <research | spec | plan | none> - <option name read, or why it was not read>
- Spec evidence: <official-spec | spec | design | root-cause | none> - <section heading or file path>

## In plain words

Background: <one or two plain sentences: what the issue is about and why it matters>
What each answer does: <one line per decision the summary leaves open, saying what each answer would do; write "No answer needed." when none is open>
Risks: <what could go wrong if the work goes ahead as summarized, in plain words>

<!-- estimate:begin -->
## Effort breakdown (worker estimate, not measured)

<One line per piece and the Total line, written by the lookup script after the worker returns; leave this block as it is.>

- Estimate basis: <written by the lookup script>
<!-- estimate:end -->

## What the issue asks for

<Two to five sentences, in plain words. Write "Not known yet" when nothing is known.>

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| <path> | <one line> |

## Analysis

<Links to the reports under `.dev/issues/<N>/analysis/` (named like `analyze-<scope>.md`), or "None: the accuracy check found the issue current, so no analysis ran.">

<!-- The claim appends the allowed-files block here after this summary is written; the worker must not write it. -->
